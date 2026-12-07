"""Check the curated README and optionally probe its public links (Python 3.10+).

Run from any directory. No packages, credentials, or remote writes are used.
HTTP success verifies reachability, not scientific accuracy or API functionality.
"""
import argparse
import concurrent.futures
import csv
import datetime
import json
import re
from collections import Counter
from pathlib import Path
from urllib.error import HTTPError
from urllib.parse import urlsplit, urlunsplit
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parents[1]
ENTRY = re.compile(r'^- <a id="(resource-[^"]+)"></a>\[([^\]]+)\]\((https?://[^)]+)\) - (.+)$', re.M)
TAG_ICONS = {'Guideline': '📋', 'Specification': '🧩', 'Vocabulary': '🕸️', 'Tool': '🛠️',
             'Platform': '🖥️', 'Repository': '🗄️', 'Registry': '🗂️', 'Community': '👥',
             'Knowledge graph': '🌐', 'Dataset': '📦'}
TAGS = set(TAG_ICONS)


def canonical_url(url):
    p = urlsplit(url)
    return urlunsplit((p.scheme.lower(), p.netloc.lower().removeprefix('www.'), p.path.rstrip('/'), p.query, ''))


def verify():
    text = (ROOT / 'README.md').read_text(encoding='utf-8')
    entries = ENTRY.findall(text)
    errors = []
    anchors = re.findall(r'<a id="([^"]+)"></a>', text)
    for label, values in [('anchor', anchors), ('name', [e[1].casefold() for e in entries]), ('URL', [canonical_url(e[2]) for e in entries])]:
        errors.extend(f'Duplicate {label}: {v}' for v, n in Counter(values).items() if n > 1)
    broken = set(re.findall(r'\]\(#([^)]+)\)', text)) - set(anchors)
    errors.extend(f'Broken internal link: {v}' for v in sorted(broken))
    index = text.split('<a id="a-z-index"></a>', 1)[1].split('</details>', 1)[0]
    canonical_index = index.split('| **Aliases / components** |', 1)[0]
    indexed = Counter(re.findall(r'\]\(#(resource-[^)]+)\)', canonical_index))
    for anchor, name, url, desc in entries:
        if indexed[anchor] != 1:
            errors.append(f'{name}: A-Z index count {indexed[anchor]}')
        tags = re.findall(r'`([^`]+)`', desc)
        if len(tags) > 2 or set(tags) - TAGS:
            errors.append(f'{name}: invalid resource tags {tags}')
        if len(tags) != len(set(tags)):
            errors.append(f'{name}: repeated resource tags')
        pairs = re.findall(r'(\S+) `([^`]+)`', desc)
        for tag in tags:
            expected = TAG_ICONS.get(tag)
            if expected and (expected, tag) not in pairs:
                errors.append(f'{name}: tag {tag} must use icon {expected}')
        for icon, tag in pairs:
            if tag in TAG_ICONS and icon != TAG_ICONS[tag]:
                errors.append(f'{name}: inconsistent icon {icon} for {tag}')
        if not desc.strip() or not re.search(r'[.!?](?:\s|$)', desc):
            errors.append(f'{name}: missing sentence description')
    errors.extend(f'Index entry lacks canonical description: {a}' for a in set(indexed) - {e[0] for e in entries})
    # The complete domain/function index must cover the whole catalog, including
    # resources whose roles extend beyond the original four example columns.
    matrix_start = '<!-- domain-function-index:start -->'
    matrix_end = '<!-- domain-function-index:end -->'
    if text.count(matrix_start) != 1 or text.count(matrix_end) != 1:
        errors.append('Expected one complete domain/function index block')
    else:
        matrix = text.split(matrix_start, 1)[1].split(matrix_end, 1)[0]
        matrix_resources = set(re.findall(r'\]\(#(resource-[^)]+)\)', matrix))
        canonical_resources = {e[0] for e in entries}
        errors.extend(f'Domain/function index missing resource: {a}' for a in sorted(canonical_resources - matrix_resources))
        errors.extend(f'Domain/function index has unknown resource: {a}' for a in sorted(matrix_resources - canonical_resources))
    displayed = re.search(r'all (\d+) resources', index)
    if not displayed or int(displayed[1]) != len(entries):
        errors.append('Displayed count differs from canonical entries')
    if text.count('<details>') != 3 or text.count('</details>') != 3:
        errors.append('Expected three balanced dropdown indexes')
    # Markdown lint for this intentionally HTML-rich, wide-table README.
    # Long lines, inline HTML, and emoji headings are deliberate style choices.
    for i, line in enumerate(text.splitlines(), 1):
        if line.rstrip() != line:
            errors.append(f'Line {i}: trailing whitespace')
        if line.startswith('#') and not re.match(r'^#{1,6} ', line):
            errors.append(f'Line {i}: malformed ATX heading')
    tables = re.findall(r'(?:^\|.*\|\n)+', text, re.M)
    for table in tables:
        widths = {len(row.split('|')) for row in table.strip().splitlines()}
        if len(widths) != 1:
            errors.append('Inconsistent Markdown table columns: ' + table[:80])
    # Check alphabetical order within each uninterrupted canonical entry block.
    for block in re.findall(r'(?:^- <a id="resource-[^\n]+\n?)+', text, re.M):
        names = [e[1] for e in ENTRY.findall(block)]
        if names != sorted(names, key=str.casefold):
            errors.append('Nonalphabetical entries in block: ' + ', '.join(names))
    with (ROOT / 'curation/resource-audit.csv').open(encoding='utf-8', newline='') as handle:
        audit = list(csv.DictReader(handle))
    included = [r for r in audit if r['decision'] in {'existing', 'add', 'update'}]
    if Counter(r['resource_anchor'] for r in included) != Counter(e[0] for e in entries):
        errors.append('Audit and canonical entries differ')
    for r in included:
        if not r['evidence_summary'] or not r['evidence_url']:
            errors.append('Missing audit evidence: ' + r['canonical_name'])
    result = {'canonical_resources': len(entries), 'internal_links': len(re.findall(r'\]\(#[^)]+\)', text)),
              'domain_rows': len(text.split('| Domain | Starting points |')[1].split('</details>')[0].strip().splitlines()) - 1,
              'audit_decisions': dict(Counter(r['decision'] for r in audit)), 'errors': errors}
    print(json.dumps(result, indent=2, ensure_ascii=False))
    if errors:
        raise SystemExit(1)
    return text


def probe(url):
    row = {'url': url, 'checked_date': datetime.date.today().isoformat(), 'http_status': '', 'final_url': '', 'result': '', 'note': ''}
    try:
        with urlopen(Request(url, headers={'User-Agent': 'AwesomeMachineActionableScience-curation/1.0'}), timeout=15) as response:
            row.update(http_status=response.status, final_url=response.url)
            body = response.read(65536).decode('utf-8', errors='replace').lower()
            if any(s in body for s in ['checking your browser', 'verify you are human', 'protected by anubis', 'recaptcha', 'access denied:']):
                row.update(result='manual_review', note='Possible bot/access challenge; HTTP 200 is not proof of usable content')
            elif 'you need to enable javascript' in body or 'you must enable javascript' in body:
                row.update(result='javascript_shell', note='Reachable shell; use primary documentation for capability evidence')
            elif 'warning: file_put_contents' in body:
                row.update(result='manual_review', note='Server warning in response')
            else:
                row.update(result='reachable', note='GET succeeded; service operations and downloads not tested')
    except HTTPError as exc:
        row.update(http_status=exc.code, final_url=exc.url, result='http_error', note=str(exc))
    except Exception as exc:
        row.update(result='network_error', note=f'{type(exc).__name__}: {exc}')
    return row


def check_links(text):
    urls = sorted(set(re.findall(r'\]\((https?://[^)]+)\)', text)))
    # Six workers, one bounded GET per URL; no auth, challenge solving, or retries.
    with concurrent.futures.ThreadPoolExecutor(max_workers=6) as pool:
        rows = list(pool.map(probe, urls))
    path = ROOT / 'curation/link-check.csv'
    with path.open('w', encoding='utf-8', newline='') as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
    print(json.dumps({'external_urls': len(rows), 'results': dict(Counter(r['result'] for r in rows))}, indent=2))


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--links', action='store_true', help='Probe README external links and write link-check.csv')
    args = parser.parse_args()
    content = verify()
    if args.links:
        check_links(content)

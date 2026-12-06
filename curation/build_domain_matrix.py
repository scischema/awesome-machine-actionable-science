"""Regenerate the complete README domain/function index (standard library only).

Run without arguments to update the marked README block, or use --check to
verify that the curated classifications and rendered index remain synchronized.
Classifications are editorial and explicit in domain-function-index.csv.
"""
import argparse
import csv
import re
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
START = '<!-- domain-function-index:start -->'
END = '<!-- domain-function-index:end -->'
ENTRY = re.compile(r'^- <a id="(resource-[^"]+)"></a>\[([^\]]+)\]\((https?://[^)]+)\) - (.+)$', re.M)
DOMAINS = {
    'across': '🌐 Across disciplines',
    'chemistry': '⚗️ Chemistry & materials',
    'engineering': '⚙️ Engineering & energy',
    'life': '🧬 Life & health sciences',
    'psychology': '🧠 Psychology & neuroscience',
    'physics': '⚛️ Physics & astronomy',
    'earth': '🌍 Earth, ecology & biodiversity',
    'social': '👥 Social & statistical sciences',
    'education': '🎓 Education & measurement',
    'mathematics': '∑ Mathematics',
    'humanities': '🏛️ Humanities & linguistics',
    'computing': '💻 Computing & machine learning',
}
FUNCTIONS = {
    'models': '[Models & formats](#scientific-data-models-and-formats)',
    'meaning': '[Meaning & units](#scientific-meaning-and-measurement)',
    'content': '[Structured content](#scientific-knowledge-graphs-and-structured-findings)',
    'methods': '[Methods & software](#research-software-methods-and-interfaces)',
    'planning': '[Reporting](#reporting-guidelines) & [planning](#research-planning-and-data-management)',
    'validation': '[Authoring & validation](#schema-authoring-and-validation)',
    'provenance': '[Provenance & packaging](#provenance-and-research-objects)',
    'discovery': '[Discovery](#data-discovery-and-citation) & [communities](#standards-registries-and-communities)',
}


def load_classifications(text):
    entries = {e[0]: e for e in ENTRY.findall(text)}
    with (ROOT / 'curation/domain-function-index.csv').open(encoding='utf-8', newline='') as handle:
        rows = list(csv.DictReader(handle))
    counts = Counter(r['resource_anchor'] for r in rows)
    if set(counts) != set(entries) or any(n != 1 for n in counts.values()):
        raise ValueError(f'Classifications must cover each canonical entry once; missing={sorted(set(entries)-set(counts))}, extra={sorted(set(counts)-set(entries))}, duplicates={[k for k,n in counts.items() if n>1]}')
    for row in rows:
        domains = row['domains'].split(';')
        if not domains or set(domains) - set(DOMAINS) or len(domains) != len(set(domains)):
            raise ValueError('Invalid domains: ' + row['resource_anchor'])
        if 'across' in domains and len(domains) != 1:
            raise ValueError('Cross-disciplinary resources are listed once: ' + row['resource_anchor'])
        if row['function'] not in FUNCTIONS or not row['classification_basis'].strip():
            raise ValueError('Missing function/basis: ' + row['resource_anchor'])
        if not row['display_name'].strip() or any(c in row['display_name'] for c in '|[]\n\r'):
            raise ValueError('Invalid display name: ' + row['resource_anchor'])
    return entries, rows


def render(text):
    entries, rows = load_classifications(text)
    output = [START,
              f'All **{len(entries)} resources** are indexed below by their primary function. Resources with several documented domains can appear in more than one row; **Across disciplines** applies throughout. **—** marks an empty cell in this index.', '',
              '**Jump to:** [Models, meaning, content, and methods](#matrix-research) · [Reporting, validation, provenance, and discovery](#matrix-support)', '']
    for anchor, title, functions in [
        ('matrix-research', 'Models, meaning, content, and methods', ['models', 'meaning', 'content', 'methods']),
        ('matrix-support', 'Reporting, validation, provenance, and discovery', ['planning', 'validation', 'provenance', 'discovery']),
    ]:
        output += [f'<a id="{anchor}"></a>', '', f'### {title}', '',
                   '| Domain | ' + ' | '.join(FUNCTIONS[f] for f in functions) + ' |',
                   '| --- | --- | --- | --- | --- |']
        for domain, label in DOMAINS.items():
            cells = []
            for function in functions:
                matches = [r for r in rows if domain in r['domains'].split(';') and r['function'] == function]
                matches.sort(key=lambda r: entries[r['resource_anchor']][1].casefold())
                cells.append('<br>'.join(f"[{r['display_name']}](#{r['resource_anchor']})" for r in matches) or '—')
            output.append('| ' + label + ' | ' + ' | '.join(cells) + ' |')
        output.append('')
    output += ['Each resource is placed under one primary function; its full entry may describe additional roles. Names link to the canonical descriptions below.', END]
    block = '\n'.join(output)
    indexed = set(re.findall(r'\]\(#(resource-[^)]+)\)', block))
    if indexed != set(entries):
        raise ValueError('Rendered index does not cover every canonical resource')
    return block, {'resources': len(entries), 'domain_groups': len(DOMAINS), 'functions': len(FUNCTIONS),
                   'resource_links': len(re.findall(r'\]\(#resource-', block))}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true')
    args = parser.parse_args()
    path = ROOT / 'README.md'
    text = path.read_text(encoding='utf-8')
    if text.count(START) != 1 or text.count(END) != 1:
        raise SystemExit('README must contain one pair of domain-function-index markers')
    expected, stats = render(text)
    begin = text.index(START)
    finish = text.index(END) + len(END)
    if args.check:
        if text[begin:finish] != expected:
            raise SystemExit('Domain/function index is stale; run python curation/build_domain_matrix.py')
    else:
        path.write_text(text[:begin] + expected + text[finish:], encoding='utf-8', newline='\r\n')
    print(('Checked' if args.check else 'Updated') + ' complete domain/function index: ' + str(stats))


if __name__ == '__main__':
    main()

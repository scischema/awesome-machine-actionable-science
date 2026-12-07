"""Rule-based issue/PR triage using trusted validators and contributor text only.

No contributor code, workflows, artifacts, URLs, or shell commands are executed.
Only README.md and two CSV files are downloaded from the candidate revision.
Uses Python's standard library and the workflow's short-lived GitHub token.
"""
import argparse
import base64
import contextlib
import csv
from datetime import date
import hashlib
import io
import json
import os
from pathlib import Path
import re
import runpy
import tempfile
from urllib.error import HTTPError
from urllib.parse import quote, urlsplit, urlunsplit
from urllib.request import HTTPRedirectHandler, Request, build_opener

ROOT = Path(__file__).resolve().parents[1]
DATA_FILES = ('README.md', 'curation/resource-audit.csv', 'curation/domain-function-index.csv')
MARKER = '<!-- scischema-contribution-review -->'
BOT = 'github-actions[bot]'
GUIDE = 'https://github.com/scischema/awesome-machine-actionable-science/blob/main/CONTRIBUTING.md'
ENTRY = re.compile(r'^- <a id="(resource-[^"]+)"></a>\[([^]]+)\]\((https?://[^)]+)\) - (.+)$', re.M)


class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, *args, **kwargs):
        raise RuntimeError('Unexpected GitHub API redirect')


def authorize_write(method, path, data, repo):
    """Allow feedback only. PR state changes and repository writes are forbidden."""
    if method == 'GET':
        return
    prefix = re.escape('/repos/' + repo)
    if not isinstance(data, dict):
        raise PermissionError('Bot writes require an allowed feedback payload')
    allowed = False
    if method == 'POST' and re.fullmatch(prefix + r'/issues/[1-9][0-9]*/comments', path):
        allowed = set(data) == {'body'} and isinstance(data['body'], str)
    elif method == 'PATCH' and re.fullmatch(prefix + r'/issues/comments/[1-9][0-9]*', path):
        allowed = set(data) == {'body'} and isinstance(data['body'], str)
    elif method == 'POST' and re.fullmatch(prefix + r'/pulls/[1-9][0-9]*/reviews', path):
        allowed = (set(data) == {'commit_id', 'event', 'body'}
                   and data['event'] == 'REQUEST_CHANGES'
                   and isinstance(data['body'], str)
                   and isinstance(data['commit_id'], str)
                   and re.fullmatch(r'[0-9a-f]{40}', data['commit_id']) is not None)
    elif method == 'PUT' and re.fullmatch(prefix + r'/pulls/[1-9][0-9]*/reviews/[1-9][0-9]*/dismissals', path):
        allowed = set(data) == {'message'} and isinstance(data['message'], str)
    if not allowed:
        raise PermissionError('Bot may only post/update feedback, request changes, or dismiss its own resolved review; closing, merging, approving, and content writes are forbidden')


class GitHub:
    def __init__(self):
        self.repo = os.environ['GITHUB_REPOSITORY']
        if not re.fullmatch(r'[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+', self.repo):
            raise ValueError('Invalid repository name')
        self.token = os.environ['GH_TOKEN']
        self.opener = build_opener(NoRedirect())

    def request(self, method, path, data=None):
        if not path.startswith('/repos/') or '..' in path:
            raise ValueError('Unexpected API path')
        authorize_write(method, path, data, self.repo)
        request = Request('https://api.github.com' + path, method=method,
                          data=None if data is None else json.dumps(data).encode(),
                          headers={'Authorization': 'Bearer ' + self.token,
                                   'Accept': 'application/vnd.github+json',
                                   'X-GitHub-Api-Version': '2022-11-28',
                                   'User-Agent': 'SciSchema-contribution-review',
                                   'Content-Type': 'application/json'})
        with self.opener.open(request, timeout=30) as response:
            raw = response.read(6 * 1024 * 1024 + 1)
        if len(raw) > 6 * 1024 * 1024:
            raise ValueError('GitHub API response exceeds size limit')
        return json.loads(raw) if raw else None

    def pages(self, path):
        for page in range(1, 21):
            rows = self.request('GET', path + ('&' if '?' in path else '?') + f'per_page=100&page={page}')
            yield from rows
            if len(rows) < 100:
                return
        raise RuntimeError('Pagination limit exceeded; maintainer inspection needed')

    def content(self, repo, path, sha):
        if path not in DATA_FILES or not re.fullmatch(r'[0-9a-f]{40}', sha):
            raise ValueError('Only allowlisted text data at a fixed commit may be fetched')
        if not re.fullmatch(r'[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+', repo):
            raise ValueError('Invalid candidate repository')
        try:
            obj = self.request('GET', f'/repos/{repo}/contents/{quote(path, safe="/")}?ref={sha}')
        except HTTPError as exc:
            if exc.code == 404:
                raise FileNotFoundError(path) from exc
            raise
        if obj.get('type') != 'file' or obj.get('encoding') != 'base64' or obj.get('size', 0) > 2 * 1024 * 1024:
            raise ValueError('Required data must be a text file no larger than 2 MiB: ' + path)
        raw = base64.b64decode(obj['content'])
        if len(raw) > 2 * 1024 * 1024:
            raise ValueError('Data size limit exceeded: ' + path)
        return raw.decode('utf-8-sig')


def meaningful(text):
    text = re.sub(r'<!--.*?-->', '', text or '', flags=re.S).strip()
    return text if text not in {'_No response_', 'No response'} else ''


def sections(body):
    return {m[1].strip(): meaningful(m[2]) for m in re.finditer(r'^#{2,3} ([^\n]+)\n(.*?)(?=^#{2,3} |\Z)', body or '', re.M | re.S)}


def canonical_url(url):
    p = urlsplit(url)
    return urlunsplit((p.scheme.lower(), p.netloc.lower().removeprefix('www.'), p.path.rstrip('/'), p.query, ''))


def validate_data(root, trusted=ROOT):
    """Import validators ONLY from the trusted checkout; point them at text data."""
    errors = []
    checker = runpy.run_path(str(trusted / 'curation/check_readme.py'))
    verify = checker['verify']
    verify.__globals__['ROOT'] = root
    output = io.StringIO()
    try:
        with contextlib.redirect_stdout(output):
            verify()
    except SystemExit:
        try:
            errors.extend(json.loads(output.getvalue())['errors'])
        except (ValueError, KeyError):
            errors.append('README checks failed; inspect the required sections and CSV structure.')
    except (ValueError, KeyError, IndexError, TypeError, AttributeError, UnicodeError, FileNotFoundError, csv.Error) as exc:
        errors.append(f'Could not validate README/audit structure ({type(exc).__name__}): {exc}')
    builder = runpy.run_path(str(trusted / 'curation/build_domain_matrix.py'))
    render = builder['render']
    render.__globals__['ROOT'] = root
    try:
        text = (root / 'README.md').read_text(encoding='utf-8')
        expected, _ = render(text)
        start, end = builder['START'], builder['END']
        if text.count(start) != 1 or text.count(end) != 1 or text[text.index(start):text.index(end) + len(end)] != expected:
            errors.append('Domain/function tables are stale; run python curation/build_domain_matrix.py.')
    except (ValueError, KeyError, IndexError, TypeError, AttributeError, UnicodeError, FileNotFoundError, csv.Error) as exc:
        errors.append(f'Could not validate domain/function classifications ({type(exc).__name__}): {exc}')
    return errors


def evaluate_pr(api, pr, trusted=ROOT):
    errors, notes = [], []
    with tempfile.TemporaryDirectory(prefix='scischema-review-') as name:
        root = Path(name)
        try:
            for path in DATA_FILES:
                text = api.content(pr['head']['repo']['full_name'], path, pr['head']['sha'])
                target = root / path
                target.parent.mkdir(parents=True, exist_ok=True)
                target.write_text(text, encoding='utf-8')
        except (FileNotFoundError, UnicodeError, ValueError) as exc:
            return ['Required README/CSV data is missing, invalid, or exceeds the size limit: ' + str(exc)], notes
        errors.extend(validate_data(root, trusted))
        original = {x[0]: x for x in ENTRY.findall((trusted / 'README.md').read_text(encoding='utf-8'))}
        candidate = {x[0]: x for x in ENTRY.findall((root / 'README.md').read_text(encoding='utf-8'))}
        changed = {a for a in candidate if original.get(a) != candidate[a]}
        removed = set(original) - set(candidate)
        body = sections(pr.get('body'))
        if not meaningful(pr.get('body')) or ('## Summary' in (pr.get('body') or '') and not body.get('Summary')):
            errors.append('Add a short PR description explaining the change.')
        if (changed or removed) and not body.get('Evidence'):
            errors.append('Fill in the Evidence section with authoritative links or reproduction details for resource changes.')
        if removed:
            notes.append('Resource removals need human review of rationale and existing external links.')
        try:
            with (root / 'curation/resource-audit.csv').open(encoding='utf-8', newline='') as handle:
                audit = list(csv.DictReader(handle))
        except csv.Error:
            errors.append('The evidence register is not valid CSV.')
            return errors, notes
        for anchor in set(candidate) - set(original):
            rows = [r for r in audit if r.get('resource_anchor') == anchor and r.get('decision') in {'add', 'existing', 'update'}]
            if len(rows) != 1:
                continue  # The structural validator reports this discrepancy.
            row = rows[0]
            if not all(meaningful(row.get(k)) for k in ('evidence_url', 'evidence_summary', 'checked_date', 'access_status')):
                errors.append(f'{anchor}: complete evidence URL, summary, check date, and access status in the audit.')
            try:
                date.fromisoformat(row.get('checked_date') or '')
            except ValueError:
                errors.append(f'{anchor}: use YYYY-MM-DD for the check date.')
        notes.append('Checks use maintained validators. Changes to scripts/workflows require maintainer inspection; contributor code is not executed.')
    return errors, notes


def evaluate_issue(issue, readme):
    body = sections(issue.get('body'))
    notes, errors = [], []
    if 'Resource name' in body or issue.get('title', '').startswith('[Resource]:'):
        expected = ('Resource name', 'Authoritative URL', 'What does it provide, and why is it useful?')
        kind = 'resource suggestion'
        url = body.get('Authoritative URL', '')
        if url and (urlsplit(url).scheme not in {'http', 'https'} or not urlsplit(url).netloc):
            errors.append('Provide a complete http(s) authoritative URL.')
        for anchor, name, existing, _ in ENTRY.findall(readme):
            if (url and canonical_url(url) == canonical_url(existing)) or body.get('Resource name', '').casefold() == name.casefold():
                notes.append('Possible existing entry: ' + name + f' (README.md#{anchor}). Explain what is distinct or use a correction request.')
    elif 'Affected resource or section' in body or issue.get('title', '').startswith('[Correction]:'):
        expected = ('Affected resource or section', 'What needs correcting?', 'Evidence or reproduction details')
        kind = 'correction'
    else:
        return [], ['This is a general issue; a maintainer will review it. The resource and correction forms can help supply context.']
    for label in expected:
        if not body.get(label):
            errors.append('Complete the field: ' + label)
    notes.append(f'This {kind} still needs human assessment of scientific relevance, factual accuracy, and source evidence.')
    return errors, notes


def safe(text):
    # Keep contributor-derived diagnostics literal and suppress unsolicited mentions.
    return re.sub(r'[\x00-\x1f]', ' ', str(text)).replace('```', "'''").replace('@', '@\u200b')[:400]


def report(errors, notes, sha=None):
    status = 'Changes needed' if errors else 'Automated checks complete — maintainer review pending'
    lines = [MARKER, '### ' + status, '']
    if sha:
        lines += ['Checked commit: `' + sha + '`.', '']
    if errors:
        lines += ['Please address the following:', '', '```text'] + [safe(x) for x in errors[:30]] + ['```', '']
        if len(errors) > 30:
            lines += [f'{len(errors) - 30} additional findings omitted; see the Actions log.', '']
    if notes:
        lines += ['```text'] + [safe(x) for x in notes] + ['```', '']
    lines += [f'[Contributing guide]({GUIDE}). This rule-based bot checks structure and information completeness; it does not verify external claims or judge scientific suitability. Only the human maintainer closes or merges PRs; the bot provides feedback only.']
    return '\n'.join(lines)


def update_comment(api, number, body):
    path = f'/repos/{api.repo}/issues/{number}/comments'
    existing = next((c for c in api.pages(path) if c['user']['login'] == BOT and MARKER in c.get('body', '')), None)
    if existing:
        if existing['body'] != body:
            api.request('PATCH', f'/repos/{api.repo}/issues/comments/{existing["id"]}', {'body': body})
    else:
        api.request('POST', path, {'body': body})


def review_pr(api, number, expected_sha=None):
    path = f'/repos/{api.repo}/pulls/{number}'
    pr = api.request('GET', path)
    if pr['state'] != 'open' or pr['base']['repo']['full_name'] != api.repo:
        return
    sha = pr['head']['sha']
    if expected_sha and sha != expected_sha:
        return  # A newer run will review the current head.
    errors, notes = evaluate_pr(api, pr)
    fresh = api.request('GET', path)
    if fresh['head']['sha'] != sha or fresh.get('body') != pr.get('body') or fresh['state'] != 'open' or fresh.get('draft') != pr.get('draft'):
        return
    body = report(errors, notes, sha)
    if pr.get('draft'):
        body += '\n\nDraft PR: feedback only. Formal change requests wait until the PR is ready for review.'
        update_comment(api, number, body)
        return
    reviews = [r for r in api.pages(path + '/reviews') if r['user']['login'] == BOT and MARKER in r.get('body', '')]
    if errors:
        signature = '<!-- finding:' + hashlib.sha256(body.encode()).hexdigest() + ' -->'
        if not any(signature in r['body'] and r['state'] == 'CHANGES_REQUESTED' for r in reviews):
            try:
                api.request('POST', path + '/reviews', {'commit_id': sha, 'event': 'REQUEST_CHANGES', 'body': body + '\n' + signature})
            except HTTPError as exc:
                if exc.code not in {403, 422}:
                    raise
                body += '\n\nGitHub did not permit a formal bot review; address these findings before maintainer review.'
    else:
        for review in reviews:
            if review['state'] == 'CHANGES_REQUESTED':
                try:
                    api.request('PUT', path + f'/reviews/{review["id"]}/dismissals', {'message': 'Automated findings resolved. Human review remains required.'})
                except HTTPError as exc:
                    if exc.code != 403:
                        raise
                    body += '\n\nA maintainer must dismiss the previous automated change request.'
                    break
    update_comment(api, number, body)


def review_issue(api, number):
    issue = api.request('GET', f'/repos/{api.repo}/issues/{number}')
    if 'pull_request' in issue:
        review_pr(api, number)
    elif issue['state'] == 'open':
        errors, notes = evaluate_issue(issue, (ROOT / 'README.md').read_text(encoding='utf-8'))
        fresh = api.request('GET', f'/repos/{api.repo}/issues/{number}')
        if fresh.get('body') == issue.get('body') and fresh['state'] == 'open':
            update_comment(api, number, report(errors, notes))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('mode', choices=['check', 'check-local', 'review'])
    args = parser.parse_args()
    if args.mode == 'check-local':
        errors = validate_data(ROOT)
        print(report(errors, []))
        return bool(errors)
    event = json.loads(Path(os.environ['GITHUB_EVENT_PATH']).read_text(encoding='utf-8'))
    api = GitHub()
    if args.mode == 'check':
        pr = event.get('pull_request')
        errors, notes = evaluate_pr(api, pr) if pr else (validate_data(ROOT), [])
        body = report(errors, notes, pr['head']['sha'] if pr else None)
        print(body)
        if os.environ.get('GITHUB_STEP_SUMMARY'):
            Path(os.environ['GITHUB_STEP_SUMMARY']).write_text(body, encoding='utf-8')
        return bool(errors)
    if 'issue' in event:
        review_issue(api, event['issue']['number'])
    elif 'workflow_run' in event:
        run = event['workflow_run']
        if run.get('event') != 'pull_request' or run.get('status') != 'completed':
            return False
        candidates = run.get('pull_requests') or list(api.pages(f'/repos/{api.repo}/commits/{run["head_sha"]}/pulls'))
        for pr in candidates:
            review_pr(api, pr['number'], run['head_sha'])
    else:
        number = event.get('inputs', {}).get('number', '').strip()
        if number:
            if not re.fullmatch(r'[1-9][0-9]{0,8}', number):
                raise ValueError('Enter a positive issue or PR number')
            review_issue(api, int(number))
        else:
            errors = validate_data(ROOT)
            print(report(errors, ['Smoke check only; no issue or PR feedback was published.']))
            return bool(errors)
    return False


if __name__ == '__main__':
    raise SystemExit(main())

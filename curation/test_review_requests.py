"""Offline tests: no GitHub writes, external URL probes, or contributor execution."""
import copy
import re
import unittest
from unittest.mock import patch

import review_requests as bot

SHA = 'a' * 40


def pr():
    return {'state': 'open', 'draft': False, 'body': '## Summary\nA correction.\n\n## Evidence\nOfficial documentation.',
            'head': {'sha': SHA, 'repo': {'full_name': 'contributor/list'}},
            'base': {'repo': {'full_name': 'scischema/awesome-machine-actionable-science'}}}


class Snapshot:
    def __init__(self):
        self.files = {p: (bot.ROOT / p).read_text(encoding='utf-8') for p in bot.DATA_FILES}
        self.fetched = []

    def content(self, repo, path, sha):
        self.fetched.append(path)
        return self.files[path]


class FakeGitHub:
    repo = 'scischema/awesome-machine-actionable-science'

    def __init__(self):
        self.pr = pr()
        self.comments = []
        self.reviews = []
        self.writes = []

    def request(self, method, path, data=None):
        if method == 'GET':
            return copy.deepcopy(self.pr)
        self.writes.append((method, path, data))

    def pages(self, path):
        return iter(self.reviews if path.endswith('/reviews') else self.comments)


class ValidationTests(unittest.TestCase):
    def test_current_data_passes(self):
        self.assertEqual(bot.validate_data(bot.ROOT), [])

    def test_pr_fetches_only_allowlisted_data(self):
        snapshot = Snapshot()
        errors, _ = bot.evaluate_pr(snapshot, pr())
        self.assertEqual(errors, [])
        self.assertEqual(snapshot.fetched, list(bot.DATA_FILES))
        self.assertFalse(any(p.endswith('.py') for p in snapshot.fetched))

    def test_invalid_icon_is_rejected(self):
        snapshot = Snapshot()
        snapshot.files['README.md'] = snapshot.files['README.md'].replace('🧩 `Specification`', '🛠️ `Specification`')
        errors, _ = bot.evaluate_pr(snapshot, pr())
        self.assertTrue(any('icon' in e for e in errors))

    def test_stale_matrix_is_rejected(self):
        snapshot = Snapshot()
        snapshot.files['README.md'] = re.sub(r'All \*\*(\d+) resources\*\*',
            lambda m: f'All **{int(m[1]) + 1} resources**', snapshot.files['README.md'], count=1)
        errors, _ = bot.evaluate_pr(snapshot, pr())
        self.assertTrue(any('stale' in e for e in errors))

    def test_malformed_classification_is_rejected(self):
        snapshot = Snapshot()
        snapshot.files['curation/domain-function-index.csv'] = 'resource_anchor\nresource-example\n'
        errors, _ = bot.evaluate_pr(snapshot, pr())
        self.assertTrue(errors)

    def test_missing_data_is_reported(self):
        class Missing(Snapshot):
            def content(self, *args):
                raise FileNotFoundError('README.md')
        errors, _ = bot.evaluate_pr(Missing(), pr())
        self.assertIn('missing', errors[0])

    def test_resource_change_needs_real_evidence(self):
        snapshot = Snapshot()
        snapshot.files['README.md'] = snapshot.files['README.md'].replace('Reporting standards for quantitative', 'Updated reporting standards for quantitative')
        candidate = pr()
        candidate['body'] = '## Summary\nA correction.\n\n## Evidence\n<!-- Add a source. -->'
        errors, _ = bot.evaluate_pr(snapshot, candidate)
        self.assertTrue(any('Evidence section' in e for e in errors))

    def test_unfilled_summary_is_reported(self):
        candidate = pr()
        candidate['body'] = '## Summary\n<!-- Explain. -->\n\n## Evidence\nA source.'
        errors, _ = bot.evaluate_pr(Snapshot(), candidate)
        self.assertTrue(any('PR description' in e for e in errors))

    def test_issue_form_missing_fields(self):
        errors, _ = bot.evaluate_issue({'title': '[Resource]: Example', 'body': '### Resource name\nExample\n'}, '')
        self.assertEqual(len(errors), 2)

    def test_duplicate_resource_is_flagged(self):
        text = (bot.ROOT / 'README.md').read_text(encoding='utf-8')
        _, name, url, _ = bot.ENTRY.findall(text)[0]
        issue = {'title': '[Resource]: ' + name, 'body': f'### Resource name\n{name}\n\n### Authoritative URL\n{url}\n\n### What does it provide, and why is it useful?\nReusable guidance.'}
        errors, notes = bot.evaluate_issue(issue, text)
        self.assertEqual(errors, [])
        self.assertTrue(any('Possible existing entry' in n for n in notes))

    def test_correction_accepts_reproduction_details(self):
        issue = {'title': '[Correction]: Link', 'body': '### Affected resource or section\nExample\n\n### What needs correcting?\nThe link fails.\n\n### Evidence or reproduction details\nOpening the link returns 404.'}
        self.assertEqual(bot.evaluate_issue(issue, '')[0], [])

    def test_data_fetch_rejects_code_and_unfixed_revision(self):
        api = object.__new__(bot.GitHub)
        with self.assertRaises(ValueError):
            api.content('owner/repo', 'curation/check_readme.py', SHA)
        with self.assertRaises(ValueError):
            api.content('owner/repo', 'README.md', 'main')


class FeedbackTests(unittest.TestCase):
    def test_comments_update_instead_of_repeat(self):
        api = FakeGitHub()
        api.comments = [{'id': 7, 'user': {'login': bot.BOT}, 'body': bot.MARKER + ' old'}]
        bot.update_comment(api, 1, bot.MARKER + ' new')
        self.assertEqual(api.writes[0][0], 'PATCH')
        api.writes.clear()
        api.comments[0]['body'] = bot.MARKER + ' new'
        bot.update_comment(api, 1, bot.MARKER + ' new')
        self.assertEqual(api.writes, [])

    def test_does_not_edit_human_comment(self):
        api = FakeGitHub()
        api.comments = [{'id': 7, 'user': {'login': 'maintainer'}, 'body': bot.MARKER}]
        bot.update_comment(api, 1, bot.MARKER + ' new')
        self.assertEqual(api.writes[0][0], 'POST')

    def test_failures_request_changes_without_duplicate_reviews(self):
        api = FakeGitHub()
        with patch.object(bot, 'evaluate_pr', return_value=(['A concrete failure'], [])):
            bot.review_pr(api, 1)
            review = next(w for w in api.writes if w[1].endswith('/reviews'))
            self.assertEqual(review[2]['event'], 'REQUEST_CHANGES')
            self.assertEqual(review[2]['commit_id'], SHA)
            api.reviews = [{'id': 9, 'user': {'login': bot.BOT}, 'body': review[2]['body'], 'state': 'CHANGES_REQUESTED'}]
            api.writes.clear()
            bot.review_pr(api, 1)
            self.assertFalse(any(w[1].endswith('/reviews') for w in api.writes))

    def test_fixed_findings_dismiss_only_own_reviews_and_never_approve(self):
        api = FakeGitHub()
        api.reviews = [{'id': i, 'user': {'login': user}, 'body': bot.MARKER, 'state': 'CHANGES_REQUESTED'}
                       for i, user in [(9, bot.BOT), (10, 'maintainer')]]
        with patch.object(bot, 'evaluate_pr', return_value=([], [])):
            bot.review_pr(api, 1)
        dismissals = [w[1] for w in api.writes if w[1].endswith('/dismissals')]
        self.assertEqual(dismissals, ['/repos/' + api.repo + '/pulls/1/reviews/9/dismissals'])
        self.assertFalse(any(w[2].get('event') == 'APPROVE' for w in api.writes))

    def test_outdated_review_is_skipped(self):
        api = FakeGitHub()
        with patch.object(bot, 'evaluate_pr') as evaluate:
            bot.review_pr(api, 1, 'b' * 40)
            evaluate.assert_not_called()
        self.assertEqual(api.writes, [])

    def test_draft_gets_feedback_without_formal_review(self):
        api = FakeGitHub()
        api.pr['draft'] = True
        with patch.object(bot, 'evaluate_pr', return_value=(['A concrete failure'], [])):
            bot.review_pr(api, 1)
        self.assertEqual(len(api.writes), 1)
        self.assertTrue(api.writes[0][1].endswith('/comments'))
        self.assertIn('Changes needed', api.writes[0][2]['body'])
        self.assertIn('Draft PR: feedback only', api.writes[0][2]['body'])

    def test_fixed_draft_updates_same_comment(self):
        api = FakeGitHub()
        api.pr['draft'] = True
        api.comments = [{'id': 7, 'user': {'login': bot.BOT}, 'body': bot.report(['A failure'], [], SHA)}]
        with patch.object(bot, 'evaluate_pr', return_value=([], [])):
            bot.review_pr(api, 1)
        self.assertEqual(len(api.writes), 1)
        self.assertEqual(api.writes[0][0], 'PATCH')
        self.assertIn('/issues/comments/7', api.writes[0][1])
        self.assertNotIn('Changes needed', api.writes[0][2]['body'])

    def test_sanitizes_diagnostic_mentions_and_control_lines(self):
        result = bot.safe('@someone\n::error::```')
        self.assertNotIn('@someone', result)
        self.assertNotIn('\n', result)
        self.assertNotIn('```', result)


class ApiBoundaryTests(unittest.TestCase):
    def test_allowed_feedback_writes(self):
        repo = FakeGitHub.repo
        prefix = '/repos/' + repo
        cases = [
            ('POST', prefix + '/issues/1/comments', {'body': 'Feedback'}),
            ('PATCH', prefix + '/issues/comments/7', {'body': 'Updated feedback'}),
            ('POST', prefix + '/pulls/1/reviews', {'commit_id': SHA, 'event': 'REQUEST_CHANGES', 'body': 'Fix a finding'}),
            ('PUT', prefix + '/pulls/1/reviews/9/dismissals', {'message': 'Own automated finding resolved'}),
        ]
        for method, path, data in cases:
            with self.subTest(path=path):
                bot.authorize_write(method, path, data, repo)

    def test_close_merge_approve_and_content_writes_are_forbidden(self):
        repo = FakeGitHub.repo
        prefix = '/repos/' + repo
        cases = [
            ('PATCH', '/issues/1', {'state': 'closed'}),
            ('PATCH', '/pulls/1', {'state': 'closed'}),
            ('PUT', '/pulls/1/merge', {'merge_method': 'merge'}),
            ('POST', '/merges', {'base': 'main', 'head': SHA}),
            ('PUT', '/contents/README.md', {'message': 'Write', 'content': 'data'}),
            ('DELETE', '/git/refs/heads/main', None),
            ('POST', '/pulls/1/reviews', {'commit_id': SHA, 'event': 'APPROVE', 'body': 'Approved'}),
            ('POST', '/issues/1/comments', {'body': 'Feedback', 'state': 'closed'}),
            ('PATCH', '/pulls/1', {'state': 'open'}),
        ]
        for method, path, data in cases:
            with self.subTest(path=path, method=method):
                with self.assertRaises(PermissionError):
                    bot.authorize_write(method, prefix + path, data, repo)

    def test_feedback_cannot_write_to_another_repository(self):
        with self.assertRaises(PermissionError):
            bot.authorize_write('POST', '/repos/another/repo/issues/1/comments', {'body': 'Feedback'}, FakeGitHub.repo)

    def test_forbidden_write_is_rejected_before_network_access(self):
        api = object.__new__(bot.GitHub)
        api.repo = FakeGitHub.repo
        with patch.object(bot, 'Request') as request:
            with self.assertRaises(PermissionError):
                api.request('PATCH', '/repos/' + api.repo + '/pulls/1', {'state': 'closed'})
            request.assert_not_called()


if __name__ == '__main__':
    unittest.main()

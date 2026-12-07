# Automated contribution review

Two GitHub Actions workflows support the maintainer. They use Python's standard library and the short-lived `GITHUB_TOKEN`; no AI subscription, API key, or additional service is required. This is a rule-based bot, not an assessment of scientific suitability.

## What happens

- **New or edited issues:** the bot checks resource/correction form completeness, validates a supplied URL's structure, and flags exact matches to existing resource names or URLs. It updates one feedback comment. General issues are left for human assessment.
- **Opened, updated, reopened, or ready-for-review PRs:** Contribution checks validates the README, A–Z pointers, duplicates, tag icons, audit correspondence, classifications, and generated domain tables. Resource changes need an Evidence section. New audit rows need evidence, a check date, and access information. PR body edits also trigger a recheck.
- **Review feedback:** Contribution review independently repeats the checks, posts or updates one summary comment, and submits `REQUEST_CHANGES` for concrete failures. It does not duplicate an identical change request. Once the findings are fixed, it dismisses only its own previous automated change requests. Human reviews are preserved. If GitHub policy prevents a formal bot review or dismissal, the summary explains the required maintainer action.
- **Draft PRs:** checks and feedback comments run, including updates when findings are fixed. Formal change requests wait until the PR is ready for review.
- **Maintainer decision:** passing automated checks is not approval. The bot neither approves nor merges PRs. Verify authoritative sources, scientific relevance, categorization, access/licensing claims, and the proposed changes before merging.

The bot does not fetch submitted external URLs or infer scientific capabilities from a successful HTTP response. It does not evaluate facts, all prose style, proposed validator/workflow implementations, or every linked file. Intentional changes to the index format or validation rules may require a maintainer to review or override findings from the maintained validators.

## Execution and permissions

`contribution-checks.yml` runs with read permissions. For PRs it checks out the trusted base revision, then reads only `README.md`, `curation/resource-audit.csv`, and `curation/domain-function-index.csv` from the exact contributor commit through GitHub's API. Those files are treated as text, limited to 2 MiB each, and placed in a temporary data directory. The trusted validators run against that directory. Contributor scripts, workflows, packages, and shell commands are not executed.

`contribution-review.yml` responds to issue events and completion of Contribution checks. It always checks out the maintained default branch, ignores upstream artifacts and conclusions, and independently fetches the same allowlist of text files. It checks that the PR head and description are still current before publishing feedback. The workflow token has `contents: read`, `issues: write`, and `pull-requests: write`; it has no repository-content write permission. The checkout action is pinned to a verified commit and does not persist Git credentials. No `pull_request_target` workflow or contributor-derived shell interpolation is used.

GitHub Actions must be enabled. Formal reviews depend on repository/organization Actions policy allowing them; no personal access token is stored. First-time contributor workflow approvals may still be required by GitHub policy. If desired, the maintainer can make **Validate contributions** a required status check in branch protection; this setup does not change merge rules.

## Run and maintain

From the repository root:

```sh
python curation/review_requests.py check-local
python -m unittest discover -s curation -p test_review_requests.py
```

The offline tests exercise accepted data, missing/invalid data, stale tables, evidence requirements, form completeness, duplicate leads, safe data fetching, comment updates, review deduplication, stale/draft PRs, and dismissal of the bot's own reviews. They do not publish issues or PRs.

In **Actions → Contribution review → Run workflow**, enter an existing issue or PR number to re-review it. Leave the input empty to run a smoke check without posting feedback. Contribution checks can also be run manually to validate the maintained branch. New issues and PRs are reviewed automatically after the workflows reach the default branch. Existing submissions are not reviewed retroactively unless requested manually.

Changes to `check_readme.py`, `build_domain_matrix.py`, `review_requests.py`, or the workflows need human inspection. Keep issue-form field labels and the PR template's **Summary** and **Evidence** headings synchronized with the parser. Consult workflow logs if API permissions, rate limits, or policy prevent a run; infrastructure errors are not presented as contributor mistakes.

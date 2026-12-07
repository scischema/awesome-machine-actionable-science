# Repository instructions for agents

- Use a branch and pull request for ordinary changes. Do not push directly to `main` by default.
- A direct commit/push to `main` is allowed only when the user explicitly requests it for the specific change. Earlier generic commit/push permission is not a standing exception.
- Preserve branch protection for non-administrators. Administrators and owners are exempt by user policy; an explicitly authorized administrator push does not require toggling protection settings. Do not re-enable administrator enforcement or force-push `main` without an explicit user instruction.
- Agents and bots must not close, reopen, approve, or merge PRs, including temporary test PRs. Only the human maintainer, currently `jd-coderepos`, closes and merges them. Leave a reviewable PR for the human.
- The review bot is limited to feedback comments, change requests, and dismissal of its own resolved automated reviews. Preserve its API write allowlist and tests.
- Use the Codex commit identity (`Codex <codex@openai.com>`) unless the user requests another identity.
- Follow CONTRIBUTING.md for evidence, indexing, symbols, and checks. Do not execute contributor code in a privileged workflow.

# Initial setup status

Recorded October 16, 2026 (America/Toronto). This is an implementation record, not a sprint meeting or peer review.

## Available

- Private repository `BIbash09/Canadian-Aviation-Risk-Intelligence`, with owner write access verified.
- Existing MIT licence preserved.
- Prepared source-file protection, Python environment instructions and manifest utility.
- Project scope, instructor feedback tracker, evaluation design and 70-point rubric checklist.
- Contribution guide, task forms, pull request template and weekly sprint plan.
- Eight live Week 1 issues, linked from [the backlog](../agile/product_backlog.md).
- Setup changes submitted through a feature branch and pull request; a teammate must review before merging.

## Validation completed

Local documentation links and issue registry checked. Source-manifest utility checked using a temporary synthetic fixture for SHA-256, byte size, timezone conversion, duplicate registration and invalid-input handling. Git ignore rules checked for raw data, credentials, local environments and generated data. This is scaffolding validation; no CADORS rows or model results were tested.

## Remaining setup

1. Obtain confirmed teammate usernames and confirm repository access. No invitations or review requests have been sent.
2. Have another member review and merge the setup pull request. Issue forms become available on the default branch after merge.
3. Configure a native GitHub Project with Backlog, Ready, In Progress, In Review and Done; add issues #1-#8 and weekly planning fields/milestones. This connector exposes no Project or milestone creation operation. The previous browser sign-in attempt was blocked by a saved permission, so no native board has been created.
4. Enforce peer review by team practice. The current main branch is unprotected. GitHub returned an upgrade/public-repository requirement for rulesets on the current private plan; no plan, visibility or security setting was changed.
5. Verify the Python dependency installation on the team's machines and review a lockfile; confirm PostgreSQL and Power BI access.
6. Download the official data and begin issue #2. The source manifest remains header-only until actual downloads are registered.

GitHub issue states are authoritative. No analytical tasks, reviews, data downloads or meetings are represented as completed.

## Status on 2026-11-20

1. Teammate usernames and access: confirmed; every member has opened at least one pull request.
2. Setup pull request: merged (PR #9).
3. Native GitHub Project: "Group 5 capstone board", created on 2026-11-16 (issue #7).
4. Peer review: a team convention. Branch rules on this private repository need GitHub Pro or a public repository.
5. Python lockfile: merged on 2026-11-21 (PR #29, issue #6).
6. Data: the five CADORS files registered on 2026-10-15 (issue #2) are the project's only dataset.
7. Sprint 2 (Nov 19-30): plan and issues #33 to #51 (PR #52).

# Working together

## One task, one branch, one review

Create or claim an issue before substantive work. Use a short-lived branch such as `docs/refine-scope`, `data/source-manifest`, or `feat/profile-occurrences`.

```bash
git switch main
git pull --ff-only
git switch -c data/source-manifest
```

Work on the agreed files. Review changes before committing:

```bash
git status
git diff
git add data/source_manifest.csv data/README.md
git diff --cached
git commit -m "Document CADORS source snapshot and checksums"
git push -u origin data/source-manifest
```

Use your own configured Git identity. Never attribute a commit or review to a teammate who did not perform it. Do not manufacture sprint records or backdate work.

Open a pull request to `main`. Explain the problem, changes, verification, limitations, and related issue. Link issues using `Closes #NUMBER` only when the change actually satisfies the acceptance criteria.

Ask another member to review. Do not self-approve. The submitted proposal calls for teammate review before every merge, including this initial setup. Initial automated scaffolding must be identified as such and does not count as a peer review. Required reviews are a team convention unless a repository rule has actually been enabled.

Prefer squash merge for a small coherent task. Delete a merged task branch only if it is no longer needed. Never force-push to `main` or discard somebody else's work to resolve a conflict.

## Review checklist

- Does the change address an issue and research question?
- Can the reviewer reproduce the claimed result?
- Are data grain, exclusions, null handling and counts clear?
- Are joins checked for multiplication and unmatched records?
- Are conclusions supported, with uncertainty and limitations?
- Are raw downloads, secrets and large outputs excluded?
- Are documentation and evidence links current?

## Task board

Planned statuses: **Backlog, Ready, In Progress, In Review, Done**. Move cards only when the state is true. Use weekly milestones/iterations; preserve original planned dates and record actual completion dates.

The [Week 1 issue registry](agile/week_01_issues.json) links the eight live GitHub issues. GitHub is authoritative for their current status; do not recreate these issues from local planning IDs. Confirm teammate usernames and access before invitations or assignments. Native Projects, milestones and collaboration settings are tracked in issue #7 and are not configured by these files.

## Notebooks and data

Keep raw data unchanged. Use relative project paths and preserve identifiers as strings until definitions are verified. Never repair joins by blindly dropping duplicates. Avoid two people editing the same notebook simultaneously. Restart and run a notebook in order before claiming reproducibility. Remove private or excessive row-level outputs before committing.

Add tests for meaningful data invariants once the schema is verified. No model tests or fabricated result files are required during initial scaffolding.

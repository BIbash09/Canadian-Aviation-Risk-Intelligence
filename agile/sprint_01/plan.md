# Sprint 1 - scope, setup and feasibility

Original planned dates: **October 12-16, 2026**. Starter package prepared: **October 16, 2026**. Do not backdate work. Carry unfinished work into Sprint 2 with its actual status.

## Goal

Make the project ready for reproducible source inspection and genuine four-person collaboration.

## Tasks

| Local ID | Task | Proposed lead | Initial status |
| --- | --- | --- | --- |
| [W1-01](https://github.com/BIbash09/Canadian-Aviation-Risk-Intelligence/issues/1) | Review scope, feedback response and method priorities | All | Ready for team review |
| [W1-02](https://github.com/BIbash09/Canadian-Aviation-Risk-Intelligence/issues/2) | Download official CADORS resources and register snapshots | Bibash | Ready |
| [W1-03](https://github.com/BIbash09/Canadian-Aviation-Risk-Intelligence/issues/3) | Profile tables, grain, keys and reporting coverage | Bishal / Bibash | Blocked by W1-02 |
| [W1-04](https://github.com/BIbash09/Canadian-Aviation-Risk-Intelligence/issues/4) | Define accident-status target and feature timing | Milan | Metadata review ready; counts depend on W1-02 |
| [W1-05](https://github.com/BIbash09/Canadian-Aviation-Risk-Intelligence/issues/5) | Assess movement-data compatibility | Bibash / Bishal | Source/definition review ready |
| [W1-06](https://github.com/BIbash09/Canadian-Aviation-Risk-Intelligence/issues/6) | Verify team environment, database and Power BI access | Atish / All | Ready |
| [W1-07](https://github.com/BIbash09/Canadian-Aviation-Risk-Intelligence/issues/7) | Confirm teammate GitHub identities and collaboration access | Bibash | User/team input needed |
| [W1-08](https://github.com/BIbash09/Canadian-Aviation-Risk-Intelligence/issues/8) | Complete checkpoint, peer review and carryover log | All | After available evidence is reviewed |

These planning IDs now link to live GitHub issues #1-#8. No task is marked complete solely because its issue exists.

## Review record - to complete after the review actually occurs

*The two work items below were pre-filled from the GitHub history on 2026-10-29. The review meeting has not happened yet; Atish completes the other fields after it.*

- Actual review date:
- Participants:
- Completed work and links:
  - [PR #9](https://github.com/BIbash09/Canadian-Aviation-Risk-Intelligence/pull/9): repository setup and Week 1 planning (Bibash, Oct 16); merged by Atish on Oct 17 with a comment; no formal approval recorded.
  - [PR #11](https://github.com/BIbash09/Canadian-Aviation-Risk-Intelligence/pull/11): CADORS snapshot (downloaded Oct 15) registered in `data/source_manifest.csv` (Bibash, Oct 23); merged by Bishal on Oct 24; no formal review recorded.
  - [PR #10](https://github.com/BIbash09/Canadian-Aviation-Risk-Intelligence/pull/10): first profiling notebook and documents (Bishal, Oct 24); merged by Bibash on Oct 26; reviews requested from Milan and Atish were not completed. It ran on a different download than the registered snapshot; corrected in PR #16.
- Unfinished work and reasons (as of Oct 29):
  - #3 profiling on the registered snapshot: PR #16 awaiting Bishal's run and Milan's reproduction.
  - #12 removal of identifying notebook outputs: PR #15 awaiting review.
  - #13 PostgreSQL integration: PR #17 awaiting Milan's rerun.
  - #4 target and features: PR #18 is a proposal for Milan to confirm.
  - #5 movement-data compatibility: not started.
  - #6 environment: PostgreSQL and Power BI access not yet confirmed by every member.
  - #7 access and board: all four members can be assigned; milestones created and issues assigned on Oct 29; the native Project board is not yet created.
  - #8 review meeting and professor checkpoint: pending.
  - PRs #15 to #18 were prepared with an AI assistant (Claude) on Oct 29 at the team's request; each awaits review by the team before merging.
- Decisions made:
- Reviewer feedback:
- Professor questions / response:
- Sprint 2 carryover:

## Exit checklist

- [ ] Team agrees on the scope and three principal research questions.
- [x] Repository is accessible to the connected owner account; issues #1-#8 exist.
- [ ] All members have access and the native Project board is configured.
- [ ] All four members can clone and work on a branch.
- [ ] Python setup is verified and a reviewed lockfile is available.
- [ ] Actual source files, metadata and manifest are available, or failures are documented.
- [ ] Initial profiling and candidate relationships have evidence.
- [ ] Classification and denominator feasibility questions are recorded.
- [ ] A genuine teammate review has occurred.
- [ ] Remaining tasks have an honest carryover plan.

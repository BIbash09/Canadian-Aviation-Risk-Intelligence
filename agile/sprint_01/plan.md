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

*The two work items below were pre-filled from the GitHub history on 2026-10-29. The review meeting was held on 2026-11-14; Atish completed the remaining fields after it. Merge dates below are from the repository history (America/Toronto).*

- Actual review date: 2026-11-14 (video call, 7:00 pm), covering Weeks 1–3. No separate reviews were held in Weeks 2 and 3.
- Participants: Atish Gurung (chair), Bibash Gautam, Bishal Dahal, Milan Lamsal.
- Completed work and links:
  - [PR #9](https://github.com/BIbash09/Canadian-Aviation-Risk-Intelligence/pull/9): repository setup and Week 1 planning (Bibash, Oct 16); merged by Atish on Oct 17 with a comment; no formal approval recorded.
  - [PR #11](https://github.com/BIbash09/Canadian-Aviation-Risk-Intelligence/pull/11): CADORS snapshot (downloaded Oct 15) registered in `data/source_manifest.csv` (Bibash, Oct 23); merged by Bishal on Oct 24; no formal review recorded.
  - [PR #10](https://github.com/BIbash09/Canadian-Aviation-Risk-Intelligence/pull/10): first profiling notebook and documents (Bishal, Oct 24); merged by Bibash on Oct 26; reviews requested from Milan and Atish were not completed. It ran on a different download than the registered snapshot; corrected in PR #16.
  - [PR #15](https://github.com/BIbash09/Canadian-Aviation-Risk-Intelligence/pull/15): removed identifying notebook outputs (#12); merged by Bishal on Oct 30.
  - [PR #16](https://github.com/BIbash09/Canadian-Aviation-Risk-Intelligence/pull/16): profiling on the registered snapshot (#3); merged by Bibash on Oct 31.
  - [PR #20](https://github.com/BIbash09/Canadian-Aviation-Risk-Intelligence/pull/20): four-page dashboard specification (#14); merged by Bibash on Oct 31.
  - [PR #18](https://github.com/BIbash09/Canadian-Aviation-Risk-Intelligence/pull/18): RQ2 target, unit of analysis, features and time splits (#4); merged by Bishal on Nov 3.
  - [PR #19](https://github.com/BIbash09/Canadian-Aviation-Risk-Intelligence/pull/19): pre-filled this review record (#8); merged by Atish on Nov 13 before the review fields were filled; completed here.
  - [PR #17](https://github.com/BIbash09/Canadian-Aviation-Risk-Intelligence/pull/17): PostgreSQL staging, core and analytics tables with reconciliation (#13); merged by Bishal on Nov 13.
- Unfinished work and reasons (as of Oct 29):
  - #3 profiling on the registered snapshot: PR #16 awaiting Bishal's run and Milan's reproduction.
  - #12 removal of identifying notebook outputs: PR #15 awaiting review.
  - #13 PostgreSQL integration: PR #17 awaiting Milan's rerun.
  - #4 target and features: PR #18 is a proposal for Milan to confirm.
  - #5 movement-data compatibility: not started.
  - #6 environment: PostgreSQL and Power BI access not yet confirmed by every member.
  - #7 access and board: all four members can be assigned; milestones created and issues assigned on Oct 29; the native Project board is not yet created.
  - #8 review meeting and professor checkpoint: pending.
- Status on Nov 14:
  - #3 profiling: PR #16 merged, but [PR #21](https://github.com/BIbash09/Canadian-Aviation-Risk-Intelligence/pull/21) (merged Nov 12) replaced the notebook with a version that cannot run; a restore pull request from `fix/restore-profiling-notebook` is awaiting review.
  - #12, #13 and #4: done through PRs #15, #17 and #18.
  - #5 movement-data compatibility: not started; Bibash starts it on Nov 14.
  - #8 review meeting held on Nov 14; professor checkpoint still pending.
- Decisions made: five analysis decisions, recorded in `agile/decision_log.md` (2026-11-14):
  1. Window: describe complete years 1993–2025; fit models on 2001–2025.
  2. Population: models use reports that occurred in Canada.
  3. Seasonality series: the occurrence category "Bird".
  4. RQ2: keep the design merged in PR #18; the labels "Low altitude operations" and "Unknown or undetermined" are open, and Milan decides them by Nov 15.
  5. RQ3: a month with no reports counts as 0, starting from the airport–category pair's first report.
- Reviewer feedback: none recorded. No reviewer comments were written down at the Nov 14 meeting; decisions are in `agile/decision_log.md`.
- Sprint 2 carryover: restore the working profiling notebook (#3); movement data (#5); RQ2 label decision and evaluation freeze record (#4); professor checkpoint (#8).

## Exit checklist

Ticked on 2026-12-01 with the evidence in brackets. A box without evidence stays unticked.

- [x] Team agrees on the scope and three principal research questions ([#1](https://github.com/BIbash09/Canadian-Aviation-Risk-Intelligence/issues/1); review meeting Nov 14; decisions agreed by all four members in [PR #27](https://github.com/BIbash09/Canadian-Aviation-Risk-Intelligence/pull/27), Nov 16).
- [x] Repository is accessible to the connected owner account; issues #1-#8 exist ([PR #9](https://github.com/BIbash09/Canadian-Aviation-Risk-Intelligence/pull/9), Oct 17).
- [x] All members have access and the native Project board is configured ([#7](https://github.com/BIbash09/Canadian-Aviation-Risk-Intelligence/issues/7), Nov 16).
- [x] All four members can clone and work on a branch (branch pull requests by Bibash [PR #11](https://github.com/BIbash09/Canadian-Aviation-Risk-Intelligence/pull/11), Oct 23; Bishal [PR #10](https://github.com/BIbash09/Canadian-Aviation-Risk-Intelligence/pull/10), Oct 24; Atish [PR #27](https://github.com/BIbash09/Canadian-Aviation-Risk-Intelligence/pull/27), Nov 14; Milan [PR #57](https://github.com/BIbash09/Canadian-Aviation-Risk-Intelligence/pull/57), Nov 22).
- [x] Python setup is verified and a reviewed lockfile is available ([#6](https://github.com/BIbash09/Canadian-Aviation-Risk-Intelligence/issues/6), [PR #29](https://github.com/BIbash09/Canadian-Aviation-Risk-Intelligence/pull/29), Nov 21).
- [x] Actual source files, metadata and manifest are available, or failures are documented ([#2](https://github.com/BIbash09/Canadian-Aviation-Risk-Intelligence/issues/2), [PR #11](https://github.com/BIbash09/Canadian-Aviation-Risk-Intelligence/pull/11), Oct 24).
- [x] Initial profiling and candidate relationships have evidence ([#3](https://github.com/BIbash09/Canadian-Aviation-Risk-Intelligence/issues/3), [PR #16](https://github.com/BIbash09/Canadian-Aviation-Risk-Intelligence/pull/16), Oct 31; notebook restored in [PR #26](https://github.com/BIbash09/Canadian-Aviation-Risk-Intelligence/pull/26), Nov 15).
- [x] Classification and denominator feasibility questions are recorded ([#4](https://github.com/BIbash09/Canadian-Aviation-Risk-Intelligence/issues/4), [PR #18](https://github.com/BIbash09/Canadian-Aviation-Risk-Intelligence/pull/18), Nov 3; [#5](https://github.com/BIbash09/Canadian-Aviation-Risk-Intelligence/issues/5), movement data dropped by the decision of Nov 15, [PR #28](https://github.com/BIbash09/Canadian-Aviation-Risk-Intelligence/pull/28), Nov 17).
- [x] A genuine teammate review has occurred (review meeting Nov 14 with all four members; [PR #27](https://github.com/BIbash09/Canadian-Aviation-Risk-Intelligence/pull/27) reviewed and merged by Milan, Nov 16).
- [x] Remaining tasks have an honest carryover plan ([Sprint 2 plan](../sprint_02/plan.md), [PR #52](https://github.com/BIbash09/Canadian-Aviation-Risk-Intelligence/pull/52), Nov 19).
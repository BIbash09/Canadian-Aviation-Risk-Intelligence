# Product backlog

## Initial tasks

The eight tasks in the [issue registry](week_01_issues.json) are live in GitHub. Their linked issues are authoritative for current status. Proposed leads appear in each body; teammate usernames and access must be verified separately.

| Priority | Task | Dependency |
| --- | --- | --- |
| Core | [W1-01](https://github.com/BIbash09/Canadian-Aviation-Risk-Intelligence/issues/1) Scope and feedback review | Team review |
| Core | [W1-02](https://github.com/BIbash09/Canadian-Aviation-Risk-Intelligence/issues/2) Source acquisition and manifest | Official source access |
| Core | [W1-03](https://github.com/BIbash09/Canadian-Aviation-Risk-Intelligence/issues/3) Table profiling and relationships | [W1-02](https://github.com/BIbash09/Canadian-Aviation-Risk-Intelligence/issues/2) |
| Core | [W1-04](https://github.com/BIbash09/Canadian-Aviation-Risk-Intelligence/issues/4) Target and feature timing | Metadata and W1-02 for counts |
| Core | [W1-05](https://github.com/BIbash09/Canadian-Aviation-Risk-Intelligence/issues/5) Movement denominator feasibility | Source definitions and data |
| Core | [W1-06](https://github.com/BIbash09/Canadian-Aviation-Risk-Intelligence/issues/6) Environment and Power BI access | Each member's environment |
| Core | [W1-07](https://github.com/BIbash09/Canadian-Aviation-Risk-Intelligence/issues/7) Collaboration access and board | Verified teammate identities |
| Core | [W1-08](https://github.com/BIbash09/Canadian-Aviation-Risk-Intelligence/issues/8) Review and checkpoint | Available evidence |

## Later core work

- Validated cleaning and SQL integration, with grain and key tests.
- EDA and seasonal count analysis.
- Interpretable accident-status baseline, conditional on feasibility.
- Retrospective anomaly-monitoring baseline and evaluation.
- Dashboard reconciliation, interpretation, report and presentation.

## Optional work

One additional classifier, association-rule mining beyond simple pairwise analysis, clustering and standalone forecasts are considered only after core evaluation is complete and a clear decision benefit is established.

## Board configuration to create

Planned private native GitHub Project: `Canadian Aviation Capstone`. Use a board view grouped by Status: Backlog, Ready, In Progress, In Review, Done. Add a Priority field (Core, Supporting, Optional) and weekly iteration only if useful. Link this repository and its existing issues #1-#8 after creating the Project. Do not claim the native board or milestones exist from this file alone.

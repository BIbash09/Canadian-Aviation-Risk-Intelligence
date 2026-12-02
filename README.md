# Canadian Aviation Operational Risk Intelligence

**Group 5 | Master of Data Analytics | DAMO 699 Capstone**

Patterns, accident-status classification, and unusual reporting levels in Canada's Civil Aviation Daily Occurrence Reporting System (CADORS).

## Project status

Status as of **December 2, 2026**. GitHub issues and pull requests are authoritative; this table points to them.

| Area | Status | Evidence |
| --- | --- | --- |
| Scope, feedback response, Weeks 1–3 review | Done | [#1](https://github.com/BIbash09/Canadian-Aviation-Risk-Intelligence/issues/1), [#8](https://github.com/BIbash09/Canadian-Aviation-Risk-Intelligence/issues/8); [PR #19](https://github.com/BIbash09/Canadian-Aviation-Risk-Intelligence/pull/19), [PR #27](https://github.com/BIbash09/Canadian-Aviation-Risk-Intelligence/pull/27) |
| Source snapshot (five CADORS files, downloaded 2026-10-15) | Registered with SHA-256 checksums | [#2](https://github.com/BIbash09/Canadian-Aviation-Risk-Intelligence/issues/2); [PR #11](https://github.com/BIbash09/Canadian-Aviation-Risk-Intelligence/pull/11) |
| Profiling and data-quality findings | Done on the registered snapshot | [#3](https://github.com/BIbash09/Canadian-Aviation-Risk-Intelligence/issues/3); [PR #16](https://github.com/BIbash09/Canadian-Aviation-Risk-Intelligence/pull/16), [PR #26](https://github.com/BIbash09/Canadian-Aviation-Risk-Intelligence/pull/26) |
| Movement data | Dropped (decision of Nov 15) | [#5](https://github.com/BIbash09/Canadian-Aviation-Risk-Intelligence/issues/5); [PR #28](https://github.com/BIbash09/Canadian-Aviation-Risk-Intelligence/pull/28) |
| SQL integration and RQ3 panel | Done | [#13](https://github.com/BIbash09/Canadian-Aviation-Risk-Intelligence/issues/13), [#33](https://github.com/BIbash09/Canadian-Aviation-Risk-Intelligence/issues/33); [PR #17](https://github.com/BIbash09/Canadian-Aviation-Risk-Intelligence/pull/17), [PR #56](https://github.com/BIbash09/Canadian-Aviation-Risk-Intelligence/pull/56) |
| Validation (false alarms F-09 fixed) | Done | [#36](https://github.com/BIbash09/Canadian-Aviation-Risk-Intelligence/issues/36); [PR #24](https://github.com/BIbash09/Canadian-Aviation-Risk-Intelligence/pull/24), [PR #53](https://github.com/BIbash09/Canadian-Aviation-Risk-Intelligence/pull/53) |
| Shared copy of the registered database | Done | [PR #60](https://github.com/BIbash09/Canadian-Aviation-Risk-Intelligence/pull/60) |
| Environment and lockfile | Done | [#6](https://github.com/BIbash09/Canadian-Aviation-Risk-Intelligence/issues/6); [PR #29](https://github.com/BIbash09/Canadian-Aviation-Risk-Intelligence/pull/29) |
| Scope documents updated to the fixed dataset | Done | [#34](https://github.com/BIbash09/Canadian-Aviation-Risk-Intelligence/issues/34); [PR #55](https://github.com/BIbash09/Canadian-Aviation-Risk-Intelligence/pull/55) |
| RQ2 context labels and evaluation freeze | Done | [#35](https://github.com/BIbash09/Canadian-Aviation-Risk-Intelligence/issues/35); [PR #57](https://github.com/BIbash09/Canadian-Aviation-Risk-Intelligence/pull/57) |
| RQ1a exploratory analysis | Done | [#38](https://github.com/BIbash09/Canadian-Aviation-Risk-Intelligence/issues/38); [PR #54](https://github.com/BIbash09/Canadian-Aviation-Risk-Intelligence/pull/54), [PR #61](https://github.com/BIbash09/Canadian-Aviation-Risk-Intelligence/pull/61) |
| RQ1b Bird seasonality model | Done | [#39](https://github.com/BIbash09/Canadian-Aviation-Risk-Intelligence/issues/39); [PR #62](https://github.com/BIbash09/Canadian-Aviation-Risk-Intelligence/pull/62), [PR #65](https://github.com/BIbash09/Canadian-Aviation-Risk-Intelligence/pull/65), [PR #75](https://github.com/BIbash09/Canadian-Aviation-Risk-Intelligence/pull/75) |
| RQ2 accident-status classification | Done; rerun on the shared database | [#40](https://github.com/BIbash09/Canadian-Aviation-Risk-Intelligence/issues/40); [PR #58](https://github.com/BIbash09/Canadian-Aviation-Risk-Intelligence/pull/58), [PR #63](https://github.com/BIbash09/Canadian-Aviation-Risk-Intelligence/pull/63) |
| RQ3 monitoring model | Done | [#41](https://github.com/BIbash09/Canadian-Aviation-Risk-Intelligence/issues/41); [PR #67](https://github.com/BIbash09/Canadian-Aviation-Risk-Intelligence/pull/67) |
| Power BI dashboard (four pages, reconciled with SQL) | Done | [#42](https://github.com/BIbash09/Canadian-Aviation-Risk-Intelligence/issues/42); [PR #68](https://github.com/BIbash09/Canadian-Aviation-Risk-Intelligence/pull/68) |
| Report sections 3, 4, 6 and 9 | Merged | [#44](https://github.com/BIbash09/Canadian-Aviation-Risk-Intelligence/issues/44), [#45](https://github.com/BIbash09/Canadian-Aviation-Risk-Intelligence/issues/45); [PR #59](https://github.com/BIbash09/Canadian-Aviation-Risk-Intelligence/pull/59), [PR #65](https://github.com/BIbash09/Canadian-Aviation-Risk-Intelligence/pull/65), [PR #71](https://github.com/BIbash09/Canadian-Aviation-Risk-Intelligence/pull/71), [PR #64](https://github.com/BIbash09/Canadian-Aviation-Risk-Intelligence/pull/64), [PR #72](https://github.com/BIbash09/Canadian-Aviation-Risk-Intelligence/pull/72) |
| Report sections 2 and 5 | Merged | [#43](https://github.com/BIbash09/Canadian-Aviation-Risk-Intelligence/issues/43); [PR #72](https://github.com/BIbash09/Canadian-Aviation-Risk-Intelligence/pull/72) |
| Report sections 1, 7 and 8 | Merged | [#46](https://github.com/BIbash09/Canadian-Aviation-Risk-Intelligence/issues/46); [PR #73](https://github.com/BIbash09/Canadian-Aviation-Risk-Intelligence/pull/73) |
| Recommendation memo | Done | [#47](https://github.com/BIbash09/Canadian-Aviation-Risk-Intelligence/issues/47); [PR #64](https://github.com/BIbash09/Canadian-Aviation-Risk-Intelligence/pull/64) |
| Status documents | This pull request | [#37](https://github.com/BIbash09/Canadian-Aviation-Risk-Intelligence/issues/37) |
| Reproducibility check from a fresh clone | Done | [#48](https://github.com/BIbash09/Canadian-Aviation-Risk-Intelligence/issues/48); [PR #75](https://github.com/BIbash09/Canadian-Aviation-Risk-Intelligence/pull/75) |
| Final report | In review | [#49](https://github.com/BIbash09/Canadian-Aviation-Risk-Intelligence/issues/49); [PR #76](https://github.com/BIbash09/Canadian-Aviation-Risk-Intelligence/pull/76) |
| Presentation slides | Pending | [#50](https://github.com/BIbash09/Canadian-Aviation-Risk-Intelligence/issues/50) |
| Close Sprint 2 and release v1.0 | Pending | [#51](https://github.com/BIbash09/Canadian-Aviation-Risk-Intelligence/issues/51) |

Main results are in `reports/sections/` and `reports/recommendation_memo.md`; the [rubric checklist](docs/rubric_checklist.md) maps each criterion to its evidence and remaining gap.

## The decision we support

Aviation analysts need an interpretable way to investigate reported occurrence patterns and identify airport-category periods that warrant closer review. We will build a reproducible workflow that integrates CADORS records, examines patterns and recorded accident status, and evaluates unusual reporting levels relative to historical expectations.

CADORS reports are preliminary and may change. High occurrence counts do not establish higher underlying safety risk. Classification concerns recorded accident status among reported occurrences; it does not predict the accident probability of an ordinary flight. Flags are prompts for investigation.

## Research questions

| Question | Core approach | Intended output |
| --- | --- | --- |
| RQ1: How do reports vary by time, place, and category? | EDA, seasonal count analysis, limited category co-occurrence | Reconciled trends and interpretable seasonal effects |
| RQ2: Which eligible characteristics are associated with recorded accident status, and how well do they classify later reported occurrences? | Dummy baseline and logistic regression, subject to target and timing checks | Association estimates and honest out-of-time evaluation |
| RQ3: Which airport-category-months have unusually high reporting levels, and how stable and manageable are the flags? | Seasonal benchmark, count-model prediction limits, rolling historical evaluation | Review queue with expected counts, uncertainty, and explanations |

Clustering, large model searches, and standalone long-range forecasts are optional extensions. Study years, keys and class frequencies were verified by profiling (`docs/data_quality_initial.md`) and fixed in `agile/decision_log.md`.

## Start here

1. Read [project scope](docs/project_scope.md), [feedback response](docs/feedback_response.md), the [Sprint 1 plan](agile/sprint_01/plan.md) and the [Sprint 2 plan](agile/sprint_02/plan.md).
2. Follow [CONTRIBUTING.md](CONTRIBUTING.md) to create a branch and work through a reviewed pull request.
3. Set up Python with the commands below.
4. Download the official source files using [data/README.md](data/README.md). Keep raw files out of Git.
5. Complete the [initial data-quality worksheet](docs/data_quality_initial.md) before selecting joins or features.

## Local setup

Use Python 3.12 for the initial team environment. Run commands from the repository root.

```bash
git clone https://github.com/BIbash09/Canadian-Aviation-Risk-Intelligence.git
cd Canadian-Aviation-Risk-Intelligence
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements-lock.txt
python -m pip check
python -m jupyterlab
```

On Windows PowerShell, replace environment creation and activation with:

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
```

Install the reviewed lockfile with `python -m pip install -r requirements-lock.txt` ([PR #29](https://github.com/BIbash09/Canadian-Aviation-Risk-Intelligence/pull/29)). Do not overwrite it from unrelated environments.

The analyses read a PostgreSQL database built by `scripts/load_staging.py` and `sql/01`–`sql/05` (see `docs/sql_integration.md`). The Power BI dashboard is documented in `powerbi/README.md`; the `.pbix` file is shared in the team folder, not in Git.

## Repository guide

| Path | Purpose |
| --- | --- |
| `data/` | Source instructions, manifest, and ignored local downloads |
| `scripts/` | Small reproducible utilities: source-file registration and loading the snapshot into PostgreSQL |
| `sql/` | PostgreSQL staging checks, core tables with keys, analytics datasets and reconciliation (see `docs/sql_integration.md`) |
| `notebooks/` | Profiling (01), RQ1a EDA (02), RQ1b seasonality (03), RQ2 classification (04), RQ3 monitoring (05) |
| `docs/` | Scope, data quality, evaluation design, feedback and rubric evidence |
| `agile/` | Backlog, sprint plan, decisions, risks, and definition of done |
| `.github/` | Task forms and pull request template |
| `powerbi/` | Dashboard documentation and page screenshots |
| `reports/` | Report sections, figures, tables and recommendation memo |

## Team responsibilities

Leads follow the submitted proposal. Reviewer assignments rotate; GitHub identities for teammates must be confirmed before invitations or assignments.

| Member | Lead area |
| --- | --- |
| Bibash Gautam | Acquisition, preparation, integration, SQL |
| Bishal Dahal | EDA, seasonality, statistical interpretation |
| Milan Lamsal | Classification and monitoring evaluation |
| Atish Gurung | Dashboard, communication, recommendations |

All members contribute to documentation, reviews, interpretation, and presentation. Planned responsibilities are not evidence of completed contributions.

## Timeline

The submitted plan uses eight weekly sprints from October 12 to December 4, 2026. Setup actually begins here on October 16; unfinished Week 1 tasks carry forward transparently.

| Week | Dates | Milestone |
| --- | --- | --- |
| 1 | Oct 12-16 | Scope, setup, source inventory and feasibility |
| 2 | Oct 19-23 | Full profiling, keys and cleaning rules |
| 3 | Oct 26-30 | Validated integration and analytical datasets |
| 4 | Nov 2-6 | EDA, seasonality, frozen evaluation design |
| 5 | Nov 9-13 | Classification and monitoring baselines |
| 6 | Nov 16-20 | Robustness checks and model freeze |
| 7 | Nov 23-27 | Dashboard, reconciliation and recommendations |
| 8 | Nov 30-Dec 4 | Report, presentation and reproducibility review |
| Actual | Nov 19-30 | Sprint 2: analyses, dashboard, report sections and memo; work finished November 30 ([Sprint 2 plan](agile/sprint_02/plan.md)) |

The team finished on November 30, four days before the end of Week 8 in the submitted plan.

## Sources and responsible use

- [Transport Canada CADORS catalogue](https://open.canada.ca/data/en/dataset/a348c1d1-2392-4595-b5e2-c6a244a7e87f)
- [Transport Canada CADORS manual](https://tc.canada.ca/en/aviation/aviation-publications/civil-aviation-daily-occurrence-reporting-system-cadors-manual-tp-4044)
- [Open Government Licence - Canada](https://open.canada.ca/en/open-government-licence-canada) - confirm the licence on each downloaded resource.

University instructions, the submitted proposal, the supplied seven-criterion rubric, and the instructor's six feedback points govern the project. The rubric totals 70 points; the [rubric checklist](docs/rubric_checklist.md) tracks evidence rather than promising marks.

The repository uses the existing [MIT licence](LICENSE). Source datasets retain their own licences and attribution requirements; the code licence does not relicense third-party data. The repository remains private.

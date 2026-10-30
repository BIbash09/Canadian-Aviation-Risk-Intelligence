# Canadian Aviation Operational Risk Intelligence

**Group 5 | Master of Data Analytics | DAMO 699 Capstone**

Patterns, accident-status classification, and unusual reporting levels in Canada's Civil Aviation Daily Occurrence Reporting System (CADORS).

## Project status

Initial repository setup, prepared on **October 16, 2026 (America/Toronto)**. Eight [Week 1 issues](https://github.com/BIbash09/Canadian-Aviation-Risk-Intelligence/issues) are live. The setup files are submitted for teammate review before merging. Data acquisition, schema verification, modelling, and dashboard development are pending. This repository does not contain analytical findings or completed peer reviews.

See the [product backlog](agile/product_backlog.md) and [setup status](docs/setup_status.md) for completed setup work and remaining actions.

## The decision we support

Aviation analysts need an interpretable way to investigate reported occurrence patterns and identify airport-category periods that warrant closer review. We will build a reproducible workflow that integrates CADORS records, examines patterns and recorded accident status, and evaluates unusual reporting levels relative to historical expectations.

CADORS reports are preliminary and may change. High occurrence counts do not establish higher underlying safety risk. Classification concerns recorded accident status among reported occurrences; it does not predict the accident probability of an ordinary flight. Flags are prompts for investigation.

## Research questions

| Question | Core approach | Intended output |
| --- | --- | --- |
| RQ1: How do reports vary by time, place, and category? | EDA, seasonal count analysis, limited category co-occurrence | Reconciled trends and interpretable seasonal effects |
| RQ2: Which eligible characteristics are associated with recorded accident status, and how well do they classify later reported occurrences? | Dummy baseline and logistic regression, subject to target and timing checks | Association estimates and honest out-of-time evaluation |
| RQ3: Which airport-category-months have unusually high reporting levels, and how stable and manageable are the flags? | Seasonal benchmark, count-model prediction limits, rolling historical evaluation | Review queue with expected counts, uncertainty, and explanations |

Clustering, large model searches, and standalone long-range forecasts are optional extensions. Dataset fields, study years, keys, and class frequencies remain unverified.

## Start here

1. Read [project scope](docs/project_scope.md), [feedback response](docs/feedback_response.md), and [Week 1 plan](agile/sprint_01/plan.md).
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
python -m pip install -r requirements.txt
python -m pip check
python -m pip freeze > requirements-lock.txt
python -m jupyterlab
```

On Windows PowerShell, replace environment creation and activation with:

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
```

The initial dependency list is intentionally not a tested lockfile. The first member to verify installation should propose `requirements-lock.txt` in a pull request, with the Python version and platform recorded. Other members then install that reviewed lockfile. Do not overwrite it from unrelated environments.

PostgreSQL is planned for validated integration. Confirm access to a Windows environment for Power BI Desktop before dashboard work. No database schema or dashboard is included yet.

## Repository guide

| Path | Purpose |
| --- | --- |
| `data/` | Source instructions, manifest, and ignored local downloads |
| `scripts/` | Small reproducible utilities: source-file registration and loading the snapshot into PostgreSQL |
| `sql/` | PostgreSQL staging checks, core tables with keys, analytics datasets and reconciliation (see `docs/sql_integration.md`) |
| `notebooks/` | Profiling conventions; notebooks follow after source inspection |
| `docs/` | Scope, data quality, evaluation design, feedback and rubric evidence |
| `agile/` | Backlog, sprint plan, decisions, risks, and definition of done |
| `.github/` | Task forms and pull request template |

Create `sql/`, model code, tests, dashboard files, reports, and slides when their work begins. Avoid empty scaffolding for every possible method.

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

## Sources and responsible use

- [Transport Canada CADORS catalogue](https://open.canada.ca/data/en/dataset/a348c1d1-2392-4595-b5e2-c6a244a7e87f)
- [Transport Canada CADORS manual](https://tc.canada.ca/en/aviation/aviation-publications/civil-aviation-daily-occurrence-reporting-system-cadors-manual-tp-4044)
- [Statistics Canada aircraft movements, Table 23-10-0303-01](https://www150.statcan.gc.ca/n1/en/catalogue/2310030301) - conditional denominator source; coverage must match.
- [Open Government Licence - Canada](https://open.canada.ca/en/open-government-licence-canada) - confirm the licence on each downloaded resource.

University instructions, the submitted proposal, the supplied seven-criterion rubric, and the instructor's six feedback points govern the project. The rubric totals 70 points; the [rubric checklist](docs/rubric_checklist.md) tracks evidence rather than promising marks.

The repository uses the existing [MIT licence](LICENSE). Source datasets retain their own licences and attribution requirements; the code licence does not relicense third-party data. The repository remains private.

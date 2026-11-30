# Figure Review Tracker

**Check every figure in a report against its source data, track where each figure stands, and draft clear feedback to the person who owns it.**

Built for the review step of a long technical report: many figures, many owners, deadlines, and a need to be sure every number on the page matches the data. The demo reviews five real figures of AI benchmark results built from [Epoch AI](https://epoch.ai/benchmarks) data.

![Tracker](docs/tracker.png)

---

## Table of contents

- [What it checks](#what-it-checks)
- [What it produces](#what-it-produces)
- [The demo](#the-demo)
- [Quick start](#quick-start)
- [Adding a figure](#adding-a-figure)
- [Data](#data)
- [Project structure](#project-structure)
- [Credits and license](#credits-and-license)

---

## What it checks

Each submitted figure is a JSON file with the values it plots plus its title, axis labels and caption (the format [eval-figure-kit](https://github.com/dushyanttvaishnaw-cell/eval-figure-kit) exports). The tracker compares it with the figure's source CSV.

| Check | Severity | Example from the demo |
|---|---|---|
| Every plotted value equals the source at the stated precision | blocker | `GPT-5 (high), GPQA Diamond: the chart shows score_pct = 82.6, but the source file has 86.2.` |
| No source rows missing from the chart, no extra points | blocker | `The source file has Anthropic (2025-09-29), but it is not in the chart.` |
| Written claims hold in the data | blocker | `The claim "Every 2026 model scored above 90%" does not hold in the data (6 of 14 values are at or below 90, lowest is 85.4).` |
| Every percentage in the caption appears in the data, or is listed as a method or threshold | question | `The caption quotes 90%, which does not match any value in the source data.` |
| Title present; axis labels present and include units | blocker / question | `The y label "Best score to date" has no unit.` |
| Caption starts with "Figure N." | note | |

Claim types: `max` and `min` (one item is highest or lowest in every group), `all_above` (every value is over a threshold), `all_less` (one column is below another in every row), and `increasing` (values rise at every step within each group). A claim marked `only_if_stated` is checked only when the figure's title or caption actually makes it.

## What it produces

```
out/
  tracker.html      status board: owner, status, due date, days since last contact, open issues
  tracker.csv       the same data for a spreadsheet
  followups.md      who to chase today (no reply in N days, or due within 2 days)
  feedback/*.md     a ready-to-send note per figure, with numbered questions
```

Example note (from the demo):

```
Subject: Figure 1 review: 1 item before sign-off (GPT-5 (high) scores highest of these five models on all three tests)

Hi Priya,

I checked "GPT-5 (high) scores highest of these five models on all three tests" against
data/figures/fig1_scores_with_ci.csv. 1 item needs a change before it can go in the report.
Could you help with these?

1. Which value is correct for GPT-5 (high), GPQA Diamond: 82.6 (chart) or 86.2 (source)?
   What I found: GPT-5 (high), GPQA Diamond: the chart shows score_pct = 82.6, but the source file has 86.2.

Could you reply by Wednesday, Dec 02? Once these are settled I'll update the figure and mark it approved.
```

Every finding pairs a plain statement of what was found with a specific question, so the owner knows exactly what to answer.

## The demo

[`exported/`](exported/) holds five real figures exactly as eval-figure-kit exported them from Epoch AI data. [`scripts/make_submissions.py`](scripts/make_submissions.py) copies them into [`submissions/`](submissions/) and plants realistic mistakes in three:

| Figure | Planted mistake | Caught as | Result |
|---|---|---|---|
| 1. Five models on three tests | One score typed 82.6 instead of 86.2 | `value_mismatch` | needs changes |
| 2. Best GPQA score over time | One data point left out; y-axis label has no unit | `missing_row`, `units` | needs changes |
| 3. Compute vs. score | Caption claims every 2026 model scored above 90% | `claim`, `caption_number` | needs changes |
| 4. Best score by company and year | None | | approved |
| 5. Reasoning settings | None | | approved |

The test suite also confirms that the five clean exports pass every check.

## Quick start

```bash
git clone https://github.com/dushyanttvaishnaw-cell/Figure-Review-Tracker.git
cd Figure-Review-Tracker
pip install -r requirements.txt

python -m figreview manifest.yaml --today 2026-11-30
pytest -q                                   # 11 tests
```

```
Figure 1 fig1_scores_with_ci    needs_changes      1 issue  -> follow up: No reply in 6 days
Figure 2 fig2_frontier_over_time needs_changes      2 issues  -> follow up: No reply in 3 days
Figure 3 fig3_compute_vs_score  needs_changes      2 issues  -> follow up: No reply in 10 days
Figure 4 fig4_best_by_org_year  approved           0 issues
Figure 5 fig5_reasoning_effort  approved           0 issues
```

Leave out `--today` to use today's date.

## Adding a figure

Add an entry to [`manifest.yaml`](manifest.yaml):

```yaml
- id: my_figure
  owner: Researcher name
  status: in_review
  due: 2026-12-10
  last_contact: 2026-11-30
  source: data/figures/my_figure.csv     # the data the figure should show
  submitted: submissions/my_figure.json  # plotted values + title, labels, caption
  keys: [model, benchmark]               # columns that identify a row
  values: [score_pct]                    # columns to compare
  decimals: 1                            # precision shown in the figure
  caption_allow: [95]                    # caption numbers that are methods, not data
  claims:
    - {type: max, column: score_pct, group_by: benchmark, entity_col: model, entity: GPT-5 (high),
       text: "GPT-5 (high) scores highest on every test"}
```

## Data

- **Source:** Epoch AI, [Capabilities & benchmarking](https://epoch.ai/benchmarks), downloaded November 29, 2026. Trimmed snapshot in [`data/epoch/`](data/epoch/), described in [`data/epoch/SOURCE.md`](data/epoch/SOURCE.md).
- **Figure data:** [`data/figures/`](data/figures/), built from the snapshot by eval-figure-kit's `prepare_figure_data.py`.
- **Owner names** in the manifest are placeholders.

## Project structure

```
figreview/
  checks.py        value, row, caption-number, claim and label checks
  tracker.py       runs the review; writes tracker, follow-ups and feedback drafts
manifest.yaml      figures, owners, status, dates and what to check
exported/          clean figure exports from eval-figure-kit
submissions/       the demo submissions, with planted mistakes
data/              Epoch AI snapshot and per-figure source CSVs
scripts/make_submissions.py   plants the demo mistakes
tests/             pytest suite
.github/workflows/review.yml  runs tests + the review on every push
```

## Credits and license

- **Data:** Epoch AI, "Capabilities & benchmarking", https://epoch.ai/benchmarks, CC BY 4.0.
- **Code:** MIT License. See [LICENSE](LICENSE).

Companion projects: [eval-figure-kit](https://github.com/dushyanttvaishnaw-cell/eval-figure-kit) builds these figures, and [eval-report-d3](https://github.com/dushyanttvaishnaw-cell/Uncertainty-in-R) shows them as an interactive report.

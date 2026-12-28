# Contributing guide

This guide applies to every member of AI in Finance, Group 3.

## Before starting

1. Clone the repository.
2. Create the Python environment from the repository root:

   ```powershell
   uv venv
   .venv\Scripts\Activate.ps1
   uv pip install pandas numpy matplotlib yfinance notebook
   ```

3. Make a short-lived branch for your task.

## Branches

Use a focused branch name:

- `data-samrudh`
- `validation-jatin`
- `clean-abhishek`
- `metrics-samrudh`
- `drawdowns-shreyas`
- `summary-tanishq`

## Code ownership

- **Samrudh (leader):** owns `03_metrics.ipynb`, metrics-table integration, repository validation, role coordination, and final submission.
- **Jatin:** owns post-30 December data validation, requirements, README data documentation, and backup leadership; Jatin is not assigned any critical first-three-day blocking work.
- **Abhishek:** owns `02_clean.ipynb`, alignment, cleaning validation, and touched-row documentation.
- **Samala:** owns `04_drawdowns.ipynb`, deepest-fall detection, recovery-time calculations, and `results/drawdown_curves.png`.
- **Tanishq:** owns summary aggregation/export, `summary.pdf`, demo visuals, and final chart formatting.

When a notebook depends on another person's output, use the documented CSV path in `data/` or `results/` rather than sharing state through open notebook variables.

## Member task checklist

### Samrudh Sangalad

- [ ] Coordinate the repository, role split, and halfway updates.
- [ ] Create or maintain `03_metrics.ipynb`.
- [ ] Calculate yearly average returns, annualized volatility, maximum drawdown, best day, and worst day.
- [ ] Produce and validate `results/metrics_table.csv`.
- [ ] Run the metrics notebook after Abhishek's cleaning notebook.
- [ ] Review Jatin's data and Abhishek's cleaning work.
- [ ] Coordinate the fresh-copy run and final email submission.

### Jatin Gautam

- [ ] Begin work on 30 December after confirming the temporary data handoff.
- [ ] Review `01_get_data.ipynb` and add reproducible data-validation checks.
- [ ] Verify the eight NSE stocks plus `^NSEI` use adjusted prices and the 2016-2025 date range.
- [ ] Check row counts, date ranges, missing tickers, duplicate dates, and invalid prices.
- [ ] Preserve and document the raw data location.
- [ ] Maintain `requirements.txt` and verify setup from a fresh environment.
- [ ] Document the data source, download assumptions, and rerun instructions in the README.
- [ ] Act as backup leader and review Tanishq's summary data integration.

### Abhishek Singh Rajput

- [ ] Create `02_clean.ipynb`.
- [ ] Check missing values, duplicate rows, non-positive prices, and unusual jumps.
- [ ] Align all instruments to one Nifty-based trading-date index.
- [ ] Apply only documented cleaning rules.
- [ ] Produce `data/cleaned_prices.csv`.
- [ ] Record touched-row counts for every cleaning action.
- [ ] Verify unique dates, positive prices, complete columns, and one consistent adjusted-price source.
- [ ] Review Samala's peak, bottom, and recovery logic.

### Samala Shreyas

- [ ] Create `04_drawdowns.ipynb`.
- [ ] Calculate drawdowns as the price divided by its running peak, minus one.
- [ ] Find each instrument's maximum and three deepest separate falls.
- [ ] Record peak date, bottom date, fall size, and trading days to recovery.
- [ ] Write `results/deepest_falls.csv`.
- [ ] Produce `results/drawdown_curves.png`.
- [ ] Mark recovery periods as `not yet` only when no later close exceeds the old peak.
- [ ] Verify Samrudh's metrics outputs against the cleaned CSV.

### Tanishq Shivram

- [ ] Create the summary-chart/export workflow.
- [ ] Prepare the key chart and key number from verified results.
- [ ] Create one A4 `summary.pdf` with Question, Data, Method, Result, Where it fails, and What we would do next.
- [ ] Keep chart labels and colours legible for printing and a 5-minute demo.
- [ ] Prepare the demo timing: 1 minute question, 2 minutes method/result, 1 minute failure, 1 minute questions.
- [ ] Review Jatin's README data description for consistency.

Do not commit directly to `main` unless Samrudh, as leader, explicitly assigns that.

## Commit expectations

- Commit with the GitHub account belonging to the person who did the work.
- Make small commits tied to one change.
- Use descriptive messages, for example:
  - `Download adjusted NSE daily prices`
  - `Remove duplicate cleaning rows`
  - `Add maximum drawdown metrics`
- Include what changed and why if the change is not obvious.
- Do not commit `.venv`, editor settings, temporary notebooks, API keys, personal data, or private information.

## Pull requests

1. Push your branch and open a pull request.
2. Give the PR a clear title and one-line summary.
3. Request a review from at least one other member.
4. In the PR description, list the commands and data checks run.
5. Do not merge your own PR without a review.

## Notebook and code standards

- Number files by run order: `01_get_data`, `02_clean`, `03_metrics`, and `04_drawdowns`.
- Use a fixed date range and explicit ticker list.
- Use adjusted close prices.
- Restart and run notebooks top to bottom before opening a pull request.
- Save only reproducible outputs in `data/` and `results/`.
- Avoid hard-coded absolute paths. Resolve paths relative to the repository.
- Add short comments only where the calculation or cleaning choice would otherwise be unclear.
- For any code generated with AI, keep a separate line in the PR and README's AI-use section.

## Data and cleaning rules

- Keep raw downloaded data separate from cleaned data.
- Never overwrite a source CSV unless it is intentionally part of the pipeline.
- Align stocks to shared trading dates.
- Check missing values, duplicate rows, non-positive prices, and sudden split or bonus jumps.
- Record every cleaning fix and the number of affected rows in the README or the agreed cleaning log.
- If a ticker has bad data, document why and replace it with another Indian energy stock. Keep the replacement in the README and files.

## Required outputs

Every implementation branch must preserve these final paths:

- `data/cleaned_prices.csv`
- `results/metrics_table.csv`
- `results/drawdown_curves.png`
- `results/deepest_falls.csv`
- `summary.pdf`

Do not leave intermediate result files in `results/` unless they are documented and useful.

## Final verification

Before final submission:

- one member who did not write the code runs the project from a fresh copy;
- the run follows only the README;
- all four required deliverables are present;
- each team member can explain their code and every reported number;
- all cleaning fixes and AI use are documented;
- the leader verifies the repository link and final summary sentence.

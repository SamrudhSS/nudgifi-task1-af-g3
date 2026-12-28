# NudgiFi Task 1 - AI in Finance, Group 3

Energy: **How deep were the big falls, and how long was recovery?**

This repository contains the team's 10-year returns and volatility analysis for 8 Indian energy stocks and the Nifty 50.

## Team

| Role | Member | Primary code responsibility |
|---|---|---|
| Leader | Samrudh Sangalad | Own `03_metrics.ipynb`, metrics integration, repository verification, and final submission |
| Backup leader | Jatin Gautam | Own post-30 December data validation, requirements, data documentation, and backup leadership |
| Member | Abhishek Singh Rajput | Own `02_clean.ipynb`, cleaning validation, and the cleaning log |
| Member | Samala Shreyas | Own `04_drawdowns.ipynb`, deepest-fall analysis, and drawdown chart |
| Member | Tanishq Shivram | Own summary data aggregation, one-page summary, chart export, and demo visuals |

Jatin is unavailable for active code work until 30 December 2026 because of exams. Samrudh owns temporary repository/data bootstrap until then; Jatin starts with validation and documentation rather than a critical first-three-day task.

## Task overview

- Download daily NSE prices for 1 January 2016 through 31 December 2025.
- Stocks: `RELIANCE.NS`, `ONGC.NS`, `NTPC.NS`, `POWERGRID.NS`, `BPCL.NS`, `IOC.NS`, `GAIL.NS`, `COALINDIA.NS`.
- Benchmark: `^NSEI` (Nifty 50).
- Use split-, bonus-, and dividend-adjusted prices.
- Preserve the raw download and align all series to the Nifty trading calendar.
- Measure daily returns, yearly average returns, annualized volatility, maximum drawdown, best day, and worst day.
- Identify the three deepest drawdowns for every instrument and compare recovery time with the Nifty.

## Deadline plan

| Dates | Work |
|---|---|
| 28-29 Dec | Repository setup and data download |
| 29-31 Dec | Cleaning, alignment, and documented fixes |
| 31 Dec-3 Jan | Metrics and drawdown calculations |
| 4-7 Jan | Three-deepest-falls analysis and chart |
| 7-8 Jan | README, fresh-machine run check, and summary |
| 10 Jan, 11:59 pm IST | Group leader submission |

The leader will post the final work split in the group chat by the end of 28 December 2026. Jatin will remain lighter in the first week.

## Detailed code work distribution

See [member_work_distribution.md](member_work_distribution.md) for the complete owner, deadline, dependency, review, and acceptance checklist for every member. Jatin Gautam's work is intentionally reassigned from the initial 28-30 December critical path because he is unavailable for exams until 30 December.

The five work areas run in this dependency order:

```text
01_get_data.ipynb -> 02_clean.ipynb -> 03_metrics.ipynb
                                      04_drawdowns.ipynb -> summary.pdf
                                      04_drawdowns.ipynb -> results/drawdown_curves.png
                                      03_metrics.ipynb  -> results/metrics_table.csv
```

### Samrudh Sangalad - Leader

**Primary code:**

- Set up the repository's package and notebook conventions.
- Create or maintain `03_metrics.ipynb`.
- Load the shared cleaned prices from `data/cleaned_prices.csv`.
- Convert adjusted prices to daily percentage returns.
- Calculate yearly average returns for each instrument.
- Calculate annualized volatility as daily return standard deviation multiplied by `sqrt(252)`.
- Calculate maximum drawdown, best trading day, and worst trading day.
- Write `results/metrics_table.csv` in a documented, consistent column order.
- Add a final end-to-end validation that verifies required columns, no invalid numeric values, and exact date alignment.

**Coordinator work:**

- Post the leader decision and final role split in the group chat by 28 December.
- Maintain the backlog and resolve conflicting notebook changes.
- Post the 2 January halfway update: done, next, and blocked.
- Verify that every member has made commits from their own account.
- Coordinate the 8 January fresh-copy run and final submission.

**Deadline:** metrics scaffold and package conventions by 31 December; complete metrics and peer-review fixes by 3 January.

**Review responsibility:** review Jatin's data notebook and Abhishek's cleaning notebook before full metrics integration.

### Jatin Gautam - Backup Leader

Jatin is unavailable until 30 December 2026, so he will not own initial data acquisition or any task that blocks the first three days.

**Reassigned primary code:**

- Validate the temporary data handoff produced by Samrudh or Abhishek.
- Add assertions for ticker coverage, date coverage, adjusted prices, duplicates, and invalid values.
- Maintain `requirements.txt` and verify fresh-environment setup.
- Document data source and download assumptions in the README.
- Review Abhishek's cleaning counts and Tanishq's summary data source.

**Backup leader work:**

- Step in for Samrudh after 30 December if the leader is unavailable.
- Help unblock review or documentation issues.
- Assist with the fresh-copy run if needed.

**Deadline:** validation and documentation work begins on 30 December and must be ready for integration during 30 December-2 January.

**Review responsibility:** review Tanishq's summary chart/export code for data-column correctness.

### Abhishek Singh Rajput - Member

**Primary code:**

- Create `02_clean.ipynb`.
- Load the raw downloaded prices.
- Check and document missing cells/dates, duplicate rows, and zero or negative prices.
- Detect or inspect sudden jumps that may indicate an unadjusted split or bonus issue.
- Align every stock to common Nifty 50 trading dates without silently adding unrelated dates.
- Handle missing values using a documented, reproducible rule.
- Remove duplicate rows using a clearly stated key and keep-count.
- Produce `data/cleaned_prices.csv` with one date index and one instrument column per ticker.
- Record every fix, reason, instrument/column, and number of touched rows.
- Add assertions for one unique date index, strictly positive prices, complete instrument coverage, and no duplicate columns.

**Deadline:** cleaning and alignment code by 31 December; cleaning fixes finalised by 2 January.

**Review responsibility:** peer-review Samala's drawdown logic and help verify that bottom and peak dates correspond to the cleaned prices.

### Samala Shreyas - Member

**Primary code:**

- Create `04_drawdowns.ipynb`.
- Load `data/cleaned_prices.csv`.
- Calculate daily wealth and drawdown for each instrument:

  ```python
  running_peak = prices.cummax()
  drawdown = prices / running_peak - 1.0
  ```

- Compute maximum drawdown and each asset's three deepest separate falls.
- For every fall, identify the peak date, bottom date, fall percentage, and recovery status.
- Count trading days from the bottom to the first later date that returns to or above the old peak.
- Use `not yet` when no recovery occurs within the cleaned date range.
- Save `results/deepest_falls.csv` with the stock/instrument, rank, peak date, bottom date, drawdown size, and trading days to recovery.
- Plot and save `results/drawdown_curves.png`, with all stocks and the Nifty clear and readable.
- Produce a separate Nifty comparison or summary table for the report.

**Deadline:** initial drawdown curves by 4 January; final three-fall and recovery table by 7 January.

**Review responsibility:** peer-review Samrudh's metrics table and independently verify at least the deepest-fall result and one not-yet-recovered result.

### Tanishq Shivram - Member

**Primary code and output:**

- Create a short notebook or script for generating a combined summary chart if a notebook-only chart workflow is preferred.
- Combine key metrics and the most representative drawdown chart for `summary.pdf`.
- Prepare exactly one A4 summary page containing:
  - Question
  - Data
  - Method
  - Result with one chart and key number
  - Where it fails
  - What we would do next
- Export `summary.pdf` using a reproducible local command or script.
- Ensure the chart is legible in grayscale and at A4 print size.
- Prepare a 5-minute demo:
  - 1 minute: question
  - 2 minutes: method and result
  - 1 minute: limitations
  - 1 minute: questions
- Document demo talking points only after the underlying metrics and fall results are verified.

**Deadline:** summary draft and demo assets by 7 January; final PDF by 8 January.

**Review responsibility:** review Jatin's raw-data documentation and verify that the final README data-source description matches the actual notebook.

## Shared work and final handoff

Samrudh coordinates integration and provides the temporary data bootstrap. Abhishek cleans the data, Samrudh measures it, Jatin validates data/documentation after 30 December, Samala analyses recovery, and Tanishq communicates the result.

Everyone must be able to explain every stage of the pipeline and every number in the final results.

## Environment setup

[uv](https://docs.astral.sh/uv/) is used to create and manage the Python environment.

```powershell
# From the repository root
uv venv

# PowerShell
.venv\Scripts\Activate.ps1

# Install the planned project packages
uv pip install pandas numpy matplotlib yfinance notebook
```

If a policy blocks PowerShell activation, run commands directly through `.venv\Scripts\python.exe` instead.

The expected notebook and script layout is:

```text
notebooks/ or src/
  01_get_data.ipynb
  02_clean.ipynb
  03_metrics.ipynb
  04_drawdowns.ipynb
data/
  cleaned_prices.csv
results/
  metrics_table.csv
  drawdown_curves.png
  deepest_falls.csv
summary.pdf
requirements.txt
README.md
CONTRIBUTING.md
```

## Data source

Daily market data will be downloaded from Yahoo Finance through `yfinance`. The data is public. Record the access date, download settings, and license or terms applicable to Yahoo Finance/yfinance in this README. For a final submitted version, cite the exact download command or notebook cell used.

Save the raw download before cleaning. Never edit raw data in place.

## Cleaning log

Every cleaning action must record:

- the date and reason for the fix;
- the column and instrument affected;
- the number of rows touched; and
- whether the row was dropped, imputed, or adjusted.

Before submission, add the log to this README or link a clearly named file.

## Running the analysis

Run all numbered notebooks or scripts in order, or use the README command that will be added with the implementation.

A run from a fresh copy should use only this README and produce:

- `data/cleaned_prices.csv`
- `results/metrics_table.csv`
- `results/drawdown_curves.png`
- `results/deepest_falls.csv`

## Main question

The team will compare the severity of each instrument's worst declines with the Nifty 50 and report both maximum drawdown and recovery time in trading days. Recovery time is important because two equally deep falls can have very different investor experience and risk profiles.

## AI use

Before submission, complete this section with every AI tool used and the exact purpose. Example categories are data workflow, code debugging, chart code, and wording. The team must understand every line and verify every reported number against the generated data.

## Submission checklist

- [ ] Public GitHub repository: `nudgifi-task1-af-g3`
- [ ] Every team member added as a collaborator
- [ ] One-page `summary.pdf`
- [ ] Cleaned prices and all required result files
- [ ] Reproducible notebooks or scripts
- [ ] `requirements.txt` with package versions
- [ ] README with cleaning fixes and AI use
- [ ] Fresh-copy run completed by a member who did not write the code
- [ ] Leader submission email sent to `contact@nudgifi.com`

This is analysis practice, not investment advice. No real-money trading is involved.

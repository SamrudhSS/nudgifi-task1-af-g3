# Member Work Distribution

This document is the detailed code and coordination plan for AI in Finance, Group 3. Every team member can independently execute their assigned tasks and explain the results.

## Availability adjustment

Jatin Gautam is unavailable for active code work until 30 December 2026 because of exams. Therefore, Jatin is **not** assigned the initial data notebook or any work that is required to unblock the 28-30 December setup.

Before Jatin becomes available:

- Samrudh owns repository setup and coordination.
- Samrudh and Abhishek jointly provide temporary data acquisition coverage.
- Jatin begins on 30 December with his reassigned tasks.
- No deadline is moved solely because Jatin starts later.

Jatin may also provide only small asynchronous tasks before 30 December, such as answering questions or reviewing text, but not a blocking code responsibility.

## Delivery dependency chain

```text
Repository setup / temporary data download
    -> 01_get_data.ipynb
    -> 02_clean.ipynb
    -> 03_metrics.ipynb
    -> 04_drawdowns.ipynb
    -> metrics table + deepest-fall table + drawdown chart
    -> summary.pdf + demo
```

The output contract is more important than notebook ownership:

- Jatin/Samrudh temporary setup must produce raw price data or a clear handoff.
- Abhishek owns the cleaned shared dataset.
- Samrudh owns metrics.
- Samala owns drawdowns and recovery.
- Tanishq owns communication and the final summary.

## Samrudh Sangalad - Leader

### Availability

Available from 28 December.

### Primary code work

1. Create the repository structure and `.venv` setup conventions.
2. Create or maintain `03_metrics.ipynb`.
3. Temporarily help create `01_get_data.ipynb` so no work is blocked while Jatin is unavailable.
4. Use `yfinance` to download:
   - `RELIANCE.NS`
   - `ONGC.NS`
   - `NTPC.NS`
   - `POWERGRID.NS`
   - `BPCL.NS`
   - `IOC.NS`
   - `GAIL.NS`
   - `COALINDIA.NS`
   - `^NSEI`
5. Preserve downloaded raw data before cleaning.
6. Load `data/cleaned_prices.csv` after Abhishek completes cleaning.
7. Convert adjusted prices to daily percentage returns.
8. Calculate yearly average returns.
9. Calculate annualized volatility as daily standard deviation multiplied by `sqrt(252)`.
10. Calculate maximum drawdown, best day, and worst day.
11. Write `results/metrics_table.csv` with documented columns.
12. Validate the metrics against row counts, date ranges, and numeric ranges.
13. Review Jatin's late-stage validation work and his README/repository checks.

### Coordination work

- Post the leader's final role split in the group chat by 28 December.
- Make and close decisions when work overlaps.
- Post the 2 January halfway update with done, next, and blocked.
- Verify each member has committed from their own GitHub account.
- Coordinate the 8 January fresh-copy run.
- Send the final submission email and attach `summary.pdf`.

### Deadlines

- 28-29 December: repository structure and temporary data acquisition.
- 29-31 December: hand off the raw dataset and cleaning inputs.
- 31 December-3 January: metrics implementation.
- 8 January: full-run review and submission readiness.

### Acceptance checks

- Every ticker and the Nifty use the requested date range.
- Raw data is untouched and separately stored.
- Metrics contain no missing or invalid values.
- Final metrics exactly correspond to the cleaned dataset.
- All numbered notebooks run in order from a fresh environment.

## Jatin Gautam - Backup Leader

### Availability

Available for code work from 30 December 2026.

### Reassigned primary work

Jatin will not own initial data download or another critical first-three-day blocking task.

1. Create or maintain a `01_environment_and_validation.ipynb` or small Python validation script **only after the data handoff exists**.
2. Review and improve `01_get_data.ipynb` without changing it during Samrudh's active download.
3. Add assertions for:
   - exact ticker list;
   - date coverage;
   - adjusted-price column selection;
   - duplicate dates;
   - duplicate ticker columns;
   - non-positive prices;
   - empty or missing downloads.
4. Create the notebook rerun instructions or a helper module for shared download validation.
5. Add a short "Data and source" section to the README.
6. Maintain `requirements.txt` and verify package pins after the environment is working.
7. Review raw/cleaned row-count differences and help Abhishek explain every cleaning fix.
8. Act as backup leader and lead a workstream if Samrudh is unavailable.
9. Review Tanishq's summary chart and confirm that it uses verified CSV output.

Jatin may retain limited ownership of initial data documentation, but the actual first download remains assigned to Samrudh or Abhishek.

### Deadlines

- 30 December: confirm availability and inspect the temporary download handoff.
- 30-31 December: validate data and document run assumptions.
- 1-2 January: maintain requirements and cleaning documentation.
- 3-7 January: conduct review and fix validation issues.

### Acceptance checks

- Validation is reproducible with no manual notebook edits.
- Requirements include all package versions needed for a fresh run.
- README setup and run commands match commands Jatin verified locally.
- Jatin can explain the source, adjusted-price choice, and data validation logic.

## Abhishek Singh Rajput - Member

### Availability

Available from 28 December.

### Primary code work

Abhishek owns the cleaning pipeline and can begin after Samrudh produces or has a temporary raw download.

1. Create `02_clean.ipynb`.
2. Load raw downloaded adjusted prices.
3. Inspect missing values, duplicate rows, duplicate columns, and zero or negative prices.
4. Inspect sudden jumps that may require a split or bonus explanation.
5. Align the stocks to the Nifty 50's common trading dates.
6. Choose and document a reproducible missing-value rule.
7. Remove duplicate dates only using a documented key.
8. Reject or replace invalid price values using a rule that is visible in the notebook.
9. Produce `data/cleaned_prices.csv`.
10. Record a cleaning log with:
    - fix date;
    - column or instrument;
    - reason;
    - rows touched;
    - drop, fill, or adjust action.
11. Add assertions for:
    - unique dates;
    - no duplicate columns;
    - strictly positive prices;
    - complete ticker coverage;
    - consistent date index.
12. If a ticker is unusable, document the reason and replace it with another Indian energy stock.

### Deadlines

- 29-31 December: cleaning notebook and first cleaned CSV.
- 31 December-2 January: resolve Nifty alignment and data-quality issues.
- 3 January: final cleaning handoff to Samrudh and Samala.

### Acceptance checks

- The cleaned CSV has one date column/index and one column per instrument.
- Every cleaning decision has a touched-row count.
- Samrudh and Samala can load the file without extra manual steps.
- A fresh rerun reproduces byte-consistent data values.

### Peer review

- Review Samala's peak/bottom definition and recovery-day count.

## Samala Shreyas - Member

### Availability

Available from 28 December.

### Primary code work

1. Create `04_drawdowns.ipynb`.
2. Wait for `data/cleaned_prices.csv`.
3. Calculate the running peak for every instrument.
4. Calculate drawdown as `price / running_peak - 1`.
5. Identify maximum drawdown and the three deepest separate drawdown episodes.
6. Determine:
   - peak date;
   - bottom date;
   - fall percentage;
   - recovery date or `not yet`.
7. Count trading days from the bottom date to the first later date at or above the old peak.
8. Produce `results/deepest_falls.csv`.
9. Produce `results/drawdown_curves.png`.
10. Add a clear Nifty curve and a readable stock legend.
11. Independently compare the Nifty's deep falls with the stock results.
12. Add assertions for:
   - sorted dates;
   - no drawdowns above zero;
   - bottom after or equal to peak;
   - consistent trading-day counts.

### Deadlines

- 31 December-4 January: drawdown implementation and initial chart.
- 4-7 January: three-deepest-falls table and Nifty comparison.
- 7 January: final review and chart handoff.

### Acceptance checks

- Three fall records are ranked separately and consistently.
- Recovery uses trading days, not calendar days.
- `not yet` is used only when no later close reaches the old peak.
- Chart and CSV use exact dates and values from the cleaned dataset.

### Peer review

- Review Samrudh's metrics table independently.
- Verify at least one deepest fall and one `not yet` recovery against the raw cleaned prices.

## Tanishq Shivram - Member

### Availability

Available from 28 December.

### Primary code work

1. Prepare a chart and summary export workflow.
2. Wait for finalized `metrics_table.csv`, `deepest_falls.csv`, and `drawdown_curves.png`.
3. Select one key chart and one key number for the one-page summary.
4. Keep chart labels, colours, and line widths readable in print and grayscale.
5. Create exactly one A4 `summary.pdf` containing:
   - Question
   - Data
   - Method
   - Result
   - Where it fails
   - What we would do next
6. Export the PDF using a reproducible command or script.
7. Prepare the 5-minute demo:
   - 1 minute: question
   - 2 minutes: method and result
   - 1 minute: limitations
   - 1 minute: questions
8. Prepare short speaker notes for Samrudh and at least one participating member.
9. Verify all printed numbers against CSV files.

### Deadlines

- 28-3 January: prepare demo and PDF structure.
- 4-7 January: create the draft summary and chart.
- 7-8 January: finalize `summary.pdf`.

### Acceptance checks

- PDF is exactly one A4 page.
- One chart and one key result appear in the Result section.
- All data-source and method statements match the actual notebooks.
- The PDF and demo contain no investment recommendation or real-trading claim.

### Peer review

- Review Jatin's README data description and package instructions.

## Cross-member review matrix

| Reviewer | Work reviewed | Deadline |
|---|---|---|
| Samrudh | Jatin's validation, Abhishek's cleaning, and repository integration | 31 Dec-3 Jan |
| Jatin | Data documentation, requirements, and Tanishq's summary data source | 30 Dec-8 Jan |
| Abhishek | Samala's fall and recovery logic | 7 Jan |
| Samala | Samrudh's metrics and independent fall samples | 7 Jan |
| Tanishq | Jatin's README instructions and Jatin's package setup | 8 Jan |

## Common rules

- Commit work from each member's own GitHub account.
- Use one branch per workstream.
- Do not commit `.venv`, checkpoints, credentials, or personal data.
- Use paths relative to the repository.
- Restart and run notebooks top to bottom before opening a pull request.
- Do not overwrite raw data.
- Keep all intermediate data clearly labeled.
- Every member must explain their code and every reported number.
- If a code notebook has AI-assisted code, record the tool and purpose in the README's AI-use section.

## Final verification checklist

- [ ] Jatin is not blocked or assigned any critical first-three-day task.
- [ ] Samrudh has the temporary data bootstrap complete.
- [ ] Raw data is preserved.
- [ ] `data/cleaned_prices.csv` exists.
- [ ] `results/metrics_table.csv` exists.
- [ ] `results/deepest_falls.csv` exists.
- [ ] `results/drawdown_curves.png` exists.
- [ ] `summary.pdf` exists.
- [ ] A fresh-copy team member ran the notebooks successfully.
- [ ] Cleaning fixes and row counts are documented.
- [ ] AI use is documented.
- [ ] The leader has the repository and PDF ready for email submission.

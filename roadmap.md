# NudgiFi Task 1 Roadmap

## Objective

Analyze 10 years of daily prices (1 January 2016-31 December 2025) for eight Indian energy stocks and the Nifty 50. The team will compare drawdown severity and recovery time, explain the data and methods, and submit one reproducible package.

## Instruments

- RELIANCE.NS
- ONGC.NS
- NTPC.NS
- POWERGRID.NS
- BPCL.NS
- IOC.NS
- GAIL.NS
- COALINDIA.NS
- ^NSEI (Nifty 50)

## Delivery stages

| Phase | Dates | Owner | Work | Output / exit check |
|---|---|---|---|---|
| 1. Bootstrap | 28-29 Dec 2026 | Samrudh | Set up the repository, environment conventions, branches, and temporary adjusted-price download. | `01_get_data.ipynb` or a documented download handoff; raw data preserved separately; exact ticker and date coverage confirmed. |
| 2. Cleaning | 29-31 Dec 2026 | Abhishek | Clean and align raw prices to the Nifty trading calendar. | `data/cleaned_prices.csv`; cleaning log with touched-row counts; unique dates, positive prices, and complete ticker coverage. |
| 3. Validation and environment | 30 Dec-2 Jan | Jatin | Validate the data handoff, maintain requirements, and document source assumptions. | Reproducible validation checks, `requirements.txt`, and matching README setup/run instructions. |
| 4. Metrics | 31 Dec-3 Jan | Samrudh | Calculate daily, yearly, volatility, drawdown, best-day, and worst-day metrics. | `results/metrics_table.csv`; no missing or invalid values; peer review complete. |
| 5. Drawdowns | 31 Dec-7 Jan | Samala | Find three separate deep falls per instrument, identify peaks and bottoms, and calculate trading-day recovery. | `results/deepest_falls.csv` and `results/drawdown_curves.png`; `not yet` used only when warranted. |
| 6. Summary | 4-8 Jan | Tanishq | Combine verified metrics and charts into a one-page A4 summary and prepare the demo. | `summary.pdf`; one chart and key result; six required section headings; 5-minute talk flow. |
| 7. Final verification | 8 Jan | Samrudh + all members | Run from a fresh copy, verify peer reviews, repository contents, AI-use documentation, and submission readiness. | Submission checklist complete and all team members can explain the pipeline and results. |
| 8. Submission | 10 Jan, 11:59 pm IST | Samrudh | Send the repository and `summary.pdf` to the NudgiFi submission address. | Confirmation of submission. |

## Dependency chain

```text
Repository setup / raw download
  -> 01_get_data.ipynb
  -> 02_clean.ipynb
  -> 03_metrics.ipynb
  -> 04_drawdowns.ipynb
  -> metrics.csv + deepest-falls.csv + drawdown chart
  -> summary.pdf + demo
```

Abhishek, Samrudh, Jatin, Samala, and Tanishq should work from shared CSV paths rather than notebook variables:

- Input: `data/cleaned_prices.csv`
- Metrics: `results/metrics_table.csv`
- Drawdowns: `results/deepest_falls.csv`
- Chart: `results/drawdown_curves.png`
- Final: `summary.pdf`

## Work packages

### Samrudh Sangalad - Leader

- Own repository setup and integration.
- Temporarily own data acquisition until Jatin becomes available.
- Own `03_metrics.ipynb` and `results/metrics_table.csv`.
- Coordinate the 2 January halfway update and cross-member reviews.
- Coordinate the fresh-copy run and final submission.

### Jatin Gautam - Backup Leader

- Begin validation and data documentation on 30 December.
- Review download assumptions and adjust for the exact 2016-2025 period.
- Add reproducible data assertions and maintain `requirements.txt`.
- Review Tanishq's summary data source and act as backup leader.

### Abhishek Singh Rajput - Cleaning

- Own `02_clean.ipynb`.
- Document missing values, duplicate dates/columns, invalid prices, and unusual jumps.
- Align stocks to the Nifty trading calendar.
- Produce the cleaned shared dataset and cleaning log.
- Review Samala's peak, bottom, and recovery logic.

### Samala Shreyas - Drawdowns

- Own `04_drawdowns.ipynb`.
- Calculate running peaks and drawdowns.
- Identify three deepest separate falls for each instrument.
- Calculate trading days to recovery and use `not yet` when no recovery occurs.
- Produce the deepest-falls table and drawdown chart.
- Independently verify one metric and one fall result.

### Tanishq Shivram - Communication

- Prepare the summary-chart/export workflow.
- Create exactly one A4 `summary.pdf`.
- Include Question, Data, Method, Result, Where it fails, and What we would do next.
- Prepare a 5-minute demo and concise speaker notes.
- Verify every displayed number against the generated result files.

## Review gates

| Reviewer | Review |
|---|---|
| Samrudh | Jatin's validation, Abhishek's cleaning, and final repository integration |
| Jatin | Data documentation, requirements, and Tanishq's summary data source |
| Abhishek | Samala's fall episodes and recovery calculations |
| Samala | Samrudh's metrics and independently sampled fall results |
| Tanishq | Jatin's README instructions and package setup |

## Definition of done

- The public repository contains all numbered notebooks or scripts.
- Raw data is preserved and cleaned data is reproducible.
- The eight stocks and Nifty 50 use adjusted prices and the 2016-2025 date range.
- Cleaning decisions and touched-row counts are documented.
- Metrics, deepest-fall records, chart, README, requirements, and one-page PDF are present.
- The final run succeeds in a fresh environment using only the README.
- The submission includes no investment recommendation or real-trading claim.
- AI-assisted code is disclosed in PR descriptions and the README AI-use section.
- Every member can explain their pipeline stage and every number in the final report.

## Final submission checklist

- [ ] Repository is public and all collaborators have been added.
- [ ] `data/cleaned_prices.csv` exists.
- [ ] `results/metrics_table.csv` exists.
- [ ] `results/deepest_falls.csv` exists.
- [ ] `results/drawdown_curves.png` exists.
- [ ] `summary.pdf` is exactly one A4 page.
- [ ] `requirements.txt` supports a fresh environment.
- [ ] README contains setup, data source, cleaning log, run commands, and AI use.
- [ ] One team member who did not write the code completes the fresh-copy run.
- [ ] All team-member commits come from their own GitHub accounts.
- [ ] Samrudh sends the final repository and PDF to `contact@nudgifi.com`.

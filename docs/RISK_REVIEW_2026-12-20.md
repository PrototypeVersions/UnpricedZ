# Risk Lab review — December 20, 2026

One reproducible operational-ledger defect was found. The December 15 decision
session has neither a live forecast nor an explicit missed-window event. The
engine refused invalid provider OHLC after the entry deadline, as it should,
but raised before reaching the code that records the missed deadline. The next
successful cycle advanced to December 16. This review proposes a narrow tested
repair in an isolated draft PR; it does not backfill December 15 or modify any
running research specification.

## Prospective record and integrity

- The expected NYSE calendar from November 3 through December 18 contains 33
  decision sessions. The ledger has 30 immutable forecasts and explicit misses
  for December 1 and December 14. December 15 is the sole unexplained session.
- Twenty-seven forecast dates are matured and resolved through December 11.
  Every forecast and resolution has all ten registered assets, with zero live
  abstentions.
- All 30 canonical payload hashes, decompressed input fingerprints and frozen
  model hashes verify. All 27 resolution-to-forecast links verify. Algorithm
  and registry hashes remain unchanged.
- November has one frozen fit dated November 3. December has one frozen fit
  dated December 2 with ten assets and zero fit errors; its SHA-256 is unchanged
  in every later December forecast.
- The latest forecast uses the December 18 close, was frozen at
  `2026-12-19T00:45:48.817789+00:00`, and targets the December 21 open through
  December 28 close. It passed the final pre-entry clock check.
- FRED access succeeded without reading or printing the secret. The latest
  issue archived a complete macro context retrieved at
  `2026-12-19T00:45:45.153722+00:00`; those observations remain dated context
  and do not enter the registered risk benchmarks.

## Reproduced defect and proposed correction

On December 16, risk runs failed closed on invalid SPY OHLC after the December
15 forecast entry had opened. `run_daily()` downloaded and validated prices
before `publish()` could write a missed-window operation. Because the data
exception occurred first, the operational ledger lost the fact that the issue
window had expired. The strict price validation itself is correct and later
runs recovered without weakening it.

The proposed correction records a miss from the exchange calendar before
provider access once the next open has passed. It records nothing during the
close-plus-45-minute waiting period. A regression test forces the observed
post-entry invalid-OHLC error and verifies that the exception remains fatal
while the missed-window event is retained. The existing December 15 gap is not
rewritten or represented as an on-time forecast.

This is operational accounting only. It does not change models, frozen fits,
targets, forecasts, schedules, scores, exports, the direction record or either
paper portfolio.

## Evaluation integrity and current evidence

- Registered historical research remains 1,510 dates and 15,100 rows, with no
  failed fit components. Candidate and baseline coverage is exactly matched in
  all six primary group comparisons. Each comparison retains all 1,510 exchange
  sessions for the calendar-preserving 20-session date-block procedure.
- All six synthetic diagnostics remain present: three registered seeds in the
  constant-variance world and the same three in the persistent two-state world,
  with 252 evaluated dates per run. They diagnose implementation behavior; they
  are not evidence of market skill.
- On Z's 27 resolved dates, GARCH has the lowest current mean QLIKE for SPY and
  the nine-sector date average. The volatility-only drawdown model has worse
  Brier loss than event frequency in both groups. With overlapping five-session
  windows, the sample is too small for promotion or selection.
- The Hub's independently timely scorecard still contains 18 graded dates. On
  that matched subset EWMA leads GARCH and HAR by the current aggregate QLIKE
  point estimate, while event frequency leads volatility-only on Brier loss.
  A lab timestamp does not establish timely Hub receipt.

## Exports and independent receipts

Both December 18 latest exports pass the pinned, unmodified Hub `validate()`
and the full Draft 2020-12 JSON Schema with format checking. They preserve raw
variance and event-probability forecasts, the exact target, cutoff and issue
times, next-open entry and fifth-session-close exit. The contract's four
entry-to-exit intervals still represent five observed sessions.

The current export SHA-256 values exactly match the Hub's live receipts:

- variance: `8c58a2f65766ce4992f4bda8b428a5b8cff573ab714dbb227542df5c165af68a`
- drawdown: `bceb22d3e51506fdf60ab8a1141f3105e7f8960027331722d00ad4d4f74b7934`

The Hub has 50 live and eight late Risk Lab task receipts, with no invalid or
conflicting receipt. Its live scores use only independently timely receipts.

## Registered macro evidence

The `program-0.1.0` source reports, failed attempts and negative results remain
unchanged. The additive decomposition still covers all seven variance series.
Every series reports mean and median date QLIKE, the share contributed by the
worst `ceil(1%)` dates, and mean QLIKE excluding 2020, while retaining the
all-date primary result. The macro monthly and quarterly mean QLIKE values
remain 5.187 and 25.120, with roughly 80% of loss concentrated in their worst
16 dates. This is severe stress-period underprediction. Excluding 2020 does not
replace the primary result, and median predicted/realized ratios do not by
themselves establish smearing bias.

## Workflows and public site

Actual Actions show several December 15–17 research attempts failing closed on
invalid provider OHLC; later retries succeeded. Four Pages runs failed after
upload because the deployment step could not find the just-created artifact,
and later publications succeeded. The existing draft PR 7 remains relevant for
one delayed Pages retry and the current Hub receipt shape.

The live public site is current through the December 18 decision session and
shows 27 of 30 forecasts resolved. Its rendered links contain no repository,
blob, raw-file, folder or Actions destinations. The About page still cannot
match its newest exports to the Hub because the site's dated Hub copy predates
the Hub's later receipt; the page makes no false on-time claim. PR 7 repairs
the obsolete receipt parser, but a post-receipt site refresh would still be
needed for the newest receipt to appear immediately.

## Decision

Do not change, promote, combine or extend the running models. Keep collecting
the registered prospective record. Review the narrow missed-window accounting
repair separately from draft PR 7's presentation/deployment changes. No new
risk hypothesis is registered: 27 overlapping Z outcomes and 18 independently
timely Hub dates are not sufficient evidence, and observed 2019–2026 history is
not a fresh holdout.

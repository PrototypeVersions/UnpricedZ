# Risk Lab review — December 13, 2026

No reproducible defect was found in the running `risk-1.0.0` forecast
specification or in the continuing `research-2.0.0` direction record. The live
record, frozen monthly fit, scoring coverage and exports remain internally
consistent. Two newly issued forecast dates reached the independent Hub after
their entry opens because scheduled collection ran late; the Hub correctly
excluded those receipts from its live scorecard. This is independent receipt
evidence, not a reason to rewrite Z's issue times or backfill live scores.

The material open defects remain presentation and publication reliability only.
The public About page still cannot find current Hub receipts because it reads an
obsolete receipt shape, and five Pages runs this week failed after successfully
building and uploading their complete artifacts. Draft PR 7 retains isolated,
tested corrections for both problems without changing research.

## Prospective record and timing

- The expected NYSE calendar from November 3 through December 11 contains 28
  decision sessions. The ledger has 27 immutable forecasts plus the explicit
  December 1 missed-before-entry operation. There are no missing or extra
  sessions and no backfilled forecast.
- Twenty-two forecast dates are matured and resolved through the December 4
  decision session. Every forecast and resolution contains all ten registered
  assets. There are zero live abstentions.
- All 27 canonical payload hashes, decompressed input fingerprints, frozen model
  artifacts, and resolution-to-forecast links verify. Algorithm and registry
  hashes are unchanged. The December 2 fit remains the sole December artifact,
  retains the same SHA-256 through December 11, and contains no asset-level fit
  errors.
- The latest issue was frozen at `2026-12-12T11:17:34.701933+00:00`, used
  information through the December 11 close, and targets the December 14 open
  through December 18 close. It was issued before entry.
- FRED access succeeded without reading or printing the secret. The latest
  forecast archives all five registered series at
  `2026-12-12T11:17:30.963267+00:00`; the macro context is complete and remains
  explicitly excluded from the benchmark predictors.

## Evaluation integrity

- Historical risk research remains the registered 1,510 dates and 15,100 rows,
  with zero failed fit components and exact matched candidate/baseline coverage.
  Each comparison retains all 1,510 NYSE calendar sessions before its
  20-session date-block uncertainty procedure.
- All six registered synthetic diagnostics remain present: three fixed seeds in
  the constant-variance world and the same seeds in the persistent two-state
  world, each evaluated on 252 dates. These are implementation diagnostics, not
  evidence of market skill.
- Z has 22 resolved dates. In the full Z record, GARCH currently has lower mean
  QLIKE than EWMA for SPY and the nine-sector average; the volatility-only
  drawdown model has worse Brier loss than event frequency in both groups.
  These overlapping windows remain far too few for selection or promotion.
- The Hub currently grades 18 independently timely dates. Z reproduces its
  scorecard exactly on those dates: aggregate QLIKE is 0.411377 for EWMA,
  0.461720 for HAR and 0.428516 for GARCH; aggregate drawdown Brier loss is
  0.268751 for event frequency and 0.283372 for volatility-only. EWMA leads the
  variance point estimate on this matched subset, illustrating why the fuller
  Z ordering cannot be treated as a settled winner.
- December 9 and December 10 were frozen by Z before entry, but the Hub first
  received both task files after their respective opens. All four receipts are
  correctly marked late and do not enter the live scores. The December 11 files
  were independently received live and their bytes match Z exactly.

## Exports and independent receipt

Both December 11 latest exports pass the pinned, unmodified Hub `validate()` and
the full Draft 2020-12 JSON Schema with date and date-time format checks. They
preserve the raw variance and event-probability types, target definitions,
information cutoff, issue time, next-open entry, fifth-session-close exit, and
all provenance hashes. Four entry-to-exit NYSE index intervals still represent
five observed holding sessions.

The Hub independently received both before the December 14 entry. Its stored
hashes exactly match Z's current bytes: drawdown
`85be566cb5b90a484bb9da056c5fea402b14664cc0c19084595b7448fa96cca4`
and variance
`9d1f736d3cb70399c750b62bb53d0ad0c075faf719ab00e84ad366160ad95ca8`.

## Registered macro evidence

The `program-0.1.0` reports, failed attempts and negative results remain exactly
as recorded. The additive decomposition still covers all seven variance series:
market and macro monthly/quarterly models, daily EWMA, Chronos, and its
same-date EWMA comparator. Every entry retains mean and median QLIKE, the share
from the worst `ceil(1%)` forecast dates, and mean excluding 2020. The extreme
macro QLIKE remains severe stress-period underprediction; excluding 2020 does
not replace the primary result, and median predicted/realized ratios do not by
themselves establish smearing bias.

## Public site and workflow reliability

The deployed site is current through the December 11 decision session, reports
22 of 27 forecast dates resolved, and exposes forecasts, results, the sector-ETF
paper portfolio, methods, research and frozen records through on-site pages. Its
rendered links contain no GitHub repository, blob, raw-file, folder or Actions
destinations.

The About page still says both latest Hub receipts are not found, although the
Hub has exact live copies. Draft PR 7 corrects the reader to use the Hub's
current top-level `forecasts` collection while retaining a dated legacy fallback
and restricting matches to the Risk Lab.

Five Pages runs on December 8–10 completed checkout, build, configuration and
artifact upload, then failed because `deploy-pages` could not see the newly
uploaded run-specific artifact. Later runs succeeded, so the public site is now
fresh, but the recurring race is material. Draft PR 7 waits 30 seconds and
retries the same artifact once; a second failure remains fatal and successful
deployment is still followed by public-byte verification.

## Decision

Do not change, promote, combine or extend the running models. Keep collecting
the registered record and retain the late Hub receipts. Review and merge only
the isolated reader and deployment corrections if acceptable. No new risk
hypothesis is registered: 22 overlapping Z outcomes and 18 independently timely
Hub dates are not sufficient evidence, and observed 2019–2026 history is not a
fresh holdout.

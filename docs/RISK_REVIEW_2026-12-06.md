# Risk Lab review — December 6, 2026

This review found no reproducible defect in the running `risk-1.0.0`
specification or the continuing `research-2.0.0` direction record. The live
record failed closed once when the market-data provider returned invalid SPY
OHLC values, and it explicitly recorded one decision session that could not be
published before entry. Neither event was backfilled. The material open defects
remain outside the forecasting specification: the public guide's Hub-receipt
reader uses an obsolete data shape, and Pages publication has repeatedly failed
after a complete build and upload. Draft PR 7 contains tested, presentation-only
and deployment-only corrections.

## Prospective record and timing

- The expected NYSE calendar from November 3 through December 4 contains 23
  decision sessions. There are 22 immutable risk forecasts plus an explicit
  `2026-12-01-missed.json` record stating that the pre-entry publication window
  was missed. The site reports 18 matured resolutions; November 30 and later
  windows were not yet due at the December 6 review cutoff.
- Every forecast and resolution has ten assets. All canonical snapshot payloads,
  decompressed price inputs, frozen model files, and resolution-to-forecast
  references passed their SHA-256 checks. The latest issue was frozen at
  `2026-12-05T02:58:37.999465+00:00`, used information through the December 4
  close, and targets the December 7 open through December 11 close.
- November issues retain the November 3 monthly fit. The first eligible December
  issues use the single December 2 fit, whose artifact hash remains unchanged
  through December 4 and whose ten asset fits contain no errors. Algorithm and
  registry hashes remain unchanged. There are zero live abstentions.
- The December 3 workflow failed closed on invalid SPY OHLC values. Later runs
  obtained valid inputs and published their own eligible sessions; no changed
  specification or data-validation relaxation is justified.
- The latest run successfully requested and archived all five registered FRED
  series without reading or printing the secret. The December 4 forecast records
  that retrieval at `2026-12-05T02:58:33.429172+00:00`. Macro values remain dated
  context and are not benchmark predictors.

## Evaluation integrity

- Registered historical risk research remains 1,510 dates and 15,100 rows with
  zero failed fit components and matched candidate/baseline coverage. Its
  descriptive uncertainty preserves the NYSE calendar before sampling blocks of
  dates. Each variance model retains mean and median QLIKE, the share due to the
  worst `ceil(1%)` dates, and mean QLIKE excluding 2020.
- All six registered synthetic diagnostics remain present: three fixed seeds in
  a constant-variance world and the same seeds in a persistent two-state world,
  each evaluated over 252 dates. They test recoverability and implementation,
  not market skill.
- On Z's 18 resolved dates, GARCH currently has lower mean QLIKE than EWMA for
  SPY and the sector average, while the volatility-only drawdown model has worse
  Brier loss than event frequency in both groups. These heavily overlapping
  windows are far too few for promotion, model selection, or a skill claim.
- The Hub grades only forecasts it independently received on time. On the common
  16-date live set, Z and the Hub reconcile exactly: aggregate variance QLIKE is
  0.422122 for EWMA, 0.477694 for HAR, and 0.442529 for GARCH; drawdown Brier loss
  is 0.257067 for event frequency and 0.278643 for volatility-only. This narrower
  coverage currently reverses the full-record variance ordering and reinforces
  why no model should be selected now.
- The registered `program-0.1.0` reports, failed attempts, negative macro result,
  and additive decomposition are unchanged. All six macro variance procedures
  retain mean and median QLIKE, worst-1%-date share, and mean excluding 2020.
  Extreme primary QLIKE remains evidence of severe stress-period underprediction;
  the exclusion is descriptive and does not replace the primary result.

## Exports and independent receipt

Both December 4 per-task exports preserve their raw forecast types, targets,
information cutoff, issue time, next-open entry, fifth-session-close exit, and
hashes. They pass the pinned, unmodified Hub `validate()` and the full Draft
2020-12 JSON Schema with format checking. The contract's four entry-to-exit
calendar intervals still represent five observed holding sessions.

The Hub independently marked both as live before the December 7 entry and stored
exactly Z's bytes. The drawdown SHA-256 is
`4ab61ffbe6fca08ebbaa5c1a953d2ea70716135e6266e54711a150706077f319`;
the variance SHA-256 is
`12f9a421517260fc16c5febe1a33228b31d53c72a885d99731d09de20e69b557`.
Those receipts, not Z's issue timestamp, establish timely delivery.

## Public site and operations

The live site is current through the December 4 decision session, displays the
18-of-22 resolved record, keeps frozen files in on-site readers, and contains no
repository, blob, raw-file, folder, or Actions links. Its internal forecast,
portfolio, result, research, method, About, and reference views remain available.

The most recent Pages run built, configured, and uploaded successfully, found its
artifact, and created a deployment, but then returned `Deployment failed, try
again later` on the first status check. Earlier runs exhibited the related
run-specific artifact visibility race. Draft PR 7's one delayed retry covers
either transient first-attempt failure, leaves a second failure fatal, and still
verifies the deployed bytes. The retry's effectiveness can only be confirmed by
a later real deployment after review and merge.

## Decision

Do not change, promote, combine, or extend the running models. Review and merge
the isolated site/Pages corrections if acceptable, then continue collecting the
predeclared record. Observed 2019–2026 history is not a fresh holdout, and this
week provides no defensible reason to register another risk hypothesis.

# Risk Lab review — December 27, 2026

## Holiday-week record

The NYSE calendar contains 37 decision sessions from November 3 through the December
24 early close. The risk ledger has 33 forecasts, two documented misses (December 1
and 14), and two gaps (December 15 and 22). December 25 was an exchange holiday.
All 29 matured forecasts have resolutions, with complete paired coverage across the
ten assets (290 outcomes) and zero model abstentions in the 33 issues. The December
fit remains frozen at December 2, following the November 3 fit. The audit verified
forecast payload, input, model and resolution-link hashes, and the recorded code
commits, algorithm and registry fingerprints. The forecast and resolution histories
remain append-only.

The December 24 issue used the 1:00 p.m. ET early close and was frozen at 11:52 p.m.
ET, for the December 28 open through the January 4 close. Both raw exports pass the
byte-identical pinned Hub validator and full Draft 2020-12 schema with format checks.
The Hub independently received both exact files at 4:34 a.m. ET on December 25. The
four entry-to-exit index intervals span five observed holding sessions. FRED retrieval
succeeded for the dated macro context, which remains outside model inputs.

## Coverage defect and repair

Three risk attempts for December 22 failed price validation before the December 23
entry open. The next risk attempt was already using December 23 as its decision date.
The December 20 draft repair checked only the current decision window, so it could
still miss this sequence. Its early check could also record a miss when that date
already had a timely forecast. Editing the live Python module would change the
algorithm hash checked by the frozen monthly fit.

The revised proposal reconciles the ledger using the NYSE calendar after daily or
bootstrap attempts, including failed attempts. It starts at the first live issue,
skips dates with a forecast or existing operation, and writes an immutable operation
only after the following session opens. It records the actual reconciliation time
alongside the expired deadline. This lets a future run document December 15 and 22 as
historical gaps without backdating an operation or creating a forecast. The separate
workflow step leaves the model code and hash intact and preserves provider validation.
Past forecasts, scores, and portfolio interpretations still use their original inputs.

The first December 23 and 24 decision attempts also encountered price validation
errors, but retries recovered before entry. One December 22 UTC Pages run failed at
artifact lookup, then later deployments succeeded. The public site serves the current
December 24 forecast and 29 resolutions. Its dated Hub context and the open receipt
display fix in draft PR 7 remain separate from publication of the risk forecasts.

## Interpretation

On Z's 29 matched resolved dates, GARCH has the lowest mean QLIKE for SPY (0.8535)
and the nine-sector average (0.3765). The event-frequency baseline has lower Brier
loss in both groups. The Hub still reports 18 independently timely graded dates,
with EWMA leading its aggregate variance scores. The Z analysis preserves 32 NYSE
slots across the 29 scored dates and withholds live intervals below its sample
minimum. The historical benchmark retains 1,510 calendar slots and 15,100 outcomes;
all six synthetic runs retain 252 evaluation dates each. The overlapping live
sample is too small to support selection. Continue collecting the registered record.

The seven macro variance decompositions and the source report fingerprint were
verified. Monthly and quarterly macro mean QLIKE remain 5.1873 and 25.1204, with
roughly 80% and 81% respectively from the worst 16 dates. Severe underprediction
drives these extreme losses. The median and excluding-2020 figures remain secondary
diagnostics, and the forecast-to-realized median ratio alone cannot establish
smearing bias.

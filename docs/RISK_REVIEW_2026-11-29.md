# Risk Lab review — 2026-11-29 UTC

This review found no reproducible defect in the running `risk-1.0.0` forecast
specification or the continuing `research-2.0.0` direction record. The tested
on-site Hub receipt correction in draft PR 7 remains necessary: the deployed
About page still says the latest receipts were not found even though the Hub
received both exact files live. The review also found a separate publication
reliability defect: six Pages runs during November 24–27 uploaded their artifacts
successfully and then failed because the deployment action could not yet see the
new artifact. This branch adds one delayed retry without changing research.

## Prospective record and operations

- The live risk record contains all 18 expected NYSE decision sessions from
  November 3 through November 27, including the Thanksgiving closure and the
  November 27 early close. Thirteen dates are matured and resolved. Every issue
  contains all ten assets and all five registered models, with zero abstentions.
- The November 27 snapshot used information through the 1:00 p.m. EST early
  close, was frozen at `2026-11-28T03:24:04.330070+00:00`, and targets the
  November 30 open through the December 4 close. It was issued before entry.
- Every canonical snapshot payload, decompressed input CSV, frozen model artifact
  and resolution-to-forecast link passed its SHA-256 check. Each resolution has
  ten assets and one content-addressed adjusted-price vintage.
- All 18 issues use the immutable November 3 monthly fit and one unchanged model,
  algorithm and registry hash. No model was refit, selected or promoted here.
- The latest production Risk workflow passed 47 tests with one optional test
  skipped, completed its daily operation, validated both exports and preserved
  the new records. The latest Pages workflow deployed and verified the site.
- FRED access succeeded without reading or exposing its credential. The latest
  archived official response, retrieved November 28, contains BAA10Y, CPIAUCSL,
  DGS10, T10Y2Y and UNRATE. These series remain dated context only.

## Evaluation integrity

- Historical risk research remains the registered 1,510 dates and 15,100 rows,
  with zero failed fit components and exact matched candidate/baseline coverage.
  The uncertainty procedure retains NYSE calendar gaps before sampling 20-session
  date blocks. Every variance model retains mean and median QLIKE, the share from
  the worst `ceil(1%)` dates and mean QLIKE excluding 2020.
- All six registered synthetic diagnostics remain present: three fixed seeds in
  the constant-variance world and the same seeds in the persistent two-state
  world. They are implementation diagnostics, not evidence of market skill.
- Thirteen live windows are resolved, overlap heavily and share the November
  market regime. At this point GARCH has lower mean QLIKE than EWMA for SPY and
  the nine-sector average; daily HAR is slightly worse than EWMA in both groups;
  and the volatility-only drawdown model has worse Brier loss than event
  frequency in both groups. These dependent point estimates are far too sparse
  for model selection, a new hypothesis or a claim of live skill.
- The registered macro result and failed attempts are unchanged. Corrected report
  blob `7cbfbe3b6ccd28af1fc83e793059c8e68e4eb0fd` and its additive decomposition
  remain intact. The extreme macro QLIKE is still interpreted as severe
  stress-period underprediction; excluding 2020 does not replace the primary
  result, and median predicted/realized ratios do not prove smearing bias.

## Exports and independent receipt

Both November 27 exports preserve raw forecast type, target, information cutoff,
issue time, next-open entry, fifth-session close exit and all hashes. The
contract's four session-index intervals represent the same five observed holding
sessions. Both pass the pinned, unmodified Hub `validate()` and the full Draft
2020-12 JSON Schema with date and date-time format checks.

The Hub independently received both files as `live` at
`2026-11-28T04:26:43-05:00`, before the November 30 entry open. Its SHA-256 values
exactly match Z's current bytes: drawdown
`90c0849b801132f3ec3e21f9378bef4ccc318f7abc44c377735866aaa6372787` and variance
`1fbbfe10d866d6ec5220d9c4691e89748df81835d194e862d7c41a91e38f9f18`.
That independent receipt, not Z's issue timestamp, establishes timely delivery.

## Public site and workflow correction

The deployed site is current through November 27 and its live HTML contains no
repository, blob, raw-source, folder or Actions links. A rebuilt local site
published 240 readable on-site documents and records; the browser-DOM suite
checks every route, internal document localization and the no-repository-link
invariant. The remaining visible defect is the obsolete Hub receipt lookup
already corrected in draft PR 7.

The six failed Pages runs all completed checkout, build, configuration and upload,
then failed at `deploy-pages` with `No artifacts named ... were found`. Each was
followed by a successful later publication, so no forecast evidence was lost,
but the failure is reproducible operational evidence rather than a cosmetic log.
The proposed workflow waits 30 seconds and retries the same run-specific artifact
once. A second failure remains fatal, and successful deployment is still followed
by byte-for-byte public verification.

## Decision and next step

Keep the running specifications unchanged and merge the isolated site corrections
only after review. Then continue the live record through the December monthly fit,
checking that the new artifact is frozen once, that delivery remains live at the
Hub and that the first post-fit issues retain their declared hashes. No new risk
hypothesis is registered: observed 2019–2026 history is not a fresh holdout, and
13 overlapping live dates do not justify another model search.

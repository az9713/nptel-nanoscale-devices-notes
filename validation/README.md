# Validation records

The records report distinct scopes. The two receipts in this folder come from the public tree; the others are production receipts in the repository root.

## Checks of the public tree

- `checks.json` (`tools/check.py`): lecture inventory and chapter mapping; all 57 review-hash bindings and the review report digest; six solved exercises in each of the 19 chapters; exit codes of the 16 laboratories, `scripts/exercise_checks.py` and `scripts/check_models.py`, run in a temporary copy; a rebuild of `index.html`, `source-map.html`, the 19 Markdown mirrors, `sources/manifest.json` and `assets/transport-model.svg` from public files, compared with the committed files; `scripts/export_markdown_mirrors.py` MATCH for all 19 mirrors; every local link and anchor; every recording timestamp against the recording duration; no media files; no private paths.
- `browser.json` (`tools/browser_check.py`): the index, the source map and all 19 chapters at 1440 and 390 pixels in Chromium, with every solution opened: rendered formulas, MathJax errors, console and page errors, failed or remote requests, images, exposed inline scrollbars, blocked equation overflow and page overflow. A forced 24-pixel body font on one chapter is recorded for information only; at that size one display equation in `module-57-58.html` widens the page.

## Production and review records

- `../QA.md`: narrative record of every production pass, the exercise top-up, the separate review and the packaging changes, with their limits.
- `../coverage.md`: lecture-by-lecture source spans, topics, note locations and teaching extensions; `../source-map.html` is its generated reader page.
- `../qa-review-scientific-2026-11-30.md` and `../review-hashes.json`: the separate AI scientific review, its 18 repairs and the file digests it binds. Entries changed by packaging keep the reviewed digest as `reviewed_sha256` and state the change in `post_review_change`. These are not human expert approval or formal verification.
- `../qa-report.json`, `../qa-batch-04-20.json`, `../qa-batch-21-40.json`, `../qa-batch-41-49.json`, `../qa-batch-50-60.json`, `../qa-thermal-bulk-addendum.json`, `../qa-topup-2026-11-30.json`, `../qa-review-scientific-2026-11-30-validate.json`: batch receipts with static checks, fresh laboratory runs and offline Edge layouts. The course QA scripts that wrote them call the local rigorous-explainer checkers and a local Edge browser, so those scripts are not published. The receipts describe the bytes before packaging.
- `../source-map-checks-21-40.json`, `../source-map-checks-41-49.json`, `../source-map-checks-50-60.json`: video IDs, timestamps and caption digests checked against the private caption files.
- `../markdown-math-parity-21-40.json`, `../markdown-math-parity-41-49.json`, `../markdown-math-parity-50-60.json`, `../markdown-math-parity-topup-2026-11-30.json`: formula equality between each HTML chapter and its Markdown mirror.
- `../*-checks.json` (16 laboratory receipts), `../exercise-checks.json`, `../numerical-checks.json`: the declared model, inputs and computed values of each laboratory and assertion script.
- `../sources/manifest.json` and `../sources/research-*.json`: the hashed source inventory and the logs of primary and official references with their roles.
- `../status.json`, `../modules.json`, `../continuation-50-60.json`, `../video-cleanup-receipt.json`: completion status, chapter mapping, a superseded production checkpoint and the record that no video was downloaded.

Mechanical checks cannot establish that every statement is correct. Caption reading cannot certify unseen visual equations. A numerical agreement in a model case is evidence for that case only.

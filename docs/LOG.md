# Work log

Git records the exact changes and commit times. Run `git log --reverse --date=iso-strict --format='%h %ad %s'` for the timeline. The plan gives budgets, not measured durations.

## 1 · Baseline

- Initialized a project-only repository on main. Kept the existing Ubuntu launcher, map inspector and VS Code tasks. Used a project-local author identity to avoid publishing a personal email.
- Ran the starter on 37 district rows and 79 accident summaries. Narowal has 193,261 cumulative emergency calls. No local map or incident file was supplied.
- The [mirror](https://huggingface.co/datasets/jason1966/ahsanneural_pakistan-traffic-accidents-ntrc-and-pbs) reports an unknown license. Excluded raw CSVs, machine details and private outputs from version control.
- Publication blocked at setup. No remote was configured and GitHub returned HTTP 401. Preserve each checkpoint locally for ordered publication.

## 2 · Source validation

- Pinned the mirror revision and both SHA-256 digests. A fresh download in an empty directory reproduced the cached audit byte for byte.
- Four source tests passed. All 37 district rows reconciled. Flagged three of 79 annual rows and retained 13 consistent Punjab fiscal years. See [audit](../reports/audit.md).
- Publishing remains queued without a signed-in destination.

## 3 · District mining

- Normalized seven categories to shares, used square roots and compared k from 2 to 5. More starts improved the three-group fit, so increased from 40 to 200 for all candidates. The two-group choice remained unchanged.
- All eight tests passed. Independently checked all silhouette scores against scikit-learn 1.8.0 within 1e-9. Its 100-start fit agreed on every assignment for k=2. The runtime needs only the Python standard library.
- Verified the connected account as Maarium. The requested destination is public. GitHub denied repository creation, including HTTP 403 for the public repository. No repository was created by these attempts. Both earlier checkpoints and this one are retained locally.

## 4 · Response measurement

- Added an offline incident analyzer. It handles offsets and midnight crossings, excludes duplicate keys and invalid intervals, and suppresses timing metrics for small groups.
- Twelve tests passed, including four artificial incident cases. No real arrival-time estimate, geographic hotspot or deployment gain was calculated.
- No public remote confirmed at this checkpoint.

## 5 · Findings and verification

- Built a comparison chart and [decision brief](../reports/findings.md). Medical emergencies and road accidents together represent 82.38% of Narowal's recorded emergencies. Miscellaneous calls show the largest absolute difference from the median district share.
- Rendered and inspected the SVG. Checked all 13 provincial observations, the two group labels, Narowal's figures and exact regeneration of each report from the local cache.
- All 15 tests passed. The public repository creation request returned HTTP 403. GitHub account access is connected, but publishing needs a writable project repository.

## 6 · Release rehearsal

- Ran the upgraded analysis with Ctrl+Shift+B in Cloud VS Code. Ran the three task commands from a clean export. The first run downloaded both verified sources. The cached run passed all 15 tests and regenerated the four report files byte for byte.
- Verified local Markdown links and inspected the chart. The optional map inspector read an empty GeoJSON test file. The laptop and Pakistan map remain uninspected.
- Reviewed tracked paths and packaged the project independently of the data cache. The release excludes machine reports and input records.
- At checkout, GitHub had not granted repository creation and the intended public destination was unavailable. Verify actual publication against the remote branch, independently of these local test results.

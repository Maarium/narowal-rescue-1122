# Two-hour delivery plan

**Question** — Which districts have a similar mix of emergency types to Narowal, and what evidence is still needed to measure ambulance delays?

**Owner** — One analyst working sequentially. Times are elapsed budgets, not recorded execution times. The deliverable is a reproducible study and a way to measure response once approved records exist.

| Minutes | Work | Acceptance check |
| --- | --- | --- |
| 00–10 | 1. Establish the baseline, scope and Git history. Check remote access. | Starter reads both files. Local health reports, raw data and secrets stay out of Git. |
| 10–30 | 2. Pin sources and audit counts. Separate province trends from district totals. | Fresh downloads match both digests. Duplicate keys and inconsistent totals are surfaced. |
| 30–55 | 3. Compare district emergency profiles. Test several K-means partitions and identify peers. | Every district has a group. Record candidate scores, group sizes, sensitivity and nearest peers. |
| 55–75 | 4. Prepare a local response-time analysis for approved Narowal records. | Test time order, duplicate handling, time bands, median, p90 and small-group suppression with artificial test cases. |
| 75–100 | 5. Summarize results, plot comparisons and test the pipeline. | Every published number is traceable to a calculation. No response improvement is inferred from call counts. |
| 100–120 | 6. Rehearse a clean checkout, update the README, verify history and package the handoff. | Reproduce outputs, test VS Code commands, check tracked files and verify each available remote update. Reserve final minutes for fixes. |

## Operating rules

- After each passing milestone, update the log and README, commit the reviewed files, push without force and compare the remote branch to the commit. If access is blocked, preserve the ordered commits locally and replay them once access is restored. Keep publication status separate from test results.
- If the source is offline, use only a checksum-matched cache. If no cache matches, stop the data-dependent steps. Never fill in invented events.
- Real dispatch records, station rosters and the laptop map are external dependencies. Without these, defer street-level hotspots, shift forecasts, routing and deployment claims. Do not spend the two-hour budget building a dashboard.
- With approved data, measure call-to-arrival and dispatch-to-arrival separately. Use earlier months to choose a policy and later months for replay against existing staging under identical vehicle availability. Report median, p90, unanswered calls and rural coverage before any pilot.

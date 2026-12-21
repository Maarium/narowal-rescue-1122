# Work log

Git records the exact changes and commit times. Run `git log --reverse --date=iso-strict --format='%h %ad %s'` for the timeline. The plan gives budgets, not measured durations.

## 1 · Baseline

- Initialized a project-only repository on main. Kept the existing Ubuntu launcher, map inspector and VS Code tasks. Used a project-local author identity to avoid publishing a personal email.
- Ran the starter on 37 district rows and 79 accident summaries. Narowal has 193,261 cumulative emergency calls. No local map or incident file was supplied.
- The [mirror](https://huggingface.co/datasets/jason1966/ahsanneural_pakistan-traffic-accidents-ntrc-and-pbs) reports an unknown license. Excluded raw CSVs, machine details and private outputs from version control.
- Publication blocked at setup. No remote was configured and GitHub returned HTTP 401. Preserve each checkpoint locally for ordered publication.

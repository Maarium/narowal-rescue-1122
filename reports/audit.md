# Source checks

[Pinned mirror](https://huggingface.co/datasets/jason1966/ahsanneural_pakistan-traffic-accidents-ntrc-and-pbs/tree/87c938c8307f8c3300dcaa28a7d102c2a2516013) · [Kaggle source](https://www.kaggle.com/datasets/ahsanneural/pakistan-traffic-accidents-ntrc-and-pbs)

Both raw files are verified by SHA-256 before use. The mirror lists the license as unknown. Raw data stay local.

## District emergency counts

All 37 Punjab district names are unique. Each positive emergency total equals the sum of seven nonnegative category counts. The mirror attributes these cumulative counts to Rescue 1122. A common reporting window is unverified.

## Annual road accident counts

79 unique area, period type and year combinations. 3 rows failed reconciliation and were excluded without editing their source values.

| Area | Period | Year | Reported total | Fatal + nonfatal |
| --- | --- | --- | ---: | ---: |
| Islamabad | Fiscal | 2022-23 | 224 | 226 |
| Pakistan (National) | Fiscal | 2019-20 | 9701 | 9695 |
| Pakistan (National) | Calendar | 2022 | 9176 | 9178 |

The separate Punjab series uses 13 fiscal years from 2010-11 to 2022-23. No national or calendar rows enter it. It is never joined to district counts.

## File digests

- `pakistan_accidents_district_punjab.csv` — `d71a7ee2d5b1a834f319c01da34c0c903dd5d08d7db6c834bd5280dec2ec4b53`
- `pakistan_road_accidents_2006_2023.csv` — `a0cae819eea2c62c0d7e4d1bb2e0079ca011cf73ae32a2ca7745645da00c7cff`

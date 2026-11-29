# Gemini Top Quality Report

Gemini is not retested here. Input comes from the original Gemini-tested subscription.

- Input nodes: 84
- Passed all three stages: 69
- Published nodes: 10
- Rejected nodes: 15

## Test method

1. Connectivity: 3 independent HTTPS targets; at least 2 must succeed.
2. Stability: 10 fresh HTTPS requests, alternating targets, about 2 seconds apart; at least 9/10 must succeed and two consecutive failures are not allowed.
3. Speed: 3 downloads of 2 MB; at least 2 valid downloads are required. The median throughput is used.

The stability stage is a short screening sample, not a guarantee of all-day uptime.

## Published nodes

| Rank | Label | Connectivity | Stability | Median TTFB ms | Download Mbps | Jitter ratio | Score |
|---:|---|---:|---:|---:|---:|---:|---:|
| 1 | TOP-01 | 3/3 | 10/10 | 67.8 | 103.79 | 0.226 | 79.2726 |
| 2 | TOP-02 | 3/3 | 10/10 | 213.0 | 64.13 | 0.073 | 49.2889 |
| 3 | TOP-03 | 3/3 | 10/10 | 138.5 | 49.81 | 0.521 | 28.7608 |
| 4 | TOP-04 | 3/3 | 10/10 | 166.4 | 36.14 | 0.317 | 23.5209 |
| 5 | TOP-05 | 3/3 | 10/10 | 315.2 | 32.17 | 0.153 | 21.2188 |
| 6 | TOP-06 | 3/3 | 10/10 | 454.8 | 30.19 | 0.241 | 16.716 |
| 7 | TOP-07 | 3/3 | 10/10 | 387.3 | 23.58 | 0.058 | 16.0718 |
| 8 | TOP-08 | 3/3 | 10/10 | 306.3 | 23.74 | 0.161 | 15.6566 |
| 9 | TOP-09 | 3/3 | 10/10 | 310.9 | 18.75 | 0.135 | 12.5988 |
| 10 | TOP-10 | 3/3 | 10/10 | 359.8 | 18.66 | 0.121 | 12.2471 |

## Rejections by stage

- connectivity: 11
- speed: 2
- stability: 2

## Rejected node details

| Stage | Reason | Connectivity | Stability |
|---|---|---:|---:|
| connectivity | https_targets_below_2_of_3 | - | - |
| connectivity | https_targets_below_2_of_3 | - | - |
| stability | only_8_of_10_passed;max_failure_streak_1 | 3 | 8 |
| stability | only_8_of_10_passed;max_failure_streak_1 | 3 | 8 |
| speed | only_0_of_3_downloads_valid | 3 | 10 |
| connectivity | https_targets_below_2_of_3 | - | - |
| connectivity | https_targets_below_2_of_3 | - | - |
| connectivity | https_targets_below_2_of_3 | - | - |
| connectivity | https_targets_below_2_of_3 | - | - |
| connectivity | https_targets_below_2_of_3 | - | - |
| connectivity | https_targets_below_2_of_3 | - | - |
| connectivity | https_targets_below_2_of_3 | - | - |
| connectivity | https_targets_below_2_of_3 | - | - |
| connectivity | https_targets_below_2_of_3 | - | - |
| speed | only_0_of_3_downloads_valid | 3 | 10 |

Measurements are from GitHub Actions. Actual performance can differ by client, ISP, route, time of day, and destination.

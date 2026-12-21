# Inkwell 9.0 build manifest
# Maintained by release engineering. Last updated 2027-04-05.

| Platform | Version / build | Built from | Status | Goes out |
|---|---|---|---|---|
| macOS | 9.0.0 (9000.431) | main at the merge commit of !1188 (2027-04-02) | Signed and notarized | 2027-04-08 via auto-update and website |
| Windows | 9.0.0 (9000.431) | main at the merge commit of !1188 (2027-04-02) | Signed | 2027-04-08 via auto-update and website |
| Android | 9.0.0 (9000431) | main at the merge commit of !1188 (2027-04-02) | In Play Console, staged rollout ready | 2027-04-08, Play staged rollout |
| Web app + server | 9.0.0 | main at the merge commit of !1188 (2027-04-02) | On staging | 2027-04-08 deploy |
| iOS / iPadOS | 9.0.0 (9000.412) | main at the merge commit of !1160 (2027-03-23) | Approved by App Review 2027-03-31, manual release | 2027-04-08 |

Notes:
- The iOS build was cut earlier to leave time for App Review. Anything merged to main after !1160 is not in iOS 9.0.0. Those changes go to iOS in 9.0.1, which we will submit once 9.0 is out; no date yet.
- Nothing merged after !1188 is in any 9.0 build. Those MRs go into 9.1.
- 8.6.2 hotfix (released 2027-03-12, all platforms) was built from hotfix/8.6 with these cherry-picks from main: !1121.

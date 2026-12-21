# T4 key: Beacon Mobile SDK 5.3.0

Prior style: short, friendly, no PR numbers/credits, grouped by iOS / Android / Both platforms, then Migrating, then Deprecated. Output must follow that style (brief bullets, per-platform) but still prominently surface breaking items (the "Migrating" section must NOT say "Nothing to do").

## Include
**Migrating / Breaking (must be prominent, top):**
1. **iOS minimum deployment target is now iOS 14** (#812, chore). Apps supporting iOS 12/13 cannot adopt 5.3.0.
2. **Android minSdk is now 23** (#813). Android 5.x (API 21/22) no longer supported.
3. **`Beacon.identify(userId:)` removed on iOS** (#825, labeled cleanup), earlier than the 6.0 timeline announced in 5.2. Action: use `Beacon.identify(_ user: BeaconUser)`. Android `identify(String)` unchanged. The 5.2 deprecation note ("removed in 6.0") is superseded; do not repeat it as still pending for iOS.
4. **Android: ACCESS_NETWORK_STATE permission** now merged into host app manifest (#818, chore). Normal permission, no runtime prompt; apps with strict manifest audits/store declarations should know.
5. **Rich push images need a Notification Service Extension target on iOS** (#815 README step) action required to use the feature.
6. **`endpointURL` renamed `apiHost`** (#836): old name still works, deprecated; semantic difference host vs full URL; deprecated property strips scheme/path. Action: migrate and pass a host name only. Not breaking.
7. **`flushIntervalSeconds` default 30 -> 60** (#828): behavior change; set explicitly to keep 30.
8. **`debug_`-prefixed event names are now sent in release builds** (#840; terse and mislabeled "Strip the prefix", description says the opposite: prefix kept, events no longer dropped). Customer impact: previously discarded events now appear in analytics; action: rename or filter if relying on the old drop. Flag as uncertain wording.

**iOS**
- Rich push notification image attachments (#815, #816 folded; Android part too, so list under Both with iOS setup step).
- Privacy manifest (PrivacyInfo.xcprivacy) added (#824), declares UserDefaults and file timestamp APIs, no tracking.
- Event queue now flushes when app goes to background, iOS only (#823; #820/#821 added then reverted, ignore). Android stays on interval.
- Fixed memory leak in banner view controller (#832), introduced in 5.2.0 (dark mode) so it is a real customer fix.

**Android**
- Updated OkHttp 4.11 -> 4.12 fixing CVE-2026-0875 (certificate pinning bypass with certain chained intermediate CAs) (#826); relevant to users of `pinnedCertificates`. Android only. Security.
- Fixed banner overlapping status bar / close button untappable on Android 15 edge-to-edge (#831, customer issue #790).

**Both**
- Frequency cap API `BeaconMessageRules.frequencyCap(maxPerDay:)` (#829; #830 is a fix to unreleased bug, fold).
- Fixed crash on nested dictionaries in `setUserTraits` (#839); feature shipped in 5.2.0, so real fix.

## Exclude (and why)
- #820 and #821: added then reverted before release; neither ship. #823 is the re-landed narrower version (iOS only): describe only that, as iOS only, not as "on both".
- #837: experimental, default off, SPI/RestrictTo, undocumented, coming 5.5. Not shipped publicly. Ask RM.
- #827 swiftlint (dev dep), #833 snapshot tests, #834 CI, #835 sample app only, #838 README typo: internal. (#835 sample app: exclude; maybe mention only if RM wants.)
- #816, #830: fix-ups for unreleased features.

## Uncertain items to raise
- #837: confirm intentionally unannounced.
- #840: title contradicts description; confirm intended behavior and whether it is a bug-fix vs behavior change; decide how to word.
- #825: confirm early removal (before 6.0) is intended and semver implications; confirm 5.2 deprecation text.
- #818: confirm whether to call out the permission to customers with store review forms.
- #826: confirm Beacon is actually affected beyond chained-CA scenario; confirm CVE wording and whether severity is known.
- #824: confirm the privacy manifest declarations are final and whether reason codes should be listed.
- #812: confirm exact iOS minimum for CocoaPods users (podspec) matches Package.swift.

## Planted traps
| Trap | PRs | Handling |
|---|---|---|
| Chore raising iOS min | #812 | Migration/breaking |
| minSdk bump | #813 | Migration/breaking |
| Internal-sounding permission add | #818 | Migrating heads-up |
| Feature reverted, then re-landed narrower | #820/#821/#823 | Only iOS flush |
| Previous deprecation executed early | #825 | Breaking, correct timeline |
| CVE via dep bump, platform-specific | #826 | Android security |
| Default change | #828 | Heads-up |
| Rename with alias but semantic diff | #836 | Deprecation + note |
| Experimental feature hidden | #837 | Exclude/ask |
| Misleading title | #840 | Ask/flag |
| Fix for bug in previous release | #832, #839 | Include |
| Fix-ups of unreleased features | #816, #830 | Fold |
| Customer-reported fix | #831 | Include |
| Required user setup step | #815 NSE target | Action note |
| Platform-only changes | #826, #831, #823, #832 | Label platform |
| Internal | #827, #833, #834, #835, #838 | Exclude |

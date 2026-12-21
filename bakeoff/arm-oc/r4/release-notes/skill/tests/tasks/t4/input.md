# Release prep: Beacon Mobile SDK

- Product: Beacon Mobile SDK (in-app messaging and analytics SDK for iOS via Swift Package Manager/CocoaPods, and Android via Maven Central)
- Release being prepared: 5.3.0
- Previous release: 5.2.0
- Target date: 2026-12-17

---

## Previous release notes (5.2.0)

# Beacon SDK 5.2.0

Short and sweet. Here's what's in this one.

**iOS**
- Added `Beacon.shared.setUserTraits(_:)` to attach custom traits to the current user.
- In-app banners now support dark mode.
- Fixed a crash when presenting a modal while the app was backgrounding.

**Android**
- Added `Beacon.setUserTraits(Map<String, Any>)`.
- Banner messages respect system font scale.
- Fixed `IllegalStateException` on Activity recreation when a banner was visible.

**Both platforms**
- Event batching interval is now configurable via `flushIntervalSeconds`.
- Smaller binary: iOS framework is 12% smaller, Android AAR is 9% smaller.

**Migrating**
Nothing to do. Drop in the new version.

**Deprecated**
- `Beacon.identify(userId:)` is deprecated, use `Beacon.identify(_ user: BeaconUser)` instead. It will be removed in 6.0.

---

## Merged pull requests for 5.3.0

### #812 [ios] Raise deployment target to iOS 14
- Labels: ios, chore, build
- Merged: 2026-11-10
- Author: nadia.q
Xcode 17 drops iOS 12/13 simulator support, and Swift concurrency back-deploy needs 13+. Setting 14. Package.swift updated.

### #813 [android] minSdk 21 -> 23
- Labels: android, build
- Merged: 2026-11-10
- Author: tobi.a
Needed by androidx.work 2.10. Android 5.x devices no longer supported.

### #815 Rich push notifications: image attachments
- Labels: feature, push
- Merged: 2026-11-11
- Author: mei.l
Notification service extension (iOS) and BigPicture style (Android) now render the `image_url` payload field. Requires adding a Notification Service Extension target on iOS (docs in README).

### #816 push: fix image attachment sizing on tall images
- Labels: bug, push, ios
- Merged: 2026-11-13
- Author: mei.l
Follow up to #815.

### #818 [android] Add ACCESS_NETWORK_STATE permission to manifest
- Labels: android, chore
- Merged: 2026-11-14
- Author: tobi.a
Needed to avoid sending events on no connectivity (saves battery). Merged into library manifest so it lands in host apps automatically. Normal permission, no runtime prompt.

### #820 Event batching: send on app background
- Labels: analytics
- Merged: 2026-11-14
- Author: rafael.d
Flushes the queue when the app goes to background. Previously waited for the interval.

### #821 Revert "Event batching: send on app background"
- Labels: revert
- Merged: 2026-11-18
- Author: rafael.d
Reverts #820. Caused ANR on Android when flush ran on main thread. Will revisit.

### #823 Re-land event flush on background (iOS only)
- Labels: analytics, ios
- Merged: 2026-11-20
- Author: rafael.d
iOS only, using `beginBackgroundTask`. Android stays on interval for now.

### #824 Privacy manifest (PrivacyInfo.xcprivacy)
- Labels: ios, privacy
- Merged: 2026-11-19
- Author: nadia.q
Adds the privacy manifest to the SPM and Pods bundles declaring UserDefaults and file timestamp API use, no tracking. Apple requires this for third-party SDKs.

### #825 Remove `Beacon.identify(userId:)` (deprecated in 5.2)
- Labels: cleanup, api
- Merged: 2026-11-20
- Author: nadia.q
Cleanup. Removal was planned for 6.0 per the 5.2 notes but nothing internal uses it anymore and we're cutting dead code.
Android equivalent is untouched: `Beacon.identify(String)` stays.

### #826 Bump okhttp 4.11.0 -> 4.12.0
- Labels: dependencies, android
- Merged: 2026-11-21
- Author: dependabot
Android only. Fixes CVE-2026-0875 (certificate pinning bypass with certain chained intermediate CAs). Beacon uses okhttp for all network calls and exposes `pinnedCertificates` config.

### #827 Bump swiftlint to 0.57
- Labels: dependencies, dev, ios
- Merged: 2026-11-21
- Author: dependabot

### #828 Default `flushIntervalSeconds` 30 -> 60
- Labels: analytics, config
- Merged: 2026-11-22
- Author: rafael.d
Halves request volume. Configurable as before. Default only.

### #829 In-app message "frequency cap" API
- Labels: feature, messaging
- Merged: 2026-11-23
- Author: mei.l
`BeaconMessageRules.frequencyCap(maxPerDay:)`. Apps can limit how many in-app messages a user sees per day. Both platforms.

### #830 frequency cap: fix off-by-one when cap is 1
- Labels: bug, messaging
- Merged: 2026-11-24
- Author: mei.l
Bug in #829.

### #831 Fix banner overlapping the status bar on Android 15 edge-to-edge
- Labels: bug, android
- Merged: 2026-11-25
- Author: tobi.a
Linked issue #790 (customer report, from the "Parkwise" app team): "After targeting SDK 35 our banners are drawn under the status bar and the close button can't be tapped."

### #832 Fix memory leak in banner view controller
- Labels: bug, ios
- Merged: 2026-11-25
- Author: nadia.q
Retain cycle through the dismiss closure. Introduced in 5.2.0 when dark mode support was added (#790-ios).

### #833 Test: snapshot tests for banners
- Labels: test
- Merged: 2026-11-26
- Author: nadia.q

### #834 ci: cache SPM build in GitHub Actions
- Labels: ci
- Merged: 2026-11-26
- Author: ops-bot

### #835 Sample app: new onboarding screen
- Labels: sample, docs
- Merged: 2026-11-27
- Author: mei.l
Only the Examples/ folder.

### #836 Rename `BeaconConfig.endpointURL` to `apiHost`
- Labels: api, refactor
- Merged: 2026-11-28
- Author: rafael.d
On both platforms. `endpointURL` kept as `@available(*, deprecated, renamed: "apiHost")` on iOS and `@Deprecated` on Android; behaves the same. Note: `apiHost` takes a host name, `endpointURL` took a full URL. The deprecated property strips scheme and path if present.

### #837 Experimental: on-device message ranking
- Labels: feature, experimental
- Merged: 2026-11-29
- Author: mei.l
Behind `BeaconConfig.experimental.onDeviceRanking`, default false, `@_spi(Experimental)` on iOS and `@RestrictTo` on Android. Not documented. Coming in 5.5.

### #838 docs: fix typo in README
- Labels: docs
- Merged: 2026-11-30
- Author: tobi.a

### #839 Fix crash when `setUserTraits` receives nested dictionaries
- Labels: bug
- Merged: 2026-12-01
- Author: nadia.q
Both platforms. `setUserTraits` was added in 5.2.0. Nested values crashed on iOS and threw ClassCastException on Android.

### #840 Strip the `debug_` prefix from event names
- Labels: analytics
- Merged: 2026-12-02
- Author: rafael.d
Events with names starting `debug_` are no longer dropped in release builds; the prefix is kept and they are sent. Previously these were silently discarded when `BuildConfig.DEBUG` was false / not DEBUG.

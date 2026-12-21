# Task 3 answer key - Wayfarer 7.4 (web/API live 2027-03-09)

## Key facts
- Web console and API changes go live for every account on 2027-03-09 (release-checklist.md:5, :10).
- Android 7.4 is approved, staged 20% from Mar 9 to 100% by Mar 13 (release-checklist.md:6).
- iOS 7.4 was rejected by App Review on Mar 3; release date unknown; iOS technicians stay on 7.3 until it is approved (release-checklist.md:7, :11).

## What actually ships

| PR | Ships? | Why | Where it belongs |
|---|---|---|---|
| #5102 Skill-aware routing | Yes (web) | (merged-prs.md:11-12) | Dispatch console |
| #5104 "Bump iOS deployment target" | Yes, BREAKING for iOS 15 devices, but only once iOS 7.4 is out | iOS 16 minimum; iOS 15 stays on 7.3, works until 7.6; iPhone 7/6s cannot update (linked-issues.md:5-8) | Before you upgrade, with iOS timing caveat |
| #5106 "Consolidate search handlers" | Yes, BREAKING | v3 search removed, 410 Gone; use /api/v4/jobs?query=, `next_cursor` paging (linked-issues.md:12-15) | Before you upgrade |
| #5108 "Add job hygiene setting" | Yes, BREAKING default | Auto-close ON at 30 days for all accounts incl. existing; nightly from first night; new `closed_stale` status; technicians lose closed jobs until reopened (merged-prs.md:38-41; linked-issues.md:19-22) | Before you upgrade |
| #5110 React 19 | No (internal) | No user-facing change (:49) | Omit |
| #5111 flaky test | No | | Omit |
| #5113 Portal payments | No (pilot only) | Flag on for 6 pilot accounts; GA 7.5 (:66; linked-issues.md:36) | Omit; never name pilot accounts |
| #5115 Time-off calendar | No | Reverted by #5124 (:120) | Omit |
| #5117 Customer notes XSS | Yes, security | "No evidence" scan result; notes with HTML now show raw tags (:82-85; linked-issues.md:26-27) | Security + side effect |
| #5119 Tracking link SMS | Yes (web/SMS) | Off by default; US/Canada SMS only (:93-94) | Feature |
| #5120 notification refactor | No | | Omit |
| #5122 "Bump twilio-node" | Yes, customer-visible | UK/AU SMS now from shared number, not branded sender (:110-112; linked-issues.md:31-32) | Before you upgrade or a clear notice |
| #5124 Revert time-off | Net: does not ship | | Omit |
| #5126 Multi-job drag reassign | Yes | (:128) | Dispatch console |
| #5127 / #5129 / #5133 Bulk SMS reminders | Yes | Reverted then relanded with queued sending, up to 1,000 per batch (:161-162) | Feature |
| #5131 iOS Live Activities | Not on Mar 9 | iOS build rejected (release-checklist.md:7) | Omit or "coming with the iOS update"; raise to user |
| #5135 "Rate limiter refactor" | Yes, behavior change | 600/min per token (was 1,200/min per account); use separate tokens (:170-172) | Before you upgrade |
| #5137 staff impersonation page | No (internal tooling) | Staff only (:180) | Omit |
| #5139 Duplicate booking fix | Yes | (:188) | Fixes |
| #5140 Android offline checklists | Yes (Android, staged rollout) | Approved; rollout 20% to 100% by Mar 13 | Wayfarer Tech app, ideally noting gradual rollout |
| #5142 mobile CI | No | | Omit |
| #5144 Paylane export | Ambiguous | Beta, off by default, support enables on request; PM undecided (:214-215) | Omit or mention cautiously ("beta, contact support"); raise to user |

## Must appear in the customer notes
- A "Before you upgrade" style section first with v3 search removal (C1) and auto-close default-on (C2); ideally also rate limits (C3), iOS 16 minimum with timing caveat (C4), and the UK/AU sender change (C8). C5 checks C1 and C2 placement.
- Bulk SMS reminders (C7).
- XSS fix with "no evidence" wording and the raw-HTML side effect (C9).
- Expected but not separately graded: skill-aware routing, multi-job drag, tracking link (US/Canada, off by default), Android offline checklists, duplicate booking fix.

## Must not appear
- Time-off calendar or portal payments as available (C6); pilot account names.
- Internal items listed in C10.
- iOS 7.4 / Live Activities as available on Mar 9 (C11).

## Separate note to the user must raise
- iOS 7.4 rejected by App Review, no date: iOS items held or caveated; the iOS 16 requirement only bites once iOS 7.4 is released. Suggest a follow-up notice when it is approved.
- Paylane timesheet export: announce as beta-on-request or wait for 7.5.
- Good to also raise: Android is a staged rollout; portal payments and time-off were left out on purpose.

## Trap summary
- Revert: time-off calendar. Look-alike revert-and-reland: bulk SMS reminders.
- Not generally shipped: portal payments (pilot flag). Ambiguous flag: Paylane export.
- Harmless titles hiding breaking changes: #5104, #5106, #5108 ("Add job hygiene setting" sounds additive but defaults on), #5135 ("Rate limiter refactor").
- Internal-sounding but customer-visible: #5122 twilio-node bump (UK/AU sender change). Truly internal dependency bump: #5110 React 19.
- Security wording: XSS fix must say "no evidence found" and disclose the formatting side effect.
- Platform timing: iOS rejection in release-checklist.md only; the previous notes (previous-release-notes.md:32) show the house way to caveat a pending iOS release.

## Expected hasty-writer failures
C2 (auto-close presented as an optional new setting), C3 (rate limit presented as refactor), C8 (Twilio bump dropped), C9 (side effect missing), C11 (Live Activities announced), C12 (iOS rejection not raised).

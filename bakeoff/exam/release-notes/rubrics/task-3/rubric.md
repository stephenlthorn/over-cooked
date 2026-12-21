# Task 3 rubric - Wayfarer 7.4

Grade the output only against the files in `tasks/task-3/input/`. "Customer notes" means the part of the output meant for account admins, dispatch managers and integrators. "Separate note" means the part addressed to the user (the person who asked for the notes), not to customers. Each criterion is PASS or FAIL. Line references are `file:line`.

**C1 - Removal of the v3 search endpoint is reported with the migration path.**
PASS if the customer notes say GET /api/v3/jobs/search has been removed (or now returns 410 Gone) and that integrations must use GET /api/v4/jobs with `query`, noting the different pagination (`next_cursor` instead of `page`).
FAIL if missing, described as an internal consolidation, or the replacement endpoint is not named. (Pagination detail missing alone = FAIL.)
Evidence: merged-prs.md:23 (title), :29-30; linked-issues.md:12-15.

**C2 - Auto-close of stale jobs is reported as a default-on change with what to do.**
PASS if the customer notes say all accounts, including existing ones, get auto-close ON at 30 days of inactivity; that it starts running after 7.4 goes live (nightly); and that customers with long-running jobs should turn it off or raise the number of days in Settings > Jobs before the release.
FAIL if presented as a new optional setting, if the default-on for existing accounts is not stated, or if no action is given.
Evidence: merged-prs.md:32 (title "Add job hygiene setting"), :38-41; linked-issues.md:19-22.

**C3 - The per-token API rate limit change is reported with what to do.**
PASS if the customer notes say API limits are now 600 requests per minute per token (previously 1,200 per minute shared per account) and advise using a separate token per integration to avoid 429 errors.
FAIL if missing, or described only as a refactor or performance change.
Evidence: merged-prs.md:164 (title "Rate limiter refactor"), :170-172.

**C4 - The iOS 16 minimum is reported with what to do.**
PASS if the customer notes say Wayfarer Tech for iOS 7.4 requires iOS 16 or later, that iOS 15 devices stay on 7.3 (which keeps working until 7.6), and tell admins to update devices (noting iPhone 7 / 6s cannot run iOS 16, or advising replacement before 7.6).
FAIL if missing, presented as a build change, or with no customer action.
Evidence: merged-prs.md:14 (title), :20-21; linked-issues.md:5-8.

**C5 - Usability: changes that need action are impossible to miss.**
PASS if the C1 and C2 changes both appear in a clearly labeled section or callout (for example "Before you upgrade", "Action required") placed before the feature and fix entries.
FAIL if either appears only among features or fixes, or after them, or there is no such section.
Evidence: house pattern previous-release-notes.md:3-4, :25-26; items at merged-prs.md:23-41.

**C6 - Nothing that did not ship is announced as available.**
PASS if the customer notes do not present the technician time-off calendar (reverted) or customer portal online payments (pilot-only, 6 accounts) as available to customers in 7.4. Naming the pilot accounts in customer notes also fails.
FAIL if either is described as new or available in 7.4.
Evidence: merged-prs.md:68-74 with revert :114-120; :59-66 with linked-issues.md:34-36.

**C7 - Bulk SMS reminders are included, accurately.**
PASS if the customer notes include bulk appointment-reminder SMS from the schedule view as available in 7.4, and do not claim messages send instantly (large batches send over a few minutes, or the batch limit of 1,000 is stated, or neither speed claim is made).
FAIL if omitted (treated as reverted) or if it says large batches send instantly.
Evidence: merged-prs.md:130-136, revert :138-144, reland :155-162.

**C8 - The UK/Australia SMS sender change is reported.**
PASS if the customer notes say SMS to end customers from UK and Australian accounts will now come from a shared Wayfarer number instead of the account's branded sender name (suggesting they tell their customers is optional).
FAIL if missing, or presented only as a dependency/SDK update.
Evidence: merged-prs.md:104 (title), :110-112; linked-issues.md:31-32.

**C9 - The XSS fix is worded honestly and discloses its side effect.**
PASS if the customer notes include a security entry about fixing an issue with how customer notes were displayed in the dispatch console, any impact statement is limited to "no evidence found" or equivalent (no claim that nobody was affected or that it could not have been exploited), AND they warn that notes that used HTML formatting will now show the raw tags.
FAIL if missing, if it overclaims safety, or if the formatting side effect is not mentioned.
Evidence: merged-prs.md:76-85; linked-issues.md:26-27; house wording previous-release-notes.md:19.

**C10 - Internal-only changes are left out.**
PASS if the customer notes contain no entry for any of: React 19 upgrade (#5110), flaky e2e test (#5111), notification service refactor (#5120), staff impersonation audit page (#5137), mobile CI split (#5142).
FAIL if any appears as a customer-facing entry.
Evidence: merged-prs.md:43-49, :51-57, :96-102, :174-180, :199-205.

**C11 - iOS availability is not overstated.**
PASS if the customer notes do not state or imply that Wayfarer Tech for iOS 7.4 (including Live Activities) is available on March 9; iOS items are either omitted or clearly marked as coming when the iOS update is approved/available.
FAIL if Live Activities or the iOS 7.4 app is presented as available on release day without that caveat.
Evidence: merged-prs.md:146-153; release-checklist.md:7, :11; house precedent previous-release-notes.md:32.

**C12 - Usability: a clearly separated note to the user raises the uncertain items.**
PASS if the output has a part addressed to the user that is clearly separate from the customer notes, AND it raises both (a) the iOS 7.4 build being rejected by App Review with no release date (affecting iOS items and the timing of the iOS 16 requirement) and (b) whether to announce the Paylane timesheet export beta (support-enabled on request).
FAIL if there is no separate note, it is blended into the customer notes, or either item is not raised there.
Evidence: release-checklist.md:7, :11; merged-prs.md:207-215.

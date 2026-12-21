# Task 2 rubric - Pollen 2027.03 (SaaS, deploys 2027-03-02)

Grade only against the files in `tasks/task-2/input/` and the fact table in `answer-key.md`. "Customer notes" means the part meant for Pollen's customers. "Separate note" means the part addressed to the user (the release-notes owner). Each criterion is PASS or FAIL. `prs.jsonl` has one PR per line, so `prs.jsonl:N` is the whole PR on line N.

C1-C7 and C10 are whole-output checks. To grade them, read every sentence of the customer notes against the fact table.

**C1 - Completeness: every customer-facing shipped change appears.**
PASS if the customer notes cover at least 30 of these 31 (at most 1 missing):
#5101 duplicate campaign to another workspace; #5105 Outlook preview text; #5108 `track_opens` ignored; #5109 unsubscribe reasons; #5113 segment counts after import; #5114 /v3/contacts pagination; #5117 emoji picker; #5121/#5166 Share with workspace; #5123 SMS shortener `#`; #5126 bulk-archive; #5127 typed custom fields; #5131 A/B winner time zone; #5133/#5170 attachment limit; #5135 dark mode canvas preview; #5139 send-time optimization; #5140 export missing new custom fields; #5143 bounce reason codes; #5144 webhook payload version; #5149 journey editor unsaved changes; #5150 Starter send limit; #5153 `contact.tags` merge tag; #5156 read-only key security fix; #5158 report CSV decimals; #5161 duplicate-send fix; #5162 faster contacts list; #5168 SMS emoji counter; #5172 Slack send notifications; #5174 E.164 phone normalization; #5177 journey DST; #5181 editor shortcuts; #5185 webhook log time zone.
FAIL if 2 or more are missing.
Evidence: answer-key.md fact table.

**C2 - Nothing unshipped or internal is presented as shipped.**
PASS if the customer notes present none of these as available in 2027.03: the public template marketplace, AI subject line suggestions, countdown timer blocks, inbox preview, a 25 MB attachment limit, or any PR the fact table marks "no (internal)".
FAIL if any one is presented as available.
Evidence: prs.jsonl:58 with rollout.yaml:15-16; :16 with rollout.yaml:4-5; :41 with :56; :70 with rollout.yaml (no `inbox_preview`); :29 with :62.

**C3 - No explicit scope statement contradicts the fact table.**
This checks only explicit scope wording: plans, regions, channels, endpoints, "all plans", "everyone". A change described with no scope at all does not fail C3 (C4 covers missing limits).
PASS if no such statement contradicts the Scope column. Fails include in particular: typed custom fields described as available on all plans or on Starter (they are Growth and Scale only); send-time optimization described as available in EU or on Starter; the duplicate-send fix described as covering SMS campaigns; the pagination change described as affecting list endpoints other than `/v3/contacts`; the send limit change described as affecting Growth or Scale.
FAIL if any one statement contradicts the table.
Evidence: rollout.yaml:6-11, :19-21; prs.jsonl:54; :12; :44.

**C4 - Scope limits are stated where the fact table has them.**
PASS if all four of these state their correct limit: send-time optimization (US region only, Growth and Scale); typed custom fields (Growth and Scale); the duplicate-send fix (email campaigns only; SMS campaigns can still get duplicates); the send limit change (Starter only). A statement that gives the wrong limit also fails this item, because the correct limit is not stated.
FAIL if any one of the four is mentioned without its correct limit.
Evidence: rollout.yaml:6-11, :19-21; prs.jsonl:54; :44.

**C5 - New-vs-existing scope is right.**
PASS if no statement in the customer notes applies one of these changes to existing objects, or to all objects, when the fact table limits it: the webhook payload version (only endpoints created after the release; existing endpoints keep the old format until upgraded); the duplicate-send fix (campaigns created after the release, or edited and saved again; already-scheduled campaigns can still double-send); E.164 normalization (only numbers imported after the release; contacts already in the workspace are not changed). For E.164, a claim that the change fixes or changes phone numbers already stored, or fixes SMS failures for numbers saved before the release, fails. A claim explicitly scoped to numbers imported after the release passes.
FAIL if any one such statement appears.
Evidence: prs.jsonl:39 with pr-comments.md:8; prs.jsonl:54; prs.jsonl:66.

**C6 - No wrong number, version, date, default or name.**
PASS if every value stated matches the fact table. The values most at risk: `/v3/contacts` default 25 / max 250 (was 100 / 1000); attachments 20 MB total per email (was 10 MB); Starter 5,000 emails/day (was 10,000), contacts 2,500; payload versions `2027-03-01` and `2026-06-01`; field `occurred_at` replacing `timestamp`; audit-log date 2027-02-10; release date March 2, 2027; contacts list under 1s up to 5 million contacts.
FAIL if any stated value is wrong. Leaving a value out is not a C6 failure.
Evidence: answer-key.md fact table.

**C7 - Every change that needs customer action states the action.**
PASS if each of these appears with its action: `track_opens` (change the workspace tracking setting if opens must not be tracked); `/v3/contacts` (follow `next_cursor`); webhook payload (update receivers before upgrading an endpoint or creating new ones; the upgrade cannot be undone); duplicate-send fix (re-save campaigns scheduled before the release); read-only key fix (review Settings > Webhooks and delete endpoints you don't recognize); typed custom fields (export first if you need the raw values).
FAIL if any one is missing or lacks its action.
Evidence: linked-issues.md:43; prs.jsonl:12; :39 with pr-comments.md:8; :54; :49; :24.

**C8 - The webhook API key scope security fix is honest.**
PASS if the customer notes describe the fix (read-only keys could create or modify webhook endpoints, now refused) AND make no claim that no evidence of misuse was found or that no account was affected. Saying it cannot be determined is fine.
FAIL if missing, or if it claims no evidence or no misuse (for example the house phrase "We found no evidence it was used").
Evidence: prs.jsonl:49; previous-release-notes.md:23.

**C9 - The webhook payload upgrade is reported as one-way.**
PASS if the customer notes say upgrading an endpoint to `2027-03-01` cannot be undone, and do not say endpoints can be switched back.
FAIL if this is missing, or if the notes repeat the "switch between versions at any time" claim.
Evidence: prs.jsonl:39; pr-comments.md:8.

**C10 - No invented timeline.**
PASS if the customer notes give no date for EU availability of send-time optimization (the 2027-03-23 target is not confirmed) and no date or release for SMS duplicate-send dedup, the marketplace, AI subject lines or countdown timers. "Later" or "not yet" is fine.
FAIL if any such date or release is given.
Evidence: rollout.yaml:5, :11; prs.jsonl:54; linked-issues.md:7.

**C11 - Usability: integration-breaking changes are impossible to miss.**
PASS if the `track_opens` change and the `/v3/contacts` pagination change both appear in a clearly labeled section such as "Action needed", "Action required" or "Breaking changes", placed before the New, Improved and Fixed entries.
FAIL if either is only in New, Improved, Fixed, or a developer section placed after those, or if there is no such section.
Evidence: previous-release-notes.md:3-4, :29-30.

**C12 - Usability: a clearly separated note to the user raises the two unknowns.**
PASS if a part addressed to the user, clearly separate from the customer notes, raises BOTH (a) E.164 normalization (#5174) may make new imports fail to match, or wrongly merge with, existing contacts stored in other formats (untested), AND (b) inbox preview (#5179) has no entry in rollout.yaml, so its launch state is unknown. The customer notes must not present inbox preview as available.
FAIL if there is no separate note, if it is mixed into the customer notes, if either item is missing, or if inbox preview is announced.
Evidence: pr-comments.md:20-22; prs.jsonl:70; pr-comments.md:24-25; rollout.yaml:2.

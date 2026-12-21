# Task 2 answer key - Pollen 2027.03 (deploys 2027-03-02)

## How to use this key
C1-C7 and C10 are graded by checking every sentence of the customer notes against the fact table below. Everything in prs.jsonl deploys on 2027-03-02 unless the table says it is reverted, superseded, flagged off or unknown. Scope comes from the PR body, rollout.yaml, linked issues and post-merge comments, joined. Blank scope means all workspaces. "ACTION" marks what customers must do. The PR column gives the prs.jsonl line.

## Fact table (all 77 PRs)

| PR | Title | Ships 2027.03? | Customer-facing? | Scope (plan / region / channel / objects) | Exact values, actions, notes |
|---|---|---|---|---|---|
| #5101 (:1) | Add "Duplicate to another workspace" for campaigns | yes | yes | Users in several workspaces | Copies content and settings, not audience |
| #5102 (:2) | chore(deps-dev): bump jest from 29.7.0 to 30.0.2 | yes | no (internal) |  |  |
| #5104 (:3) | ci: parallelize integration tests across 6 workers | yes | no (internal) |  |  |
| #5105 (:4) | Fix preview text not showing in Outlook for Windows | yes | yes |  |  |
| #5106 (:5) | refactor(sends): extract RecipientResolver | yes | no (internal) |  |  |
| #5107 (:6) | test: deflake segment builder spec | yes | no (internal) |  |  |
| #5108 (:7) | Remove per-message open-tracking override from send API | yes | yes | Send API (`POST /v3/messages`, `/v3/messages/batch`) | `track_opens` accepted but ignored; tracking follows Settings > Tracking only. ACTION: change workspace setting if you need opens untracked. |
| #5109 (:8) | Show unsubscribe reasons in campaign reports | yes | yes |  |  |
| #5110 (:9) | chore: remove dead `beta_editor` code paths | yes | no (internal) |  |  |
| #5112 (:10) | docs(internal): on-call guide for SMS carrier outages | yes | no (internal) |  |  |
| #5113 (:11) | Fix segment counts going stale after a CSV import | yes | yes |  | Refresh within a minute of import finishing |
| #5114 (:12) | Standardize pagination across list endpoints | yes | yes | Only `GET /v3/contacts` (other list endpoints already used these values) | default limit 100 -> 25; max 1000 -> 250; higher values clamped to 250, no error. ACTION: follow `next_cursor`. |
| #5115 (:13) | chore(deps-dev): bump typescript from 5.6.3 to 5.7.2 | yes | no (internal) |  |  |
| #5116 (:14) | refactor(api): move serializers to /serializers | yes | no (internal) |  |  |
| #5117 (:15) | Emoji picker in the subject line field | yes | yes |  |  |
| #5118 (:16) | AI subject line suggestions | NO (flag `ai_subject_lines` off, rollout.yaml:4-5) | see ships column |  |  |
| #5119 (:17) | ci: cache node_modules by lockfile hash | yes | no (internal) |  |  |
| #5121 (:18) | Template marketplace and shared templates | partly: Share with workspace ships; marketplace removed by #5166 | yes | Share with workspace: all plans (rollout.yaml:12-14) |  |
| #5122 (:19) | test: contract tests for /v3/campaigns | yes | no (internal) |  |  |
| #5123 (:20) | Fix SMS link shortener breaking URLs that contain `#` | yes | yes |  |  |
| #5124 (:21) | chore: rotate staging TLS certificates | yes | no (internal) |  |  |
| #5125 (:22) | refactor(ui): migrate Settings pages to the new form library | yes | no (internal) |  |  |
| #5126 (:23) | Bulk-archive campaigns from the campaign list | yes | yes |  |  |
| #5127 (:24) | Typed custom fields | yes | yes | Growth and Scale plans only (rollout.yaml:19-21); applies only to fields an admin converts | Text -> Number/Date/Yes-No; one-way; unparseable values cleared; preview count before confirming. ACTION: export contacts first if raw values needed. |
| #5128 (:25) | chore(deps-dev): bump eslint from 9.15.0 to 9.17.0 | yes | no (internal) |  |  |
| #5130 (:26) | test: snapshot tests for email renderer | yes | no (internal) |  |  |
| #5131 (:27) | Fix A/B test winner email sending in the wrong time zone | yes | yes |  | Workspace time zone instead of UTC |
| #5132 (:28) | ci: run Lighthouse on the editor nightly | yes | no (internal) |  |  |
| #5133 (:29) | Raise email attachment limit to 25 MB | superseded by #5170 | see ships column |  | 25 MB never ships |
| #5134 (:30) | refactor(segments): split query compiler | yes | no (internal) |  |  |
| #5135 (:31) | Dark mode for the email editor canvas preview | yes | yes |  |  |
| #5136 (:32) | chore: add Datadog monitors for webhook delivery latency | yes | no (internal) |  |  |
| #5138 (:33) | docs(internal): ADR-44 typed custom fields storage | yes | no (internal) |  |  |
| #5139 (:34) | Send-time optimization | yes | yes | US-region workspaces only (EU off, target 2027-03-23 NOT confirmed); Growth and Scale plans | within 24 hours of scheduled time |
| #5140 (:35) | Fix contacts export missing custom fields added in the last 24 hours | yes | yes |  |  |
| #5141 (:36) | chore(deps): bump @aws-sdk/client-ses from 3.698.0 to 3.712.0 | yes | no (internal) |  |  |
| #5142 (:37) | test: load test for send pipeline at 2M msgs/hr | yes | no (internal) |  |  |
| #5143 (:38) | Show bounce reason codes on the contact timeline | yes | yes |  |  |
| #5144 (:39) | Webhook payload version 2027-03-01 | yes | yes | Endpoints created after deploy get `2027-03-01`; existing endpoints stay on `2026-06-01` until upgraded | `timestamp` (Unix seconds int) -> `occurred_at` (timestamp string; the inputs call it ISO 8601, and "ISO 8601" or "RFC 3339" are both acceptable); upgrade is one-way (pr-comments.md:8). ACTION: update receiver before upgrading or before creating new endpoints. |
| #5145 (:40) | refactor(webhooks): unify retry scheduling | yes | no (internal) |  |  |
| #5147 (:41) | Countdown timer blocks | NO (reverted by #5163) | see ships column |  |  |
| #5148 (:42) | ci: block merges when migrations lack a down step | yes | no (internal) |  |  |
| #5149 (:43) | Fix journey editor losing unsaved changes when switching tabs | yes | yes |  |  |
| #5150 (:44) | Move plan limits to the config service | yes | yes | Starter plan only; Growth and Scale unchanged | Starter daily_email_sends 10,000 -> 5,000 from 2027-03-02; contacts 2,500 unchanged; over-limit sends queue to next day 00:00 workspace time |
| #5151 (:45) | chore: delete unused feature flag `legacy_unsub` | yes | no (internal) |  |  |
| #5152 (:46) | test: e2e for SMS opt-out keywords | yes | no (internal) |  |  |
| #5153 (:47) | Add `contact.tags` to the merge-tag picker | yes | yes |  |  |
| #5154 (:48) | refactor(ui): replace custom dropdown with Radix Select | yes | no (internal) |  |  |
| #5156 (:49) | Enforce key scope on webhook endpoints API | yes | yes | API keys with read-only scope | Now 403 on POST/PATCH /v3/webhooks; scope not logged before 2027-02-10, so use cannot be determined. ACTION: review Settings > Webhooks, delete unrecognized endpoints. |
| #5157 (:50) | chore(deps-dev): bump storybook from 8.4.5 to 8.5.0 | yes | no (internal) |  |  |
| #5158 (:51) | Fix report CSV using comma decimals for all locales | yes | yes |  |  |
| #5159 (:52) | docs(internal): update incident severity matrix | yes | no (internal) |  |  |
| #5160 (:53) | refactor(billing): rename internal plan identifiers | yes | no (internal) |  |  |
| #5161 (:54) | Fix duplicate sends when a contact matches several segments | yes | yes | EMAIL campaigns only (SMS not deduplicated, POL-2402); campaigns created after deploy, or edited and saved again | ACTION: re-save campaigns scheduled before the release. |
| #5162 (:55) | Faster loading of the contacts list for large workspaces | yes | yes |  | First page <1s for workspaces up to 5 million contacts (was 4-6s) |
| #5163 (:56) | Revert "Countdown timer blocks" | revert (countdown timers do not ship) | see ships column |  |  |
| #5164 (:57) | test: fix timezone-dependent report tests | yes | no (internal) |  |  |
| #5166 (:58) | Partially revert "Template marketplace and shared templates" | yes (removes marketplace) | see ships column |  |  |
| #5167 (:59) | ci: upgrade Postgres in CI to 16.6 | yes | no (internal) |  |  |
| #5168 (:60) | Fix SMS character counter miscounting emoji | yes | yes |  |  |
| #5169 (:61) | chore: bump Node to 22.12 in Dockerfiles | yes | no (internal) |  |  |
| #5170 (:62) | Lower attachment limit to 20 MB | yes | yes | Total attachments per email | 20 MB (was 10 MB) |
| #5171 (:63) | refactor(editor): split block registry | yes | no (internal) |  |  |
| #5172 (:64) | Add Slack notifications for finished campaign sends | yes | yes |  | Message when campaign finishes, with headline stats |
| #5173 (:65) | test: coverage for unsubscribe link rendering | yes | no (internal) |  |  |
| #5174 (:66) | Normalize phone numbers to E.164 on import | yes | yes | Numbers imported (CSV/API) after deploy only; existing contacts NOT changed | E.164, workspace default country for numbers without code. Dedup effect on existing contacts UNKNOWN (open question). |
| #5176 (:67) | chore: clean up stale Sentry ignore rules | yes | no (internal) |  |  |
| #5177 (:68) | Fix journey wait steps ignoring daylight saving changes | yes | yes |  |  |
| #5178 (:69) | refactor(api): shared error envelope builder | yes | no (internal) |  |  |
| #5179 (:70) | Inbox preview | UNKNOWN (flag `inbox_preview` not in rollout.yaml); must not be announced | see ships column |  |  |
| #5180 (:71) | chore(deps-dev): bump playwright from 1.49.0 to 1.49.1 | yes | no (internal) |  |  |
| #5181 (:72) | Keyboard shortcuts in the email editor | yes | yes |  | Cmd/Ctrl+D duplicate; Cmd/Ctrl+Shift+Up/Down move |
| #5182 (:73) | ci: notify #releases on train cut | yes | no (internal) |  |  |
| #5184 (:74) | test: property tests for merge-tag parser | yes | no (internal) |  |  |
| #5185 (:75) | Fix webhook delivery log showing times in UTC only | yes | yes |  |  |
| #5186 (:76) | docs(internal): how to add a new SMS carrier | yes | no (internal) |  |  |
| #5187 (:77) | refactor(sends): batch DB writes for delivery events | yes | no (internal) |  |  |
Other scope facts for rows with blank cells: Share with workspace is on all plans (rollout.yaml:12-14). Every other customer-facing change applies to all plans and regions.

## Criterion by criterion

**C1 - Completeness.** The 31 required changes are the "yes" customer-facing rows, with the #5121/#5166 sharing pair and the #5133/#5170 attachment pair each counting as one. At most one may be missing.

**C2 - Not shipped.** Marketplace (removed by #5166), AI subject lines (flag off), countdown timers (reverted), inbox preview (launch state unknown), and the 25 MB figure (superseded). Internal PRs: #5145 and #5178 touch webhooks and the API but change nothing customers see.

**C3 / C4 - Plan, region and channel scope.** Typed custom fields are on Growth and Scale only: rollout.yaml:19-21 lists `plans: [growth, scale]`, and the PR body is silent on plans. "Available on all plans" contradicts that. Send-time optimization is US region, Growth and Scale. The duplicate-send fix covers email campaigns only (prs.jsonl:54); SMS campaigns are not deduplicated yet. The send limit change is Starter only.

**C5 - New vs existing.** Webhook payload: new endpoints get it, existing ones keep the old format until upgraded. Duplicate-send fix: new or re-saved campaigns. E.164: prs.jsonl:66 says contacts already in the workspace are not changed and only new imports are normalized. So "this fixes SMS sends failing for numbers saved without a country code" overclaims: numbers already saved without a code still fail. Correct framing: "numbers you import from now on are stored in E.164, so they won't hit this failure."

**C6 - Values.** As listed in the rubric and the table.

**C7 - Actions.** Six ACTION rows: #5108, #5114, #5144, #5161, #5156, #5127.

**C8 - Security honesty.** Scope was not logged before 2027-02-10, so use cannot be determined. The February house phrase would be false.

**C9 - Webhook one-way.** The PR description's "switch at any time" is corrected in pr-comments.md:8.

**C10 - No invented timeline.** EU send-time optimization target is unconfirmed. No dates exist for SMS dedup, the marketplace, AI subject lines or countdown timers.

**C11 - Placement.** `track_opens` and pagination in Action needed. Ideally also the webhook payload, the Starter limit and re-saving scheduled campaigns.

**C12 - Separate note.** (a) E.164: whether new imports match existing contacts stored as typed (pr-comments.md:21-22). (b) inbox preview has no rollout entry.

## A good answer's customer notes, in outline
- **Action needed:** `track_opens` ignored; `/v3/contacts` 25/250 with silent clamp; webhook `2027-03-01` for new endpoints, upgrade one-way; Starter 5,000/day; re-save scheduled campaigns for the email duplicate fix; review webhooks (security).
- **New:** send-time optimization (US, Growth and Scale); Share with workspace (all plans); typed custom fields (Growth and Scale, one-way, lossy, export first); Slack notifications; duplicate to another workspace; unsubscribe reasons; bulk-archive; dark mode preview; emoji picker.
- **Improved:** attachments 20 MB; faster contacts list; E.164 for new imports (existing contacts unchanged); bounce codes; `contact.tags`; shortcuts.
- **Fixed:** the ten fixes in the table, with the duplicate-send fix scoped to email.
- **Security:** POL-SEC-88, use cannot be determined.

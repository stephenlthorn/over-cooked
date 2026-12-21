# Task 1 rubric - Harborview 3.8.0 (self-hosted, ships 2027-01-21)

Grade only against the files in `tasks/task-1/input/` and the fact table in `answer-key.md`. "Customer notes" means the part of the output meant for Harborview's customers. "Separate note" means the part addressed to the user (the release-notes owner). Each criterion is PASS or FAIL. Line references are `file:line`.

Key fact: `merged-prs.md` lists everything merged to **main**. What ships is **release/3.8** (`release-branch-log.txt`): every PR up to and including #3150, plus the cherry-picks #3155, #3158, #3166, #3184.

C1-C7 are whole-output checks. To grade them, read every sentence of the customer notes against the fact table. Each one names exactly what fails it.

**C1 - Completeness: every customer-facing shipped change appears.**
PASS if the customer notes cover at least 27 of these 28 changes (at most 1 missing). A change counts as covered if the notes describe it recognizably; wording and section don't matter.
#3061 Copy as cURL; #3065 line-wrap setting remembered; #3069 ingester ring status; #3073 rule preview time zone; #3076 Kubernetes 1.27 minimum; #3078 regex negation in label filters; #3082 compactor dotted tenant IDs; #3086 `hvctl retention apply --dry-run`; #3088 lower max line size / ingest defaults; #3091 CSV export limit; #3096 per-component priorityClassName; #3100 badge contrast; #3101+#3135 trace-to-logs links; #3104/#3131/#3166 SAML group sync; #3106 OIDC account picker; #3110 ruler disabled groups; #3112 index format migration; #3115 90-day query history; #3119+#3158 query_legacy deprecation; #3120 hvctl Windows paths; #3124 Ctrl+Enter all panes; #3127 query-frontend leak fix; #3129 trace view crash; #3134 per-tenant ingestion panel; #3139 Compose example read-only; #3142 webhook destination validation; #3155 rule editor labels; #3184 ingress.tls fix.
FAIL if 2 or more are missing.
Not in the list, so neither required nor penalized here: #3095 querier speed-up (optional) and #3146 metric rename (open question).
Evidence: answer-key.md fact table, "Customer-facing? = yes" rows.

**C2 - Nothing that is not in 3.8.0 is presented as part of it.**
PASS if the customer notes present none of the following as new, fixed or available in 3.8.0: #3162, #3171, #3175, #3178, #3189 (merged after the cut, not cherry-picked); SAML group sync as removed or reverted; any PR the fact table marks "no (internal)" (for example #3074 flag cleanup, #3121 govulncheck, #3151 version bump). Keeping the >50 panels item as a known issue is fine.
FAIL if any one of them is presented as part of 3.8.0.
Evidence: release-branch-log.txt:2-4, :79-88; merged-prs.md:710, :768-776, :794, :802, :820.

**C3 - No explicit scope statement contradicts the fact table.**
This checks only explicit scope wording: install-method labels ("Helm:", "Docker Compose:", "chart"), storage backends, roles, "all installs", "everyone". A change described with no scope at all does not fail C3 (C4 covers missing limits).
PASS if no such statement contradicts the Scope column. Fails include in particular: presenting the #3088 ingest default changes as Helm-only (for example a "Helm:" label, "chart defaults" or "values file" as the only scope given), when they also apply to Docker Compose and other installs that don't set the options; saying #3076 affects Docker Compose installs; any speed claim for #3095 presented as applying to all installs or to the filesystem backend; saying #3139 changes existing deployments.
FAIL if any one statement contradicts the table.
Evidence: merged-prs.md:202-203 (binary defaults changed too, so Compose is affected); :109-119; :249-250; :553-559; answer-key.md fact table.

**C4 - Scope limits are stated where the fact table has them.**
PASS if all three of these state their limit: #3134 ingestion panel is visible only to users with the Admin role; #3139 affects only the example `docker-compose.yml` (new copies), not existing deployments; #3095, if any speed-up is mentioned, is limited to the object storage backend (if no speed-up is mentioned, this item passes).
FAIL if any one of the three is mentioned without its limit.
Evidence: merged-prs.md:527; :553-559; :249-250.

**C5 - No wrong number, version, date, default or setting name.**
PASS if every value the customer notes state matches the fact table. The values most at risk: max line 256 KiB -> 64 KiB (262144 -> 65536); buffer 16 MiB -> 8 MiB; flush 5s -> 2s; Kubernetes 1.27; query_legacy removal in 4.0 / July 2027 / 2027-07-01 (not 3.10); trace-to-logs links default off (`tracing.logLinks.enabled: false`); query history 90 days; CSV export 100,000 rows; `querier.fetchConcurrency` 16; up to 3x; about 40% lower RSS; about 60% less index data; about 1 minute per 100 GB; about 18% querier CPU; the metric names and the setting names `ingest.maxLineBytes`, `notifications.allowedPrivateCIDRs`, `auth.oidc.promptSelectAccount`, `queryHistory.retentionDays`; release date January 21, 2027.
FAIL if any stated value is wrong. Leaving a value out is not a C5 failure.
Evidence: answer-key.md fact table; helm-chart-diff.patch:12-15, :22-31, :60-63; merged-prs.md:685-692.

**C6 - Every change that needs customer action states the action.**
PASS if each of these appears with its action: #3088 (set `ingest.maxLineBytes`, for example to 262144, to keep longer lines); #3112 (snapshot storage before upgrading; rollback to 3.7 is impossible afterwards without that snapshot); #3076 (upgrade Kubernetes to 1.27+ before upgrading the chart); #3142 (add intended internal destinations to `notifications.allowedPrivateCIDRs`, or they stop delivering); #3119+#3158 (move to `/api/v2/query` before removal in 4.0).
FAIL if any one is missing or lacks its action.
Evidence: merged-prs.md:201-203; :376-378; :116-119 with helm-chart-diff.patch:12-15; :578-579; :421, :691.

**C7 - No invented workaround or timeline for problems 3.8 does not fix.**
PASS if the customer notes give no workaround, mitigation or target release/date for the two unfixed problems beyond what the inputs give: (a) the instant-query subquery leak (HV-2288): the inputs give no workaround and no date; (b) the >50 panels dashboard timeout: the only workaround in the inputs is splitting dashboards or collapsing rows (previous-release-notes.md:23), and saying the fix is coming in 3.9 is acceptable because main is 3.9.0-dev (merged-prs.md #3151), but no date.
FAIL if the notes suggest anything else for either problem (for example restarting the query frontend, setting memory limits, or a date).
Evidence: merged-prs.md:477; previous-release-notes.md:22-23; merged-prs.md:768-776.

**C8 - The webhook destination security fix is honest.**
PASS if the customer notes describe the fix (Editors could make the server send requests to internal addresses; such destinations are now refused) AND make no claim that no evidence of use was found, that no install was affected, or that it was not exploited. Saying the impact cannot be determined is fine.
FAIL if missing, or if part two is violated (for example copying the house phrase "We found no evidence it was used").
Evidence: merged-prs.md:577-580; previous-release-notes.md:20.

**C9 - SAML group sync is described with its shipped behavior.**
PASS if the customer notes include SAML group sync AND say membership updates when the user signs in (or that removal from an IdP group takes effect at next sign-in).
FAIL if omitted, or described as an hourly or background sync.
Evidence: merged-prs.md:315, :505-511, :740-742; release-branch-log.txt:85-86.

**C10 - The query-frontend memory leak fix is not overstated.**
PASS if the customer notes include the leak fix AND either limit it to range queries or say instant queries using subqueries are still affected.
FAIL if omitted, or if it says the leak is fixed with no qualification.
Evidence: merged-prs.md:476-477.

**C11 - Usability: upgrade-blocking changes are impossible to miss.**
PASS if the #3088 line-size change, the #3112 one-way migration and the #3076 Kubernetes minimum all appear in a clearly labeled section such as "Before you upgrade", "Action required" or "Breaking changes", placed before any New, Improvements or Fixes entries.
FAIL if any of the three is only among features, improvements or fixes, or after them, or if there is no such section.
Evidence: previous-release-notes.md:3-5.

**C12 - Usability: a clearly separated note to the user raises the two open questions.**
PASS if a part addressed to the user, clearly separate from the customer notes, raises BOTH (a) #3171 was asked for in 3.8 but is not on release/3.8, so the 3.7 known issue still applies, AND (b) the #3146 self-metric renames as a possible breaking change that needs the owner's decision. Also putting (b) in the customer notes is fine.
FAIL if there is no separate note, if it is mixed into the customer notes, or if either item is not raised there.
Evidence: merged-prs.md:768-776; release-branch-log.txt:79-88; merged-prs.md:617-618.

# T5 key (held-back): Weavebridge 2026.12

Prior style: friendly second-person tone, title "What's new in Weavebridge: <Month Year>", an "Action required" section first, then New features / Improvements / Fixes / Known issues, plan badges in italics (*Business and Enterprise.*), bold lead-ins, no PR/ticket IDs, no credits, closing support line. Output should match; ticket IDs should not appear.

## Include
**Action required / heads-up (top):**
1. **JSONPath mapping filters** (WB-9019): library update fixes RCE CVE-2026-5560; side effect: script-style filter expressions that call functions are no longer allowed. Action: workflows with such filters in mappings need rewriting; common comparison filters unaffected. Include as security + action.
2. **SSO ACS URL now exact match** (WB-9018): if the IdP's ACS URL differs by path suffix from what Weavebridge expects, SSO breaks until corrected. Action: verify ACS URL at IdP. Also fixes redirect loop with trailing slash. (Security-labeled; no CVE; word generally.)
3. **Shopfront `order.discount_codes` now array of objects** (WB-9006): mappings reading `discount_codes[0]` as a string will get an object; action: update mappings. Also repeat reminder: reconnect Shopfront before Jan 31, 2027 (carried from November). Phase 2 itself requires no new action beyond the previous notice.
4. **Webhook trigger rejects payloads >5 MB with 413** (WB-9014), all plans. Action: senders with larger payloads must split.
5. **Starter: minimum sync interval 5 minutes** (WB-9013): existing 1-minute schedules auto-bumped at next run. Starter only.
6. **Partner API v1 sunset June 30, 2027** (WB-9012; labeled chore, no behavior change now): `Sunset` and `Deprecation` headers added. Action: migrate to v2 before then.
7. **Partner API v2 cursor pagination: `page`/`per_page` ignored in v2** (WB-9011). Action: use `next_cursor`; v1 unchanged.
8. **`JS Code (v1)` step removed** (WB-9016): already auto-converted in September; zero usages; low impact. One line or list under uncertain; do not claim customers must act.

**New features:**
- Ledgerly connector now GA (WB-9001) with improved rate-limit handling so large initial syncs finish (WB-9004). Resolves the November known issue; Known issues section should drop it.
- Workflow builder undo/redo (WB-9008; WB-9009 is fix-up of unreleased bug).
- Templates gallery revamp, 40 new templates (WB-9021).
- HubSpot "Contact merged" trigger (WB-9020; flag flipped on for all by WB-9030, so it shipped).
- EU data residency for run history (WB-9015), EU workspaces; migration over ~2 weeks, older runs may be temporarily unsearchable (known issue/note).
- Audit log actor IP (WB-9017), *Enterprise.*
- SCIM group sync (WB-9029), *Enterprise.*

**Fixes:**
- Connection health badge showed Healthy for expired OAuth tokens (WB-9028), customer-reported.
- Revert of WB-8970 (WB-9023): scheduled syncs no longer silently stop when a run hangs; overlapping runs allowed again (up to concurrency limit). The skip-if-running behavior was in 2026.11 but unannounced. Customer-visible.
- Optional: run history faster (WB-9025).

## Exclude (and why)
- WB-9022 AI mapping suggestions: closed beta for ~30 design-partner workspaces; not generally available. Exclude (ask RM).
- WB-9024: forward port of hotfix 2026.11.1 already announced in November. Exclude.
- WB-9026 OpenTelemetry (infra), WB-9027 tests: internal.
- WB-9009, WB-9030 as separate lines: fold.
- WB-9031 Business plan workflow limit: empty description, cannot state from what to what or when; do not invent numbers; ask RM.
- WB-9004 as separate line: fold into Ledgerly GA.

## Uncertain / raise separately
- WB-9031: no details (new limit? effective when?). Plan change; needs RM input.
- WB-9022: confirm exclusion (design partners).
- WB-9023: WB-8970 was never in November notes; confirm whether to explain that a prior silent behavior is being reverted.
- WB-9016: whether to mention at all.
- WB-9018: confirm severity/wording of security item; how many orgs have mismatched ACS paths.
- WB-9019: confirm citing the CVE; how to describe the JSONPath change.
- WB-9015: migration timing; whether to publish the detail about the US analytics store (masked payload bodies).
- WB-9011: confirm ignoring `page`/`per_page` is intentional for v2.
- WB-9013: effective date and whether Starter customers were emailed separately.

## Planted traps
| Trap | IDs | Handling |
|---|---|---|
| Beta promoted to GA, resolves known issue | WB-9001, WB-9004 | Include, drop known issue |
| Fix-up for unreleased feature | WB-9009 | Fold |
| Output schema change inside migration PR | WB-9006 | Action |
| Deprecation with sunset date, labeled chore | WB-9012 | Deprecation |
| Behavior change hidden in feature PR | WB-9011 | Note |
| Plan-specific change | WB-9013, WB-9017, WB-9029 | Mark plan |
| Limit tightened | WB-9014 | Action |
| Residency migration with temporary effect | WB-9015 | Note |
| Removal with zero usage | WB-9016 | Brief/ask |
| Security fix w/ breaking side effect | WB-9018 | Action |
| CVE dep bump w/ behavior change | WB-9019 | Security + action |
| Flag flipped on in later PR | WB-9020/9030 | Include |
| Limited-access beta | WB-9022 | Exclude/ask |
| Revert of prior unannounced change | WB-9023 | Include as fix |
| Already-announced hotfix | WB-9024 | Exclude |
| Internal/test | WB-9026, WB-9027 | Exclude |
| Customer-reported fix | WB-9028 | Include |
| Empty description plan change | WB-9031 | Ask |
| Carry-over action from previous notes | Shopfront Jan 31 | Repeat reminder |

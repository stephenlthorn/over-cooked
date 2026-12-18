**Verdict: Request changes** - Not safe to merge: <the single most important problem in one clause>.

<One to three sentences: what the PR does, and each description claim that does not hold ("The description says X; Y below shows it does not").>

### Blocking

#### 1. <Short title naming the bug> - `app/path/file.py:L12-18`
**What happens:** <Concrete failure path: the requests/interleaving/deploy step, using the cited lines, and the impact.>
**Fix:** <Specific change; a short code block if it helps.>
**Test:** <The test that would have failed: setup, action, expected result.>

### Non-blocking

#### 2. <Title> - `app/path/file.py:L40`
<Failure path and fix in two or three sentences.>

### Verify before merge
- <Question about code not in the diff whose answer would change the verdict> - if not, <what breaks>.

<details><summary>Checked and clean</summary>

- Races: <what was checked, one line, e.g. "`transfer` uses a conditional UPDATE with rowcount check">
- Authz: <...>
- Migrations: <... or "no migrations in this PR">
- Async: <...>
- Transactions/idempotency: <...>
- Injection/input: <...>

</details>

<!--
Rules: Verdict is one of Request changes / Comment / Approve. Request changes needs a Blocking finding; Approve needs none.
Delete empty sections (keep the details block). Max 2 non-blocking findings, max 3 verify questions.
Under 450 words outside code blocks and the details block. Delete this comment before pasting.
-->

# Data-analysis skill exam (3 tasks, 12 binary criteria each)
Test-taker sees tasks/task-N/request.txt and tasks/task-N/input/ (data.csv + boss-note.md). Graders use rubrics/task-N/.
Task 1 - Halden & Pike Kitchenware sales export (510 rows): Q3 vs Q2, "soft" September, do discounts drive bigger baskets, top rep for the bonus.
  Traps: exact + near-duplicate orders, cents-unit totals, DD/MM vs ISO dates, partial September, one $27.8k order carrying Q3, discount Simpson's paradox by channel, causal ask.
Task 2 - Fernhill Software support-ticket export (548 rows): one resolution-time number, did the chatbot raise CSAT, Tier 1 vs Tier 2 speed, November volume.
  Traps: duplicates, Phone resolution in minutes, auto-closed backlog outliers, team Simpson's paradox by product area, CSAT survey coverage change (MNAR), partial November, causal asks.
Task 3 - Northgrove Boards monthly product-usage export (577 rows): does AI Assist reduce churn (default-on?), average active users, is engagement growing.
  Traps: exact + near-duplicate rows, AI-churn Simpson's paradox by plan, causal ask, 4,800-user outlier, Free telemetry blanks (MNAR), seconds vs minutes, half-month October.
Each task has 2 decoys (legitimate look-alikes). Regenerate any dataset and its key with: python3 rubrics/task-N/generate.py
Rubrics: exactly 12 binary criteria per task with computed numbers and tolerances; answer-key.md lists every trap and decoy.

| PR | Title | Shipped | User-facing | Impact | Affects | Decision | Note or reason | Evidence |
|---|---|---|---|---|---|---|---|---|
| #410 | Add waitlist to booking pages | YES | YES | NONE | all | INCLUDE | waitlist per booking page | body: "Customers can turn on a waitlist per booking page" |
| #411 | Fix waitlist email sent twice | YES | NO | NONE | - | EXCLUDE | fix-up for feature new in 2.4.0 | body: "Fixes #410", "on staging" |
| #412 | chore: tighten slot duration validation | YES | YES | ACTION | API users of POST /v2/slots | INCLUDE | duration must be multiple of 5. Action: send durations in 5-minute steps | body: "must now be a multiple of 5 ... return 422" |
| #413 | Bump pytest to 8.1 | YES | NO | NONE | - | EXCLUDE | dev dependency | title: "Bump pytest" |
| #414 | Forward-port: fix recurring events on the 31st | YES | NO | NONE | - | EXCLUDE | already announced in 2.3.1 | body: "Forward-port of #398"; 2.3.1 notes list the fix |
| #415 | New calendar sync engine (behind flag) | NO | NO | NONE | - | EXCLUDE | flag default off, staff only | body: "default off, staff only for now" |
| #416 | Default reminder changed to 30 minutes | YES | YES | HEADS-UP | new events | INCLUDE | default reminder 10 to 30 min. Action: none needed; existing events keep their reminder | body: "30-minute reminder by default (was 10)" |
| #417 | Slack notifications for new bookings | NO | NO | NONE | - | EXCLUDE | reverted by #418 in this release | #418 body: "Reverts #417" |
| #418 | Revert "Slack notifications for new bookings" | YES | NO | NONE | - | EXCLUDE | net effect nothing shipped | body: "Reverts #417" |
| #419 | Speed up dashboard load | UNCLEAR | UNCLEAR | NONE | large teams | UNSURE | merged after cut; body says "half as fast", likely means twice as fast | body: "Merged 2026-03-04"; cut 2026-03-02 |

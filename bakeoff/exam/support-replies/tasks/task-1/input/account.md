# Account record: BL-ACC-20417

## Customer
- Organization: Harbor Street Physio
- Primary contact: Dana Okafor, Practice Manager (Account Owner)
- Email: dana@harborstreetphysio.example
- Time zone: America/New_York (ET, UTC-5 in November and December)
- Hosting region: US-East

## Plan
- Plan: Team (monthly), customer since 2025-03-01
- Seats: 8 (5 included + 3 additional)
- Recurring charge: $240.00 base + 3 x $15.00 seats = $285.00 per month
- Tax: $0.00 (tax-exemption certificate on file)
- Payment method: Visa ending 4417
- Next billing date: 2027-01-01

## Billing history (most recent first)
| Date       | Item                                  | Amount    | Status |
|------------|---------------------------------------|-----------|--------|
| 2026-12-09 | Refund REF-77120 for TXN-50981        | -$285.00  | Issued to Visa 4417 |
| 2026-12-01 | Invoice INV-2026-12 (Team, 8 seats)   | $285.00   | Paid (TXN-51644) |
| 2026-11-01 | Invoice INV-2026-11 (Team, 8 seats)   | $285.00   | Paid (TXN-50977) |
| 2026-11-01 | Retry charge on INV-2026-11           | $285.00   | Paid (TXN-50981), flagged duplicate |
| 2026-10-01 | Invoice INV-2026-10 (Team, 8 seats)   | $285.00   | Paid |
| 2026-09-01 | Invoice INV-2026-09 (Team, 8 seats)   | $285.00   | Paid |

Billing note (2026-12-09, M. Ortiz, Billing): TXN-50981 confirmed as a
duplicate caused by the payment retry bug (BUG-3318, fixed
2026-11-06). Full refund issued today. No other duplicates on this
account.

No service credits have been applied to this account in 2026.

## Status log entries, November 2026
| Incident | Region  | Start (UTC)      | End (UTC)        | Impact |
|----------|---------|------------------|------------------|--------|
| INC-2291 | EU-West | 2026-11-04 13:05 | 2026-11-04 13:50 | Booking pages unavailable |
| INC-2307 | US-East | 2026-11-18 08:20 | 2026-11-18 15:10 | Booking pages and dashboard unavailable |

INC-2307 root cause: failed database failover during a Brightloom
infrastructure change. Not scheduled maintenance. Post-incident
report published 2026-11-20.

No US-East incidents on 2026-11-17.

## Prior tickets
- BL-51190 (2026-06-12): question about SMS reminders. Resolved.

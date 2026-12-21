# Linked issue excerpts - Pollen train 2027.03
# Pulled from the tracker on 2027-02-24. Only issues with discussion relevant to the release are included.

## POL-2205 - Template sharing and marketplace
Status: Partially shipped
Original scope: share templates inside a workspace, plus a public marketplace across workspaces.
2027-02-19 (legal): Marketplace is on hold until we have template licensing terms. Workspace sharing is fine to ship.

## POL-2240 - Typed custom fields
Status: Done
Customers want "greater than / less than" filters on numeric fields like lifetime value. Converting existing text fields is the only migration path we offer.

## POL-2252 - Send-time optimization
Status: Done (rollout per rollout.yaml)
Uses each recipient's past open times. The model vendor processes open-time data, which is why EU-region workspaces need the DPA addendum before we turn it on there.

## POL-2302 - Contacts receive the same campaign twice
Status: Done
Reported by 14 customers. Happens when a contact is in more than one segment selected for the same campaign.

## POL-2370 - Inconsistent page sizes across list endpoints
Status: Done
Every list endpoint except /v3/contacts uses limit default 25 / max 250. Align contacts with the rest.

## POL-2377 - Larger attachments
Status: Done
Customers sending PDF catalogs hit the 10 MB cap.

## POL-2381 - Plan limits in config service
Status: Done
Pricing update for Starter takes effect with the 2027.03 train (2027-03-02). Finance asked that the new Starter send limit appear in the release notes.

## POL-2390 - Webhook timestamps
Status: Done
Integrators asked for ISO 8601 timestamps instead of Unix seconds. New payload version so existing integrations don't break.

## POL-2395 - Phone number normalization
Status: Done
SMS sends fail for numbers stored without a country code.

## POL-2412 - Open tracking controls
Status: Done
Decision (2027-02-08, product + legal): open tracking is controlled only by the workspace setting in Settings > Tracking. The send API keeps accepting `track_opens` so existing integrations don't start failing, but the value is ignored from the 2027.03 train on. Customers who currently send `track_opens: false` on some messages (for example password resets) will have opens tracked on those messages if their workspace setting is on. Needs to be in the release notes, with what customers should do.

## POL-SEC-88 - Read-only API keys can modify webhooks
Status: Done (fix in #5156)
Reported through the bug bounty program on 2027-02-09.

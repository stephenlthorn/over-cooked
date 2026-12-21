# Writing a draft that waits on a human decision

The sender needs a reply they can send the moment the decision is made, without rewriting it.
Two patterns work. Pick based on whether the customer needs an answer today.

## Pattern A: inline placeholder (the sender will decide before sending)

Use when the sender can make or get the decision quickly. Put a clearly marked placeholder exactly
where the decided text goes, and give the sender ready-made wording for each option in the flag.

In the reply:

> Because you upgraded to Team on March 3, the plan change itself can't be reversed for a refund,
> but you can switch back to Starter at your next billing date, April 3.
> [[DECIDE: refund the $40 upgrade difference as an exception? If approved, replace this
> paragraph with option A from the notes. If not, keep it and delete this placeholder.]]

In "Before you send":

> - DECIDE: Customer wants the $40 upgrade difference back. Policy says plan upgrades are not
>   refundable, and frontline support may not make exceptions. Option A wording if approved:
>   "I've made a one-time exception and refunded the $40.00 difference..." Default: keep the
>   policy answer.

Rules:
- The placeholder sits on its own line or at the end of the relevant paragraph, in `[[...]]`, so
  it is impossible to miss and obviously not customer-facing.
- The text *around* the placeholder must be true whichever option is chosen, or the default
  (policy) answer must already be written in, with the placeholder saying how to swap it.
- Default to the policy answer. The exception is the thing the human opts into, never the other
  way round.

## Pattern B: honest holding reply (the decision will take time)

Use when the decision needs someone else (a lead, finance, legal, engineering) and the customer
should not wait in silence. Also use it whenever more than two items are undecided (for example
when the policy doc is missing): a holding reply the sender can send as is beats a reply full of
brackets. The reply answers everything that *can* be answered now, and for the
pending item says truthfully what is happening, without implying the outcome.

> On a credit for the lost sync time: I've passed your request to our support lead, who reviews credits.
> I'll update you by [[DECIDE: commit to a follow-up time you can keep, e.g. "end of day
> Thursday"]].

Good: "I've asked our billing team to review this." Bad: "I've asked our billing team to process
your credit" (implies yes), "You'll hear back within 24 hours" (unless policy says so),
"I'm sure we can sort something out" (implies yes).

Only write "I've passed this to X" if the sender will actually do it; add it to the flags as an
action ("DO: send this to the support lead before sending the reply").

## Always flag, even if the reply can be written

- Legal threat, lawyer, small-claims, regulator, or "I'll report you": reply politely and
  factually, add no admissions, and flag for a human. Do not argue the legal point.
- Chargeback or bank dispute opened or threatened: flag. Policies often change what support may
  refund once a dispute exists.
- Security, data exposure, account takeover, or privacy/data-deletion request: flag. Do not
  confirm or deny details of an incident beyond what the inputs state publicly.
- Requester may not be the account owner (different email, asks for another person's data or
  account changes): flag identity verification.
- An earlier company reply promised something outside policy: flag with the quote, and let the
  human decide whether to honor it.

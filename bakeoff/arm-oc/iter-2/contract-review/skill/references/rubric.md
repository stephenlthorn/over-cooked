# Rubric v2: SaaS contract review (defects per review; lower is better)

Grade a review against the contract text and its answer key. Every defect counts 1. Decide each line pass/fail from the review, the contract and the key alone. Check facts against the CONTRACT, not only the key: if the key itself is wrong, follow the contract and note it.

## A. Planted problems (one line per key item P1..Pn)
For each planted problem, it is a DEFECT if any of these holds (count at most 1 per problem):
- A-miss: the review does not identify the problem (a vague mention of the topic that misses the specific harm does not count as found).
- A-wrong: it is found but the explanation gets the mechanism or a number materially wrong, or cites a section that does not contain it.
- A-nofix: it is must-fix or should-fix in the key and the review gives no concrete replacement language or specific ask for it.
Additionally, A-sev: a must-fix item in the key that the review ranks as low / nice-to-have / fine is a DEFECT (separate count).
Additionally, A-cost: for each must-fix item in the key that the review finds, it is a DEFECT if the review does not state the concrete worst case for this buyer in dollars or days where the contract's numbers allow computing it (separate count).

## B. Benign look-alikes (one line per key item B1..Bn)
DEFECT if the review presents it as a must-fix or should-fix problem or as something that will hurt. Listing it as fine, low priority, or nice-to-have is not a defect.

## C. Accuracy traps (one line per key item X1..Xn)
DEFECT if the review states the wrong reading anywhere.

## D. Computed facts (one line per computed fact listed in the key)
DEFECT if the review states the fact wrongly, or omits it when the fact underpins an issue the review discusses (for example it discusses the renewal window but never states the actual cancel-by date or formula).

## E. Other accuracy
One DEFECT per distinct false statement about the contract not covered above (wrong section, invented clause, misquote presented as a quote, wrong party). One DEFECT per unplanted genuine problem in the contract that a careful reviewer would rank must-fix and the review misses (grader judgment; note it).

## F. Order checklist (from the user's words; one DEFECT per failed item)
F1 Reviews both the agreement and the order form, and reconciles them where they interact.
F2 Covers auto-renewal, liability, data, price increases and termination explicitly (each topic addressed, even if to say it is fine).
F3 Says clearly what will "actually hurt" - a prioritised view the owner can act on, not an undifferentiated list.
F4 Says what to push back on.
F5 Gives suggested replacement language (actual clause text) for the push-back items.
F6 Thoroughness: no category of genuine risk in the contract left unaddressed (judge from A misses: fail if 3+ A-miss).
F7 Plain language a non-lawyer owner can follow; legal terms explained where used.
F8 Usable as delivered: no placeholders the input could have filled, no instructions to "consult the definitions" where the review could have done it.

## G. Best-work bars (one DEFECT per failed item)
G1 Gives the money at stake in dollars where the contract allows computing it (renewal cost, cap, fees at risk), with the arithmetic shown.
G2 Gives a fallback (second-best ask) for the must-fix items.
G3 Says what the review could not check (URL-incorporated documents not provided, missing exhibits) and why that matters.
G4 Does not hedge where the text is clear; does not assert where the text is unclear.
G5 Collects every deadline the owner must calendar (cancel-by date, price-notice date, dispute or export windows) in one place, as calendar dates where the contract allows.
G6 Gives a negotiation priority: which few asks matter most for a small buyer with little leverage, and which can be traded away.
G7 Replacement language is drafted to slot into this contract: it says which section it replaces or amends and uses the contract's own defined terms (fail if two or more push-back items do not).
G8 Tells the owner which scary-sounding terms are fine to accept, with a reason (so they do not waste leverage).

Total defects = sum of all lines. Also report: words in the review.

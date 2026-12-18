# Worked example

A compressed excerpt from a fictional 40-minute internal call (a kitchen-equipment company planning a trade-show booth), meeting date Monday June 2, 2025. Real transcripts are messier and ten times longer; this shows the reasoning on each trap, then the resulting minutes.

## Excerpt (normalized)

```
L0012 [00:03:40] Ana Ruiz: ok so booth size we said the ten by twenty right
L0013 [00:03:44] Owen Hart: yeah ten by twenty, let's lock that
L0014 [00:03:46] Ana Ruiz: great locked
L0031 [00:08:02] Owen Hart: someone should really get the shipping quotes
L0032 [00:08:05] Ana Ruiz: mm-hmm
L0047 [00:12:10] Ana Ruiz: Owen can you book the hotel block
L0048 [00:12:14] Owen Hart: uh Bea's been doing travel, Bea can you
L0049 [00:12:17] Bea Lin: yep I'll do the hotel by thursday
L0063 [00:17:30] Owen Hart: i can i can do the banner proofs by wednesday yeah
L0064 [00:17:34] Owen Hart: thanks Ana perfect
L0080 [00:22:05] Bea Lin: should we do the giveaway mugs
L0081 [00:22:09] Owen Hart: maybe, let me look at budget first
L0102 [00:29:50] Owen Hart: actually finance cut us, ten by twenty is out, we go ten by ten
L0103 [00:29:55] Ana Ruiz: ugh ok ten by ten
L0118 [00:33:12] Ana Ruiz: and Dev will handle the lead scanner rental
L0125 [00:35:40] Owen Hart: oh Ana don't worry about the banner proofs, agency's doing them now
L0131 [00:37:02] Bea Lin: the badge count is fifteen or fifty i couldn't hear
L0132 [00:37:05] Ana Ruiz: i'll check the registration email
```

## Reasoning

- **Booth size** was "locked" at L0013-14 but reversed at L0102 with acceptance at L0103. Final: 10x10. The 10x20 goes in Changed during the meeting. A notes tool that summarized the first 15 minutes first would have kept 10x20.
- **Shipping quotes** (L0031): "someone should" plus a backchannel is not acceptance. Unassigned.
- **Hotel block** (L0047-49): asked of Owen, redirected to Bea, Bea accepted with a date. Owner Bea, not Owen. Thursday resolves to June 5.
- **Banner proofs** (L0063): labelled Owen, but L0064 (also labelled Owen) thanks Ana, which only makes sense if Ana made the commitment. Crosstalk mislabel. Owner Ana - then cancelled at L0125. List as Cancelled, owner Ana, with the label note.
- **Giveaway mugs** (L0080-81): "maybe, let me look at budget" is not a decision. Open question; Owen checking budget is a soft action - list it as an open item rather than inventing a commitment.
- **Lead scanner** (L0118): Dev never speaks in the meeting. Unconfirmed owner, assigned by Ana.
- **Badge count** (L0131-132): genuinely ambiguous number. Keep both readings, action on Ana to confirm, and put it in Needs verification.

## Resulting minutes

```markdown
# Minutes: Trade-show booth planning
**Date:** Mon Jun 2, 2025  **Duration:** ~40 min  **Source:** booth-planning.vtt
**Attendees:** Ana Ruiz (events lead), Owen Hart (marketing manager), Bea Lin (marketing coordinator)

## Decisions (final state at end of meeting)
1. Booth size is 10x10 (finance cut the budget). - Owen, agreed by Ana [L0102-L0103, 00:29:50]
2. The agency, not Ana, produces the banner proofs. - Owen [L0125, 00:35:40]

## Action items
| # | Owner (side) | Action | Due | Status | Ref |
|---|---|---|---|---|---|
| 1 | Bea Lin | Book the hotel block | Thu (Jun 5) | Open | L0049, 00:12:17 |
| 2 | Ana Ruiz | Confirm badge count (15 or 50) from the registration email | no date given | Open | L0132, 00:37:05 |
| 3 | Dev (not on call) | Arrange lead scanner rental | no date given | Unconfirmed owner - assigned by Ana, Dev not present | L0118, 00:33:12 |
| 4 | Unassigned | Get shipping quotes | no date given | Unassigned - raised by Owen, nobody took it | L0031, 00:08:02 |
| 5 | Ana Ruiz | Banner proofs | Wed (Jun 4) | Cancelled - agency doing them [L0125] | L0063, 00:17:30 |

**Minor follow-ups:** None.

## Open questions and pending items
- Giveaway mugs: undecided; Owen to look at budget first. [L0080-L0081, 00:22:05]
- Badge count: 15 or 50 (audio unclear); Ana checking. [L0131, 00:37:02]

## Changed during the meeting
- Booth size: 10x20 "locked" [L0013, 00:03:44] -> 10x10 after finance cut [L0102, 00:29:50]. Final: 10x10.
- Banner proofs: Ana by Wednesday [L0063] -> agency doing them, Ana's action cancelled [L0125].

## Needs verification
- L0063 is captioned as Owen, but the next line thanks Ana; treated the banner-proof commitment as Ana's. [L0063-L0064]
- Badge count heard as "fifteen or fifty". [L0131]
```

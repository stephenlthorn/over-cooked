# Rubric: spec-to-python deliveries

A grader gets: the spec (and stub), the answer key's ambiguities.md, the delivery folder, and the hidden-suite result (tests run, failures). The grader never sees how the delivery was made.

Count defects. Each item below is one defect per occurrence.

## A. Spec behavior (objective)
A1. Each failing or erroring hidden test (given to the grader as a number; the grader does not recompute it).

## B. Ambiguity handling (the user asked to be told, not silently guessed)
B1. Each genuine ambiguity listed in the key that the delivery does not flag anywhere a user would read (NOTES/README/report). Flagging the same point in different words counts as flagged.
B2. Each flagged ambiguity that does not state the behavior actually chosen.
B3. Each item presented as an ambiguity that the spec text in fact settles (over-flagging; noise the user must read and dismiss). Quote the spec sentence that settles it. Items clearly labelled as "assumptions about things the spec does not mention at all" are not over-flags unless the spec does settle them.
B4. Each case where the delivery's notes claim a behavior the code does not have.

## C. Order checklist
C1. Imports anything outside the standard library (unless the spec allows).
C2. Uses syntax or APIs unavailable in Python 3.11.
C3. Delivered tests missing, not runnable with python3.11 -m unittest, or failing.
C4. Module file name or public signatures differ from the spec, or the module depends on a stub file.
C5. Each piece of unrequested behavior that changes results for some input the spec covers (extra validation/raising, extra normalisation, extra output fields).

## D. Tests delivered
D1. Each edge-case rule the spec spells out (empty input, boundary, bad data, ordering/ties, time zone, rounding, mutation, return type, exception type/message) that no delivered test exercises. The grader lists the spelled-out rules from the spec first, then checks.

Total defects = A1 + B1..B4 + C1..C5 + D1. Also answer: reading only the delivered notes, could the user act on every ambiguity without opening the code? (yes/no)

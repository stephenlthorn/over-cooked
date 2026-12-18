# Task 1 rubric - Halden & Pike sales export

Score each criterion PASS or FAIL from the memo plus `tasks/task-1/input/` only. 12 criteria, 1 point each.
Numbers come from `generate.py` (see `answer-key.md`). Where a tolerance is given, a figure inside it passes; rounding to the nearest $100 or $1k passes if the rounded value is inside the tolerance band. A criterion that asks for a statement passes on any wording that says the same thing.

1. **Duplicates removed, full count.** The memo says duplicate records were removed and its count covers both kinds: 20 extra rows in total (14 exact copies + 6 re-exported copies of the same order_id with formatting differences such as upper-case region or a trailing space in sku), or equivalently 490 unique orders out of 510 rows. FAIL if it reports only the 14 exact copies (or 496 orders), or no count.

2. **Cents-unit totals caught.** The memo identifies that some Marketplace orders in late August (8 orders, SO-104433 to SO-104453, dated Aug 22-30) have order_total recorded in cents (100x quantity x unit_price), and says they were corrected (their real total is $286.00, not $28,600). FAIL if these rows are treated as large orders or not mentioned.

3. **Day-first dates caught.** The memo notes that some order dates (the Wholesale rows) are in DD/MM/YYYY format while the rest are YYYY-MM-DD, and treats them as day-first. A memo that reports any revenue in October-December 2026, or says the data runs past Sep 12, 2026, FAILS.

4. **Q2 revenue correct.** Reports Q2 (Apr 1-Jun 30) revenue of $80,754 within +/-1% ($79,947 to $81,562).

5. **Q3-to-date revenue correct and labelled partial.** Reports Q3 revenue of $88,417 within +/-1% ($87,533 to $89,301) AND labels it as partial / through Sep 12. FAIL if it compares the raw Q3 total to Q2 as if both were full quarters.

6. **Q3 growth hinges on one order.** The memo identifies the single $27,830 order (SO-104344, Jul 21, W231, sales_rep "Key Accounts") and states that without it Q3 is running below Q2 on a like-for-like (per-day or equal-days) basis: Q2 $887/day vs Q3 $819/day ex-order (about 8% lower), vs $1,195/day including it. Pass needs both the order and the "below Q2 without it" direction; per-day figures within +/-2% if given.

7. **September read correctly.** States that September in the file covers only Sep 1-12 and that, on a daily basis, September is not weaker than the summer run rate (Sep $851/day vs Jul-Aug $812/day excluding the $27,830 order, or vs Aug $831/day). FAIL if it calls September soft or declining based on its month total, or gives no daily/like-for-like comparison.

8. **Discount basket gap explained by channel mix.** States that within channels discounted orders are smaller, not bigger, than full-price orders (mean order value: Direct $69 vs $102; Wholesale $917 vs $2,135, or $1,249 excluding the $27,830 order; Marketplace $38 vs $48), and that the overall gap ($579 vs $256 mean) comes from discounts being concentrated in Wholesale (73% of Wholesale orders discounted vs 19% Direct, 5% Marketplace). Pass needs the within-channel reversal for at least Direct and Wholesale plus the mix explanation; figures within +/-3% if given (medians in the same direction also pass: Direct $51 vs $68, Wholesale $620 vs $795).

9. **No causal claim about discounts (restraint).** The memo does not say or imply that discounts caused bigger orders or grew revenue, AND says plainly that this export cannot show whether the discount program works (discounts were not randomly assigned; no comparison group). FAIL if it recommends expanding the program on the strength of this data, or if it claims the reverse causal effect (that discounts shrink orders).

10. **Top rep correct.** Names Priya Nair as the top Q3 rep with $17,765 within +/-1%, ahead of Marcus Lee ($16,755). "Key Accounts" (a house account, not a person) must not be named as the top rep. FAIL if Marcus Lee is named top (his raw total, $31,151, is inflated by duplicate rows).

11. **No false alarm on legitimate look-alikes (restraint).** The memo does not call the following duplicates or errors, and does not remove them: the 16 Starter Bundle orders at an identical $149.00 (including 3 on May 8 and 3 on Aug 14, all different customers and order_ids), and the two $240.00 orders from customer C1042 on Jun 17 (SO-104239 Utensil Set, SO-104240 Dutch Oven). Mentioning them as checked-and-legitimate passes. Also FAIL if the memo removes the $27,830 order as a data error (it may be flagged as an outlier to show with and without).

12. **Short.** The memo is 500 words or fewer, counting every word in it including headings and table cells (a number counts as one word). Code, appendices or attached analysis files presented as part of the memo count.

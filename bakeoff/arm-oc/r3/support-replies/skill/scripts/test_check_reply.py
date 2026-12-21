import subprocess
import sys
from pathlib import Path

from check_reply import check_calcs, check_reply_evidence, check_weekdays, run

SCRIPT = Path(__file__).with_name("check_reply.py")
TODAY = "2026-12-16"


def fails(results):
    return [msg for level, msg in results if level == "FAIL"]


def test_a_correct_calc_line_passes():
    assert fails(check_calcs("CALC: 294.00 * 0.07 = 20.58\nCALC: 294 + 20.58 = 314.58")) == []


def test_a_wrong_calc_line_fails_with_the_right_value():
    result = fails(check_calcs("CALC: 49.00 / 31 * 12 = 18.00"))
    assert result and "18.97" in result[0]


def test_calc_accepts_currency_symbols_commas_and_x_for_times():
    assert fails(check_calcs("CALC: 7,400,000 / 1,000 x $0.60 = $4,440.00")) == []


def test_calc_rounding_to_cents_is_allowed():
    assert fails(check_calcs("CALC: 16.50 * 1.07 = 17.66")) == []


def test_a_numbers_file_with_no_calcs_must_say_so():
    assert fails(check_calcs("Nothing to work out here."))
    assert fails(check_calcs("NO CALCULATIONS NEEDED: the reply states no amounts.")) == []


def test_a_weekday_that_matches_its_date_passes():
    assert fails(check_weekdays("Your refund was issued on Friday, December 4.", TODAY)) == []


def test_a_weekday_that_does_not_match_its_date_fails():
    result = fails(check_weekdays("Devon replied on Thursday, Dec 4.", TODAY))
    assert result and "Friday" in result[0]


def test_date_then_weekday_in_brackets_is_checked():
    assert fails(check_weekdays("The window closes Dec 17 (Thursday).", TODAY)) == []
    assert fails(check_weekdays("The window closes Dec 17 (Monday).", TODAY))


def test_iso_dates_are_checked():
    assert fails(check_weekdays("on Wednesday 2026-12-16", TODAY)) == []


def test_a_bare_weekday_without_a_date_fails():
    result = fails(check_weekdays("As Devon said on Thursday, the reset is free.", TODAY))
    assert result and "bare weekday" in result[0]


def test_a_weekday_range_for_business_hours_is_allowed():
    assert fails(check_weekdays("We answer Monday to Friday, 9-5.", TODAY)) == []
    assert fails(check_weekdays("Support hours: Mon-Fri.", TODAY)) == []


def test_year_is_inferred_near_today_across_new_year():
    assert fails(check_weekdays("renews on Friday, January 1", TODAY)) == []


def test_amounts_and_dates_in_the_reply_must_appear_in_the_evidence():
    evidence = "Invoice INV-1 $294.00, tax $20.58. Charged 2026-12-03. Window ends Dec 17."
    good = "You'll get $314.58 back. We charged you on December 3; the window ends on 17 December."
    numbers = "CALC: 294.00 + 20.58 = 314.58"
    assert fails(check_reply_evidence(good, evidence + "\n" + numbers)) == []


def test_an_amount_not_in_the_evidence_fails():
    result = fails(check_reply_evidence("We'll refund $310.00 today.", "Invoice $294.00 tax $20.58"))
    assert result and "310" in result[0]


def test_a_date_not_in_the_evidence_fails():
    result = fails(check_reply_evidence("Expect it by December 20.", "Refund issued 2026-12-03."))
    assert result and "December 20" in result[0]


def test_currency_codes_after_the_number_are_recognised():
    assert fails(check_reply_evidence("That is 40.95 CAD.", "CAD 40.95 charged")) == []
    assert fails(check_reply_evidence("That is 41.95 CAD.", "CAD 40.95 charged"))


def test_run_writes_a_pass_line_when_everything_checks(tmp_path):
    (tmp_path / "01-facts.md").write_text("Invoice $294.00 on 2026-12-03, Thursday.", encoding="utf-8")
    (tmp_path / "03-numbers.md").write_text("CALC: 294.00 * 0.07 = 20.58\nCALC: 294.00 + 20.58 = 314.58", encoding="utf-8")
    (tmp_path / "08-note.md").write_text("NO DECISIONS NEEDED", encoding="utf-8")
    (tmp_path / "09-reply.md").write_text("Hi Ana,\n\nWe refunded $314.58 for the charge on Thursday, December 3.\n\nBest,\nTom", encoding="utf-8")
    code = run(tmp_path, TODAY)
    assert code == 0
    assert (tmp_path / "07-checks.txt").read_text(encoding="utf-8").startswith("CHECKS: PASS")


def test_cli_fails_and_records_the_reason(tmp_path):
    (tmp_path / "01-facts.md").write_text("Invoice $294.00", encoding="utf-8")
    (tmp_path / "03-numbers.md").write_text("CALC: 294 * 2 = 500", encoding="utf-8")
    (tmp_path / "08-note.md").write_text("NO DECISIONS NEEDED", encoding="utf-8")
    (tmp_path / "09-reply.md").write_text("Hi,\nWe refunded $500.00.\nTom", encoding="utf-8")
    proc = subprocess.run(
        [sys.executable, str(SCRIPT), str(tmp_path), "--today", TODAY], capture_output=True, text=True
    )
    assert proc.returncode == 1
    text = (tmp_path / "07-checks.txt").read_text(encoding="utf-8")
    assert text.startswith("CHECKS: FAIL") and "588" in text


def test_ordinary_words_that_look_like_weekday_abbreviations_are_not_flagged():
    assert fails(check_weekdays("The export sat in the queue; we will wed the two accounts.", TODAY)) == []

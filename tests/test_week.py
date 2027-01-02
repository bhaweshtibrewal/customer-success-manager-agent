import contextlib
import importlib.util
import io
import pathlib
import tempfile

S = pathlib.Path(__file__).resolve().parents[1] / "skills/customer-success-manager-agent/scripts"
spec = importlib.util.spec_from_file_location("week", S / "week.py")
w = importlib.util.module_from_spec(spec)
spec.loader.exec_module(w)
HEAD = "id,signed_up,uses_total,last_use,renews_on,last_note,last_note_on,auto_email_on,do_not_write,monthly_value,contact\n"


def run(text, *extra):
    out, err = io.StringIO(), io.StringIO()
    with tempfile.TemporaryDirectory() as tmp:
        p = pathlib.Path(tmp, "a.csv")
        p.write_text(text, encoding="utf-8")
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            rc = w.main([str(p), "--today", "2026-09-07", *extra])
    return rc, out.getvalue(), err.getvalue()


def test_worked_example():
    rc, out, _ = run((S / "accounts.csv").read_text(encoding="utf-8"))
    assert rc == 0 and "SEND THIS WEEK (5 of 5)" in out
    for line in ("AC-034  note 7, renewal: renews in 43 days, last used 26 days ago: version B", "AC-031  note 4, unused seats: 8 of 20",
                 "AC-036  note 8, win-back", "AC-038  note 3, used once", "AC-032  note 1, first step", "Note 1 on 2026-09-09"):
        assert line in out, line
    stop = out[out.index("DO NOT WRITE"):out.index("NO NOTE NEEDED")]
    assert "AC-035" in stop and "AC-039" in stop


def test_empty_file():
    for text in ("", HEAD):
        rc, out, err = run(text)
        assert rc == 1 and out == "" and err


def test_one_row_in_use():
    rc, out, _ = run(HEAD + "A1,2026-01-01,40,2026-09-06,,,,,,,\n")
    assert rc == 0 and "nobody in the rows that were read" in out and "in use, nothing to fix" in out


def test_comma_quote_and_thousands():
    rc, out, _ = run(HEAD + '"North, ""big""",2026-01-01,"1,400",2026-08-20,,,,,,"$1,234.50",\n')
    assert rc == 0 and 'North, "big"  note 5' in out
    rc, out, _ = run(HEAD + "North, big,2026-01-01,40,2026-08-20,,,,,,,\n")
    assert rc == 2 and "needs quotes" in out


def test_dates():
    row = HEAD + "A1,2026-01-01,40,05/08/2026,,,,,,,\n"
    rc, out, _ = run(row)
    assert rc == 2 and "two ways" in out
    rc, out, _ = run(row, "--dates", "dmy")
    assert rc == 0 and "last used 33 days ago" in out
    rc, out, _ = run(HEAD + "A1,2026-01-01,40,2027-01-01,,,,,,,\n")
    assert rc == 2 and "future" in out


def test_missing_column_is_named():
    rc, _, err = run("id,signed_up\nA1,2026-01-01\n")
    assert rc == 1 and "uses_total" in err and "last_note_on" in err


def test_nobody_is_chased_twice():
    rc, out, _ = run(HEAD + "A1,2026-01-01,40,2026-08-10,,5,2026-08-28,,,,\n")
    assert rc == 0 and "SEND THIS WEEK (0 of 0)" in out and "changed nothing" in out


def test_a_person_who_said_no_is_left_alone_even_at_renewal():
    rc, out, _ = run(HEAD + "A1,2026-01-01,40,2026-09-06,2026-09-20,,,,yes,,left\n")
    assert rc == 0 and "DO NOT WRITE" in out and "(0 of 0)" in out


def test_an_unclear_do_not_write_never_becomes_a_send():
    rc, out, _ = run(HEAD + "A1,2026-01-01,40,2026-08-10,,,,,opted out,,\n")
    assert rc == 2 and "yes or no" in out and "(0 of 0)" in out


def test_limit():
    rows = "".join(f"A{i},2026-01-01,40,2026-08-10,,,,,,{i},\n" for i in range(1, 8))
    rc, out, _ = run(HEAD + rows, "--max", "3")
    assert rc == 0 and "(3 of 7)" in out and out.index("A7") < out.index("A5") < out.index("NEXT WEEK") < out.index("A4")


# Found by running the script on ordinary exports on 2027-01-02.
def test_column_names_with_spaces_are_not_dropped():
    head = "ID,Signed up,Uses total,Last use,Renews on,Last note,Last note on,Do not write,Contact\n"
    rc, out, _ = run(head + "A1,2026-01-01,40,2026-08-10,,,,yes,\n")
    assert rc == 0 and "DO NOT WRITE" in out and "(0 of 0)" in out, out
    rc, out, _ = run(head.replace("Do not write", "do-not-write") + "A1,2026-01-01,40,2026-08-10,,,,yes,\n")
    assert rc == 0 and "(0 of 0)" in out, out


def test_win_back_goes_out_once():
    rc, out, _ = run(HEAD + "A1,2025-01-01,40,2026-01-10,,8,2026-04-01,,,,\n")
    assert rc == 0 and "(0 of 0)" in out and "DO NOT WRITE" in out, out
    # they came back after it and left again: that is a new story
    rc, out, _ = run(HEAD + "A1,2025-01-01,40,2026-06-10,,8,2026-04-01,,,,\n")
    assert rc == 0 and "note 8, win-back" in out, out


def test_a_dot_for_thousands_is_asked_about():
    rc, out, _ = run(HEAD + "A1,2026-01-01,1.000,2026-08-28,,,,,,,\nA2,2026-01-01,140.0,2026-09-06,,,,,,,\n")
    assert rc == 2 and "uses_total can be read two ways" in out and "used once" not in out and "A2" in out, out

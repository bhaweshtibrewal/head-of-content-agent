import contextlib
import datetime
import importlib.util
import io
import pathlib
import tempfile
import zipfile

ROOT = pathlib.Path(__file__).resolve().parents[1]
P = ROOT / "skills/head-of-content-agent/scripts/content_audit.py"
spec = importlib.util.spec_from_file_location("content_audit", P)
ca = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ca)
HEAD = "Top pages,Clicks,Impressions,CTR,Position\n"
FIVE = "".join(f"https://a.example/{n},30,1000,3%,5\n" for n in ("one", "two", "three", "four", "five"))


def run(text, log=None, before=None, *flags, raw=None):
    with tempfile.TemporaryDirectory() as tmp:
        p = pathlib.Path(tmp, "p.csv")
        p.write_bytes(raw if raw is not None else text.encode())
        args = [str(p), "--today", "2026-12-31", *flags]
        for flag, body in (("--log", log), ("--before", before)):
            if body is not None:
                pathlib.Path(tmp, flag[2:]).write_text(body, encoding="utf-8")
                args += [flag, str(pathlib.Path(tmp, flag[2:]))]
        out = io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(out):
            return ca.main(args), out.getvalue()


def test_empty_header_only_and_wrong_files_stop():
    for text, word in (("", "is empty"), (HEAD, "has no page"), ("Name,Budget\na,1\n", "no column for"),
                       (HEAD + "https://a.example/x,many,10,1%,3\n", "not a number"), (HEAD + "https://a.example/x,50,10,1%,3\n", "more clicks than"),
                       (HEAD + "https://a.example/x,1\n", "row 2")):
        rc, said = run(text)
        assert rc == 2 and word in said, (text, said)


def test_one_page_is_not_judged_and_says_so():
    rc, said = run(HEAD + "https://a.example/x,1,5000,0.02%,3\n")
    assert rc == 0 and "1 have under 4 similar pages" in said and "not judged" in said


def test_low_click_rate_is_found_and_bad_luck_is_not():
    rc, said = run(HEAD + FIVE + "https://a.example/low,5,2000,0.25%,5\n")
    assert rc == 1 and "TITLE  /low  +55 clicks" in said
    rc, said = run(HEAD + FIVE + "https://a.example/small,2,120,1.6%,5\n")
    assert rc == 0 and "/small" not in said


def test_numbers_with_commas_and_a_quoted_address():
    rc, said = run(HEAD + FIVE + '"https://a.example/a,b","5","2,000",0.25%,"5.0"\n')
    assert "/a,b" in said and "2,000 impressions" in said
    assert ca.num("1,234.50", "x") == 1234.5 and ca.num("4,4 %", "x") == 4.4


def test_other_spellings_of_one_page_are_added_up():
    text = HEAD + "https://www.a.example/x/,1,100,1%,4\nhttp://a.example/x#part,1,100,1%,6\nhttps://a.example/x?utm_source=n,1,200,1%,5\n"
    with tempfile.TemporaryDirectory() as tmp:
        p = pathlib.Path(tmp, "p.csv")
        p.write_text(text)
        got, joined, _ = ca.pages(p)
    assert joined == 2 and list(got.values()) == [{"url": "/x", "host": "a.example", "clicks": 3, "imp": 400, "pos": 5.0}]


def test_log_marks_fix_merge_and_retire():
    log = "url,question,published,facts_ok\n/one,How?,2026-01-01,no\n/two,Same?,2026-01-01,yes\n/three,same,2026-01-01,yes\n/gone,Why?,2026-01-01,yes\n/new,Who?,2026-12-01,yes\n/nodate,What?,,yes\n"
    rc, said = run(HEAD + FIVE, log)
    assert said.index("FIX  /one") < said.index("RETIRE  /gone") and "MERGE  /t" in said
    assert "/new" not in said and "no retire mark: /nodate" in said
    assert "is not a date" in run(HEAD + FIVE, "url,published\n/one,01/02/2026\n")[1]
    assert "no column named url" in run(HEAD + FIVE, "page,published\n/one,2026-01-01\n")[1]


def test_a_full_export_never_retires():
    text = HEAD + "".join(f"https://a.example/p{n}x,0,1,0%,50\n" for n in range(1000))
    rc, said = run(text, "url,published\n/gone,2026-01-01\n")
    assert "RETIRE" not in said and "stops at 1000" in said


def test_slipping_needs_an_earlier_export():
    now, old = HEAD + FIVE + "https://a.example/s,20,1000,2%,6\n", HEAD + "https://a.example/s,60,1500,4%,3\n"
    assert "SLIPPING  /s  +40 clicks" in run(now, None, old)[1] and "SLIPPING" not in run(now)[1]


def test_zip_and_other_language_export():
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w") as z:
        z.writestr("Queries.csv", "Top queries,Clicks,Impressions,CTR,Position\nx,1,2,50%,1\n")
        z.writestr("Seiten.csv", "Seiten,Klicks,Impressionen,CTR,Position\n" + FIVE)
    rc, said = run("", raw=buf.getvalue())
    assert rc == 0 and said.startswith("5 pages")


def test_example_and_out_file():
    with tempfile.TemporaryDirectory() as tmp:
        out = pathlib.Path(tmp, "a.csv")
        args = [str(ROOT / "examples/Pages.csv"), "--log", str(ROOT / "examples/posts.csv"), "--today", "2026-12-31", "--out", str(out)]
        with contextlib.redirect_stdout(io.StringIO()) as said, contextlib.redirect_stderr(io.StringIO()):
            assert ca.main(args) == 1 and ca.main(args) == 2
        assert "11 pages, 5 to work on, up to 182" in said.getvalue() and out.read_text().count("\n") == 12


def test_luck_matches_the_poisson_table():
    assert round(ca.luck(1, 5), 3) == 0.040 and round(ca.luck(0, 3), 3) == 0.050


def _zip(files):
    box = io.BytesIO()
    with zipfile.ZipFile(box, "w", zipfile.ZIP_DEFLATED) as z:
        for name, body in files.items():
            z.writestr(name, body)
    return box.getvalue()


def test_a_zip_that_unpacks_to_a_huge_file_is_refused_before_it_is_read():
    import tracemalloc
    raw = _zip({"Pages.csv": b"0" * 60_000_000})
    tracemalloc.start()
    code, said = run("", raw=raw)
    peak = tracemalloc.get_traced_memory()[1]
    tracemalloc.stop()
    assert code == 2 and "unpacks to 60,000,000 bytes" in said and peak < 10_000_000, (said, peak)
    assert run("", raw=_zip({"Chart.csv": "Date,Clicks\n", "Pages.csv": HEAD + FIVE}))[0] in (0, 1)


def test_a_damaged_zip_is_said():
    raw = bytearray(_zip({"Pages.csv": HEAD + FIVE}))
    raw[50:60] = b"\0" * 10
    for body in (bytes(raw), bytes(raw[:80])):
        code, said = run("", raw=body)
        assert code == 2 and "damaged" in said, said

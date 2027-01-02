#!/usr/bin/env python3
"""Mark every page of a site fine, title, push, slipping, fix, merge or retire. Standard library only, no network.

usage: content_audit.py Pages.csv [--log posts.csv] [--before OlderPages.csv] [--only /blog/] [--out audit.csv]

Pages.csv  Google Search Console: Performance, Search results, Export. The .zip it gives works as it is.
--log      your own list of posts, any of these columns: url, question, published, facts_ok (yes or no).
           Dates as YYYY-MM-DD. Without it there is no fix or retire mark.
--before   the same export for an earlier period of the same length. Finds pages that slip.
--only     look at addresses that contain this text.
--out      writes the table as CSV. It never replaces a file that exists.
A page is compared with your own pages at a similar position, never with somebody else's averages.
Exit code: 0 nothing to do, 1 pages to work on, 2 the file could not be read.
"""
import argparse
import csv
import datetime
import io
import math
import pathlib
import re
import statistics
import sys
import zipfile
import zlib
from urllib.parse import parse_qsl, unquote, urlsplit

ROW_LIMIT = 1000  # a Search Console export stops here: https://support.google.com/webmasters/answer/12919797
NEAR = 2.5        # pages this many positions away count as similar
PEERS = 4         # fewer similar pages than this: no comparison
BIG = 50_000_000  # bytes. A CSV in a .zip that unpacks to more is refused: a real export has 1,000 rows
MIN_IMP = 100     # fewer impressions than this: no mark from search numbers
OLD = 180         # days without one impression before a post is a retire candidate
PAGE_ID = {"p", "page_id", "post", "post_id", "article", "article_id", "id"}  # ?p=12 is a page of its own, ?utm_source=x is not
ORDER = ["fix", "title", "slipping", "push", "merge", "retire"]
DO = {"fix": "Correct the facts today. Traffic does not matter here.",
      "title": "Rewrite title, description and first paragraph. Keep the address.",
      "slipping": "Search the main phrase. Add what the pages above now answer and you do not.",
      "push": "Close to page one. Answer the question more fully and link to it from your three most read pages.",
      "merge": "Look at both. If they answer one question, move the best parts into the first and redirect the other.",
      "retire": "Nobody found it. Rewrite it for a question people ask, or redirect it to the closest page."}


class Bad(Exception):
    """The input cannot be read. The message goes to the user as it is."""


def decode(raw, name):
    for codec in ("utf-16",) if raw[:2] in (b"\xff\xfe", b"\xfe\xff") else ("utf-8-sig", "cp1252"):
        try:
            return raw.decode(codec)
        except UnicodeDecodeError:
            continue
    raise Bad(f"{name} is not readable text")


def read(path):
    try:
        raw = pathlib.Path(path).read_bytes()
    except OSError as e:
        raise Bad(f"cannot open {path}: {e.strerror}")
    if raw[:4] == b"PK\x03\x04":
        try:
            with zipfile.ZipFile(io.BytesIO(raw)) as z:
                best = None
                for info in z.infolist():
                    name = info.filename
                    if not name.lower().endswith(".csv") or name.rsplit("/", 1)[-1].startswith("._"):
                        continue
                    if info.file_size > BIG:
                        raise Bad(f"{name!r} in {path} unpacks to {info.file_size:,} bytes. That is no Search Console export")
                    text = decode(z.read(info), name)
                    head, *lines = [x for x in text.splitlines() if x.strip()] or [""]
                    found = sum(bool(re.match(r"\"?https?://", x)) for x in lines)
                    # People search for addresses too, so Queries.csv can hold some. The pages are the file with the most.
                    if found and (best is None or (found / len(lines), "page" in head.lower(), found) > best[0]):
                        best = (found / len(lines), "page" in head.lower(), found), text, name
                        if best[0][:2] == (1, True):
                            break
                if best:
                    return table(*best[1:])
        except (zipfile.BadZipFile, zlib.error, RuntimeError, EOFError) as e:
            raise Bad(f"{path} is a damaged or locked .zip ({e})")
        raise Bad(f"{path} holds no CSV with page addresses. Export the Performance report and pick CSV")
    return table(decode(raw, path), path)


def table(text, name):
    if not text.strip():
        raise Bad(f"{name} is empty")
    head = text.splitlines()[0]
    try:
        rows = [r for r in csv.reader(io.StringIO(text, newline=""), delimiter=max(",\t;", key=head.count)) if any(c.strip() for c in r)]
    except csv.Error as e:
        raise Bad(f"{name} is not a clean CSV ({e})")
    return [c.strip().lower() for c in rows[0]], rows[1:]


def num(text, where, whole=False):
    t = re.sub(r"[\s%  ]", "", text)
    if re.fullmatch(r"\d+,\d{1,2}", t):
        t = t.replace(",", ".")
    elif whole and re.fullmatch(r"\d{1,3}(?:\.\d{3})+", t):  # 1.234 clicks are 1234
        t = t.replace(".", "")
    try:
        value = float(t.replace(",", "") or 0)
    except ValueError:
        value = -1
    if not 0 <= value < math.inf or "," in t.partition(".")[2]:
        raise Bad(f"\"{text}\" in {where} is not a number")
    return value


def address(url):
    """Host and path as they are written, without #part and ?tags. ?p=12 stays: it names a page."""
    url = url.strip()
    if not re.match(r"(?:https?:)?//", url, re.I):
        url = ("//" if "." in re.split(r"[/?#]", url)[0] else "/") + url.lstrip("/")
    try:
        p = urlsplit(url)
        host = p.hostname or ""
    except ValueError:
        raise Bad(f"\"{url}\" is not an address")
    own = "&".join(f"{n}={v}" for n, v in sorted(parse_qsl(p.query)) if n.lower() in PAGE_ID)
    return host[4:] if host.startswith("www.") else host, (p.path.rstrip("/") or "/") + (own and "?" + own)


def key(url):
    """One name for http, https, www, a slash at the end, #part, ?tags and %C3%A9 or é of the same page."""
    host, path = address(url)
    return host, unquote(path, errors="surrogateescape")


def pages(path, only=""):
    head, rows = read(path)
    col = {n: next((i for i, h in enumerate(head) if re.search(p, h)), None)
           for n, p in (("url", r"page|url|address"), ("clicks", r"^clicks"), ("imp", r"^impressions"), ("pos", r"position"))}
    if None in col.values():
        if len(head) == 5 and rows and re.match(r"https?://", rows[0][0]):  # an export in another language, same order
            col = {"url": 0, "clicks": 1, "imp": 2, "pos": 4}
        else:
            raise Bad(f"{path} has no column for " + ", ".join({"url": "page", "imp": "impressions", "pos": "position"}.get(k, k) for k, v in col.items() if v is None))
    out, joined = {}, 0
    for n, r in enumerate(rows, 2):
        if len(r) <= max(col.values()):
            raise Bad(f"row {n} of {path} has {len(r)} cells and needs {max(col.values()) + 1}")
        k = key(r[col["url"]])
        c, i, p = (num(r[col[x]], f"row {n}", x != "pos") for x in ("clicks", "imp", "pos"))
        if c > i:
            raise Bad(f"row {n} has more clicks than impressions. Are the columns in the right order?")
        if only and only not in r[col["url"]]:
            continue
        if k in out:
            joined += 1
            o = out[k]
            o["pos"] = (o["pos"] * o["imp"] + p * i) / (o["imp"] + i) if o["imp"] + i else p
            o["clicks"] += c
            o["imp"] += i
        else:
            out[k] = {"url": address(r[col["url"]])[1], "host": k[0], "clicks": c, "imp": i, "pos": p}
    return out, joined, len(rows)


def luck(seen, expected):
    """The chance to see this few clicks or fewer when `expected` were due (Poisson)."""
    if expected > 700:
        return 0.0 if seen < expected * 0.9 else 1.0
    term = total = math.exp(-expected)
    for k in range(1, int(seen) + 1):
        term *= expected / k
        total += term
    return total


def words(k):
    if "?" in k[1]:  # only a number tells these pages apart
        return set()
    return {w for w in re.split(r"[^a-z0-9]+", k[1].rsplit("/", 1)[-1].lower()) if len(w) > 2 and w not in {"the", "and", "for", "how", "your", "with", "what", "html"}}


def read_log(path):
    head, rows = read(path)
    if "url" not in head:
        raise Bad(f"{path} has no column named url")
    log = {}
    for n, r in enumerate(rows, 2):
        d = dict(zip(head, (c.strip() for c in r)))
        for c in ("published",):
            if d.get(c):
                try:
                    d[c] = datetime.date.fromisoformat(d[c])
                except ValueError:
                    raise Bad(f"\"{d[c]}\" in row {n} of {path} is not a date like 2026-03-08")
        if not d.get("url"):
            raise Bad(f"row {n} of {path} has no address")
        log[key(d["url"])] = d
    return log


def inside(log, only, now, every):
    """The posts of the log that --only asks for. A post that the export holds under another address is not one of them."""
    path = re.sub(r"^(?:https?://)?[\w-]+(?:\.[\w-]+)+(?=/|$)", "", only)
    same = lambda k, all_: any(k[1] == n[1] and k[0] in ("", n[0]) for n in all_)
    return {k: d for k, d in log.items() if same(k, now) or (not same(k, every) and (only in d["url"] or (path if not k[0] else only) in address(d["url"])[1]))}


def find(log, k):
    """A log may hold full addresses or only paths."""
    return log.get(k) or log.get(("", k[1])) or {}


def audit(now, log=None, before=None, today=None, full=False):
    log, today = log or {}, today or datetime.date.today()
    judged = [p for p in now.values() if p["imp"] >= MIN_IMP]
    rate = lambda p: p["clicks"] / p["imp"] if p["imp"] else 0.0
    top = [rate(p) for p in judged if p["pos"] <= 7]
    rows, thin, alone = [], 0, 0
    for k, p in now.items():
        note = find(log, k)
        near = [rate(q) for q in judged if q is not p and abs(q["pos"] - p["pos"]) <= NEAR]
        base = statistics.median(near) if len(near) >= PEERS else None
        mark, gain, why = "fine", 0.0, ""
        if p["imp"] < MIN_IMP:
            thin += 1
        elif base is None:
            alone += 1
        if note.get("facts_ok", "").lower() in ("no", "n", "false", "0"):
            mark, why = "fix", "your log says the facts are wrong"
        elif before and k in before and before[k]["clicks"] >= 10 and p["clicks"] < 0.7 * before[k]["clicks"] and luck(p["clicks"], before[k]["clicks"]) < 0.05:
            mark, gain = "slipping", before[k]["clicks"] - p["clicks"]
            why = f"{before[k]['clicks']:.0f} clicks before, position {before[k]['pos']:.1f} then"
        elif p["imp"] >= MIN_IMP and base and rate(p) < 0.6 * base and luck(p["clicks"], p["imp"] * base) < 0.05:
            mark, gain, why = "title", p["imp"] * base - p["clicks"], f"similar pages get {base:.1%}"
        elif p["imp"] >= MIN_IMP and 8 <= p["pos"] <= 20 and len(top) >= PEERS and statistics.median(top) > rate(p):
            mark, gain = "push", p["imp"] * statistics.median(top) - p["clicks"]
            why = f"your pages at 1 to 7 get {statistics.median(top):.1%}"
        rows.append({"key": k, "url": p["url"], "mark": mark, "impressions": int(p["imp"]), "clicks": int(p["clicks"]),
                     "rate": rate(p), "position": round(p["pos"], 1), "extra_clicks": int(gain), "why": why})
    unknown, gone = [], []
    for k, b in (before or {}).items():
        if k not in now and b["clicks"] >= 10 and not full and find(log, k).get("facts_ok", "").lower() not in ("no", "n", "false", "0"):
            gone.append(k)
            rows.append({"key": k, "url": b["url"], "mark": "slipping", "impressions": 0, "clicks": 0, "rate": 0.0, "position": "", "extra_clicks": int(b["clicks"]),
                         "why": f"{b['clicks']:.0f} clicks before, position {b['pos']:.1f} then, no impression in this export"})
    for k, d in log.items():
        if any(k[1] == n[1] and k[0] in ("", n[0]) for n in [*now, *gone]):
            continue
        age = (today - d["published"]).days if d.get("published") else None
        if d.get("facts_ok", "").lower() in ("no", "n", "false", "0"):
            mark, why = "fix", "your log says the facts are wrong"
        elif full or age is None:
            unknown.append(address(d["url"])[1])
            continue
        elif age >= OLD:
            mark, why = "retire", f"no impression in this export, {age} days old"
        else:
            mark, why = "fine", f"no impression yet, {age} days old"
        rows.append({"key": k, "url": address(d["url"])[1], "mark": mark, "impressions": 0, "clicks": 0, "rate": 0.0, "position": "", "extra_clicks": 0, "why": why})
    size = lambda r: (-r["clicks"], -r["impressions"])
    for i, a in enumerate(sorted(rows, key=size)):
        for b in sorted(rows, key=size)[i + 1:]:
            wa, wb = words(a["key"]), words(b["key"])
            qa, qb = (find(log, x["key"]).get("question", "").lower().strip(" ?") for x in (a, b))
            alike = len(wa & wb) / len(wa | wb) if wa | wb else 0
            if b["mark"] not in ("fix", "merge") and a["mark"] != "merge" and ((qa and qa == qb) or (len(wa & wb) >= 2 and alike >= 0.6)):
                b.update(mark="merge", extra_clicks=0, why=("same question as " if qa and qa == qb else "address much like ") + a["url"])
    rows.sort(key=lambda r: (r["mark"] == "fine", r["mark"] != "fix", -r["extra_clicks"], ORDER.index(r["mark"]) if r["mark"] in ORDER else 9, r["url"]))
    return rows, thin, alone, unknown


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("pages")
    for flag in ("--log", "--before", "--out"):
        ap.add_argument(flag)
    ap.add_argument("--only", default="")
    ap.add_argument("--today", type=datetime.date.fromisoformat, help=argparse.SUPPRESS)
    a = ap.parse_args(argv)
    try:
        now, joined, n = pages(a.pages, a.only)
        if not now:
            raise Bad(f"{a.pages} has no page" + (f" with {a.only} in its address" if a.only else ""))
        before = pages(a.before, a.only)[0] if a.before else None
        log = read_log(a.log) if a.log else {}
        given = len(log)
        if a.only:
            log = inside(log, a.only, now, pages(a.pages)[0])
        if a.out and pathlib.Path(a.out).exists():
            raise Bad(f"{a.out} exists. Give another name, nothing was written")
        rows, thin, alone, unknown = audit(now, log, before, a.today, n >= ROW_LIMIT)
    except (Bad, zipfile.BadZipFile) as e:
        print(f"content_audit: {e}", file=sys.stderr)
        return 2
    work = [r for r in rows if r["mark"] != "fine"]
    print(f"{len(rows)} pages, {len(work)} to work on, up to {sum(r['extra_clicks'] for r in work)} more clicks in a period like this one\n")
    for i, r in enumerate(work, 1):
        gain = f"  +{r['extra_clicks']} clicks" if r["extra_clicks"] else ""
        print(f"{i}. {r['mark'].upper()}  {r['url']}{gain}\n   {r['impressions']:,} impressions, {r['clicks']:,} clicks ({r['rate']:.1%})"
              + (f", position {r['position']}" if r["position"] != "" else "") + f": {r['why']}\n   {DO[r['mark']]}")
    print("\nWhat this could not say:")
    print(f"- {thin} pages have under {MIN_IMP} impressions and {alone} have under {PEERS} similar pages. \"Fine\" there means not judged.")
    if joined:
        print(f"- {joined} rows were other spellings of a page (http, www, #part, ?tags) and were added to it.")
    if given > len(log):
        print(f"- {given - len(log)} posts in your log are outside {a.only} and were left out.")
    unread = [address(d["url"])[1] for d in log.values() if d.get("facts_ok", "").lower() not in ("", "yes", "y", "true", "1", "no", "n", "false", "0")]
    if unread:
        print("- facts_ok is neither yes nor no, so no fix mark: " + ", ".join(unread))
    if not given:
        print("- If facts are still true and which posts nobody finds: give your list of posts with --log.")
    if n >= ROW_LIMIT:
        print(f"- The export has {n} rows and Search Console stops at {ROW_LIMIT}. A missing post may still get visits, so none is marked retire.")
    if unknown and n < ROW_LIMIT:
        print("- No publish date in the log, so no retire mark: " + ", ".join(unknown))
    print("- Extra clicks are a sum on your own click rates, not a promise. Do the top three, read the numbers again after 28 days.")
    if a.out:
        try:
            with open(a.out, "w", newline="", encoding="utf-8") as fh:
                w = csv.DictWriter(fh, ["url", "mark", "impressions", "clicks", "rate", "position", "extra_clicks", "why"], extrasaction="ignore")
                w.writeheader()
                w.writerows({**r, "rate": round(r["rate"], 4)} for r in rows)
        except OSError as e:
            print(f"content_audit: cannot write {a.out}: {e.strerror}", file=sys.stderr)
            return 2
        print(f"\nWrote {a.out}")
    return 1 if work else 0


if __name__ == "__main__":
    sys.exit(main())

#!/usr/bin/env python3
"""
check_links.py — probe every Apply link in README.md (stdlib only).

For each row in every <!-- X_TABLE_START/END --> region it fetches the
application URL and, where the host is a known applicant-tracking system,
asks that system's public API whether the posting still exists:

  Greenhouse      boards-api.greenhouse.io/v1/boards/{board}/jobs/{id}
  Lever           api.lever.co/v0/postings/{company}/{id}
  Ashby           api.ashbyhq.com/posting-api/job-board/{org}
  SmartRecruiters api.smartrecruiters.com/v1/companies/{company}/postings/{id}
  Workday         {tenant}.wd{N}.myworkdayjobs.com/wday/cxs/{tenant}/{site}/job/{path}

It also scans page text for explicit "closed" wording used by common form
hosts (Google Forms, Microsoft Forms, Qualtrics, AcademicWorks, generic
"no longer accepting applications" pages).

Verdicts:
  LIVE        ATS says the posting exists / page loads with no closed wording
  CLOSED      explicit closed wording, ATS says it's gone, or HTTP 404/410
  CHECK       blocked (401/403/429), JS-only shell, network error, or ambiguous

CLOSED is strong evidence but still needs a human/agent glance before
archiving; CHECK is never evidence of a dead link (see CONTRIBUTING.md).

Usage:
  python3 .github/scripts/check_links.py [--json out.json] [--only CLOSED,CHECK]
Exit code is always 0 (this is a report, not a gate).
"""

import argparse
import concurrent.futures as cf
import json
import os
import re
import ssl
import urllib.error
import urllib.parse
import urllib.request

README = os.path.join(os.path.dirname(__file__), "..", "..", "README.md")
TABLE_RE = re.compile(r"<!-- (\w+)_TABLE_START -->(.*?)<!-- \1_TABLE_END -->", re.S)
UA = ("Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) "
      "Chrome/124.0 Safari/537.36")
TIMEOUT = 25

CLOSED_PATTERNS = [
    r"no longer accepting responses",
    r"not currently accepting responses",
    r"this form is (?:currently )?(?:closed|not accepting)",
    r"this survey is not currently active",
    r"survey (?:has )?(?:closed|expired)",
    r"no longer accepting applications",
    r"(?:job|position|posting|opportunity) (?:is )?no longer (?:available|open|active)",
    r"this (?:job|position|posting|requisition) (?:has been|is) (?:closed|filled|removed)",
    r"applications? (?:are|is) (?:now )?closed",
    r"the page you are looking for (?:doesn't|does not) exist",
    r"opportunity (?:is )?closed",
]
CLOSED_RE = re.compile("|".join(CLOSED_PATTERNS), re.I)


def fetch(url, accept="text/html,application/json;q=0.9,*/*;q=0.8", data=None):
    req = urllib.request.Request(url, data=data, headers={
        "User-Agent": UA, "Accept": accept, "Accept-Language": "en-US,en;q=0.9",
        **({"Content-Type": "application/json"} if data else {})})
    ctx = ssl.create_default_context(cafile=os.environ.get("SSL_CERT_FILE") or None)
    try:
        with urllib.request.urlopen(req, timeout=TIMEOUT, context=ctx) as r:
            body = r.read(1_500_000).decode("utf-8", "replace")
            return r.status, r.geturl(), body
    except urllib.error.HTTPError as e:
        try:
            body = e.read(300_000).decode("utf-8", "replace")
        except Exception:
            body = ""
        return e.code, url, body
    except Exception as e:  # network / TLS / timeout
        return None, url, f"{type(e).__name__}: {e}"


def ats_check(url):
    """Return (verdict, evidence) from an ATS public API, or None if not an ATS URL."""
    p = urllib.parse.urlparse(url)
    host, path = p.netloc.lower(), p.path
    q = urllib.parse.parse_qs(p.query)

    # Greenhouse: boards.greenhouse.io/{board}/jobs/{id}, job-boards(.eu).greenhouse.io/{board}/jobs/{id}, or ?gh_jid=
    m = re.search(r"greenhouse\.io/([^/]+)/jobs/(\d+)", host + path)
    if m or "gh_jid" in q:
        if m:
            board, jid = m.group(1), m.group(2)
        else:
            jid, board = q["gh_jid"][0], None
        if board:
            api = f"https://boards-api.greenhouse.io/v1/boards/{board}/jobs/{jid}"
            st, _, _ = fetch(api, "application/json")
            if st == 200:
                return "LIVE", f"Greenhouse API 200 ({board}/{jid})"
            if st == 404:
                return "CLOSED", f"Greenhouse API 404 ({board}/{jid}): posting removed"
            return "CHECK", f"Greenhouse API {st}"
        return None

    # Lever: jobs.lever.co/{company}/{id}
    m = re.match(r"/([^/]+)/([0-9a-f-]{36})", path) if host == "jobs.lever.co" else None
    if m:
        st, _, _ = fetch(f"https://api.lever.co/v0/postings/{m.group(1)}/{m.group(2)}", "application/json")
        if st == 200:
            return "LIVE", "Lever API 200"
        if st == 404:
            return "CLOSED", "Lever API 404: posting removed"
        return "CHECK", f"Lever API {st}"

    # Ashby: jobs.ashbyhq.com/{org}/{id}
    m = re.match(r"/([^/]+)/([0-9a-f-]{36})", path) if host == "jobs.ashbyhq.com" else None
    if m:
        st, _, body = fetch(f"https://api.ashbyhq.com/posting-api/job-board/{m.group(1)}", "application/json")
        if st == 200:
            return ("LIVE", "Ashby board lists job") if m.group(2) in body else \
                   ("CLOSED", "Ashby board no longer lists this job id")
        return "CHECK", f"Ashby API {st}"

    # SmartRecruiters: jobs.smartrecruiters.com/{Company}/{id}-slug
    m = re.match(r"/([^/]+)/(\d+)", path) if host == "jobs.smartrecruiters.com" else None
    if m:
        st, _, body = fetch(
            f"https://api.smartrecruiters.com/v1/companies/{m.group(1)}/postings/{m.group(2)}", "application/json")
        if st == 200:
            try:
                active = json.loads(body).get("active", True)
            except Exception:
                active = True
            return ("LIVE", "SmartRecruiters API 200 (active)") if active else \
                   ("CLOSED", "SmartRecruiters API: posting inactive")
        if st == 404:
            return "CLOSED", "SmartRecruiters API 404: posting removed"
        return "CHECK", f"SmartRecruiters API {st}"

    # Workday: {tenant}.wd{N}.myworkdayjobs.com/[locale/]{site}/job/...
    m = re.match(r"([^.]+)\.wd\d+\.myworkdayjobs\.com", host)
    if m and "/job/" in path:
        tenant = m.group(1)
        parts = [x for x in path.split("/") if x]
        if re.fullmatch(r"[a-z]{2}-[A-Z]{2}", parts[0] or ""):
            parts = parts[1:]
        site = parts[0]
        jobpath = "/".join(parts[parts.index("job"):])
        api = f"https://{host}/wday/cxs/{tenant}/{site}/{jobpath}"
        st, _, body = fetch(api, "application/json")
        if st == 200:
            try:
                info = json.loads(body).get("jobPostingInfo", {})
            except Exception:
                info = {}
            can = info.get("canApply")
            end = info.get("endDate")
            if can is False:
                return "CLOSED", f"Workday CXS canApply=false (endDate={end})"
            return "LIVE", f"Workday CXS canApply={can} startDate={info.get('startDate')} endDate={end}"
        if st == 404:
            return "CLOSED", "Workday CXS 404: posting removed"
        return "CHECK", f"Workday CXS {st}"
    return None


def check(row):
    url = row["url"]
    try:
        ats = ats_check(url)
    except Exception as e:
        ats = ("CHECK", f"ATS probe error {type(e).__name__}")
    if ats:
        row["verdict"], row["evidence"] = ats
        return row
    st, final, body = fetch(url)
    row["http_status"], row["final_url"] = st, final
    text = re.sub(r"<[^>]+>", " ", body)
    if st is None:
        row["verdict"], row["evidence"] = "CHECK", body[:160]
    elif st in (404, 410):
        row["verdict"], row["evidence"] = "CLOSED", f"HTTP {st}"
    elif st in (401, 403, 429) or st >= 500:
        row["verdict"], row["evidence"] = "CHECK", f"HTTP {st} (blocked/unavailable; not proof of a dead link)"
    else:
        m = CLOSED_RE.search(text)
        if m:
            row["verdict"], row["evidence"] = "CLOSED", f"page text: '{m.group(0)}'"
        elif len(text.split()) < 60:
            row["verdict"], row["evidence"] = "CHECK", "JS-only or near-empty page; open in a browser"
        else:
            o, f = urllib.parse.urlparse(url), urllib.parse.urlparse(final)
            moved = (o.netloc != f.netloc) or (o.path.rstrip("/") != f.path.rstrip("/") and f.path in ("", "/"))
            row["verdict"] = "CHECK" if moved else "LIVE"
            row["evidence"] = f"HTTP {st}" + (f"; redirected to {final}" if moved else "")
    return row


def rows():
    text = open(README, encoding="utf-8").read()
    for sec, body in TABLE_RE.findall(text):
        for line in body.split("\n"):
            if not line.startswith("| ") or "**[" not in line:
                continue
            cells = [c.strip() for c in re.split(r"(?<!\\)\|", line.strip().strip("|"))]
            m = re.search(r'href="([^"]+)"', line)
            if m:
                yield {"section": sec, "organization": cells[1], "title": cells[2][:140],
                       "url": m.group(1).replace("&amp;", "&")}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--json", help="write full results to this file")
    ap.add_argument("--only", default="", help="comma list of verdicts to print, e.g. CLOSED,CHECK")
    a = ap.parse_args()
    items = list(rows())
    with cf.ThreadPoolExecutor(max_workers=12) as ex:
        results = list(ex.map(check, items))
    show = set(filter(None, a.only.split(",")))
    counts = {}
    for r in results:
        counts[r["verdict"]] = counts.get(r["verdict"], 0) + 1
        if not show or r["verdict"] in show:
            print(f"{r['verdict']:6} {r['section']:15} {r['organization'][:40]:40} {r['evidence'][:90]}")
    print("\n" + ", ".join(f"{k}: {v}" for k, v in sorted(counts.items())) + f" (of {len(results)})")
    if a.json:
        json.dump(results, open(a.json, "w"), indent=1, ensure_ascii=False)


if __name__ == "__main__":
    main()

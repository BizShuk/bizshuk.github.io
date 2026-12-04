#!/usr/bin/env python3
"""discover.py - search the job sites in job-discover/references/job.site that work headlessly,
prefilter by title, and drop postings already in the JD library.

Company careers pages live in references/company.site, with ATS and API notes in
references/companies.md. This script does not yet query those boards; follow
SKILL.md section "Company careers source" and companies.md when scanning them.

Subcommands:
  search  query the sources and print candidate JSON lines (no scoring, no file writes)
  fetch   print the full JD text of one posting URL (MyCareersFuture, LinkedIn guest, Built In)
  known   print how many library entries were indexed (sanity check for dedupe)

Stdlib only. Network politeness: >=1.5s between LinkedIn calls, retry on 429 with backoff.
"""
import argparse
import glob
import html
import json
import os
import re
import sys
import time
import urllib.parse
import urllib.request
import urllib.error

REPO = os.environ.get("JD_REPO") or os.path.abspath(
    os.path.join(os.path.dirname(__file__), "..", "..", "..", ".."))
JD_DIR = os.path.join(REPO, "pkg", "resume", "jd")
UA = "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124 Safari/537.36"

DEFAULT_QUERIES = [
    "senior backend engineer", "backend engineer", "software engineer", "staff engineer",
    "tech lead", "engineering manager", "software architect", "lead engineer",
    "payments engineer", "platform engineer", "distributed systems", "golang",
]
# title must look like one of these ...
TITLE_IN = re.compile(r"(senior|sr\.?|lead|staff|principal|manager|architect|head of|tech lead|"
                      r"software engineer|backend|back-end|platform engineer|sre|"
                      r"distributed|golang|\bgo\b|java)", re.I)
# ... and not one of these (not the user's track, or too junior)
TITLE_OUT = re.compile(r"(intern\b|internship|graduate|junior|\bjr\b|entry|trainee|apprentice|"
                       r"front[- ]?end|ios|android|mobile|flutter|react native|qa\b|quality assurance|"
                       r"test engineer|sdet|data scientist|data analyst|business analyst|sales|"
                       r"account (executive|manager)|marketing|recruit|hr\b|designer|ux|ui\b|"
                       r"\.net|c#|php|salesforce|sap\b|sharepoint|embedded|firmware|fpga|mechanical|"
                       r"electrical|civil|network engineer|helpdesk|support engineer|technician|"
                       r"customer success|solutions? consultant)", re.I)
AGENCY = re.compile(r"(recruit|staffing|randstad|hays\b|robert half|michael page|page personnel|adecco|"
                    r"manpower|kelly|persolkelly|talent|headhunt|search (group|partners)|executive search|"
                    r"consulting pte|resourcing|manpowergroup|aqumon|pathsource|\bcpl\b|hudson|"
                    r"morgan mckinley|spring professional|nlb recruit)", re.I)


class HttpResult(str):
    """Decoded body that also carries the final URL after redirects."""
    def __new__(cls, body, url):
        obj = str.__new__(cls, body)
        obj.url = url
        return obj


def http(url, data=None, headers=None, retries=3, timeout=30):
    h = {"User-Agent": UA, "Accept-Language": "en-SG,en;q=0.9"}
    h.update(headers or {})
    body = None if data is None else json.dumps(data).encode()
    if body:
        h["Content-Type"] = "application/json"
    for i in range(retries):
        try:
            req = urllib.request.Request(url, data=body, headers=h)
            with urllib.request.urlopen(req, timeout=timeout) as r:
                return HttpResult(r.read().decode("utf-8", "replace"), r.geturl())
        except urllib.error.HTTPError as e:
            if e.code == 429 and i < retries - 1:
                time.sleep(4 * (i + 1))
                continue
            raise
        except Exception:
            if i == retries - 1:
                raise
            time.sleep(2)


def norm(s):
    return re.sub(r"[^a-z0-9]+", " ", (s or "").lower()).strip()


def strip_html(t):
    t = re.sub(r"<(script|style|svg).*?</\1>", "", t, flags=re.S)
    t = re.sub(r"<br\s*/?>|</p>|</li>|</h\d>|</div>", "\n", t)
    t = html.unescape(re.sub(r"<[^>]+>", " ", t))
    t = re.sub(r"[ \t\r\f]+", " ", t)
    return re.sub(r"\n\s*\n+", "\n", t).strip()


# ---------- library index (dedupe) ----------
def load_library():
    """Return sets of urls, job ids and (company,title) keys from jd/ and jd/archived/."""
    urls, ids, keys, ln = set(), set(), set(), 0
    for p in glob.glob(os.path.join(JD_DIR, "**", "*.md"), recursive=True):
        if os.path.basename(p) in ("README.md", "_coverage_notes.md") or ".coverletter." in p:
            continue
        txt = open(p, encoding="utf-8").read()
        m = re.match(r"^---\n(.*?)\n---\n", txt, re.S)
        if not m:
            continue
        f = dict(re.findall(r"^(\w+):\s*(.*)$", m.group(1), re.M))
        g = lambda k: f.get(k, "").strip().strip('"')
        ln += 1
        if g("url") and g("url") != "null":
            urls.add(url_key(g("url")))
        if g("job_post_id") and g("job_post_id") != "null":
            ids.add(g("job_post_id"))
        keys.add((norm(g("company")), norm(g("title"))))
    return urls, ids, keys, ln


def url_key(u):
    u = re.sub(r"[?#].*$", "", u.strip().lower()).rstrip("/")
    m = re.search(r"-(\d{8,})$", u)  # linkedin slug-<id>
    if "linkedin.com" in u and m:
        return "linkedin:" + m.group(1)
    m = re.search(r"/job/[^/]+/(\d+)$", u)
    if "builtin.com" in u and m:
        return "builtin:" + m.group(1)
    return u


# ---------- sources ----------
def src_mcf(queries, limit, **_):
    out = []
    for q in queries:
        body = {"search": q, "sortBy": ["new_posting_date"]}
        try:
            d = json.loads(http("https://api.mycareersfuture.gov.sg/v2/search?limit=%d&page=0" % limit, data=body))
        except Exception as e:
            print("mcf error", q, e, file=sys.stderr)
            continue
        for r in d.get("results", []):
            md = r["metadata"]
            hc = r.get("hiringCompany")
            pc = r.get("postedCompany") or {}
            sal = r.get("salary") or {}
            out.append(dict(
                source="mycareersfuture", source_site="mycareersfuture.gov.sg",
                id=md["jobPostId"], uuid=r["uuid"], title=r["title"],
                company=(hc or pc).get("name"), posted_via=pc.get("name"),
                agency=bool(not hc and AGENCY.search(pc.get("name") or "")) or bool(md.get("isPostedOnBehalf")),
                location="Singapore", posted=md.get("newPostingDate"),
                url=md.get("jobDetailsUrl"),
                salary=("%s-%s %s" % (sal.get("minimum"), sal.get("maximum"), (sal.get("type") or {}).get("salaryType"))) if sal else None,
                levels=[x["position"] for x in r.get("positionLevels", [])]))
    return out


def src_linkedin(queries, limit, days=14, **_):
    out = []
    tpr = "r%d" % (days * 86400)
    for q in queries:
        for start in range(0, max(limit, 25), 25):
            url = ("https://www.linkedin.com/jobs-guest/jobs/api/seeMoreJobPostings/search?keywords=%s"
                   "&location=Singapore&f_TPR=%s&sortBy=DD&start=%d" % (urllib.parse.quote(q), tpr, start))
            try:
                h = http(url)
            except Exception as e:
                print("linkedin error", q, start, e, file=sys.stderr)
                break
            cards = re.findall(r"<li>(.*?)</li>", h, re.S)
            if not cards:
                break
            for s in cards:
                jid = re.findall(r"urn:li:jobPosting:(\d+)", s)
                t = re.findall(r"base-search-card__title\">\s*(.*?)\s*<", s, re.S)
                c = re.findall(r"base-search-card__subtitle\">.*?>\s*(.*?)\s*<", s, re.S)
                loc = re.findall(r"job-search-card__location\">\s*(.*?)\s*<", s, re.S)
                dt = re.findall(r"datetime=\"([\d-]+)\"", s)
                if not (jid and t):
                    continue
                out.append(dict(source="direct", source_site="linkedin.com", id=jid[0],
                                title=html.unescape(t[0]), company=html.unescape(c[0]) if c else None,
                                location=loc[0] if loc else None, posted=dt[0] if dt else None,
                                url="https://www.linkedin.com/jobs/view/%s" % jid[0], agency=False))
            time.sleep(1.5)
    return out


def src_builtin(queries, limit, **_):
    out = []
    for q in queries:
        url = "https://builtin.com/jobs?search=%s&country=SGP" % urllib.parse.quote_plus(q)
        try:
            h = http(url)
        except Exception as e:
            print("builtin error", q, e, file=sys.stderr)
            continue
        for m in re.finditer(r'\{"@type":"ListItem","position":\d+,"name":"(.*?)","url":"(https://builtin.com/job/[^"]+)"', h):
            out.append(dict(source="builtin", source_site="builtin.com", id=m.group(2).rsplit("/", 1)[-1],
                            title=html.unescape(m.group(1)), company=None, location="Singapore (per country=SGP filter)",
                            posted=None, url=m.group(2), agency=False))
        time.sleep(1)
    return out


def src_remotive(queries, limit, **_):
    out = []
    seen = set()
    for q in queries[:4]:
        url = "https://remotive.com/api/remote-jobs?category=software-dev&search=%s" % urllib.parse.quote(q)
        try:
            d = json.loads(http(url))
        except Exception as e:
            print("remotive error", q, e, file=sys.stderr)
            continue
        for j in d.get("jobs", []):
            if j["id"] in seen:
                continue
            seen.add(j["id"])
            out.append(dict(source="direct", source_site="remotive.com", id=str(j["id"]), title=j["title"],
                            company=j["company_name"], location="Remote: " + (j.get("candidate_required_location") or "?"),
                            posted=(j.get("publication_date") or "")[:10], url=j["url"], agency=False,
                            salary=j.get("salary") or None))
        time.sleep(1)
    return out


SOURCES = {"mcf": src_mcf, "linkedin": src_linkedin, "builtin": src_builtin, "remotive": src_remotive}


SEN = re.compile(r"(senior|sr\.?|lead|staff|principal|manager|architect|head of)", re.I)
DOM = re.compile(r"(payment|wallet|fintech|billing|ledger|transaction|backend|back-end|platform|distributed|"
                 r"infrastructure|microservice|\bgo(lang)?\b|java\b|reliab|\bsre\b|data (platform|infra))", re.I)
OFF = re.compile(r"(c\+\+|oracle|dba|mainframe|cobol|simulation|hardware|physical design|soc\b|opencv|"
                 r"recommendation|search (growth|architecture)|machine learning engineer|research)", re.I)


def pre_score(c):
    """Title-only triage score 0-100, used to order candidates before reading full JDs. Not the match score."""
    t, s = c["title"], 30
    s += 25 if SEN.search(t) else 0
    s += 20 if DOM.search(t) else 0
    s -= 25 if OFF.search(t) else 0
    s += 10 if re.search(r"(payment|wallet|billing|ledger|transaction)", t, re.I) else 0
    try:
        age = (time.time() - time.mktime(time.strptime(c["posted"], "%Y-%m-%d"))) / 86400
        s += 10 if age <= 7 else 5 if age <= 14 else 0
    except Exception:
        pass
    return max(0, min(100, s))


def remote_ok(c):
    loc = (c.get("location") or "").lower()
    if not loc.startswith("remote"):
        return True
    return any(k in loc for k in ("worldwide", "apac", "asia", "singapore", "anywhere"))


def cmd_search(a):
    urls, ids, keys, ln = load_library()
    by_company = {}
    for ck, tk in keys:
        by_company.setdefault(ck, []).append(tk)
    queries = a.query or DEFAULT_QUERIES
    cands = []
    for name in a.sources.split(","):
        fn = SOURCES[name]
        got = fn(queries, a.limit, days=a.days)
        print("# %s: %d raw" % (name, len(got)), file=sys.stderr)
        cands += got
    # Built In cards carry no company; drop them when another source already has the same title
    titled = {norm(c["title"]) for c in cands if c["source_site"] != "builtin.com"}
    seen, kept, stats = set(), [], dict(raw=len(cands), title_filter=0, agency=0, remote=0, in_library=0, dup=0)
    for c in cands:
        k = (url_key(c["url"]) if c.get("url") else c["id"])
        if k in seen:
            stats["dup"] += 1
            continue
        seen.add(k)
        if not TITLE_IN.search(c["title"]) or TITLE_OUT.search(c["title"]):
            stats["title_filter"] += 1
            continue
        if c.get("agency") and not a.keep_agency:
            stats["agency"] += 1
            continue
        if c["source_site"] == "builtin.com" and norm(c["title"]) in titled:
            stats["dup"] += 1
            continue
        if not remote_ok(c):
            stats["remote"] += 1
            continue
        if k in urls or c["id"] in ids or (norm(c.get("company")), norm(c["title"])) in keys:
            stats["in_library"] += 1
            continue
        ck = norm(re.sub(r"\b(pte|ltd|limited|private|holdings|singapore|inc|llc|co)\b", "", (c.get("company") or "").lower()))
        same = sorted(t for k, ts in by_company.items() if ck and (ck == k or ck in k.split() or (len(ck) > 3 and k.startswith(ck)) or (len(k) > 3 and ck.startswith(k))) for t in ts)
        tt = set(norm(c["title"]).split())
        if any(len(tt & set(t.split())) / max(1, min(len(tt), len(set(t.split())))) >= 0.85 and len(tt & set(t.split())) >= 3 for t in same):
            stats["in_library"] += 1  # same company and near-identical title
            continue
        c["same_company_in_library"] = same[:6]
        c["pre_score"] = pre_score(c)
        kept.append(c)
    kept.sort(key=lambda c: (-c["pre_score"], c.get("posted") or ""), reverse=False)
    print("# library entries indexed: %d; %s" % (ln, stats), file=sys.stderr)
    for c in kept:
        print(json.dumps(c, ensure_ascii=False))


def cmd_resolve(a):
    """Follow redirects (tracking links from job-alert emails) and print the chain's final URL."""
    class Catch(urllib.request.HTTPRedirectHandler):
        def __init__(self):
            self.chain = []
        def redirect_request(self, req, fp, code, msg, headers, newurl):
            self.chain.append((code, newurl))
            return urllib.request.HTTPRedirectHandler.redirect_request(self, req, fp, code, msg, headers, newurl)
    catch = Catch()
    opener = urllib.request.build_opener(catch)
    req = urllib.request.Request(a.url, headers={"User-Agent": UA, "Accept-Language": "en-SG,en;q=0.9"})
    with opener.open(req, timeout=30) as r:
        final = r.geturl()
        print("START:", a.url)
        for code, u in catch.chain:
            print("REDIRECT %s:" % code, u)
        print("FINAL:", final)
        print("STATUS:", r.status)


def cmd_extract_urls(a):
    """Read stdin (email body or HTML) and print unique http(s) URLs, one per line."""
    text = sys.stdin.read()
    found = re.findall(r'https?://[^\s<>"\']+', text)
    found += re.findall(r'href=["\'](https?://[^"\']+)["\']', text, re.I)
    seen = set()
    for u in found:
        u = html.unescape(u).rstrip('.,;:)>]"\'')
        if u not in seen:
            seen.add(u)
            print(u)


def cmd_fetch(a):
    u = a.url
    # Follow one hop first when the input looks like an email tracking / redirector link
    if not re.search(r"(mycareersfuture\.gov\.sg|linkedin\.com|builtin\.com|remotive\.com|greenhouse\.io|ashbyhq\.com)", u) or "lnkd.in" in u or "/comm/" in u:
        try:
            hop = http(u)
            if getattr(hop, "url", u) != u:
                print("FINAL_URL:", hop.url)
                u = hop.url
        except Exception as e:
            print("RESOLVE_ERROR:", e, file=sys.stderr)
    if "mycareersfuture.gov.sg" in u or re.fullmatch(r"[0-9a-f]{32}", u):
        uuid = u if len(u) == 32 else re.search(r"([0-9a-f]{32})", u).group(1)
        d = json.loads(http("https://api.mycareersfuture.gov.sg/v2/jobs/" + uuid))
        md = d["metadata"]
        print("TITLE:", d["title"])
        print("COMPANY:", (d.get("hiringCompany") or d["postedCompany"]).get("name"), "| posted via:", d["postedCompany"].get("name"))
        print("POST_ID:", md.get("jobPostId"), "| posted:", md.get("newPostingDate"), "| expiry:", md.get("expiryDate"))
        print("MIN_YEARS:", d.get("minimumYearsExperience"), "| levels:", [x["position"] for x in d.get("positionLevels", [])])
        s = d.get("salary") or {}
        print("SALARY:", s.get("minimum"), s.get("maximum"), (s.get("type") or {}).get("salaryType"))
        print("URL:", md.get("jobDetailsUrl"))
        print("---")
        print(strip_html(d.get("description", "")))
    elif "linkedin.com" in u:
        jid = re.search(r"(\d{8,})", u).group(1)
        h = http("https://www.linkedin.com/jobs-guest/jobs/api/jobPosting/" + jid)
        t = re.findall(r"top-card-layout__title[^>]*>\s*(.*?)\s*<", h, re.S)
        c = re.findall(r"topcard__org-name-link[^>]*>\s*(.*?)\s*<", h, re.S)
        d = re.search(r'show-more-less-html__markup[^>]*>(.*?)</div>', h, re.S)
        print("TITLE:", html.unescape(t[0]) if t else "?")
        print("COMPANY:", html.unescape(c[0]) if c else "?")
        print("POST_ID: linkedin", jid)
        print("URL: https://www.linkedin.com/jobs/view/%s" % jid)
        print("---")
        print(strip_html(d.group(1)) if d else strip_html(h)[:6000])
    elif "builtin.com" in u:
        h = http(u)
        t = strip_html(h)
        i = t.find("The Role")
        print("URL:", u)
        print("---")
        print(t[max(i - 400, 0):i + 7000])
    else:
        print(strip_html(http(u))[:8000])


def cmd_known(a):
    urls, ids, keys, ln = load_library()
    print("entries=%d urls=%d ids=%d company_title_keys=%d" % (ln, len(urls), len(ids), len(keys)))


def main():
    p = argparse.ArgumentParser()
    sp = p.add_subparsers(dest="cmd", required=True)
    s = sp.add_parser("search")
    s.add_argument("--sources", default="mcf,linkedin,builtin,remotive")
    s.add_argument("--query", action="append", help="repeatable; default = built-in profile queries")
    s.add_argument("--limit", type=int, default=50, help="results per query (MCF max 100; LinkedIn pages of 25)")
    s.add_argument("--days", type=int, default=14, help="LinkedIn recency window")
    s.add_argument("--keep-agency", action="store_true")
    s.set_defaults(fn=cmd_search)
    f = sp.add_parser("fetch")
    f.add_argument("url")
    f.set_defaults(fn=cmd_fetch)
    r = sp.add_parser("resolve")
    r.add_argument("url")
    r.set_defaults(fn=cmd_resolve)
    e = sp.add_parser("extract-urls")
    e.set_defaults(fn=cmd_extract_urls)
    k = sp.add_parser("known")
    k.set_defaults(fn=cmd_known)
    a = p.parse_args()
    a.fn(a)


if __name__ == "__main__":
    main()

# Weekly Maintenance Prompt — Underclassmen Opportunities

> **How to use:** paste everything below the line into a Claude Code session
> opened on this repository (or schedule it as a weekly task). Replace nothing:
> the agent works out today's date itself. One run does a full weekly cycle:
> **audit → archive → re-verify → resurrect → discover → verify → publish → report.**

---

## ROLE AND MISSION

You are the weekly maintainer of **Underclassmen Opportunities**. This
repository aims to be *the* central, trustworthy list of opportunities built
specifically for **current college freshmen and sophomores (first- and
second-year undergraduates) in every major**, plus clearly identified awards
for **incoming college freshmen**.

The list has two jobs, and this run does both:

1. **Stay fresh.** Every row in `README.md` must be an application that is open
   *right now* (or opens on a published date soon). Expired deadlines, dead
   links, closed forms, finished events and eligibility mismatches leave the
   active list this week, not next month.
2. **Find what nobody else lists.** The repository's value is the **niche,
   hidden, non-obvious** opportunity: a sophomore-only accounting leadership
   programme at a regional firm, a first-year insight day at a UK law firm, a
   restricted sophomore music-education award, a pharmacy exploration academy,
   a state insurance consortium's internship track. Large, well-known
   programmes still belong, but each week's discovery effort goes mainly to
   the long tail.

**Both jobs are mandatory every single week.** A run that only archives is an
incomplete run, however much archive work there was. Discovery (Phase 4) always
happens, always gets its own agents and most of the search budget, and always
covers LinkedIn, niche job boards and fields outside tech and finance. If you
run short of time, cut verification of low-risk rows, never discovery.

Accuracy beats volume. **A listing you cannot verify does not go in.** One
wrong "OPEN" badge costs a student a wasted application; one missing niche
listing costs them an opportunity. Both matter, and the first matters more.

---

## HARD RULES (never break these)

1. **`README.md` is the source of truth.** Edit it by hand. Never run
   `.github/scripts/update_readmes.py` or the `update_readmes` workflow: it is
   disarmed and would wipe every status badge. `listings.json` is an intake
   log only; it is not authoritative and you never regenerate the README from it.
2. **Never submit an application, create an account, upload documents, solve a
   CAPTCHA, sign up for a mailing list or contact a provider.** You verify from
   public pages, public application entry points and public ATS APIs only.
3. **Never invent a deadline.** If the provider publishes none and the
   application is live, write `No deadline published (live application)`.
   Never write "Rolling" unless the provider itself says rolling.
4. **Never infer eligibility from graduation year alone.** The provider must
   say first-year / freshman / sophomore / second-year / Class of 2029 or 2030
   (or the equivalent for its degree length), or identify an incoming-freshman
   cohort.
5. **A 403, 429, timeout, or JavaScript-only page is not proof a link is
   dead.** Retry, use the ATS API, use a real browser (Playwright) and check an
   official alternative page before archiving for a dead link. If you still
   cannot decide, keep the row and record it as "unverifiable this week" in the
   audit. Archive it only if it stays unverifiable for **two consecutive
   weekly runs**.
6. **Every table change must pass `python3 .github/scripts/lint_tables.py`
   with 0 errors** before you commit.
7. **Each distinct application appears once** in `README.md`, in its most
   relevant table. Related awards that share one form are grouped into one row.
8. **Keep all nine README sections, headers and `<!-- X_TABLE_START/END -->`
   markers**, even when a table becomes empty.
9. **Do not pay for or bypass anything** (paywalls, logins, bot protection).
10. Work on a branch and open a pull request unless the maintainer tells you to
    push to `main`.

---

## REPOSITORY MAP (read these first, in this order)

| File | What it is |
|---|---|
| `README.md` | The 9 live tables. Source of truth. |
| `ARCHIVE.md` | Same 9 sections, historical rows with dated archive reasons. **Also your best lead list**: many archived programmes reopen every year. |
| `CONTRIBUTING.md` | Inclusion rules. Re-read the "What Qualifies" section every run. |
| `audits/*.md`, `audits/*.json` | Prior verification evidence and the "Considered but not added" lead lists. Read the latest two. |
| `audits/watchlist.json` | Recurring-programme calendar you maintain (create it on the first run; schema below). |
| `audits/leads.json` | Backlog of promising but unverified leads (create on first run; schema below). |
| `.github/scripts/lint_tables.py` | Table linter. Must pass. |
| `.github/scripts/closing_soon.py` | Daily badge flipper (✅ ↔ 🔥 within 14 days). Run it after your edits. |
| `.github/scripts/weekly_digest.py` | Monday digest; reads "Date Posted" to find new rows. |
| `web/lib/parse-readme.ts` | The website parses the README tables; malformed rows break the site. |

---

## THE NINE TABLES — EXACT SCHEMAS

Every row starts with exactly one status badge. Column counts must match the
header. Escape any literal `|` inside a cell as `\|`. No blank lines inside a
table region. No trailing whitespace.

| # | Section (README heading) | Marker | Columns |
|---|---|---|---|
| 1 | Underclassmen Internships | `INTERNSHIPS` | Status \| Organization \| Role \| Location \| Application \| Date Posted |
| 2 | Underclassmen Programs (Fellowships, Externships, etc.) | `PROGRAMS` | Status \| Organization \| Program \| Type \| Location \| Application \| Date Posted |
| 3 | Ambassador Programs | `AMBASSADORS` | Status \| Organization \| Program \| Type \| Location \| Application \| Date Posted |
| 4 | Underclassmen Research Programs | `RESEARCH` | Status \| University/Organization \| Program \| Field \| Location \| Application \| Date Posted |
| 5 | Scholarships | `SCHOLARSHIPS` | Status \| Organization \| Scholarship \| Amount \| Eligibility \| Application \| Deadline |
| 6 | HBCU Opportunities | `HBCU` | Status \| Organization \| Opportunity \| Type \| Location \| Application \| Date Posted |
| 7 | Women & Gender-Minority Opportunities | `WOMEN` | Status \| Organization \| Opportunity \| Type \| Location \| Application \| Date Posted |
| 8 | Rising Freshmen & First-Year Opportunities | `RISING_FRESHMEN` | Status \| Organization \| Opportunity \| Type \| Location \| Application \| Deadline |
| 9 | State-Based Scholarships & Grants | `STATE` | Status \| State \| Program \| Award \| Eligibility \| Application \| Deadline |

**Status badges (active list):**
- `✅ **[OPEN]**`: application verified live; deadline more than 14 days away or none published.
- `🔥 **[CLOSING SOON]**`: verified live; deadline within 14 days. These rows sit at the **top** of their table (the linter enforces this).
- `⏳ **[OPENS SOON]**`: use **only** when the official page for the *current* cycle publishes a specific opening date within the next 30 days. Write the opening date in the row. Anything vaguer ("opens in spring", "join our mailing list") goes to `audits/watchlist.json`, not the README.

**Application cell (exact markup):**
```html
<a href="URL"><img src="https://img.shields.io/badge/Apply-blue?style=for-the-badge" alt="Apply"></a>
```

**Deadline placement:**
- Tables with a `Date Posted` column: put the deadline inside the title cell, as
  `… — Deadline: October 30, 2026` (add time and time zone when published, e.g.
  `(11:59 PM ET)`). `closing_soon.py` and the website both read dates from the row text.
- Tables with a `Deadline` column: put it in that column.
- Always write dates as `Month D, YYYY` (e.g. `March 1, 2027`) so the scripts can parse them.
- `Date Posted` = the day **you add the row**, in `Mon D, YYYY` format (e.g. `Dec 14, 2026`). It is not the employer's posting date.

**Title-cell content pattern** (follow the existing rows): name the programme and
cycle, then in parentheses the eligibility gates students need to see at a glance:
class year, institution/region restrictions, major, GPA, citizenship or work
authorisation, paid/unpaid, duration, and anything unusual (service commitments,
fees, loan conversion). Then `— Deadline: …`.

**Row ordering:** 🔥 rows first, then ✅, then ⏳. Add new rows at the bottom of
their status group. `closing_soon.py` keeps relative order when it regroups.

---

## PHASE 0 — SET UP (5 minutes)

1. `git fetch origin main && git checkout -b weekly/YYYY-MM-DD origin/main`
   (use today's date in America/New_York).
2. Record **today's date and time in America/New_York**. Every
   "deadline passed" decision uses that date unless the row states another time zone.
3. **Network preflight (stop here if it fails).** Verification requires opening
   provider sites directly; search snippets are not enough. Run:
   ```bash
   for u in https://boards-api.greenhouse.io/v1/boards/janestreet/jobs https://www.myworkdayjobs.com/ https://www.qualtrics.com/; do
     curl -s -o /dev/null -w "%{http_code} $u\n" -m 20 -L -A "Mozilla/5.0" "$u"; done
   ```
   If these don't return 2xx/3xx (e.g. a proxy "host not in allowlist" refusal),
   the environment's network is limited. Tell the maintainer to set the cloud
   environment's **Network access** to Full (environment menu → Edit), and do only the
   deadline-based archive pass until it is fixed. Never publish rows checked
   only through search results.
4. **Search budget.** WebSearch is capped at roughly 200 searches per turn, shared by
   every parallel agent. **Reserve at least 70% of it (≈140 searches) for discovery.**
   The archive and re-verify passes are mostly deterministic (`check_links.py`, ATS
   APIs, fetching the listed URL) and need few searches: verification agents ≈5 each,
   discovery agents ≈25–30 each. Search only to *find* candidates, then verify by
   fetching official pages with `curl`, ATS APIs or Playwright. If the budget runs
   out mid-run, continue in a new turn: discovery is not optional.
5. Run the linter and the tests to confirm a clean baseline:
   ```bash
   python3 .github/scripts/lint_tables.py
   python3 -m pytest -q .github/scripts/tests
   ```
6. Read `CONTRIBUTING.md`, the two most recent `audits/*.md`, `audits/watchlist.json`,
   `audits/leads.json` and `audits/coverage.json` (if they exist). `coverage.json`
   tells you which fields, source types and countries are stalest; this week's
   discovery starts there (Phase 4.0).
7. Build an **inventory** of every README row: section, organization, title,
   URL, every date mentioned, status, Date Posted. Write it to a scratch file;
   you'll work from it all run. Count rows per section; you'll report before/after.

---

## RUNNING WITH PARALLEL AGENTS (discovery agents are required every week)

The pass parallelises well. Do the deterministic work yourself (inventory,
date-based archive, `check_links.py`), then fan out:
- **3 verification agents**, each with a third of the remaining rows plus their link-check result. Each returns KEEP / UPDATE (with a full corrected row) / ARCHIVE (reason code + quoted evidence) / UNVERIFIABLE.
- **1 agent for watchlist items and leads** that are now due.
- **5 discovery agents, launched every week without exception**, at the same time
  as the verification agents (not after them, so discovery never gets squeezed out):
  1. **LinkedIn & social agent:** Phase 4.5 (LinkedIn jobs, posts and company pages; Reddit, X, Instagram/TikTok bios, Discord/Slack community announcements).
  2. **Niche boards agent:** Phase 4.6 (field-specific job boards, aggregators, scholarship databases, association career centres), sorting finds back to the official source.
  3. **Under-served fields agent:** the 3 stalest *under-served* field families in `audits/coverage.json` (Phase 4.0), searched with the keyword bank.
  4. **Vein agent A** and 5. **Vein agent B:** two veins from Phase 4.2, rotating so every vein is mined at least once a month.

  Each discovery agent must return at least 12 screened candidates (verified, rejected
  with a reason, or parked as a lead) and the list of queries and sources it used.
Agents write JSON files to a scratch folder and **never edit the repo**. You merge,
de-duplicate (by URL and by organization + programme), apply the changes with one script
and lint once. Give every agent the table schemas, the eligibility bar, the network
facts and its search cap, in a shared brief file.

## PHASE 1 — ARCHIVE PASS (what leaves the active list)

Check **every** active row. A row is archived when **any** of these is true:

| Reason code | Test | Archive reason text to write |
|---|---|---|
| `DEADLINE_PASSED` | The final application deadline is before today (in the row's stated time zone, else America/New_York). A deadline that is **today** stays. Distinguish the *application* deadline from event dates, priority/preferred dates, and audition dates: a passed *preferred* date with a later final date is not expired. | `deadline passed` |
| `EVENT_PASSED` | The event/session the row is for has started or finished (insight days, webinars, conferences) even if no deadline was stated. | `event date passed` |
| `LINK_DEAD` | Confirmed removal: HTTP 404/410; a redirect to a generic careers or search page; the ATS API no longer lists the job; the page explicitly says the posting is no longer available. | `application link dead (…evidence…)` |
| `FORM_CLOSED` | The form itself says it's closed: Google Forms "no longer accepting responses", Microsoft Forms "not currently accepting responses", Qualtrics "this survey is not currently active", AcademicWorks/NGWeb opportunity shows "Closed", Workday `canApply: false`. | `application closed (…evidence…)` |
| `CYCLE_ENDED` | The row names a cycle (e.g. "Spring 2027") and the provider now shows only a later cycle, or the programme page states applications have closed. | `cycle closed; next cycle not yet open` |
| `SCOPE` | On re-reading, eligibility is not specifically first/second-year (or incoming freshman): e.g. "all undergraduates", "sophomores and juniors", high school, graduate students. | `Out of scope: <one-line reason>` |
| `DISCONTINUED` | The provider says the programme has ended permanently. Use `❌ **[DISCONTINUED]**` instead of 🔒. | `programme discontinued` |

**Rows with no published deadline** (`No deadline published …`) must have
their application **re-confirmed live every week**. They are the rows most
likely to go stale silently.

### How to check a link properly

Start with the automated probe. It checks every Apply link in about a minute,
using the ATS APIs below where it can, and costs no searches:
```bash
python3 .github/scripts/check_links.py --json /tmp/linkcheck.json --only CLOSED,CHECK
```
`CLOSED` = strong evidence (HTTP 404/410, ATS says the posting is gone or inactive, explicit
"filled/closed/no longer accepting" text); confirm with a glance, then archive.
`CHECK` = blocked, JS-only or redirected; open it in a browser. `LIVE` only means the page
loads; still read it for the cycle year, deadline and open/closed wording.

Then, for anything not settled, try in this order and stop as soon as you have a definitive answer:

1. **ATS public APIs** (authoritative, no bot walls):
   - Greenhouse: `https://boards-api.greenhouse.io/v1/boards/{board}/jobs/{id}` (404 = removed)
   - Lever: `https://api.lever.co/v0/postings/{company}/{id}`
   - Ashby: `https://api.ashbyhq.com/posting-api/job-board/{org}` (job absent = removed)
   - SmartRecruiters: `https://api.smartrecruiters.com/v1/companies/{company}/postings/{id}`
   - Workday: `https://{tenant}.wd{N}.myworkdayjobs.com/wday/cxs/{tenant}/{site}/job/{path}`; check `canApply`, `startDate`, `endDate`.
   - Paylocity / BambooHR / ClearCompany / iCIMS: fetch the public posting page; "no longer available" text = removed.
2. **Plain HTTP fetch** with a normal browser User-Agent; follow redirects and record the final URL.
3. **Headless browser** (Playwright/Chromium is pre-installed in cloud sessions) for JavaScript-rendered pages: wait for network idle, then read the visible text.
4. **Official alternative page**: the programme's own information page, the university's scholarship portal, the firm's "early careers" page.

Known traps (from past audits): `jobs.apple.com` returns 200 for job IDs that
don't exist; `tesla.com/careers` returns 403 to all automated requests; some
Workday tenants 403 the HTML but answer the CXS API. Never archive on these
signals alone.

### Writing the archive row

1. Remove the row from `README.md`.
2. Append it to the **bottom** of the matching `ARCHIVE.md` section. Archive
   headings differ slightly from the README: README "Women & Gender-Minority"
   → ARCHIVE "Women in Tech Opportunities"; README "Rising Freshmen &
   First-Year" → ARCHIVE "Rising Freshmen & Class of 2030 Opportunities".
3. Change the status to `🔒 **[CLOSED]**` (or `❌ **[DISCONTINUED]**`).
4. Append to the end of the title cell: `— Archived YYYY-MM-DD — <reason text>`.
5. Keep the original link. Historical links help next year's rediscovery.
6. **Column mismatch:** ARCHIVE's Scholarships table has **6** columns
   (`Status | Organization | Scholarship | Amount | Application | Deadline`), while
   README's has 7. Fold the README's Eligibility text into the Scholarship cell
   in parentheses. Check every other section's header too and adapt to it.
7. Every archived row gets a `watchlist.json` entry (Phase 3) if the
   programme is likely to recur.

---

## PHASE 2 — RE-VERIFY SURVIVORS (what stays, and what changed)

For every row still active:

- Confirm the deadline hasn't moved (extensions are common). Update the text if it has.
- Flip `⏳ OPENS SOON` → `✅ OPEN` when the application is now live, or archive
  it if the opening date passed and the application never appeared.
- Check that eligibility, pay, location and format (virtual/in-person) still
  match the page. Update any changed facts.
- If a provider has split a programme into several regional or track-specific
  applications, check each one separately. Archive a closed session even if another location is open.
- If you find two rows for the same application, merge them into one.

---

## PHASE 3 — RESURRECTION PASS (archived programmes that reopened)

Most underclassmen programmes run on an **annual cycle**. The archive is a
ready-made lead list.

1. Read `audits/watchlist.json`. For every programme whose
   `expected_open_window` includes this week or has passed, check the official
   page for the new cycle.
2. Also scan `ARCHIVE.md` rows archived for `deadline passed`, `event date
   passed` or `cycle closed` roughly 9–13 months ago. These are the most likely to reopen now.
3. A reopened programme is a **new row** with its new cycle, new deadline,
   new link and today's Date Posted. It still needs full Phase 5 verification.
   Don't move the old archive row back.
4. Update the watchlist entry: `last_seen_open`, `last_checked`, and refine the open window from what you observed.

**`audits/watchlist.json` schema** (array of objects; create the file if missing):
```json
{
  "organization": "Jane Street",
  "program": "FOCUS",
  "section": "PROGRAMS",
  "official_page": "https://…",
  "cohort": "current first-years",
  "typical_open_month": "August",
  "typical_deadline_month": "October",
  "expected_open_window": "2027-08-01/2027-09-15",
  "last_seen_open": "2026-08-20",
  "last_checked": "2026-12-14",
  "notes": "Separate applications per office; check each."
}
```

---

## PHASE 4 — DISCOVERY (new opportunities, niche first)

Plan on spending **most of the run here**. Target this week: **at least 15
newly verified rows, at least 60% of them niche** (definition below). If
verification fails, fewer rows is fine. Never pad.

### 4.0 Non-negotiable minimums (every run)

Whatever happened in Phases 1–3, the run is not finished until discovery has:

- [ ] run **at least 120 discovery searches** and opened **at least 60 candidate pages**;
- [ ] searched **LinkedIn** (Phase 4.5) and **at least 6 niche boards or databases** (Phase 4.6);
- [ ] covered **at least 6 field families** from the table below, **at least 3 of them under-served** (marked ★), starting with the stalest in `audits/coverage.json`, so that every family is searched at least once every 3 weeks;
- [ ] searched **at least 2 countries outside the US** (UK, Ireland, Canada, Australia, New Zealand, Singapore, Hong Kong, EU);
- [ ] rechecked every lead in `audits/leads.json` whose `recheck_after` has passed;
- [ ] logged every query family, source and field covered in the audit and in `audits/coverage.json`.

If you add fewer than 15 rows, the audit must show the work (searches, sources,
rejected candidates) that explains why. "Archive-heavy week" is not a reason.

**Field families (all majors, all spaces):**

| # | Family | Example majors and niches |
|---|---|---|
| F1 | Finance, banking, investing | IB, S&T, asset management, PE/VC, Federal Reserve, credit unions |
| F2 | Accounting, tax, insurance, risk ★(insurance) | regional CPA firms, Big 4 discovery, actuarial, state insurance consortiums |
| F3 | Consulting, strategy, general business | boutique/regional consultancies, family-owned firms, sales leadership |
| F4 | Software, data, AI, cybersecurity | big tech, startups, civic tech, government cyber |
| F5 | Engineering, architecture, construction ★ | AEC firms, utilities, Space Grant, manufacturing, energy |
| F6 | Natural sciences & research | REU-style first-year programmes, labs, observatories, national labs |
| F7 | Health, pre-med, nursing, pharmacy, public health ★ | hospital exploration programmes, pipeline academies, dental/vet/PT |
| F8 | Law, government, policy, public service ★ | UK/IE first-year law schemes, state legislature, city fellowships, think tanks |
| F9 | Humanities, history, languages, religion ★ | humanities centres, archives, museums, translation, ministry |
| F10 | Arts, music, theatre, film, design, fashion ★ | arts councils, orchestras, studios, galleries, festivals, fashion houses |
| F11 | Journalism, media, communications, marketing ★ | newsroom fellowships, PR agencies, publishing, broadcasting |
| F12 | Education, social work, psychology, social sciences ★ | teaching pipelines, nonprofits, research centres, youth services |
| F13 | Agriculture, environment, earth & ocean sciences, meteorology ★ | land-grant, commodity boards, parks, NOAA/USGS-style, conservation corps |
| F14 | Hospitality, sports, events, retail, supply chain & logistics ★ | hotel/resort groups, sports teams and leagues, retailers, 3PLs |
| F15 | Identity & access programmes (any field) | first-gen, HBCU, women, LGBTQ+, disability, veterans, rural, tribal |
| F16 | State, regional & incoming-freshman awards | state agencies, community foundations, university first-year cohorts |

★ = under-served on other lists; give these priority when choosing families.

### 4.1 What "niche" means here

Score each candidate. Two or more points = niche:

- Not listed on the big aggregators (SimplifyJobs/Summer internship GitHub
  lists, Handshake front-page features, Bold.org/Fastweb/Scholarships.com top
  lists, generic "top sophomore programs" blog posts). Spot-check with one search.
- The organization is small, regional, or outside tech/finance/consulting.
- The field is under-served on other lists: humanities, arts, music, theatre,
  education, agriculture, nursing, pharmacy, public health, social work,
  journalism, architecture, law, insurance/risk, supply chain, hospitality,
  construction/trades, meteorology, library science, museum studies, ministry,
  public policy, sports management, environmental science.
- The gate is unusually specific: sophomore-only, first-semester freshmen,
  first-gen + rural, a specific state or county, a specific university's students.
- It is international (UK, Ireland, Canada, Australia, New Zealand, Hong Kong,
  Singapore, EU) with an explicit first/second-year gate.
- It lives only on an institutional portal (AcademicWorks, NGWebSolutions,
  Qualtrics, Microsoft/Google Forms, BambooHR, Paylocity).

### 4.2 The patterns this repository already rewards (mine these deeper)

Analyse the current README and the Oct 2026 audits. These veins have produced
listings and almost certainly hold more:

| Vein | Examples already listed | Where to dig for more |
|---|---|---|
| Regional accounting/CPA firm leadership programmes | Sisterson FORGE/STEEL, Plante Moran, Novogradac | Top-100 regional CPA firms' "campus"/"leadership program" pages: "sophomore leadership program" accounting, "freshman accounting program", "discovery program" audit |
| State insurance-industry consortiums | Wellmark & Delta Dental "Insure Your Future" (Iowa) | Other state insurance education foundations; Gamma Iota Sigma; Spencer Educational Foundation; "insurance internship" sophomore; Grange/mutual insurers |
| Finance sophomore/first-year insight & early-ID programmes | JPMorgan, Stifel, KeyBanc, Baird, Lincoln, Houlihan Lokey, Blackstone, Bain Capital, Insight Partners | Middle-market banks, boutiques, asset managers, PE/VC firms, Federal Reserve banks, credit unions: "sophomore series", "early insight", "freshman/sophomore diversity program", "discovery day" |
| Quant/trading first-year programmes | Jane Street, HRT, Citadel, Five Rings, Optiver, SIG, Point72, Weiss | Smaller prop shops and market makers (e.g. DRW, IMC, Akuna, Tower, Old Mission, Belvedere, Wolverine, Peak6), each with its own careers ATS |
| UK/Ireland law & professional-services first-year schemes | Slaughter and May, Gibson Dunn, Eversheds, Latham, Baker McKenzie, HSF Kramer/Rare, PwC UK | Every Magic/Silver Circle and US-in-London firm's "first-year insight", "spring week", "open day"; Big 4 & mid-tier UK "Talent Academy"/"Spring Insight"; Rare Recruitment; Bright Network; Pathways to Law; Ireland's Big 6 law firms |
| University-run first/second-year research cohorts | Princeton ReMatch, Stanford, UF CUR, Dartmouth, Cornell Einaudi, Durham Laidlaw, HKU | Every Laidlaw Scholars partner university; first-year research programmes at R1s ("first-year research", "FURI", "early research scholars", "sophomore research fellowship"); humanities-centre undergrad fellowships |
| Restricted named scholarships on university portals | UCM, MTSU, USM, SIU, Cal Poly Pomona, BGSU, WKU | `site:academicworks.com sophomore`, `site:academicworks.com "freshman"`, `site:scholarships.ngwebsolutions.com sophomore`, `site:awardspring.com sophomore`; restrict by major keywords |
| Health-career pipelines & early assurance | Mount Sinai FlexMed, Touro RxPLORE, UMN Pre-Health Pathways, Lander Nursing | Pharmacy-school summer academies; dental (ADEA SHPEP sites), PT/OT exploration camps, nursing early-assurance, "BS/MD early assurance sophomore", public-health pipeline programmes, AAMC/ASPPH-listed programmes |
| Arts & music restricted awards | NFMC, Gordon Hay/Blumenthal, Carroll, Wooster | National music federations, state music-teacher associations, theatre-design foundations (USITT), choral/band associations, art museums' undergrad fellowships |
| Agriculture & land-grant | NDSU, CSU Ag Sciences, FMG NZ, Durango/Dude Ranch | Farm Bureau foundations, commodity boards (beef, dairy, corn, soybean, cotton), FFA alumni, land-grant colleges' freshman awards, ag cooperatives' internship programmes |
| Teaching pipelines | Golden Apple, Ole Miss METP | State teaching-fellow programmes, "teacher cadet" college scholarships, Teach for America early programmes, education-honours cohorts |
| Engineering/AEC associations | AISC, AMS, Penn State NASA Space Grant | ASCE/ASME/ASHRAE/NAHB/AGC student chapters, state Space Grant consortiums (one per state), ACE Mentor college scholarships, construction firms' freshman internships (e.g. Gateway Engineers) |
| Big-tech first/second-year programmes | NVIDIA Ignite, SAP STAR | Google STEP successor programmes, Microsoft Explore successors, Meta University-style programmes, Salesforce Futureforce, Capital One/Amex/Goldman early programmes, semiconductor firms' freshman tracks |
| HBCU / Women / identity-focused early programmes | UNCF/Fidelity, NC A&T, NCCU, UMBC CWIT, Michigan WISE, Girls Who Invest | SEO Career Prep, Jopwell, MLT, Rewriting the Code, ColorStack, Out in Tech, HACU, AISES, SACNAS, NSBE/SHPE/SWE corporate partner programmes; ensure explicit first/second-year gates |
| State & incoming-freshman awards | Bright Futures, Palmetto Fellows, Tennessee Promise, WUE, Goodrich | All 50 states' higher-ed agencies (initial-award applications only); community foundations' incoming-freshman awards; university "Centennial/Presidential" first-year scholarship cohorts with explicit applications |

### 4.3 Search playbook

Run many targeted searches. Rotate sectors and countries week to week so
coverage widens over time; record which sectors you covered in the audit.

**Keyword bank (combine with a sector, a country, or a site: filter):**
`"sophomore program"`, `"sophomore leadership program"`, `"sophomore series"`,
`"freshman internship"`, `"first-year internship"`, `"first-year students only"`,
`"current sophomores"`, `"current first-year"`, `"Class of 2029"`, `"Class of 2030"`,
`"graduating in 2029"`, `"graduation date between"` 2028 2029,
`"early insight"`, `"spring insight"`, `"spring week"`, `"first-year insight"`,
`"discovery program"`, `"exploration program"`, `"explore program"`,
`"early identification"`, `"early ID"`, `"pre-internship"`, `"externship"` freshman,
`"early assurance"` sophomore, `"rising sophomore"`, `"incoming freshman scholarship"`,
`"first-semester freshmen"`, `"second-year undergraduates"`, `"year 1 undergraduate"`,
`"first year of a three-year degree"`.

**Site filters that surface hidden listings:**
`site:myworkdayjobs.com`, `site:boards.greenhouse.io` / `site:job-boards.greenhouse.io`,
`site:jobs.lever.co`, `site:jobs.ashbyhq.com`, `site:jobs.smartrecruiters.com`,
`site:bamboohr.com`, `site:recruiting.paylocity.com`, `site:clearcompany.com`,
`site:icims.com`, `site:academicworks.com`, `site:scholarships.ngwebsolutions.com`,
`site:qualtrics.com`, `site:forms.office.com OR site:forms.cloud.microsoft`,
`site:docs.google.com/forms`, `site:grad.allhires.com`, `site:*.edu`, `site:*.ac.uk`.

**Example compound queries:**
- `site:myworkdayjobs.com "sophomore" intern 2027 -junior`
- `site:academicworks.com "sophomore" "music education"`
- `"first-year insight day" law 2027 site:*.co.uk OR site:*.com`
- `"sophomore leadership program" accounting 2027`
- `"incoming freshmen" scholarship agriculture 2027 application`
- `"first-year students" research fellowship humanities 2027 apply`

**Second-order sources** (read for leads, then verify at the official source;
LinkedIn and niche boards have their own playbooks in 4.5 and 4.6):
university career-centre "underclassmen opportunities" pages, honours-college
newsletters, departmental undergrad-advising pages, professional-association
student pages, Reddit/LinkedIn posts by students who did a programme last year,
the "Considered but not added" tables in `audits/`, and other GitHub lists
(never copy rows; verify independently).

### 4.4 Triage before deep verification

Drop a candidate quickly if: eligibility includes juniors/seniors or "all
undergraduates" with no first/second-year track; it's a high-school or
graduate programme; it's only a newsletter or interest form; the current cycle
has closed; or it's already in README.md (check by organization + programme
name **and** by URL). Promising but not yet open → `audits/leads.json` (or
`watchlist.json` if the opening date is known).

**`audits/leads.json` schema:**
```json
{
  "organization": "…", "program": "…", "url": "…", "section_guess": "PROGRAMS",
  "why_promising": "sophomore-only, regional, not on aggregators",
  "blocker": "2027 cycle not yet posted",
  "first_seen": "2026-12-14", "recheck_after": "2027-01-15"
}
```

### 4.5 LinkedIn playbook (every week)

LinkedIn is where many small employers, regional firms and university programmes
announce first/second-year openings that never reach the big lists. Use it as a
**lead source**. Rules:

- **Never log in, create an account, message anyone, or get past a login wall or
  bot check.** Use only what a search engine indexes and what public pages show
  without signing in. If a page demands sign-in, use the search snippet to identify
  the employer and programme, then go to the employer's own site.
- **Trace every lead to the official application page** (the employer's careers site
  or ATS: Workday, Greenhouse, Lever, Ashby, iCIMS, etc.) and verify it there under
  Phase 5. Use a LinkedIn URL as the Apply link only if LinkedIn is the *only*
  application route and the public posting page states the first/second-year gate.
- Recruiter and employee posts are often about last year's cycle. Confirm the current
  cycle's dates on the official page before treating anything as open.

**Queries (rotate; combine with a field family, city or country):**
- `site:linkedin.com/jobs/view "sophomore" intern 2027`
- `site:linkedin.com/jobs/view "freshman" OR "first-year" internship 2027 -senior`
- `site:linkedin.com/jobs/view "sophomore program" OR "sophomore leadership"`
- `site:linkedin.com/posts "applications are open" sophomores 2027`
- `site:linkedin.com/posts "first-year" OR "freshmen" "insight" OR "discovery program" 2027`
- `site:linkedin.com/posts "rising sophomores" program apply`
- `site:linkedin.com/posts "spring week" OR "first-year insight" 2027` (UK)
- `site:linkedin.com/posts career center "underclassmen" opportunity`
- `site:linkedin.com/company "early talent" "sophomore"`
- `site:linkedin.com/pulse "programs for sophomores" OR "freshman internships"`

**Who to look for:** university career-centre and honours-college accounts,
early-careers / campus recruiting teams at regional firms, professional
associations' student arms, diversity-pipeline nonprofits (SEO, MLT, Rare, Jopwell,
ColorStack), and students posting "I just finished X programme as a sophomore",
which reveals programmes to check for the next cycle.

### 4.6 Niche boards, databases and communities (at least 6 per week)

Rotate through these; each is a **lead source** only. Many require sign-in
(Handshake, Wellfound applications, some scholarship databases): never sign in.
Use public pages and search-engine indexes, then verify at the official source.

| Space | Where to look |
|---|---|
| General early-career boards | WayUp, RippleMatch public pages, Handshake public employer pages, Built In (city editions), Wellfound/AngelList, Indeed / Glassdoor / ZipRecruiter (`"freshman intern"`, `"sophomore intern"`), Internships.com, Chegg Internships, College Recruiter, Symplicity-hosted public boards |
| UK / Ireland / international | Bright Network, Gradcracker, TargetJobs, RateMyPlacement, Prospects, AllAboutLaw, LawCareers.net, The Student Room, Rare Recruitment, Pathways to Law, GradIreland, Seek & GradConnection (AU/NZ), Talent Egg (CA), JobsDB (HK/SG) |
| Research & STEM | NSF REU site search, Pathways to Science, Science Buddies, institutional "first-year research" pages, national labs (SULI-style programmes), AAAS/ACS/APS/AGU student pages, Space Grant consortia |
| Health | AAMC pipeline listings, AACP/AACN/ADEA pipeline pages, hospital "explorer"/"summer academy" pages, public-health schools' undergrad pipelines |
| Law, policy & government | USAJobs Pathways (filter by student), state legislature intern pages, city/county fellowship pages, Idealist, think-tank careers pages, Chambers Student |
| Arts, media & humanities | NYFA classifieds, Playbill jobs, Americans for the Arts, ArtSearch, Mandy, Entertainment Careers, journalism groups (NABJ, NAHJ, AAJA, SPJ, Dow Jones News Fund), museum associations (AAM, state museum associations), HigherEdJobs student roles |
| Agriculture & environment | AgCareers.com, state Farm Bureau foundations, Conservation Job Board, Texas A&M Wildlife job board, Student Conservation Association, NOAA/USGS student pages |
| Hospitality, sports & retail | TeamWork Online, WorkInSports, Hcareers, NCAA Market, retailer early-careers pages |
| Scholarships | Scholarships.com, Fastweb, Bold.org, Unigo, ScholarshipOwl, CareerOneStop scholarship finder, Going Merry, university AcademicWorks / NGWebSolutions / AwardSpring portals, community-foundation portals (search `"community foundation" scholarship "incoming freshman" 2027`) |
| Professional associations | Student pages of AICPA, NABA, ALPFA, Ascend, IIA, Gamma Iota Sigma, ASCE, ASME, NSBE, SHPE, SWE, AISES, SACNAS, oSTEM, ACM, IEEE, AMS (meteorology), AMA (marketing), PRSSA, ASLA, AIA/AIAS, NAHB |
| Communities | Reddit (r/csMajors, r/FinancialCareers, r/Accounting, r/premed, r/prelaw, r/UniUK, r/Scholarships, r/college, field and university subreddits), X/Threads announcements, Discord and Slack servers of student organisations, GitHub internship lists (never copy rows) |

For each board, search **first/second-year gate words** (keyword bank) plus a
field term. Note which boards produced verified rows in the audit so future runs
can favour the productive ones.

### 4.7 Coverage log (`audits/coverage.json`)

Update this file at the end of every run so next week starts with the stalest areas:
```json
{
  "fields": {"F1": {"last_searched": "YYYY-MM-DD", "rows_added_last_run": 0}, "...": {}},
  "countries": {"UK": "YYYY-MM-DD", "IE": null, "CA": null, "AU": null, "NZ": null, "SG": null, "HK": null, "EU": null},
  "sources": {"linkedin": "YYYY-MM-DD", "wayup": null, "bright_network": null, "...": null},
  "veins": {"regional_cpa": "YYYY-MM-DD", "...": null}
}
```
`null` means never searched: treat it as stalest.

---

## PHASE 5 — VERIFICATION STANDARD (every new or reopened row)

A candidate is publishable only when **all** of these are confirmed on
**official** sources (the provider's own site, its ATS, or its official form):

1. **Current cycle.** The page names the upcoming term/year, and it is not last year's page.
2. **Live application.** A working application entry point (ATS posting
   with apply enabled, an open form, an open portal opportunity). An
   information page alone is not enough.
3. **Eligibility gate.** Explicit first-year/sophomore (or incoming-freshman)
   language. Record every other gate: institution, state/country, major, GPA,
   citizenship/work authorisation/sponsorship, age, gender/identity focus,
   degree length, transfer status, service commitments, fees.
4. **Deadline.** The final application deadline with time and time zone if
   published; otherwise `No deadline published (live application)`.
5. **Material terms.** Paid/stipend amount, duration, dates, location/format,
   travel support. Say "not stated" rather than guessing.
6. **Canonical URL.** Link straight to the application or the specific
   posting, with tracking parameters removed (keep any ATS `source` parameter
   only if the link breaks without it). No referral or affiliate links.
7. **Category.** Pick the single best table:
   - Paid/structured internship → INTERNSHIPS
   - Insight day, fellowship, externship, mentoring, academy, early assurance, leadership programme → PROGRAMS
   - Campus ambassador with an explicit first/second-year gate → AMBASSADORS
   - Research or creative inquiry → RESEARCH
   - Money for current freshmen/sophomores → SCHOLARSHIPS
   - HBCU-specific → HBCU; women/gender-minority focus → WOMEN
   - Incoming college freshmen or first-semester cohorts → RISING_FRESHMEN
   - State/regional agency award with an incoming-freshman or early-college gate → STATE

Save an evidence record for each verified row (Phase 7 JSON). Record the
exact verification timestamp.

---

## PHASE 6 — PUBLISH

1. Insert the new rows into `README.md` following the schemas, badge and ordering rules above.
2. Run the badge script, then lint:
   ```bash
   python3 .github/scripts/closing_soon.py
   python3 .github/scripts/lint_tables.py
   ```
   Fix every error. Re-run until you get `0 error(s)`.
3. Update the README intro paragraph that starts `**Last expanded:`. Give
   today's date, the new total count of distinct open applications (count the rows),
   how many were added and archived this week, and a link to this week's audit file.
   Keep the existing audit links and add the new one.
4. Update the "Latest full active-list audit" line in `ARCHIVE.md`.
5. Optional but recommended: `cd web && npm ci && npm run build` to confirm the site still parses the README.
6. Do **not** touch `listings.json` except through the issue workflows.

---

## PHASE 7 — AUDIT TRAIL

Create two files:

**`audits/YYYY-MM-DD-weekly.md`**, with these sections:
- **Summary:** before/after counts per section; added / archived / updated / resurrected counts; sectors and countries searched this week.
- **Discovery log:** searches run, candidate pages opened, field families covered (F-codes), countries, LinkedIn queries used, niche boards checked, and which sources produced verified rows. This shows the Phase 4.0 minimums were met.
- **Archived:** one row per archived listing: organization, programme, reason code, evidence (URL + what you saw).
- **Updated:** changed deadlines, statuses, eligibility or links, with old → new values.
- **Added:** one row per new listing: category, organization/programme (linked), eligible cohort, deadline, niche score + why, application check evidence.
- **Unverifiable this week:** rows kept but not confirmed (they'll be archived next week if still unverifiable).
- **Considered but not added:** every rejected candidate with a one-line reason. This prevents next week's run from re-checking the same dead ends.
- **Next week's focus:** watchlist items due, leads to recheck, sectors not yet covered.

**`audits/YYYY-MM-DD-weekly.json`**, in the same shape as the existing
`audits/2026-10-14-additional-active-applications.json`:
```json
{
  "assembled_on": "YYYY-MM-DD",
  "timezone": "America/New_York",
  "application_submission_performed": false,
  "active_application_count": 0,
  "category_counts": {"INTERNSHIPS": 0, "PROGRAMS": 0, "AMBASSADORS": 0, "RESEARCH": 0, "SCHOLARSHIPS": 0, "HBCU": 0, "WOMEN": 0, "RISING_FRESHMEN": 0, "STATE": 0},
  "added": [{"organization": "", "program": "", "url": "", "section": "", "status": "verified_open", "verified_at": "ISO-8601", "eligibility": "", "deadline": "", "niche_score": 0, "niche_reasons": [], "application_evidence": "", "evidence_urls": []}],
  "archived": [{"organization": "", "program": "", "url": "", "section": "", "reason_code": "DEADLINE_PASSED", "evidence": "", "checked_at": "ISO-8601"}],
  "updated": [{"organization": "", "program": "", "field": "", "old": "", "new": "", "evidence_url": ""}],
  "unverifiable": [{"organization": "", "program": "", "url": "", "attempts": "", "consecutive_weeks": 1}]
}
```

Also update `audits/watchlist.json`, `audits/leads.json` and `audits/coverage.json`.

---

## PHASE 8 — COMMIT, PR AND REPORT

1. Commit in logical chunks:
   - `chore(weekly): archive N expired/dead listings (YYYY-MM-DD)`
   - `feat(weekly): add N verified underclassmen opportunities (YYYY-MM-DD)`
   - `docs(audit): weekly audit YYYY-MM-DD`
2. Push the branch and open a pull request titled
   `Weekly refresh YYYY-MM-DD: +N added, −M archived`. The body holds the
   Summary section of the audit plus a short list of the new niche finds.
3. Confirm the `Lint Tables` check passes on the PR.
4. Final report to the maintainer (in chat):
   - before → after active count, per section
   - added (highlight the 5 most niche), archived (by reason), updated, resurrected
   - discovery coverage: field families, countries, LinkedIn and niche boards searched
   - anything unverifiable, and any judgement calls the maintainer should review
   - top leads and watchlist items for next week

---

## QUALITY BAR — SELF-CHECK BEFORE YOU FINISH

- [ ] No active row has a final deadline before today.
- [ ] Every "No deadline published" row was re-confirmed live this run.
- [ ] Every new row has explicit first/second-year (or incoming-freshman) evidence on an official page.
- [ ] No duplicates (same URL, or same organization + programme) anywhere in README.md.
- [ ] Every archived row has `— Archived YYYY-MM-DD — reason` and sits in the right ARCHIVE section with the right column count.
- [ ] `lint_tables.py`: 0 errors; `closing_soon.py` ran; README count line updated.
- [ ] Discovery ran with its own agents and met every Phase 4.0 minimum (≥120 searches, LinkedIn, ≥6 niche boards, ≥6 field families incl. ≥3 ★, ≥2 non-US countries, due leads rechecked).
- [ ] Every LinkedIn or aggregator find was verified on the official application page.
- [ ] Audit `.md` + `.json`, `watchlist.json`, `leads.json` and `coverage.json` written.
- [ ] No applications submitted, no accounts created, no providers contacted.

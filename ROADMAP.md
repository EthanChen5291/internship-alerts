# Roadmap

What works today, and what's next. Want to help? Pick anything under **Next** and
open a pull request (see [CONTRIBUTING.md](CONTRIBUTING.md)).

Difficulty: 🟢 easy · 🟡 medium · 🔴 hard

## Working today

**Coverage**
- Reads about 5,600 job boards from about 5,200 employers across Greenhouse, Lever,
  Ashby, Workday, SmartRecruiters, Oracle, Rippling, Workable, Breezy, Recruitee and
  Eightfold, plus the career sites of Amazon, Google, Apple, Atlassian and Microsoft's
  student programs.
- Fetches every board concurrently with retries, backoff, per-host rate limits, and a
  circuit breaker that quarantines dead boards and retries them later.
- Discovers new employers daily from public datasets.

**Accuracy**
- A cycle is listed only when the employer states it; recent postings that name no
  cycle get their own section instead of a guess.
- Real posted dates from each portal, frozen so they never shift.
- Sponsorship flags (🇺🇸 / 🛂) read from every posting, and a ✓ for employers with a
  USCIS H-1B track record.
- Skill and pay extraction from posting text.
- Every publish passes `tools/verify_accuracy.py`; a weekly audit re-checks
  undated roles against their posting text.
- 600+ tests, ruff and actionlint on every change.

**Ways to use it**
- README list, [live dashboard](https://ethanchen5291.github.io/internship-alerts/)
  with search, filters and saved roles, CSV, JSON API, and an Atom feed.
- Email alerts through Feedrabbit (RSS-to-email), plus Discord and Telegram hooks.
- Drop Radar: when each big company usually opens applications, as a calendar feed.
- Run your own copy for instant alerts, a big-company fast lane checked every few
  minutes, underclassman program alerts, and resumes tailored to each role
  ([PERSONAL_SETUP.md](PERSONAL_SETUP.md)).

## Known limitations

- **Workday** has blocked automated reads since 2026-11-16, so most Workday-hosted
  roles are missing from the public list until that changes. Personal alerts fill
  the gap from SimplifyJobs' public listings.
- **GitHub's scheduler** runs the 30-minute update only a few times a day in
  practice. The fast lane is the workaround for time-sensitive companies.
- **One cycle at a time**: a bare "2027" in a title can only be assigned when one
  tracked cycle has that year.

## Next

**Coverage**
- 🟢 Add companies to `data/candidates.json`.
- 🟡 Jobvite and iCIMS connectors (copy one in `src/intern_engine/connectors/`).
- 🔴 A Workday path that survives its bot protection.

**Accuracy**
- 🟡 Assign bare-year titles when two cycles share a year (e.g. Summer and Fall 2027),
  using the posting text.
- 🟢 Teach the sponsorship classifier phrasings it misses (add a test, add the pattern).

**Product**
- 🟡 A hosted email list with double opt-in (the Supabase schema in `db/` is ready).
- 🟡 Per-company pages: every open role and past opening dates.
- 🟡 A ghost-posting detector for roles that stay up long after they're filled.
- 🟢 State tags on each row.

## Good first issues

1. **Add companies**: add names to `data/candidates.json`, then run
   `python run.py harvest` and `python run.py update`.
2. **Improve the filters** in `src/intern_engine/filters.py` (what counts as a tech
   internship).
3. **Improve the sponsorship classifier** in `src/intern_engine/sponsorship.py`.

Questions? Open an issue.

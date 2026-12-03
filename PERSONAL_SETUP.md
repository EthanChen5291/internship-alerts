# Run your own copy

The [public list and dashboard](https://ethanchen5291.github.io/internship-alerts/)
work for everyone with no setup. Run your own copy when you want more:

- **Instant email alerts** to your inbox after every scan, instead of a daily digest.
- **A big-company fast lane** that checks the companies you care about most every
  few minutes and emails a new role as soon as it appears.
- **A resume tailored to each role**, generated in your browser from your own facts.
- **Your own scope**: different cycles, categories, or excluded companies.

It runs entirely on free GitHub Actions and a free Brevo account. Setup takes about
15 minutes.

## 1. Create your copy

1. On this repository's page, click **Use this template → Create a new repository**.
   Keep it **public**: public repositories get GitHub Actions minutes for free, and
   a schedule this frequent can exhaust a private repository's monthly allowance.
2. In your new repository, open **Settings → Pages**, choose **Deploy from a branch**,
   branch `main`, folder `/docs`, and save. Your dashboard will live at
   `https://<your-username>.github.io/<repo-name>/`.
3. Open the **Actions** tab, enable workflows if GitHub asks, then run
   **Update internships** once by hand. After that it runs on its own.

Everything (README, dashboard, feed, CSV, API) automatically points at your copy;
no URLs need editing.

> GitHub runs scheduled workflows on a best-effort basis. The update is scheduled
> every 30 minutes, but in practice it usually runs a few times a day. The fast lane
> in step 3 is what makes alerts quick.

## 2. Email alerts (Brevo)

Create a free [Brevo](https://www.brevo.com/) account, verify a sender address, and
add these under **Settings → Secrets and variables → Actions → Repository secrets**:

| Secret | What it is |
|---|---|
| `BREVO_API_KEY` | Your Brevo transactional API key |
| `MAIL_FROM` | The verified sender, e.g. `Internship Alerts <you@example.com>` |
| `ALERT_EMAIL_TO` | The inbox that should receive alerts |
| `APPLICANT_PROFILE_JSON` | Optional: your skills and projects, for personalized advice in each alert (no contact details) |

New roles found in one scan arrive bundled in one email with direct apply links.
Underclassman programs (watched in `src/intern_engine/programs.py`) are the
exception: each gets its own email so a short-lived program never gets buried.

Alerts go out only after the refreshed site has been published. If delivery fails,
the roles stay queued and are retried on the next successful scan.

To check the setup, run the **Test personal email** workflow from the Actions tab.

Never put credentials or email addresses in `data/config.json` or anywhere else in
the repository. Actions secrets are the only place they belong.

## 3. The big-company fast lane

`data/watchlist.json` lists the companies checked every few minutes by the
**Watch big companies** workflow. Edit the list to match your targets (names must
match `data/companies.json`). The first run learns each company's current roles
silently, so you are only emailed about roles posted after that.

While an ATS is blocking automated reads (named in `KNOWN_OUTAGE_SOURCES` in the
workflows; Workday at the moment), your alert email also includes that ATS's new
roles from SimplifyJobs' public listings, marked "via Simplify". These never enter
the public list.

## 4. A tailored resume for every role

Each dashboard row has a **Resume** link. The first time you use it:

1. Download [`docs/resume.example.json`](docs/resume.example.json).
2. Replace the example facts with your real resume facts.
3. Open any role's **Resume** link and load your JSON file.
4. Optionally choose **Remember on this browser**.
5. Choose **Save as PDF** and use the browser's PDF destination.

The tool never uploads your resume. It only reorders your existing skills, projects
and bullet points by keyword relevance to the posting; it never rewrites or adds
claims. The company and role appear in the preview but not on the printed page.

Prefer the command line:

```bash
python tools/tailor_resume.py \
  --resume private/resume.json \
  --job-id 'greenhouse:example:123' \
  --output tailored-resumes/example-software-intern.pdf
```

`private/` and `tailored-resumes/` are git-ignored, so your resume can't end up in
the public site by accident.

## 5. Change the scope

`data/config.json` controls what gets listed:

| Field | Meaning |
|---|---|
| `cycles` | Cycles to track, e.g. `["Summer 2027"]` |
| `regions` | `["US"]`, `["Canada"]`, or both |
| `excluded_categories`, `excluded_title_terms` | Categories or title words to leave out |
| `max_per_company` | Cap per company in the README table (the dashboard shows all) |

A bare year in a title ("2027 Software Engineer Intern") is only assigned when
exactly one tracked cycle has that year, so tracking both `Summer 2027` and
`Fall 2027` leaves those titles unassigned. Run `python -m pytest` after any change.

## 6. Optional extras

- **Discord**: set `DISCORD_WEBHOOK_URL` to post new roles to a channel.
- **Telegram**: set `TELEGRAM_BOT_TOKEN` and `TELEGRAM_CHAT_ID`.
- **Brown University students**: `brown/` watches Brown Workday's *Find Student
  Jobs* report for on-campus jobs you can study during. It runs on your own Mac
  (the page is behind Brown SSO and Duo), not in Actions. Setup is in
  [brown/README.md](brown/README.md).

## Running locally

```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements-dev.txt
python run.py update      # fetch every board and rebuild all outputs
python run.py render      # rebuild outputs from the stored data, no fetching
python -m pytest -q       # the full test suite
```

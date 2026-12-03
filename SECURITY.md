# Security Policy

## Reporting a vulnerability

Please **don't** open a public issue for a security problem. Use GitHub's
[private vulnerability reporting](../../security/advisories/new)
(Security → Report a vulnerability).

You'll get an acknowledgement within 72 hours and a plan for a fix. This is a
personal project, not a company with an on-call rotation, but anything that
could leak a credential or let someone alter what this repo publishes gets
same-day attention.

## What's in scope

- Injection into generated artifacts (`README.md`, `docs/index.html`, the CSV,
  the Atom feed, the JSON API) via attacker-controlled job posting text.
- Anything that lets a third party alter what this repo publishes.
- Leaked credentials in the repo or in Actions logs.
- The browser tools (dashboard, resume tailoring) sending data anywhere they
  say they don't.

## What's out of scope

- Content of third-party job postings themselves.
- Rate limits or availability of the job-board APIs this project reads.
- Feedrabbit, which delivers the optional RSS-to-email alerts — report those
  to Feedrabbit.
- Reports from automated scanners with no demonstrated impact.

## Design notes relevant to security

- **No secrets in the repo.** All credentials are GitHub Actions secrets. Every
  integration does nothing when its secrets are unset.
- **No email list is stored here.** Committed state files hold counts, cursors
  and role ids only.
- **The CSV is neutralized** against spreadsheet formula injection (`=`, `+`,
  `-`, `@` prefixes), because job titles are third-party text.
- **All HTML output is escaped** at render time.
- **GitHub Actions are pinned to commit SHAs**, not mutable tags.
- **Every publish passes an accuracy gate** (`tools/verify_accuracy.py`) before
  anything is committed.

The optional hosted signup (`db/schema.sql`, Supabase with row-level security)
is kept in the code for anyone who wants to run a public email list; it is not
enabled on this deployment.

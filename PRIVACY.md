# Privacy

Short version: this site collects nothing about you. There are no accounts, no
cookies, no analytics, and no email list stored by this project.

## The dashboard

The dashboard is a static page served by GitHub Pages. It sets no cookies, loads
no third-party scripts, and runs no analytics.

**Saved roles** (the ★ button) are stored in your browser's `localStorage`.
They never leave your device. Clearing site data removes them, and they don't
sync across devices because there is no server holding your list.

**Tailored resumes** (the **Resume** link on each role) run entirely in your
browser. The resume JSON you load is kept in `localStorage` only if you choose
to; it is never uploaded.

## Email alerts

The **Email me new roles** button hands you to
[Feedrabbit](https://feedrabbit.com), a free RSS-to-email service, with this
project's public feed filled in. Your email address goes to Feedrabbit, not to
this project, and Feedrabbit's own privacy policy applies. Every email it sends
has an unsubscribe link.

If you [run your own copy](PERSONAL_SETUP.md), alerts go from your own Brevo
account to your own inbox, configured through your own GitHub Actions secrets.
Nothing about that setup is shared with this repository.

## Job data

Everything about jobs comes from employers' public job boards. No applicant data
is involved at any point. Full posting descriptions are not republished, only
classifications derived from them (cycle, sponsorship verdict, skill tags, pay
when stated).

## Committed state

The repo commits a few small state files so scheduled runs agree with each
other (`data/mail_state.json`, `data/outbox.json`). They hold counts, cursors and
role ids, never plaintext email addresses.

## Questions

Open an [issue](../../issues) for anything privacy-related, or use
[private vulnerability reporting](../../security/advisories/new) if it shouldn't
be public.

## Changes

Material changes to this document are recorded in the repo's commit history,
which is public and permanent.

# Magaya Advisory | Kuda Lead Backend Notes | v1

Draft only. Nothing in this file has been deployed, and no database tables have been created.

## Recommendation

Use the PHP mail endpoint with a CSV log. Do not use Supabase for this event.

The live site is a static cPanel tree with Apache settings in `.htaccess`. The current contact form is a `mailto:` form with no server handler. The connected Supabase MCP could host a table later, but it would need a KEEP, a new table, row level security, a public anon key in the page, and a separate step to email `admin@magayaadvisory.co.zw`. Leads would sit in a dashboard unless that extra step is built. For a breakfast event, the inbox is the record that will actually be read.

The PHP option stays on the existing host, emails the firm address already in use, and writes a backup CSV if mail is delayed or fails.

## What is already drafted, locally only

- Form on `/kuda/` and `/kuda-b/` posts to `/kuda/lead.php`
- `lead.php` validates the fields, ignores bot honeypot submissions, emails `admin@magayaadvisory.co.zw`, and appends a row to `/kuda/private/leads.csv`
- `/kuda/private/.htaccess` denies web access to the CSV
- Fields: name, email, phone or WhatsApp, company, interest, event met at, plus `utm_source` when the visitor arrives from the QR code

## What Bruce must do or approve

1. Give KEEP, EDIT, HOLD or CUT on landing page Option A or Option B. The QR code points at `https://magayaadvisory.co.zw/kuda/`, which is Option A until a KEEP says otherwise.
2. Give KEEP, EDIT, HOLD or CUT on the lock screen wallpaper (plain, or the variant with the name).
3. Confirm the PHP mail plus CSV approach, or say if Supabase is preferred instead.
4. After a KEEP, upload the Option 2 site (or at least `kuda/`, `kuda-b/` if still wanted, and `assets/css/kuda.css`) to the live host. The QR will not work until `/kuda/` is on magayaadvisory.co.zw.
5. After upload, send one test request through the form and confirm the email arrives and a row appears in `/kuda/private/leads.csv`.
6. On the host, confirm PHP `mail()` is available and that the web user can write to `/kuda/private/`.
7. Put the chosen wallpaper on Kuda's lock screen and test-scan the QR with a second phone before the talk.
8. Do not publish without a KEEP.

## If Supabase is chosen later

A table with insert-only for the anonymous key, and no public read, would be enough. Suggested columns: `id`, `created_at`, `name`, `email`, `phone`, `company`, `interest`, `event_met_at`, `utm_source`, `user_agent`. Email notification would still need an Edge Function, a webhook, or someone checking the table during the event. This has not been created.

## Still missing

- A photograph of Kuda (the page has a placeholder).
- Kuda's official title (none is recorded in the site files or memory, so none was invented).

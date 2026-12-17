# Magaya Advisory

Static site for [magayaadvisory.co.zw](https://magayaadvisory.co.zw). This repository holds the approved v8 deploy package. Pages are plain HTML with shared stylesheets. PHP is used only for the Finance & Accounting pricing assessment form and the personal-page follow-up forms. The deployed look is Option 2 (Bold): pages use `theme-2`.

This GitHub repository is public. Lead and assessment CSV logs are created on the server and are not stored here.

## Repository

```
public_html/    approved v8 site, ready to upload
build/          site generator (the working _build/ folder) and its static assets
README.md       this file
```

`public_html/` is the site that goes live. Upload its contents into the hosting account. `build/` keeps the generator so it can be revised later. Do not replace `public_html/` with output from `build/build.py`. That script writes `Option 1`, `Option 2` and `Option 3` next to `build/`, and those folders do not contain the approved Finance & Accounting rate card pages.

From the repository root, `python3 build/build.py` runs the generator with Python 3. Leave `public_html/` as the approved copy.

## v8 contents

The Decision Clarity Learning Centre is public at `resources/decision-clarity/`. It offers six branded A4 PDFs (the Playbook, Decision Brief, Opportunity Assessment, Risk and Reward Field Guide, Decision Journal, and Decision Review). Each PDF and the page link to `https://riskrewardnavigator.lovable.app/`. The files live in `assets/resources/decision-clarity/`.

The sitewide footer has a Resources column linking to Resources and Decision Clarity. Bruce and Kuda use the personal-page footer, which includes the same two links. The "Preview. This page is under review." banner is not in this package.

Resources (`resources/`) is public. It is in the main menu, the footer and `sitemap.xml`, and it offers the Eclipse Connections presentation from 25 November 2026 as a PowerPoint download.

`finance.html` and `accounting.html` are the Finance & Accounting combination pages. Both are indexable, and both include the rate card and the Request a Pricing Assessment form. `finance-accounting.html` is not part of this package.

The IT rate card on `it.html` and `bruce/` matches the approved 17 December 2026 figures. Plan Finder v2 sits above that rate card, and on the Finance & Accounting pages, so a visitor can select requirements and see an indicative package. The styles and script are `assets/css/plan-finder.css` and `assets/js/plan-finder.js`.

Rate card and assessment handler:

- `assets/css/finance-rate-card.css`
- `assets/js/finance-rate-card.js`
- `pricing-assessment.php` emails `admin@magayaadvisory.co.zw` and appends a backup row to `private/pricing-assessments.csv`
- `private/.htaccess` denies web access to that folder

`bruce/lead.php` and `kuda/lead.php` email the same address and log to `bruce/private/leads.csv` and `kuda/private/leads.csv`. Each private folder has its own `.htaccess`. `404.html` stays `noindex`.

## Deploy to Unicorn cPanel

1. Sign in to cPanel and open File Manager.
2. Open the account `public_html` (the web root for magayaadvisory.co.zw). Back up anything you still need.
3. Upload the contents of this repository's `public_html/` folder, not the folder itself, so `index.html` lands directly inside the account `public_html`.
4. Enable Settings, Show Hidden Files, and confirm every `.htaccess` uploaded: the site root, `bruce/`, `kuda/`, `private/`, `bruce/private/` and `kuda/private/`. Dotfiles are easy to miss.
5. Confirm PHP `mail()` is available and that the web user can write `private/`, `bruce/private/` and `kuda/private/`. The CSV logs are created on the first successful submission. Do not download those files into this repository.
6. Visit https://magayaadvisory.co.zw. In cPanel, run SSL/TLS Status (AutoSSL) if HTTPS is not active, then uncomment the HTTPS lines in the root `.htaccess`.
7. Optional: submit https://magayaadvisory.co.zw/sitemap.xml in Google Search Console.

## Sitemap

- `index.html` Home
- `about.html` About
- `services.html` Services overview
- `it.html` IT Advisory
- `finance.html` Finance & Accounting (rate card)
- `accounting.html` Finance & Accounting (rate card)
- `legal.html` Legal Advisory
- `insights.html` Insights
- `events.html` Events
- `contact.html` Book a consultation and contact
- `privacy.html` Privacy notice
- `bruce/` Bruce Nigel Magaya
- `kuda/` Kuda Magaya
- `resources/` Resources
- `resources/decision-clarity/` Decision Clarity Learning Centre
- `404.html` Page not found (not listed in `sitemap.xml`)

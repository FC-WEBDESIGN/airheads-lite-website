# Airheads Lite website

The website for the Airheads Lite phone app, at lite.airheads.app, served by a Cloudflare Worker.

## How it fits together

- `build.py` writes the pages in `public/` from the approved designs: the home page, the help centre, delete your account and the 404 page. It also writes `sitemap.xml`, `robots.txt` and `llms.txt`, and each page's title, description, share tags and schema.
- `content/help_content.py` holds every help centre question and answer. Change answers there.
- `src/site.css` and `src/site.js` are copied into `public/assets/` with a fingerprint in the name, so visitors always get the latest version.
- `src/worker.js` handles the two things a plain page cannot: the delete-your-account form (`/api/delete-request`) and the `/get` link used by the QR code.
- `tools/make_images.py` draws the share image and the home-screen icon. Run it only when that artwork changes.
- `marketing/qr/` holds the branded QR code (SVG for print, PNG, and a 1080 by 1350 card for posts). It points to https://lite.airheads.app/get and is redrawn with `tools/make_qr.py marketing/qr` then `tools/render_qr.py`. These files are not part of the website.
- `public/` is the built site. It is committed, so Cloudflare needs no build step.

## Changing the site

1. Change `build.py`, `content/help_content.py` or `src/`.
2. Run `python3 build.py 2026-12-01`, giving the date of the change.
3. Commit everything, including `public/`.

The builder stops with an error if a link points at a page or section that does not exist, if an image is missing, or if a heading ends in a full stop.

## Delete your account requests

The form emails hello@airheads.app through Cloudflare Email Sending, from lite@airheads.app. Before deleting anything, email the address given to check the request came from its owner, and reply within one month. If the email cannot be sent, the form asks the visitor to email hello@airheads.app instead, so no request is lost silently.

## The /get link

`/get` sends iPhones to the App Store and Android phones to Google Play. Until the store addresses are filled in at the top of `src/worker.js`, it opens the home page at the plans.

## Launch day

The `launch-day` branch holds everything that changes on launch day, ready and checked:

- `src/worker.js`: `LAUNCHED` is `true` (search engines let in) and the App Store and Google Play addresses are filled in, so `/get` and the QR code open the right store.
- `build.py`: `'launched': True`. The hero buttons on the home page and the CRM for trades page go to `/get`, the line under them links to both stores, the launch-list section and pop-up come off (the thanks page stays for anyone confirming late), and `llms.txt` and the app schema give the store addresses.

On the day, once both store listings are live:

1. Open each store address above in a browser to check it shows the listing.
2. On the `launch-day` branch, run `python3 build.py <launch date>` so the sitemap carries the launch date, and commit.
3. Merge `launch-day` into `main`. Cloudflare publishes it straight away.

## Before launch

- Search engines were let in on 3 December 2026, before launch, so people can find the site and join the launch list.
- The privacy policy and terms of use pages are added once their drafts are approved; then `legal_live` is set to `True` in `build.py`, which adds them to the footer, sitemap and llms.txt.
- Google Analytics and Search Console are connected after launch.

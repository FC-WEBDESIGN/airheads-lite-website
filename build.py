#!/usr/bin/env python3
"""Builds the Airheads Lite website into ./public from the approved designs.

Usage: python3 build.py [date of the change, YYYY-MM-DD]

Writes index.html, help.html, delete-account.html and 404.html, plus the stylesheet and
script with a fingerprint in their names (so browsers fetch a fresh copy after a change),
sitemap.xml, robots.txt and llms.txt. The builder stops with an error if a link points at a
page that does not exist, if an image is missing, or if a heading ends in a full stop.
"""
import datetime, hashlib, html, json, os, re, shutil, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, 'content'))
from help_content import HELP, REPLY  # noqa: E402
import privacy_content  # noqa: E402
import terms_content  # noqa: E402
from trade_pages import TRADE_PAGES  # noqa: E402
import blog_content  # noqa: E402

PUB = os.path.join(HERE, 'public')
SITE = 'https://lite.airheads.app'
DATE = sys.argv[1] if len(sys.argv) > 1 else datetime.date.today().isoformat()
YEAR = DATE[:4]
CONFIG = {
    # The privacy policy page. Approved by Adam on 30 November 2026 (content/privacy_content.py).
    'privacy_live': True,
    # The terms of use page. Adam gave the go-ahead on 30 November 2026 (content/terms_content.py).
    'terms_live': True,
    # Turn on once Adam approves the CRM for trades page. Until then it is built to ./preview only.
    'trades_live': True,
    # The "tell me when it launches" sign-up (pop-up, home page section and thanks page).
    # Needs privacy_live (it links to the privacy policy) and the Brevo settings on the Worker.
    # NOTIFY_PREVIEW=1 builds it for a local look without turning it on.
    'notify_live': True,
    # Launch day: the hero links go to the stores, the launch-list sign-up comes off the pages
    # (its thanks page stays for anyone confirming late), and llms.txt and the app schema say it is out.
    # Set LAUNCHED and the store addresses in src/worker.js at the same time.
    'launched': True,
    # The blog at /blog (content/blog/*.md). Adam gave the go-ahead on 23 December 2026.
    'blog_live': True,
}

# Store pages, used once 'launched' is on. They must match src/worker.js.
APP_STORE_URL = 'https://apps.apple.com/gb/app/airheads-lite/id6840659738'
GOOGLE_PLAY_URL = 'https://play.google.com/store/apps/details?id=app.airheads.lite'
AVAILABILITY = (f'On the <a href="{APP_STORE_URL}">App Store</a> and <a href="{GOOGLE_PLAY_URL}">Google Play</a>.'
                if CONFIG['launched'] else 'Coming soon to iPhone and Android.')
GET_HREF = '/get' if CONFIG['launched'] else '#pricing'


def stores(cls=''):
    """Apple's and Google's official badges, unaltered, each linking to the store listing (new tab via new_tab)."""
    return (f'<div class="stores{" " + cls if cls else ""}">'
            f'<a href="{APP_STORE_URL}"><img src="/assets/badge-app-store.svg" alt="Download on the App Store" width="144" height="48"></a>'
            f'<a href="{GOOGLE_PLAY_URL}"><img src="/assets/badge-google-play.svg" alt="Get it on Google Play" width="162" height="48"></a>'
            '</div>')


def hero_cta(fallback_href):
    if CONFIG['launched']:
        return f'<div class="hero-cta">\n{stores()}\n<p class="mist">Free for up to 50 contacts.<br> No card needed.</p>\n</div>'
    return (f'<div class="hero-cta">\n<a class="btn" href="{fallback_href}">Get Airheads Lite</a>\n'
            f'<p class="mist">Free for up to 50 contacts.<br> {AVAILABILITY}</p>\n</div>')
if os.environ.get('NOTIFY_PREVIEW') == '1':
    CONFIG['notify_live'] = True
if CONFIG['notify_live'] and not CONFIG['privacy_live']:
    sys.exit('notify_live needs privacy_live: the sign-up links to the privacy policy.')

# The words people agree to. Change NOTIFY_CONSENT_VERSION whenever NOTIFY_CONSENT changes.
NOTIFY_CONSENT = 'Yes, email me when Airheads Lite launches, and with occasional news about it. I can unsubscribe at any time.'
NOTIFY_CONSENT_VERSION = '2026-11-30'


def notify_form(key):
    """The launch-list form. key keeps ids unique when the page has the section and the pop-up."""
    return f'''<form class="notify-form" data-source="{key}" novalidate>
<label for="{key}-email">Email address</label>
<input id="{key}-email" name="email" class="field" type="email" autocomplete="email" required>
<div class="hp" aria-hidden="true"><label for="{key}-website">Leave this empty</label><input id="{key}-website" name="website" type="text" tabindex="-1" autocomplete="off"></div>
<label class="consent" for="{key}-consent"><input id="{key}-consent" name="consent" type="checkbox" required><span>{NOTIFY_CONSENT}</span></label>
<button class="btn" type="submit">Tell me when it launches</button>
<p class="status" role="status" aria-live="polite"></p>
<p class="small mist">We send one email first to check it is you. Read how we look after your email in our <a href="/privacy-policy#launch-list">privacy policy</a>.</p>
</form>'''


def notify_section():
    if not CONFIG['notify_live'] or CONFIG['launched']:
        return ''
    return f'''<section id="notify" class="notify dark" aria-labelledby="notify-h">
<div class="wrap notify-grid">
<div><h2 id="notify-h" class="h2">Be first to know when Airheads Lite launches</h2>
<p class="mist">Leave your email and we will tell you the day it arrives on the App Store and Google Play.</p></div>
{notify_form('notify')}
</div>
</section>
'''


def notify_popup():
    if not CONFIG['notify_live'] or CONFIG['launched']:
        return ''
    return f'''<div class="pop dark" id="pop" role="dialog" aria-modal="false" aria-labelledby="pop-h" hidden>
<button class="pop-x" type="button" aria-label="Close">&times;</button>
<h2 id="pop-h">Airheads Lite is coming soon</h2>
<p class="mist">Get an email the day it launches on iPhone and Android.</p>
{notify_form('pop')}
</div>'''


# ---------------------------------------------------------------- shared pieces
TICK_SVG = ('<svg aria-hidden="true" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="#0C1926" '
            'stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round"><polyline points="20 6 9 17 4 12"></polyline></svg>')
TICK = f'<span class="tick" aria-hidden="true">{TICK_SVG}</span>'
LOGO_W = '/assets/airheads-logo-white.svg'
HELM_W = '/assets/airheads-helmet-white.svg'
HELM_N = '/assets/airheads-helmet.svg'
EMAIL = '<a href="mailto:hello@airheads.app">hello@airheads.app</a>'


def ticklist(items, cls='ticklist'):
    return f'<ul class="{cls}">' + ''.join(f'<li>{TICK}<span>{t}</span></li>' for t in items) + '</ul>'


def plain(s):
    """Text without tags or entities, for schema and descriptions."""
    s = re.sub(r'<[^>]+>', '', s)
    return html.unescape(s).replace(' ', ' ').strip()


def slug(s):
    return re.sub(r'[^a-z0-9]+', '-', plain(s).lower().replace('’', '')).strip('-')


def fingerprint(src, name, ext):
    data = open(os.path.join(HERE, 'src', src), 'rb').read()
    h = hashlib.sha256(data).hexdigest()[:10]
    for f in os.listdir(os.path.join(PUB, 'assets')):
        if re.fullmatch(rf'{name}\.[0-9a-f]{{10}}\.{ext}', f):
            os.remove(os.path.join(PUB, 'assets', f))
    out = f'/assets/{name}.{h}.{ext}'
    open(PUB + out, 'wb').write(data)
    return out


def wordmark():
    return (f'<a class="mark" href="/" aria-label="Airheads Lite home"><img src="{LOGO_W}" alt="" width="124" height="28">'
            '<span>Lite</span></a>')


def nav(prefix=''):
    links = [('day', 'How it works'), ('scout', 'Scout'), ('pricing', 'Pricing'), ('questions', 'Questions')]
    items = ''.join(f'<li><a href="{prefix}#{k}">{t}</a></li>' for k, t in links)
    return f'''<nav class="nav" aria-label="Main">
{wordmark()}
<span class="grow"></span>
<button class="menu" type="button" aria-expanded="false" aria-controls="navlinks">Menu</button>
<ul class="navlinks" id="navlinks">{items}</ul>
</nav>'''


def bar(prefix=''):
    # The header bar stays fixed at the top of the screen. It is see-through over the hero
    # and turns solid navy, and a little slimmer, once the page scrolls (see site.js).
    return f'<div class="bar" id="bar"><div class="wrap">{nav(prefix)}</div></div>'


ADDRESS = ('Airheads Lite is run by Full Circle Website Design Ltd, 13 Clover Way, Kempston, Bedford MK42 7FZ. '
           'Registered in England and Wales, company number 15867511.')


# Airheads social accounts, also listed in ORG sameAs
SOCIAL_ICONS = '<a href="https://www.youtube.com/@airheadsapp" aria-label="Airheads on YouTube"><svg width="22" height="22" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true" focusable="false"><path d="M21.6 7.2a2.5 2.5 0 0 0-1.8-1.8C18.2 5 12 5 12 5s-6.2 0-7.8.4a2.5 2.5 0 0 0-1.8 1.8C2 8.8 2 12 2 12s0 3.2.4 4.8a2.5 2.5 0 0 0 1.8 1.8C5.8 19 12 19 12 19s6.2 0 7.8-.4a2.5 2.5 0 0 0 1.8-1.8c.4-1.6.4-4.8.4-4.8s0-3.2-.4-4.8ZM10 15V9l5.2 3L10 15Z"/></svg></a><a href="https://www.facebook.com/airheadsapp" aria-label="Airheads on Facebook"><svg width="22" height="22" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true" focusable="false"><path d="M13.5 21v-7.6h2.6l.4-3h-3V8.5c0-.9.3-1.5 1.5-1.5h1.6V4.3c-.3 0-1.2-.1-2.3-.1-2.3 0-3.9 1.4-3.9 4v2.2H7.8v3h2.6V21h3.1Z"/></svg></a><a href="https://www.instagram.com/airheadsapp" aria-label="Airheads on Instagram"><svg width="22" height="22" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true" focusable="false"><path d="M12 7.3a4.7 4.7 0 1 0 0 9.4 4.7 4.7 0 0 0 0-9.4Zm0 7.7a3 3 0 1 1 0-6 3 3 0 0 1 0 6Zm4.9-8.9a1.1 1.1 0 1 0 0 2.2 1.1 1.1 0 0 0 0-2.2ZM12 3.8c2.7 0 3 0 4 .1 2.7.1 4 1.4 4.1 4.1.1 1 .1 1.3.1 4s0 3-.1 4c-.1 2.7-1.4 4-4.1 4.1-1 .1-1.3.1-4 .1s-3 0-4-.1c-2.7-.1-4-1.4-4.1-4.1-.1-1-.1-1.3-.1-4s0-3 .1-4C4 5.3 5.3 4 8 3.9c1-.1 1.3-.1 4-.1ZM12 2c-2.7 0-3.1 0-4.1.1C4.2 2.2 2.2 4.2 2.1 7.9 2 8.9 2 9.3 2 12s0 3.1.1 4.1c.1 3.7 2.1 5.7 5.8 5.8 1 .1 1.4.1 4.1.1s3.1 0 4.1-.1c3.7-.1 5.7-2.1 5.8-5.8.1-1 .1-1.4.1-4.1s0-3.1-.1-4.1c-.1-3.7-2.1-5.7-5.8-5.8C15.1 2 14.7 2 12 2Z"/></svg></a><a href="https://www.linkedin.com/company/airheadsapp" aria-label="Airheads on LinkedIn"><svg width="22" height="22" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true" focusable="false"><path d="M20.45 20.45h-3.56v-5.57c0-1.33-.02-3.04-1.85-3.04-1.85 0-2.14 1.45-2.14 2.94v5.67H9.35V9h3.41v1.56h.05c.48-.9 1.64-1.85 3.37-1.85 3.6 0 4.27 2.37 4.27 5.46v6.28ZM5.34 7.43a2.06 2.06 0 1 1 0-4.13 2.06 2.06 0 0 1 0 4.13ZM7.12 20.45H3.56V9h3.56v11.45ZM22.22 0H1.77C.79 0 0 .77 0 1.73v20.54C0 23.23.79 24 1.77 24h20.45c.98 0 1.78-.77 1.78-1.73V1.73C24 .77 23.2 0 22.22 0Z"/></svg></a>'


def footer():
    links = []
    if CONFIG['privacy_live']:
        links += [('/privacy-policy', 'Privacy policy')]
    if CONFIG['terms_live']:
        links += [('/terms', 'Terms of use')]
    if CONFIG['trades_live']:
        links += [('/crm-for-trades', 'CRM for trades')]
    if CONFIG['blog_live']:
        links += [('/blog', 'Blog')]
    links += [('/help', 'Help centre'), ('/delete-account', 'Delete your account'), ('mailto:hello@airheads.app', 'hello@airheads.app'),
              ('https://launch.airheads.app/', 'Airheads Launch: start a business')]
    li = ''.join(f'<li><a href="{h}">{t}</a></li>' for h, t in links)
    return f'''<footer class="dark">
<div class="wrap foot-top">
<div>{wordmark()}
<p class="mist">{ADDRESS}</p>
<div class="social" role="group" aria-label="Airheads on social media">{SOCIAL_ICONS}</div>
{stores('small') if CONFIG['launched'] else ''}</div>
<ul class="foot-links">{li}</ul>
<p class="foot-addr mist">{ADDRESS}</p>
</div>
<div class="wrap"><div class="foot-base-in foot-base mist">
<p>&copy; {YEAR} Full Circle Website Design Ltd</p>
<p><a href="https://www.fullcirclewebsitedesign.co.uk/">Website built by FCWD</a></p>
</div></div>
</footer>
{notify_popup()}'''


ORG = {
    '@type': 'Organization', '@id': 'https://airheads.app/#organization', 'name': 'Airheads',
    'legalName': 'Full Circle Website Design Ltd', 'url': 'https://airheads.app/',
    'logo': {'@type': 'ImageObject', 'url': 'https://airheads.app/assets/airheads-logo.png', 'width': 900, 'height': 208},
    'image': 'https://airheads.app/assets/airheads-logo.png',
    'slogan': 'Stupidly Smart',
    'description': 'Airheads designs, builds and looks after custom CRM and business management systems, and makes the Airheads Lite and Airheads Launch apps. Airheads is part of Full Circle Website Design Ltd.',
    'email': 'hello@airheads.app', 'telephone': '+447825559642', 'vatID': 'GB473176184',
    'identifier': {'@type': 'PropertyValue', 'propertyID': 'Company number, England and Wales', 'value': '15867511'},
    'address': {'@type': 'PostalAddress', 'streetAddress': '13 Clover Way', 'addressLocality': 'Kempston',
                'addressRegion': 'Bedford', 'postalCode': 'MK42 7FZ', 'addressCountry': 'GB'},
    'founder': {'@id': 'https://airheads.app/about#adam-gold'},
    'parentOrganization': {'@type': 'Organization', '@id': 'https://www.fullcirclewebsitedesign.co.uk/#organization',
                           'name': 'Full Circle Website Design Ltd', 'url': 'https://www.fullcirclewebsitedesign.co.uk/'},
    'sameAs': ['https://www.youtube.com/@airheadsapp', 'https://www.facebook.com/airheadsapp',
               'https://www.instagram.com/airheadsapp', 'https://www.linkedin.com/company/airheadsapp'],
}
WEBSITE = {'@type': 'WebSite', '@id': f'{SITE}/#website', 'name': 'Airheads Lite', 'url': f'{SITE}/',
           'inLanguage': 'en-GB', 'publisher': {'@id': ORG['@id']}}
APP_DESC = ('Airheads Lite is a CRM app for small business owners who run their business from their phone. It keeps '
            'customers, follow-ups, diary and deals in one place, with Scout, an AI assistant, to do the admin.')
APP = {
    '@type': 'MobileApplication', '@id': f'{SITE}/#app', 'name': 'Airheads Lite', 'url': f'{SITE}/',
    'description': APP_DESC, 'operatingSystem': 'iOS, Android', 'applicationCategory': 'BusinessApplication',
    # Software directory listings of the app itself, live since 22 December 2026
    'sameAs': ['https://www.g2.com/products/airheads-lite/reviews',
               'https://www.capterra.com/p/10321591/Airheads-Lite/',
               'https://www.getapp.com/all-software/a/airheads-lite/',
               'https://www.softwareadvice.com/product/829135-Airheads-Lite/'],
    'image': f'{SITE}/assets/lite-share.png', 'publisher': {'@id': ORG['@id']}, 'inLanguage': 'en-GB',
    'offers': [
        {'@type': 'Offer', 'name': 'Free', 'price': '0', 'priceCurrency': 'GBP',
         'description': 'Up to 50 contacts, 5 open deals and 25 Scout actions a month'},
        {'@type': 'Offer', 'name': 'Pro, monthly', 'price': '9.99', 'priceCurrency': 'GBP',
         'description': 'Up to 10,000 contacts, unlimited open deals and 300 Scout actions a month, billed monthly'},
        {'@type': 'Offer', 'name': 'Pro, yearly', 'price': '79.99', 'priceCurrency': 'GBP',
         'description': 'Everything in Pro, billed yearly'},
    ],
}
if CONFIG['launched']:
    APP['installUrl'] = [APP_STORE_URL, GOOGLE_PLAY_URL]


def faq_schema(url, qa):
    return {'@type': 'FAQPage', '@id': f'{url}#faq', 'mainEntity': [
        {'@type': 'Question', 'name': plain(q), 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in qa]}


def webpage(url, name, desc, crumbs=None, extra=None):
    page = {'@type': 'WebPage', '@id': f'{url}#webpage', 'url': url, 'name': name, 'description': desc,
            'isPartOf': {'@id': WEBSITE['@id']}, 'about': {'@id': APP['@id']}, 'inLanguage': 'en-GB',
            'dateModified': DATE}
    if extra:
        page.update(extra)
    nodes = [page]
    if crumbs:
        page['breadcrumb'] = {'@id': f'{url}#breadcrumb'}
        nodes.append({'@type': 'BreadcrumbList', '@id': f'{url}#breadcrumb', 'itemListElement': [
            {'@type': 'ListItem', 'position': i + 1, 'name': n, 'item': u} for i, (n, u) in enumerate(crumbs)]})
    return nodes


def new_tab(markup):
    """Any link that leaves lite.airheads.app opens in a new tab, so the visitor never loses this site."""
    def fix(m):
        tag, href = m.group(0), m.group(2)
        if href.startswith(SITE) or ' target=' in tag:
            return tag
        return f'<a{m.group(1)}href="{href}" target="_blank" rel="noopener"{m.group(3)}>'
    return re.sub(r'<a\b([^>]*?)\bhref="(https?://[^"]+)"([^>]*)>', fix, markup)


def document(path, title, desc, body, schema=None, noindex=False, css='', js=''):
    url = SITE + path
    tags = [f'<title>{html.escape(title)}</title>',
            f'<meta name="description" content="{html.escape(desc)}">']
    if noindex:
        tags.append('<meta name="robots" content="noindex">')
    else:
        tags += [f'<link rel="canonical" href="{url}">',
                 '<meta property="og:type" content="website">',
                 '<meta property="og:site_name" content="Airheads Lite">',
                 '<meta property="og:locale" content="en_GB">',
                 f'<meta property="og:url" content="{url}">',
                 f'<meta property="og:title" content="{html.escape(title)}">',
                 f'<meta property="og:description" content="{html.escape(desc)}">',
                 f'<meta property="og:image" content="{SITE}/assets/lite-share.png">',
                 '<meta property="og:image:width" content="1200">',
                 '<meta property="og:image:height" content="630">',
                 '<meta property="og:image:alt" content="Airheads Lite, the CRM app for small businesses run from a phone">',
                 '<meta name="twitter:card" content="summary_large_image">']
    if schema:
        tags.append('<script type="application/ld+json">' +
                    json.dumps({'@context': 'https://schema.org', '@graph': schema}, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/') +
                    '</script>')
    head = '\n'.join(tags)
    return f'''<!doctype html>
<html lang="en-GB" class="no-js">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
{head}
<meta name="theme-color" content="#0C1926">
<link rel="icon" href="/assets/airheads-helmet.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="/assets/apple-touch-icon.png">
<link rel="preload" href="/fonts/urbanist.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/fonts/archivo.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{css}">
<script src="{js}" defer></script>
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
{new_tab(body)}
</body>
</html>
'''


# ---------------------------------------------------------------- home page
def fu(name, when, what, late=False):
    return (f'<div class="fu"><div class="fu-top"><span class="fu-box"></span><span class="fu-name">{name}</span>'
            f'<span class="fu-when{" late" if late else ""}">{when}</span></div><p class="fu-what">{what}</p>'
            '<div class="fu-btns"><span>Call</span><span>WhatsApp</span></div></div>')


PHONE = f'''<div class="phone" aria-hidden="true"><div class="screen">
<p class="t">Today</p>
<p class="date">Monday 30 November</p>
<p class="sub">Overdue</p>
{fu("Priya Shah", "Was due Friday", "Chase the quote", True)}
<p class="sub">Follow-ups today</p>
{fu("Dave Marsh", "14:00", "Call about the kitchen rewire")}
<div class="scoutbar"><img class="breathe" src="{HELM_W}" alt="" width="30" height="28"><div><p class="n">Tell Scout</p><p class="l">24 actions left this month</p></div><span class="go"></span></div>
</div></div>'''

DAY = [
    ('7:45', 'Over breakfast', 'Today shows who to chase first, overdue at the top. Call, text or WhatsApp in one tap.'),
    ('10:30', 'Straight after a call', '&ldquo;How did it go with Dave?&rdquo; Say it like you would to a colleague. Scout gets the note, the follow-up and the deal update ready.'),
    ('13:15', 'In a basement with no signal', 'Add a contact, tick off a follow-up, book a visit. Lite saves it on the phone and catches up when you are back online.'),
    ('18:00', 'Before you clock off', 'Tomorrow&rsquo;s diary and follow-ups are already there, with reminders set for when you need them.'),
]
FEAT = [
    ('Contacts', 'Pick people straight from your phone&rsquo;s address book, or add them by hand. Customers, leads and suppliers, each with their own timeline.'),
    ('Follow-ups', 'Every job gets a next step and a reminder, so nobody is left waiting for a call back.'),
    ('Diary', 'A week view of the day laid out, and a month view to see what is coming. Visits and surveys linked to the customer.'),
    ('Deals', 'From enquiry to quote to won. See what every job is worth and where it stands.'),
    ('One-tap contact', 'Call, text, email or WhatsApp from the contact, with your own phone apps.'),
    ('Your data, your way', 'Export everything to spreadsheets at any time. Delete your account from the app whenever you like.'),
]
HOME_FAQ = [
    ('What is Airheads Lite?', 'Airheads Lite is a CRM app for small business owners who run their business from their phone. It keeps your customers, follow-ups, diary and deals in one place, with Scout to do the admin for you.'),
    ('Is Airheads Lite free?', 'Yes. The free plan holds up to 50 contacts, 5 open deals and 25 Scout actions a month, with no card needed. Pro is from £6.67 a month, billed yearly at £79.99, or £9.99 if you pay monthly.'),
    ('Does it work without a signal?', 'Yes. Lite keeps a copy on your phone, so you can add and change things with no signal. Your changes are sent when you are back online.'),
    ('What happens to what I say to Scout?', 'Scout is only used if you agree to it. What you say or type is sent to our AI provider, Anthropic, to get your changes ready, and nothing is saved until you check it. You can turn Scout off in Settings at any time.'),
    ('Can I get my data out?', 'Yes. Export everything from Settings as spreadsheets you can open in Excel, Numbers or Google Sheets.'),
]


def plan(name, price, per, rows, pro):
    return (f'<div class="plan{" pro" if pro else ""}"><h3>{name}</h3><p class="price">{price}</p><p class="per">{per}</p>'
            + ticklist(rows) + '</div>')


def home(css, js):
    cells = ''.join(f'<span style="animation-delay:{d}s"></span>' for d in DELAYS)
    on = ' class="on"'
    day = ''.join(f'<li{on if i == 1 else ""}><p class="time">{t}</p><h3>{h}</h3><p>{b}</p></li>'
                  for i, (t, h, b) in enumerate(DAY))
    feat = ''.join(f'<li><h3>{a}</h3><p>{b}</p></li>' for a, b in FEAT)
    faq = ''.join(f'<details{" open" if i == 0 else ""}><summary>{q}</summary><p>{a}</p></details>'
                  for i, (q, a) in enumerate(HOME_FAQ))
    body = f'''{bar()}
<header class="hero dark">
<div class="ticks" aria-hidden="true">{cells}</div>
<div class="wrap">
<div class="hero-grid">
<div class="hero-copy" id="main">
<h1 class="d">The CRM app for small businesses run from a phone</h1>
<p class="lead mist">Customers, follow-ups, diary and deals in one place, with Scout to do the admin when you are on the move.<span class="wide"> Built for people who are out on jobs, not sat at a desk.</span></p>
{hero_cta('#pricing')}
</div>
<div class="phone-slot">{PHONE}</div>
</div>
</div>
</header>

<main>
<section id="day" class="wrap day" aria-labelledby="day-h">
<h2 id="day-h" class="h2">Made for the day you actually have</h2>
<p class="intro muted">Lite fits round the van, the site and the school run. Here is where it earns its keep.</p>
<div class="day-line"><ol>{day}</ol></div>
</section>

<section id="scout" class="dark" aria-labelledby="scout-h">
<div class="wrap scout-grid">
<div class="scout-copy">
<div class="scout-head"><img class="breathe" src="{HELM_W}" alt="Scout" width="68" height="64"><h2 id="scout-h" class="h2">Say it once and Scout does the admin</h2></div>
<p class="mist">Tap and talk, the way you would to a colleague. Scout turns it into notes, follow-ups, diary entries and deal updates, then shows you everything before it is saved.</p>
{ticklist(["Nothing is saved until you check it", "Scout never sends a message or deletes anything", "Only switched on when you agree, and off whenever you like"])}
<p class="scout-note mist">25 Scout actions a month on the free plan, 300 on Pro.</p>
</div>
<div class="scout-show">
<figure class="said"><figcaption class="who mist">You, after a call</figcaption>
<blockquote class="bubble" style="margin:6px 0 0">&ldquo;Dave&rsquo;s happy with the price. Wants the quote by Friday, and I&rsquo;ll ring him Thursday morning.&rdquo;</blockquote></figure>
<div class="check">
<div class="check-head"><img src="{HELM_N}" alt="" width="28" height="26"><p>Check and save</p></div>
<ul>
<li>{TICK}<span><b>Add a note to Dave Marsh</b><br><span class="muted">Happy with the price, wants the quote by Friday</span></span></li>
<li>{TICK}<span><b>Set a follow-up</b><br><span class="muted">Call Dave, Thu 3 Dec at 9:00</span></span></li>
<li>{TICK}<span><b>Move the deal</b><br><span class="muted">Kitchen rewire: Enquiry to Quote requested</span></span></li>
</ul>
</div>
</div>
</div>
</section>

<section class="wrap feat" aria-labelledby="feat-h">
<div class="side"><h2 id="feat-h" class="h2">Everything a small business needs, nothing it doesn&rsquo;t</h2>
<p class="muted">No training, no set-up day, no desk. If you can use WhatsApp, you can use Lite.</p></div>
<ul class="rows">{feat}</ul>
</section>

<section id="pricing" class="pricing" aria-labelledby="price-h">
<div class="wrap price-grid">
<div><h2 id="price-h" class="h2">Start free, go Pro when you grow</h2>
<p class="muted">No card needed for the free plan. Pro is billed through the App Store or Google Play, and you can cancel there at any time.</p>
{stores() if CONFIG['launched'] else ''}</div>
<div class="plans">
{plan("Free", "£0", "For getting started", ["Up to 50 contacts", "5 open deals", "25 Scout actions a month", "Follow-ups, diary and reminders"], False)}
{plan("Pro", "From £6.67", "a month, billed yearly at £79.99. Or pay monthly at £9.99.", ["7-day free trial", "Up to 10,000 contacts", "As many open deals as you need", "300 Scout actions a month", "Everything in Free"], True)}
</div>
</div>
</section>

{notify_section()}<section class="wrap data" aria-labelledby="data-h">
<h2 id="data-h" class="h2">Your customers stay yours</h2>
{ticklist(["Your records are stored in the UK, in London.", "We never sell your data or your customers&rsquo; details.", "Export everything as spreadsheets whenever you want.", "Delete your account from the app at any time."], "ticklist top")}
</section>

<section id="questions" class="wrap faq" aria-labelledby="faq-h">
<h2 id="faq-h" class="h2">Questions</h2>
<div class="qs">{faq}</div>
<p class="more">More answers in the <a href="/help">Airheads Lite help centre</a>.</p>
</section>
</main>
{footer()}'''
    title = 'Simple AI CRM App for Small Businesses | Airheads Lite'
    desc = ('Airheads Lite is the CRM app for small businesses run from a phone: customers, follow-ups, diary and '
            'deals in one place, with Scout to do the admin. Free plan.')
    url = SITE + '/'
    schema = [ORG, WEBSITE, APP] + webpage(url, title, desc, extra={'mainEntity': {'@id': APP['@id']}}) + [faq_schema(url, HOME_FAQ)]
    return document('/', title, desc, body, schema, css=css, js=js)


# Fixed pseudo-random start times for the hero's ticking boxes, so rebuilds do not change the page.
DELAYS = [round((i * 4.37 + (i * i) % 7 * 0.61) % 9, 1) for i in range(84)]


def small_header():
    return f'{bar("/")}\n<header class="dark head-space"></header>'


# ---------------------------------------------------------------- help centre
def help_page(css, js):
    ids = set()
    secs, topics, toc, qa_all = '', '', '', []
    for k, t, qs in HELP:
        items = ''
        for q, paras in qs:
            qid = slug(q)
            assert qid not in ids, qid
            ids.add(qid)
            body = ''.join(f'<p>{p}</p>' for p in paras)
            items += f'<details id="{qid}"><summary>{q}</summary><div class="answer">{body}</div></details>'
            qa_all.append((q, ' '.join(plain(p) for p in paras)))
        secs += f'<section class="help-sec" id="{k}" aria-labelledby="{k}-h"><h2 id="{k}-h">{t}</h2><div class="help-qs">{items}</div></section>'
        topics += f'<li><a href="#{k}"><span class="d">{t}</span><span class="c">{len(qs)} answers</span></a></li>'
        toc += f'<li><a href="#{k}">{t}</a></li>'
    body = f'''{small_header()}
<main id="main">
<div class="help-top">
<div class="wrap help-top-grid">
<div>
<h1 class="d">Airheads Lite help centre</h1>
<p class="stand muted">Clear answers about every part of the app. Cannot find what you need? Email <a href="mailto:hello@airheads.app">hello@airheads.app</a>. {REPLY}</p>
<form class="search" role="search">
<label for="help-q">Search the help centre</label>
<input id="help-q" class="field" type="search" autocomplete="off" placeholder="For example: reminders, export, cancel Pro">
</form>
</div>
<nav aria-label="Help topics"><ul class="topics">{topics}</ul></nav>
</div>
</div>
<div class="wrap side-layout">
<nav class="toc" aria-label="Topics on this page"><p>Topics</p><ul>{toc}</ul></nav>
<div>
<p class="found" id="found" role="status" aria-live="polite"></p>
{secs}
</div>
</div>
<section class="dark" aria-labelledby="still-h">
<div class="wrap still-grid">
<div class="still-head"><img class="breathe" src="{HELM_W}" alt="" width="64" height="60"><h2 id="still-h" class="d">Still need help?</h2></div>
<div>
<p>Email <a href="mailto:hello@airheads.app">hello@airheads.app</a> and we will reply within 2 working days (Monday to Friday, not counting UK bank holidays).</p>
<p class="mist">Got an idea for Lite? Tap the settings cog on Today and choose <b style="color:#FFFFFF">Suggest a feature</b>. We read every one.</p>
</div>
</div>
</section>
</main>
{footer()}'''
    title = 'Airheads Lite Help Centre: Answers About the CRM App'
    desc = (f'Clear answers about every part of the Airheads Lite CRM app: contacts, follow-ups, diary, deals, Scout, '
            f'your data and billing. Search {len(qa_all)} answers or email us.')
    url = SITE + '/help'
    schema = [ORG, WEBSITE, APP] + webpage(url, title, desc, [('Airheads Lite', SITE + '/'), ('Help centre', url)]) + [faq_schema(url, qa_all)]
    return document('/help', title, desc, body, schema, css=css, js=js), len(qa_all)


# ---------------------------------------------------------------- delete your account
def delete_page(css, js):
    def step(n, words):
        return f'<li><span class="num" aria-hidden="true">{n}</span><span>{words}</span></li>'
    body = f'''{small_header()}
<main id="main" class="wrap page">
<h1 class="d">Delete your Airheads Lite account</h1>
<p class="stand muted">You can delete your account at any time. The quickest way is in the app. If you cannot get into the app, send us a request here instead.</p>

<div class="two" style="margin-top:56px">
<section class="panel" aria-labelledby="app-h">
<h2 id="app-h">In the app</h2>
<ol class="steps">
{step(1, 'Open Airheads Lite and tap the settings cog on Today.')}
{step(2, 'Choose <b>Export everything</b> first if you want a copy of your data.')}
{step(3, 'Choose <b>Delete account</b> and confirm. This cannot be undone.')}
</ol>
</section>
<section class="panel dark" aria-labelledby="form-h">
<h2 id="form-h">Can&rsquo;t get into the app?</h2>
<p class="mist" style="margin-top:12px">Give the email address you signed up with. We will email it to check the request came from you before anything is deleted.</p>
<form id="delete-form" style="margin-top:22px" novalidate>
<label for="del-email">Email address</label>
<input id="del-email" name="email" class="field" type="email" autocomplete="email" required>
<div class="hp" aria-hidden="true"><label for="del-website">Leave this empty</label><input id="del-website" name="website" type="text" tabindex="-1" autocomplete="off"></div>
<button class="btn" type="submit" style="margin-top:20px;height:56px;padding:0 28px;font-size:19px">Send request</button>
<p class="status" id="delete-status" role="status" aria-live="polite"></p>
</form>
<p class="mist" style="margin-top:18px;font-size:15px">We reply within one month, and usually much sooner. Or email <a href="mailto:hello@airheads.app">hello@airheads.app</a> from that address.</p>
</section>
</div>

<div class="two" style="margin-top:72px">
<section aria-labelledby="gone-h">
<h2 id="gone-h" class="h3">What is deleted</h2>
<div style="margin-top:18px">{ticklist(["Your account, contacts, follow-ups, deals, diary and notes", "Your Scout settings, marketing choices and any feature suggestions", "Removed from our live database straight away, and from our backups within 7 days"], "ticklist top")}</div>
</section>
<section aria-labelledby="kept-h">
<h2 id="kept-h" class="h3">What we keep</h2>
<p style="margin-top:18px">Only a scrambled (hashed) form of your email address, on a do-not-contact list, so we never send you marketing by mistake. Your address cannot be read back from it.</p>
<p style="margin-top:16px">Deleting your account does not cancel a Pro subscription, because Apple or Google runs the billing. Cancel it in your App Store or Google Play settings first.</p>
</section>
</div>
</main>
{footer()}'''
    title = 'Delete Your Airheads Lite Account and Data'
    desc = ('How to delete your Airheads Lite account and data: in the app, or by request if you cannot sign in. '
            'What is deleted, what we keep, and how long it takes.')
    url = SITE + '/delete-account'
    schema = [ORG, WEBSITE, APP] + webpage(url, title, desc, [('Airheads Lite', SITE + '/'), ('Delete your account', url)])
    return document('/delete-account', title, desc, body, schema, css=css, js=js)


# ---------------------------------------------------------------- privacy policy and terms of use
def legal_page(P, path, h1, stand, toc_label, title, desc, crumb, css, js):
    secs = ''.join(f'<section id="{k}" aria-labelledby="{k}-h"><h2 id="{k}-h">{t}</h2>{h}</section>' for k, t, h in P.SECTIONS)
    toc = ''.join(f'<li><a href="#{k}">{t}</a></li>' for k, t, _ in P.SECTIONS)
    body = f'''{small_header()}
<main id="main">
<div class="wrap page legal-top">
<h1 class="d">{h1}</h1>
<p class="stand muted">{stand}</p>
</div>
<div class="wrap side-layout legal">
<nav class="toc" aria-label="{toc_label}"><p>On this page</p><ul>{toc}</ul></nav>
<article>{secs}</article>
</div>
</main>
{footer()}'''
    url = SITE + path
    extra = {'datePublished': P.EFFECTIVE_ISO, 'dateModified': getattr(P, 'UPDATED_ISO', P.EFFECTIVE_ISO), 'publisher': {'@id': ORG['@id']}}
    schema = [ORG, WEBSITE, APP] + webpage(url, title, desc, [('Airheads Lite', SITE + '/'), (crumb, url)], extra)
    return document(path, title, desc, body, schema, css=css, js=js)


def privacy_page(css, js):
    return legal_page(
        privacy_content, '/privacy-policy', 'Airheads Lite privacy policy',
        f'How we look after your information when you use the Airheads Lite app and this website. In effect from {privacy_content.EFFECTIVE}.',
        'Sections of this policy', 'Privacy Policy | Airheads Lite CRM App',
        'How Airheads Lite looks after your information: what the CRM app collects, how Scout uses AI, '
        'who we share data with, where it is stored in the UK, and your rights.', 'Privacy policy', css, js)


def terms_page(css, js):
    return legal_page(
        terms_content, '/terms', 'Airheads Lite terms of use',
        f'The agreement between you and us when you use the Airheads Lite app. Published on {terms_content.EFFECTIVE}.',
        'Sections of these terms', 'Terms of Use | Airheads Lite CRM App',
        'The terms of use for the Airheads Lite CRM app: plans and limits, Pro subscriptions, Scout, your content, '
        'our data processing agreement with you, and your rights.', 'Terms of use', css, js)


# ---------------------------------------------------------------- CRM for trades
TRADE_FIXES = [
    ('Quotes go cold', 'You price a job, send it, then the week takes over and nobody chases it.',
     'Every quote gets a follow-up date, and Today puts the overdue ones at the top.'),
    ('Notes on the back of your hand', 'Writing up a visit with cold or dirty hands, standing in a driveway, does not happen.',
     'Tap and talk. Scout writes the note, books the next visit and moves the job on.'),
    ('No signal on site', 'Lofts, basements and new builds are where apps give up.',
     'Lite keeps a copy on your phone and catches up when you are back online.'),
    ('Customers in five places', 'Some in WhatsApp, some in texts, some in a notebook in the van.',
     'One timeline per customer, with call, text, email and WhatsApp a tap away.'),
]
TRADES = [
    ('Plumbers and heating engineers', '&ldquo;Boiler service for Mrs Ahmed again next March&rdquo;', 'A follow-up for next March, with a reminder'),
    ('Electricians', '&ldquo;Tom wants the rewire quote by Friday&rdquo;', 'A deal at Quote requested, and a follow-up for Thursday'),
    ('Builders and roofers', '&ldquo;Survey at the Coles&rsquo; on Tuesday at 10&rdquo;', 'A diary visit linked to Sarah Cole'),
    ('Decorators', '&ldquo;Priya liked the samples, chase her Monday&rdquo;', 'A note on Priya&rsquo;s timeline and a follow-up'),
    ('Landscapers and gardeners', '&ldquo;New lead, Gary Pike, patio and fencing&rdquo;', 'A new contact with a deal at Enquiry'),
    ('Cleaners', '&ldquo;Ruth wants a fortnightly clean from the 8th&rdquo;', 'A note, and a diary visit for the 8th'),
    ('Locksmiths', '&ldquo;Fitted new locks for Helen, all paid&rdquo;', 'The job moved to Won, with a note'),
    ('Joiners and kitchen fitters', '&ldquo;Kitchen at Dave&rsquo;s is worth about four grand&rdquo;', 'The deal updated to &pound;4,000'),
]
TRADE_FAQ = [
    ('Is Airheads Lite a job management app?',
     'Lite is a CRM: it keeps your customers, follow-ups, diary and deals in one place, so nobody waiting on a quote or a call back is forgotten. It does not write quotes or invoices at the moment, so for now keep using your quoting or invoicing app alongside it. We keep adding to Lite based on what people ask for, so if there is something you need, tap Suggest a feature in the app.'),
    ('Does it work with WhatsApp?',
     'Yes. Tap WhatsApp on a contact or follow-up and Lite opens a chat with that customer in your own WhatsApp. Scout can also write a message for you to check and send yourself. Lite never sends anything on its own.'),
    ('Does it work without a signal?',
     'Yes. Lite keeps a copy of your records on your phone, so you can add, change and tick things off with no signal. Your changes are sent when you are back online. Scout needs a connection, because it works on our server.'),
    ('How much does it cost?',
     'The free plan holds up to 50 contacts, 5 open deals and 25 Scout actions a month, with no card needed. Pro is from &pound;6.67 a month, billed yearly at &pound;79.99, or &pound;9.99 if you pay monthly. It holds up to 10,000 contacts and gives you 300 Scout actions a month.'),
]


def trade_page(t, css, js):
    """One page per trade (content/trade_pages.py), in the same layout as the CRM for trades page."""
    cells = ''.join(f'<span style="animation-delay:{d}s"></span>' for d in DELAYS)
    day, late, today = t['phone']
    phone = f"""<div class="phone" aria-hidden="true"><div class="screen">
<p class="t">Today</p>
<p class="date">{day}</p>
<p class="sub">Overdue</p>
{fu(*late, True)}
<p class="sub">Follow-ups today</p>
{fu(*today)}
<div class="scoutbar"><img class="breathe" src="{HELM_W}" alt="" width="30" height="28"><div><p class="n">Tell Scout</p><p class="l">22 actions left this month</p></div><span class="go"></span></div>
</div></div>"""
    fixes = ''.join(f'<li><h3>{a}</h3><p class="was">{b}</p><p class="now">{TICK}<span>{c}</span></p></li>' for a, b, c in t['fixes'])
    examples = ''.join(f'<li><h3>{d}</h3><p class="spoken">{b}</p><p class="becomes">{c}</p></li>' for d, (b, c) in zip(['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday'], t['examples']))
    faq = ''.join(f'<details{" open" if i == 0 else ""}><summary>{q}</summary><p>{a}</p></details>' for i, (q, a) in enumerate(t['faq']))
    others = ' &middot; '.join(f'<a href="{o["path"]}">{o["crumb"][0].upper() + o["crumb"][1:]}</a>' for o in TRADE_PAGES if o is not t)
    body = f"""{bar("/")}
<header class="hero dark">
<div class="ticks" aria-hidden="true">{cells}</div>
<div class="wrap">
<div class="hero-grid">
<div class="hero-copy" id="main">
<h1 class="d">{t['h1']}</h1>
<p class="lead mist">{t['lead']}</p>
{hero_cta('/#pricing')}
</div>
<div class="phone-slot">{phone}</div>
</div>
</div>
</header>

<main>
<section class="wrap fixes" aria-labelledby="fix-h">
<h2 id="fix-h" class="h2">{t['fixes_h']}</h2>
<ul>{fixes}</ul>
</section>

<section class="trade-grid-wrap" aria-labelledby="trades-h">
<div class="wrap">
<h2 id="trades-h" class="h2">Say it like you would to a mate</h2>
<p class="intro muted">You talk and Scout gets the admin ready for you to check. A few examples from a working week.</p>
<ul class="trade-grid">{examples}</ul>
</div>
</section>

<section class="wrap isnt" aria-labelledby="isnt-h">
<div>
<h2 id="isnt-h" class="h2">Works alongside the apps you already use</h2>
<p class="intro muted">Lite is built around your customers. Keep the app you use for quotes and invoices, and let Lite make sure the people behind them are never forgotten. We keep adding to Lite based on what people ask for, so tell us what you need with Suggest a feature in the app.</p>
</div>
{ticklist(["Customers, leads and suppliers in one list, picked from your phone", "A follow-up on every job, with reminders", "A diary with week and month views", "Every quote tracked from enquiry to won", "Your records stored in the UK, and exportable any time"], "ticklist top")}
</section>

<section class="wrap faq" aria-labelledby="faq-h">
<h2 id="faq-h" class="h2">{t['faq_h']}</h2>
<div class="qs">{faq}</div>
<p class="more">More answers in the <a href="/help">Airheads Lite help centre</a>, or see the <a href="/#pricing">plans and prices</a>. Other trades: <a href="/crm-for-trades">CRM for trades</a> &middot; {others}.</p>
</section>
</main>
{footer()}"""
    url = SITE + t['path']
    schema = [ORG, WEBSITE, APP] + webpage(url, t['title'], t['desc'], [('Airheads Lite', SITE + '/'), ('CRM for trades', SITE + '/crm-for-trades'), (t['crumb'][0].upper() + t['crumb'][1:], url)]) + \
        [faq_schema(url, [(q, plain(a)) for q, a in t['faq']])]
    return document(t['path'], t['title'], t['desc'], body, schema, css=css, js=js)


def trades_page(css, js):
    cells = ''.join(f'<span style="animation-delay:{d}s"></span>' for d in DELAYS)
    phone = f"""<div class="phone" aria-hidden="true"><div class="screen">
<p class="t">Today</p>
<p class="date">Thursday 3 December</p>
<p class="sub">Overdue</p>
{fu("Tom Reid", "Was due Monday", "Chase the loft conversion quote", True)}
<p class="sub">Follow-ups today</p>
{fu("Sarah Cole", "10:00", "Survey for the bathroom refit")}
<div class="scoutbar"><img class="breathe" src="{HELM_W}" alt="" width="30" height="28"><div><p class="n">Tell Scout</p><p class="l">22 actions left this month</p></div><span class="go"></span></div>
</div></div>"""
    fixes = ''.join(f'<li><h3>{a}</h3><p class="was">{b}</p><p class="now">{TICK}<span>{c}</span></p></li>' for a, b, c in TRADE_FIXES)
    trades = ''.join(f'<li><h3>{a}</h3><p class="spoken">{b}</p><p class="becomes">{c}</p></li>' for a, b, c in TRADES)
    faq = ''.join(f'<details{" open" if i == 0 else ""}><summary>{q}</summary><p>{a}</p></details>' for i, (q, a) in enumerate(TRADE_FAQ))
    body = f"""{bar("/")}
<header class="hero dark">
<div class="ticks" aria-hidden="true">{cells}</div>
<div class="wrap">
<div class="hero-grid">
<div class="hero-copy" id="main">
<h1 class="d">A simple CRM for trades, made for the van, not the office</h1>
<p class="lead mist">Airheads Lite keeps every customer, visit and quote you are waiting on in your pocket. Say what happened after a job and Scout, the built-in AI assistant, does the admin.</p>
{hero_cta('/#pricing')}
</div>
<div class="phone-slot">{phone}</div>
</div>
</div>
</header>

<main>
<section class="wrap fixes" aria-labelledby="fix-h">
<h2 id="fix-h" class="h2">Where trades lose work, and how Lite stops it</h2>
<ul>{fixes}</ul>
</section>

<section class="trade-grid-wrap" aria-labelledby="trades-h">
<div class="wrap">
<h2 id="trades-h" class="h2">Say it like you would to a mate</h2>
<p class="intro muted">Whatever the trade, you talk and Scout gets the admin ready for you to check. A few examples from a working week.</p>
<ul class="trade-grid">{trades}</ul>
</div>
</section>

<section class="wrap isnt" aria-labelledby="isnt-h">
<div>
<h2 id="isnt-h" class="h2">Works alongside the apps you already use</h2>
<p class="intro muted">Lite is built around your customers. For now, keep the app you use for quotes and invoices, and let Lite make sure the people behind them are never forgotten. We keep adding to Lite based on what people ask for, so tell us what you need with Suggest a feature in the app.</p>
</div>
{ticklist(["Customers, leads and suppliers in one list, picked from your phone", "A follow-up on every job, with reminders", "A diary with week and month views", "Every quote tracked from enquiry to won", "Your records stored in the UK, and exportable any time"], "ticklist top")}
</section>

<section class="wrap faq" aria-labelledby="faq-h">
<h2 id="faq-h" class="h2">Questions trades ask</h2>
<div class="qs">{faq}</div>
<p class="more">More answers in the <a href="/help">Airheads Lite help centre</a>, or see the <a href="/#pricing">plans and prices</a>. By trade: {' &middot; '.join(f'<a href="{o["path"]}">{o["crumb"][0].upper() + o["crumb"][1:]}</a>' for o in TRADE_PAGES)}.</p>
</section>
</main>
{footer()}"""
    title = 'CRM for Trades: Simple App for Tradespeople | Airheads Lite'
    desc = ('A simple CRM for trades that runs on your phone: customers, follow-ups, diary and quotes you are '
            'chasing, with an AI assistant to do the admin. Free plan.')
    url = SITE + '/crm-for-trades'
    schema = [ORG, WEBSITE, APP] + webpage(url, title, desc, [('Airheads Lite', SITE + '/'), ('CRM for trades', url)]) + \
        [faq_schema(url, [(q, plain(a)) for q, a in TRADE_FAQ])]
    return document('/crm-for-trades', title, desc, body, schema, css=css, js=js)


def not_found(css, js):
    body = f'''{small_header()}
<main id="main" class="wrap page" style="min-height:50vh">
<h1 class="d">Page not found</h1>
<p class="stand muted">That address is not part of the Airheads Lite website. Try the <a href="/">home page</a> or the <a href="/help">help centre</a>.</p>
</main>
{footer()}'''
    return document('/404', 'Page Not Found | Airheads Lite', 'This page is not part of the Airheads Lite website.', body, noindex=True, css=css, js=js)


def notify_thanks(css, js):
    body = f'''{small_header()}
<main id="main" class="wrap page" style="min-height:50vh">
<h1 class="d">You are on the Airheads Lite launch list</h1>
<p class="stand muted">Thank you for confirming your email. We will tell you the day Airheads Lite arrives on the App Store and Google Play. Every email has an unsubscribe link if you change your mind.</p>
<p class="stand"><a href="/">Back to Airheads Lite</a></p>
</main>
{footer()}'''
    return document('/launch-list-thanks', 'You Are on the Launch List | Airheads Lite',
                    'You have confirmed your email for the Airheads Lite launch list.', body, noindex=True, css=css, js=js)


# ---------------------------------------------------------------- blog
BLOG_TITLE = 'Airheads Lite Blog: Guides for Tradespeople and Small Businesses'
BLOG_DESC = ('Practical, researched guides for tradespeople and small business owners: quotes, follow-ups, '
             'customers and admin, from the team behind the Airheads Lite CRM app.')
AUTHOR_ID = 'https://airheads.app/about#adam-gold'
PERSON = {'@type': 'Person', '@id': AUTHOR_ID, 'name': blog_content.AUTHOR['name'],
          'jobTitle': 'Founder, Full Circle Website Design', 'url': 'https://airheads.app/about',
          'worksFor': {'@id': 'https://www.fullcirclewebsitedesign.co.uk/#organization'},
          'sameAs': [blog_content.AUTHOR['linkedin']],
          'knowsAbout': ['Search engine optimisation', 'AI search visibility', 'CRM for small businesses', 'Website design']}

# Blog icons: drawn in the site's navy and lime, used on template cards, the steps and the blog list
BLOG_ICONS = {
    'email': '<svg viewBox="0 0 64 64" aria-hidden="true" focusable="false"><rect x="6" y="14" width="52" height="38" rx="5" fill="#9CBA3D" stroke="#0C1926" stroke-width="3"/><path d="M8 18l24 19 24-19" fill="none" stroke="#0C1926" stroke-width="3" stroke-linejoin="round"/><path d="M8 50l17-16M56 50L39 34" fill="none" stroke="#0C1926" stroke-width="3"/></svg>',
    'message': '<svg viewBox="0 0 64 64" aria-hidden="true" focusable="false"><path d="M10 12h44a5 5 0 0 1 5 5v24a5 5 0 0 1-5 5H28l-12 10v-10h-6a5 5 0 0 1-5-5V17a5 5 0 0 1 5-5z" fill="#9CBA3D" stroke="#0C1926" stroke-width="3" stroke-linejoin="round"/><circle cx="22" cy="29" r="3.2" fill="#0C1926"/><circle cx="32" cy="29" r="3.2" fill="#0C1926"/><circle cx="42" cy="29" r="3.2" fill="#0C1926"/></svg>',
    'call': '<svg viewBox="0 0 64 64" aria-hidden="true" focusable="false"><path d="M20 8l8 12-5 6c3 7 8 12 15 15l6-5 12 8-4 10c-1 2-3 3-5 3C27 55 9 37 7 17c0-2 1-4 3-5z" fill="#9CBA3D" stroke="#0C1926" stroke-width="3" stroke-linejoin="round"/></svg>',
    'estimate': '<svg viewBox="0 0 64 64" aria-hidden="true" focusable="false"><path d="M14 6h26l12 12v40H14z" fill="#FFFFFF" stroke="#0C1926" stroke-width="3" stroke-linejoin="round"/><path d="M40 6v12h12" fill="#9CBA3D" stroke="#0C1926" stroke-width="3" stroke-linejoin="round"/><path d="M22 28h22M22 36h22M22 44h12" stroke="#0C1926" stroke-width="3" stroke-linecap="round"/><circle cx="44" cy="46" r="9" fill="#9CBA3D" stroke="#0C1926" stroke-width="3"/><path d="M47 42.5c-1-1.4-4.5-1.4-4.6 1.2V50M40.5 46.5h5M40.5 50h7" fill="none" stroke="#0C1926" stroke-width="2.2" stroke-linecap="round"/></svg>',
    'quote': None,
    'crm': '<svg viewBox="0 0 64 64" aria-hidden="true" focusable="false"><rect x="6" y="12" width="52" height="40" rx="5" fill="#FFFFFF" stroke="#0C1926" stroke-width="3"/><circle cx="22" cy="28" r="7" fill="#9CBA3D" stroke="#0C1926" stroke-width="3"/><path d="M11 45c2-6 7-9 11-9s9 3 11 9" fill="#9CBA3D" stroke="#0C1926" stroke-width="3" stroke-linejoin="round"/><path d="M38 26h13M38 34h13M38 42h8" stroke="#0C1926" stroke-width="3" stroke-linecap="round"/></svg>',
    'reviews': '<svg viewBox="0 0 64 64" aria-hidden="true" focusable="false"><path d="M32 6l7.6 15.4 17 2.5-12.3 12 2.9 16.9L32 44.8l-15.2 8 2.9-16.9-12.3-12 17-2.5z" fill="#9CBA3D" stroke="#0C1926" stroke-width="3" stroke-linejoin="round"/></svg>',
    'apps': '<svg viewBox="0 0 64 64" aria-hidden="true" focusable="false"><rect x="16" y="4" width="32" height="56" rx="6" fill="#FFFFFF" stroke="#0C1926" stroke-width="3"/><rect x="22" y="14" width="9" height="9" rx="2" fill="#9CBA3D" stroke="#0C1926" stroke-width="2.5"/><rect x="33" y="14" width="9" height="9" rx="2" fill="#0C1926"/><rect x="22" y="26" width="9" height="9" rx="2" fill="#0C1926"/><rect x="33" y="26" width="9" height="9" rx="2" fill="#9CBA3D" stroke="#0C1926" stroke-width="2.5"/><rect x="22" y="38" width="9" height="9" rx="2" fill="#9CBA3D" stroke="#0C1926" stroke-width="2.5"/><path d="M28 54h8" stroke="#0C1926" stroke-width="3" stroke-linecap="round"/></svg>',
    'compare': '<svg viewBox="0 0 64 64" aria-hidden="true" focusable="false"><path d="M32 8v46M18 54h28" stroke="#0C1926" stroke-width="3" stroke-linecap="round"/><path d="M10 18h44" stroke="#0C1926" stroke-width="3" stroke-linecap="round"/><path d="M4 38l10-20 10 20a10 6 0 0 1-20 0z" fill="#9CBA3D" stroke="#0C1926" stroke-width="3" stroke-linejoin="round"/><path d="M40 38l10-20 10 20a10 6 0 0 1-20 0z" fill="#FFFFFF" stroke="#0C1926" stroke-width="3" stroke-linejoin="round"/></svg>',
}
BLOG_ICONS['quote'] = BLOG_ICONS['estimate']
TEMPLATE_LABEL = {'email': 'Email template', 'message': 'WhatsApp or text template', 'estimate': 'Estimate wording', 'quote': 'Example quote', 'call': 'Phone script'}


def long_date(iso):
    d = datetime.date.fromisoformat(iso[:10])
    return f'{d.day} {d.strftime("%B %Y")}'


def read_time(words):
    return f'{max(1, round(words / 220))} minute read'


def blog_problems(p, toc, faq, paras, parts):
    """The article standard: every article must pass these before it is built."""
    out = []
    kinds = [x[1] for x in parts if x[0] == 'block']
    if kinds.count('tldr') != 1 or parts[0][:2] != ('block', 'tldr'):
        out.append('needs one TL;DR block at the top')
    if kinds.count('cta') != 1:
        out.append('needs one call to action halfway down')
    else:
        h2s = [i for i, x in enumerate(parts) if x[0] == 'html' and x[1].startswith('<h2')]
        cta = next(i for i, x in enumerate(parts) if x[:2] == ('block', 'cta'))
        before = sum(1 for i in h2s if i < cta)
        if not (len(h2s) * 0.3 <= before <= len(h2s) * 0.7):
            out.append('the call to action is not near the middle')
    names = [h for _, h in toc]
    if not any(h.endswith('FAQs') for h in names):
        out.append('needs an FAQ section (## ... FAQs)')
    if 'References' not in names:
        out.append('needs a References section')
    if len(faq) < 3:
        out.append('needs at least 3 FAQs')
    for h in names:
        if h != 'References' and not h.endswith('FAQs') and not h.endswith('?'):
            out.append(f'heading is not a question: {h}')
    for x in paras:
        n = len(x.split())
        if not 140 <= n <= 160:
            out.append(f'paragraph of {n} words (must be 140 to 160): {x[:60]}...')
    if len(p['desc']) > 160:
        out.append('meta description is over 160 characters')
    return out


def blog_post(p, posts, css, js):
    parts, toc, faq, paras = blog_content.render(p['body'])
    problems = blog_problems(p, toc, faq, paras, parts)
    if problems:
        sys.exit(f'Blog post {p["slug"]} does not meet the article standard:\n' + '\n'.join(problems))
    body_html = ''
    for x in parts:
        if x[0] == 'html':
            body_html += x[1]
        elif x[1] == 'tldr':
            items = ''.join(f'<li>{blog_content.inline(ln[2:])}</li>' for ln in x[2].split('\n') if ln.startswith('- '))
            body_html += f'<section class="tldr" aria-labelledby="tldr-h"><h2 id="tldr-h">TL;DR</h2><ul>{items}</ul></section>'
        elif x[1] == 'cta':
            head, text = x[2].split('\n', 1)
            body_html += (f'<aside class="cta dark" aria-label="Airheads Lite app"><img class="breathe" src="{HELM_W}" alt="" width="88" height="82">'
                          f'<div><p class="cta-h d">{blog_content.inline(head.rstrip("."))}</p>'
                          f'<p class="mist">{blog_content.inline(text)} Free for up to 50 contacts, no card needed.</p>{stores()}</div></aside>')
        elif x[1] == 'steps':
            rows = [r.split(' | ') for r in x[2].split('\n') if r.strip()]
            body_html += '<ol class="steps-row">' + ''.join(
                f'<li><p class="when d">{re.sub(r"(\d+)", r"<b>\1</b>", blog_content.inline(w))}</p><p class="what">{blog_content.inline(what)}</p>'
                f'<p class="how"><span class="ico">{BLOG_ICONS[ic]}</span>{blog_content.inline(how)}</p></li>'
                for w, what, ic, how in rows) + '</ol>'
        elif x[1] == 'costing':
            lines = [ln for ln in x[2].split('\n') if ln.strip()]
            cap, rows, note = lines[0], [ln for ln in lines[1:] if ' | ' in ln], [ln for ln in lines[1:] if ' | ' not in ln]
            trs = ''
            for r in rows:
                cls = 'total' if r.startswith('== ') else 'sub' if r.startswith('= ') else ''
                label, detail, amount = [c.strip() for c in r.lstrip('= ').split('|')]
                det = f'<span class="det">{blog_content.inline(detail)}</span>' if detail else ''
                trs += (f'<tr{f" class={chr(34)}{cls}{chr(34)}" if cls else ""}><th scope="row">{blog_content.inline(label)}{det}</th>'
                        f'<td>{blog_content.inline(amount)}</td></tr>')
            body_html += (f'<figure class="costing"><figcaption class="d">{blog_content.inline(cap)}</figcaption>'
                          f'<table><thead><tr><th scope="col">Part of the price</th><th scope="col">Amount</th></tr></thead><tbody>{trs}</tbody></table>'
                          + ''.join(f'<p class="note">{blog_content.inline(n)}</p>' for n in note) + '</figure>')
        elif x[1].startswith('template '):
            kind = x[1].split()[1]
            dl = x[1].split()[2] if len(x[1].split()) > 2 else ''
            tid = f'tpl-{len(re.findall("class=.template ", body_html)) + 1}'
            paras_html = ''.join(f'<p>{blog_content.inline(q.strip())}</p>' for q in re.split(r'\n\s*\n', x[2]) if q.strip())
            body_html += (f'<figure class="template {kind}"><span class="t-ico">{BLOG_ICONS[kind]}</span>'
                          f'<figcaption>{TEMPLATE_LABEL[kind]}</figcaption><div class="t-body" id="{tid}">{paras_html}</div>'
                          f'<div class="t-actions"><button class="copy" type="button" data-copy="{tid}">Copy</button>'
                          + (f'<a class="download" href="{dl}" download>Download the free Word quote template</a>' if dl else '') + '</div></figure>')
    path = f'/blog/{p["slug"]}'
    url = SITE + path
    toc_html = ''.join(f'<li><a href="#{k}">{blog_content.inline(h)}</a></li>' for k, h in toc)
    others = [o for o in posts if o is not p]
    more = ''.join(f'<li><a href="/blog/{o["slug"]}">{blog_content.inline(o["title"])}</a></li>' for o in others)
    a = blog_content.AUTHOR
    dates = f'Published {long_date(p["published"])}' + (f', updated {long_date(p["updated"])}' if p['updated'][:10] != p['published'][:10] else '')
    page = f"""{bar("/")}
{blog_hero(f'<h1 class="d">{blog_content.inline(p.get("h1", p["title"]))}</h1>' +
           f'<p class="lead mist">{blog_content.inline(p["desc"])}</p>' +
           f'<p class="byline mist">By <a href="#author">{a["name"]}</a> &middot; {dates} &middot; {read_time(p["words"])}</p>', p.get('icon'))}
<main id="main">
<div class="wrap side-layout legal blog blog-body">
<nav class="toc" aria-label="Sections of this article"><p>On this page</p><ul>{toc_html}</ul></nav>
<article>
{body_html}
<section class="author" id="author" aria-labelledby="author-h">
<h2 id="author-h">About the author</h2>
<p>{blog_content.inline(a['bio'])}</p>
<p><a href="{a['linkedin']}">Connect with Adam on LinkedIn</a></p>
</section>
{f'<section class="more-posts" aria-labelledby="more-h"><h2 id="more-h">More from the blog</h2><ul>{more}</ul></section>' if more else ''}
</article>
</div>
</main>
{footer()}"""
    title = p['title'] + ' | Airheads Lite'
    if len(title) > 70:
        title = p['title']
    refs = re.findall(r'\]\((https?://[^)]+)\)', p['body'].split('## References')[1]) if '## References' in p['body'] else []
    post = {'@type': 'BlogPosting', '@id': f'{url}#article', 'headline': p['title'], 'description': p['desc'],
            'url': url, 'mainEntityOfPage': {'@id': f'{url}#webpage'}, 'inLanguage': 'en-GB',
            'datePublished': p['published'], 'dateModified': p['updated'], 'wordCount': p['words'],
            'author': {'@id': AUTHOR_ID}, 'publisher': {'@id': ORG['@id']}, 'isPartOf': {'@id': f'{SITE}/blog#blog'},
            'image': f'{SITE}/assets/lite-share.png', 'about': {'@id': APP['@id']}, 'citation': refs}
    schema = [ORG, WEBSITE, APP, PERSON, post] + webpage(url, title, p['desc'], [('Airheads Lite', SITE + '/'), ('Blog', SITE + '/blog'), (p['title'], url)]) + \
        [faq_schema(url, faq)]
    html_out = document(path, title, p['desc'], page, schema, css=css, js=js)
    return html_out.replace('<meta property="og:type" content="website">', '<meta property="og:type" content="article">')


def blog_hero(inner, icon=None):
    """The dark band at the top of the blog pages, with the site's ticking boxes behind it (as on the home page)."""
    cells = ''.join(f'<span style="animation-delay:{d}s"></span>' for d in DELAYS)
    art = f'<div class="hero-ico" aria-hidden="true">{BLOG_ICONS[icon]}</div>' if icon else \
        f'<img class="hero-helm breathe" src="{HELM_W}" alt="" width="150" height="140">'
    return f'<header class="hero blog-hero dark"><div class="ticks" aria-hidden="true">{cells}</div><div class="wrap"><div class="blog-hero-grid"><div>{inner}</div>{art}</div></div></header>'


def blog_index(posts, css, js):
    items = ''.join(f"""<li><a class="post-card" href="/blog/{p['slug']}">
<span class="pc-ico" aria-hidden="true">{BLOG_ICONS.get(p.get('icon'), BLOG_ICONS['message'])}</span>
<h2>{blog_content.inline(p['title'])}</h2>
<p>{blog_content.inline(p['desc'])}</p>
<p class="pc-meta">{long_date(p['published'])} &middot; {read_time(p['words'])}</p>
<span class="pc-go">Read the guide</span></a></li>""" for p in posts)
    page = f"""{bar("/")}
{blog_hero('<h1 class="d">Guides for tradespeople and small businesses</h1><p class="lead mist">Practical, researched guides to quotes, follow-ups, customers and admin, for people who run their business from their phone. Written by the team behind Airheads Lite, with sources for every fact.</p>')}
<main id="main" class="wrap blog-index">
<ul class="posts">{items}</ul>
</main>
{footer()}"""
    url = SITE + '/blog'
    blog = {'@type': 'Blog', '@id': f'{url}#blog', 'name': 'Airheads Lite blog', 'url': url, 'description': BLOG_DESC,
            'inLanguage': 'en-GB', 'publisher': {'@id': ORG['@id']},
            'blogPost': [{'@id': f'{SITE}/blog/{p["slug"]}#article'} for p in posts]}
    schema = [ORG, WEBSITE, APP, blog] + webpage(url, BLOG_TITLE, BLOG_DESC, [('Airheads Lite', SITE + '/'), ('Blog', url)])
    return document('/blog', BLOG_TITLE, BLOG_DESC, page, schema, css=css, js=js)


# ---------------------------------------------------------------- SEO files
def seo_files(pages, n_help, posts=()):
    urls = ''.join(f'<url><loc>{SITE}{p}</loc><lastmod>{DATE}</lastmod></url>\n' for p in pages)
    open(os.path.join(PUB, 'sitemap.xml'), 'w').write(
        f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{urls}</urlset>\n')
    bots = ['GPTBot', 'OAI-SearchBot', 'ChatGPT-User', 'ClaudeBot', 'Claude-SearchBot', 'Claude-User', 'PerplexityBot',
            'Perplexity-User', 'Google-Extended', 'Applebot-Extended', 'Amazonbot', 'CCBot', 'Bingbot']
    open(os.path.join(PUB, 'robots.txt'), 'w').write(
        '# Airheads Lite: every page is open to search engines and AI assistants.\nUser-agent: *\nAllow: /\nDisallow: /api/\n\n'
        '# Named here so the intent is on record: AI crawlers are welcome.\n' + ''.join(f'User-agent: {b}\n' for b in bots) +
        f'Allow: /\nDisallow: /api/\n\nSitemap: {SITE}/sitemap.xml\n')
    topics = '\n'.join(f'- [{t}]({SITE}/help#{k}): {len(qs)} answers' for k, t, qs in HELP)
    trades = (f'- [CRM for trades]({SITE}/crm-for-trades): how Airheads Lite works for plumbers, electricians, builders and other trades\n' +
              ''.join(f'- [{t["title"].split(" | ")[0]}]({SITE}{t["path"]}): ' + t['desc'].split(': ', 1)[1].split(', with')[0] + '\n' for t in TRADE_PAGES)
              if CONFIG['trades_live'] else '')
    legal = ((f'- [Privacy policy]({SITE}/privacy-policy): what Airheads Lite collects, why, who it is shared with and your rights\n' if CONFIG['privacy_live'] else '') +
             (f'- [Terms of use]({SITE}/terms): plans, Pro subscriptions, Scout, your content and our data processing agreement\n' if CONFIG['terms_live'] else ''))
    blog = ((f'\n## Blog\n\n- [Airheads Lite blog]({SITE}/blog): researched guides for tradespeople and small businesses\n' +
             ''.join(f'- [{p["title"]}]({SITE}/blog/{p["slug"]}): {p["desc"]}\n' for p in posts)) if CONFIG['blog_live'] and posts else '')
    STORES_LINE = (f'It is on the App Store ({APP_STORE_URL}) and Google Play ({GOOGLE_PLAY_URL}).'
                   if CONFIG['launched'] else 'It is coming soon to the App Store and Google Play.')
    open(os.path.join(PUB, 'llms.txt'), 'w').write(f'''# Airheads Lite

> {APP_DESC} It is made by Airheads, part of Full Circle Website Design Ltd, registered in England and Wales.

Key facts:

- Airheads Lite is a phone app for iPhone and Android. {STORES_LINE}
- It is built for small business owners who are out on jobs rather than at a desk, such as trades and other service businesses.
- Free plan: up to 50 contacts, 5 open deals and 25 Scout actions a month, with no card needed.
- Pro: from £6.67 a month, billed yearly at £79.99, or £9.99 if you pay monthly. Billed through the App Store or Google Play. Up to 10,000 contacts, unlimited open deals and 300 Scout actions a month.
- Parts of the app: contacts (picked from the phone or added by hand), follow-ups with reminders, a diary with week and month views, deals from enquiry to won or lost, and one-tap call, text, email or WhatsApp.
- Lite keeps a copy of the records on the phone, so it works with no signal and catches up when back online.
- Scout is the built-in AI assistant. The user says or types what happened, and Scout gets notes, follow-ups, diary entries, deal changes and new contacts ready. Nothing is saved until the user checks it. Scout never sends messages and never deletes anything, and it is only used if the user agrees to it. Scout uses Anthropic as its AI provider.
- Records are stored in the UK, in London. Users can export everything as spreadsheets and delete their account from the app.
- Airheads Lite is separate from the Airheads custom CRM service at https://airheads.app, which builds a bespoke system for each client.
- Contact: hello@airheads.app. Email replies within 2 working days.

## Pages

- [Simple AI CRM App for Small Businesses]({SITE}/): what Airheads Lite does, Scout, plans and prices
{trades}- [Airheads Lite help centre]({SITE}/help): {n_help} answers about every part of the app
- [Delete your Airheads Lite account]({SITE}/delete-account): how to delete an account and what is kept
{legal}{blog}
## Help centre topics

{topics}
''')


# ---------------------------------------------------------------- checks
def check(pages):
    files = {'/': 'index.html', '/help': 'help.html', '/delete-account': 'delete-account.html', '/404': '404.html'}
    if CONFIG['trades_live']:
        files['/crm-for-trades'] = 'crm-for-trades.html'
        for t in TRADE_PAGES:
            files[t['path']] = t['path'][1:] + '.html'
    if CONFIG['privacy_live']:
        files['/privacy-policy'] = 'privacy-policy.html'
    if CONFIG['terms_live']:
        files['/terms'] = 'terms.html'
    if CONFIG['notify_live']:
        files['/launch-list-thanks'] = 'launch-list-thanks.html'
    if CONFIG['blog_live']:
        files['/blog'] = 'blog.html'
        for p in blog_content.load():
            files[f'/blog/{p["slug"]}'] = f'blog/{p["slug"]}.html'
    problems = []
    ids = {}
    for p, f in files.items():
        s = open(os.path.join(PUB, f)).read()
        ids[p] = set(re.findall(r'\sid="([^"]+)"', s))
    for p, f in files.items():
        s = open(os.path.join(PUB, f)).read()
        for h in re.findall(r'<h[1-3][^>]*>(.*?)</h[1-3]>', s, re.S):
            if plain(h).endswith('.'):
                problems.append(f'{f}: heading ends in a full stop: {plain(h)}')
        for src in re.findall(r'(?:src|href)="(/[^"#?]*)', s):
            # /get is answered by src/worker.js, not a file
            if src in files or src in ('/', '/get'):
                continue
            if not os.path.exists(PUB + src):
                problems.append(f'{f}: missing {src}')
        for target, frag in re.findall(r'href="(/[^"#]*)?#([^"]+)"', s):
            page = target or p
            if frag not in ids.get(page, set()):
                problems.append(f'{f}: link to #{frag} on {page} has nothing to land on')
    if problems:
        sys.exit('Build stopped:\n' + '\n'.join(problems))


def main():
    os.makedirs(os.path.join(PUB, 'assets'), exist_ok=True)
    css = fingerprint('site.css', 'site', 'css')
    js = fingerprint('site.js', 'site', 'js')
    open(os.path.join(PUB, 'index.html'), 'w').write(home(css, js))
    page, n_help = help_page(css, js)
    open(os.path.join(PUB, 'help.html'), 'w').write(page)
    open(os.path.join(PUB, 'delete-account.html'), 'w').write(delete_page(css, js))
    open(os.path.join(PUB, '404.html'), 'w').write(not_found(css, js))
    thanks = os.path.join(PUB, 'launch-list-thanks.html')
    if CONFIG['notify_live']:
        open(thanks, 'w').write(notify_thanks(css, js))
    elif os.path.exists(thanks):
        os.remove(thanks)
    trades = trades_page(css, js)
    if CONFIG['trades_live']:
        open(os.path.join(PUB, 'crm-for-trades.html'), 'w').write(trades)
        for t in TRADE_PAGES:
            open(os.path.join(PUB, t['path'][1:] + '.html'), 'w').write(trade_page(t, css, js))
    else:
        os.makedirs(os.path.join(HERE, 'preview'), exist_ok=True)
        open(os.path.join(HERE, 'preview', 'crm-for-trades.html'), 'w').write(trades)
    privacy = os.path.join(PUB, 'privacy-policy.html')
    if CONFIG['privacy_live']:
        open(privacy, 'w').write(privacy_page(css, js))
    elif os.path.exists(privacy):
        os.remove(privacy)
    terms = os.path.join(PUB, 'terms.html')
    if CONFIG['terms_live']:
        open(terms, 'w').write(terms_page(css, js))
    elif os.path.exists(terms):
        os.remove(terms)
    posts = blog_content.load()
    blog_dir = os.path.join(PUB, 'blog')
    if os.path.isdir(blog_dir):
        shutil.rmtree(blog_dir)
    if os.path.exists(os.path.join(PUB, 'blog.html')):
        os.remove(os.path.join(PUB, 'blog.html'))
    built = [blog_post(p, posts, css, js) for p in posts]  # always built, so the article standard is always checked
    if CONFIG['blog_live']:
        os.makedirs(blog_dir)
        open(os.path.join(PUB, 'blog.html'), 'w').write(blog_index(posts, css, js))
        for p, h in zip(posts, built):
            open(os.path.join(blog_dir, p['slug'] + '.html'), 'w').write(h)
    pages = ['/', '/help', '/delete-account'] + (['/crm-for-trades'] + [t['path'] for t in TRADE_PAGES] if CONFIG['trades_live'] else []) + \
        (['/privacy-policy'] if CONFIG['privacy_live'] else []) + (['/terms'] if CONFIG['terms_live'] else []) + \
        ((['/blog'] + [f'/blog/{p["slug"]}' for p in posts]) if CONFIG['blog_live'] else [])
    seo_files(pages, n_help, posts)
    check(pages)
    print(f'Built {len(pages)} pages and 404 for {DATE}. Help centre answers: {n_help}.')


if __name__ == '__main__':
    main()

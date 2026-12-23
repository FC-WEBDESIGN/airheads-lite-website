"""Blog articles for lite.airheads.app/blog.

Each article is a Markdown file in content/blog/ with a short header:

    ---
    slug: how-to-follow-up-a-quote
    title: How to follow up a quote without being pushy (with templates)
    desc: The meta description, under 160 characters
    published: 2026-12-23
    updated: 2026-12-23
    ---

The article standard (set by Adam, 23 December 2026), checked by build.py:
- researched first with DataForSEO (research/lite/articles.py in AI-VISIBILITY-SYSTEM)
- a TL;DR block (::: tldr ... :::) at the top
- headings written as questions, each answered in its first sentence
- body paragraphs of 140 to 160 words
- a call to action halfway down (::: cta, first line the heading, second line the text, then :::)
- an FAQ section (## ... FAQs, with ### questions), references (## References), author bio, and schema

Only a small part of Markdown is used: ## and ### headings, paragraphs, - and 1. lists, tables, > quotes,
**bold**, *italic* and [links](url).
"""
import html
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
BLOG_DIR = os.path.join(HERE, 'blog')

AUTHOR = {
    'name': 'Adam Gold',
    'role': 'Founder of Full Circle Website Design and maker of Airheads Lite',
    'linkedin': 'https://www.linkedin.com/in/adam-gold-fcwd/',
    'bio': ("Adam Gold is the founder of Full Circle Website Design and the maker of Airheads Lite. He has 17 years' "
            'experience in digital marketing, specialising in AI, search engine optimisation and visibility in AI assistants, '
            'and his team has designed more than 400 websites for businesses in the UK, Europe, the USA, Asia and South America, '
            'including work for Citizens Advice and the Office of the United Nations Secretary-General. Before that, he spent '
            'years in advertising sales at regional newspaper groups, working day to day with local trades and small businesses. '
            "He's a Fellow of the Chartered Management Institute and is based in Bedford."),
}


def inline(s):
    s = html.escape(s, quote=False).replace('&#x27;', "'")
    s = re.sub(r'\[([^\]]+)\]\(([^)\s]+)\)', lambda m: f'<a href="{m.group(2)}">{m.group(1)}</a>', s)
    s = re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', s)
    s = re.sub(r'(?<![*\w])\*(?!\s)(.+?)(?<!\s)\*(?![*\w])', r'<em>\1</em>', s)
    s = s.replace("'", '&rsquo;')
    s = re.sub(r'(^|[\s(>\[])"', r'\1&ldquo;', s)
    s = s.replace('"', '&rdquo;')
    return s


def slug(s):
    return re.sub(r'[^a-z0-9]+', '-', re.sub(r'<[^>]+>', '', s).lower()).strip('-')


def table(lines):
    rows = [[c.strip() for c in ln.strip().strip('|').split('|')] for ln in lines if not re.match(r'^\|\s*-', ln)]
    head, body = rows[0], rows[1:]
    th = ''.join(f'<th scope="col">{inline(c)}</th>' for c in head)
    trs = ''.join('<tr>' + ''.join(
        (f'<th scope="row">{inline(c)}</th>' if i == 0 and not head[0] else f'<td data-label="{html.escape(head[i])}">{inline(c)}</td>')
        for i, c in enumerate(r)) + '</tr>' for r in body)
    return f'<div class="table-scroll"><table><thead><tr>{th}</tr></thead><tbody>{trs}</tbody></table></div>'


def render(md):
    """Turns the article body into HTML. Returns the HTML, the question headings (for the contents list),
    the FAQ pairs (for schema), the body paragraphs (for the length check) and the CTA count."""
    blocks = re.split(r'\n\s*\n', md.strip())
    out, toc, faq, paras = [], [], [], []
    in_faq = False
    pending_q = None
    i = 0
    while i < len(blocks):
        b = blocks[i].strip('\n')
        if b.startswith('::: '):
            kind = b[4:].split('\n')[0].strip()
            inner = b.split('\n', 1)[1] if '\n' in b else ''
            while not inner.rstrip().endswith(':::'):
                i += 1
                inner += '\n\n' + blocks[i]
            inner = inner.rstrip()[:-3].strip()
            out.append(('block', kind, inner))
        elif b.startswith('## '):
            h = b[3:].strip()
            in_faq = h.endswith('FAQs')
            hid = slug(h)
            toc.append((hid, h))
            out.append(('html', f'<h2 id="{hid}">{inline(h)}</h2>'))
        elif b.startswith('### '):
            h = b[4:].strip()
            if in_faq:
                pending_q = h
            out.append(('html', f'<h3 id="{slug(h)}">{inline(h)}</h3>'))
        elif b.startswith('|'):
            out.append(('html', table(b.split('\n'))))
        elif b.startswith('> '):
            q = '\n'.join(ln[2:] if ln.startswith('> ') else ln.lstrip('>') for ln in b.split('\n'))
            ps = ''.join(f'<p>{inline(p.strip())}</p>' for p in re.split(r'\n\s*\n', q) if p.strip())
            out.append(('html', f'<blockquote>{ps}</blockquote>'))
        elif b.startswith('- '):
            items = ''.join(f'<li>{inline(ln[2:])}</li>' for ln in b.split('\n'))
            out.append(('html', f'<ul>{items}</ul>'))
        elif re.match(r'^\d+\. ', b):
            items = ''.join(f'<li>{inline(re.sub(r"^\d+\. ", "", ln))}</li>' for ln in b.split('\n'))
            out.append(('html', f'<ol>{items}</ol>'))
        else:
            text = ' '.join(b.split('\n'))
            if pending_q:
                faq.append((pending_q, re.sub(r'\[([^\]]+)\]\([^)]+\)', r'\1', text).replace('**', '')))
                pending_q = None
            elif not in_faq and toc and toc[-1][1] != 'References':
                paras.append(text)
            elif not toc:
                paras.append(text)
            out.append(('html', f'<p>{inline(text)}</p>'))
        i += 1
    return out, toc, faq, paras


def load():
    posts = []
    for f in sorted(os.listdir(BLOG_DIR)):
        if not f.endswith('.md'):
            continue
        raw = open(os.path.join(BLOG_DIR, f), encoding='utf-8').read()
        m = re.match(r'---\n(.*?)\n---\n(.*)', raw, re.S)
        meta = dict(ln.split(': ', 1) for ln in m.group(1).split('\n'))
        meta['body'] = m.group(2)
        meta['words'] = len(re.sub(r'[#>*|:\-]', ' ', m.group(2)).split())
        posts.append(meta)
    posts.sort(key=lambda p: p['published'], reverse=True)
    return posts

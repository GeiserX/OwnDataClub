#!/usr/bin/env python3
"""Checks the built site without a browser.

Usage: python3 .github/scripts/check-site.py [folder]
Run it on the output of build-site.py (_site by default), because the blog pages exist only there.

- Every relative href and src in every HTML page points at a file that exists.
- Every project in assets/js/projects.js has projects/<slug>/index.html and its image.
- Every project page in projects/ has an entry in projects.js.
- Pages can load the self-hosted Umami script. Other scripts, styles, fonts and images stay on the site.
- No {{PLACEHOLDER}} from the template is left in a published page.

Exits 1 and prints each problem when something is wrong.
"""
import re
import sys
from html.parser import HTMLParser
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
ROOT = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else REPO / '_site'
if not (ROOT / 'index.html').exists():
    sys.exit(f'check-site: {ROOT} has no index.html. Run python3 .github/scripts/build-site.py first.')
SKIP_DIRS = {'.git', '.github', 'templates', 'node_modules', '.beads', '_site'}
problems = []


class Refs(HTMLParser):
    def __init__(self):
        super().__init__()
        self.refs = []

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        for key in ('href', 'src'):
            if a.get(key):
                self.refs.append((tag, key, a[key], a.get('rel', '')))


def pages():
    for p in sorted(ROOT.rglob('*.html')):
        if not SKIP_DIRS.intersection(p.relative_to(ROOT).parts):
            yield p


def target_exists(page, ref):
    path = ref.split('#')[0].split('?')[0]
    if not path:
        return True
    t = (page.parent / path).resolve()
    if path.endswith('/') or t.is_dir():
        t = t / 'index.html'
    return t.exists()


for page in pages():
    rel = page.relative_to(ROOT)
    text = page.read_text(encoding='utf-8')
    if re.search(r'\{\{[A-Z_]+\}\}', text):
        problems.append(f'{rel}: template placeholder left in the page')
    parser = Refs()
    parser.feed(text)
    for tag, key, ref, rel_attr in parser.refs:
        if ref.startswith(('mailto:', 'tel:', 'data:', '#')):
            continue
        if re.match(r'^[a-z]+://', ref) or ref.startswith('//'):
            # Umami is hosted on a separate server that the site owner runs.
            if (tag, key, ref) == ('script', 'src', 'https://umami.geiser.cloud/script.js'):
                continue
            # Links to other sites are fine. Keep resources on this site.
            loads = tag in ('script', 'img', 'source', 'iframe') or (tag == 'link' and rel_attr != 'canonical')
            if loads and 'owndata.club/assets/brand/og-' not in ref:
                problems.append(f'{rel}: loads a resource from another server: {ref}')
            continue
        if ref.startswith('/'):
            if page.name != '404.html':
                problems.append(f'{rel}: absolute path {ref} breaks under github.io/OwnDataClub/; use a relative path')
            continue
        if not target_exists(page, ref):
            problems.append(f'{rel}: {key}="{ref}" points at nothing')

# The blog index and the feed must exist.
for f in ('blog/index.html', 'blog/feed.xml'):
    if not (ROOT / f).exists():
        problems.append(f'{f} is missing: build-site.py did not write the blog')

# The project list and the project pages must match.
data = (ROOT / 'assets/js/projects.js').read_text(encoding='utf-8')
slugs = re.findall(r"slug:\s*'([a-z0-9-]+)'", data)
images = re.findall(r"image:\s*'([^']+)'", data)
if len(slugs) != len(set(slugs)):
    problems.append('assets/js/projects.js: a slug appears twice')
for slug in slugs:
    if not (ROOT / 'projects' / slug / 'index.html').exists():
        problems.append(f'assets/js/projects.js: {slug} has no projects/{slug}/index.html')
for img in images:
    if not (ROOT / img).exists():
        problems.append(f'assets/js/projects.js: image {img} does not exist')
for d in sorted((ROOT / 'projects').iterdir()):
    if d.is_dir() and d.name not in slugs:
        problems.append(f'projects/{d.name}/ has no entry in assets/js/projects.js')

# Visitors without JavaScript get a static list of the projects; keep it in step with the list.
for page, prefix in (('index.html', 'projects/'), ('projects/index.html', '')):
    m = re.search(r'<noscript>(.*?)</noscript>', (ROOT / page).read_text(), re.S)
    listed = re.findall(r'href="' + re.escape(prefix) + r'([a-z0-9-]+)/"', m.group(1) if m else '')
    if sorted(listed) != sorted(slugs):
        problems.append(f'{page}: the <noscript> project list does not match assets/js/projects.js')

for p in problems:
    print(p)
print(f'{len(list(pages()))} pages, {len(slugs)} projects, {len(problems)} problems')
sys.exit(1 if problems else 0)

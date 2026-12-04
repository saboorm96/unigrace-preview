"""Automated checks on the deliverables. Run after build.py: python3 qa.py"""
import os, re, html
from PIL import Image
from copytext import CAPTIONS, ON_IMAGE

SRC = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(SRC, '..', '..'))
OUT = os.path.join(ROOT, 'out'); RENDER = os.path.join(ROOT, 'work', 'render'); SITE = os.path.join(ROOT, 'work', 'site-snapshot')
EMOJI = re.compile('[\U0001F300-\U0001FAFF☀-➿]')
fails = []
def check(cond, msg):
    print(('ok    ' if cond else 'FAIL  ') + msg)
    if not cond: fails.append(msg)

# 1. the out/ folder holds exactly the deliverables, at the right sizes
sizes = {'a-thursday-tacos-tequila.jpg': (1080, 1350), 'b-wednesday-burgerlicious.jpg': (1080, 1350),
         'c-monday-game-night-pound-and-pint.jpg': (1080, 1350), 'd-story-holiday-parties.jpg': (1080, 1920),
         'grid-mock.jpg': (1080, None), 'sheet.jpg': (3600, None)}
check(sorted(os.listdir(OUT)) == sorted(list(sizes) + ['captions.md']), 'out/ holds the 4 samples, grid mock, captions.md and sheet.jpg, nothing else')
for f, (w, h) in sizes.items():
    im = Image.open(os.path.join(OUT, f))
    check(im.width == w and (h is None or im.height == h), f'{f} is {im.width}x{im.height}')

# 2. captions: under 40 words, #getwicked, one emoji at most, no em dashes, flags where the site can't confirm
md = open(os.path.join(OUT, 'captions.md'), encoding='utf-8').read()
for c in CAPTIONS:
    full = c['caption'] + (' ' + c['flag'] if c['flag'] else '')
    words = [w for w in c['caption'].split() if not EMOJI.fullmatch(w)]
    check('> ' + full in md, f"{c['key']}: caption in captions.md matches copytext.py word for word")
    check(len(words) < 40, f"{c['key']}: {len(words)} words (under 40)")
    check('#getwicked' in c['caption'], f"{c['key']}: has #getwicked")
    check(len(EMOJI.findall(c['caption'])) <= 1, f"{c['key']}: {len(EMOJI.findall(c['caption']))} emoji (one at most)")
    if c['price']:
        check(c['price'] in c['caption'] and ON_IMAGE[c['key']][-1] == c['price'], f"{c['key']}: caption price {c['price']} = price on the image")
for name, text in [('captions.md', md), ('copytext.py', open(os.path.join(SRC, 'copytext.py'), encoding='utf-8').read()),
                   ('LOG.md', open(os.path.join(ROOT, 'LOG.md'), encoding='utf-8').read())]:
    check('—' not in text, f'no em dash in {name}')

# 3. prices against the saved text of wickedeats.ca/wicked-dailies/ (read 2026-12-04)
site = open(os.path.join(SITE, 'wicked-dailies.txt'), encoding='utf-8').read()
def site_price(heading):
    m = re.search(re.escape(heading) + r'\s*\n\s*(\$[\d.]+)', site)
    return m.group(1) if m else None
check(site_price('Tequila & Tacos') == '$7', 'A: site page text says Tequila & Tacos $7')
check(site_price('Pound and Pint') == '$20.99', 'C: site page text says Pound and Pint $20.99')
b_site = site_price('Burgerlicious')
b = next(c for c in CAPTIONS if c['key'] == 'b')
check(b_site != b['price'] and b['flag'] and 'CHECK WITH ROBERT' in b['flag'], f'B: site text says {b_site}, post says {b["price"]}, so it carries a CHECK WITH ROBERT flag')
d = next(c for c in CAPTIONS if c['key'] == 'd')
all_site = site + ''.join(open(os.path.join(SITE, f), encoding='utf-8').read() for f in ('home.txt', 'menus.txt'))
check(not re.search(r'\b(book(s|ing|ings)?|groups?|part(y|ies)|private|events?|reservations?|catering)\b', all_site, re.I)
      and 'CHECK WITH ROBERT' in (d['flag'] or ''), 'D: home, menus and dailies pages never mention bookings, parties or reservations, so the story carries a CHECK WITH ROBERT flag')

# 4. the words on each image are exactly the copy above, and every sample carries the Concept by Adapt mark
def text_of(name):
    s = open(os.path.join(RENDER, name + '.html'), encoding='utf-8').read()
    s = re.sub(r'<style>.*?</style>', ' ', s, flags=re.S)
    s = re.sub(r'</?span[^>]*>', '', s)  # price spans sit side by side: $ 14 .99
    s = re.sub(r'<[^>]+>', ' ', s)
    return re.sub(r'\s+', ' ', html.unescape(s)).strip()
renders = {'a': 'a-thursday-tacos-tequila', 'b': 'b-wednesday-burgerlicious', 'c': 'c-monday-game-night-pound-and-pint', 'd': 'd-story-holiday-parties'}
for k, name in renders.items():
    t = text_of(name).upper()
    for line in ON_IMAGE[k]:
        check(line.upper() in t, f'{k}: image text has "{line}"')
    check('CONCEPT BY ADAPT' in t, f'{k}: has the Concept by Adapt mark')
check('Concept by Adapt' in text_of('grid-mock') and 'wickedeats1' in text_of('grid-mock'), 'grid mock: real handle and Concept by Adapt mark')

print('\n' + ('ALL CHECKS PASSED' if not fails else f'{len(fails)} CHECK(S) FAILED'))
raise SystemExit(1 if fails else 0)

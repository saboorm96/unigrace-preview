"""Render every deliverable into ../../out. Run: python3 build.py"""
import os, sys, subprocess, shutil
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from post import post_html
from story import story_html
from gridmock import grid_html
from sheet import sheet_html

SRC = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(SRC, '..', '..'))
PICKS = os.path.join(ROOT, 'work', 'picks')
FLY = os.path.join(SRC, 'his-flyers')
OUT = os.path.join(ROOT, 'out')
TMP = os.path.join(ROOT, 'work', 'render')
os.makedirs(OUT, exist_ok=True); os.makedirs(TMP, exist_ok=True)

def render(html, name, w, h):
    hp = os.path.join(TMP, name + '.html'); pp = os.path.join(TMP, name + '.png')
    open(hp, 'w').write(html)
    r = subprocess.run(['node', os.path.join(SRC, 'render.js'), hp, pp, str(w), str(h)], capture_output=True, text=True)
    print(r.stdout.strip(), r.stderr.strip()[:500])
    if 'OVERFLOW' in r.stdout: raise SystemExit('text out of bounds in ' + name)
    return pp

def to_jpg(png, dest, size=None):
    im = Image.open(png).convert('RGB')
    if size and im.size != size: raise SystemExit(f'{png} is {im.size}, expected {size}')
    im.save(dest, quality=95, subsampling=0, optimize=True)
    return dest

POSTS = [
    ('a-thursday-tacos-tequila', 'tacos_T2.jpg', 'Thursday', 'Tacos &amp; Tequila', '$7', dict(shift_y=70)),
    ('b-wednesday-burgerlicious', 'burger_B2.jpg', 'Wednesday', 'Burgerlicious', '$14.99', dict(shift_y=0)),
    ('c-monday-game-night-pound-and-pint', 'gamenight_G1.jpg', 'Monday', 'Pound &amp; Pint', '$20.99', dict(shift_y=40)),
]
finals = {}
for name, photo, day, head, price, kw in POSTS:
    png = render(post_html(os.path.join(PICKS, photo), day, head, price, variant='V2', photo_pos='50% 50%', head_size=96, **kw), name, 1080, 1350)
    finals[name] = to_jpg(png, os.path.join(OUT, name + '.jpg'), (1080, 1350))

story_name = 'd-story-holiday-parties'
png = render(story_html(os.path.join(PICKS, 'story_S2.jpg'), 'Holiday parties', ['’Tis the season', 'to get Wicked.'],
                        'Book your group', '905-841-2EAT', 'December at 15570 Yonge St, Aurora'), story_name, 1080, 1920)
finals[story_name] = to_jpg(png, os.path.join(OUT, story_name + '.jpg'), (1080, 1920))

# grid: newest first. Top row = the three new posts; rows 2-3 = his current daily flyers from wickedeats.ca
tiles = [(finals['a-thursday-tacos-tequila'], 'new'), (finals['b-wednesday-burgerlicious'], 'new'), (finals['c-monday-game-night-pound-and-pint'], 'new')]
tiles += [(os.path.join(FLY, f), 'old') for f in ('WICKED-FRIDAY.jpg', 'WICKED-THURSDAY-1.jpg', 'WICKED-WEDNESDAY.jpg', 'WICKED-TUESDAY.jpg', 'WICKED-MONDAY-2.jpg', 'WICKED-MONDAY.jpg')]
highlights = [('Holidays', os.path.join(PICKS, 'story_S2.jpg'), '45% 55%', 1.6),
              ('Dailies', os.path.join(PICKS, 'tacos_T2.jpg'), '30% 45%', 1.7),
              ('Game Night', os.path.join(PICKS, 'gamenight_G1.jpg'), '52% 12%', 2.2),
              ('Wing Fest', os.path.join(PICKS, 'gamenight_G1.jpg'), '30% 52%', 2.0)]
png = render(grid_html(tiles, highlights), 'grid-mock', 1080, 'auto')
im = Image.open(png).convert('RGB'); print('grid mock size', im.size)
finals['grid-mock'] = to_jpg(png, os.path.join(OUT, 'grid-mock.jpg'))

# one-page sheet with everything on it
png = render(sheet_html(OUT), 'sheet', 3600, 'auto')
im = Image.open(png).convert('RGB'); print('sheet size', im.size)
im.save(os.path.join(OUT, 'sheet.jpg'), quality=90, subsampling=0, optimize=True)
finals['sheet'] = os.path.join(OUT, 'sheet.jpg')
print('done:', ', '.join(sorted(finals)))

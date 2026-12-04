"""Build the one-page presentation sheet (3600 px wide, height to fit)."""
import os, html, re
from post import fontface, NAVY, NAVY_DEEP, ORANGE, SRC
from copytext import CAPTIONS

PAPER = '#F3EEE6'; INK = '#10212C'; MUTED = '#55636D'

def cap_html(c):
    t = html.escape(c['caption'])
    t = re.sub(r'(#getwicked)', r'<span class="tag">\1</span>', t)
    flag = f'<div class="flag">{html.escape(c["flag"])}</div>' if c['flag'] else ''
    return f'<div class="cap"><b>wickedeats1</b> {t}{flag}</div>'

def card(i, c, img, story=False):
    return f"""<div class="card{' story' if story else ''}">
  <div class="num">{i:02d}&nbsp;&nbsp;{html.escape(c['kind']).upper()}</div>
  <div class="ttl" data-check="0,0,3480,9999">{html.escape(c['title'])}</div>
  <img class="shot" src="file://{img}">
  <div class="fix">{html.escape(c['fixes'])}</div>
  {cap_html(c)}
  <div class="chk"><span>Checked</span> {html.escape(c['check'])}</div>
</div>"""

CHANGES = [
    ('Food first', 'Warm bar light, and the dish fills the frame.'),
    ('One line, one price', 'The day, the deal and the price. Nothing else to read.'),
    ('Nothing cut off', 'All type sits inside the 3:4 grid crop and the story safe zone.'),
    ('A fresh photo every time', 'No repeat flyers. Each daily gets its own shot.'),
    ('One look', 'Navy, orange and the Wicked Eats logo on every post.'),
]

def sheet_html(out_dir):
    logo = os.path.join(SRC, 'wicked-eats-logo.png')
    cards = []
    for i, c in enumerate(CAPTIONS, 1):
        cards.append(card(i, c, os.path.join(out_dir, c['file']), story=(c['key'] == 'd')))
    changes = ''.join(f'<div class="chg"><div class="cn">{n}</div><div class="ch">{h}</div><div class="cb">{html.escape(b)}</div></div>'
                      for n, (h, b) in enumerate(CHANGES, 1))
    grid = os.path.join(out_dir, 'grid-mock.jpg')
    return f"""<!DOCTYPE html><html><head><meta charset="utf-8"><style>
{fontface()}
*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:3600px;background:{PAPER};color:{INK};font-family:'Barlow';font-weight:500}}
.header{{position:relative;height:340px;background:{NAVY};display:flex;align-items:center;gap:64px;padding:0 120px 22px}}
.header::before{{content:'';position:absolute;left:0;right:0;bottom:16px;height:6px;background:#fff}}
.header::after{{content:'';position:absolute;left:0;right:0;bottom:0;height:16px;background:{ORANGE}}}
.header .logo{{width:280px;flex:none}}
.kick{{font-family:'BarlowC';font-weight:700;font-size:40px;letter-spacing:.16em;color:{ORANGE};text-transform:uppercase;line-height:1}}
.title{{font-family:'Oswald';font-weight:700;font-size:104px;color:#fff;line-height:1.04;margin-top:14px;white-space:nowrap}}
.sub{{font-family:'Barlow';font-weight:500;font-size:36px;color:rgba(255,255,255,.84);margin-top:14px;white-space:nowrap}}
.hright{{margin-left:auto;text-align:right;align-self:center}}
.hright .big{{font-family:'Oswald';font-weight:600;font-size:46px;color:#fff;line-height:1.1}}
.hright .small{{font-family:'Barlow';font-weight:500;font-size:30px;color:rgba(255,255,255,.75);margin-top:10px;line-height:1.3}}
.main{{display:grid;grid-template-columns:2480px 760px;column-gap:120px;padding:96px 120px 0}}
.samples{{display:flex;justify-content:space-between;align-items:flex-start}}
.card{{width:600px}}
.card.story{{width:422px}}
.num{{font-family:'BarlowC';font-weight:700;font-size:30px;letter-spacing:.16em;color:{ORANGE};line-height:1}}
.ttl{{font-family:'Oswald';font-weight:600;font-size:44px;color:{NAVY};line-height:1.12;margin:12px 0 26px;min-height:50px;white-space:nowrap}}
.shot{{display:block;width:100%;border-radius:14px;box-shadow:0 18px 44px rgba(4,60,91,.22)}}
.fix{{font-size:29px;line-height:1.36;color:{MUTED};margin-top:30px;min-height:118px}}
.cap{{background:#fff;border-radius:14px;padding:28px 30px 30px;margin-top:18px;font-size:30px;line-height:1.4;color:{INK};box-shadow:0 2px 0 rgba(4,60,91,.06)}}
.cap b{{font-weight:700}}
.tag{{color:{NAVY};font-weight:700}}
.flag{{display:inline-block;margin-top:16px;background:#FFE6DA;color:#B83A08;font-weight:700;font-size:26px;line-height:1.3;padding:8px 14px;border-radius:8px;letter-spacing:.01em}}
.chk{{font-size:26px;line-height:1.38;color:{MUTED};margin-top:20px}}
.chk span{{font-family:'BarlowC';font-weight:700;letter-spacing:.14em;text-transform:uppercase;color:{NAVY};margin-right:6px}}
.gridcol .ttl{{min-height:0}}
.phone{{width:760px;background:#0E1418;border-radius:64px;padding:20px;box-shadow:0 24px 60px rgba(4,60,91,.28)}}
.phone .scr{{border-radius:46px;overflow:hidden;background:#fff}}
.phone img{{display:block;width:720px}}
.gnote{{font-size:28px;line-height:1.4;color:{MUTED};margin-top:30px}}
.gnote b{{color:{INK};font-weight:700}}
.changes{{margin-top:84px;border-top:3px solid rgba(4,60,91,.14);padding-top:52px}}
.changes .ttl{{min-height:0;margin-bottom:34px}}
.chrow{{display:flex;gap:44px}}
.chg{{flex:1}}
.cn{{width:58px;height:58px;border-radius:50%;background:{ORANGE};color:#fff;font-family:'Oswald';font-weight:700;font-size:32px;display:flex;align-items:center;justify-content:center}}
.ch{{font-family:'Oswald';font-weight:600;font-size:36px;color:{NAVY};margin-top:20px;line-height:1.15}}
.cb{{font-size:28px;line-height:1.38;color:{MUTED};margin-top:10px}}
.foot{{margin:90px 120px 0;padding:34px 0 64px;border-top:3px solid rgba(4,60,91,.14);display:flex;gap:80px;align-items:flex-start}}
.foot p{{font-size:27px;line-height:1.45;color:{MUTED};max-width:2600px}}
.foot .by{{margin-left:auto;font-family:'Oswald';font-weight:600;font-size:34px;color:{NAVY};white-space:nowrap}}
</style></head><body>
<div class="header">
  <img class="logo" src="file://{logo}">
  <div>
    <div class="kick">Instagram samples &middot; Concept by Adapt</div>
    <div class="title" data-check="0,0,3480,400">What @wickedeats1 could look like</div>
    <div class="sub" data-check="0,0,3480,400">Prepared by Adapt for Robert Stewart &middot; Wicked Eats Kitchen + Bar, 15570 Yonge St, Aurora &middot; December 2026</div>
  </div>
  <div class="hright" data-check="0,0,3480,400">
    <div class="big">3 feed posts &middot; 1 story &middot; profile grid</div>
    <div class="small">Captions in his voice. Every price checked against wickedeats.ca.</div>
  </div>
</div>
<div class="main">
  <div>
    <div class="samples">{''.join(cards)}</div>
    <div class="changes">
      <div class="num">WHAT CHANGES</div>
      <div class="ttl">One simple system for every post</div>
      <div class="chrow">{changes}</div>
    </div>
  </div>
  <div class="gridcol">
    <div class="num">05&nbsp;&nbsp;PROFILE GRID</div>
    <div class="ttl">The new posts in his grid</div>
    <div class="phone"><div class="scr"><img src="file://{grid}"></div></div>
    <div class="gnote"><b>Top row:</b> the three new posts. <b>Rows 2 and 3:</b> his current daily flyers from wickedeats.ca, standing in for today&rsquo;s feed, cropped to 3:4 the way Instagram&rsquo;s grid shows them. Follower numbers left blank on purpose.</div>
  </div>
</div>
<div class="foot">
  <p>Photos are AI-generated concepts made for this pitch, styled on the menu at wickedeats.ca. Real posts would use photos of the actual dishes. Prices, items and days are from wickedeats.ca/wicked-dailies and wickedeats.ca/menus, checked 4 December 2026. Anything the site doesn&rsquo;t confirm is marked CHECK WITH ROBERT. Nothing here has been posted.</p>
  <div class="by">Concept by Adapt</div>
</div>
</body></html>"""

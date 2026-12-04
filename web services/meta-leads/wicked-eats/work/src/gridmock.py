"""Instagram profile grid mock, 1080 px wide, light mode. Tiles are 3:4 like the current app grid."""
import os
from post import NAVY, ORANGE, SRC, fontface

ICON = {
 'back': '<svg width="56" height="56" viewBox="0 0 24 24"><path d="M15.5 4 7.5 12l8 8" fill="none" stroke="#000" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/></svg>',
 'bell': '<svg width="58" height="58" viewBox="0 0 24 24"><path d="M6 17V11a6 6 0 0 1 12 0v6l1.5 2h-15L6 17Z" fill="none" stroke="#000" stroke-width="1.8" stroke-linejoin="round"/><path d="M10 21h4" stroke="#000" stroke-width="1.8" stroke-linecap="round"/></svg>',
 'dots': '<svg width="58" height="58" viewBox="0 0 24 24"><circle cx="5" cy="12" r="1.8"/><circle cx="12" cy="12" r="1.8"/><circle cx="19" cy="12" r="1.8"/></svg>',
 'grid': '<svg width="60" height="60" viewBox="0 0 24 24"><g fill="none" stroke="#000" stroke-width="1.8"><rect x="3" y="3" width="18" height="18" rx="2"/><path d="M9 3v18M15 3v18M3 9h18M3 15h18"/></g></svg>',
 'reels': '<svg width="60" height="60" viewBox="0 0 24 24"><g fill="none" stroke="#8e8e8e" stroke-width="1.8" stroke-linejoin="round"><rect x="3" y="3" width="18" height="18" rx="4"/><path d="M3 8h18M8 3l3 5M14 3l3 5"/><path d="M10 11.5v5l4.5-2.5Z" fill="#8e8e8e"/></g></svg>',
 'tag': '<svg width="60" height="60" viewBox="0 0 24 24"><g fill="none" stroke="#8e8e8e" stroke-width="1.8" stroke-linejoin="round"><path d="M4 4h16v13h-5l-3 3-3-3H4Z"/><circle cx="12" cy="9.5" r="2.6"/><path d="M7.5 16c.8-2 2.5-3 4.5-3s3.7 1 4.5 3"/></g></svg>',
}

def grid_html(tiles, highlights, avatar_logo=None):
    """tiles: list of 9 (path, kind) where kind is 'new' or 'old'. highlights: list of (label, path, object-position)."""
    logo = avatar_logo or os.path.join(SRC, 'wicked-eats-logo.png')
    tile_html = ''.join(f'<div class="t"><img src="file://{p}"></div>' for p, k in tiles)
    hl_html = ''.join(f'<div class="hl"><div class="hc"><div class="hz"><img src="file://{p}" style="object-position:{pos};transform:scale({z});transform-origin:{pos}"></div></div><div class="hn">{n}</div></div>' for n, p, pos, z in highlights)
    return f"""<!DOCTYPE html><html><head><meta charset="utf-8"><style>
{fontface()}
*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:1080px;background:#fff;font-family:'Inter',sans-serif;color:#000}}
body{{position:relative}}
.concept{{position:absolute;right:24px;bottom:24px;font-family:'Barlow';font-weight:600;font-size:27px;color:#fff;background:rgba(2,36,55,.8);padding:7px 18px 9px;border-radius:999px;line-height:1;letter-spacing:.01em}}
.status{{height:96px;display:flex;align-items:center;justify-content:space-between;padding:0 58px;font-weight:600;font-size:40px}}
.status .bat{{display:flex;gap:14px;align-items:center}}
.status .bat i{{display:inline-block;width:62px;height:30px;border:3px solid #000;border-radius:9px;position:relative}}
.status .bat i::after{{content:'';position:absolute;left:3px;top:3px;bottom:3px;width:44px;background:#000;border-radius:4px}}
.bars{{display:flex;gap:5px;align-items:flex-end}} .bars b{{display:block;width:9px;background:#000;border-radius:2px}}
.top{{height:128px;display:flex;align-items:center;padding:0 34px;gap:18px}}
.top .h{{font-weight:700;font-size:52px;letter-spacing:-.01em;flex:1}}
.top .ic{{display:flex;gap:34px}}
.prof{{display:flex;align-items:center;padding:18px 44px 0;gap:52px}}
.ring{{width:252px;height:252px;border-radius:50%;padding:7px;background:conic-gradient(from 210deg,#feda75,#fa7e1e,#d62976,#962fbf,#4f5bd5,#feda75);flex:none}}
.ring .in{{width:100%;height:100%;border-radius:50%;background:#fff;padding:8px}}
.ring .av{{width:100%;height:100%;border-radius:50%;background:{NAVY};display:flex;align-items:center;justify-content:center;overflow:hidden;box-shadow:inset 0 0 0 5px #fff, inset 0 0 0 7px {NAVY}}}
.ring .av img{{width:84%}}
.side{{flex:1}}
.side .nm{{font-weight:700;font-size:44px;margin-bottom:26px;white-space:nowrap}}
.stats{{display:flex;gap:64px}}
.stat .n{{width:96px;height:38px;border-radius:10px;background:#e9e9ec;margin-bottom:12px}}
.stat .l{{font-size:36px;color:#000}}
.bio{{padding:30px 44px 0;font-size:39px;line-height:1.36}}
.bio .cat{{color:#737373}}
.bio a{{color:#00376b;font-weight:600;text-decoration:none}}
.btns{{display:flex;gap:16px;padding:34px 44px 0}}
.btns div{{flex:1;height:92px;border-radius:20px;background:#efefef;display:flex;align-items:center;justify-content:center;font-weight:600;font-size:38px}}
.btns .f{{background:#0095f6;color:#fff}}
.hls{{display:flex;gap:44px;padding:40px 44px 0}}
.hl{{width:170px;text-align:center}}
.hc{{width:170px;height:170px;border-radius:50%;border:3px solid #dbdbdb;padding:7px}}
.hz{{width:100%;height:100%;border-radius:50%;overflow:hidden}}
.hz img{{width:100%;height:100%;object-fit:cover;display:block}}
.hn{{font-size:33px;margin-top:14px;white-space:nowrap}}
.tabs{{display:flex;margin-top:40px;border-top:1px solid #efefef}}
.tabs div{{flex:1;height:124px;display:flex;align-items:center;justify-content:center}}
.tabs .on{{border-bottom:4px solid #000}}
.grid{{display:grid;grid-template-columns:repeat(3,1fr);gap:4px}}
.t{{aspect-ratio:3/4;overflow:hidden;background:#eee}}
.t img{{width:100%;height:100%;object-fit:cover;object-position:50% 50%;display:block}}
</style></head><body>
<div class="status"><span>9:41</span><span class="bat"><span class="bars"><b style="height:14px"></b><b style="height:20px"></b><b style="height:26px"></b><b style="height:32px"></b></span><i></i></span></div>
<div class="top">{ICON['back']}<div class="h">wickedeats1</div><div class="ic">{ICON['bell']}{ICON['dots']}</div></div>
<div class="prof"><div class="ring"><div class="in"><div class="av"><img src="file://{logo}"></div></div></div>
<div class="side"><div class="nm">Wicked Eats Kitchen + Bar</div>
<div class="stats"><div class="stat"><div class="n"></div><div class="l">posts</div></div><div class="stat"><div class="n"></div><div class="l">followers</div></div><div class="stat"><div class="n"></div><div class="l">following</div></div></div></div></div>
<div class="bio"><div>Canadian inspired comfort food. Come get Wicked with us.</div><div>15570 Yonge St, Aurora, Ontario</div><div>905-841-2EAT</div><div><a>wickedeats.ca</a></div></div>
<div class="btns"><div class="f">Follow</div><div>Message</div><div>Contact</div></div>
<div class="hls">{hl_html}</div>
<div class="tabs"><div class="on">{ICON['grid']}</div><div>{ICON['reels']}</div><div>{ICON['tag']}</div></div>
<div class="grid">{tile_html}</div>
<div class="concept">Concept by Adapt</div>
</body></html>"""

"""Build HTML for the 1080x1920 story."""
import os
from post import fontface, NAVY, NAVY_DEEP, ORANGE, SRC

def story_html(photo, kicker, head_lines, cta, phone, footer, crop_top=0.238, crop_h=0.623, panel_top=1140):
    logo = os.path.join(SRC, 'wicked-eats-logo.png')
    # photo area: 1080 x panel_top. Source crop given as fractions of the source height.
    rd = 300
    rcx = 1080 - 64 - rd/2
    heads = ''.join(f'<div class="hl">{l}</div>' for l in head_lines)
    return f"""<!DOCTYPE html><html><head><meta charset="utf-8"><style>
{fontface()}
*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:1080px;height:1920px;overflow:hidden;background:{NAVY}}}
.s{{position:relative;width:1080px;height:1920px;overflow:hidden;background:{NAVY}}}
.ph{{position:absolute;left:0;top:0;width:1080px;height:{panel_top}px;overflow:hidden}}
.ph img{{position:absolute;left:0;width:1080px;top:{-crop_top/crop_h*panel_top}px;height:{panel_top/crop_h}px;object-fit:cover}}
.ph::after{{content:'';position:absolute;left:0;right:0;bottom:0;height:160px;background:linear-gradient(to bottom,rgba(2,36,55,0),rgba(2,36,55,.4))}}
.panel{{position:absolute;left:0;right:0;top:{panel_top}px;bottom:0;background:{NAVY}}}
.panel::before{{content:'';position:absolute;left:0;right:0;top:0;height:12px;background:{ORANGE}}}
.panel::after{{content:'';position:absolute;left:0;right:0;top:12px;height:5px;background:#fff;opacity:.95}}
.hem{{position:absolute;left:0;right:0;top:1846px;height:22px;background:linear-gradient(to bottom,#fff 0,#fff 5px,{ORANGE} 5px,{ORANGE} 17px,#fff 17px,#fff 22px);opacity:.97}}
.roundel{{position:absolute;width:{rd}px;height:{rd}px;left:{rcx-rd/2}px;top:{panel_top-rd/2}px;border-radius:50%;background:{NAVY};border:7px solid #fff;box-shadow:0 10px 28px rgba(0,0,0,.4);display:flex;align-items:center;justify-content:center;transform:rotate(-6deg)}}
.roundel img{{width:244px;margin-top:4px}}
.kicker{{position:absolute;left:72px;top:{panel_top+56}px;font-family:'BarlowC';font-weight:700;font-size:46px;letter-spacing:.16em;color:{ORANGE};line-height:1;text-transform:uppercase;white-space:nowrap}}
.head{{position:absolute;left:68px;top:{panel_top+140}px;font-family:'Oswald';font-weight:700;font-size:104px;line-height:1.02;color:#fff;text-transform:uppercase;white-space:nowrap}}
.cta{{position:absolute;left:72px;top:{panel_top+384}px;display:flex;align-items:center;gap:28px;white-space:nowrap}}
.pill{{background:{ORANGE};color:#fff;font-family:'Oswald';font-weight:700;font-size:46px;line-height:1;padding:16px 30px 18px;border-radius:999px;text-transform:uppercase;letter-spacing:.02em;box-shadow:0 6px 16px rgba(0,0,0,.25)}}
.phone{{font-family:'Oswald';font-weight:600;font-size:60px;color:#fff;line-height:1;letter-spacing:.01em}}
.foot{{position:absolute;left:72px;top:{panel_top+486}px;font-family:'Barlow';font-weight:600;font-size:38px;color:rgba(255,255,255,.86);line-height:1;white-space:nowrap}}
.concept{{position:absolute;right:64px;top:44px;font-family:'Barlow';font-weight:600;font-size:27px;color:#fff;background:rgba(2,36,55,.72);padding:7px 18px 9px;border-radius:999px;letter-spacing:.01em;line-height:1}}
</style></head><body><div class="s">
<div class="ph"><img src="file://{photo}"></div>
<div class="panel"></div>
<div class="hem"></div>
<div class="roundel"><img src="file://{logo}"></div>
<div class="kicker" data-check="64,250,{rcx-rd/2-6},1670">{kicker}</div>
<div class="head" data-check="64,250,1016,1670">{heads}</div>
<div class="cta" data-check="64,250,1016,1670"><span class="pill">{cta}</span><span class="phone">{phone}</span></div>
<div class="foot" data-check="64,250,1016,1670">{footer}</div>
<div class="concept" data-check="64,20,1016,1900">Concept by Adapt</div>
</div></body></html>"""

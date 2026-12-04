"""Build HTML for a 1080x1350 feed post. Usage from build.py."""
import os
SRC = os.path.dirname(os.path.abspath(__file__))
FONTS = os.path.join(SRC, 'fonts')
NAVY = '#043C5B'      # sampled from his daily flyers
NAVY_DEEP = '#022437' # flyer shadow navy
ORANGE = '#FF5A18'    # sampled from his logo

def fontface():
    faces = []
    for fam, files in (('Oswald', [(500,'Oswald-500'),(600,'Oswald-600'),(700,'Oswald-700')]),
                       ('BarlowC', [(600,'BarlowCondensed-600'),(700,'BarlowCondensed-700'),(800,'BarlowCondensed-800')]),
                       ('Barlow', [(500,'Barlow-500'),(600,'Barlow-600'),(700,'Barlow-700')])):
        for w, f in files:
            faces.append(f"@font-face{{font-family:'{fam}';font-weight:{w};src:url('file://{FONTS}/{f}.ttf');}}")
    return '\n'.join(faces)

def price_html(price):
    # "$14.99" -> $ + 14 + superscript .99 ; "$7" -> $ + 7
    p = price.lstrip('$')
    if '.' in p:
        whole, cents = p.split('.')
        return f'<span class="cur">$</span><span class="whole">{whole}</span><span class="cents">.{cents}</span>'
    return f'<span class="cur">$</span><span class="whole">{p}</span>'

def post_html(photo, day, headline, price, variant='V2', photo_pos='50% 40%', photo_scale=1.0, shift_y=0,
              head_size=104, badge_d=270, whole_size=None, cents_size=None, band_top=1052):
    logo = os.path.join(SRC, 'wicked-eats-logo.png')
    single = '.' not in price
    if whole_size is None:
        whole_size = 168 if single else 118
    if cents_size is None:
        cents_size = 58
    bcx = 1080 - 64 - badge_d/2   # badge centre x (keeps 64px from right edge)
    bcy = band_top                # badge centre sits on the band's top edge
    return f"""<!DOCTYPE html><html><head><meta charset="utf-8"><style>
{fontface()}
*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:1080px;height:1350px;overflow:hidden;background:{NAVY}}}
.post{{position:relative;width:1080px;height:1350px;overflow:hidden}}
.photo{{position:absolute;inset:0;width:1080px;height:1350px;object-fit:cover;object-position:{photo_pos};transform:translateY({-shift_y}px) scale({photo_scale});transform-origin:{photo_pos}}}
.band{{position:absolute;left:0;right:0;top:{band_top}px;bottom:0;background:{NAVY};}}
.band::before{{content:'';position:absolute;left:0;right:0;top:0;height:12px;background:{ORANGE}}}
.band::after{{content:'';position:absolute;left:0;right:0;top:12px;height:5px;background:#fff;opacity:.95}}
.lift{{position:absolute;left:0;right:0;top:{band_top-140}px;height:140px;background:linear-gradient(to bottom,rgba(2,36,55,0),rgba(2,36,55,.38))}}
.day{{position:absolute;left:72px;top:{band_top+62}px;font-family:'BarlowC';font-weight:700;font-size:46px;letter-spacing:.16em;color:{ORANGE};line-height:1;text-transform:uppercase}}
.headline{{position:absolute;left:68px;top:{band_top+118}px;font-family:'Oswald';font-weight:700;font-size:{head_size}px;line-height:1;color:#fff;text-transform:uppercase;letter-spacing:.005em;white-space:nowrap}}
.badge{{position:absolute;width:{badge_d}px;height:{badge_d}px;left:{bcx-badge_d/2}px;top:{bcy-badge_d/2}px;border-radius:50%;background:{ORANGE};border:7px solid #fff;box-shadow:0 10px 28px rgba(0,0,0,.38);display:flex;align-items:center;justify-content:center;color:#fff;font-family:'Oswald';font-weight:700;line-height:1;transform:rotate(-6deg)}}
.badge .cur{{font-size:{int(whole_size*0.46)}px;align-self:flex-start;margin-top:{int(badge_d*0.25)}px;margin-right:2px}}
.badge .whole{{font-size:{whole_size}px;letter-spacing:-.01em}}
.badge .cents{{font-size:{cents_size}px;align-self:flex-start;margin-top:{int(badge_d*0.25)}px;margin-left:1px}}
.logo{{position:absolute;width:214px;left:{bcx-107}px;top:{band_top+168}px}}
.tab{{position:absolute;left:64px;top:0;width:250px;height:132px;background:{NAVY};border-radius:0 0 18px 18px;box-shadow:0 8px 22px rgba(0,0,0,.28);display:flex;align-items:center;justify-content:center}}
.tab::after{{content:'';position:absolute;left:0;right:0;bottom:0;height:8px;background:{ORANGE};border-radius:0 0 18px 18px}}
.tab img{{width:198px;margin-top:-6px}}
.concept{{position:absolute;right:64px;top:44px;font-family:'Barlow';font-weight:600;font-size:27px;color:#fff;background:rgba(2,36,55,.72);padding:7px 18px 9px;border-radius:999px;letter-spacing:.01em;line-height:1}}
</style></head><body><div class="post">
<img class="photo" src="file://{photo}">
<div class="lift"></div>
<div class="band"></div>
<div class="day" data-check="64,0,{bcx-badge_d/2-8},1350">{day}</div>
<div class="headline" data-check="64,0,{1080-64 if variant=='wide' else bcx-badge_d/2+40},1300">{headline}</div>
<div class="badge" data-check="40,0,1040,1350">{price_html(price)}</div>
{('<div class="tab"><img src="file://'+logo+'"></div>') if variant=='V1' else ('<img class="logo" src="file://'+logo+'">')}
<div class="concept" data-check="64,20,1016,1330">Concept by Adapt</div>
</div></body></html>"""

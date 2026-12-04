"""Download the three Google Fonts families the templates use (SIL Open Font License) into ./fonts.
Run once on a fresh clone: python3 get_fonts.py"""
import os, re, urllib.request
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(HERE, 'fonts'); os.makedirs(OUT, exist_ok=True)
FAMILIES = {'Oswald': [500, 600, 700], 'Barlow Condensed': [600, 700, 800], 'Barlow': [500, 600, 700]}
for fam, weights in FAMILIES.items():
    url = 'https://fonts.googleapis.com/css2?family=' + fam.replace(' ', '+') + ':wght@' + ';'.join(map(str, weights))
    css = urllib.request.urlopen(url).read().decode()  # the default client name gets .ttf files
    for w, src in re.findall(r"font-weight:\s*(\d+);.*?src:\s*url\(([^)]+\.ttf)\)", css, re.S):
        dest = os.path.join(OUT, f"{fam.replace(' ', '')}-{w}.ttf")
        open(dest, 'wb').write(urllib.request.urlopen(src).read())
        print('saved', os.path.basename(dest))

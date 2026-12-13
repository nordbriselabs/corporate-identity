# Erzeugt die Produktlogos. Aufruf: python3 brands/generate.py brands <SpaceGrotesk-SemiBold.ttf>
# Benötigt fonttools und JetBrains Mono Medium.
import os, sys
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen

OUT = sys.argv[1]
SG = TTFont(sys.argv[2] if len(sys.argv) > 2 else 'SpaceGrotesk-SemiBold.ttf')
JB = TTFont('/usr/share/fonts/truetype/jetbrains-mono/JetBrainsMono-Medium.ttf')

C = dict(tiefsee='#0E2A47', brise='#138A86', gischt='#5FD3C9', schaum='#E8F4F3', black='#0B0F14', white='#FFFFFF')

def text_path(font, s, size, x, y):
    gs = font.getGlyphSet(); cmap = font.getBestCmap(); upm = font['head'].unitsPerEm
    sc = size / upm; d = []; cx = x
    for ch in s:
        g = cmap[ord(ch)]
        pen = SVGPathPen(gs)
        gs[g].draw(TransformPen(pen, (sc, 0, 0, -sc, cx, y)))
        d.append(pen.getCommands())
        cx += font['hmtx'][g][0] * sc
    return ' '.join(d), cx

def r(v): return round(v, 2)

# --- marks on 120x120 grid, stroke 13, round caps (family rules) ---
def mark_heimro(main, accent):
    return (f'<path d="M22 60 L60 26 L98 60" fill="none" stroke="{main}" stroke-width="13" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<path d="M34 90 C42 78 52 78 60 88 C68 98 78 98 86 86" fill="none" stroke="{accent}" stroke-width="13" stroke-linecap="round"/>')

def mark_ocm(main, accent):
    return (f'<path d="M60 22 A38 38 0 1 0 98 60" fill="none" stroke="{main}" stroke-width="13" stroke-linecap="round"/>'
            f'<circle cx="87" cy="33" r="10" fill="{accent}"/>')

def svg(w, h, title, body):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {r(w)} {h}" width="{round(w)}" height="{h}"><title>{title}</title>{body}</svg>\n'

def wordmark(brand, main, accent):
    x = 178; y = 112
    if brand == 'heimro':
        d, end = text_path(SG, 'heimro', 96, x, y)
        return f'<path d="{d}" fill="{main}"/>', end
    d1, mid = text_path(JB, 'open-', 85, x, y)
    d2, end = text_path(SG, 'clubmanager', 96, mid - 12, y)
    return f'<path d="{d1}" fill="{accent}"/><path d="{d2}" fill="{main}"/>', end

BRANDS = {'heimro': ('Heimro', mark_heimro), 'open-clubmanager': ('open-clubmanager', mark_ocm)}
for slug, (title, mk) in BRANDS.items():
    d = os.path.join(OUT, slug); os.makedirs(d, exist_ok=True)
    def w(name, s):
        open(os.path.join(d, name), 'w').write(s)
    w('mark-color.svg', svg(120, 120, title, mk(C['tiefsee'], C['brise'])))
    w('mark-negative.svg', svg(120, 120, title, mk(C['schaum'], C['gischt'])))
    w('mark-black.svg', svg(120, 120, title, mk(C['black'], C['black'])))
    w('mark-white.svg', svg(120, 120, title, mk(C['white'], C['white'])))
    w('app-icon.svg', svg(512, 512, title, f'<rect width="512" height="512" rx="118" fill="{C["tiefsee"]}"/><g transform="translate(76 76) scale(3)">{mk(C["schaum"], C["gischt"])}</g>'))
    for name, main, acc, bg in [('lockup-color.svg', C['tiefsee'], C['brise'], None), ('lockup-negative.svg', C['schaum'], C['gischt'], C['tiefsee'])]:
        wm, end = wordmark(slug, main, acc)
        W = end + 32
        body = (f'<rect width="{r(W)}" height="160" fill="{bg}"/>' if bg else '') + f'<g transform="translate(10 10) scale(1.1667)">{mk(main, acc)}</g>' + wm
        w(name, svg(W, 160, title, body))
print('ok')

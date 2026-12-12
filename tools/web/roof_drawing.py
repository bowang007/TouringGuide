#!/usr/bin/env python3
"""Regenerate the Design sheet's roof drawing, assets/design/roof.svg (the picture of the view `roof`).

  python3 tools/web/roof_drawing.py              # writes the file when its bytes change
  python3 tools/web/roof_drawing.py --check      # exit 1 when the file is out of date; writes nothing
  python3 tools/web/roof_drawing.py --out FILE [--lines LINES.json]

A plan of the roof as the model builds it and as the architect's sheet A2.0 draws it (sizes/lastEdition.pdf of
09 DEC 2026, the owner's twentieth round; until then sizes/latestDesign.pdf, the nineteenth): the hip roof over the
main house, its west and east planes carried on to the street gables of the bedroom wing and of the garage, the
two short planes between the main hip and the garage's ridge, the foyer's raised roof with its gable over the
front door, every ridge, hip and valley, the eaves and rakes, the walls' outer faces under the roof (dashed; the
Bedroom 3 bay among them), the four skylights (frame and glass) and the chimney.

Twentieth round: the foyer roof's street end is a gable (it was a hip): its two planes and its ridge run on to a
rake 2'-0" in front of the door wall, so the drawing has no foyer hips and no street plane any more. The wing's
street rake stands 2'-0" in front of the wing's gable (it was 1'-0"), which is 6 in in front of the bay: the
whole bay, flat top and all, lies under the wing's roof and shows as part of the dashed walls only. The legend
says both and no longer has a line for the bay's flat top.

Every number comes from the model's own modules, read without Blender: tools/render/bl/roof.py (the eave and rake
lines, the points where planes meet, PLANES = each plane's outline, the chimney, the bay's outline, pitch, overhang,
ridge heights) and tools/render/bl/revision_spec.py (V19_SKYLIGHTS: frame and well of each skylight). Nothing is
typed here but the sheet's two printed roof heights (SHEET_HEIGHTS), which are checked against the model's. Run
the tool after a change to the roof or to a skylight, like tools/web/dimension_plan.py after a change to the plan.

What is seen from above. The foyer's roof lies over the roofs beside it: its eaves stand 1'-6" outside the foyer's
walls and cover the lower ends of the wing's and the garage's valleys, the upper ends of the two 6 in eaves beside
the entry recess, and the lower roofs' edges at the foyer's walls. A valley, an eave and a plane are drawn as far
as they are seen. The wing's roof covers the bay. The main roof's west and east
planes are one plane each from the rear eave to the street; the colour of the wing and of the garage fades in on
them (a gradient, not a line: the roof has no joint there).

--lines writes what is drawn (plan feet: x west to east, z rear to street) as JSON, for a check against the built
roof: planes with their equations y = c + ax x + az z, ridges, hips, valleys with the two planes that meet in
each, the outlines (eaves, rakes), skylights, chimney, the bay's outline and walls. The nineteenth round's check
cast rays straight down on house_v19.blend on a 0.02 ft grid and tested the drawing against the built surfaces
alone: every
built plane fitted (pitch, flatness), the drawing painted as a map of planes against the map of the built planes,
every drawn ridge, hip and valley against the line where its two built planes meet (crest or trough, seen as far
as drawn), a cap or a flashing on every drawn line and none elsewhere, the built surface's step on every drawn
eave, rake and outline, the built outline against the drawn one, skylights, chimney, bay top, and the dashed
walls against the model's section. 98 rows, none failed, the largest distance 0.023 ft.
"""
import argparse
import json
import os
import sys
from pathlib import Path

HERE = os.path.dirname(os.path.abspath(__file__))
sys.dont_write_bytecode = True      # keep tools/ free of __pycache__
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, '..', 'render'))
import sitedata  # noqa: E402
from bl import revision_spec as RV  # noqa: E402  (plain Python outside Blender)
from bl import roof as F  # noqa: E402            (plain Python outside Blender)

OUT = 'assets/design/roof.svg'
MAIN, WING, GAR, ENTRY, INK, LINE = '#dde2d8', '#9bb0a0', '#c6cfc0', '#cdb595', '#244b3b', '#586a60'
VALLEY, WALL, GLASS, GLASS_LINE, BRICK = '#a8673d', '#7a857d', '#eef6f8', '#5f8f96', '#efece4'
S_ = 9.2                            # px per foot; the sheet is 1200 x 700 like the stills' frame
X0, Y0 = 56.0, 70.0                 # the page place of the roof's north-west eave corner
# The two roof heights sheet A3.0 prints. A ridge the model holds to 1/8 in of one of them is labelled with the
# sheet's string, as the Design text does (the garage's ridge is 12.3806 ft, 1/16 in over the printed 12'-4 1/2").
SHEET_HEIGHTS = (14.0 + 7.0 / 12.0, 12.0 + 4.5 / 12.0)
SKY_NAMES = {'W20': 'primary bathroom', 'W21': 'dining area', 'W22': 'foyer, east', 'W23': 'foyer, west'}


def ft(v):
    """Feet-inches to the nearest 1/8 inch; same output as the page's ft()."""
    n = round(v * 96)
    return '%d′%d%s″' % (n // 96, n % 96 // 8, ['', '⅛', '¼', '⅜', '½', '⅝', '¾', '⅞'][n % 8])


def height(v):
    """A roof height as the sheet prints it when the model holds that string to 1/8 in, else to the nearest 1/8."""
    for s in SHEET_HEIGHTS:
        if abs(v - s) <= 0.125 / 12.0 + 1e-9:
            return ft(s)
    return ft(v)


def on_line(a, b, x=None, z=None):
    """The point of the line a -> b at the given x or z."""
    t = (x - a[0]) / (b[0] - a[0]) if x is not None else (z - a[1]) / (b[1] - a[1])
    return (a[0] + t * (b[0] - a[0]), a[1] + t * (b[1] - a[1]))


def geometry():
    """What the drawing shows, in plan feet (x west -> east, z rear -> street)."""
    ex0, ex1 = F.ENTRY_X            # the foyer roof's side eaves: what lies under that roof is not seen
    fw, fe = (ex0, F.ENTRY_FRONT), (ex1, F.ENTRY_FRONT)
    nw, ne = (F.XW_E, F.ZN_E), (F.XE_E, F.ZN_E)
    wing_end, gar_end = (F.WING_X, F.ZW_R), (F.GAR_X, F.ZG_R)
    A, B, C, D = F.BAY_OUT          # the bay's stucco, outer corners: the whole bay lies under the wing's roof
    ridge_end = (F.ENTRY_C, F.ENTRY_FRONT)      # the foyer ridge's street end, on the rake over the front door
    if not (F.ZW_R > max(B[1], C[1]) and abs(A[0] - F.XW_OUT) < 1e-6 and abs(D[0] - F.X_REC_W) < 1e-6):
        raise SystemExit('bl/roof.py: the bay no longer lies under the wing\'s roof from side wall to side wall; '
                         'its top has to be drawn and named in the legend again (tools/web/roof_drawing.py)')
    xi, xw, xo = F.CH_X
    z0, z1 = F.CH_Z
    r = F.CH_RIM
    sky = {k: {'frame': list(s['frame']), 'glass': list(s['well']), 'name': SKY_NAMES.get(k, k)}
           for k, s in sorted(RV.V19_SKYLIGHTS.items())}
    return {
        # bl/roof.PLANES in its order: the foyer's two come last and lie over the others
        'planes': {name.split()[0]: [tuple(p) for p in poly] for name, (pl, poly) in F.PLANES.items()},
        'fill': {'N': MAIN, 'W': MAIN, 'E': MAIN, 'S': MAIN, 'WB': MAIN, 'SB': MAIN, 'GW': GAR, 'WE': WING,
                 'EnW': ENTRY, 'EnE': ENTRY},
        # the same lines as bl/roof.caps() covers with ridge and hip caps and with valley flashing: name ->
        # (from, to, the two planes that meet there)
        'ridges': {'main': (F.M1, F.M2, 'N', 'S'), 'wing': (F.A_W, wing_end, 'W', 'WE'),
                   'garage': (F.B3, gar_end, 'GW', 'E'), 'short': (F.B1, F.B2, 'WB', 'E'),
                   'foyer': (F.TP, ridge_end, 'EnW', 'EnE')},
        'hips': {'north-west': (nw, F.M1, 'N', 'W'), 'north-east': (ne, F.M2, 'N', 'E'),
                 'south-west': (F.M1, F.A_W, 'W', 'S'), 'south-east': (F.M2, F.B1, 'S', 'E'),
                 'garage': (F.B2, F.B3, 'SB', 'E'), 'short': (F.B2, F.T2, 'WB', 'SB')},
        # a valley of the lower roofs ends, for the eye, under the foyer roof's eave
        'valleys': {'wing': (F.A_W, on_line(F.A_W, F.R_W, x=ex0), 'S', 'WE'), 'short': (F.B1, F.T1, 'S', 'WB'),
                    'garage': (F.B3, on_line(F.B3, F.C_E, x=ex1), 'SB', 'GW'),
                    'foyer west': (F.TP, F.V_W, 'S', 'EnW'), 'foyer east': (F.TP, F.T1, 'S', 'EnE'),
                    'foyer short west': (F.T1, F.T2, 'EnE', 'WB'), 'foyer short south': (F.T2, F.T3, 'EnE', 'SB')},
        # eaves and rakes as far as they are seen: the lower roofs' outline (it runs along the foyer roof's street
        # rake between the two 6 in eaves, and is broken where the chimney stands in it), then the foyer roof's
        # (its west eave, the rake over the front door, its east eave)
        'edges': [[(F.XE_E, z0), ne, nw, (F.XW_E, F.ZW_R), (F.XWR_E, F.ZW_R), (F.XWR_E, F.ENTRY_FRONT)],
                  [(F.XGR_E, F.ENTRY_FRONT), (F.XGR_E, F.ZG_R), (F.XE_E, F.ZG_R), (F.XE_E, z1)],
                  [F.V_W, fw, fe, F.T3]],
        'skylights': sky,
        'chimney': {'outer': [xi, xo, z0, z1], 'inner': [xi + r, xo - r, z0 + r, z1 - r]},
        # the bay's outline (its stucco); nothing of it is seen from above
        'bay': {'outline': [A, B, C, D], 'seen': []},
        # the walls' outer faces (the stucco's on the street faces), round the house with the recess and the bay,
        # whose canted walls start on the wing's two side faces (D and A)
        'walls': [(F.XW_OUT, F.ZN_OUT), (F.XE_OUT, F.ZN_OUT), (F.XE_OUT, F.Z_GAR_FACE), (F.X_REC_E, F.Z_GAR_FACE),
                  (F.X_REC_E, F.Z_ENTRY_OUT), (F.X_REC_W, F.Z_ENTRY_OUT), D, C, B, A],
        # where the wing's and the garage's colour fades in on the two long planes: (plane, from z, to z, colour)
        'fades': [('W', F.A_W[1], F.ZS_E, WING), ('E', F.B3[1], F.C_E[1], GAR)],
    }


def X(x):
    return X0 + (x - F.XW_E) * S_


def Y(z):
    return Y0 + (z - F.ZN_E) * S_


def pts(poly):
    return ' '.join('%.2f,%.2f' % (X(p[0]), Y(p[1])) for p in poly)


def build():
    """The drawing as one line of SVG."""
    g = geometry()
    o = ['<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="700" viewBox="0 0 1200 700">', '<defs>']
    for pl, za, zb, colour in g['fades']:
        o.append('<linearGradient id="fade%s" gradientUnits="userSpaceOnUse" x1="0" y1="%.2f" x2="0" y2="%.2f">'
                 '<stop offset="0" stop-color="%s" stop-opacity="0"/><stop offset="1" stop-color="%s" stop-opacity=".9"/>'
                 '</linearGradient>' % (pl, Y(za), Y(zb), colour, colour))
    o += ['</defs>', '<rect width="1200" height="700" fill="#f8f6ee"/>',
          '<text x="52" y="40" font-family="Arial" font-size="21" fill="%s">Roof plan · %g in 12</text>'
          % (INK, F.P * 12)]
    # the planes, the foyer's two last (the bay lies under the wing's: it is drawn with the walls, dashed)
    fades = {pl: (za, zb) for pl, za, zb, _ in g['fades']}
    for k, poly in g['planes'].items():
        o.append('<polygon points="%s" fill="%s"/>' % (pts(poly), g['fill'][k]))
        if k in fades:
            o.append('<polygon points="%s" fill="url(#fade%s)"/>' % (pts(poly), k))
    o.append('<polygon points="%s" fill="none" stroke="%s" stroke-width="1" stroke-dasharray="5 4"/>' % (pts(g['walls']), WALL))
    for line in g['edges']:
        o.append('<polyline points="%s" fill="none" stroke="%s" stroke-width="1.6" stroke-linejoin="round"/>' % (pts(line), LINE))
    for kind, colour, width in (('hips', LINE, 1.4), ('valleys', VALLEY, 2.2), ('ridges', INK, 2.6)):
        for a, b, _pa, _pb in g[kind].values():
            o.append('<line x1="%.2f" y1="%.2f" x2="%.2f" y2="%.2f" stroke="%s" stroke-width="%s" stroke-linecap="round"/>'
                     % (X(a[0]), Y(a[1]), X(b[0]), Y(b[1]), colour, width))

    def rect(q, fill, stroke, width=1.2):
        x0, x1, z0, z1 = q
        o.append('<rect x="%.2f" y="%.2f" width="%.2f" height="%.2f" fill="%s" stroke="%s" stroke-width="%s"/>' % (
            X(x0), Y(z0), (x1 - x0) * S_, (z1 - z0) * S_, fill, stroke, width))
    for s in g['skylights'].values():
        rect(s['frame'], '#ffffff', GLASS_LINE)
        rect(s['glass'], GLASS, GLASS_LINE, 0.8)
    rect(g['chimney']['outer'], BRICK, LINE, 1.4)
    rect(g['chimney']['inner'], '#d9d5cb', LINE, 0.8)

    def label(x, z, s, size=11, weight=700, fill='#1f3a2f', dy=0.0):
        o.append('<text x="%.1f" y="%.1f" text-anchor="middle" font-family="Arial" font-size="%d" font-weight="%d" '
                 'fill="%s">%s</text>' % (X(x), Y(z) + dy, size, weight, fill, s))
    mid = (F.M1[0] + F.M2[0]) / 2
    label(mid, F.ZR - 6.2, 'MAIN HOUSE')
    label(mid, F.ZR - 6.2, 'ridge %s' % height(F.MAIN_Y), 10, 400, dy=13)
    west = (F.XW_E + F.WING_X) / 2      # the names stand on the planes, clear of the ridges and the skylights
    label(west, 36.5, 'BEDROOM', 10)
    label(west, 36.5, 'WING', 10, dy=12)
    label(west, 36.5, 'ridge %s' % height(F.WING_Y), 10, 400, dy=25)
    east = (F.GAR_X + F.XE_E) / 2
    label(east, 40.5, 'GARAGE')
    label(east, 40.5, 'ridge %s' % height(F.GAR_Y), 10, 400, dy=13)
    foyer = (F.ENTRY_C + F.ENTRY_X[1]) / 2          # on the foyer roof's east plane, between the ridge and the eave
    label(foyer, 31.0, 'FOYER', 10)
    label(foyer, 31.0, 'ridge', 10, 400, dy=12)
    label(foyer, 31.0, height(F.ENTRY_Y), 10, 400, dy=24)
    o.append('<text x="%.1f" y="%.1f" font-family="Arial" font-size="9" fill="#1f3a2f">chimney</text>'
             % (X(F.CH_X[2]) + 5, Y((F.CH_Z[0] + F.CH_Z[1]) / 2) + 3))      # beside it, outside the roof
    label((F.XW_E + F.XE_E) / 2, max(F.ZG_R, F.ZW_R) + 3.4, 'FRONT / STREET', 12, 400, '#586a60')

    def text(x, y, s, size=15, fill='#2b3a33', weight=400):
        o.append('<text x="%d" y="%d" font-family="Arial" font-size="%d" font-weight="%d" fill="%s">%s</text>'
                 % (x, y, size, weight, fill, s))
    tx = 570
    text(tx, 100, 'The roof as the architect draws it.', 26, INK)
    text(tx, 134, 'Charcoal shingles on planes of %g in 12; eaves %s outside the walls.' % (F.P * 12, ft(F.OVH)))
    text(tx, 158, 'A hip roof over the main house, ridge %s above the floor.' % height(F.MAIN_Y))
    o.append('<rect x="%d" y="186" width="16" height="16" fill="%s"/>' % (tx, WING))
    text(tx + 28, 200, 'Gable roof over Bedrooms 3 and 4, ridge %s' % height(F.WING_Y), 18, INK)
    text(tx + 28, 224, 'Its west plane is the main roof\'s west plane, carried to the street.')
    # (twentieth round: the wing's street edge stands further out than the eaves, over the bay)
    text(tx + 28, 248, 'Its street edge stands %s in front of the gable wall, over the Bedroom 3 bay.' % ft(F.OVH_WING))
    o.append('<rect x="%d" y="274" width="16" height="16" fill="%s"/>' % (tx, GAR))
    text(tx + 28, 288, 'Gable roof over the garage, ridge %s' % height(F.GAR_Y), 18, INK)
    text(tx + 28, 312, 'Its east plane is the main roof\'s east plane, carried to the street.')
    o.append('<rect x="%d" y="338" width="16" height="16" fill="%s"/>' % (tx, ENTRY))
    text(tx + 28, 352, 'Raised roof over the foyer, ridge %s' % height(F.ENTRY_Y), 18, INK)
    # (twentieth round: a gable over the front door, where the nineteenth round's roof was hipped)
    text(tx + 28, 376, 'A gable over the front door: its edge stands %s in front of the door wall.' % ft(F.ENTRY_RAKE))
    text(tx + 28, 400, 'Its side eaves stand %s outside the foyer\'s walls.' % ft(F.ENTRY_OVH))
    o.append('<line x1="%d" y1="436" x2="%d" y2="436" stroke="%s" stroke-width="2.6"/>' % (tx, tx + 26, INK))
    text(tx + 40, 441, 'Ridges')
    o.append('<line x1="%d" y1="436" x2="%d" y2="436" stroke="%s" stroke-width="1.4"/>' % (tx + 120, tx + 146, LINE))
    text(tx + 160, 441, 'Hips, eaves and rakes')
    o.append('<line x1="%d" y1="436" x2="%d" y2="436" stroke="%s" stroke-width="2.2"/>' % (tx + 350, tx + 376, VALLEY))
    text(tx + 390, 441, 'Valleys')
    o.append('<rect x="%d" y="461" width="22" height="14" fill="#ffffff" stroke="%s" stroke-width="1.2"/>' % (tx, GLASS_LINE))
    o.append('<rect x="%d" y="464" width="16" height="8" fill="%s" stroke="%s" stroke-width=".8"/>' % (tx + 3, GLASS, GLASS_LINE))
    names = [s['name'] for s in g['skylights'].values()]
    foyer = [n for n in names if n.startswith('foyer')]
    others = [n for n in names if not n.startswith('foyer')]
    text(tx + 40, 474, '%s skylights: %s' % ({2: 'Two', 3: 'Three', 4: 'Four', 5: 'Five'}.get(len(names), str(len(names))),
                                             ', '.join(others + (['foyer (two)'] if len(foyer) == 2 else foyer))))
    o.append('<rect x="%d" y="494" width="22" height="14" fill="%s" stroke="%s" stroke-width="1.4"/>' % (tx, BRICK, LINE))
    text(tx + 40, 507, 'Chimney in painted brick, top %s above the floor' % ft(F.CH_TOP))
    # (the nineteenth round's line "Flat top of the Bedroom 3 bay" stood here: the top lies under the wing's roof)
    o.append('<line x1="%d" y1="535" x2="%d" y2="535" stroke="%s" stroke-width="1" stroke-dasharray="5 4"/>' % (tx, tx + 26, WALL))
    text(tx + 40, 540, 'Outside faces of the walls under the roof, with the bay')
    text(tx, 592, 'ROOF AS ON SHEETS A2.0 AND A3.0 · DEC 9 2026 · NOT A FRAMING PLAN', 12, '#6b665c')
    text(tx, 616, 'A model of the drawn roof. Framing, loads and drainage are the architect\'s.', 12, '#6b665c')
    o.append('</svg>')
    return ''.join(o) + '\n'


def lines():
    """The drawn geometry as plain data (plan feet), for a check against the built roof."""
    g = geometry()

    def seg(d):
        return {k: {'a': list(a), 'b': list(b), 'planes': [pa, pb]} for k, (a, b, pa, pb) in d.items()}
    return {'pitch': F.P, 'foyer_pitch': F.PF, 'overhang': F.OVH, 'foyer_overhang': F.ENTRY_OVH,
            'wing_rake': F.OVH_WING, 'foyer_rake': F.ENTRY_RAKE,
            'eave_y': F.EAVE_Y, 'foyer_eave_y': F.ENTRY_EAVE_Y,
            'planes': {k: [list(p) for p in v] for k, v in g['planes'].items()},
            'equation': {k: list(F.PL[k]) for k in g['planes']},
            'ridges': seg(g['ridges']), 'hips': seg(g['hips']), 'valleys': seg(g['valleys']),
            'edges': [[list(p) for p in line] for line in g['edges']],
            'skylights': {k: {'frame': s['frame'], 'glass': s['glass']} for k, s in g['skylights'].items()},
            'chimney': g['chimney'], 'bay': {k: [list(p) for p in v] for k, v in g['bay'].items()},
            'walls': [list(p) for p in g['walls']],
            'heights': {'main': F.MAIN_Y, 'garage': F.GAR_Y, 'wing': F.WING_Y, 'short': F.SHORT_Y, 'foyer': F.ENTRY_Y,
                        'chimney': F.CH_TOP, 'bay': F.BAY_TOP_Y},
            'labels': {'main': height(F.MAIN_Y), 'garage': height(F.GAR_Y), 'wing': height(F.WING_Y),
                       'foyer': height(F.ENTRY_Y)},
            'scale': {'px_per_ft': S_, 'x0': X0 - F.XW_E * S_, 'y0': Y0 - F.ZN_E * S_}}


def main():
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('--out', default=str(sitedata.site_root() / OUT))
    ap.add_argument('--check', action='store_true', help='report whether the file is up to date; write nothing')
    ap.add_argument('--lines', metavar='JSON', help='also write the drawn geometry (plan feet) to this file')
    a = ap.parse_args()
    svg, out = build(), Path(a.out)
    if a.lines:
        with open(a.lines, 'w', encoding='utf-8') as f:
            json.dump(lines(), f, indent=1)
    if a.check:
        stale = not out.exists() or out.read_text(encoding='utf-8') != svg
        if stale:
            print('out of date:', out)
        return 1 if stale else 0
    print('wrote %s (%d bytes of SVG)' % (out, len(svg)) if sitedata.write_text(out, svg) else 'up to date')
    return 0


if __name__ == '__main__':
    sys.exit(main())

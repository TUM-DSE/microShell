"""µShell overview figure and logo.

    python3 make_overview.py    # writes ushell_{ov,logo}_{light,dark}.svg next to this script
"""
import os
import sys

OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.abspath(__file__))

THEME = {
    'light': dict(ink='#17202a', muted='#5a6875', line='#c6cfd6', card='#ffffff', board='#f3f5f6',
                  v_fill='#e2f2f1', v_line='#0f7b78', s_fill='#fbeee2', s_line='#b45c12',
                  st_fill='#f1e9fa', st_line='#7a3fb8', sig='#b8336a'),
    'dark': dict(ink='#e4eaee', muted='#93a1ad', line='#34414c', card='#1a2229', board='#11171c',
                 v_fill='#15302f', v_line='#4cc2bd', s_fill='#33241a', s_line='#f0a160',
                 st_fill='#2a2138', st_line='#b98bf0', sig='#f07fa8'),
}

SANS = '"Source Sans 3","Segoe UI",system-ui,-apple-system,Helvetica,Arial,sans-serif'
HEAD = '"Archivo","Helvetica Neue",Arial,sans-serif'

ALT = ('µShell, drawn as the path of one request. An application on the host is a dataflow graph of modules A, B and C, '
       'managed by µShell OS. On the FPGA the request enters through the PCIe bridge, and the secure data interconnect '
       'carries it to each module in its own vFPGA and on to the next, checking capabilities on every hop, and returns '
       'it to the host only after the last module. The layer underneath comes from Coyote.')


def overview(t):
    o = []
    A = o.append
    W, H = 930, 330
    A(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" role="img" aria-label="{ALT}">')
    A('<style>'
      f'text{{font-family:{SANS};fill:{t["ink"]};font-size:15px}}'
      f'.h{{font-family:{HEAD};font-weight:700;font-size:19px}}'
      f'.k{{font-family:{HEAD};font-weight:700;font-size:16px}}'
      f'.n{{font-family:{HEAD};font-weight:700;font-size:13px}}'
      f'.card{{fill:{t["card"]};stroke:{t["line"]};stroke-width:1.2}}'
      f'.in{{fill:{t["board"]};stroke:{t["line"]};stroke-width:1.1}}'
      f'.vb{{fill:{t["v_fill"]};stroke:{t["v_line"]};stroke-width:1.3}}'
      f'.sb{{fill:{t["s_fill"]};stroke:{t["s_line"]};stroke-width:1.3}}'
      f'.stb{{fill:{t["st_fill"]};stroke:{t["st_line"]};stroke-width:1.3}}'
      f'.sec{{fill:{t["card"]};stroke:{t["s_line"]};stroke-width:1.4}}'
      f'.sig{{fill:none;stroke:{t["sig"]};stroke-width:3;stroke-linejoin:round;stroke-linecap:round}}'
      f'.e{{fill:none;stroke:{t["v_line"]};stroke-width:1.6}}'
      f'.nd{{fill:{t["v_fill"]};stroke:{t["v_line"]};stroke-width:1.4}}.dot{{fill:{t["v_line"]}}}'
      '</style>')
    A('<defs><marker id="ah" viewBox="0 0 10 10" refX="7" refY="5" markerWidth="4.5" markerHeight="4.5" orient="auto">'
      f'<path d="M0,0 L10,5 L0,10 z" fill="{t["sig"]}"/></marker></defs>')

    def rect(x, y, w, h, cls, rx=8):
        A(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" class="{cls}"/>')

    def text(x, y, s, cls='', anchor='start'):
        c = f' class="{cls}"' if cls else ''
        A(f'<text x="{x}" y="{y}" text-anchor="{anchor}"{c}>{s}</text>')

    X0, X1 = 216, 920                 # bands
    VY, VH = 10, 84                   # vFPGAs
    SY, SH = 114, 150                 # µShell
    TY, TH = 280, 40                  # Coyote base
    rect(X0, VY, X1 - X0, VH, 'vb', 12)
    rect(X0, SY, X1 - X0, SH, 'sb', 12)
    rect(10, TY, X1 - 10, TH, 'stb', 12)
    text(X0 + 20, VY + VH / 2 + 6.5, 'vFPGAs', 'h')
    text(X0 + 20, SY + 29, 'µShell', 'h')
    text(26, TY + TH / 2 + 6.5, 'Coyote base', 'h')

    # modules, one per vFPGA
    C = [470, 650, 830]
    KW, KH, KY = 130, 44, VY + 20
    for c, name in zip(C, 'ABC'):
        rect(c - KW / 2, KY, KW, KH, 'card')
        text(c, KY + KH / 2 + 5.5, f'Module {name}', 'k', 'middle')

    # the secure data interconnect: one wide card under all modules
    WX0, WX1 = C[0] - 80, C[2] + 70
    WY, WH = SY + 40, 56
    rect(WX0, WY, WX1 - WX0, WH, 'sec')
    py = WY + 18                      # the lane the request goes in on
    yr = WY + WH + 22                 # and the one it returns on
    tx, ty = (C[0] + C[2]) / 2 + 11, WY + 42
    text(tx, ty, 'Secure data interconnect', 'k', 'middle')
    lx, ly = tx - 119, ty - 10
    A(f'<rect x="{lx}" y="{ly}" width="13" height="10" rx="2" fill="{t["s_line"]}"/>'
      f'<path d="M{lx + 3},{ly} v-3 a3.5,3.5 0 0 1 7,0 v3" fill="none" stroke="{t["s_line"]}" stroke-width="1.9"/>')

    # the host: an application and µShell OS
    EX, EW = 10, 194
    rect(EX, VY, EW, SY + SH - VY, 'card', 10)
    text(EX + 16, VY + 30, 'Host', 'h')
    ax, ay, aw, ah = EX + 12, VY + 44, EW - 24, 80
    rect(ax, ay, aw, ah, 'in')
    text(ax + 14, ay + 26, 'Application', 'k')
    gy, gx = ay + 54, [ax + 16, ax + 48, ax + 85, ax + 122, ax + 154]
    A(f'<path d="M{gx[0]},{gy} H{gx[4]}" class="e"/>')
    for x in (gx[0], gx[4]):
        A(f'<circle cx="{x}" cy="{gy}" r="4" class="dot"/>')
    for x, n in zip(gx[1:4], 'ABC'):
        A(f'<circle cx="{x}" cy="{gy}" r="13" class="nd"/>')
        text(x, gy + 4.5, n, 'n', 'middle')
    oy, oh = py - 24, yr - py + 48
    rect(ax, oy, aw, oh, 'stb')
    text(ax + 14, (py + yr) / 2 + 5.5, 'µShell OS', 'k')

    # the request: one line, one arrowhead where it returns to the host
    d, top = 22, KY + KH
    p = f'M{ax + aw},{py} H{C[0] - d} V{top}'
    for a_, b_ in ((0, 1), (1, 2)):
        p += f' M{C[a_] + d},{top} V{py} H{C[b_] - d} V{top}'
    A(f'<path d="{p}" class="sig"/>')
    A(f'<path d="M{C[2] + d},{top} V{yr} H{ax + aw + 6}" class="sig" marker-end="url(#ah)"/>')

    # the PCIe bridge: everything to and from the host passes it
    GX, GW = X0 + 20, 118
    rect(GX, py - 18, GW, yr - py + 36, 'card')
    text(GX + GW / 2, (py + yr) / 2 + 5.5, 'PCIe bridge', 'k', 'middle')
    for y in (py, yr):
        A(f'<path d="M{GX},{y} H{GX + GW}" class="sig" opacity="0.28"/>')

    A('</svg>')
    return '\n'.join(o)


def logo(t):
    o = []
    A = o.append
    A(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 470 124" role="img" aria-label="µShell">')
    s, g, x0, y0 = 44, 10, 10, 13
    cx = lambda i: x0 + i * (s + g) + s / 2
    for i, j, col, op in ((0, 0, t['v_line'], 1), (1, 0, t['v_line'], .45), (0, 1, t['v_line'], .45), (1, 1, t['s_line'], 1)):
        A(f'<rect x="{x0 + i * (s + g)}" y="{y0 + j * (s + g)}" width="{s}" height="{s}" rx="9" fill="{col}" opacity="{op}"/>')
    A(f'<path d="M{cx(0)},{y0 + s / 2} L{cx(1)},{y0 + s + g + s / 2}" stroke="{t["card"]}" stroke-width="5" stroke-linecap="round"/>')
    for i in (0, 1):
        A(f'<circle cx="{cx(i)}" cy="{y0 + i * (s + g) + s / 2}" r="7" fill="{t["card"]}"/>')
    A(f'<text x="134" y="94" font-family=\'{HEAD}\' font-size="88" font-weight="700" letter-spacing="-2" fill="{t["ink"]}">'
      f'<tspan fill="{t["s_line"]}">µ</tspan>Shell</text>')
    A('</svg>')
    return '\n'.join(o)


for name, t in THEME.items():
    open(f'{OUT}/ushell_ov_{name}.svg', 'w').write(overview(t))
    open(f'{OUT}/ushell_logo_{name}.svg', 'w').write(logo(t))

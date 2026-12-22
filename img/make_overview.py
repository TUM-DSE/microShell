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

ALT = ('µShell, drawn as the path of one request. Data from the host passes the memory gateway, enters the stream '
       'switch, goes up into a module in its own vFPGA, comes back to the switch and on to the next module, and '
       'returns to the host only after the last one. Every hop between the switch and a module passes a capability '
       'check. The layer underneath, with the vFPGA regions, MMU and driver, comes from Coyote.')


def overview(t):
    o = []
    A = o.append
    W, H = 930, 400
    A(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" role="img" aria-label="{ALT}">')
    A('<style>'
      f'text{{font-family:{SANS};fill:{t["ink"]};font-size:15px}}'
      f'.h{{font-family:{HEAD};font-weight:700;font-size:19px}}'
      f'.k{{font-family:{HEAD};font-weight:700;font-size:16px}}'
      f'.m{{fill:{t["muted"]};font-size:14px}}'
      f'.sig-t{{fill:{t["sig"]};font-size:14px;font-weight:600}}'
      f'.card{{fill:{t["card"]};stroke:{t["line"]};stroke-width:1.2}}'
      f'.vb{{fill:{t["v_fill"]};stroke:{t["v_line"]};stroke-width:1.3}}'
      f'.sb{{fill:{t["s_fill"]};stroke:{t["s_line"]};stroke-width:1.3}}'
      f'.stb{{fill:{t["st_fill"]};stroke:{t["st_line"]};stroke-width:1.3}}'
      f'.sig{{fill:none;stroke:{t["sig"]};stroke-width:3;stroke-linejoin:round;stroke-linecap:round}}'
      f'.pill{{fill:{t["card"]};stroke:{t["s_line"]};stroke-width:1.2}}'
      f'.pt{{font-size:13px;font-weight:600;fill:{t["s_line"]}}}'
      f'.icon{{fill:{t["board"]};stroke:{t["line"]};stroke-width:1.1}}'
      f'.g{{fill:none;stroke:{t["sig"]};stroke-width:2.2;stroke-linecap:round}}.gd{{fill:{t["sig"]}}}'
      f'.bar{{fill:{t["muted"]}}}'
      '</style>')
    A('<defs><marker id="ah" viewBox="0 0 10 10" refX="7" refY="5" markerWidth="4.5" markerHeight="4.5" orient="auto">'
      f'<path d="M0,0 L10,5 L0,10 z" fill="{t["sig"]}"/></marker></defs>')

    def rect(x, y, w, h, cls, rx=8):
        A(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" class="{cls}"/>')

    def text(x, y, s, cls='', anchor='start'):
        c = f' class="{cls}"' if cls else ''
        A(f'<text x="{x}" y="{y}" text-anchor="{anchor}"{c}>{s}</text>')

    X0, X1 = 216, 920                 # bands
    VY, VH = 10, 110                  # vFPGAs
    SY, SH = 160, 156                 # µShell
    TY, TH = 332, 58                  # Coyote base
    rect(X0, VY, X1 - X0, VH, 'vb', 12)
    rect(X0, SY, X1 - X0, SH, 'sb', 12)
    rect(X0, TY, X1 - X0, TH, 'stb', 12)

    text(X0 + 20, VY + 32, 'vFPGAs', 'h')
    text(X0 + 20, VY + 53, 'one module each', 'm')
    text(X0 + 20, SY + 32, 'µShell', 'h')
    text(X0 + 20, TY + 25, 'Coyote base', 'h')
    text(X0 + 20, TY + 45, 'vFPGA regions · MMU · driver', 'm')

    # modules, one column each
    C = [470, 650, 830]
    KW, KH, KY = 130, 46, VY + 40
    for c, name in zip(C, ('Module A', 'Module B', 'Module C')):
        rect(c - KW / 2, KY, KW, KH, 'card')
        text(c, KY + KH / 2 + 5.5, name, 'k', 'middle')

    # the stream switch: one wide card under all modules
    WX0, WX1 = C[0] - 80, C[2] + 70
    WY, WH = SY + 30, 62
    rect(WX0, WY, WX1 - WX0, WH, 'card')
    text((C[0] + C[1]) / 2, WY + 26, 'Stream switch', 'k', 'middle')
    py = WY + 44                      # the lane the request goes in on
    yr = py + 52                      # and the one it returns on

    # the host
    EX, EW = 10, 194
    EY, EH = py - 58, yr - py + 104
    rect(EX, EY, EW, EH, 'card', 10)
    rect(EX + 14, EY + 16, 42, 42, 'icon', 7)
    gx, gy = EX + 22, EY + 37
    A(f'<path d="M{gx},{gy} L{gx + 13},{gy - 9} L{gx + 26},{gy} M{gx},{gy} L{gx + 13},{gy + 9} L{gx + 26},{gy}" class="g"/>')
    for dx, dy in ((0, 0), (13, -9), (13, 9), (26, 0)):
        A(f'<circle cx="{gx + dx}" cy="{gy + dy}" r="3.6" class="gd"/>')
    text(EX + 66, EY + 34, 'Host', 'k')
    text(EX + 66, EY + 52, 'dataflow graph', 'm')
    rect(EX + 14, EY + EH - 58, 42, 42, 'icon', 7)
    for i in range(3):
        A(f'<rect x="{EX + 23}" y="{EY + EH - 48 + 9 * i}" width="24" height="5" rx="2.5" class="bar"/>')
    text(EX + 66, EY + EH - 40, 'Buffers', 'k')
    text(EX + 66, EY + EH - 22, 'host memory', 'm')

    # the request: one line, one arrowhead where it returns to the host
    d, top = 22, KY + KH
    p = f'M{EX + EW},{py} H{C[0] - d} V{top}'
    for a, b in ((0, 1), (1, 2)):
        p += f' M{C[a] + d},{top} V{py} H{C[b] - d} V{top}'
    A(f'<path d="{p}" class="sig"/>')
    A(f'<path d="M{C[2] + d},{top} V{yr} H{EX + EW + 6}" class="sig" marker-end="url(#ah)"/>')
    text((C[1] + C[2]) / 2 - 20, yr - 10, 'no host between modules', 'sig-t', 'middle')

    # the memory gateway: everything to and from host memory passes it
    GX, GW = X0 + 20, 118
    rect(GX, py - 18, GW, yr - py + 36, 'card')
    text(GX + GW / 2, (py + yr) / 2 - 3, 'Memory', 'k', 'middle')
    text(GX + GW / 2, (py + yr) / 2 + 15, 'gateway', 'k', 'middle')
    for y in (py, yr):
        A(f'<path d="M{GX},{y} H{GX + GW}" class="sig" opacity="0.28"/>')

    # every hop between the switch and a module passes a capability check
    PW, PH, PYc = 64, 24, (VY + VH + SY) / 2
    text(X0 + 20, PYc + 5, 'capability check', 'pt')
    for c in C:
        rect(c - PW / 2, PYc - PH / 2, PW, PH, 'pill', 12)
        lx, ly = c - 5.5, PYc - 2.5
        A(f'<rect x="{lx}" y="{ly}" width="11" height="8.5" rx="1.8" fill="{t["s_line"]}"/>'
          f'<path d="M{lx + 2.5},{ly} v-2.6 a3,3 0 0 1 6,0 v2.6" fill="none" stroke="{t["s_line"]}" stroke-width="1.7"/>')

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

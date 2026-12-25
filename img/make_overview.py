"""µShell overview figure and logo.

    python3 make_overview.py    # writes ushell_{ov,logo}_{light,dark}.svg next to this script
"""
import base64
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = sys.argv[1] if len(sys.argv) > 1 else HERE
LOGO_AR = 3.3

THEME = {
    'light': dict(ink='#17202a', muted='#5a6875', line='#c6cfd6', card='#ffffff', board='#f3f5f6',
                  v_fill='#e2f2f1', v_line='#0f7b78', s_fill='#fbeee2', s_line='#b45c12',
                  st_fill='#f1e9fa', st_line='#7a3fb8', sig='#b8336a', c_fill='#f8e6e3', c_line='#ba4f45'),
    'dark': dict(ink='#e4eaee', muted='#93a1ad', line='#34414c', card='#1a2229', board='#11171c',
                 v_fill='#15302f', v_line='#4cc2bd', s_fill='#33241a', s_line='#f0a160',
                 st_fill='#2a2138', st_line='#b98bf0', sig='#f07fa8', c_fill='#34201d', c_line='#e07a6e'),
}

SANS = '"Source Sans 3","Segoe UI",system-ui,-apple-system,Helvetica,Arial,sans-serif'
HEAD = '"Archivo","Helvetica Neue",Arial,sans-serif'

ALT = ('µShell, drawn as the path of one request. On the host, an application is a dataflow graph of modules A, B and C, '
       'and µShell OS handles capabilities, IPC and scheduling. On the FPGA the request enters through the PCIe bridge, '
       'and the secure data interconnect carries it to each module in its own vFPGA and on to the next, through a '
       'capability check on every hop, and returns it to the host only after the last module. The layer underneath '
       'comes from Coyote.')


def overview(t, name):
    o = []
    A = o.append
    W, H = 930, 410
    A(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" role="img" aria-label="{ALT}">')
    A('<style>'
      f'text{{font-family:{SANS};fill:{t["ink"]};font-size:15px}}'
      f'.h{{font-family:{HEAD};font-weight:700;font-size:19px}}'
      f'.k{{font-family:{HEAD};font-weight:700;font-size:16px}}'
      f'.n{{font-family:{HEAD};font-weight:700;font-size:13px}}'
      f'.col{{font-family:{HEAD};font-weight:700;font-size:12.5px;letter-spacing:2px;fill:{t["muted"]}}}'
      f'.card{{fill:{t["card"]};stroke:{t["line"]};stroke-width:1.2}}'
      f'.vb{{fill:{t["v_fill"]};stroke:{t["v_line"]};stroke-width:1.3}}'
      f'.sb{{fill:{t["s_fill"]};stroke:{t["s_line"]};stroke-width:1.3}}'
      f'.stb{{fill:{t["st_fill"]};stroke:{t["st_line"]};stroke-width:1.3}}'
      f'.cb{{fill:{t["c_fill"]};stroke:{t["c_line"]};stroke-width:1.3}}'
      f'.sec{{fill:{t["card"]};stroke:{t["s_line"]};stroke-width:1.4}}'
      f'.sig{{fill:none;stroke:{t["sig"]};stroke-width:3;stroke-linejoin:round;stroke-linecap:round}}'
      f'.e{{fill:none;stroke:{t["v_line"]};stroke-width:1.6}}'
      f'.nd{{fill:{t["v_fill"]};stroke:{t["v_line"]};stroke-width:1.4}}.dot{{fill:{t["v_line"]}}}'
      '.i{fill:none;stroke-width:1.8;stroke-linecap:round;stroke-linejoin:round}'
      f'.iv{{stroke:{t["v_line"]}}}.is{{stroke:{t["s_line"]}}}.ip{{stroke:{t["st_line"]}}}'
      '</style>')
    A('<defs><marker id="ah" viewBox="0 0 10 10" refX="7" refY="5" markerWidth="4.5" markerHeight="4.5" orient="auto">'
      f'<path d="M0,0 L10,5 L0,10 z" fill="{t["sig"]}"/></marker></defs>')

    def rect(x, y, w, h, cls, rx=8):
        A(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" class="{cls}"/>')

    def text(x, y, s, cls='', anchor='start'):
        c = f' class="{cls}"' if cls else ''
        A(f'<text x="{x}" y="{y}" text-anchor="{anchor}"{c}>{s}</text>')

    def icon(x, y, d, cls):           # d is drawn around (0,0)
        A(f'<path transform="translate({x},{y})" d="{d}" class="i {cls}"/>')

    CHIP = ('M-7,-7 h14 v14 h-14 z M-3.5,-7 v-4 M3.5,-7 v-4 M-3.5,7 v4 M3.5,7 v4 '
            'M-7,-3.5 h-4 M-7,3.5 h-4 M7,-3.5 h4 M7,3.5 h4')
    KEY = 'M-3,0 a4.5,4.5 0 1 0 -9,0 a4.5,4.5 0 1 0 9,0 M-3,0 H11 M7,0 v5 M11,0 v4'
    IPC = 'M-10,-5 H9 M4,-10 L9,-5 L4,0 M10,5 H-9 M-4,0 L-9,5 L-4,10'
    CLOCK = 'M10,0 a10,10 0 1 0 -20,0 a10,10 0 1 0 20,0 M0,-5.5 V0 L4,3'
    EDGE = 'M-15,-6 H15 V2 H-15 z M-10,2 v5 M-5,2 v5 M0,2 v5 M5,2 v5 M10,2 v5'
    CROSS = 'M-10,-6 H-5 C0,-6 0,6 5,6 H10 M-10,6 H-5 C0,6 0,-6 5,-6 H10 M7,-9 L10,-6 L7,-3 M7,3 L10,6 L7,9'

    LX0, LX1 = 10, 204                # host column
    X0, X1 = 232, 920                 # FPGA column
    R1, H1 = 34, 104                  # applications | vFPGAs
    R2, H2 = 154, 174                 # µShell OS    | µShell
    R3, H3 = 344, 56                  # Coyote base
    text(LX0 + 16, 22, 'HOST', 'col')
    text(X0 + 20, 22, 'FPGA', 'col')
    rect(LX0, R1, LX1 - LX0, H1, 'card', 12)
    rect(X0, R1, X1 - X0, H1, 'vb', 12)
    rect(LX0, R2, LX1 - LX0, H2, 'stb', 12)
    rect(X0, R2, X1 - X0, H2, 'sb', 12)
    rect(LX0, R3, X1 - LX0, H3, 'cb', 12)
    text(LX0 + 16, R1 + 31, 'Application', 'h')
    text(X0 + 20, R1 + H1 / 2 + 6.5, 'vFPGAs', 'h')
    text(LX0 + 16, R2 + 31, 'µShell OS', 'h')
    text(X0 + 20, R2 + 31, 'µShell', 'h')
    text(LX0 + 16, R3 + H3 / 2 + 6.5, 'Built on', 'h')
    png = base64.b64encode(open(f'{HERE}/cyt_logo_{name}.png', 'rb').read()).decode()
    lh = 44                           # the Coyote logo, 3.2:1 with its glow
    A(f'<image x="{LX0 + 100}" y="{R3 + (H3 - lh) / 2}" height="{lh}" width="{lh * LOGO_AR:.1f}" href="data:image/png;base64,{png}"/>')

    # the application: a dataflow graph of modules
    gy, gx = R1 + 68, [LX0 + 18, LX0 + 53, LX0 + 97, LX0 + 141, LX0 + 176]
    A(f'<path d="M{gx[0]},{gy} H{gx[4]}" class="e"/>')
    for x in (gx[0], gx[4]):
        A(f'<circle cx="{x}" cy="{gy}" r="4.5" class="dot"/>')
    for x, n in zip(gx[1:4], 'ABC'):
        A(f'<circle cx="{x}" cy="{gy}" r="15" class="nd"/>')
        text(x, gy + 4.5, n, 'n', 'middle')

    # modules, one per vFPGA
    C = [470, 650, 830]
    KW, KH, KY = 140, 60, R1 + 22
    for c, name in zip(C, 'ABC'):
        rect(c - KW / 2, KY, KW, KH, 'card')
        icon(c - 42, KY + KH / 2, CHIP, 'iv')
        text(c - 22, KY + KH / 2 + 5.5, f'Module {name}', 'k')

    # µShell: bridge and secure data interconnect share one row
    WY, WH = R2 + 46, 110
    WX0, WX1 = C[0] - 80, X1 - 20
    GX, GW = X0 + 20, 118
    py, yr = WY + 25, WY + WH - 25    # the lanes the request goes in and returns on
    ym = (py + yr) / 2
    rect(WX0, WY, WX1 - WX0, WH, 'sec')
    tx = (C[0] + C[2]) / 2
    icon(tx - 104, ym, CROSS, 'is')
    text(tx - 82, ym + 5.5, 'Secure data interconnect', 'k')

    # µShell OS: capabilities, IPC, scheduling
    TS = 46
    for i, (d, dx) in enumerate(((KEY, 1), (IPC, 0), (CLOCK, 0))):
        x = LX0 + 16 + i * (TS + 12)
        rect(x, ym - TS / 2, TS, TS, 'card')
        icon(x + TS / 2 + dx, ym, d, 'ip')

    # the request: one line, one arrowhead where it returns to the host
    d, top = 22, KY + KH
    tip = top + 5                     # an arrowhead into every module
    A(f'<path d="M{LX1},{py} H{C[0] - d} V{tip}" class="sig" marker-end="url(#ah)"/>')
    for a_, b_ in ((0, 1), (1, 2)):
        A(f'<path d="M{C[a_] + d},{top} V{py} H{C[b_] - d} V{tip}" class="sig" marker-end="url(#ah)"/>')
    A(f'<path d="M{C[2] + d},{top} V{yr} H{LX1 + 7}" class="sig" marker-end="url(#ah)"/>')

    # the PCIe bridge: everything to and from the host passes it
    rect(GX, WY, GW, WH, 'card')
    for y in (py, yr):
        A(f'<path d="M{GX},{y} H{GX + GW}" class="sig" opacity="0.28"/>')
    icon(GX + GW / 2, ym - 12, EDGE, 'is')
    text(GX + GW / 2, ym + 16, 'PCIe bridge', 'k', 'middle')

    # a capability check on every hop into and out of a module
    PW, PH = 70, 24
    for c in C:
        rect(c - PW / 2, WY - PH / 2, PW, PH, 'sec', 12)
        lx, ly = c - 6, WY - 3
        A(f'<rect x="{lx}" y="{ly}" width="12" height="9" rx="1.8" fill="{t["s_line"]}"/>'
          f'<path d="M{lx + 2.8},{ly} v-2.8 a3.2,3.2 0 0 1 6.4,0 v2.8" fill="none" stroke="{t["s_line"]}" stroke-width="1.8"/>')

    A('</svg>')
    return '\n'.join(o)


def features(t):
    o = []
    A = o.append
    CW, CH, G = 445, 92, 20
    W, H = 2 * CW + G + 20, 3 * CH + 2 * G + 20
    items = (
        ('Build once, reuse everywhere', 'Each module is shared by every app.', 'v',
         'M-7,-7 h14 v14 h-14 z M-3.5,-7 v-4 M3.5,-7 v-4 M-3.5,7 v4 M3.5,7 v4 M-7,-3.5 h-4 M-7,3.5 h-4 M7,-3.5 h4 M7,3.5 h4'),
        ('Compose at run time', 'New pipelines without a new bitstream.', 's',
         'M-10,-6 H-5 C0,-6 0,6 5,6 H10 M-10,6 H-5 C0,6 0,-6 5,-6 H10 M7,-9 L10,-6 L7,-3 M7,3 L10,6 L7,9'),
        ('Isolated in hardware', 'A capability check on every hop.', 's',
         'M-7,-1 h14 v10 h-14 z M-4,-1 v-4 a4,4 0 0 1 8,0 v4'),
        ('A few lines of C++', 'Accelerators as dataflow graphs.', 'st',
         'M-4,-7 L-11,0 L-4,7 M4,-7 L11,0 L4,7'),
        ('Fewer reconfigurations', 'The scheduler reuses loaded modules.', 'st',
         'M10,0 a10,10 0 1 0 -20,0 a10,10 0 1 0 20,0 M0,-5.5 V0 L4,3'),
        ('Ready to run', 'Bitstreams included for the Alveo U280.', 'v',
         'M-5,-9 L9,0 L-5,9 z'),
    )
    alt = 'Why µShell: ' + ' '.join(f'{h}: {s}' for h, s, _, _ in items)
    A(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" role="img" aria-label="{alt}">')
    A('<style>'
      f'text{{font-family:{SANS};fill:{t["muted"]};font-size:17.5px}}'
      f'.k{{font-family:{HEAD};font-weight:700;font-size:21px;fill:{t["ink"]}}}'
      f'.card{{fill:{t["card"]};stroke:{t["line"]};stroke-width:1.2}}'
      '.i{fill:none;stroke-width:1.8;stroke-linecap:round;stroke-linejoin:round}'
      '</style>')
    for n, (h, s, c, d) in enumerate(items):
        x, y = 10 + (n % 2) * (CW + G), 10 + (n // 2) * (CH + G)
        A(f'<rect x="{x}" y="{y}" width="{CW}" height="{CH}" rx="12" class="card"/>')
        A(f'<rect x="{x + 20}" y="{y + 20}" width="52" height="52" rx="11" fill="{t[c + "_fill"]}" stroke="{t[c + "_line"]}" stroke-width="1.2"/>')
        A(f'<path transform="translate({x + 46},{y + 46}) scale(1.25)" d="{d}" class="i" stroke="{t[c + "_line"]}"/>')
        A(f'<text x="{x + 90}" y="{y + 41}" class="k">{h}</text>')
        A(f'<text x="{x + 90}" y="{y + 66}">{s}</text>')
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
    open(f'{OUT}/ushell_ov_{name}.svg', 'w').write(overview(t, name))
    open(f'{OUT}/ushell_features_{name}.svg', 'w').write(features(t))
    open(f'{OUT}/ushell_logo_{name}.svg', 'w').write(logo(t))

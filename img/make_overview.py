"""µShell overview figure and logo.

    python3 make_overview.py    # writes ushell_{ov,logo}_{light,dark}.svg next to this script
"""
import os
import sys

OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.abspath(__file__))

THEME = {
    'light': dict(ink='#17202a', muted='#5a6875', line='#c6cfd6', card='#ffffff', board='#f3f5f6',
                  v_fill='#e2f2f1', v_line='#0f7b78', s_fill='#fbeee2', s_line='#b45c12',
                  st_fill='#f1e9fa', st_line='#7a3fb8', sig='#b8336a',
                  a1_fill='#fde9c8', a1_line='#b07a0c', a2_fill='#dbe9fb', a2_line='#2563a8'),
    'dark': dict(ink='#e4eaee', muted='#93a1ad', line='#34414c', card='#1a2229', board='#11171c',
                 v_fill='#15302f', v_line='#4cc2bd', s_fill='#33241a', s_line='#f0a160',
                 st_fill='#2a2138', st_line='#b98bf0', sig='#f07fa8',
                 a1_fill='#3b2f14', a1_line='#e0b354', a2_fill='#182a40', a2_line='#7db3ee'),
}

SANS = '"Source Sans 3","Segoe UI",system-ui,-apple-system,Helvetica,Arial,sans-serif'
HEAD = '"Archivo","Helvetica Neue",Arial,sans-serif'

ALT = ('The µShell stack, top to bottom. Applications are dataflow graphs of modules written against the µShell API; '
       'two applications share module A. On the host, µShell OS manages capabilities, IPC and scheduling. On the '
       'FPGA, µShell connects a PCIe bridge through a data interconnect to one capability enforcement unit (CEU) '
       'per vFPGA, and each vFPGA holds one module. Data and control paths are drawn separately.')


def overview(t):
    o = []
    A = o.append
    W, H = 860, 602
    A(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" role="img" aria-label="{ALT}">')
    A('<style>'
      f'text{{font-family:{SANS};fill:{t["ink"]};font-size:15px}}'
      f'.h{{font-family:{HEAD};font-weight:700;font-size:19px}}'
      f'.k{{font-family:{HEAD};font-weight:700;font-size:16px}}'
      f'.m{{fill:{t["muted"]};font-size:14px}}'
      f'.s{{fill:{t["muted"]};font-size:13px}}'
      f'.n{{font-family:{HEAD};font-weight:700;font-size:15px}}'
      f'.card{{fill:{t["card"]};stroke:{t["line"]};stroke-width:1.2}}'
      f'.ab{{fill:{t["board"]};stroke:{t["line"]};stroke-width:1.3}}'
      f'.vb{{fill:{t["v_fill"]};stroke:{t["v_line"]};stroke-width:1.3}}'
      f'.sb{{fill:{t["s_fill"]};stroke:{t["s_line"]};stroke-width:1.3}}'
      f'.stb{{fill:{t["st_fill"]};stroke:{t["st_line"]};stroke-width:1.3}}'
      f'.d{{fill:none;stroke:{t["sig"]};stroke-width:2.4;stroke-linejoin:round;stroke-linecap:round}}'
      f'.c{{fill:none;stroke:{t["muted"]};stroke-width:1.7;stroke-dasharray:5 4;stroke-linejoin:round}}'
      f'.bd{{fill:none;stroke:{t["muted"]};stroke-width:1.2;stroke-dasharray:1.5 5;stroke-linecap:round}}'
      f'.io{{fill:{t["card"]};stroke:{t["line"]};stroke-width:1.2}}'
      f'.a1{{fill:{t["a1_fill"]};stroke:{t["a1_line"]};stroke-width:1.5}}'
      f'.a2{{fill:{t["a2_fill"]};stroke:{t["a2_line"]};stroke-width:1.5}}'
      f'.e{{fill:none;stroke:{t["muted"]};stroke-width:1.6;stroke-linecap:round}}'
      '</style>')
    A('<defs><linearGradient id="sh" x1="0" x2="1" y1="0" y2="0">'
      f'<stop offset="0.5" stop-color="{t["a1_fill"]}"/><stop offset="0.5" stop-color="{t["a2_fill"]}"/></linearGradient>'
      '<linearGradient id="shl" x1="0" x2="1" y1="0" y2="0">'
      f'<stop offset="0.5" stop-color="{t["a1_line"]}"/><stop offset="0.5" stop-color="{t["a2_line"]}"/></linearGradient></defs>')

    def rect(x, y, w, h, cls, rx=8, extra=''):
        A(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" class="{cls}"{extra}/>')

    def text(x, y, s, cls='', anchor='start'):
        c = f' class="{cls}"' if cls else ''
        A(f'<text x="{x}" y="{y}" text-anchor="{anchor}"{c}>{s}</text>')

    def head(x, y, d, col, s=5.5):
        dx, dy = {'u': (0, -1), 'd': (0, 1), 'l': (-1, 0), 'r': (1, 0)}[d]
        px, py = -dy, dx
        A(f'<path d="M{x + dx * s * 1.5},{y + dy * s * 1.5} L{x + px * s},{y + py * s} L{x - px * s},{y - py * s} z" fill="{col}"/>')

    def vline(x, y0, y1, cls, col, both=True):
        g = 7
        A(f'<path d="M{x},{y0 + (g if both else 0)} V{y1 - g}" class="{cls}"/>')
        head(x, y1 - 8, 'd', col)
        if both:
            head(x, y0 + 8, 'u', col)

    X0, X1, LX = 10, 850, 30
    C = [330, 530, 730]
    AY, AH = 10, 104                  # applications
    OY, OH = 140, 72                  # µShell OS
    BY = 238                          # CPU-FPGA boundary
    SY, SH = 264, 210                 # µShell
    VY, VH = 500, 66                  # vFPGAs

    rect(X0, AY, X1 - X0, AH, 'ab', 12)
    rect(X0, OY, X1 - X0, OH, 'stb', 12)
    rect(X0, SY, X1 - X0, SH, 'sb', 12)
    rect(X0, VY, X1 - X0, VH, 'vb', 12)
    text(LX, AY + 34, 'Applications', 'h')
    text(LX, AY + 55, 'µShell API', 'm')
    text(LX, OY + 34, 'µShell OS', 'h')
    text(LX, OY + 55, 'host', 'm')
    text(LX, SY + 34, 'µShell', 'h')
    text(LX, SY + 55, 'FPGA', 'm')
    text(LX, VY + 30, 'vFPGAs', 'h')
    text(LX, VY + 50, 'one module each', 'm')

    # applications: dataflow graphs over shared modules
    def app(x, name, cls, mods):
        w, y, h = 290, AY + 14, AH - 28
        rect(x, y, w, h, 'card')
        text(x + 16, y + h / 2 + 5.5, name, 'k')
        cy, xs = y + h / 2, [x + 104, x + 152, x + 204, x + 256]
        for a, b in zip(xs, xs[1:]):
            A(f'<path d="M{a},{cy} H{b}" class="e"/>')
        for xx, lab in ((xs[0], 'in'), (xs[3], 'out')):
            A(f'<circle cx="{xx}" cy="{cy}" r="14" class="io"/>')
            text(xx, cy + 4.5, lab, 's', 'middle')
        for xx, lab in zip(xs[1:3], mods):
            A(f'<circle cx="{xx}" cy="{cy}" r="16" class="{cls}"/>')
            text(xx, cy + 5.5, lab, 'n', 'middle')

    app(225, 'App 1', 'a1', 'AB')
    app(535, 'App 2', 'a2', 'AC')

    # µShell OS services
    for c, name in zip(C, ('Capabilities', 'IPC', 'Scheduling')):
        rect(c - 75, OY + 16, 150, 40, 'card')
        text(c, OY + 41.5, name, 'k', 'middle')

    # boundary
    A(f'<path d="M{X0 + 4},{BY} H{X1 - 4}" class="bd"/>')
    text(X1 - 6, BY - 7, 'CPU', 's', 'end')
    text(X1 - 6, BY + 18, 'FPGA', 's', 'end')

    # µShell: bridge, interconnect, one CEU per vFPGA
    PY, PH = SY + 16, 40
    rect(225, PY, 600, PH, 'card')
    text(C[1], PY + 25.5, 'PCIe bridge', 'k', 'middle')
    QY, QS = SY + 84, 36              # the interconnect
    qc = QY + QS / 2
    EY, EH = SY + SH - 56, 40         # CEUs
    A(f'<path d="M{C[1] - QS / 2},{qc} H{C[0]} V{EY - 7} M{C[1] + QS / 2},{qc} H{C[2]} V{EY - 7}" class="d"/>')
    head(C[0], EY - 8, 'd', t['sig'])
    head(C[2], EY - 8, 'd', t['sig'])
    vline(C[1], PY + PH, QY, 'd', t['sig'])
    vline(C[1], QY + QS, EY, 'd', t['sig'], both=False)
    rect(C[1] - QS / 2, QY, QS, QS, 'card', 7)
    q = 8
    A(f'<path d="M{C[1] - q},{qc - q} L{C[1] + q},{qc + q} M{C[1] - q},{qc + q} L{C[1] + q},{qc - q}" class="d"/>')
    text(C[1] + QS / 2 + 12, qc - 9, 'Data interconnect', 'm')
    # control: bridge to every CEU
    cx0, cyb = 250, EY - 18
    A(f'<path d="M{cx0},{PY + PH} V{cyb} H{C[2] + 44} V{EY - 7} M{C[0] + 44},{cyb} V{EY - 7} M{C[1] + 44},{cyb} V{EY - 7}" class="c"/>')
    for c in C:
        head(c + 44, EY - 8, 'd', t['muted'], 4.5)
    for c in C:
        rect(c - 75, EY, 150, EH, 'card')
        text(c, EY + 25.5, 'CEU', 'k', 'middle')
    text(LX, EY + 14, 'CEU: capability', 's')
    text(LX, EY + 30, 'enforcement unit', 's')

    # vFPGAs: one module each; A serves both applications
    MY, MH = VY + 13, 40
    for c, name, cls in zip(C, 'ABC', (None, 'a1', 'a2')):
        if cls:
            rect(c - 65, MY, 130, MH, cls)
        else:
            rect(c - 65, MY, 130, MH, '', 8, ' fill="url(#sh)" stroke="url(#shl)" stroke-width="1.5"')
        text(c, MY + 25.5, f'Module {name}', 'k', 'middle')
        vline(c, EY + EH, MY, 'd', t['sig'])

    # host side: applications - OS - bridge
    for y0, y1 in ((AY + AH, OY), (OY + OH, PY)):
        vline(C[1] - 12, y0, y1, 'd', t['sig'])
        vline(C[1] + 12, y0, y1, 'c', t['muted'], both=False)

    # legend
    ly = H - 14
    A(f'<path d="M{X1 - 250},{ly} h34" class="d"/>')
    text(X1 - 208, ly + 5, 'data path', 'm')
    A(f'<path d="M{X1 - 126},{ly} h34" class="c"/>')
    text(X1 - 84, ly + 5, 'control path', 'm')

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

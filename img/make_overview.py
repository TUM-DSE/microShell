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

ALT = ('µShell, drawn as the path of one request. An application on the host is a dataflow graph of modules A, B and C; '
       'µShell OS manages capabilities, IPC and scheduling. On the FPGA the request enters through the PCIe bridge, '
       'and the data interconnect carries it to each module in its own vFPGA and on to the next, through a capability '
       'enforcement unit (CEU) on every hop, returning to the host only after the last module. The layer underneath '
       'comes from Coyote.')


def overview(t):
    o = []
    A = o.append
    W, H = 930, 394
    A(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" role="img" aria-label="{ALT}">')
    A('<style>'
      f'text{{font-family:{SANS};fill:{t["ink"]};font-size:15px}}'
      f'.h{{font-family:{HEAD};font-weight:700;font-size:19px}}'
      f'.k{{font-family:{HEAD};font-weight:700;font-size:16px}}'
      f'.n{{font-family:{HEAD};font-weight:700;font-size:13px}}'
      f'.m{{fill:{t["muted"]};font-size:14px}}'
      f'.sig-t{{fill:{t["sig"]};font-size:14px;font-weight:600}}'
      f'.card{{fill:{t["card"]};stroke:{t["line"]};stroke-width:1.2}}'
      f'.in{{fill:{t["board"]};stroke:{t["line"]};stroke-width:1.1}}'
      f'.vb{{fill:{t["v_fill"]};stroke:{t["v_line"]};stroke-width:1.3}}'
      f'.sb{{fill:{t["s_fill"]};stroke:{t["s_line"]};stroke-width:1.3}}'
      f'.stb{{fill:{t["st_fill"]};stroke:{t["st_line"]};stroke-width:1.3}}'
      f'.ceu{{fill:{t["card"]};stroke:{t["s_line"]};stroke-width:1.3}}'
      f'.ct{{font-family:{HEAD};font-weight:700;font-size:15px;fill:{t["s_line"]}}}'
      f'.sig{{fill:none;stroke:{t["sig"]};stroke-width:3;stroke-linejoin:round;stroke-linecap:round}}'
      f'.ctl{{fill:none;stroke:{t["muted"]};stroke-width:1.6;stroke-dasharray:5 4;stroke-linejoin:round}}'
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
    VY, VH = 10, 92                   # vFPGAs
    SY, SH = 122, 190                 # µShell
    TY, TH = 328, 56                  # Coyote base
    rect(X0, VY, X1 - X0, VH, 'vb', 12)
    rect(X0, SY, X1 - X0, SH, 'sb', 12)
    rect(X0, TY, X1 - X0, TH, 'stb', 12)
    text(X0 + 20, VY + 32, 'vFPGAs', 'h')
    text(X0 + 20, VY + 53, 'one module each', 'm')
    text(X0 + 20, SY + 34, 'µShell', 'h')
    text(X0 + 20, TY + 24, 'Coyote base', 'h')
    text(X0 + 20, TY + 44, 'vFPGA regions · MMU · driver', 'm')

    # modules, one column each, and a CEU under every one
    C = [470, 650, 830]
    KW, KH, KY = 130, 44, VY + 24
    EY, EH = SY + 16, 38
    for c, name in zip(C, 'ABC'):
        rect(c - KW / 2, KY, KW, KH, 'card')
        text(c, KY + KH / 2 + 5.5, f'Module {name}', 'k', 'middle')

    # the data interconnect: one wide card under all CEUs
    WX0, WX1 = C[0] - 80, C[2] + 70
    WY, WH = SY + 84, 56
    rect(WX0, WY, WX1 - WX0, WH, 'card')
    py = WY + 20                      # the lane the request goes in on
    yr = WY + WH + 22                 # and the one it returns on
    text((C[0] + C[2]) / 2, WY + 43, 'Data interconnect', 'k', 'middle')

    # the host: an application and µShell OS
    EX, EW = 10, 194
    rect(EX, VY, EW, TY + TH - VY, 'card', 10)
    text(EX + 16, VY + 32, 'Host', 'h')
    ax, ay, aw, ah = EX + 12, VY + 50, EW - 24, 96
    rect(ax, ay, aw, ah, 'in')
    text(ax + 14, ay + 27, 'Application', 'k')
    gy, gx = ay + 62, [ax + 16, ax + 48, ax + 85, ax + 122, ax + 154]
    A(f'<path d="M{gx[0]},{gy} H{gx[4]}" class="e"/>')
    for x in (gx[0], gx[4]):
        A(f'<circle cx="{x}" cy="{gy}" r="4" class="dot"/>')
    for x, n in zip(gx[1:4], 'ABC'):
        A(f'<circle cx="{x}" cy="{gy}" r="13" class="nd"/>')
        text(x, gy + 4.5, n, 'n', 'middle')
    oy, oh = py - 46, yr - py + 62
    rect(ax, oy, aw, oh, 'stb')
    text(ax + 14, oy + 27, 'µShell OS', 'k')
    for i, s in enumerate(('capabilities', 'IPC', 'scheduling')):
        text(ax + 14, oy + 52 + 19 * i, s, 'm')
    A(f'<path d="M{ax + aw / 2},{ay + ah} V{oy}" class="ctl"/>')

    # control: µShell OS programs the CEUs through the bridge
    GX, GW = X0 + 20, 118
    ym, cx, ce = (py + yr) / 2, GX + 94, EY + EH / 2
    A(f'<path d="M{ax + aw},{ym} H{GX} M{cx},{py - 18} V{ce} H{C[0] - KW / 2}'
      f' M{C[0] + KW / 2},{ce} H{C[1] - KW / 2} M{C[1] + KW / 2},{ce} H{C[2] - KW / 2}" class="ctl"/>')

    # the request: one line, one arrowhead where it returns to the host
    d, top = 22, KY + KH
    p = f'M{ax + aw},{py} H{C[0] - d} V{top}'
    for a_, b_ in ((0, 1), (1, 2)):
        p += f' M{C[a_] + d},{top} V{py} H{C[b_] - d} V{top}'
    A(f'<path d="{p}" class="sig"/>')
    A(f'<path d="M{C[2] + d},{top} V{yr} H{ax + aw + 6}" class="sig" marker-end="url(#ah)"/>')
    text((C[0] + C[2]) / 2, yr - 9, 'no host between modules', 'sig-t', 'middle')

    # every hop passes a capability enforcement unit
    for c in C:
        rect(c - KW / 2, EY, KW, EH, 'ceu')
        for x in (c - d, c + d):
            A(f'<path d="M{x},{EY} V{EY + EH}" class="sig" opacity="0.28"/>')
        text(c, EY + EH / 2 + 5, 'CEU', 'ct', 'middle')

    # the PCIe bridge: everything to and from the host passes it
    rect(GX, py - 18, GW, yr - py + 36, 'card')
    text(GX + GW / 2, ym - 4, 'PCIe', 'k', 'middle')
    text(GX + GW / 2, ym + 15, 'bridge', 'k', 'middle')
    for y in (py, yr):
        A(f'<path d="M{GX},{y} H{GX + GW}" class="sig" opacity="0.28"/>')

    # legend
    lx, ly = X1 - 216, TY + TH / 2
    A(f'<path d="M{lx},{ly} h30" class="sig"/>')
    text(lx + 38, ly + 5, 'data', 'm')
    A(f'<path d="M{lx + 92},{ly} h30" class="ctl"/>')
    text(lx + 130, ly + 5, 'control', 'm')
    text(lx - 30, ly + 5, 'CEU: capability check', 'm', 'end')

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

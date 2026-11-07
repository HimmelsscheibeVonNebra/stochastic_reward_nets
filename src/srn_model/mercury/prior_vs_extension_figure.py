#!/usr/bin/env python3
"""Two-panel figure: prior COA/SRN recovery gate (abstracted) vs. the image-aware extension.

Panel (a) abstracts the SRN of Nguyen, Lim, Kyung, Min, Mathematics 2026, 14(10), 1704
(CC BY): node failure/repair loop, guarded immediate HA selection, timed HA / LM / boot
transitions (gamma_ha, gamma_lm, kappa_mboot), service-running places, and the COA reward
gated by the storage-up place P_stru.

Panel (b) is the recovery-flow projection of the executable net solved in the manuscript.
Its flow arcs are DERIVED from results/nets.json and asserted against the net; nothing in
panel (b) is hand-drawn as an arc that the executed net does not contain.

Drawing conventions (shared with publication_figures.py): circle = place, dot = token,
hollow bar = exponentially timed transition, filled bar = immediate transition. Every
flow arc connects a place and a transition. Resource read self-loops and inhibitors of
the executed net are listed in the manuscript routing table and are not drawn here.

Run from the repo root:
    src/srn_model/mercury/.venv/bin/python src/srn_model/mercury/prior_vs_extension_figure.py
"""
from pathlib import Path
import json
import math
import sys

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Rectangle, FancyArrowPatch, FancyBboxPatch

HERE = Path(__file__).resolve().parent
OUT = HERE / 'figures'
OUT.mkdir(exist_ok=True)
NETS = HERE / 'results' / 'nets.json'
NOTATION = HERE / 'paper_notation.json'

plt.rcParams.update({'font.family': 'DejaVu Sans', 'font.size': 8,
                     'pdf.fonttype': 42, 'svg.fonttype': 'none',
                     'mathtext.fontset': 'dejavusans'})
INK = '#172a3a'
GATE_FILL, GATE_EDGE = '#dde9f4', '#28638b'      # gate: storage-up (a) -> artifact gate (b)
PHASE_FILL, PHASE_EDGE = '#f7eacb', '#b8802a'    # recovery: aggregate rates (a) -> phases (b)

# Geometry in data units. Figure width is fixed so 1 unit ~ 0.49 in; fonts are in points.
R_PLACE = 0.26        # place radius
R_TOKEN = 0.06
BAR_W, BAR_H = 0.12, 0.50   # transition bar width and height (vertical bars)
FS_LABEL = 8
FS_SMALL = 7
FS_PANEL = 8.5


# ----------------------------------------------------------------------------- primitives
def place(ax, x, y, label, token=False, label_pos='below'):
    ax.add_patch(Circle((x, y), R_PLACE, facecolor='white', edgecolor=INK, lw=1.0, zorder=3))
    if token:
        ax.add_patch(Circle((x, y), R_TOKEN, color=INK, zorder=4))
    _shape_label(ax, x, y, label, label_pos, R_PLACE)


def trans(ax, x, y, label, timed, label_pos='above', label_dx=0.0):
    ax.add_patch(Rectangle((x - BAR_W / 2, y - BAR_H / 2), BAR_W, BAR_H,
                           facecolor='white' if timed else INK, edgecolor=INK, lw=1.0, zorder=3))
    _shape_label(ax, x + label_dx, y, label, label_pos, BAR_H / 2)


def _shape_label(ax, x, y, label, pos, half):
    off = half + 0.19
    if pos == 'below':
        ax.text(x, y - off, label, ha='center', va='center', fontsize=FS_LABEL, zorder=5)
    elif pos == 'above':
        ax.text(x, y + off, label, ha='center', va='center', fontsize=FS_LABEL, zorder=5)
    elif pos == 'right':
        ax.text(x + half + 0.12, y, label, ha='left', va='center', fontsize=FS_LABEL, zorder=5)
    elif pos == 'left':
        ax.text(x - half - 0.12, y, label, ha='right', va='center', fontsize=FS_LABEL, zorder=5)
    else:
        raise ValueError(pos)


def _boundary_offset(shape, direction):
    """Distance from a node centre to its outline along a unit direction."""
    dx, dy = direction
    if shape == 'place':
        return R_PLACE
    # vertical bar: half-width BAR_W/2, half-height BAR_H/2
    cands = []
    if abs(dx) > 1e-9:
        cands.append((BAR_W / 2) / abs(dx))
    if abs(dy) > 1e-9:
        cands.append((BAR_H / 2) / abs(dy))
    return min(cands)


def arc(ax, a, b, shape_a, shape_b, rad=0.0, color=INK):
    """Flow arc from node centre a to node centre b, clipped to the node outlines."""
    ax_, ay = a
    bx, by = b
    dx, dy = bx - ax_, by - ay
    if rad == 0.0:
        ta = tb = (dx, dy)
    else:  # matplotlib arc3 control point: midpoint + rad * (dy, -dx)
        cx, cy = (ax_ + bx) / 2 + rad * dy, (ay + by) / 2 - rad * dx
        ta, tb = (cx - ax_, cy - ay), (bx - cx, by - cy)

    def unit(v):
        n = math.hypot(*v)
        return (v[0] / n, v[1] / n)

    ua, ub = unit(ta), unit(tb)
    oa, ob = _boundary_offset(shape_a, ua), _boundary_offset(shape_b, ub)
    a2 = (ax_ + ua[0] * oa, ay + ua[1] * oa)
    b2 = (bx - ub[0] * ob, by - ub[1] * ob)
    ax.add_patch(FancyArrowPatch(a2, b2, arrowstyle='-|>', mutation_scale=7, shrinkA=0, shrinkB=0,
                                 connectionstyle=f'arc3,rad={rad}', lw=0.9, color=color, zorder=2))


def highlight(ax, x0, y0, x1, y1, fill, edge, tag=None, tag_pos='tl'):
    ax.add_patch(FancyBboxPatch((x0, y0), x1 - x0, y1 - y0, boxstyle='round,pad=0,rounding_size=0.18',
                                facecolor=fill, edgecolor=edge, lw=0.7, ls=(0, (3, 2)), zorder=0))
    if tag:
        if tag_pos == 'tl':
            ax.text(x0 + 0.12, y1 - 0.14, tag, ha='left', va='top', fontsize=FS_SMALL, color=edge,
                    style='italic', zorder=5)
        elif tag_pos == 'tr':
            ax.text(x1 - 0.12, y1 - 0.14, tag, ha='right', va='top', fontsize=FS_SMALL, color=edge,
                    style='italic', zorder=5)
        elif tag_pos == 'bl':
            ax.text(x0 + 0.12, y0 + 0.14, tag, ha='left', va='bottom', fontsize=FS_SMALL, color=edge,
                    style='italic', zorder=5)
        elif tag_pos == 'br':
            ax.text(x1 - 0.12, y0 + 0.14, tag, ha='right', va='bottom', fontsize=FS_SMALL, color=edge,
                    style='italic', zorder=5)
        elif tag_pos == 'left-out':
            ax.text(x0 - 0.14, y0 + 0.14, tag, ha='right', va='bottom', fontsize=FS_SMALL, color=edge,
                    style='italic', zorder=5)


# ------------------------------------------------------------- panel (b): derive from nets.json
def load_flow_projection():
    nets = json.loads(NETS.read_text())
    notation = json.loads(NOTATION.read_text())
    structures = []
    for net in nets:
        places = set(net['places'])
        trans_names = {t['name'] for t in net['transitions']}
        # A place is a pure resource if every transition touching it reads and returns it.
        resource = set()
        for p in places:
            touched = [t for t in net['transitions'] if p in t['inputs'] or p in t['outputs'] or p in t.get('inhibitors', [])]
            if touched and all((p in t['inputs']) == (p in t['outputs']) for t in touched):
                resource.add(p)
        flow = places - resource
        arcs = set()
        for t in net['transitions']:
            for p in t['inputs']:
                if p in flow:
                    arcs.add((p, t['name']))
            for p in t['outputs']:
                if p in flow:
                    arcs.add((t['name'], p))
        kinds = {t['name']: t['kind'] for t in net['transitions']}
        reads = {t['name']: set(t['inputs']) & resource for t in net['transitions']}
        structures.append((frozenset(flow), frozenset(arcs), tuple(sorted(kinds.items())),
                           tuple(sorted((k, tuple(sorted(v))) for k, v in reads.items())), frozenset(trans_names)))
    # Structure must be identical across every executed policy/CF net.
    assert len(set(structures)) == 1, 'flow projection differs between executed nets'
    flow, arcs, kinds, reads, trans_names = structures[0]
    kinds, reads = dict(kinds), {k: set(v) for k, v in reads}
    expected_flow = {'control', 'decision', 'pullPrimary', 'pullMirror', 'imageReady', 'running', 'ready', 'blocked'}
    assert set(flow) == expected_flow, f'unexpected flow places: {sorted(flow)}'
    # Every drawn arc joins a place and a transition (bipartite), never place-place or trans-trans.
    for a, b in arcs:
        assert (a in flow and b in trans_names) or (a in trans_names and b in flow), (a, b)
    # Gate annotations are also derived: pull routes read their registry flag; cached reads allowCache.
    for a, b in arcs:
        if b == 'pullPrimary':
            assert 'primary' in reads[a], a
        if b == 'pullMirror':
            assert 'mirror' in reads[a], a
    assert 'allowCache' in reads['cached']
    return flow, arcs, kinds, notation, len(nets)


def math_label(name, notation):
    sym = notation[name]
    if '_' in sym:
        base, sub = sym.split('_', 1)
        return rf'${base}_{{{sub}}}$'
    return rf'${sym}$'


# ------------------------------------------------------------------------------- figure
def draw_panel_a(ax):
    ax.text(-0.3, 2.5, '(a) Prior COA/SRN recovery gate (abstracted)', fontsize=FS_PANEL, weight='bold',
            ha='left', va='center')
    P, T = 'place', 'trans'
    # Highlights (behind everything): aggregate recovery rates and the storage-up gate.
    highlight(ax, 7.08, -1.25, 8.85, 2.55, PHASE_FILL, PHASE_EDGE, 'aggregate recovery', 'tl')
    highlight(ax, 11.0, -1.55, 14.3, 2.32, GATE_FILL, GATE_EDGE, 'storage-up gate', 'bl')

    # Node k lifecycle loop: P_eu -> T_ef -> P_ef -> T_er -> P_eu
    n = {'eu': (0.5, 1.6), 'ef_t': (1.6, 1.6), 'ef': (2.7, 1.6), 'er': (1.6, 0.3)}
    place(ax, *n['eu'], r'$P^{k}_{eu}$', token=True, label_pos='above')
    trans(ax, *n['ef_t'], r'$T^{k}_{ef}$', timed=True)
    place(ax, *n['ef'], r'$P^{k}_{ef}$', label_pos='above')
    trans(ax, *n['er'], r'$T^{k}_{er}$', timed=True, label_pos='right')
    arc(ax, n['eu'], n['ef_t'], P, T)
    arc(ax, n['ef_t'], n['ef'], T, P)
    arc(ax, n['ef'], n['er'], P, T)
    arc(ax, n['er'], n['eu'], T, P)

    # Microservice relocation: HA (immediate select + timed transfer), LM (timed), boot (timed)
    m = {'mu_i': (4.2, 0.3), 'HA': (5.4, 1.45), 'mha': (6.6, 1.45), 'ha': (7.9, 1.45),
         'LM': (7.9, 0.3), 'mu_j': (9.3, 0.3), 'mboot': (7.9, -0.85), 'mstop_p': (6.6, -0.85),
         'mstop_t': (9.3, -1.9)}
    place(ax, *m['mu_i'], r'$P^{i}_{mu}$', token=True)
    trans(ax, *m['HA'], r'$T^{HA,mu}_{i\to j}$', timed=False)
    place(ax, *m['mha'], r'$P^{ij}_{mha}$')
    trans(ax, *m['ha'], r'$T^{ha}_{i\to j}\;(\gamma_{ha})$', timed=True)
    trans(ax, *m['LM'], r'$T^{LM,mu}_{i\to j}\;(\gamma_{lm})$', timed=True)
    place(ax, *m['mu_j'], r'$P^{j}_{mu}$', label_pos='right')
    trans(ax, *m['mboot'], r'$T^{j}_{mboot}\;(\kappa_{mboot})$', timed=True)
    place(ax, *m['mstop_p'], r'$P^{j}_{mstop}$', label_pos='left')
    trans(ax, *m['mstop_t'], r'$T^{j}_{mstop}$', timed=False, label_pos='right')
    arc(ax, m['mu_i'], m['HA'], P, T)
    arc(ax, m['HA'], m['mha'], T, P)
    arc(ax, m['mha'], m['ha'], P, T)
    arc(ax, m['ha'], m['mu_j'], T, P)
    arc(ax, m['mu_i'], m['LM'], P, T)
    arc(ax, m['LM'], m['mu_j'], T, P)
    arc(ax, m['mu_j'], m['mstop_t'], P, T)
    arc(ax, m['mstop_t'], m['mstop_p'], T, P, rad=-0.15)
    arc(ax, m['mstop_p'], m['mboot'], P, T)
    arc(ax, m['mboot'], m['mu_j'], T, P)

    # Storage loop: P_stru -> T_strf -> P_strf -> T_strr -> P_stru
    s = {'stru': (11.6, 1.6), 'strf_t': (12.7, 1.6), 'strf': (13.8, 1.6), 'strr': (12.7, 0.3)}
    place(ax, *s['stru'], r'$P_{stru}$', token=True, label_pos='above')
    trans(ax, *s['strf_t'], r'$T_{strf}$', timed=True)
    place(ax, *s['strf'], r'$P_{strf}$', label_pos='above')
    trans(ax, *s['strr'], r'$T_{strr}$', timed=True, label_pos='right')
    arc(ax, s['stru'], s['strf_t'], P, T)
    arc(ax, s['strf_t'], s['strf'], T, P)
    arc(ax, s['strf'], s['strr'], P, T)
    arc(ax, s['strr'], s['stru'], T, P)

    # Guards of the immediate HA selection and the timed LM transfer (parent paper, eqs. 29 and 34).
    ax.text(-0.3, -2.35,
            r'$G^{HA}_{i\to j}=\mathbf{1}\{M(P^{i}_{eu}){=}0,\ M(P^{j}_{eu}){=}1,\ '
            r'X^{u}_j{+}X^{fp}_j<\mathrm{res}_{\max},\ M(P_{PolicyHA}){=}1\}$',
            fontsize=FS_SMALL, ha='left', va='center')
    ax.text(-0.3, -2.72,
            r'$G^{LM}_{i\to j}=\mathbf{1}\{M(P^{i}_{eu}){=}M(P^{j}_{eu}){=}1,\ '
            r'X^{u}_j{+}X^{fp}_j<\mathrm{res}_{\max},\ M(P_{PolicyLM}){=}1,\ $load or rejuvenation trigger$\}$',
            fontsize=FS_SMALL, ha='left', va='center')
    # COA reward: capacity x infrastructure-up gate (parent paper, eq. 41).
    ax.text(14.3, -2.35, r'$r(M)=\left[\sum_k (X^{u}_k{+}X^{fp}_k)\right]\cdot\mathbf{1}\{M(P_{stru}){=}1\}$',
            fontsize=FS_SMALL, ha='right', va='center')
    ax.text(14.3, -2.72, r'COA reward: capacity $\times$ infrastructure-up gate',
            fontsize=FS_SMALL, ha='right', va='center', color=GATE_EDGE)


def draw_panel_b(ax, flow, arcs, kinds, notation):
    ax.text(-0.3, 3.02, '(b) Recovery model adapted for Docker implementation (v1 projection)',
            fontsize=FS_PANEL, weight='bold', ha='left', va='center')
    pos = {'control': (0.5, 0), 'controlDone': (1.75, 0), 'decision': (3.0, 0),
           'cached': (4.5, 2.125), 'primaryBackup': (4.5, 1.275), 'primarySpare': (4.5, 0.425),
           'mirrorBackup': (4.5, -0.425), 'mirrorSpare': (4.5, -1.275), 'noPath': (4.5, -2.125),
           'pullPrimary': (6.3, 0.85), 'pullMirror': (6.3, -0.85), 'blocked': (6.3, -2.125),
           'pullPrimaryDone': (7.6, 0.85), 'pullMirrorDone': (7.6, -0.85),
           'imageReady': (8.9, 0), 'startDone': (10.1, 0), 'running': (11.3, 0),
           'healthDone': (12.5, 0), 'ready': (13.7, 0)}
    assert set(pos) == set(flow) | set(kinds), 'layout nodes must equal the net nodes'
    # Highlights: artifact gate (immediate routing column) and recovery phases.
    highlight(ax, 3.95, -2.5, 5.05, 2.78, GATE_FILL, GATE_EDGE, r'artifact gate $I_i^\pi(t)$', 'left-out')
    highlight(ax, 5.8, -1.45, 13.05, 1.52, PHASE_FILL, PHASE_EDGE, 'recovery phases', 'tr')
    curved = {('cached', 'imageReady'): -0.4}
    for a, b in sorted(arcs):
        sa = 'place' if a in flow else 'trans'
        sb = 'place' if b in flow else 'trans'
        arc(ax, pos[a], pos[b], sa, sb, rad=curved.get((a, b), 0.0))
    for p in flow:
        place(ax, *pos[p], math_label(p, notation), token=(p == 'control'))
    for t, kind in kinds.items():
        # Immediate labels sit slightly right of the bar, clear of the incoming fan from P_D.
        trans(ax, *pos[t], math_label(t, notation), timed=(kind == 'timed'),
              label_dx=0.0 if kind == 'timed' else 0.14)
    # Gate annotations (derived in load_flow_projection): cached route, permitted registries.
    ax.text(5.75, 2.58, r'$H^{\pi}_i(t){=}1$', fontsize=FS_LABEL, ha='center', va='center')
    ax.text(6.3, 0.85 + R_PLACE + 0.19, r'$G^{\pi}_p{=}1$', fontsize=FS_LABEL, ha='center', va='center')
    ax.text(6.3, -0.85 + R_PLACE + 0.19, r'$G^{\pi}_m{=}1$', fontsize=FS_LABEL, ha='center', va='center')
    ax.text(7.1, -3.2, 'Implementation / measurement: cache lookup | Docker pull | create/start | health probe',
            fontsize=FS_SMALL, ha='center', va='center', color=PHASE_EDGE)
    # Episode reward of the extension (manuscript I-COA definition).
    ax.text(14.3, -2.35, r'$Y=A_{\rm cap}\,I_{\rm artifact}\,H_{\rm svc}\,P_{\rm rec}$',
            fontsize=FS_SMALL, ha='right', va='center')
    ax.text(14.3, -2.72, r'I-COA reward: capacity $\times$ artifact gate $\times$ health $\times$ SLA',
            fontsize=FS_SMALL, ha='right', va='center', color=GATE_EDGE)


def main():
    flow, arcs, kinds, notation, n_nets = load_flow_projection()
    xlim = (-0.45, 14.45)
    ylim_a = (-2.92, 2.78)
    ylim_b = (-3.45, 3.22)
    width_in = 7.1
    unit = width_in / (xlim[1] - xlim[0])
    h_a = (ylim_a[1] - ylim_a[0]) * unit
    h_b = (ylim_b[1] - ylim_b[0]) * unit
    gap = 0.12
    fig = plt.figure(figsize=(width_in, h_a + h_b + gap))
    ax_a = fig.add_axes([0, (h_b + gap) / (h_a + h_b + gap), 1, h_a / (h_a + h_b + gap)])
    ax_b = fig.add_axes([0, 0, 1, h_b / (h_a + h_b + gap)])
    for ax, yl in ((ax_a, ylim_a), (ax_b, ylim_b)):
        ax.set_xlim(*xlim)
        ax.set_ylim(*yl)
        ax.set_aspect('equal', adjustable='box')
        ax.axis('off')
    draw_panel_a(ax_a)
    draw_panel_b(ax_b, flow, arcs, kinds, notation)
    for ext in ('pdf', 'svg', 'png'):
        fig.savefig(OUT / f'prior_vs_extension.{ext}', dpi=220, bbox_inches='tight', pad_inches=0.04)
    plt.close(fig)
    print(f'panel (b): {len(arcs)} flow arcs derived from {NETS.name} ({n_nets} nets, identical structure); '
          f'all arcs are place<->transition; drawn arcs == net arcs: True')
    for a, b in sorted(arcs):
        print(f'  {notation[a]:>6s} -> {notation[b]}')
    print('wrote', ', '.join(str(OUT / f'prior_vs_extension.{e}') for e in ('pdf', 'svg', 'png')))


if __name__ == '__main__':
    sys.exit(main())

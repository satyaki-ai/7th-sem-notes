"""Small shared drawing kit for the exam diagrams (matplotlib only).

Every figure is drawn on a canvas 100 units wide with square units, so text can be
wrapped from the box width. Each helper writes one PNG into the folder set by setup().
"""
import os
import textwrap
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Rectangle, Circle

C = dict(blue="#257de0", orange="#f47230", aqua="#00b894", yellow="#f2a600",
         magenta="#ee7fac", green="#008a17", violet="#6a4ce2", red="#ec4647",
         grey="#666666", ink="#191919")
T = dict(blue="#dbeafb", orange="#fde3d6", aqua="#d4f3ec", yellow="#fcefcc",
         magenta="#fbe3ed", green="#d4ecd8", violet="#e3defa", red="#fbdcdc",
         grey="#eeeeee", white="#ffffff")
CYCLE = ["blue", "orange", "aqua", "violet", "yellow", "green", "magenta", "red"]

plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 11})
ASSETS = "."
W_IN = 12.0


def setup(build_file):
    """Call as setup(__file__) from <notes>/_build/figs.py."""
    global ASSETS
    ASSETS = os.path.join(os.path.dirname(os.path.abspath(build_file)), "..", "assets")
    os.makedirs(ASSETS, exist_ok=True)


def col(i):
    return CYCLE[i % len(CYCLE)]


def canvas(H, w=W_IN):
    fig, ax = plt.subplots(figsize=(w, w * H / 100), dpi=110)
    ax.set_xlim(0, 100)
    ax.set_ylim(0, H)
    ax.axis("off")
    fig.subplots_adjust(0, 0, 1, 1)
    ax._w_in = w
    return fig, ax


def chars(ax, width, fs, bold=False):
    """How many characters fit in `width` canvas units at font size fs."""
    per = (0.62 if bold else 0.56) * fs / 72
    return max(6, int((width * ax._w_in / 100 - 0.08) / per))


def wrap(ax, text, width, fs, bold=False):
    n = chars(ax, width, fs, bold)
    return "\n".join(textwrap.fill(p, n, break_long_words=False) if p else ""
                     for p in str(text).split("\n"))


def text(ax, x, y, s, fs=11, bold=False, color=None, ha="center", va="center", width=None, **kw):
    if width:
        s = wrap(ax, s, width, fs, bold)
    ax.text(x, y, s, fontsize=fs, fontweight="bold" if bold else "normal",
            color=color or C["ink"], ha=ha, va=va, linespacing=1.25, zorder=5, **kw)


def rect(ax, x, y, w, h, fill="blue", edge=None, rad=1.0, lw=1.5, ls="-", z=2):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle=f"round,pad=0,rounding_size={rad}",
                                fc=T.get(fill, fill), ec=C.get(edge or fill, edge or "#555555"),
                                lw=lw, ls=ls, zorder=z))


def box(ax, x, y, w, h, s, fill="blue", fs=11, bold=False, **kw):
    """x, y = lower-left corner; text is wrapped to the box width."""
    rect(ax, x, y, w, h, fill, **kw)
    text(ax, x + w / 2, y + h / 2, s, fs=fs, bold=bold, width=w)


def arrow(ax, p1, p2, label=None, color="#444444", lw=1.6, rad=0.0, both=False, ls="-",
          fs=9.5, off=(0, 0), z=3):
    ax.add_patch(FancyArrowPatch(p1, p2, arrowstyle="<|-|>" if both else "-|>", mutation_scale=14,
                                 color=color, lw=lw, ls=ls, connectionstyle=f"arc3,rad={rad}",
                                 shrinkA=1.5, shrinkB=1.5, zorder=z))
    if label:
        ax.text((p1[0] + p2[0]) / 2 + off[0], (p1[1] + p2[1]) / 2 + off[1], label, ha="center",
                va="center", fontsize=fs, color=C["ink"], zorder=6,
                bbox=dict(boxstyle="round,pad=0.15", fc="white", ec="none"))


def heading(ax, H, title, sub=None):
    text(ax, 50, H - 2.2, title, fs=15, bold=True)
    if sub:
        text(ax, 50, H - 5.4, sub, fs=10.5, color=C["grey"])


def save(fig, name):
    fig.savefig(os.path.join(ASSETS, name + ".png"), bbox_inches="tight", pad_inches=0.15,
                facecolor="white")
    plt.close(fig)


# ---------------------------------------------------------------- memory map
def mindmap(name, center, branches, note=None):
    """branches = [(label, [leaf, ...]), ...]; half go right, half go left."""
    half = (len(branches) + 1) // 2
    sides = [branches[:half], branches[half:]]
    line, gap = 2.35, 2.2

    def bh(b):
        return max(5.0, len(b[1]) * line + 1.2)

    heights = [sum(bh(b) + gap for b in s) for s in sides]
    H = max(heights + [30]) + (8 if note else 4)
    fig, ax = canvas(H)
    cy = (H + (4 if note else 0)) / 2
    k = 0
    for si, side in enumerate(sides):
        d = 1 if si == 0 else -1
        y = cy + heights[si] / 2
        for label, leaves in side:
            h = bh((label, leaves))
            mid = y - h / 2 - gap / 2
            c = col(k)
            k += 1
            bx = 50 + d * 19 - 8
            arrow_start = (50 + d * 8.5, cy)
            ax.add_patch(FancyArrowPatch(arrow_start, (bx if d > 0 else bx + 16, mid), arrowstyle="-",
                                         color=C[c], lw=2.2,
                                         connectionstyle="arc3,rad=0.0", zorder=1))
            box(ax, bx, mid - 2.8, 16, 5.6, label, fill=c, fs=10.5, bold=True)
            edge = 50 + d * 27
            spine = 50 + d * 29
            top = mid + (len(leaves) - 1) * line / 2
            bot = mid - (len(leaves) - 1) * line / 2
            ax.plot([edge, spine], [mid, mid], color=C[c], lw=1.4)
            ax.plot([spine, spine], [bot, top], color=C[c], lw=1.4)
            for i, leaf in enumerate(leaves):
                ly = top - i * line
                ax.plot([spine, spine + d * 1.0], [ly, ly], color=C[c], lw=1.4)
                text(ax, spine + d * 1.5, ly, leaf, fs=10, ha="left" if d > 0 else "right")
            y -= h + gap
    ax.add_patch(Circle((50, cy), 9, fc=C["ink"], ec=C["ink"], zorder=4))
    text(ax, 50, cy, center, fs=12, bold=True, color="white", width=17)
    if note:
        text(ax, 50, 2.2, note, fs=10.5, color=C["red"], bold=True)
    save(fig, name)


# ---------------------------------------------------------------- numbered snake flow
def flow(name, title, steps, ncol=4, sub=None, note=None, bh=10.0, fs=10.5, number=True):
    nrow = (len(steps) + ncol - 1) // ncol
    gy = 5.0
    H = 9 + (3 if sub else 0) + nrow * bh + (nrow - 1) * gy + (6 if note else 2)
    fig, ax = canvas(H)
    heading(ax, H, title, sub)
    top = H - (9 + (3 if sub else 0))
    bw = (96 - (ncol - 1) * 4) / ncol
    pos = []
    for i, s in enumerate(steps):
        r, c = divmod(i, ncol)
        if r % 2:
            c = ncol - 1 - c
        x, y = 2 + c * (bw + 4), top - bh - r * (bh + gy)
        box(ax, x, y, bw, bh, f"{i + 1}. {s}" if number else s, fill=col(i), fs=fs)
        pos.append((x, y))
    for (x1, y1), (x2, y2) in zip(pos, pos[1:]):
        if y1 == y2:
            a, b = ((x1 + bw, y1 + bh / 2), (x2, y2 + bh / 2)) if x2 > x1 else \
                   ((x1, y1 + bh / 2), (x2 + bw, y2 + bh / 2))
        else:
            a, b = (x1 + bw / 2, y1), (x2 + bw / 2, y2 + bh)
        arrow(ax, a, b)
    if note:
        text(ax, 50, 2.6, note, fs=10, color=C["red"], width=96)
    save(fig, name)


# ---------------------------------------------------------------- card grid
def cards(name, title, items, ncol=3, sub=None, note=None, ch=17.0, fs=10):
    """items = [(head, body) or (head, body, example), ...]"""
    nrow = (len(items) + ncol - 1) // ncol
    H = 9 + (3 if sub else 0) + nrow * ch + (nrow - 1) * 2 + (6 if note else 2)
    fig, ax = canvas(H)
    heading(ax, H, title, sub)
    top = H - (9 + (3 if sub else 0))
    cw = (96 - (ncol - 1) * 2) / ncol
    for i, it in enumerate(items):
        r, c = divmod(i, ncol)
        x, y = 2 + c * (cw + 2), top - ch - r * (ch + 2)
        rect(ax, x, y, cw, ch, fill=col(i))
        text(ax, x + cw / 2, y + ch - 2.8, it[0], fs=11.5, bold=True, width=cw)
        ex = it[2] if len(it) > 2 else None
        text(ax, x + cw / 2, y + (ch - 4) / 2 + (1.5 if ex else 0), it[1], fs=fs, width=cw - 1)
        if ex:
            text(ax, x + cw / 2, y + 2.4, ex, fs=9, color=C["grey"], width=cw - 1, style="italic")
    if note:
        text(ax, 50, 2.6, note, fs=10, color=C["red"], width=96)
    save(fig, name)


# ---------------------------------------------------------------- layered stack
def stack(name, title, layers, sub=None, note=None, lh=7.0, side=None):
    """layers = [(label, detail), ...] listed TOP first. side = text of a vertical bar."""
    H = 9 + (3 if sub else 0) + len(layers) * (lh + 1) + (6 if note else 2)
    fig, ax = canvas(H)
    heading(ax, H, title, sub)
    y = H - (9 + (3 if sub else 0))
    right = 86 if side else 96
    for i, (lab, det) in enumerate(layers):
        y -= lh
        rect(ax, 4, y, right - 4, lh, fill=col(i))
        text(ax, 18, y + lh / 2, lab, fs=11, bold=True, width=27)
        ax.plot([32, 32], [y + 0.8, y + lh - 0.8], color=C[col(i)], lw=1)
        text(ax, (32 + right) / 2, y + lh / 2, det, fs=10.2, width=right - 34)
        y -= 1
    if side:
        hh = len(layers) * (lh + 1) - 1
        rect(ax, 88, y + 1, 8, hh, fill="grey")
        text(ax, 92, y + 1 + hh / 2, side, fs=11, bold=True, rotation=90)
    if note:
        text(ax, 50, 2.6, note, fs=10, color=C["red"], width=96)
    save(fig, name)


# ---------------------------------------------------------------- cycle
def cycle(name, title, items, center="", sub=None, note=None):
    import math
    H = 62 + (4 if note else 0)
    fig, ax = canvas(H)
    heading(ax, H, title, sub)
    cx, cy, rx, ry = 50, (H - 7 + (4 if note else 0)) / 2, 34, 20.5
    n = len(items)
    bw, bh = (22, 9) if n <= 6 else (19, 8.6)
    pts = []
    for i in range(n):
        a = math.pi / 2 - 2 * math.pi * i / n
        pts.append((cx + rx * math.cos(a), cy + ry * math.sin(a)))
    for i in range(n):
        arrow(ax, pts[i], pts[(i + 1) % n], rad=-0.22, z=1, color="#999999", lw=1.8)
    for i, (x, y) in enumerate(pts):
        box(ax, x - bw / 2, y - bh / 2, bw, bh, f"{i + 1}. {items[i]}", fill=col(i), fs=10.2, z=2)
    if center:
        text(ax, cx, cy, center, fs=13, bold=True, width=26)
    if note:
        text(ax, 50, 2.4, note, fs=10, color=C["red"], width=96)
    save(fig, name)


# ---------------------------------------------------------------- top-down tree
def tree(name, title, root, children, sub=None, note=None, fs=10):
    """children = [(label, [leaf, ...]), ...]"""
    n = len(children)
    cw = (96 - (n - 1) * 1.6) / n
    lh = 6.4
    most = max(len(c[1]) for c in children)
    H = 9 + (3 if sub else 0) + 7 + 6 + 7 + most * (lh + 1.2) + (7 if note else 2)
    fig, ax = canvas(H)
    heading(ax, H, title, sub)
    y = H - (9 + (3 if sub else 0)) - 6
    box(ax, 30, y, 40, 6, root, fill="grey", fs=12, bold=True)
    bus = y - 3
    ax.plot([50, 50], [y, bus], color="#666666", lw=1.4)
    xs = [2 + i * (cw + 1.6) + cw / 2 for i in range(n)]
    ax.plot([xs[0], xs[-1]], [bus, bus], color="#666666", lw=1.4)
    for i, (lab, leaves) in enumerate(children):
        x = xs[i] - cw / 2
        arrow(ax, (xs[i], bus), (xs[i], bus - 3))
        cy = bus - 3 - 7
        box(ax, x, cy, cw, 7, lab, fill=col(i), fs=fs + 0.6, bold=True)
        ly = cy - 1.2
        for leaf in leaves:
            ly -= lh
            box(ax, x, ly, cw, lh, leaf, fill="white", edge=col(i), fs=fs - 0.6)
            ly -= 1.2
    if note:
        text(ax, 50, 2.8, note, fs=10, color=C["red"], width=96)
    save(fig, name)


# ---------------------------------------------------------------- side-by-side columns
def compare(name, title, columns, sub=None, note=None, rh=6.6, fs=10, labels=None):
    """columns = [(head, [row, ...]), ...]; labels = optional row names on the left."""
    n = len(columns)
    rows = max(len(c[1]) for c in columns)
    H = 9 + (3 if sub else 0) + 7 + rows * (rh + 1) + (7 if note else 2)
    fig, ax = canvas(H)
    heading(ax, H, title, sub)
    left = 18 if labels else 2
    cw = (98 - left - (n - 1) * 1.5) / n
    top = H - (9 + (3 if sub else 0))
    for i, (head, items) in enumerate(columns):
        x = left + i * (cw + 1.5)
        box(ax, x, top - 6, cw, 6, head, fill=col(i), fs=11.5, bold=True)
        y = top - 7
        for r in items:
            y -= rh
            box(ax, x, y, cw, rh, r, fill="white", edge=col(i), fs=fs)
            y -= 1
    if labels:
        y = top - 7
        for lab in labels:
            y -= rh
            box(ax, 1, y, 16, rh, lab, fill="grey", fs=fs, bold=True)
            y -= 1
    if note:
        text(ax, 50, 2.8, note, fs=10, color=C["red"], width=96)
    save(fig, name)


# ---------------------------------------------------------------- free block diagram
def blocks(name, title, H, nodes, edges=(), groups=(), sub=None, note=None, fs=10.5):
    """nodes  = {id: (x, y, w, h, text, colour)}        x, y = lower-left corner
    edges  = [(a, b)] or [(a, b, label)] or [(a, b, label, {arrow options})]
    groups = [(x, y, w, h, label, colour)] dashed frames drawn behind."""
    fig, ax = canvas(H)
    if title:
        heading(ax, H, title, sub)
    for x, y, w, h, lab, c in groups:
        rect(ax, x, y, w, h, fill="white", edge=c, ls="--", z=0)
        text(ax, x + w / 2, y + h - 2, lab, fs=10.5, bold=True, color=C[c])
    for x, y, w, h, s, c in nodes.values():
        box(ax, x, y, w, h, s, fill=c, fs=fs)

    def side(a, b):
        ax_, ay, aw, ah = a[:4]
        bx, by, bw, bh = b[:4]
        acx, acy, bcx, bcy = ax_ + aw / 2, ay + ah / 2, bx + bw / 2, by + bh / 2
        # facing sides: stacked boxes join top/bottom, side-by-side boxes join left/right
        if by + bh <= ay or ay + ah <= by:
            lo, hi = max(ax_, bx), min(ax_ + aw, bx + bw)
            if hi - lo > 1:
                m = (lo + hi) / 2
                return ((m, ay), (m, by + bh)) if bcy < acy else ((m, ay + ah), (m, by))
            return ((acx, ay if bcy < acy else ay + ah), (bcx, by + bh if bcy < acy else by))
        lo, hi = max(ay, by), min(ay + ah, by + bh)
        m = (lo + hi) / 2
        return ((ax_ + aw, m), (bx, m)) if bcx > acx else ((ax_, m), (bx + bw, m))

    for e in edges:
        a, b = nodes[e[0]], nodes[e[1]]
        p1, p2 = side(a, b)
        arrow(ax, p1, p2, e[2] if len(e) > 2 else None, **(e[3] if len(e) > 3 else {}))
    if note:
        text(ax, 50, 2.6, note, fs=10, color=C["red"], width=96)
    save(fig, name)


# ---------------------------------------------------------------- bar chart (marks / hours)
def share_chart(name, title, labels, series):
    """series = [(legend, [values], colour), ...] shown as % of each series total."""
    import numpy as np
    fig, ax = plt.subplots(figsize=(11, 4.8), dpi=110)
    x = np.arange(len(labels))
    w = 0.8 / len(series)
    for i, (leg, vals, c) in enumerate(series):
        tot = sum(vals)
        pct = [100 * v / tot for v in vals]
        xs = x - 0.4 + w / 2 + i * w
        ax.bar(xs, pct, w * 0.94, label=leg, color=C[c])
        for xx, p, v in zip(xs, pct, vals):
            ax.text(xx, p + 0.6, str(v), ha="center", fontsize=9, color=C["grey"])
    ax.set_xticks(x)
    ax.set_xticklabels(labels, fontsize=9.5)
    ax.set_ylabel("share of total (%)", color=C["grey"])
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    ax.set_title(title, fontsize=13, fontweight="bold", loc="left")
    ax.legend(frameon=False)
    save(fig, name)

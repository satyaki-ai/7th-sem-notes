"""Drawing helpers for the IoT exam diagrams (matplotlib): boxes, arrows, circuit symbols.
Coordinates are in a 0..W x 0..H data space; every figure saves PNG + SVG."""
import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Circle, Wedge, Rectangle

ASSETS = os.path.join(os.path.dirname(__file__), "..", "assets")

# Validated categorical hues (dataviz reference palette) + light tints for box fills
C = dict(blue="#257de0", orange="#f47230", aqua="#00b894", yellow="#f2a600",
         magenta="#ee7fac", green="#008a17", violet="#6a4ce2", red="#ec4647",
         grey="#666666", ink="#191919")
T = dict(blue="#dbeafb", orange="#fde3d6", aqua="#d4f3ec", yellow="#fcefcc",
         magenta="#fbe3ed", green="#d4ecd8", violet="#e3defa", red="#fbdcdc",
         grey="#eeeeee", white="#ffffff")

plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 11,
                     "svg.fonttype": "none"})


def canvas(w=12, h=7, W=100, H=60):
    fig, ax = plt.subplots(figsize=(w, h), dpi=110)
    ax.set_xlim(0, W); ax.set_ylim(0, H); ax.axis("off")
    fig.patch.set_facecolor("white")
    return fig, ax


def box(ax, x, y, w, h, text, fill="blue", edge=None, fs=11, bold=False,
        tc=None, rad=1.2, ls="-", lw=1.6, align="center"):
    """x,y = lower-left corner."""
    fc = T.get(fill, fill)
    ec = C.get(edge or fill, edge or "#444444")
    p = FancyBboxPatch((x, y), w, h, boxstyle=f"round,pad=0,rounding_size={rad}",
                       fc=fc, ec=ec, lw=lw, ls=ls)
    ax.add_patch(p)
    tx = x + w / 2 if align == "center" else x + 1
    ax.text(tx, y + h / 2, text, ha=align, va="center", fontsize=fs,
            color=tc or C["ink"], fontweight="bold" if bold else "normal",
            wrap=True, linespacing=1.25)
    return (x, y, w, h)


def arrow(ax, p1, p2, text=None, color="#444444", lw=1.8, style="-|>",
          ls="-", fs=9.5, rad=0.0, toff=(0, 1.2), both=False):
    a = FancyArrowPatch(p1, p2, arrowstyle=("<|-|>" if both else style),
                        mutation_scale=16, color=color, lw=lw, ls=ls,
                        connectionstyle=f"arc3,rad={rad}", shrinkA=2, shrinkB=2)
    ax.add_patch(a)
    if text:
        mx, my = (p1[0] + p2[0]) / 2 + toff[0], (p1[1] + p2[1]) / 2 + toff[1]
        ax.text(mx, my, text, ha="center", va="center", fontsize=fs, color=C["ink"],
                bbox=dict(boxstyle="round,pad=0.2", fc="white", ec="none", alpha=0.9))


def title(ax, text, sub=None, H=60, W=100):
    ax.text(W / 2, H - 1.5, text, ha="center", va="top", fontsize=15, fontweight="bold",
            color=C["ink"])
    if sub:
        ax.text(W / 2, H - 5.2, sub, ha="center", va="top", fontsize=10.5, color=C["grey"])


def note(ax, x, y, text, fs=9.5, color=None, ha="left", style="italic"):
    ax.text(x, y, text, ha=ha, va="center", fontsize=fs, color=color or C["grey"],
            style=style)


def save(fig, name):
    os.makedirs(ASSETS, exist_ok=True)
    fig.savefig(os.path.join(ASSETS, name + ".png"), bbox_inches="tight", pad_inches=0.15,
                facecolor="white")
    fig.savefig(os.path.join(ASSETS, name + ".svg"), bbox_inches="tight", pad_inches=0.15,
                facecolor="white")
    plt.close(fig)
    print("saved", name)


def card_grid(name, head, sub, cards, ncol=3, w=12.5, h=7.8):
    """cards = [(title, body, example, colour), ...] drawn as a grid of rounded cards."""
    nrow = (len(cards) + ncol - 1) // ncol
    H = 10 + nrow * 19.5
    fig, ax = canvas(w, h * H / 68.5, 100, H)
    title(ax, head, sub, H=H)
    cw = (96 - (ncol - 1) * 2) / ncol
    for i, (t, b, e, col) in enumerate(cards):
        r, c = divmod(i, ncol)
        x, y = 2 + c * (cw + 2), H - 27 - r * 19.5
        box(ax, x, y, cw, 17, "", fill=col)
        ax.text(x + cw / 2, y + 13.6, t, ha="center", fontsize=12, fontweight="bold", color=C["ink"])
        ax.text(x + cw / 2, y + 8, b, ha="center", va="center", fontsize=9.8, color=C["ink"])
        ax.text(x + cw / 2, y + 2.6, e, ha="center", fontsize=9.5, color=C["grey"], style="italic")
    save(fig, name)


# ---------------------------------------------------------------- circuit symbols
# Each element is drawn along the straight segment p1 -> p2 (horizontal or vertical
# or any angle); wires fill the gap between the ends and the symbol in the middle.
import numpy as np


def _frame(p1, p2):
    p1, p2 = np.array(p1, float), np.array(p2, float)
    d = p2 - p1; L = np.hypot(*d); u = d / L; n = np.array([-u[1], u[0]])
    return p1, p2, L, u, n


def wire(ax, *pts, color="#222222", lw=1.8):
    xs, ys = zip(*pts)
    ax.plot(xs, ys, color=color, lw=lw, solid_capstyle="round", zorder=3)


def dot(ax, p, r=0.45, color="#222222"):
    ax.add_patch(Circle(p, r, color=color, zorder=4))


def resistor(ax, p1, p2, label=None, size=6, amp=1.1, color="#222222", lw=1.8, loff=2.2, fs=10.5):
    p1, p2, L, u, n = _frame(p1, p2)
    a = p1 + u * (L - size) / 2; b = a + u * size
    k = 6; pts = [a]
    for i in range(1, 2 * k):
        pts.append(a + u * size * i / (2 * k) + n * amp * (1 if i % 2 else -1))
    pts.append(b)
    wire(ax, p1, a, color=color, lw=lw); wire(ax, b, p2, color=color, lw=lw)
    xs, ys = zip(*pts); ax.plot(xs, ys, color=color, lw=lw, zorder=3)
    if label:
        c = (a + b) / 2 + n * loff
        ax.text(*c, label, ha="center", va="center", fontsize=fs, color=C["ink"])


def capacitor(ax, p1, p2, label=None, gap=1.2, plate=2.6, color="#222222", lw=1.8, loff=3.0, fs=10.5, cpe=False):
    p1, p2, L, u, n = _frame(p1, p2)
    m = (p1 + p2) / 2; a = m - u * gap / 2; b = m + u * gap / 2
    wire(ax, p1, a, color=color, lw=lw); wire(ax, b, p2, color=color, lw=lw)
    if cpe:   # CPE symbol: two arrow-head ">" shapes instead of flat plates
        for c in (a, b):
            q1 = c + n * plate / 2 - u * 0.6; q2 = c + n * 0 + u * 0.0; q3 = c - n * plate / 2 - u * 0.6
            wire(ax, q1, q2, q3, color=color, lw=lw + 0.4)
    else:
        for c in (a, b):
            wire(ax, c + n * plate / 2, c - n * plate / 2, color=color, lw=lw + 0.6)
    if label:
        c = m + n * loff
        ax.text(*c, label, ha="center", va="center", fontsize=fs, color=C["ink"])


def cpe(ax, p1, p2, label=None, **kw):
    capacitor(ax, p1, p2, label=label, cpe=True, **kw)


def inductor(ax, p1, p2, label=None, size=6, color="#222222", lw=1.8, loff=2.2, fs=10.5, loops=4):
    p1, p2, L, u, n = _frame(p1, p2)
    a = p1 + u * (L - size) / 2; b = a + u * size
    wire(ax, p1, a, color=color, lw=lw); wire(ax, b, p2, color=color, lw=lw)
    t = np.linspace(0, np.pi * loops, 200)
    s = np.linspace(0, size, 200)
    pts = [a + u * si + n * abs(np.sin(ti)) * 1.2 for si, ti in zip(s, t)]
    xs, ys = zip(*pts); ax.plot(xs, ys, color=color, lw=lw, zorder=3)
    if label:
        c = (a + b) / 2 + n * loff
        ax.text(*c, label, ha="center", va="center", fontsize=fs, color=C["ink"])


def source(ax, p1, p2, label=None, r=2.0, kind="ac", color="#222222", lw=1.8, fs=10.5, loff=3.6):
    p1, p2, L, u, n = _frame(p1, p2)
    m = (p1 + p2) / 2
    wire(ax, p1, m - u * r, color=color, lw=lw); wire(ax, m + u * r, p2, color=color, lw=lw)
    ax.add_patch(Circle(m, r, fc="white", ec=color, lw=lw, zorder=3))
    if kind == "ac":
        t = np.linspace(-1, 1, 50)
        ax.plot(m[0] + t * r * 0.6, m[1] + np.sin(t * np.pi) * r * 0.35, color=color, lw=1.4, zorder=4)
    else:
        ax.text(m[0], m[1], kind, ha="center", va="center", fontsize=fs - 1, zorder=4)
    if label:
        c = m + n * loff
        ax.text(*c, label, ha="center", va="center", fontsize=fs, color=C["ink"])


def ground(ax, p, color="#222222"):
    x, y = p
    for i, w in enumerate([2.2, 1.4, 0.6]):
        ax.plot([x - w, x + w], [y - i * 0.6, y - i * 0.6], color=color, lw=1.8)


def opamp(ax, x, y, size=8, color="#222222", label=None, flip=False):
    """Triangle pointing right; (x,y) = middle of the input side. Returns (in-, in+, out).
    flip=True puts the + input on top."""
    h = size * 0.6
    tri = plt.Polygon([(x, y + h), (x, y - h), (x + size, y)], fc="white", ec=color, lw=1.8, zorder=3)
    ax.add_patch(tri)
    sm, sp = (-1, 1) if flip else (1, -1)
    ax.text(x + 1.1, y + sm * h * 0.45, "−", fontsize=12, va="center", zorder=4)
    ax.text(x + 1.1, y + sp * h * 0.45, "+", fontsize=11, va="center", zorder=4)
    if label:
        ax.text(x + size * 0.38, y, label, fontsize=8.5, va="center", zorder=4)
    return (x, y + sm * h * 0.45), (x, y + sp * h * 0.45), (x + size, y)


def styled_axes(ax, xlabel=None, ylabel=None, title_=None):
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    ax.spines["left"].set_color("#bbbbbb"); ax.spines["bottom"].set_color("#bbbbbb")
    ax.tick_params(colors=C["grey"])
    ax.grid(True, color="#eeeeee"); ax.set_axisbelow(True)
    if xlabel: ax.set_xlabel(xlabel, color=C["grey"])
    if ylabel: ax.set_ylabel(ylabel, color=C["grey"])
    if title_: ax.set_title(title_, fontsize=12.5, fontweight="bold", loc="left", color=C["ink"])


def step_flow(name, head, sub, steps, ncol=4, w=13, cols=None, loop_note=None):
    """Numbered steps laid out in rows of `ncol` (left→right, then next row), with arrows."""
    cols = cols or ["blue", "aqua", "green", "yellow", "orange", "red", "violet", "magenta"]
    nrow = (len(steps) + ncol - 1) // ncol
    H = 12 + nrow * 17 + (5 if loop_note else 0)
    fig, ax = canvas(w, w * H / 100 * 0.62, 100, H)
    title(ax, head, sub, H=H)
    bw = (96 - (ncol - 1) * 5) / ncol
    pos = []
    for i, st in enumerate(steps):
        r, c = divmod(i, ncol)
        if r % 2:                      # snake: odd rows run right-to-left
            c = ncol - 1 - c
        x, y = 2 + c * (bw + 5), H - 24 - r * 17
        box(ax, x, y, bw, 11.5, f"{i + 1}  {st}", fill=cols[i % len(cols)], fs=9.6)
        pos.append((x, y))
    for i in range(len(steps) - 1):
        (x1, y1), (x2, y2) = pos[i], pos[i + 1]
        if y1 == y2 and x2 > x1:
            arrow(ax, (x1 + bw, y1 + 5.75), (x2, y2 + 5.75))
        elif y1 == y2:
            arrow(ax, (x1, y1 + 5.75), (x2 + bw, y2 + 5.75))
        else:
            arrow(ax, (x1 + bw / 2, y1), (x2 + bw / 2, y2 + 11.5))
    if loop_note:
        note(ax, 50, 2.5, loop_note, ha="center", fs=9.6, color=C["red"])
    save(fig, name)

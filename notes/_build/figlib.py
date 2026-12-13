"""Tiny box-and-arrow drawing helpers for exam diagrams (matplotlib).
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

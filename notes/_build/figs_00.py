"""Charts for 00_PYQ_Analysis: topic frequency + unit marks vs lecture hours."""
from figlib import *
import numpy as np

# ---- topic -> (marks in 2024-25 paper, times asked, tier) ----
topics = [
    ("E-payment (e-cash, risks, SET, EFT, e-cheque)", 26, 6, 1),
    ("E-commerce: definition, pros & cons", 12, 4, 1),
    ("Cyber law, cyber crime, rules & regulations", 11, 3, 1),
    ("Firewall (benefits, functions, types)", 15, 3, 1),
    ("EDI (meaning, layers, agreement)", 15, 3, 1),
    ("WAP, handheld devices, infrastructure", 16, 4, 1),
    ("Call center / Four C's", 6, 2, 1),
    ("Supply chain management", 6, 2, 1),
    ("Business models (B2B, C2C, key elements)", 2, 2, 2),
    ("E-marketing (telemarketing, home shopping)", 2, 2, 2),
    ("E-strategy", 1, 1, 2),
    ("ERP (10 lecture hours!)", 0, 0, 2),
    ("Cryptography, digital signature, PKI", 0, 0, 2),
]
topics.sort(key=lambda t: t[1])
tier_col = {1: C["red"], 2: C["orange"], 3: C["green"]}
fig, ax = plt.subplots(figsize=(11, 6.6), dpi=110)
y = np.arange(len(topics))
for i, (name, m, n, t) in enumerate(topics):
    ax.barh(i, max(m, 0.15), color=tier_col[t], height=0.62)
    ax.text(m + 0.4, i, f"{m} mark{'s' if m != 1 else ''}  ({n} question{'s' if n != 1 else ''})", va="center",
            fontsize=10, color=C["ink"])
ax.set_yticks(y, [t[0] for t in topics], fontsize=10.5)
ax.set_xlabel("Marks available in the 2024-25 paper (all choices counted)", color=C["grey"])
ax.set_xlim(0, 32)
for s in ("top", "right"):
    ax.spines[s].set_visible(False)
ax.spines["left"].set_color("#bbbbbb"); ax.spines["bottom"].set_color("#bbbbbb")
ax.tick_params(colors=C["grey"]); ax.xaxis.grid(True, color="#eeeeee"); ax.set_axisbelow(True)
from matplotlib.patches import Patch
ax.legend(handles=[Patch(color=C["red"], label="Tier 1: asked as a 5/15-mark question"),
                   Patch(color=C["orange"], label="Tier 2: 1-mark only, or heavy syllabus weight")],
          loc="lower right", frameon=False, fontsize=10)
ax.set_title("E-Commerce & ERP: where the marks were (2024-25 paper)", fontsize=14,
             fontweight="bold", loc="left", color=C["ink"])
fig.tight_layout()
save(fig, "pyq_frequency")

# ---- unit share of marks vs share of lecture hours ----
units = ["1 Overview\n& cyber law", "2 Tech/\nWAP", "3 Business\nmodels", "4 E-strategy",
         "5 Four C's", "6 SCM", "7 E-payment", "8 E-mktg", "9 EDI", "10 Security", "11 ERP"]
hours = np.array([3, 5, 2, 2, 6, 3, 1, 1, 2, 4, 10])
marks = np.array([23, 16, 2, 1, 6, 6, 26, 2, 15, 15, 0])
hp, mp = hours / hours.sum() * 100, marks / marks.sum() * 100
fig, ax = plt.subplots(figsize=(12, 5.4), dpi=110)
x = np.arange(len(units)); w = 0.38
ax.bar(x - w / 2 - 0.01, mp, w, color=C["blue"], label="% of paper marks (2024-25)")
ax.bar(x + w / 2 + 0.01, hp, w, color=C["grey"], alpha=0.45, label="% of syllabus lecture hours")
for i in range(len(units)):
    ax.text(x[i] - w / 2, mp[i] + 0.6, f"{mp[i]:.0f}%", ha="center", fontsize=9, color=C["ink"])
ax.set_xticks(x, units, fontsize=9.5)
ax.set_ylabel("Percent", color=C["grey"])
for s in ("top", "right"):
    ax.spines[s].set_visible(False)
ax.yaxis.grid(True, color="#eeeeee"); ax.set_axisbelow(True); ax.tick_params(colors=C["grey"])
ax.legend(frameon=False, loc="upper left", bbox_to_anchor=(0.24, 1.0)); ax.set_ylim(0, 28)
ax.set_title("80/20: Units 1, 2, 7, 9, 10 = 36% of the hours but 85% of the marks",
             fontsize=13.5, fontweight="bold", loc="left", color=C["ink"])
ax.annotate("ERP: 26% of hours,\n0 marks last year (risky to skip!)", xy=(10 + w / 2, hp[10]),
            xytext=(7.3, 20.5), fontsize=9.5, color=C["ink"],
            arrowprops=dict(arrowstyle="->", color="#444444"))
fig.tight_layout()
save(fig, "00_unit_marks_vs_hours")

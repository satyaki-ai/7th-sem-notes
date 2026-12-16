"""Charts for 00_PYQ_Analysis (IoT): topic marks + unit marks vs lecture hours."""
from figlib import *
import numpy as np
from matplotlib.patches import Patch

# ---- topic -> (marks available in 2024-25 paper, times asked, tier) ----
topics = [
    ("SAW sensors (temperature, gas)", 9, 2, 1),
    ("Humidity sensors", 7, 1, 1),
    ("Sensor types: capacitive, resistive, pressure", 7, 3, 1),
    ("Toxic gases in coal mines + gas sensors", 15, 3, 1),
    ("Why monitor environmental parameters", 7, 3, 1),
    ("Equivalent circuit + impedance spectroscopy", 15, 2, 1),
    ("Smart sensors: importance & adoption", 6, 2, 1),
    ("Silicon technology in smart sensors", 11, 2, 1),
    ("Interface circuits", 6, 2, 1),
    ("AI in smart sensors", 8, 1, 1),
    ("Applications: healthcare, agriculture, consumer", 12, 2, 1),
    ("Anodization (fabrication)", 5, 1, 1),
    ("Sensor characteristics (sensitivity …)", 1, 1, 2),
    ("Fractional-order element / CPE", 1, 1, 2),
    ("Sol-gel / film deposition", 1, 1, 2),
    ("IoT-A (outside syllabus)", 1, 1, 3),
]
topics.sort(key=lambda t: t[1])
tier_col = {1: C["red"], 2: C["orange"], 3: C["grey"]}
fig, ax = plt.subplots(figsize=(11, 7.2), dpi=110)
for i, (name, m, n, t) in enumerate(topics):
    ax.barh(i, m, color=tier_col[t], height=0.62)
    ax.text(m + 0.25, i, f"{m} mark{'s' if m != 1 else ''}  ({n} question{'s' if n != 1 else ''})",
            va="center", fontsize=9.8, color=C["ink"])
ax.set_yticks(range(len(topics)), [t[0] for t in topics], fontsize=10.2)
ax.set_xlabel("Marks available in the 2024-25 paper (all choices counted)", color=C["grey"])
ax.set_xlim(0, 20)
for s in ("top", "right"):
    ax.spines[s].set_visible(False)
ax.spines["left"].set_color("#bbbbbb"); ax.spines["bottom"].set_color("#bbbbbb")
ax.tick_params(colors=C["grey"]); ax.xaxis.grid(True, color="#eeeeee"); ax.set_axisbelow(True)
ax.legend(handles=[Patch(color=C["red"], label="Tier 1: asked as a 5/15-mark question"),
                   Patch(color=C["orange"], label="Tier 2: 1-mark only (but core syllabus)"),
                   Patch(color=C["grey"], label="Outside the syllabus")],
          loc="lower right", frameon=False, fontsize=10)
ax.set_title("Internet of Things: where the marks were (2024-25 paper)", fontsize=14,
             fontweight="bold", loc="left", color=C["ink"])
fig.tight_layout()
save(fig, "pyq_frequency")

# ---- unit share of marks vs share of lecture hours ----
units = ["1 Environment\nmonitoring", "2 Sensors\n(cap, res, SAW)", "3 Characteristics,\nCPE, impedance",
         "4 Architecture\n& fabrication", "5 Interface,\nsilicon, future", "6 Recent\ntrends", "Extra:\nIoT basics"]
hours = np.array([7, 8, 11, 10, 7, 5, 0])
marks = np.array([12, 33, 23, 6, 17, 20, 1])
hp, mp = hours / hours.sum() * 100, marks / marks.sum() * 100
fig, ax = plt.subplots(figsize=(12, 5.4), dpi=110)
x = np.arange(len(units)); w = 0.38
ax.bar(x - w / 2 - 0.01, mp, w, color=C["blue"], label="% of paper marks (2024-25)")
ax.bar(x + w / 2 + 0.01, hp, w, color=C["grey"], alpha=0.45, label="% of syllabus lecture hours")
for i in range(len(units)):
    ax.text(x[i] - w / 2, mp[i] + 0.6, f"{mp[i]:.0f}%", ha="center", fontsize=9, color=C["ink"])
    if hours[i]:
        ax.text(x[i] + w / 2, hp[i] + 0.6, f"{hours[i]} L", ha="center", fontsize=8.5, color=C["grey"])
ax.set_xticks(x, units, fontsize=9.5)
ax.set_ylabel("Percent", color=C["grey"])
for s in ("top", "right"):
    ax.spines[s].set_visible(False)
ax.yaxis.grid(True, color="#eeeeee"); ax.set_axisbelow(True); ax.tick_params(colors=C["grey"])
ax.legend(frameon=False, loc="upper right"); ax.set_ylim(0, 34)
ax.set_title("80/20: Units 2, 5 and 6 = 42% of the hours but 62% of the marks",
             fontsize=13.5, fontweight="bold", loc="left", color=C["ink"])
ax.annotate("Unit 4 (fabrication): 21% of hours,\nonly 5% of marks. A long question\nhere next time is quite possible.",
            xy=(3 + w / 2, hp[3]), xytext=(3.6, 25.5), fontsize=9.3, color=C["ink"],
            arrowprops=dict(arrowstyle="->", color="#444444"))
fig.tight_layout()
save(fig, "00_unit_marks_vs_hours")

"""Unit 11 figures: ERP wheel, EAI topologies, vendor timeline, data warehouse."""
from figlib import *
import math

# ---------- Fig 11.2 ERP module wheel ----------
fig, ax = plt.subplots(figsize=(9.5, 9.5), dpi=110)
ax.set_xlim(-11, 11); ax.set_ylim(-11, 11.5); ax.set_aspect("equal"); ax.axis("off")
mods = [("Finance (FI/CO)", "GL · AR/AP · assets\ncosting · budgets", "blue"),
        ("Manufacturing /\nProduction (PP)", "MRP · BOM · capacity\nshop-floor scheduling", "orange"),
        ("Human Resources\n(HR / HCM)", "payroll · attendance\nrecruit · training", "aqua"),
        ("Plant\nMaintenance (PM)", "preventive · breakdown\nwork orders", "yellow"),
        ("Materials\nManagement (MM)", "purchasing · inventory\nvendors · invoices", "magenta"),
        ("Quality\nManagement (QM)", "inspection · QC\nquality certificates", "green"),
        ("Sales &\nDistribution (SD)", "orders · pricing\ndelivery · billing", "violet")]
n = len(mods)
for i, (name, sub, col) in enumerate(mods):
    a0 = 90 - (i + 0.5) * 360 / n; a1 = a0 + 360 / n
    ax.add_patch(Wedge((0, 0), 10, a0 + 0.8, a1 - 0.8, width=6, fc=T[col], ec=C[col], lw=2))
    mid = math.radians((a0 + a1) / 2)
    ax.text(7 * math.cos(mid), 7 * math.sin(mid) + 0.55, name, ha="center", va="center", fontsize=10.5,
            fontweight="bold", color=C["ink"])
    ax.text(7 * math.cos(mid), 7 * math.sin(mid) - 1.0, sub, ha="center", va="center", fontsize=8.2, color=C["ink"])
ax.add_patch(Circle((0, 0), 3.6, fc="white", ec=C["ink"], lw=2))
ax.text(0, 0.4, "CENTRAL\nDATABASE", ha="center", va="center", fontsize=12, fontweight="bold")
ax.text(0, -1.7, "one copy of data,\nshared in real time", ha="center", va="center", fontsize=8.5, color=C["grey"])
ax.text(0, 11, "ERP: business modules around one central database", ha="center", fontsize=14, fontweight="bold")
ax.text(0, -10.8, "Mnemonic (clockwise): 'Fat Monkeys Hate Peeling Mangoes Quite Slowly'", ha="center", fontsize=10,
        color=C["ink"])
save(fig, "11_erp_wheel")

# ---------- Fig 11.7 EAI: point-to-point vs hub-and-spoke vs bus ----------
fig, axs = plt.subplots(1, 3, figsize=(14, 5.2), dpi=110)
apps = ["ERP", "CRM", "SCM", "Web\nshop", "Legacy", "HR"]
for ax, kind in zip(axs, ["p2p", "hub", "bus"]):
    ax.set_xlim(-6, 6); ax.set_ylim(-6.3, 6); ax.set_aspect("equal"); ax.axis("off")
    if kind == "bus":
        pts = [(-4.5 + i * 1.8, 3.2 if i % 2 == 0 else -3.2) for i in range(6)]
    else:
        pts = [(4.2 * math.cos(math.radians(90 + k * 60)), 4.2 * math.sin(math.radians(90 + k * 60))) for k in range(6)]
    if kind == "p2p":
        for i in range(6):
            for j in range(i + 1, 6):
                ax.plot([pts[i][0], pts[j][0]], [pts[i][1], pts[j][1]], color=C["red"], lw=1.2, alpha=0.7)
        t, sub = "Point-to-point", "n(n-1)/2 = 15 links for 6 apps\n'spaghetti': hard to maintain"
    elif kind == "hub":
        ax.add_patch(Circle((0, 0), 1.5, fc=T["blue"], ec=C["blue"], lw=2))
        ax.text(0, 0, "Hub /\nbroker", ha="center", va="center", fontsize=9.5, fontweight="bold")
        for p in pts:
            ax.plot([0, p[0]], [0, p[1]], color=C["blue"], lw=1.6)
        t, sub = "Hub-and-spoke (message broker)", "n = 6 links; hub translates & routes\nhub can be a bottleneck"
    else:
        ax.add_patch(FancyBboxPatch((-5.4, -0.6), 10.8, 1.2, boxstyle="round,pad=0,rounding_size=0.4",
                                    fc=T["green"], ec=C["green"], lw=2))
        ax.text(0, 0, "Enterprise Service Bus (ESB) / middleware", ha="center", va="center", fontsize=8.8, fontweight="bold")
        for p in pts:
            ax.plot([p[0], p[0]], [p[1], 0.6 if p[1] > 0 else -0.6], color=C["green"], lw=1.6)
        t, sub = "Bus (ESB / SOA)", "apps plug into a shared bus\nscalable, standards-based (APIs)"
    for (x, y), a in zip(pts, apps):
        ax.add_patch(FancyBboxPatch((x - 0.85, y - 0.6), 1.7, 1.2, boxstyle="round,pad=0,rounding_size=0.25",
                                    fc="white", ec="#555555", lw=1.4, zorder=3))
        ax.text(x, y, a, ha="center", va="center", fontsize=8.3, zorder=4)
    ax.set_title(t, fontsize=12, fontweight="bold", color=C["ink"])
    ax.text(0, -5.9, sub, ha="center", va="center", fontsize=9, color=C["grey"])
fig.suptitle("Enterprise Application Integration (EAI): three ways to connect applications", fontsize=14, fontweight="bold", y=1.02)
save(fig, "11_eai")

# ---------- Fig 11.8 ERP vendor timeline ----------
fig, ax = plt.subplots(figsize=(13, 5.6), dpi=110)
vend = [("SAP AG (SE since 2014)", 1972, 2026, C["blue"], [(1979, "R/2"), (1992, "R/3"), (2015, "S/4HANA")]),
        ("Oracle Corporation", 1977, 2026, C["red"], [(1987, "Oracle Financials"), (2005, "buys PeopleSoft"), (2016, "buys NetSuite")]),
        ("JD Edwards", 1977, 2003, C["orange"], [(1996, "OneWorld")]),
        ("BAAN", 1978, 2000, C["aqua"], [(1998, "accounting\nscandal")]),
        ("PeopleSoft", 1987, 2005, C["violet"], [(2003, "buys JDE")])]
for i, (nm, s, e, col, ms) in enumerate(vend):
    y = len(vend) - i
    ax.plot([s, e], [y, y], color=col, lw=9, solid_capstyle="butt", alpha=0.85)
    ax.text(s - 0.6, y, nm, ha="right", va="center", fontsize=10.5, color=C["ink"], fontweight="bold")
    ax.text(s, y + 0.32, str(s), ha="center", fontsize=8.5, color=C["grey"])
    for yr, lab in ms:
        ax.scatter([yr], [y], s=40, color="white", edgecolor=C["ink"], zorder=3)
        up = nm in ("BAAN", "JD Edwards")
        dx = 0.8 if "PeopleSoft" in lab else 0
        ax.text(yr + dx, y + (0.3 if up else -0.42), lab, ha="left" if dx else "center", va="bottom" if up else "top", fontsize=8.2, color=C["ink"])
ax.annotate("", xy=(2005, 3.82), xytext=(2005, 1.2), arrowprops=dict(arrowstyle="-|>", color=C["violet"], lw=1.5))
ax.annotate("", xy=(2003, 1.1), xytext=(2003, 2.85), arrowprops=dict(arrowstyle="-|>", color=C["orange"], lw=1.5))
ax.text(1978, 1.62, "later: Invensys 2000 → SSA 2003 → Infor 2006", fontsize=8.3, color=C["ink"], ha="left", va="center")
ax.set_xlim(1958, 2028); ax.set_ylim(0.2, 5.9)
ax.set_yticks([]); ax.spines[["left", "right", "top"]].set_visible(False)
ax.tick_params(colors=C["grey"])
ax.set_title("ERP vendors in your syllabus: founding, key products, takeovers", fontsize=13.5, fontweight="bold",
             loc="left", color=C["ink"])
save(fig, "11_vendor_timeline")

# ---------- Fig 11.5 Data warehouse architecture ----------
fig, ax = canvas(13, 6.6, 104, 56)
title(ax, "Data warehouse architecture", "ERP runs the business (OLTP); the warehouse analyses it (OLAP)", W=104, H=56)
for i, s in enumerate(["ERP (SAP, Oracle)", "CRM / web shop", "Legacy systems", "External data\n(market, social)"]):
    box(ax, 1, 38 - i * 10, 16, 8, s, fill="grey", fs=9)
box(ax, 22, 10, 14, 36, "ETL\n\nExtract\n↓\nTransform\n(clean,\nintegrate)\n↓\nLoad", fill="orange", fs=9.8)
box(ax, 41, 16, 20, 24, "DATA\nWAREHOUSE\n\nsubject-oriented\nintegrated\ntime-variant\nnon-volatile", fill="blue", fs=9.6, bold=False)
box(ax, 41, 4, 20, 9, "Metadata\n(data about data)", fill="yellow", fs=9)
for i, s in enumerate(["Data mart:\nSales", "Data mart:\nFinance"]):
    box(ax, 66, 30 - i * 13, 13, 10, s, fill="aqua", fs=9)
for i, s in enumerate(["OLAP\n(slice, dice,\ndrill-down)", "Data mining\n(patterns)", "Reports &\ndashboards"]):
    box(ax, 84, 36 - i * 12, 18, 10, s, fill="green", fs=9)
for i in range(4):
    arrow(ax, (17, 42 - i * 10), (22, 28))
arrow(ax, (36, 28), (41, 28)); arrow(ax, (51, 16), (51, 13), both=True)
arrow(ax, (61, 31), (66, 35)); arrow(ax, (61, 25), (66, 22))
arrow(ax, (79, 35), (84, 41)); arrow(ax, (79, 33), (84, 29)); arrow(ax, (79, 22), (84, 17))
save(fig, "11_dw_architecture")

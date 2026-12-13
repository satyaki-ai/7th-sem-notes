"""Unit 5 figures: Four C's, convergence, call center."""
from figlib import *
from matplotlib.patches import Circle as Cir

# ---------- Fig 5.2 Four C's ----------
fig, ax = canvas(11, 7.2, 100, 64)
title(ax, "The Four C's of e-commerce (syllabus)", "Convergence · Collaborative computing · Content management · Call center", H=64)
q = [(4, 31, "1  CONVERGENCE", "telecom + computing + media\nmerge into one digital platform\ne.g. smartphone, Jio (telecom + TV + shop)", "blue"),
     (54, 31, "2  COLLABORATIVE COMPUTING", "people in different places work\ntogether over networks\ne.g. shared CAD, Google Docs, Teams", "green"),
     (4, 3, "3  CONTENT MANAGEMENT", "create, store, publish, update\nweb content (text, images, video)\ne.g. WordPress, product catalogues", "orange"),
     (54, 3, "4  CALL CENTER", "central office of agents handling\ncustomer calls (inbound/outbound)\ne.g. bank 1800 helpline", "violet")]
for x, y, h, b, col in q:
    box(ax, x, y, 42, 24, "", fill=col)
    ax.text(x + 21, y + 19.5, h, ha="center", fontsize=12.5, fontweight="bold", color=C["ink"])
    ax.text(x + 21, y + 9, b, ha="center", va="center", fontsize=10, color=C["ink"], linespacing=1.45)
ax.add_patch(Cir((50, 30), 6.5, fc="white", ec=C["ink"], lw=1.6))
ax.text(50, 30, "4 C's", ha="center", va="center", fontsize=13, fontweight="bold")
save(fig, "05_four_cs")

# ---------- Fig 5.3 Convergence ----------
fig, ax = plt.subplots(figsize=(11, 6.6), dpi=110)
ax.set_xlim(0, 110); ax.set_ylim(0, 66); ax.axis("off"); ax.set_aspect("equal")
for (x, y), lab, col in [((38, 38), "TELECOM\nphone, mobile,\nbroadband", "blue"),
                         ((62, 38), "COMPUTING / IT\nPCs, Internet,\nsoftware, cloud", "green"),
                         ((50, 18), "MEDIA & CONTENT\nTV, radio, music,\nnews, film", "orange")]:
    ax.add_patch(Cir((x, y), 17, fc=C[col], alpha=0.18, ec=C[col], lw=2))
    dx, dy = (x - 50) * 0.9, (y - 31) * 0.9
    ax.text(50 + dx * 1.35, 31 + dy * 1.6, lab, ha="center", va="center", fontsize=10.5, fontweight="bold",
            color=C["ink"])
ax.text(50, 31.5, "DIGITAL\nCONVERGENCE", ha="center", va="center", fontsize=10.5, fontweight="bold", color=C["red"])
ax.text(55, 64, "Convergence: three industries meet in one digital, IP-based world", ha="center", fontsize=14,
        fontweight="bold", color=C["ink"])
types = ("Types\n1 Network/technology: voice + data + video on one IP network\n"
         "2 Device: smartphone = phone + camera + TV + wallet\n3 Content/media: same show on TV, web, app\n"
         "4 Industry/market: telecom firm sells TV, music, shopping\n5 Service: triple/quadruple-play bundles")
ax.text(80, 12, types, fontsize=9.5, va="center", color=C["ink"], linespacing=1.4,
        bbox=dict(boxstyle="round,pad=0.5", fc=T["grey"], ec="#999999"))
save(fig, "05_convergence")

# ---------- Fig 5.6 Call center architecture with CPE, ACD, IVR ----------
fig, ax = canvas(13, 7.6, 104, 64)
title(ax, "Call center architecture", "the dashed box = Customer Premises Equipment (CPE) installed at the call center", W=104, H=64)
box(ax, 1, 40, 13, 9, "Customer\n(phone/mobile)", fill="grey", fs=9.5)
box(ax, 1, 14, 13, 9, "Customer\n(outbound target)", fill="grey", fs=9.5)
box(ax, 18, 27, 14, 10, "Telecom network\nPSTN / mobile\ntoll-free 1800, SIP", fill="white", edge="grey", fs=9)
ax.add_patch(FancyBboxPatch((35, 4), 67, 50, boxstyle="round,pad=0,rounding_size=1.5", fc="none",
                            ec=C["violet"], lw=1.6, ls="--"))
ax.text(68.5, 51.5, "CALL CENTER PREMISES (CPE)", ha="center", fontsize=10.5, color=C["violet"], fontweight="bold")
box(ax, 38, 27, 12, 10, "EPABX /\nPBX\n(switch)", fill="violet", fs=9.5)
box(ax, 54, 38, 14, 9, "IVR\n'press 1 for…'\nself-service", fill="yellow", fs=9)
box(ax, 54, 22, 14, 10, "ACD\nqueues & routes\nto free / skilled\nagent", fill="orange", fs=9)
box(ax, 73, 22, 13, 25, "AGENTS\n\nheadset\n+\nPC with\nCRM screen", fill="blue", fs=9.5)
box(ax, 89, 34, 12, 13, "CTI server\nlinks phone\nto computer\n(screen pop)", fill="aqua", fs=8.8)
box(ax, 89, 18, 12, 12, "CRM /\ncustomer\ndatabase", fill="green", fs=9)
box(ax, 54, 7, 14, 9, "Predictive /\nauto dialer\n(outbound)", fill="red", fs=9)
box(ax, 73, 7, 13, 9, "Supervisor +\ncall recorder\n+ WFM", fill="grey", fs=8.8)
arrow(ax, (14, 44), (18.5, 34))
arrow(ax, (32, 32), (38, 32), both=True)
arrow(ax, (50, 34), (54, 42))
arrow(ax, (50, 31), (54, 28))
arrow(ax, (61, 38), (61, 32), "transfer", fs=8.5, toff=(3.5, 0))
arrow(ax, (68, 27), (73, 30))
arrow(ax, (86, 40), (89, 40), both=True)
arrow(ax, (95, 34), (95, 30), both=True)
arrow(ax, (54, 11.5), (44, 27))
arrow(ax, (18.5, 28), (14, 19), "outbound call", fs=8.5, toff=(-3, 0))
save(fig, "05_call_center")

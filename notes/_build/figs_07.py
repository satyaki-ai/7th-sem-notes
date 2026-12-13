"""Unit 7 figures: SET dual signature, India e-payment timeline, blind signature."""
from figlib import *

# ---------- Fig 7.5 SET dual signature ----------
fig, ax = canvas(13, 6.6, 104, 56)
title(ax, "SET dual signature", "links the order to the payment, but each party sees only what it needs", W=104, H=56)
box(ax, 2, 33, 14, 8, "PI\nPayment Info\n(card no.)", fill="orange", fs=9.5)
box(ax, 2, 12, 14, 8, "OI\nOrder Info\n(items, price)", fill="blue", fs=9.5)
box(ax, 22, 33, 8, 8, "H\n(hash)", fill="white", edge="grey", fs=10)
box(ax, 22, 12, 8, 8, "H\n(hash)", fill="white", edge="grey", fs=10)
box(ax, 36, 33, 12, 8, "PIMD\n= H(PI)", fill="orange", fs=9.5)
box(ax, 36, 12, 12, 8, "OIMD\n= H(OI)", fill="blue", fs=9.5)
box(ax, 54, 21, 12, 12, "join\nPIMD || OIMD", fill="yellow", fs=9.5)
box(ax, 70, 23, 8, 8, "H\n(hash)", fill="white", edge="grey", fs=10)
box(ax, 82, 23, 9, 8, "POMD", fill="violet", fs=10)
box(ax, 82, 6, 20, 10, "Encrypt with\ncustomer's PRIVATE key\nKRc", fill="red", fs=9.2)
box(ax, 93, 23, 10, 8, "DUAL\nSIGNATURE\n(DS)", fill="green", fs=8.8, bold=True)
for a, b in [((16, 37), (22, 37)), ((16, 16), (22, 16)), ((30, 37), (36, 37)), ((30, 16), (36, 16)),
             ((48, 37), (54, 30)), ((48, 16), (54, 24)), ((66, 27), (70, 27)), ((78, 27), (82, 27))]:
    arrow(ax, a, b)
arrow(ax, (86.5, 23), (90, 16), color=C["red"]); arrow(ax, (95, 16), (98, 23), color=C["red"])
note(ax, 52, 50.5 - 4, "DS = E_KRc [ H( H(PI) || H(OI) ) ]", ha="center", fs=12, color=C["ink"], style="normal")
note(ax, 2, 3.5, "Merchant gets: OI + PIMD + DS (cannot read card number)\nBank / payment gateway gets: PI + OIMD + DS (cannot read the order)",
     fs=9.6, color=C["ink"], style="normal")
save(fig, "07_dual_signature")

# ---------- Fig 7.10 Indian e-payment timeline ----------
ev = [(2004, "RTGS\n(RBI, real-time\ngross settlement)"), (2005, "NEFT\n(batch transfer)"),
      (2008, "NPCI set up;\nCheque Truncation\nSystem pilot"), (2010, "IMPS\n(instant 24x7)"),
      (2012, "RuPay card\nlaunched"), (2016, "UPI launched\n(NPCI)"), (2019, "NEFT\nbecomes 24x7"),
      (2020, "RTGS\nbecomes 24x7"), (2022, "Card tokenisation;\ne-Rupee (CBDC)\npilot")]
fig, ax = plt.subplots(figsize=(13, 4.8), dpi=110)
ax.set_xlim(2002.5, 2023.8); ax.set_ylim(-5, 5); ax.axis("off")
ax.plot([2003, 2023.3], [0, 0], color="#888888", lw=2)
cols = [C["blue"], C["orange"], C["aqua"], C["violet"], C["red"], C["green"], C["magenta"], C["yellow"], C["grey"]]
for i, (yr, t) in enumerate(ev):
    up = 1 if i % 2 == 0 else -1
    h = 1.5 * up
    ax.plot([yr, yr], [0, h], color=cols[i], lw=1.6)
    ax.scatter([yr], [0], s=70, color=cols[i], zorder=3, edgecolor="white", linewidth=2)
    ax.text(yr, h + 0.25 * up, f"{yr}\n{t}" if up > 0 else f"{t}\n{yr}", ha="center",
            va="bottom" if up > 0 else "top", fontsize=9, color=C["ink"])
ax.set_title("Electronic payments in India: key milestones", fontsize=14, fontweight="bold", color=C["ink"])
save(fig, "07_india_epayment_timeline")

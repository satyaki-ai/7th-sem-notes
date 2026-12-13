"""Unit 6 figures: supply chain flow, bullwhip, SC portal."""
from figlib import *
import numpy as np

# ---------- Fig 6.2 Supply chain flow ----------
fig, ax = canvas(13, 6.4, 104, 54)
title(ax, "Supply chain: three flows", "materials go forward; information and money mostly come back", W=104, H=54)
stages = [("Supplier", "raw material\n(steel, cotton)", "grey"), ("Manufacturer", "makes product\n(factory)", "blue"),
          ("Distributor /\nwarehouse", "stores & ships\nin bulk", "violet"), ("Retailer /\ne-store", "sells to people\n(Flipkart)", "orange"),
          ("Customer", "buys & uses", "green")]
xs = [2, 23, 44, 65, 86]
for x, (h, b, col) in zip(xs, stages):
    box(ax, x, 22, 16, 13, f"{h}\n\n{b}", fill=col, fs=9.6)
for i in range(4):
    a, b2 = xs[i] + 16, xs[i + 1]
    arrow(ax, (a, 32.5), (b2, 32.5), color=C["blue"], lw=2.2)
    arrow(ax, (b2, 27.5), (a, 27.5), color=C["orange"], lw=1.6, ls="--")
    arrow(ax, (b2, 24), (a, 24), color=C["green"], lw=1.6, ls=":")
arrow(ax, (94, 16), (10, 16), color=C["red"], lw=1.6, ls="-.")
ax.text(52, 13, "reverse logistics: returns, repairs, recycling", ha="center", fontsize=9.5, color=C["red"])
for y, col, lab, ls in [(44, C["blue"], "Material / product flow (forward)", "-"),
                        (41, C["orange"], "Information flow: orders, forecasts, tracking (both ways, mostly backward)", "--"),
                        (38, C["green"], "Financial flow: payments (backward)", ":")]:
    ax.plot([6, 13], [y, y], color=col, lw=2.2, ls=ls)
    ax.text(14.5, y, lab, va="center", fontsize=9.8, color=C["ink"])
save(fig, "06_supply_chain_flow")

# ---------- Fig 6.3 Bullwhip effect (chart) ----------
rng = np.random.default_rng(7)
wk = np.arange(1, 21)
cust = 100 + 6 * np.sin(wk / 2.2) + rng.normal(0, 2, 20)
def amplify(s, k):
    return s.mean() + (s - s.mean()) * k
series = [("Customer demand", cust, C["green"]), ("Retailer orders", amplify(np.roll(cust, 1), 2.0), C["orange"]),
          ("Distributor orders", amplify(np.roll(cust, 2), 3.4), C["violet"]),
          ("Manufacturer orders", amplify(np.roll(cust, 3), 5.0), C["blue"])]
fig, ax = plt.subplots(figsize=(11, 5), dpi=110)
for name, s, col in series:
    ax.plot(wk[3:], s[3:], color=col, lw=2, label=name)
ax.set_xlim(4, 20); ax.set_xticks(range(4, 21, 2))
ax.set_xlabel("Week", color=C["grey"]); ax.set_ylabel("Units ordered", color=C["grey"])
for s_ in ("top", "right"):
    ax.spines[s_].set_visible(False)
ax.yaxis.grid(True, color="#eeeeee"); ax.tick_params(colors=C["grey"])
ax.legend(frameon=False, loc="upper left", fontsize=9, ncol=2)
ax.set_title("Bullwhip effect: small changes in customer demand become big swings upstream",
             fontsize=12.5, fontweight="bold", loc="left", color=C["ink"])
fig.text(0.01, 0.01, "Illustration (made-up numbers). Cure: share real demand data across the chain (EDI, SC portal, CPFR).",
         fontsize=8.8, color=C["grey"], style="italic")
fig.tight_layout(rect=(0, 0.04, 1, 1))
save(fig, "06_bullwhip")

# ---------- Fig 6.5 Supply chain portal ----------
fig, ax = canvas(12, 7, 100, 60)
title(ax, "Supply chain portal", "one secure web door (extranet) for all partners", H=60)
box(ax, 37, 22, 26, 16, "SUPPLY CHAIN\nPORTAL\n(login · role-based access)\nlinked to company ERP", fill="blue", fs=10.5, bold=True)
parts = [((4, 41), "Suppliers", "see POs & forecasts,\nsend ASN & invoices", "grey"),
         ((72, 41), "Distributors /\ndealers", "place orders,\ncheck stock", "violet"),
         ((4, 5), "Logistics partners\n(3PL, couriers)", "pickup schedule,\ntracking updates", "orange"),
         ((72, 5), "Company staff\n(purchase, sales)", "approve, monitor\nKPIs & scorecards", "green")]
for (x, y), h, b, col in parts:
    box(ax, x, y, 24, 13, f"{h}\n{b}", fill=col, fs=9.5)
arrow(ax, (28, 45), (37, 35), both=True); arrow(ax, (72, 45), (63, 35), both=True)
arrow(ax, (28, 13), (37, 25), both=True); arrow(ax, (72, 13), (63, 25), both=True)
ax.set_ylim(-4, 60)
note(ax, 50, 1.5, "Shared: purchase orders · inventory levels · forecasts · ASN · invoices · payments · catalogues",
     ha="center", fs=9.3, color=C["ink"], style="normal")
note(ax, 50, -2.2, "Example: Walmart Retail Link · SAP Ariba Network", ha="center", fs=9.5)
save(fig, "06_sc_portal")

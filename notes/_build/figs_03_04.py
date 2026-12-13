"""Unit 3 and Unit 4 figures."""
from figlib import *

# ---------- Fig 3.2 B2B / B2C / C2B / C2C party diagram ----------
fig, ax = canvas(12, 7.4, 100, 64)
title(ax, "Business models by transaction party", "who sells  →  who buys", H=64)
cells = [(4, 31, "B2B  Business → Business", "Bulk orders, wholesale, raw material\nIndiaMART · Alibaba · Udaan", "blue", "🏭", "🏢"),
         (52, 31, "B2C  Business → Consumer", "Retail shopping, services to people\nAmazon · Flipkart · Nykaa · IRCTC", "orange", "", ""),
         (4, 3, "C2C  Consumer → Consumer", "People sell to people; platform takes a fee\nOLX · Quikr · eBay", "aqua", "", ""),
         (52, 3, "C2B  Consumer → Business", "People sell skills/content/price bids to firms\nfreelancers (Upwork) · stock photos · influencers", "violet", "", "")]
for x, y, head, body, col, *_ in cells:
    box(ax, x, y, 44, 24, "", fill=col)
    ax.text(x + 22, y + 19, head, ha="center", fontsize=13, fontweight="bold", color=C["ink"])
    # seller -> buyer mini icons
    box(ax, x + 4, y + 9, 12, 6, head.split()[0][0] == "B" and "Business" or "Consumer", fill="white", edge=col, fs=9.5)
    box(ax, x + 28, y + 9, 12, 6, head.split()[0][-1] == "B" and "Business" or "Consumer", fill="white", edge=col, fs=9.5)
    arrow(ax, (x + 16.3, y + 12), (x + 27.7, y + 12), "sells to", color=C[col])
    ax.text(x + 22, y + 4.5, body, ha="center", va="center", fontsize=9.5, color=C["ink"], linespacing=1.3)
save(fig, "03_party_models")

# ---------- Fig 3.4 E-governance models ----------
fig, ax = canvas(11.5, 7.4, 100, 64)
title(ax, "E-governance models", "Government at the centre, delivering services online", H=64)
ax.add_patch(Circle((50, 30), 9, fc=T["green"], ec=C["green"], lw=2))
ax.text(50, 30, "GOVERNMENT\n(G)", ha="center", va="center", fontsize=12, fontweight="bold")
spokes = [((50, 49), "G2C  Citizens", "DigiLocker · UMANG · Passport Seva\nincome-tax e-filing · Aadhaar", "blue"),
          ((84, 30), "G2B  Businesses", "GeM e-procurement · GST portal\nMCA21 company filings", "orange"),
          ((50, 7), "G2G  Other govts / depts", "PFMS fund transfer · e-Courts\nCCTNS police network", "violet"),
          ((16, 30), "G2E  Employees", "e-HRMS · online payslips\nGPF / pension portals", "magenta")]
for (x, y), head, body, col in spokes:
    box(ax, x - 15, y - 6, 30, 12, f"{head}\n{body}", fill=col, fs=9.3)
    # arrow from circle edge toward box
    import math
    dx, dy = x - 50, y - 30; d = math.hypot(dx, dy)
    arrow(ax, (50 + dx / d * 9.5, 30 + dy / d * 9.5), (x - dx / d * 15.5 if abs(dx) > 0 else x, y - dy / d * 6.5 if abs(dy) > 0 else y),
          color=C[col], both=True)
save(fig, "03_egov")

# ---------- Fig 4.3 SWOT for an e-commerce firm ----------
fig, ax = canvas(11, 7, 100, 62)
title(ax, "SWOT analysis: example for an Indian online grocery start-up", H=62)
q = [(4, 29, "STRENGTHS (internal, good)", "• 10-minute delivery network\n• Strong mobile app\n• Customer data for personalisation", "green"),
     (51, 29, "WEAKNESSES (internal, bad)", "• Thin profit margins\n• High delivery cost\n• Small brand awareness", "red"),
     (4, 2, "OPPORTUNITIES (external, good)", "• UPI makes payment easy\n• Growth in tier-2 cities\n• Rising smartphone use", "blue"),
     (51, 2, "THREATS (external, bad)", "• Big rivals (Blinkit, Zepto)\n• Changing FDI / e-com rules\n• Cyber attacks, fraud", "orange")]
for x, y, h, b, col in q:
    box(ax, x, y, 45, 25, "", fill=col)
    ax.text(x + 2, y + 21.5, h, fontsize=12, fontweight="bold", color=C[col] if col != "yellow" else C["ink"])
    ax.text(x + 2, y + 10, b, fontsize=10.5, va="center", color=C["ink"], linespacing=1.6)
save(fig, "04_swot")

# ---------- Fig 3.3 Transaction-type models (3x3 card grid) ----------
cards = [("Brokerage", "brings buyer & seller together,\ntakes a fee", "eBay · OLX · MakeMyTrip", "blue"),
         ("Advertising", "free content;\nadvertisers pay", "Google · YouTube", "orange"),
         ("Infomediary", "sells information about\nbuyers or products", "comparison & rating sites", "aqua"),
         ("Merchant", "buys goods and\nresells them online", "Amazon retail · BigBasket", "yellow"),
         ("Manufacturer (direct)", "maker sells directly,\nno middleman", "Dell · Apple Store", "magenta"),
         ("Affiliate", "commission for sending\ncustomers (referrals)", "Amazon Associates", "green"),
         ("Community", "users create value;\nads / donations pay", "Wikipedia · Reddit", "violet"),
         ("Subscription", "pay regularly\nfor access", "Netflix · Spotify", "red"),
         ("Utility (pay-per-use)", "pay only for\nwhat you use (metered)", "AWS cloud · pay-per-view", "grey")]
fig, ax = canvas(12.5, 7.8, 100, 66)
title(ax, "Business models based on transaction type", "(Michael Rappa's classification)", H=66)
for i, (h, b, e, col) in enumerate(cards):
    r, c = divmod(i, 3)
    x, y = 2 + c * 33, 41 - r * 19.5
    box(ax, x, y, 31, 17, "", fill=col)
    ax.text(x + 15.5, y + 13.6, h, ha="center", fontsize=12, fontweight="bold", color=C["ink"])
    ax.text(x + 15.5, y + 8, b, ha="center", va="center", fontsize=9.8, color=C["ink"])
    ax.text(x + 15.5, y + 2.6, e, ha="center", fontsize=9.5, color=C["grey"], style="italic")
save(fig, "03_transaction_type")

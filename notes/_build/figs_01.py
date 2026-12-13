"""Unit 1 figures."""
from figlib import *

# ---------- Fig 1.2 Kalakota-Whinston generic e-commerce framework ----------
fig, ax = canvas(12, 7.6, 100, 66)
title(ax, "Generic framework of e-commerce", "(Kalakota & Whinston: applications stand on 4 infrastructure layers + 2 pillars)", H=66)
box(ax, 4, 48, 92, 9, "ELECTRONIC COMMERCE APPLICATIONS\nsupply-chain mgmt · video on demand · remote banking · procurement · online marketing & ads · home shopping",
    fill="blue", fs=10.5, bold=False)
box(ax, 4, 2, 13, 44, "PUBLIC\nPOLICY\n\nlegal\nprivacy\ncyber law\ntaxation\nconsumer\nprotection",
    fill="orange", fs=10)
box(ax, 83, 2, 13, 44, "TECHNICAL\nSTANDARDS\n\ndocuments\nsecurity\nnetwork\nprotocols\n(TCP/IP,\nEDI, X.509)",
    fill="violet", fs=10)
layers = [("Common business services infrastructure\nsecurity · authentication · e-payment · directories / catalogues", "aqua"),
          ("Messaging & information distribution infrastructure\nEDI · e-mail · HTTP · file transfer", "yellow"),
          ("Multimedia content & network publishing infrastructure\nHTML · Java/JavaScript · World Wide Web", "magenta"),
          ("Network infrastructure (the 'information superhighway')\ntelecom · cable TV · wireless · Internet · LAN / WAN / VAN", "green")]
y = 35
for t, col in layers:
    box(ax, 19, y, 62, 10, t, fill=col, fs=10)
    y -= 11
note(ax, 50, 0.6, "Some Indian textbooks add a 5th layer: 'interfacing infrastructure' (databases, customers, applications).", ha="center", fs=9)
save(fig, "01_ecom_framework")

# ---------- Fig 1.5 Cyber-law timeline (India) ----------
ev = [(1996, "UNCITRAL Model Law\non E-Commerce (UN)"),
      (2000, "IT Act 2000\n(in force 17 Oct 2000)"),
      (2008, "IT (Amendment) Act 2008\nin force 27 Oct 2009\nadds 66A-66F, 67A-B, 43A"),
      (2011, "SPDI Rules 2011\n(sensitive personal data)"),
      (2015, "Sec 66A struck down\nShreya Singhal v. UoI"),
      (2020, "Consumer Protection\n(E-Commerce) Rules 2020"),
      (2021, "IT (Intermediary Guidelines &\nDigital Media Ethics) Rules 2021"),
      (2023, "Digital Personal Data\nProtection (DPDP) Act 2023"),
      (2024, "Bharatiya Nyaya Sanhita\nreplaces IPC (1 Jul 2024)"),
      (2025, "DPDP Rules notified\n(Nov 2025, phased)")]
fig, ax = plt.subplots(figsize=(13, 5.2), dpi=110)
ax.set_xlim(1994, 2027); ax.set_ylim(-5, 5); ax.axis("off")
ax.plot([1995, 2026.5], [0, 0], color="#888888", lw=2, zorder=1)
cols = [C["blue"], C["orange"], C["aqua"], C["violet"], C["red"], C["green"], C["magenta"], C["yellow"], C["grey"], C["blue"]]
for i, (yr, txt) in enumerate(ev):
    up = 1 if i % 2 == 0 else -1
    h = (1.6 if i % 4 < 2 else 3.0) * up
    ax.plot([yr, yr], [0, h], color=cols[i], lw=1.6, zorder=1)
    ax.scatter([yr], [0], s=70, color=cols[i], zorder=3, edgecolor="white", linewidth=2)
    ax.text(yr, h + 0.25 * up, f"{yr}\n{txt}" if up > 0 else f"{txt}\n{yr}", ha="center",
            va="bottom" if up > 0 else "top", fontsize=8.8, color=C["ink"], linespacing=1.15)
ax.set_title("Cyber law timeline for e-commerce in India", fontsize=14, fontweight="bold", color=C["ink"])
save(fig, "01_cyberlaw_timeline")

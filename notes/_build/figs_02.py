"""Unit 2 figures."""
from figlib import *
from matplotlib.patches import Ellipse

# ---------- Fig 2.2 Internet vs Intranet vs Extranet ----------
fig, ax = canvas(12.5, 7, 100, 60)
title(ax, "Internet vs Intranet vs Extranet", "who is allowed in?")
ax.add_patch(Ellipse((50, 30), 96, 44, fc=T["blue"], ec=C["blue"], lw=1.6))
ax.text(50, 47.5, "INTERNET  (public · anyone with a connection · TCP/IP)", ha="center", fontsize=11.5,
        fontweight="bold", color=C["blue"])
for x, lab in [(8, "Public user"), (8, "")]:
    pass
box(ax, 4, 34, 13, 7, "Public user\n(browser)", fill="white", edge="blue", fs=9.5)
box(ax, 4, 20, 13, 7, "Any website\n(google.com)", fill="white", edge="blue", fs=9.5)
# company intranet
ax.add_patch(FancyBboxPatch((36, 12), 34, 32, boxstyle="round,pad=0,rounding_size=2",
                            fc=T["green"], ec=C["green"], lw=2))
ax.text(53, 41.5, "INTRANET (private)", ha="center", fontsize=11, fontweight="bold", color=C["green"])
box(ax, 39, 31, 13, 7, "Employee\nPCs", fill="white", edge="green", fs=9.5)
box(ax, 55, 31, 13, 7, "HR portal,\nmail, ERP", fill="white", edge="green", fs=9.5)
box(ax, 39, 15, 29, 11, "EXTRANET zone\n(parts of intranet opened\nto partners via login/VPN)", fill="yellow", fs=9.5)
# firewall
ax.add_patch(Rectangle((31.5, 12), 2.2, 32, fc=C["red"], ec="none"))
ax.text(32.6, 9.5, "Firewall", ha="center", fontsize=10, color=C["red"], fontweight="bold")
box(ax, 80, 30, 15, 8, "Supplier", fill="white", edge="orange", fs=10)
box(ax, 80, 17, 15, 8, "Dealer /\ndistributor", fill="white", edge="orange", fs=10)
arrow(ax, (80, 34), (68.5, 23), "VPN / login", color=C["orange"])
arrow(ax, (80, 21), (68.5, 19.5), color=C["orange"])
arrow(ax, (17, 37.5), (31, 37.5), "blocked ✕", color=C["red"], ls="--")
note(ax, 50, 5.5, "Intranet = staff only · Extranet = staff + chosen partners · Internet = everyone", ha="center", fs=10.5,
     color=C["ink"], style="normal")
save(fig, "02_internet_intranet_extranet")

# ---------- Fig 2.4 WAP stack vs TCP/IP (and OSI) ----------
fig, ax = canvas(12.5, 7.6, 100, 66)
title(ax, "WAP protocol stack vs Internet (TCP/IP) stack", "each WAP layer is a 'light' version of an Internet layer", H=66)
ax.text(14, 56, "OSI (rough)", ha="center", fontsize=11, fontweight="bold", color=C["grey"])
ax.text(44, 56, "Internet / TCP-IP", ha="center", fontsize=11, fontweight="bold", color=C["blue"])
ax.text(80, 56, "WAP 1.x stack", ha="center", fontsize=11, fontweight="bold", color=C["violet"])
rows = [("Application (7)", "HTML, JavaScript\n(web pages)", "WAE: Wireless Application Environment\n(WML, WMLScript, WTA, micro-browser)", "aqua"),
        ("Session (5)", "HTTP", "WSP: Wireless Session Protocol", "yellow"),
        ("Transport (4)\n(transactions)", "TCP", "WTP: Wireless Transaction Protocol", "orange"),
        ("Security\n(between 4 and 5)", "SSL / TLS", "WTLS: Wireless Transport Layer Security", "red"),
        ("Transport (4)", "UDP / IP", "WDP: Wireless Datagram Protocol", "violet"),
        ("Network, link,\nphysical (1-3)", "Ethernet, Wi-Fi,\nfibre ...", "Bearers: GSM, CDMA, GPRS, SMS,\nUSSD, CSD, 3G ...", "grey")]
y = 46
for osi, ip, wap, col in rows:
    box(ax, 4, y, 20, 7.5, osi, fill="white", edge="grey", fs=9.2, tc=C["grey"])
    box(ax, 30, y, 28, 7.5, ip, fill="blue", fs=10)
    box(ax, 62, y, 36, 7.5, wap, fill=col, fs=9.6)
    arrow(ax, (58.3, y + 3.75), (61.7, y + 3.75), both=True, color="#888888", lw=1.2)
    y -= 8.6
ax.set_ylim(-4, 66)
note(ax, 51, -1.8, "Mnemonic (top to bottom): 'Every Smart Teen Texts Wirelessly'  =  E-S-T-T-W  =  WAE, WSP, WTP, WTLS, WDP",
     ha="center", fs=10, color=C["ink"], style="normal")
save(fig, "02_wap_stack")

# ---------- Fig 2.8 E-commerce infrastructure layers ----------
fig, ax = canvas(12.5, 7.6, 100, 66)
title(ax, "Infrastructure requirement for e-commerce", "build from the bottom up; law & people wrap around everything", H=66)
layers = [("7  Logistics & customer support", "warehouses · couriers / Ekart / Delhivery · returns · call center", "magenta"),
          ("6  Payment infrastructure", "payment gateway · banks · UPI / cards / wallets · RBI rules", "yellow"),
          ("5  Security infrastructure", "SSL/TLS (HTTPS) · firewall · PKI & digital certificates · antivirus", "red"),
          ("4  E-commerce application / platform", "catalogue · search · cart · order mgmt · CMS · mobile app (Shopify, Magento)", "aqua"),
          ("3  System software", "OS (Linux/Windows) · web server (Apache, Nginx, IIS) · DBMS (MySQL, Oracle)", "violet"),
          ("2  Hardware", "web / app / database servers or cloud (AWS, Azure) · client PCs, phones", "orange"),
          ("1  Network & connectivity", "Internet · ISP · broadband / 4G / 5G · data centre · CDN · domain + DNS", "green")]
y = 52
for head, body, col in layers:
    box(ax, 12, y, 76, 6.6, f"{head}\n{body}", fill=col, fs=9.8)
    y -= 7.3
box(ax, 1, 8.2, 9.5, 50.4, "LEGAL &\nPOLICY\n\nIT Act\nConsumer\nE-com\nRules\nGST\nDPDP", fill="grey", fs=9)
box(ax, 89.5, 8.2, 9.5, 50.4, "PEOPLE\n& SKILLS\n\nweb\ndevelopers\nadmins\nsecurity\nteam\nsupport\nstaff", fill="grey", fs=9)
save(fig, "02_infrastructure_layers")

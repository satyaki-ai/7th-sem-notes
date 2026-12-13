"""Unit 10 figures: CIA-AN, sym vs asym, digital signature, X.509, firewall types, DMZ."""
from figlib import *

# ---------- Fig 10.2 Security services CIA + AN ----------
fig, ax = canvas(11, 6.6, 100, 58)
title(ax, "Security services for e-commerce: CIA + AN", "mnemonic: 'CIA AgeNts protect online shops'", H=58)
svc = [("Confidentiality", "only the right person can read\n→ encryption (TLS, DES/AES, RSA)", "blue"),
       ("Integrity", "data not changed on the way\n→ hash (SHA-256), digital signature", "green"),
       ("Availability", "site works when needed\n→ backups, anti-DDoS, redundancy", "orange"),
       ("Authentication", "you are who you claim\n→ passwords, OTP, certificates", "violet"),
       ("Non-repudiation", "sender can't deny sending\n→ digital signature + certificate", "red")]
pos = [(4, 29), (36, 29), (68, 29), (20, 6), (52, 6)]
for (x, y), (h, b, col) in zip(pos, svc):
    box(ax, x, y, 28, 19, "", fill=col)
    ax.text(x + 14, y + 14.5, h, ha="center", fontsize=12.5, fontweight="bold", color=C["ink"])
    ax.text(x + 14, y + 6.5, b, ha="center", va="center", fontsize=9.4, color=C["ink"], linespacing=1.4)
save(fig, "10_cia_an")

# ---------- Fig 10.4 Symmetric vs asymmetric encryption ----------
fig, ax = canvas(13, 7, 104, 60)
title(ax, "Symmetric vs asymmetric (public-key) encryption", W=104, H=60)
ax.text(2, 50, "SYMMETRIC (secret key): DES, 3DES, AES", fontsize=11.5, fontweight="bold", color=C["blue"])
row = [("Plaintext\n'Pay ₹500'", "grey"), ("Encrypt", "blue"), ("Ciphertext\nx7#Q!p", "grey"), ("Decrypt", "blue"), ("Plaintext\n'Pay ₹500'", "grey")]
x = 2
for i, (t, col) in enumerate(row):
    box(ax, x, 35, 16, 10, t, fill=col, fs=9.8)
    if i < 4:
        arrow(ax, (x + 16, 40), (x + 21, 40))
    x += 21
box(ax, 23, 28, 16, 5, "same key K", fill="yellow", fs=9.5); box(ax, 65, 28, 16, 5, "same key K", fill="yellow", fs=9.5)
arrow(ax, (31, 33), (31, 35)); arrow(ax, (73, 33), (73, 35))
ax.text(2, 22, "ASYMMETRIC (key pair): RSA, ECC", fontsize=11.5, fontweight="bold", color=C["violet"])
x = 2
row2 = [("Plaintext", "grey"), ("Encrypt", "violet"), ("Ciphertext", "grey"), ("Decrypt", "violet"), ("Plaintext", "grey")]
for i, (t, col) in enumerate(row2):
    box(ax, x, 7, 16, 10, t, fill=col, fs=9.8)
    if i < 4:
        arrow(ax, (x + 16, 12), (x + 21, 12))
    x += 21
box(ax, 19, 0, 24, 5, "receiver's PUBLIC key (anyone)", fill="green", fs=9)
box(ax, 61, 0, 24, 5, "receiver's PRIVATE key (secret)", fill="red", fs=9)
arrow(ax, (31, 5), (31, 7)); arrow(ax, (73, 5), (73, 7))
note(ax, 102, 40, "fast, but how do we\nshare K safely?", ha="right", fs=9.2)
note(ax, 102, 12, "slow, but no secret\nneeds sharing", ha="right", fs=9.2)
save(fig, "10_sym_vs_asym")

# ---------- Fig 10.6 Digital signature creation & verification ----------
fig, ax = canvas(13, 7.4, 104, 64)
title(ax, "Digital signature: sign with PRIVATE key, verify with PUBLIC key", W=104, H=64)
ax.text(2, 53, "SENDER (signing)", fontsize=11.5, fontweight="bold", color=C["blue"])
box(ax, 2, 38, 14, 9, "Message\n(order)", fill="grey", fs=9.8)
box(ax, 21, 38, 12, 9, "Hash\nSHA-256", fill="white", edge="grey", fs=9.5)
box(ax, 38, 38, 14, 9, "Message\ndigest", fill="yellow", fs=9.8)
box(ax, 57, 38, 16, 9, "Encrypt with\nsender's\nPRIVATE key", fill="red", fs=9.2)
box(ax, 78, 38, 14, 9, "DIGITAL\nSIGNATURE", fill="green", fs=9.5, bold=True)
for a, b in [((16, 42.5), (21, 42.5)), ((33, 42.5), (38, 42.5)), ((52, 42.5), (57, 42.5)), ((73, 42.5), (78, 42.5))]:
    arrow(ax, a, b)
note(ax, 96, 47, "send message\n+ signature\n(+ certificate)", ha="center", fs=9, color=C["ink"], style="normal")
arrow(ax, (88, 38), (92, 23.2), color=C["grey"])
ax.text(2, 29, "RECEIVER (verifying)", fontsize=11.5, fontweight="bold", color=C["violet"])
box(ax, 2, 14, 14, 9, "Message\nreceived", fill="grey", fs=9.8)
box(ax, 21, 14, 12, 9, "Hash\nSHA-256", fill="white", edge="grey", fs=9.5)
box(ax, 38, 14, 14, 9, "Digest 1\n(new)", fill="yellow", fs=9.8)
box(ax, 84, 14, 16, 9, "Signature\nreceived", fill="green", fs=9.8)
box(ax, 62, 2, 18, 9, "Decrypt with\nsender's\nPUBLIC key", fill="blue", fs=9.2)
box(ax, 38, 2, 14, 9, "Digest 2\n(from sender)", fill="yellow", fs=9.5)
box(ax, 58, 14, 20, 9, "Equal?\nYES → genuine, unchanged\nNO → reject", fill="aqua", fs=9)
arrow(ax, (16, 18.5), (21, 18.5)); arrow(ax, (33, 18.5), (38, 18.5)); arrow(ax, (52, 18.5), (58, 18.5))
arrow(ax, (92, 14), (80, 6.5)); arrow(ax, (62, 6.5), (52, 6.5)); arrow(ax, (52, 8.5), (60, 14))
note(ax, 2, 33.5, "gives: authentication · integrity · non-repudiation (not secrecy)", fs=9.8, color=C["ink"], style="normal")
save(fig, "10_digital_signature")

# ---------- Fig 10.7 X.509 certificate structure ----------
fig, ax = canvas(9.5, 7.6, 80, 66)
title(ax, "X.509 v3 digital certificate: what is inside", W=80, H=66)
fields = [("Version (v1, v2, v3)", "grey"), ("Serial number (unique per CA)", "grey"),
          ("Signature algorithm ID (e.g. SHA256-RSA)", "grey"), ("Issuer name (the CA)", "orange"),
          ("Validity period (not before / not after)", "yellow"), ("Subject name (owner: person / website)", "blue"),
          ("Subject's PUBLIC KEY + algorithm", "green"), ("Issuer / subject unique IDs (v2)", "grey"),
          ("Extensions (v3): key usage, SAN domains, CRL points", "violet"), ("CA's DIGITAL SIGNATURE over all fields above", "red")]
y = 55
for t, col in fields:
    box(ax, 10, y, 60, 4.6, t, fill=col, fs=9.6, rad=0.6)
    y -= 5.4
note(ax, 40, 1.2, "Mnemonic: 'Very Smart Sisters Insist Very Strongly Public Keys Earn Signatures'", ha="center", fs=8.8, color=C["ink"], style="normal")
save(fig, "10_x509")

# ---------- Fig 10.9 Firewall categories vs OSI layers ----------
fig, ax = canvas(14.5, 7.6, 124, 66)
title(ax, "Firewall categories and the OSI layer each one inspects", W=124, H=66)
osi = ["7 Application", "6 Presentation", "5 Session", "4 Transport (TCP/UDP)", "3 Network (IP)", "2 Data link", "1 Physical"]
for i, l in enumerate(osi):
    box(ax, 2, 47 - i * 6.6, 20, 5.6, l, fill="white", edge="grey", fs=9, tc=C["grey"])
types = [("Packet filter", (3, 4), "IP addresses, ports,\nprotocol · stateless\nfast & cheap", "blue"),
         ("Stateful inspection", (3, 4), "+ remembers each\nconnection (state table)", "aqua"),
         ("Circuit-level gateway", (4, 5), "checks TCP handshake /\nsession; relays (SOCKS)", "violet"),
         ("Application gateway\n(proxy)", (5, 7), "reads content per app\n(HTTP, FTP, SMTP)\nslower, most secure", "orange"),
         ("Next-gen firewall\n(NGFW) / WAF", (3, 7), "deep packet inspection,\nIPS, app awareness", "red")]
for k, (name, (lo, hi), desc, col) in enumerate(types):
    x = 26 + k * 19.5
    ytop = 47 - (7 - hi) * 6.6 + 5.6
    ybot = 47 - (7 - lo) * 6.6
    box(ax, x, ybot, 18, ytop - ybot, "", fill=col, rad=0.8)
    ax.text(x + 9, ytop + 1.2, name, ha="center", va="bottom", fontsize=9.6, fontweight="bold", color=C["ink"])
    ax.text(x + 9, (ybot + ytop) / 2, desc, ha="center", va="center", fontsize=8.2, color=C["ink"])
save(fig, "10_firewall_types")

# ---------- Fig 10.10 DMZ placement ----------
fig, ax = canvas(13, 6.6, 104, 56)
title(ax, "Firewall placement with a DMZ (screened subnet) for an e-commerce site", W=104, H=56)
box(ax, 1, 20, 14, 14, "INTERNET\n(customers,\nattackers)", fill="grey", fs=9.8)
ax.add_patch(Rectangle((20, 12), 3.2, 30, fc=C["red"])); ax.text(21.6, 9.5, "External\nfirewall", ha="center", va="top", fontsize=9, color=C["red"], fontweight="bold")
ax.add_patch(FancyBboxPatch((27, 8), 34, 38, boxstyle="round,pad=0,rounding_size=1.5", fc=T["yellow"], ec=C["yellow"], lw=1.6))
ax.text(44, 43, "DMZ (demilitarised zone)", ha="center", fontsize=10.5, fontweight="bold")
for i, s in enumerate(["Web server (shop site)\nHTTPS 443 only", "Mail server", "DNS / proxy server"]):
    box(ax, 30, 31 - i * 10, 28, 8, s, fill="white", edge="yellow", fs=9.2)
ax.add_patch(Rectangle((65, 12), 3.2, 30, fc=C["red"])); ax.text(66.6, 9.5, "Internal\nfirewall", ha="center", va="top", fontsize=9, color=C["red"], fontweight="bold")
ax.add_patch(FancyBboxPatch((72, 8), 31, 38, boxstyle="round,pad=0,rounding_size=1.5", fc=T["green"], ec=C["green"], lw=1.6))
ax.text(87.5, 43, "INTERNAL NETWORK (trusted)", ha="center", fontsize=10, fontweight="bold")
for i, s in enumerate(["Customer & card\ndatabase", "ERP / accounts", "Employee PCs"]):
    box(ax, 75, 31 - i * 10, 25, 8, s, fill="white", edge="green", fs=9.2)
arrow(ax, (15, 27), (20, 27), color=C["ink"]); arrow(ax, (23.2, 35), (30, 35), "only 443", fs=8.5, toff=(0, 2))
arrow(ax, (58, 35), (65, 33), color=C["ink"]); arrow(ax, (68.2, 33), (75, 35), "only DB port\nfrom web server", fs=8, toff=(0, 3.5))
note(ax, 52, 3, "Attackers who break the web server still face a second firewall before reaching customer data.", ha="center", fs=9.6,
     color=C["ink"], style="normal")
save(fig, "10_dmz")

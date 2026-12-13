"""Unit 9 figures: traditional vs EDI, EDI layers, VAN, X12 envelope, DES."""
from figlib import *

# ---------- Fig 9.2 Traditional vs EDI document flow ----------
fig, ax = canvas(13, 6.8, 104, 58)
title(ax, "Traditional (paper) document exchange vs EDI", "EDI removes printing, posting and re-typing", W=104, H=58)
ax.text(2, 46, "TRADITIONAL", fontsize=11.5, fontweight="bold", color=C["red"])
steps_t = ["Buyer's\ncomputer\nmakes PO", "Print\nPO", "Post /\nfax / courier", "Supplier\nreceives\npaper", "Clerk\nRE-TYPES\ndata", "Supplier's\ncomputer"]
x = 2
for i, s in enumerate(steps_t):
    box(ax, x, 31, 14, 12, s, fill="red" if i in (1, 2, 4) else "grey", fs=9.2)
    if i < len(steps_t) - 1:
        arrow(ax, (x + 14, 37), (x + 17, 37))
    x += 17
note(ax, 2, 27.5, "slow (days) · costly paper & postage · typing errors · lost documents", fs=9.6, color=C["red"])
ax.text(2, 21, "EDI", fontsize=11.5, fontweight="bold", color=C["green"])
steps_e = ["Buyer's\napplication\n(ERP)", "EDI\ntranslator\n(to X12 /\nEDIFACT)", "Comms\nsoftware", "VAN /\nInternet\n(AS2)", "EDI\ntranslator\n(from standard)", "Supplier's\napplication\n(ERP)"]
x = 2
for i, s in enumerate(steps_e):
    box(ax, x, 4, 14, 14, s, fill="green" if i in (1, 3, 4) else "blue", fs=9)
    if i < len(steps_e) - 1:
        arrow(ax, (x + 14, 11), (x + 17, 11))
    x += 17
note(ax, 2, 0.8, "computer to computer · minutes · no re-typing · automatic acknowledgement", fs=9.6, color=C["green"])
save(fig, "09_traditional_vs_edi")

# ---------- Fig 9.4 EDI layered architecture ----------
fig, ax = canvas(12.5, 7, 100, 60)
title(ax, "EDI layered architecture", "(Kalakota & Whinston) message goes DOWN the sender's layers and UP the receiver's", H=60)
layers = [("1  EDI SEMANTIC (application) layer", "the business meaning: purchase order, invoice, shipping notice\nlinked to the company's own applications (ERP)", "aqua"),
          ("2  EDI STANDARD (translation) layer", "converts the document into a standard format\nUN/EDIFACT · ANSI X12 · (earlier TDCC, GTDI)", "yellow"),
          ("3  EDI TRANSPORT (packing) layer", "packs the message for sending:\ne-mail (SMTP, X.400) · HTTP / AS2 · FTP / SFTP", "orange"),
          ("4  PHYSICAL (network) layer", "the actual network: Internet · VAN · dial-up lines · leased lines", "violet")]
y = 40
for h, b, col in layers:
    box(ax, 4, y, 64, 11, f"{h}\n{b}", fill=col, fs=9.8)
    y -= 12.3
ex = ["'Order 500 bolts\nfrom Supplier X'", "ST*850 ... BEG ...\nPO1*1*500*EA ...", "wrapped in an\nAS2 / e-mail message", "sent over a VAN\nor the Internet"]
y = 40
for e in ex:
    box(ax, 72, y, 25, 11, e, fill="white", edge="grey", fs=9.3)
    arrow(ax, (68, y + 5.5), (72, y + 5.5), color="#888888", lw=1.2)
    y -= 12.3
ax.set_ylim(-3, 60)
note(ax, 50, -1.2, "Mnemonic (top to bottom): 'Smart Students Take Physics'  =  Semantic, Standard, Transport, Physical",
     ha="center", fs=10, color=C["ink"], style="normal")
save(fig, "09_edi_layers")

# ---------- Fig 9.5 VAN ----------
fig, ax = canvas(12, 6.6, 100, 56)
title(ax, "Value-added network (VAN): the EDI post office", H=56)
box(ax, 33, 14, 34, 26, "", fill="violet")
ax.text(50, 36.5, "VAN provider", ha="center", fontsize=12, fontweight="bold")
for i, lab in enumerate(["Mailbox\nBuyer A", "Mailbox\nSupplier B", "Mailbox\nSupplier C"]):
    box(ax, 35.5 + i * 10.5, 19, 9, 10, lab, fill="white", edge="violet", fs=8.6)
ax.text(50, 16, "store & forward · translation · audit trail · security", ha="center", fontsize=8.8, color=C["ink"])
box(ax, 3, 32, 20, 10, "Buyer A\n(sends PO)", fill="blue", fs=10)
box(ax, 77, 34, 20, 9, "Supplier B", fill="green", fs=10)
box(ax, 77, 13, 20, 9, "Supplier C", fill="green", fs=10)
box(ax, 3, 10, 20, 10, "Buyer D\n(different VAN:\ninterconnect)", fill="grey", fs=9)
arrow(ax, (23, 37), (33, 32), "upload PO")
arrow(ax, (67, 33), (77, 38), "pick up", both=False)
arrow(ax, (67, 22), (77, 17.5), both=True)
arrow(ax, (23, 15), (33, 20), both=True)
note(ax, 50, 6, "Partners don't need direct links: each connects once to the VAN, like a post office with private letter-boxes.",
     ha="center", fs=9.8, color=C["ink"], style="normal")
save(fig, "09_van")

# ---------- Fig 9.6 X12 envelope structure ----------
fig, ax = canvas(11.5, 7, 100, 62)
title(ax, "Structure of an EDI message (ANSI X12, with EDIFACT names)", H=62)
nest = [(3, 3, 94, 52, "INTERCHANGE envelope   ISA ... IEA   (EDIFACT: UNB ... UNZ)\none 'envelope' from one sender to one receiver", "violet"),
        (8, 7, 84, 39, "FUNCTIONAL GROUP   GS ... GE   (EDIFACT: UNG ... UNE)\ngroup of same-type documents, e.g. all purchase orders", "blue"),
        (13, 11, 74, 26, "TRANSACTION SET / MESSAGE   ST ... SE   (EDIFACT: UNH ... UNT)\none document, e.g. 850 Purchase Order (EDIFACT: ORDERS)", "green"),
        (18, 14, 64, 11, "SEGMENTS (lines) made of DATA ELEMENTS (fields)\nBEG*00*SA*PO1234**20261213~   PO1*1*500*EA*2.50~", "yellow")]
for x, y, w, h, t, col in nest:
    box(ax, x, y, w, h, "", fill=col, rad=1)
    ax.text(x + w / 2, y + h - 4, t, ha="center", va="center", fontsize=9.6, color=C["ink"])
save(fig, "09_x12_envelope")

# ---------- Fig 9.8 DES structure + one Feistel round ----------
fig, ax = canvas(13, 8, 110, 68)
title(ax, "DES: overall structure (left) and one round (right)", "64-bit block · 56-bit key · 16 Feistel rounds", W=110, H=68)
col_x = 4
items = [("64-bit plaintext", "grey", 56), ("Initial Permutation (IP)", "blue", 49), ("Round 1  ← K1 (48-bit)", "orange", 42),
         ("Round 2  ← K2", "orange", 35), ("  ...  ", "white", 28), ("Round 16 ← K16", "orange", 21),
         ("32-bit swap (L↔R)", "violet", 14), ("Inverse IP (IP⁻¹)", "blue", 7), ("64-bit ciphertext", "grey", 0.5)]
for t, col, y in items:
    box(ax, col_x, y, 30, 5, t, fill=col, fs=9.5)
for i in range(len(items) - 1):
    arrow(ax, (col_x + 15, items[i][2]), (col_x + 15, items[i + 1][2] + 5))
box(ax, 37, 27, 14, 22, "Key schedule\n\n56-bit key\n(64 with\nparity)\n↓\nshift +\npermute\n↓\nK1 ... K16\n(48 bits each)", fill="yellow", fs=8.8)
# one round
box(ax, 58, 52, 20, 6, "L(i-1)  32 bits", fill="blue", fs=9.5)
box(ax, 86, 52, 20, 6, "R(i-1)  32 bits", fill="green", fs=9.5)
box(ax, 82, 22, 28, 24, "F function\n1 Expansion E: 32→48\n2 XOR with Ki (48)\n3 8 S-boxes: 6→4 bits\n   (48→32)\n4 Permutation P", fill="red", fs=9.3)
ax.add_patch(Cir := Circle((68, 34), 2.6, fc="white", ec=C["ink"], lw=1.5)); ax.text(68, 34, "⊕", ha="center", va="center", fontsize=15)
box(ax, 58, 4, 20, 6, "L(i) = R(i-1)", fill="green", fs=9.5)
box(ax, 86, 4, 20, 6, "R(i) = L(i-1) ⊕ F(R(i-1), Ki)", fill="blue", fs=8.6)
arrow(ax, (68, 52), (68, 36.8))
arrow(ax, (96, 52), (96, 46.2))
arrow(ax, (82, 34), (70.8, 34), "F output")
arrow(ax, (68, 31.3), (96, 10.2), color=C["blue"])
arrow(ax, (96, 52), (68, 10.2), color=C["green"], rad=0.0)
ax.set_ylim(-6, 68)
ax.text(57, -3.5, "Feistel trick: decryption = same steps with keys in REVERSE order (K16 … K1)", fontsize=9.6, color=C["ink"])
save(fig, "09_des_feistel")

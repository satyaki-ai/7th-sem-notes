"""Unit 4 figures: smart-sensor architecture, IEEE 1451, screen printing, photolithography, electroplating,
PVD, CVD, anodization, sol-gel."""
from figlib import *
import numpy as np
from matplotlib.patches import Rectangle, Polygon, Ellipse, RegularPolygon

# ---------- Fig 4.2 Smart-sensor architecture ----------
fig, ax = canvas(14, 7.6, 120, 66)
title(ax, "Architecture of a smart sensor", "mnemonic 'Some Smart Animals Make Many Clever Phone-calls': Sensing, Signal conditioning, ADC, MCU, Memory, Communication, Power",
      W=120, H=66)
ax.add_patch(Rectangle((1, 14), 102, 40, fill=False, ec=C["green"], lw=2, ls="--"))
ax.text(3, 51.5, "one chip / one package", fontsize=9, color=C["green"])
box(ax, 3, 30, 14, 14, "SENSING\nELEMENT\n(transducer)\nR, C, V, f", fill="green", fs=8.8)
box(ax, 20, 30, 16, 14, "SIGNAL\nCONDITIONING\nexcitation, amp,\nfilter, bridge", fill="aqua", fs=8.6)
box(ax, 39, 30, 11, 14, "MUX\n+\nADC", fill="aqua", fs=9)
box(ax, 53, 27, 22, 20, "PROCESSOR\n(MCU / DSP / AI core)\n• linearise, calibrate\n• compensate T\n• self-test, fuse data\n• decide, compress", fill="blue", fs=8.5)
box(ax, 78, 36, 22, 11, "MEMORY\nprogram · data ·\nTEDS · cal. constants", fill="yellow", fs=8.4)
box(ax, 78, 22, 22, 11, "COMMUNICATION\nI²C · SPI · UART · CAN\nBLE · Zigbee · LoRa", fill="violet", fs=8.4)
box(ax, 20, 16, 30, 10, "POWER MANAGEMENT\nbattery · regulator · sleep ·\nenergy harvesting", fill="orange", fs=8.4)
box(ax, 53, 16, 22, 8, "clock / timer ·\nsecurity (crypto)", fill="grey", fs=8.4)
arrow(ax, (17, 37), (20, 37)); arrow(ax, (36, 37), (39, 37)); arrow(ax, (50, 37), (53, 37))
arrow(ax, (75, 41), (78, 41), both=True); arrow(ax, (75, 30), (78, 28), both=True)
arrow(ax, (64, 47), (64, 50)); ax.text(64, 51.3, "control / self-test signals back to the sensor", ha="center", fontsize=8.5, color=C["grey"])
ax.plot([10, 10, 64], [44, 49.6, 49.6], color="#888", lw=1.2, ls=":")
box(ax, 106, 30, 12, 10, "network /\ngateway /\ncloud", fill="white", edge="grey", fs=8.5)
arrow(ax, (100, 29), (106, 34))
box(ax, 106, 16, 12, 10, "ACTUATOR\n(optional)", fill="red", fs=8.5)
arrow(ax, (100, 26), (106, 21))
box(ax, 0.5, 1.5, 21, 9, "Physical world\n(measurand)", fill="white", edge="grey", fs=9)
arrow(ax, (10, 10.5), (10, 30))
note(ax, 70, 6, "Output: calibrated, time-stamped DIGITAL data + status flags (not a raw millivolt signal)", ha="center",
     fs=9.6, color=C["ink"], style="normal")
ax.set_ylim(0, 66)
save(fig, "04_architecture")

# ---------- Fig 4.3 IEEE 1451 ----------
fig, ax = canvas(13, 5.2, 120, 46)
title(ax, "IEEE 1451 smart transducer model: TIM + TEDS + NCAP", "makes sensors plug-and-play on any network", W=120, H=46)
ax.add_patch(Rectangle((2, 6), 50, 30, fc=T["green"], ec=C["green"], lw=1.6))
ax.text(27, 33, "TIM: Transducer Interface Module", ha="center", fontsize=10, fontweight="bold")
box(ax, 4, 18, 13, 10, "sensors /\nactuators", fill="white", edge="green", fs=8.8)
box(ax, 19, 18, 13, 10, "signal cond.\n+ ADC/DAC", fill="white", edge="green", fs=8.8)
box(ax, 34, 18, 16, 10, "TEDS\n(ID, range,\ncalibration)", fill="yellow", fs=8.8)
ax.text(27, 10, "IEEE 1451.2 (wired point-to-point), .3 (multidrop),\n.4 (mixed-mode analog + TEDS), .5 (wireless), .7 (RFID)", ha="center", fontsize=8.4)
arrow(ax, (52, 21), (62, 21), "transducer\ninterface", both=True, toff=(0, 4))
ax.add_patch(Rectangle((62, 6), 30, 30, fc=T["blue"], ec=C["blue"], lw=1.6))
ax.text(77, 31, "NCAP", ha="center", fontsize=10.5, fontweight="bold")
ax.text(77, 19, "Network Capable\nApplication Processor\nreads TEDS, runs the\napplication, talks to\nthe network (1451.1 model)", ha="center", fontsize=8.8)
arrow(ax, (92, 21), (100, 21), both=True)
box(ax, 100, 14, 18, 14, "IoT network\n(Ethernet,\nWi-Fi, cloud)", fill="violet", fs=9)
ax.set_ylim(0, 46)
save(fig, "04_ieee1451")

# ---------- Fig 4.5 Screen printing ----------
fig, ax = canvas(13.5, 6.4, 120, 54)
title(ax, "Screen printing of electrodes (thick-film)", "paste is pushed through the open areas of a patterned mesh by a squeegee", W=120, H=54)
ax.add_patch(Rectangle((6, 10), 64, 5, fc=T["grey"], ec=C["grey"])); ax.text(38, 12.4, "substrate (alumina / PET / Kapton / glass)", ha="center", fontsize=9)
for x0 in (14, 30, 46):
    ax.add_patch(Rectangle((x0, 15), 8, 1.4, color="#b0b0b0"))
ax.text(28, 17.8, "printed paste lines", fontsize=8.6, color=C["grey"])
ax.plot([4, 72], [22, 22], color=C["blue"], lw=2.4)
for x0 in np.arange(4, 72, 1.2):
    ax.plot([x0, x0], [21.6, 22.4], color=C["blue"], lw=0.6)
for x0, w_ in ((4, 26), (34, 8), (50, 8), (66, 6)):
    ax.add_patch(Rectangle((x0, 22), w_, 1.4, color="#8a5a00", alpha=0.6))
ax.text(73, 22.3, "screen\n(mesh +\nstencil)", fontsize=8.4, va="center")
ax.add_patch(Polygon([(26, 23.4), (60, 23.4), (60, 26), (30, 26)], fc="#c0c0c0", ec="#888"))
ax.text(44, 27.6, "conductive paste (Ag, Au, Pt, carbon) or sensing paste", ha="center", fontsize=8.6)
ax.add_patch(Polygon([(58, 23.6), (63, 23.6), (70, 36), (66, 37)], fc=C["orange"], ec="#8a3d10"))
ax.text(70, 39, "squeegee", fontsize=9.5, fontweight="bold")
arrow(ax, (60, 31), (46, 31), "← squeegee moves", toff=(0, 2.4))
ax.patches[-1].set_color(C["red"])
ax.text(8, 26, "snap-off\ngap", fontsize=8.2, color=C["grey"])
steps = ["1 Design pattern &\nmake the screen", "2 Place paste,\nsqueegee stroke", "3 Level + dry\n(~100–150 °C)", "4 Fire / cure\n(cermet ~850 °C;\npolymer ~150 °C)", "5 Next layer\n(dielectric,\nsensing film)"]
for i, st in enumerate(steps):
    box(ax, 86, 38 - i * 8.2, 32, 7, st, fill="yellow" if i % 2 == 0 else "orange", fs=8.4)
ax.text(38, 4, "Film 10–50 µm thick · lines ≈ 50–100 µm wide · cheap, fast, mass production (glucose strips, gas-sensor heaters)",
        ha="center", fontsize=9.2)
ax.set_ylim(0, 54)
save(fig, "04_screen_printing")

# ---------- Fig 4.6 Photolithography: step-by-step cross sections ----------
fig, axs = plt.subplots(2, 4, figsize=(14, 6.6), dpi=110)
SUB, MET, PR = "#d9d9d9", "#d4a017", "#e86f8f"
def base(ax, t):
    ax.set_xlim(0, 10); ax.set_ylim(-1.5, 7.5); ax.axis("off")
    ax.set_title(t, fontsize=10.2, fontweight="bold", color=C["ink"], loc="left")
    ax.add_patch(Rectangle((0.5, 0), 9, 2, color=SUB))
seq = [
    ("1 Clean + metal film", [("met", 0.5, 9)], [], None),
    ("2 Spin-coat photoresist", [("met", 0.5, 9)], [(0.5, 9)], "spin 3000–5000 rpm\nthen soft-bake ~95 °C"),
    ("3 UV exposure through mask", [("met", 0.5, 9)], [(0.5, 9)], "mask"),
    ("4 Develop (positive resist)", [("met", 0.5, 9)], [(2, 2), (6, 2)], "exposed resist dissolves"),
    ("5 Hard-bake", [("met", 0.5, 9)], [(2, 2), (6, 2)], "~120 °C, resist hardens"),
    ("6 Etch unprotected metal", [("met", 2, 2), ("met", 6, 2)], [(2, 2), (6, 2)], "wet etch or RIE"),
    ("7 Strip resist", [("met", 2, 2), ("met", 6, 2)], [], "acetone / O₂ plasma"),
    ("Result: patterned electrodes", [("met", 1, 1), ("met", 3, 1), ("met", 5, 1), ("met", 7, 1)], [], "e.g. IDT fingers (top view: comb)"),
]
for ax, (t, mets, prs, nt) in zip(axs.flat, seq):
    base(ax, t)
    for _, x0, w_ in mets:
        ax.add_patch(Rectangle((x0, 2), w_, 0.8, color=MET))
    for x0, w_ in prs:
        ax.add_patch(Rectangle((x0, 2.8), w_, 1.4, color=PR))
    if t.startswith("3"):
        ax.add_patch(Rectangle((0.3, 5.6), 9.4, 0.5, fc="#eef3ff", ec="#333", lw=1))
        for x0 in (2, 6):
            ax.add_patch(Rectangle((x0, 5.6), 2, 0.5, color="#333"))
        for x in (1, 5, 9):
            ax.annotate("", (x, 4.3), (x, 7.4), arrowprops=dict(arrowstyle="->", color="#7a3fd1", lw=1.6))
        ax.text(5, -1.0, "light passes where the mask is clear;\ndark mask areas shield the resist", ha="center", fontsize=8.4, color=C["grey"])
    elif nt:
        ax.text(5, -1.0, nt, ha="center", fontsize=8.4, color=C["grey"])
fig.suptitle("Photolithography (positive resist + etching): the 7 steps     legend: grey = substrate, gold = metal, pink = photoresist",
             fontsize=12, fontweight="bold", color=C["ink"], y=1.0)
fig.tight_layout()
save(fig, "04_photolithography")

# ---------- Fig 4.7 Positive vs negative resist + lift-off ----------
fig, axs = plt.subplots(1, 3, figsize=(13.5, 3.6), dpi=110)
def panel(ax, t, layers, note_):
    ax.set_xlim(0, 10); ax.set_ylim(-2, 7); ax.axis("off"); ax.set_title(t, fontsize=10.8, fontweight="bold", loc="left")
    ax.add_patch(Rectangle((0.5, 0), 9, 2, color=SUB))
    for (x0, y0, w_, h_, col) in layers:
        ax.add_patch(Rectangle((x0, y0), w_, h_, color=col))
    ax.text(5, -1.3, note_, ha="center", fontsize=8.8, color=C["grey"])
panel(axs[0], "Positive resist", [(0.5, 2, 3, 1.4, PR), (5.5, 2, 4, 1.4, PR)], "EXPOSED part washes away\n(pattern = copy of the mask's dark parts)")
panel(axs[1], "Negative resist", [(3.5, 2, 2, 1.4, PR)], "EXPOSED part stays (cross-linked)\n(pattern = inverse of the mask)")
panel(axs[2], "Lift-off (for Au/Pt IDTs)", [(0.5, 2, 3, 1.6, PR), (5.5, 2, 4, 1.6, PR), (0.5, 3.6, 3, 0.5, MET), (5.5, 3.6, 4, 0.5, MET), (3.5, 2, 2, 0.5, MET)],
      "metal deposited OVER patterned resist;\ndissolving the resist lifts off the metal on top")
fig.tight_layout()
save(fig, "04_resist_types")

# ---------- Fig 4.8 Electroplating cell ----------
fig, ax = canvas(12.5, 7.4, 110, 66)
title(ax, "Electroplating: growing thick metal electrodes", "metal ions in solution gain electrons at the CATHODE (your substrate) and deposit as metal", W=110, H=66)
ax.add_patch(Rectangle((10, 6), 50, 32, fc=T["blue"], ec=C["blue"], lw=1.8))
ax.text(35, 9, "electrolyte, e.g. CuSO₄ + H₂SO₄ (Cu²⁺ ions)", ha="center", fontsize=9)
ax.add_patch(Rectangle((16, 14), 5, 30, color="#c46a2a")); ax.text(15, 41, "ANODE (+)\nCu metal", ha="right", fontsize=9)
ax.add_patch(Rectangle((48, 14), 4, 30, color="#bdbdbd")); ax.text(50, 46.5, "CATHODE (−)\nsubstrate with\nseed layer + resist mould", ha="center", fontsize=8.6)
for yy in (18, 24, 30, 36):
    ax.add_patch(Rectangle((46.6, yy), 1.4, 3, color="#c46a2a"))
for (xx, yy) in ((28, 20), (34, 30), (40, 24), (30, 34), (38, 16)):
    ax.text(xx, yy, "Cu²⁺", fontsize=8.6, color=C["blue"]); arrow(ax, (xx + 4, yy + 0.6), (xx + 7, yy + 0.6), color=C["blue"], lw=1)
wire(ax, (18.5, 44), (18.5, 52), (30, 52)); wire(ax, (40, 52), (50, 52), (50, 50.5))
ax.add_patch(Rectangle((30, 50), 10, 4, fc="white", ec="#222", lw=1.6)); ax.text(35, 52, "DC + −", ha="center", va="center", fontsize=8.6)
box(ax, 66, 32, 42, 14, "Anode:  Cu → Cu²⁺ + 2e⁻\nCathode: Cu²⁺ + 2e⁻ → Cu (deposit)", fill="yellow", fs=9.6)
box(ax, 66, 12, 42, 16, "Faraday's law:  m = (I · t · M) / (n · F)\nF = 96 485 C/mol\nthickness = m / (ρ · A)\nI = 10 mA, 30 min, 1 cm² Cu → 5.9 mg ≈ 6.6 µm", fill="green", fs=9.2)
ax.set_ylim(0, 66)
save(fig, "04_electroplating")

# ---------- Fig 4.9 PVD: thermal evaporation + sputtering ----------
fig, axs = plt.subplots(1, 2, figsize=(13.5, 5.2), dpi=110)
for ax in axs:
    ax.set_xlim(0, 60); ax.set_ylim(0, 50); ax.axis("off")
ax = axs[0]; ax.set_title("(a) Thermal / e-beam evaporation", fontsize=11.5, fontweight="bold", loc="left")
ax.add_patch(Ellipse((30, 26), 50, 44, fc="#f7f7f7", ec=C["grey"], lw=1.8)); ax.text(30, 1.3, "vacuum chamber (~10⁻⁶ Torr) → pump", ha="center", fontsize=8.8)
ax.add_patch(Rectangle((18, 40), 24, 2, color="#888")); ax.text(30, 43.8, "substrate (held upside down)", ha="center", fontsize=8.8)
ax.add_patch(Rectangle((22, 38.8), 16, 1.2, color="#d4a017"))
ax.add_patch(Polygon([(24, 10), (36, 10), (34, 14), (26, 14)], fc="#555")); ax.text(30, 7, "boat / crucible heated\n(current or electron beam)", ha="center", fontsize=8.4)
ax.add_patch(Ellipse((30, 14.5), 7, 2.2, color="#d4a017"))
for ang in np.linspace(-0.5, 0.5, 6):
    ax.annotate("", (30 + 22 * np.sin(ang), 38), (30, 16), arrowprops=dict(arrowstyle="->", color=C["orange"], lw=1.2))
ax.text(7, 27, "vapour travels in\nSTRAIGHT lines\n(line-of-sight)", fontsize=8.6, color=C["orange"])
ax = axs[1]; ax.set_title("(b) Sputtering (DC / RF / magnetron)", fontsize=11.5, fontweight="bold", loc="left")
ax.add_patch(Rectangle((5, 5), 50, 40, fc="#f7f7f7", ec=C["grey"], lw=1.8))
ax.add_patch(Rectangle((15, 38), 30, 3, color="#6b6b6b")); ax.text(30, 42.5, "TARGET (−) e.g. Pt, Sn, ZnO, Al", ha="center", fontsize=8.6)
ax.add_patch(Rectangle((15, 8), 30, 2.4, color="#888")); ax.add_patch(Rectangle((17, 10.4), 26, 1.0, color="#d4a017"))
ax.text(30, 5.8, "substrate (+ / ground) → film grows", ha="center", fontsize=8.6)
ax.add_patch(Ellipse((30, 26), 34, 12, fc="#e6dcfb", ec="none", alpha=0.9)); ax.text(30, 26, "Ar plasma (glow)", ha="center", fontsize=9, color=C["violet"])
for x in (20, 26, 33, 40):
    ax.annotate("", (x, 37.8), (x, 31), arrowprops=dict(arrowstyle="->", color=C["violet"], lw=1.4))
    ax.text(x + 0.6, 34, "Ar⁺", fontsize=7.8, color=C["violet"])
for x in (22, 29, 37):
    ax.annotate("", (x + 1, 12), (x, 20.5), arrowprops=dict(arrowstyle="->", color="#d4a017", lw=1.4))
ax.text(46.5, 17, "knocked-out\natoms land\non substrate", fontsize=8.4, color="#a07800")
ax.text(46.5, 31.5, "Ar gas in\n(+ O₂ for\nreactive\nsputtering)", fontsize=8.4)
fig.suptitle("Physical Vapour Deposition (PVD): solid source → vapour (physically) → thin film", fontsize=12.5, fontweight="bold", y=1.0)
fig.tight_layout()
save(fig, "04_pvd")

# ---------- Fig 4.10 CVD ----------
fig, ax = canvas(13.5, 5.2, 120, 46)
title(ax, "Chemical Vapour Deposition (CVD): gases REACT on a hot substrate", "example: SiH₄ (gas) → Si (solid film) + 2H₂ (gas)   ·   SnCl₄ + O₂ / H₂O → SnO₂ film", W=120, H=46)
ax.add_patch(Rectangle((18, 12), 66, 20, fc="#fff4e6", ec=C["orange"], lw=1.8))
for xx in np.arange(20, 84, 4):
    ax.plot([xx, xx + 2], [10.5, 10.5], color=C["red"], lw=3); ax.plot([xx, xx + 2], [33.5, 33.5], color=C["red"], lw=3)
ax.text(51, 36, "furnace / heater (300–1000 °C)   or plasma (PECVD, lower T)", ha="center", fontsize=9, color=C["red"])
for k in range(5):
    ax.add_patch(Rectangle((30 + k * 9, 14), 6, 1.2, color="#666"))
    ax.add_patch(Rectangle((30 + k * 9, 15.2), 6, 0.7, color="#d4a017"))
ax.text(51, 18.2, "wafers / sensor substrates: film forms on ALL surfaces (conformal)", ha="center", fontsize=8.6)
box(ax, 1, 17, 15, 10, "precursor\ngases in\n(SiH₄, NH₃,\nO₂, TEOS)", fill="blue", fs=8.6)
arrow(ax, (16, 22), (18, 22))
for (xx, yy) in ((26, 25), (40, 27), (55, 24), (68, 27)):
    ax.text(xx, yy, "• • •", fontsize=10, color=C["blue"]); arrow(ax, (xx + 4, yy + 0.4), (xx + 8, yy + 0.4), color=C["blue"], lw=1)
arrow(ax, (84, 22), (88, 22)); box(ax, 88, 17, 16, 10, "by-products\nout (H₂, HCl)\n→ scrubber", fill="grey", fs=8.6)
box(ax, 106, 12, 13, 20, "steps\n1 transport\n2 adsorb\n3 react\n4 film grows\n5 desorb\nby-products", fill="yellow", fs=8.2)
ax.text(60, 4.5, "types: APCVD · LPCVD · PECVD · MOCVD · ALD (atomic layer)  ·  films: SiO₂, Si₃N₄, poly-Si, graphene, CNT, SnO₂, ZnO",
        ha="center", fontsize=9)
ax.set_ylim(0, 46)
save(fig, "04_cvd")

# ---------- Fig 4.11 Anodization ----------
fig = plt.figure(figsize=(13.5, 5.4), dpi=110)
ax = fig.add_axes([0, 0, 0.5, 1]); ax.set_xlim(0, 60); ax.set_ylim(0, 50); ax.axis("off")
ax.set_title("(a) Anodization cell: the METAL is the ANODE", fontsize=11.5, fontweight="bold", loc="left")
ax.add_patch(Rectangle((8, 4), 44, 30, fc=T["blue"], ec=C["blue"], lw=1.8))
ax.text(30, 0.5, "acid electrolyte: oxalic / sulphuric / phosphoric acid, kept cold (0–10 °C)", ha="center", fontsize=8.4)
ax.add_patch(Rectangle((14, 12), 5, 28, color="#a8a8a8")); ax.add_patch(Rectangle((19, 12), 1.4, 22, color="#f0c27b"))
ax.text(21.5, 32.5, "ANODE (+) Al\n→ Al₂O₃ grows", fontsize=8.2, va="top")
ax.add_patch(Rectangle((42, 12), 4, 28, color="#555")); ax.text(40.5, 32.5, "CATHODE (−)\nPt / graphite", fontsize=8.2, va="top", ha="right")
for yy in (14, 17, 20):
    ax.add_patch(Circle((40.6, yy), 0.7, fc="white", ec="#555"))
ax.text(38.6, 11, "H₂ bubbles", fontsize=7.6, ha="right", color=C["grey"])
wire(ax, (16.5, 40), (16.5, 47), (26, 47)); wire(ax, (34, 47), (44, 47), (44, 40))
ax.add_patch(Rectangle((26, 45), 8, 4, fc="white", ec="#222")); ax.text(30, 47, "DC 20–200 V", ha="center", va="center", fontsize=7.8)
ax.text(30, 22, "2Al + 3H₂O → Al₂O₃ + 6H⁺ + 6e⁻\n(anode)\n6H⁺ + 6e⁻ → 3H₂ (cathode)", ha="center", fontsize=7.8)
ax.set_ylim(-2, 50)
ax2 = fig.add_axes([0.52, 0.06, 0.46, 0.86]); ax2.set_xlim(0, 60); ax2.set_ylim(0, 50); ax2.axis("off")
ax2.set_title("(b) Porous anodic alumina (AAO): honeycomb of nano-pores", fontsize=11.5, fontweight="bold", loc="left")
for r in range(4):
    for c in range(6):
        x = 4 + c * 4.6 + (2.3 if r % 2 else 0); y = 34 + r * 3.9
        ax2.add_patch(RegularPolygon((x, y), 6, radius=2.6, orientation=0, fc="#f0c27b", ec="#b08040"))
        ax2.add_patch(Circle((x, y), 1.0, fc="white", ec="#b08040"))
ax2.text(15, 31, "top view: ordered hexagonal cells", ha="center", fontsize=8.4)
ax2.add_patch(Rectangle((36, 6), 22, 5, color="#a8a8a8")); ax2.text(47, 3.6, "Al metal", ha="center", fontsize=8.4)
ax2.add_patch(Rectangle((36, 11), 22, 1.4, color="#c9963f")); ax2.text(59, 11.4, "barrier\nlayer", fontsize=7.6)
for k in range(5):
    ax2.add_patch(Rectangle((36 + k * 4.5, 12.4), 2.0, 16, color="#f0c27b"))
ax2.text(47, 31, "side view: straight pores", ha="center", fontsize=8.4)
ax2.text(2, 18, "pore size 10–400 nm\n(set by voltage & acid)\n\ninterpore distance\n≈ 2.5 nm per volt\n(40 V → ≈ 100 nm)\n\ntwo-step anodization\n→ very ordered pores", fontsize=8.8, va="center")
save(fig, "04_anodization")

# ---------- Fig 4.12 Sol-gel ----------
fig, ax = canvas(14, 5.6, 124, 48)
title(ax, "Sol-gel process: liquid → sol → gel → oxide sensing film", "low-temperature, no vacuum, easy to dope (e.g. Pd in SnO₂ for selectivity)", W=124, H=48)
steps = [("1 Precursor\nsolution", "metal alkoxide\nTEOS (SiO₂), TTIP (TiO₂),\nSnCl₄ / Zn acetate\n+ alcohol, water,\nacid/base catalyst", "blue"),
         ("2 Hydrolysis", "M–OR + H₂O\n→ M–OH + R–OH", "aqua"),
         ("3 Condensation\n→ SOL", "M–OH + HO–M\n→ M–O–M + H₂O\n(tiny particles\nin liquid)", "green"),
         ("4 Coating", "dip-coat / spin-coat /\nspray onto the\nelectrodes", "yellow"),
         ("5 Gelation\n+ drying", "3-D network forms\n(gel) → dried\n(xerogel)", "orange"),
         ("6 Annealing", "300–600 °C →\ncrystalline,\nporous oxide film\n(SnO₂, ZnO, TiO₂)", "red")]
x = 2
for i, (h, b, col) in enumerate(steps):
    box(ax, x, 6, 18.5, 30, "", fill=col)
    ax.text(x + 9.25, 31.5, h, ha="center", va="center", fontsize=9.6, fontweight="bold")
    ax.text(x + 9.25, 17, b, ha="center", va="center", fontsize=8.5)
    if i < len(steps) - 1:
        arrow(ax, (x + 18.5, 21), (x + 20.5, 21))
    x += 20.5
note(ax, 62, 2, "✓ cheap, low T, uniform, controllable porosity & doping    ✗ shrinkage/cracks, thin layers per coat, slow",
     ha="center", fs=9.4, color=C["ink"], style="normal")
ax.set_ylim(0, 48)
save(fig, "04_solgel")

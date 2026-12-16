"""Unit 5 figures: interface chain, Wheatstone bridge, instrumentation amplifier, TIA + charge amp,
ADC quantisation, interfacing challenges, silicon advantages, micromachining, integration, future research."""
from figlib import *
import numpy as np
from matplotlib.patches import Rectangle, Polygon

# ---------- Fig 5.2 Interface electronics chain ----------
fig, ax = canvas(14, 6, 124, 52)
title(ax, "Interface electronics between a sensor and the processor",
      "each block can ADD error (noise, offset, drift) or REMOVE it: that is how interface circuits decide performance", W=124, H=52)
blocks = [("Excitation\nsource", "V / I / AC\nfor R, C, bridge", "orange"),
          ("SENSOR", "R, C, V, I,\ncharge, f", "green"),
          ("Front-end", "bridge · TIA ·\ncharge amp ·\nC-to-V / C-to-f", "aqua"),
          ("Amplifier", "instrumentation\namp (high CMRR,\nlow noise)", "blue"),
          ("Filter", "low-pass /\nanti-alias /\nnotch 50 Hz", "violet"),
          ("ADC", "10–24 bit\nSAR / Σ-Δ\n+ V_ref", "yellow"),
          ("MCU / DSP", "calibrate,\nlinearise,\ncompensate", "blue"),
          ("Digital I/F", "I²C · SPI ·\nUART · BLE", "magenta")]
x = 2
for i, (h, b, col) in enumerate(blocks):
    box(ax, x, 14, 13.4, 22, "", fill=col)
    ax.text(x + 6.7, 32, h, ha="center", va="center", fontsize=9.6, fontweight="bold")
    ax.text(x + 6.7, 22, b, ha="center", va="center", fontsize=8.2)
    if i < len(blocks) - 1:
        arrow(ax, (x + 13.4, 25), (x + 15.3, 25), lw=1.5)
    x += 15.3
for xx, t in ((32, "noise, offset,\nloading"), (47.5, "gain error,\n1/f noise"), (78, "quantisation,\nV_ref drift")):
    ax.text(xx, 7, t, ha="center", fontsize=8.6, color=C["red"])
    arrow(ax, (xx, 10.5), (xx, 13.6), color=C["red"], lw=1.2)
note(ax, 62, 42.5, "", ha="center")
ax.set_ylim(0, 52)
save(fig, "05_interface_chain")

# ---------- Fig 5.3 Wheatstone bridge ----------
fig, ax = canvas(12.5, 6.4, 110, 56)
title(ax, "Wheatstone bridge: turning a tiny ΔR into a voltage", "quarter bridge (1 active gauge): V_out ≈ (V_s / 4) · (ΔR / R)", W=110, H=56)
top, bot, mid, L, Rr = 44, 6, 25, 12, 48
wire(ax, (L, top), (Rr, top)); wire(ax, (L, bot), (Rr, bot))
resistor(ax, (L, top), (L, mid), "R₁ = R", loff=-5)
resistor(ax, (L, mid), (L, bot), "R₂ = R", loff=-5)
resistor(ax, (Rr, top), (Rr, mid), "R₃ = R", loff=5)
resistor(ax, (Rr, mid), (Rr, bot), "R + ΔR\n(sensor)", loff=7, color=C["red"])
dot(ax, (L, mid)); dot(ax, (Rr, mid)); dot(ax, (30, top)); dot(ax, (30, bot))
ax.text(L - 3, mid + 1.5, "A", fontsize=11, fontweight="bold"); ax.text(Rr + 1.5, mid + 1.5, "B", fontsize=11, fontweight="bold")
wire(ax, (L, mid), (24, mid)); wire(ax, (36, mid), (Rr, mid))
ax.add_patch(Circle((30, mid), 4, fc="white", ec="#222", lw=1.6)); ax.text(30, mid, "V_out", ha="center", va="center", fontsize=9)
ax.text(30, top + 2.5, "+V_s", ha="center", fontsize=10); ax.text(30, bot - 3.6, "0 V", ha="center", fontsize=10)
box(ax, 62, 30, 46, 16, "Balanced (ΔR = 0): V_A = V_B → V_out = 0\nSensor changes → V_out ∝ ΔR\nTemperature effects cancel if a dummy\ngauge sits in the adjacent arm", fill="blue", fs=9.2)
box(ax, 62, 8, 46, 18, "Worked example\nR = 120 Ω, ΔR = 0.12 Ω, V_s = 5 V\nV_out ≈ 5 × 0.12 / (4 × 120)\n= 1.25 mV → amplify × 1000 → 1.25 V", fill="green", fs=9.3)
ax.set_ylim(0, 56)
save(fig, "05_wheatstone")

# ---------- Fig 5.4 Instrumentation amplifier ----------
fig, ax = canvas(13, 6.6, 120, 58)
title(ax, "Three-op-amp instrumentation amplifier (INA)", "G = (1 + 2R / R_G) × (R₃ / R₂)   ·   high input impedance · high CMRR · one resistor sets the gain", W=120, H=58)
a1 = opamp(ax, 22, 40, 10, label="A1", flip=True); a2 = opamp(ax, 22, 12, 10, label="A2"); a3 = opamp(ax, 72, 26, 10, label="A3")
wire(ax, (6, a1[1][1]), a1[1]); ax.text(0.5, a1[1][1] + 2.2, "V₂", fontsize=10)
wire(ax, (6, a2[1][1]), a2[1]); ax.text(0.5, a2[1][1] - 3.2, "V₁", fontsize=10)
# gain resistor between the two inverting inputs
wire(ax, (16, a1[0][1]), a1[0]); wire(ax, (16, a2[0][1]), a2[0])
resistor(ax, (16, a1[0][1]), (16, a2[0][1]), "R_G", loff=-4.5)
dot(ax, (19, a1[0][1])); dot(ax, (19, a2[0][1]))
# stage-1 feedback resistors
wire(ax, a1[2], (40, 40)); dot(ax, (40, 40)); wire(ax, (40, 40), (40, 32))
resistor(ax, (40, 32), (19, 32), "R", loff=-2.4); wire(ax, (19, 32), (19, a1[0][1]))
wire(ax, a2[2], (40, 12)); dot(ax, (40, 12)); wire(ax, (40, 12), (40, 20))
resistor(ax, (40, 20), (19, 20), "R"); wire(ax, (19, 20), (19, a2[0][1]))
# stage 2: difference amplifier
resistor(ax, (40, 40), (60, 40), "R₂"); wire(ax, (60, 40), (66, 40), (66, a3[0][1]), a3[0]); dot(ax, (66, 40))
resistor(ax, (66, 40), (88, 40), "R₃"); wire(ax, (88, 40), (88, 26)); dot(ax, (88, 26))
resistor(ax, (40, 12), (60, 12), "R₂", loff=-2.4); wire(ax, (60, 12), (66, 12), (66, a3[1][1]), a3[1]); dot(ax, (66, 12))
resistor(ax, (66, 12), (66, 2), None, size=5); ground(ax, (66, 2)); ax.text(68, 6.5, "R₃", fontsize=10.5)
wire(ax, a3[2], (96, 26)); ax.text(97, 26, "V_out = G (V₁ − V₂)", fontsize=10, va="center")
box(ax, 84, 3, 34, 12, "e.g. R = 25 kΩ, R₃ = R₂:\nG = 1000 → R_G = 2R/(G−1)\n= 50 kΩ / 999 ≈ 50 Ω", fill="yellow", fs=8.8)
ax.text(30, 26, "stage 1: buffers + gain", ha="center", fontsize=8.6, color=C["grey"]); ax.text(80, 16, "stage 2:\ndifference\namp", ha="center", fontsize=8.6, color=C["grey"])
ax.set_ylim(0, 58)
save(fig, "05_inamp")

# ---------- Fig 5.5 TIA and charge amplifier ----------
fig, axs = plt.subplots(1, 2, figsize=(13.5, 4.6), dpi=110)
for a in axs:
    a.set_xlim(0, 60); a.set_ylim(0, 40); a.axis("off")
ax = axs[0]; ax.set_title("(a) Transimpedance amplifier (TIA): current → voltage", fontsize=11, fontweight="bold", loc="left")
o = opamp(ax, 24, 18, 12)
ax.add_patch(Circle((10, 18), 3, fc=T["green"], ec=C["green"])); ax.text(10, 18, "I", ha="center", va="center", fontsize=11)
ax.text(10, 11, "photodiode /\nelectrochemical\ngas sensor", ha="center", fontsize=8.4)
wire(ax, (13, 18), (18, 18), (18, o[0][1]), o[0]); wire(ax, o[1], (21, o[1][1]), (21, 9)); ground(ax, (21, 9))
wire(ax, (18, o[0][1]), (18, 30)); resistor(ax, (18, 30), (40, 30), "R_f"); wire(ax, (40, 30), (40, 18)); wire(ax, o[2], (46, 18))
ax.text(47, 18, "V_out = −I·R_f", fontsize=10, va="center")
ax.text(30, 2.5, "e.g. 50 nA/ppm CO sensor, 100 ppm → 5 µA; R_f = 100 kΩ → 0.5 V", ha="center", fontsize=8.6)
ax = axs[1]; ax.set_title("(b) Charge amplifier: charge → voltage (piezo)", fontsize=11, fontweight="bold", loc="left")
o = opamp(ax, 24, 18, 12)
ax.add_patch(Rectangle((6, 14), 7, 8, fc=T["orange"], ec=C["orange"])); ax.text(9.5, 18, "Q", ha="center", va="center", fontsize=11)
ax.text(9.5, 10, "piezoelectric\nsensor\nQ = d·F", ha="center", fontsize=8.4)
wire(ax, (13, 18), (18, 18), (18, o[0][1]), o[0]); wire(ax, o[1], (21, o[1][1]), (21, 9)); ground(ax, (21, 9))
wire(ax, (18, o[0][1]), (18, 30)); capacitor(ax, (18, 30), (40, 30), "C_f"); wire(ax, (40, 30), (40, 18)); wire(ax, o[2], (46, 18))
ax.text(47, 18, "V_out = −Q / C_f", fontsize=10, va="center")
ax.text(30, 2.5, "e.g. Q = 100 pC, C_f = 100 pF → 1 V; cable capacitance doesn't matter", ha="center", fontsize=8.6)
fig.tight_layout()
save(fig, "05_tia_charge")

# ---------- Fig 5.6 ADC quantisation ----------
fig, axs = plt.subplots(1, 2, figsize=(13, 4.4), dpi=110, gridspec_kw=dict(width_ratios=[1.2, 1]))
v = np.linspace(0, 1, 500)
N = 3
axs[0].plot(v, v * 2 ** N, color=C["grey"], ls="--", lw=1.4, label="ideal (infinite resolution)")
axs[0].step(v, np.floor(v * 2 ** N).clip(0, 2 ** N - 1), where="post", color=C["blue"], lw=2.4, label="3-bit ADC output code")
axs[0].legend(frameon=False, fontsize=9.5, loc="upper left")
axs[0].annotate("1 LSB = V_ref / 2ᴺ", (0.5, 4), (0.62, 1.6), fontsize=10, arrowprops=dict(arrowstyle="->"))
styled_axes(axs[0], "Input voltage (fraction of V_ref)", "Digital code", "Quantisation: the staircase (3-bit shown)")
ax = axs[1]; ax.axis("off")
ax.set_title("Resolution with V_ref = 3.3 V", fontsize=12.5, fontweight="bold", loc="left")
rows = [("Bits N", "1 LSB", "Ideal SNR"), ("10", "3.22 mV", "62 dB"), ("12", "0.806 mV", "74 dB"), ("16", "50.4 µV", "98 dB"), ("24", "0.197 µV", "146 dB")]
for i, r in enumerate(rows):
    for j, c in enumerate(r):
        ax.text(0.05 + j * 0.33, 0.85 - i * 0.14, c, fontsize=11, fontweight="bold" if i == 0 else "normal", transform=ax.transAxes)
ax.text(0.05, 0.1, "SNR ≈ 6.02 N + 1.76 dB  ·  sample at f_s ≥ 2 f_max (Nyquist)\nLM35 (10 mV/°C) on 12-bit: 0.806 mV → 0.08 °C steps", fontsize=9.6, transform=ax.transAxes)
fig.tight_layout()
save(fig, "05_adc")

# ---------- Fig 5.7 Interfacing challenges ----------
card_grid("05_challenges", "Challenges in interfacing smart sensors",
          "each problem with its usual fix (in italics)", [
              ("Tiny signals + noise", "µV–mV outputs buried in\nthermal & 1/f noise; long\nwires pick up 50 Hz hum", "low-noise, high-CMRR amps", "red"),
              ("Many output types", "R, C, V, I, charge, frequency,\nimpedance → no single\n'universal' interface", "configurable front-ends", "orange"),
              ("Offset, drift, temperature", "sensor AND electronics drift\nwith temperature and age", "auto-zero, chopper, compensation", "yellow"),
              ("Non-linearity & cross-sensitivity", "bridges, thermistors, gas\nsensors are non-linear and\nreact to T and RH too", "look-up tables, fusion", "green"),
              ("Loading / impedance", "high-impedance sensors (pH,\npiezo) need very high input\nimpedance; stray capacitance", "buffers, guarding", "aqua"),
              ("Power budget", "battery nodes need µW;\nexcitation, heaters and ADC\ncost energy", "duty cycling, sleep", "blue"),
              ("EMI, ESD, harsh environment", "motors, radios, lightning,\nheat, moisture, vibration", "shielding, filtering, protection", "violet"),
              ("Mixed-signal integration", "digital switching noise couples\ninto sensitive analog parts\non one chip", "layout, separate supplies", "magenta"),
              ("Standards, security, cost", "many protocols (I²C, SPI, BLE,\nLoRa…), IEEE 1451 not universal;\ncyber attacks; unit cost", "standard APIs, encryption", "grey"),
          ], ncol=3, w=13.5, h=7.6)

# ---------- Fig 5.8 Advantages of silicon ----------
card_grid("05_silicon_advantages", "Why silicon? 10 advantages of silicon technology for smart sensors",
          "mnemonic in card order: 'My Silly Cat Bites Many Mice, Never Purrs, Loves Milk'", [
              ("1 Mechanical strength", "Young's modulus ~130–190 GPa\n(close to steel), lighter,\nno plastic flow → no hysteresis", "diaphragms, beams, springs", "blue"),
              ("2 Many sensing effects", "piezoresistive, Hall, photo-\nelectric (λ < 1.1 µm), Seebeck,\nPN-junction temperature", "one material, many sensors", "green"),
              ("3 CMOS integration", "sensor + amp + ADC + MCU\non ONE chip → true smart\nsensor, less noise", "monolithic smart sensors", "aqua"),
              ("4 Batch fabrication", "thousands of identical sensors\nper wafer → very low cost\nand good matching", "₹-level MEMS chips", "yellow"),
              ("5 Miniaturisation (MEMS)", "µm-size parts → tiny, light,\nfits phones and wearables", "accelerometer, microphone", "orange"),
              ("6 Micromachining", "bulk (KOH etch, 54.7° walls),\nsurface (sacrificial layers),\nDRIE → 3-D structures", "pressure & inertial sensors", "red"),
              ("7 Native SiO₂ / Si₃N₄", "excellent insulators, masks,\npassivation, sacrificial layers", "", "violet"),
              ("8 Purity & reliability", "single-crystal, reproducible,\nlong-term stable, well studied", "automotive-grade sensors", "magenta"),
              ("9 Low power, high speed", "on-chip processing at mW–µW", "battery IoT nodes", "green"),
              ("10 Mature ecosystem, scalability", "decades of IC know-how,\nfoundries, design tools;\nscales from 1 to millions", "fast time-to-market", "blue"),
          ], ncol=3, w=13.5, h=7.6)

# ---------- Fig 5.9 Bulk vs surface micromachining ----------
fig, axs = plt.subplots(1, 2, figsize=(13.5, 4.4), dpi=110)
for a in axs:
    a.set_xlim(0, 60); a.set_ylim(-7.5, 34); a.axis("off")
ax = axs[0]; ax.set_title("(a) Bulk micromachining: etch INTO the wafer", fontsize=11.5, fontweight="bold", loc="left")
ax.add_patch(Polygon([(5, 0), (20, 0), (27, 18), (5, 18)], fc="#cfcfcf", ec="#888"))
ax.add_patch(Polygon([(40, 0), (55, 0), (55, 18), (33, 18)], fc="#cfcfcf", ec="#888"))
ax.add_patch(Rectangle((5, 18), 50, 2.2, color=C["orange"])); ax.text(30, 23, "thin Si diaphragm (pressure sensor)", ha="center", fontsize=9)
ax.text(30, -2.2, "KOH etch from the back → sloped {111} walls at 54.7°", ha="center", fontsize=8.8)
ax.text(22.6, 1.5, "54.7°", fontsize=8.6, color=C["red"])
ax.text(30, -5.6, "used for: pressure sensors, thermal isolation membranes, nozzles", ha="center", fontsize=8.8, color=C["grey"])
ax = axs[1]; ax.set_title("(b) Surface micromachining: build ON the wafer", fontsize=11.5, fontweight="bold", loc="left")
ax.add_patch(Rectangle((3, 0), 25, 8, color="#cfcfcf")); ax.add_patch(Rectangle((32, 0), 25, 8, color="#cfcfcf"))
ax.add_patch(Rectangle((6, 8), 19, 3, color=C["yellow"])); ax.add_patch(Rectangle((6, 11), 19, 2, color=C["blue"]))
ax.text(15.5, 17, "1 deposit sacrificial SiO₂ (yellow)\n+ structural poly-Si (blue)", ha="center", fontsize=8.6)
ax.add_patch(Rectangle((35, 8), 3, 3, color=C["blue"])); ax.add_patch(Rectangle((35, 11), 19, 2, color=C["blue"]))
ax.text(46, 17, "2 dissolve the sacrificial layer\n(HF) → free-standing beam", ha="center", fontsize=8.6)
arrow(ax, (28.5, 11), (31.5, 11))
ax.text(30, -5.6, "used for: accelerometers, gyroscopes, comb drives, micromirrors", ha="center", fontsize=8.8, color=C["grey"])
fig.tight_layout()
save(fig, "05_micromachining")

# ---------- Fig 5.10 Future research directions ----------
card_grid("05_future", "Future scope of research in smart sensors",
          "where the field is heading (good for any 'future scope' or 'emerging trends' question)", [
              ("Edge AI / TinyML", "on-sensor machine learning;\nneuromorphic, in-sensor\ncomputing", "decide without the cloud", "blue"),
              ("Self-powered sensors", "energy harvesting: solar,\npiezo, thermoelectric, RF,\ntriboelectric nanogenerators", "battery-free IoT", "green"),
              ("Flexible & wearable", "printed, stretchable, e-skin,\ntattoo and textile sensors", "health patches", "orange"),
              ("New nanomaterials", "graphene, CNT, MXenes, MOFs,\nmetal-oxide nanostructures\nfor selectivity & sensitivity", "ppb gas detection", "red"),
              ("Bio & medical sensing", "non-invasive glucose, sweat,\nbreath analysis, implantable\nand biodegradable sensors", "", "magenta"),
              ("Multi-sensor fusion, e-nose", "arrays + pattern recognition\nfor smell, taste, food quality", "", "yellow"),
              ("Ultra-low-power wireless", "BLE, NB-IoT, LoRa, backscatter,\n5G/6G massive IoT", "", "aqua"),
              ("Security & trust", "on-chip encryption, PUF IDs,\ntamper detection, privacy", "", "violet"),
              ("New platforms", "3-D / chiplet integration,\nquantum sensors, digital twins,\ngreen & recyclable sensors", "", "grey"),
          ], ncol=3, w=13.5, h=7.6)

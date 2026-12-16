"""Unit 2 figures: sensor chain, classification tree, capacitive, resistive, SAW, humidity, gas sensors."""
from figlib import *
import numpy as np
from matplotlib.patches import Rectangle, Polygon, Ellipse

# ---------- Fig 2.2 Sensor, transducer, actuator ----------
fig, ax = canvas(13, 4.6, 110, 38)
title(ax, "Sensor → signal conditioning → processor → actuator",
      "a sensor is an INPUT transducer; an actuator is an OUTPUT transducer", W=110, H=38)
chain = [("Measurand\n(physical world)\ntemperature, gas,\npressure, light", "grey"),
         ("SENSOR\nsensing element turns\nit into an electrical\nchange (R, C, V, f)", "green"),
         ("Signal\nconditioning\namplify, filter,\nADC", "aqua"),
         ("Processor\n(MCU)\ndecide", "blue"),
         ("ACTUATOR\nelectrical → action\nmotor, valve,\nbuzzer, relay", "orange")]
x = 2
for i, (t, col) in enumerate(chain):
    box(ax, x, 6, 19, 20, t, fill=col, fs=9.3)
    if i < len(chain) - 1:
        arrow(ax, (x + 19, 16), (x + 22, 16))
    x += 22
note(ax, 55, 2.2, "Thermostat story: thermistor (sensor) feels heat → MCU compares with 25 °C → relay switches the fan (actuator)",
     ha="center", fs=9.6, color=C["ink"], style="normal")
ax.set_ylim(0, 38)
save(fig, "02_sensor_chain")

# ---------- Fig 2.3 Classification of sensors (tree) ----------
fig, ax = canvas(14, 6.6, 120, 58)
title(ax, "Classification of sensors (6 ways to classify)",
      "mnemonic 'MP-OCPA': Measurand, Power, Output, Contact, Principle, Application", W=120, H=58)
box(ax, 47, 44, 26, 6, "SENSORS", fill="#1e1d1b", edge="#1e1d1b", tc="white", bold=True, fs=12)
cats = [("1 By measurand", "Physical: temp, pressure,\nforce, light, sound, flow\nChemical: gas, pH,\nhumidity\nBiological: glucose, DNA,\nbacteria (biosensors)", "green"),
        ("2 By power need", "Self-generating\n(no supply): thermocouple,\npiezo, photovoltaic cell\nNeed excitation (supply):\nRTD, thermistor, strain\ngauge, capacitive", "orange"),
        ("3 By output", "Analog: voltage / current\n(LM35, thermistor)\nDigital: I²C, SPI, 1-wire\n(DHT22, BME280,\nDS18B20)", "blue"),
        ("4 By contact", "Contact: thermocouple,\nsoil probe, pH electrode\nNon-contact: IR\nthermometer, ultrasonic,\nradar, LiDAR, camera", "violet"),
        ("5 By principle", "resistive · capacitive ·\ninductive · piezoelectric ·\noptical · acoustic (SAW) ·\nelectrochemical ·\nthermoelectric · Hall", "red"),
        ("6 By application", "environmental · medical ·\nautomotive · agriculture ·\nindustrial · consumer\n(smartphone, wearable)", "yellow")]
cw = 18.6
for i, (h, b, col) in enumerate(cats):
    x = 2 + i * (cw + 1.2)
    box(ax, x, 3, cw, 31, "", fill=col)
    ax.text(x + cw / 2, 30.5, h, ha="center", va="center", fontsize=10, fontweight="bold")
    ax.text(x + cw / 2, 16, b, ha="center", va="center", fontsize=8.9, linespacing=1.35)
    arrow(ax, (60, 44), (x + cw / 2, 34.2), lw=1.3)
ax.set_ylim(0, 58)
save(fig, "02_classification")

# ---------- Fig 2.5 Capacitive sensor: three ways to change C ----------
fig, ax = canvas(13.5, 6, 120, 52)
title(ax, "Capacitive sensor: C = ε₀ εᵣ A / d   (change any one of the three)",
      "ε₀ = 8.854 × 10⁻¹² F/m · εᵣ = relative permittivity (air 1, polymer 3–4, water ≈ 80)", W=120, H=52)
def plates(x0, y0, w, gap, shift=0, fill=None, label=""):
    ax.add_patch(Rectangle((x0, y0 + gap), w, 1.6, color=C["grey"]))
    ax.add_patch(Rectangle((x0 + shift, y0), w, 1.6, color=C["grey"]))
    if fill:
        ax.add_patch(Rectangle((x0 + shift, y0 + 1.6), w - shift if shift >= 0 else w, gap - 1.6, color=fill, alpha=0.6))
# (a) change d
plates(8, 20, 26, 12)
ax.add_patch(Rectangle((8, 27), 26, 1.6, color=C["grey"], alpha=0.3, ls="--"))
ax.text(35.5, 27.8, "← pressed", fontsize=8.5, color=C["grey"], va="center")
arrow(ax, (21, 40), (21, 34.5), "pressure / force", toff=(0, 3))
ax.text(21, 13, "(a) Change gap d\npressure, force, displacement,\nproximity, accelerometer", ha="center", fontsize=9.6)
# (b) change A
plates(46, 20, 24, 10, shift=9)
arrow(ax, (50, 36), (62, 36), "top plate slides", toff=(0, 2.6))
ax.text(58, 13, "(b) Change overlap area A\nangle, position, level, touch\nslider", ha="center", fontsize=9.6)
# (c) change eps
plates(84, 20, 26, 10, fill=T["blue"])
for xx in np.linspace(87, 107, 6):
    ax.add_patch(Circle((xx, 26), 0.8, color=C["blue"]))
ax.text(97, 33.5, "water molecules enter\nthe dielectric → εᵣ ↑", ha="center", fontsize=9)
ax.text(97, 13, "(c) Change permittivity εᵣ\nHUMIDITY, liquid level, soil\nmoisture, material sensing", ha="center", fontsize=9.6)
note(ax, 60, 4, "All three: a small change → a change in C → measured by a C-to-voltage / C-to-frequency interface (Unit 5)",
     ha="center", fs=9.6, color=C["ink"], style="normal")
ax.set_ylim(0, 52)
save(fig, "02_capacitive")

# ---------- Fig 2.8 Capacitive + piezoresistive pressure sensors ----------
fig, ax = canvas(13.5, 6.2, 120, 54)
title(ax, "Two MEMS pressure sensors: capacitive (left) and piezoresistive (right)",
      "both use a thin silicon DIAPHRAGM that bends under pressure", W=120, H=54)
# capacitive
ax.add_patch(Rectangle((5, 10), 46, 4, color=C["grey"], alpha=0.5)); ax.text(28, 8, "substrate + fixed electrode", ha="center", fontsize=9)
ax.add_patch(Rectangle((5, 14), 6, 12, color=C["grey"], alpha=0.5)); ax.add_patch(Rectangle((45, 14), 6, 12, color=C["grey"], alpha=0.5))
ax.add_patch(Rectangle((11, 14), 34, 1, color=C["blue"]))
xs = np.linspace(11, 45, 60); ys = 25.5 - 4.2 * np.sin(np.pi * (xs - 11) / 34)
ax.fill_between(xs, ys, ys + 1.4, color=C["orange"])
ax.add_patch(Rectangle((5, 26), 6, 1.4, color=C["orange"])); ax.add_patch(Rectangle((45, 26), 6, 1.4, color=C["orange"]))
ax.text(28, 18.6, "gap d (vacuum / air)", ha="center", fontsize=8.8)
for xx in (18, 28, 38):
    arrow(ax, (xx, 37), (xx, 29.5), color=C["red"])
ax.text(28, 39.5, "pressure P", ha="center", fontsize=10, color=C["red"])
ax.text(28, 2.4, "P ↑ → diaphragm bends → d ↓ → C ↑\nlow power, low temperature drift", ha="center", fontsize=9.4)
# piezoresistive
ax.add_patch(Polygon([(62, 10), (69, 10), (77, 24), (62, 24)], fc=T["grey"], ec=C["grey"]))
ax.add_patch(Polygon([(107, 10), (114, 10), (114, 24), (99, 24)], fc=T["grey"], ec=C["grey"]))
ax.add_patch(Rectangle((62, 24), 52, 2.4, color=C["orange"]))
ax.text(88, 16, "empty cavity, etched from\nthe back with KOH (sloped walls)", ha="center", fontsize=8.8)
for xx, col in ((66, C["red"]), (78, C["blue"]), (96, C["blue"]), (108, C["red"])):
    ax.add_patch(Rectangle((xx - 2, 26.4), 4, 1.2, color=col))
ax.text(88, 30, "4 piezoresistors at the diaphragm edges/centre\nwired as a Wheatstone bridge", ha="center", fontsize=9)
for xx in (76, 88, 100):
    arrow(ax, (xx, 39), (xx, 34.6), color=C["red"])
ax.text(88, 41, "pressure P", ha="center", fontsize=10, color=C["red"])
ax.text(88, 2.4, "P ↑ → strain in silicon → R changes (2 up, 2 down)\n→ bridge output voltage ∝ P", ha="center", fontsize=9.4)
ax.set_ylim(0, 54)
save(fig, "02_pressure")

# ---------- Fig 2.6 Resistive temperature sensors: RTD vs NTC ----------
T_ = np.linspace(-20, 120, 200)
fig, axs = plt.subplots(1, 2, figsize=(12.5, 4.4), dpi=110)
R_pt = 100 * (1 + 0.00385 * T_)
axs[0].plot(T_, R_pt, color=C["blue"], lw=2.4)
axs[0].scatter([0, 100], [100, 138.5], color=C["red"], zorder=5)
axs[0].annotate("0 °C → 100 Ω", (0, 100), (10, 88), fontsize=9.5)
axs[0].annotate("100 °C → 138.5 Ω", (100, 138.5), (52, 140), fontsize=9.5)
styled_axes(axs[0], "Temperature (°C)", "Resistance (Ω)", "RTD Pt100: R = R₀(1 + αT), α = 0.00385/°C  → LINEAR")
Tk = T_ + 273.15
R_ntc = 10 * np.exp(3950 * (1 / Tk - 1 / 298.15))
axs[1].plot(T_, R_ntc, color=C["orange"], lw=2.4)
axs[1].set_yscale("log")
axs[1].scatter([25, 50], [10, 3.588], color=C["red"], zorder=5)
axs[1].annotate("25 °C → 10 kΩ", (25, 10), (35, 20), fontsize=9.5)
axs[1].annotate("50 °C → 3.59 kΩ", (50, 3.588), (58, 5), fontsize=9.5)
styled_axes(axs[1], "Temperature (°C)", "Resistance (kΩ, log scale)", "NTC thermistor: R = R₀·e^{β(1/T − 1/T₀)} → steep, NON-linear")
fig.tight_layout()
save(fig, "02_resistive_temp")

# ---------- Fig 2.7 Strain gauge ----------
fig, ax = canvas(12, 4.6, 110, 40)
title(ax, "Metal-foil strain gauge: stretch the wire → longer + thinner → R ↑",
      "R = ρL/A ·  gauge factor GF = (ΔR/R) / ε  (≈ 2 for metal foil, 50–200 for silicon piezoresistors)", W=110, H=40)
ax.add_patch(Rectangle((6, 6), 50, 22, fc=T["yellow"], ec=C["yellow"]))
xs = [12]
path = []
for i in range(8):
    x = 14 + i * 4.5
    path += [(x, 10), (x, 24), (x + 2.25, 24), (x + 2.25, 10)]
xs_, ys_ = zip(*([(10, 10)] + path + [(52, 10)]))
ax.plot(xs_, ys_, color=C["orange"], lw=2.2)
ax.add_patch(Rectangle((7, 8.5), 4, 3, color=C["grey"])); ax.add_patch(Rectangle((51, 8.5), 4, 3, color=C["grey"]))
ax.text(31, 3.5, "foil grid on a thin backing, glued to the part", ha="center", fontsize=9)
arrow(ax, (6, 17), (0.5, 17), color=C["red"]); arrow(ax, (56, 17), (61.5, 17), color=C["red"])
ax.text(64, 25, "Worked example", fontsize=10.5, fontweight="bold")
ax.text(64, 15, "R = 120 Ω, GF = 2, strain ε = 500 µε\nΔR = GF × ε × R\n    = 2 × 500×10⁻⁶ × 120\n    = 0.12 Ω  (tiny! → needs a\n      Wheatstone bridge + amplifier)", fontsize=9.6, va="center")
ax.set_ylim(0, 40)
save(fig, "02_strain_gauge")

# ---------- Fig 2.9 SAW delay-line device ----------
fig, ax = canvas(14, 7, 120, 60)
title(ax, "Surface Acoustic Wave (SAW) delay-line sensor",
      "input IDT turns RF voltage into a surface wave → wave travels → output IDT turns it back into voltage", W=120, H=60)
sub = Polygon([(8, 14), (104, 14), (114, 24), (18, 24)], fc=T["violet"], ec=C["violet"], lw=1.5)
ax.add_patch(sub)
ax.add_patch(Polygon([(8, 14), (104, 14), (104, 9), (8, 9)], fc="#cfc6f5", ec=C["violet"]))
ax.add_patch(Polygon([(104, 14), (114, 24), (114, 19), (104, 9)], fc="#bdb2ee", ec=C["violet"]))
ax.text(56, 6.5, "piezoelectric substrate: quartz, LiNbO₃ (lithium niobate), LiTaO₃", ha="center", fontsize=9.5)
def idt(x0, label):
    # two bus bars (front and back edge) and fingers that alternate between them
    ax.plot([x0 + 0.6, x0 + 12.6], [15.0, 15.0], color="#b8860b", lw=3.2)
    ax.plot([x0 + 3.6, x0 + 15.6], [23.0, 23.0], color="#b8860b", lw=3.2)
    for k in range(6):
        xa = x0 + 1.4 + k * 2.1
        if k % 2 == 0:   # from the front bar, stops short of the back bar
            ax.plot([xa, xa + 2.4], [15.0, 21.2], color="#b8860b", lw=2.4)
        else:            # from the back bar, stops short of the front bar
            ax.plot([xa + 0.7, xa + 3.1], [16.8, 23.0], color="#b8860b", lw=2.4)
    ax.text(x0 + 8, 27, label, ha="center", fontsize=9.5, fontweight="bold")
idt(16, "input IDT")
idt(80, "output IDT")
# wave
xs = np.linspace(31, 79, 300)
ax.plot(xs, 19 + 0.9 * np.sin(2 * np.pi * (xs - 31) / 4.8), color=C["blue"], lw=1.6)
ax.add_patch(Polygon([(44, 15.5), (66, 15.5), (69, 22.5), (47, 22.5)], fc=T["green"], ec=C["green"], ls="--", alpha=0.8))
ax.text(57, 30.5, "sensing area / path length L\n(coated with a film for gas;\nbare for temperature)", ha="center", fontsize=9)
source(ax, (6, 38), (6, 48), None, kind="ac")
ax.plot([6, 6, 20], [38, 33, 33], color="#222", lw=1.6); ax.plot([20, 20], [33, 23], color="#222", lw=1.6)
ax.text(10, 50.5, "RF input", fontsize=9.5)
ax.plot([92, 106, 106], [23, 33, 33], color="#222", lw=1.6)
box(ax, 101, 33, 16, 9, "measure\nf, phase,\ndelay", fill="aqua", fs=9)
arrow(ax, (31, 19), (37, 19), color=C["blue"]); ax.text(47, 11.2, "Rayleigh wave, v ≈ 3000–4000 m/s", fontsize=8.8, color=C["blue"])
ax.text(60, 46, "f₀ = v / λ     delay τ = L / v     phase φ = 2πf₀L / v", ha="center", fontsize=11.5,
        bbox=dict(boxstyle="round,pad=0.4", fc="white", ec=C["grey"]))
ax.text(60, 40.5, "temperature / gas changes v (and L) → f₀, τ and φ shift → that shift IS the reading", ha="center", fontsize=9.6, color=C["red"])
ax.set_ylim(2, 60)
save(fig, "02_saw_device")

# ---------- Fig 2.10 IDT geometry ----------
fig, ax = canvas(10, 5.4, 90, 48)
title(ax, "Interdigital transducer (IDT): comb-shaped metal fingers",
      "finger width = gap = λ/4  →  one period = λ  →  works best at f₀ = v/λ", W=90, H=48)
ax.add_patch(Rectangle((8, 30), 70, 2.4, color="#b8860b")); ax.add_patch(Rectangle((8, 6), 70, 2.4, color="#b8860b"))
for k in range(8):
    x = 12 + k * 8
    if k % 2 == 0:
        ax.add_patch(Rectangle((x, 12), 4, 18, color="#b8860b"))
    else:
        ax.add_patch(Rectangle((x, 8.4), 4, 18, color="#b8860b"))
ax.text(4, 31, "+", fontsize=14, fontweight="bold"); ax.text(4, 7, "−", fontsize=14, fontweight="bold")
arrow(ax, (12, 35.5), (28, 35.5), both=True); ax.text(20, 37.2, "λ (one period)", ha="center", fontsize=9.5)
arrow(ax, (12, 4), (16, 4), both=True); ax.text(14, 1.6, "λ/4", ha="center", fontsize=9.5)
ax.text(82, 19, "neighbouring\nfingers have\nopposite\npolarity", fontsize=9, va="center")
ax.set_ylim(0, 48)
save(fig, "02_idt")

# ---------- Fig 2.11 SAW temperature response ----------
T_ = np.linspace(-20, 120, 200)
f0 = 87.2
fig, axs = plt.subplots(1, 2, figsize=(12.5, 4.5), dpi=110, gridspec_kw=dict(width_ratios=[1.15, 1]))
axs[0].plot(T_, f0 * (1 - 94e-6 * (T_ - 25)), color=C["red"], lw=2.4, label="YZ-LiNbO₃ (TCF ≈ −94 ppm/°C): good SENSOR")
axs[0].plot(T_, f0 * (1 - 0.034e-6 * (T_ - 25) ** 2), color=C["blue"], lw=2.4, label="ST-cut quartz (TCF ≈ 0 near 25 °C): good REFERENCE\n(both drawn at the same f₀ to compare)")
axs[0].legend(frameon=False, fontsize=9, loc="lower left")
styled_axes(axs[0], "Temperature (°C)", "Centre frequency f₀ (MHz)", "SAW frequency falls as temperature rises")
axs[0].annotate("−8.2 kHz per °C", (75, f0 * (1 - 94e-6 * 50)), (78, 87.25), fontsize=9.5, arrowprops=dict(arrowstyle="->"))
ax = axs[1]; ax.set_xlim(0, 100); ax.set_ylim(0, 60); ax.axis("off")
ax.set_title("Wireless, battery-free SAW temperature tag", fontsize=12.5, fontweight="bold", loc="left")
box(ax, 2, 30, 22, 18, "Reader\nsends RF\npulse,\nlistens\nfor echoes", fill="blue", fs=9)
ax.plot([24, 34], [41, 46], color="#444", ls=":", lw=2); ax.text(28, 47, "radio", ha="center", fontsize=8.5)
ax.add_patch(Polygon([(36, 20), (98, 20), (98, 32), (36, 32)], fc=T["violet"], ec=C["violet"]))
ax.plot([40, 40, 36], [32, 44, 48], color="#222", lw=1.5); ax.text(34, 50, "antenna", fontsize=8.5)
for k in range(4):
    ax.plot([40 + k * 1.4, 40 + k * 1.4], [22, 30], color="#b8860b", lw=2.2)
for xr in (60, 75, 90):
    for k in range(3):
        ax.plot([xr + k * 1.2, xr + k * 1.2], [22, 30], color=C["grey"], lw=2)
ax.text(76, 34.5, "reflectors at known distances", ha="center", fontsize=8.6)
ax.text(60, 8, "echo delays change with temperature →\nreader computes T. No battery, works at\nhigh T, on rotating or high-voltage parts.", ha="center", fontsize=9)
fig.tight_layout()
save(fig, "02_saw_temperature")

# ---------- Fig 2.12 Humidity sensors: capacitive structure + curves ----------
fig = plt.figure(figsize=(13, 4.8), dpi=110)
ax = fig.add_axes([0.0, 0.0, 0.42, 1]); ax.set_xlim(0, 60); ax.set_ylim(0, 50); ax.axis("off")
ax.set_title("Capacitive humidity sensor (cross-section)", fontsize=12, fontweight="bold", loc="left")
ax.add_patch(Rectangle((4, 6), 52, 6, fc=T["grey"], ec=C["grey"])); ax.text(30, 9, "substrate (glass / silicon / ceramic)", ha="center", fontsize=8.8)
ax.add_patch(Rectangle((8, 12), 44, 2, color=C["grey"])); ax.text(54, 13, "bottom\nelectrode", fontsize=8, va="center")
ax.add_patch(Rectangle((8, 14), 44, 10, fc=T["yellow"], ec=C["yellow"])); ax.text(30, 19, "hygroscopic dielectric:\npolyimide polymer or porous Al₂O₃", ha="center", fontsize=8.8)
for xx in np.arange(9, 52, 4.5):
    ax.add_patch(Rectangle((xx, 24), 3, 1.6, color="#555555"))
ax.text(54, 25, "porous top\nelectrode", fontsize=8, va="center")
for xx in (14, 22, 30, 38, 46):
    ax.add_patch(Circle((xx, 31), 1.1, color=C["blue"])); arrow(ax, (xx, 29.6), (xx, 26.2), color=C["blue"], lw=1.2)
ax.text(30, 36, "water vapour (εᵣ ≈ 80) diffuses in", ha="center", fontsize=9, color=C["blue"])
ax.text(30, 1.5, "RH ↑ → more water in film → εᵣ ↑ → C ↑ (nearly linear)", ha="center", fontsize=9.3, color=C["red"])
ax2 = fig.add_axes([0.48, 0.14, 0.22, 0.72])
rh = np.linspace(0, 100, 100)
ax2.plot(rh, 124 + 0.105 * rh, color=C["blue"], lw=2.4)
styled_axes(ax2, "Relative humidity (%)", "Capacitance (pF)", "Capacitive: C ∝ RH")
ax3 = fig.add_axes([0.77, 0.14, 0.22, 0.72])
ax3.plot(rh[10:], 10 ** (7 - 0.045 * rh[10:]), color=C["orange"], lw=2.4); ax3.set_yscale("log")
styled_axes(ax3, "Relative humidity (%)", "Impedance (Ω, log)", "Resistive: Z falls exponentially")
save(fig, "02_humidity")

# ---------- Fig 2.13 MOS gas sensor mechanism ----------
fig, ax = canvas(13.5, 5.8, 120, 50)
title(ax, "Metal-oxide (MOS / chemiresistor) gas sensor: n-type SnO₂ heated to 200–400 °C",
      "oxygen steals electrons in clean air → high R; a reducing gas (CO, CH₄, H₂, alcohol) gives them back → low R", W=120, H=50)
def grains(x0, dep, lab, Rtxt, gas=None):
    for i in range(3):
        cx = x0 + 9 + i * 15
        ax.add_patch(Circle((cx, 22), 7.6, fc="#f4d9a8", ec="#b38b3c", lw=1.4))
        ax.add_patch(Circle((cx, 22), 7.6 - dep, fc="#fff3dc", ec="none"))
        for a in np.linspace(0, 2 * np.pi, 9)[:-1]:
            ax.text(cx + 8.8 * np.cos(a), 22 + 8.8 * np.sin(a), "O⁻", fontsize=6.8 if gas is None else 6.0,
                    ha="center", va="center", color=C["red"], alpha=1 if gas is None else 0.35)
    ax.text(x0 + 24, 9, lab, ha="center", fontsize=9.6, fontweight="bold")
    ax.text(x0 + 24, 5, Rtxt, ha="center", fontsize=9.3, color=C["red"])
    if gas:
        ax.text(x0 + 24, 36.5, gas, ha="center", fontsize=9, color=C["blue"])
grains(2, 3.2, "In clean air: thick depletion layer\n(dark rim) at grain boundaries", "high barrier → HIGH resistance Rₐ")
grains(62, 1.0, "In CO: CO + O⁻ → CO₂ + e⁻\nelectrons return, rim shrinks", "low barrier → LOW resistance R_g", gas="CO molecules react with surface O⁻")
arrow(ax, (52, 22), (62, 22), "add gas", toff=(0, 2.4))
ax.text(60, -1.5, "Sensitivity S = Rₐ / R_g (reducing gas)  ·  oxidising gases (NO₂, O₃) do the opposite: R rises", ha="center", fontsize=9.6)
ax.set_ylim(0, 50)
save(fig, "02_mos_gas")

# ---------- Fig 2.14 Catalytic bead (pellistor) in bridge ----------
fig, ax = canvas(12.5, 6.2, 110, 54)
title(ax, "Catalytic bead (pellistor) methane sensor in a Wheatstone bridge",
      "methane burns on the hot ACTIVE bead → bead heats → Pt coil resistance rises → bridge unbalances", W=110, H=54)
L, Rr, top, bot, mid = 12, 52, 39, 6, 22.5
wire(ax, (L, top), (Rr, top)); wire(ax, (L, bot), (Rr, bot))
resistor(ax, (L, top), (L, mid), "Active bead\n(catalyst, ~450 °C)", loff=-9, fs=9)
resistor(ax, (L, mid), (L, bot), "Compensator bead\n(no catalyst)", loff=-9, fs=9)
resistor(ax, (Rr, top), (Rr, mid), "R1", loff=3)
resistor(ax, (Rr, mid), (Rr, bot), "R2", loff=3)
dot(ax, (L, mid)); dot(ax, (Rr, mid))
wire(ax, (L, mid), (26, mid)); wire(ax, (38, mid), (Rr, mid))
ax.add_patch(Circle((32, mid), 4, fc="white", ec="#222", lw=1.6)); ax.text(32, mid, "V", ha="center", va="center", fontsize=12)
ax.text(32, mid - 6.5, "V_out ∝ % CH₄", ha="center", fontsize=9.3, color=C["red"])
ax.text(32, top + 3, "+ supply", ha="center", fontsize=9)
ax.text(32, bot - 3, "0 V", ha="center", fontsize=9)
box(ax, 62, 30, 46, 16, "Range 0–100 % LEL (0–5 % CH₄)\nCH₄ + 2O₂ → CO₂ + 2H₂O + heat\nCompensator cancels ambient temp. & humidity", fill="green", fs=9.2)
box(ax, 62, 8, 46, 18, "Limits\n• needs O₂ (about >10–12 %)\n• poisoned by silicones, lead; H₂S inhibits it\n• above ~10 % CH₄ reading is ambiguous\n  → use NDIR for high concentrations", fill="red", fs=8.9)
ax.set_ylim(0, 54)
save(fig, "02_pellistor")

# ---------- Fig 2.15 Electrochemical gas sensor ----------
fig, ax = canvas(12, 7.4, 110, 66)
title(ax, "Electrochemical gas sensor (CO, H₂S, NO₂, SO₂, O₂)",
      "gas reacts at the working electrode → electrons flow → current ∝ concentration", W=110, H=66)
ax.add_patch(Rectangle((10, 6), 40, 40, fc=T["blue"], ec=C["blue"], lw=1.6))
ax.add_patch(Rectangle((22, 46), 16, 3, color=C["grey"])); ax.text(30, 51.5, "capillary / membrane\n(gas diffuses in)", ha="center", fontsize=8.8)
ax.add_patch(Rectangle((13, 40), 34, 2.2, color="#333")); ax.text(30, 37.8, "Working (sensing) electrode", ha="center", fontsize=8.8)
ax.add_patch(Rectangle((13, 24), 34, 2.2, color="#777")); ax.text(30, 21.8, "Reference electrode", ha="center", fontsize=8.8)
ax.add_patch(Rectangle((13, 10), 34, 2.2, color="#333")); ax.text(30, 14.6, "Counter electrode", ha="center", fontsize=8.8)
ax.text(30, 31, "electrolyte (e.g. H₂SO₄ gel)", ha="center", fontsize=8.8, style="italic")
box(ax, 60, 24, 22, 14, "potentiostat +\ntransimpedance\namplifier\nI → V", fill="aqua", fs=9)
wire(ax, (47, 41), (56, 41), (56, 34), (60, 34)); wire(ax, (47, 25), (56, 25), (56, 31), (60, 31)); wire(ax, (47, 11), (58, 11), (58, 28), (60, 28))
arrow(ax, (82, 31), (88, 31)); box(ax, 88, 26, 20, 10, "reading\nin ppm", fill="green", fs=9.4)
ax.text(66, 51, "At working electrode:  CO + H₂O → CO₂ + 2H⁺ + 2e⁻\nAt counter electrode:  ½O₂ + 2H⁺ + 2e⁻ → H₂O", fontsize=9.4, va="center")
ax.text(60, 16, "✓ low power, linear, selective\n✗ life 2–3 years, needs calibration", fontsize=9.2)
ax.set_ylim(0, 66)
save(fig, "02_electrochemical")

# ---------- Fig 2.16 NDIR ----------
fig, ax = canvas(12.5, 4.6, 110, 40)
title(ax, "NDIR (non-dispersive infrared) sensor for CO₂ and CH₄",
      "each gas absorbs its own IR colour: CO₂ at ~4.26 µm, CH₄ at ~3.3 µm (Beer–Lambert: I = I₀·e^(−εcl))", W=110, H=40)
box(ax, 4, 12, 14, 12, "IR lamp", fill="red", fs=10)
ax.add_patch(Rectangle((18, 10), 56, 16, fc=T["grey"], ec=C["grey"]))
for xx, yy in ((28, 20), (40, 15), (52, 21), (63, 14), (34, 13), (58, 18)):
    ax.add_patch(Circle((xx, yy), 1.2, color=C["blue"]))
ax.text(46, 28, "sample chamber (gas diffuses in), path length l", ha="center", fontsize=9)
for yy in (14, 18, 22):
    arrow(ax, (18, yy), (74, yy), color=C["red"], lw=1.1)
box(ax, 75, 19, 12, 8, "filter\n4.26 µm", fill="yellow", fs=8.6)
box(ax, 75, 9, 12, 8, "filter\n3.9 µm ref", fill="grey", fs=8.6)
box(ax, 90, 19, 16, 8, "detector\n(gas)", fill="blue", fs=8.8)
box(ax, 90, 9, 16, 8, "detector\n(reference)", fill="blue", fs=8.8)
arrow(ax, (87, 23), (90, 23)); arrow(ax, (87, 13), (90, 13))
note(ax, 55, 3.5, "more gas → less IR at the gas filter; ratio to the reference cancels lamp ageing · no O₂ needed, not poisoned, 0–100 %",
     ha="center", fs=9.2, color=C["ink"], style="normal")
ax.set_ylim(0, 40)
save(fig, "02_ndir")

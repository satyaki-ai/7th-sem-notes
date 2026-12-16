"""Unit 3 figures: characteristics, step response, calibration fit, CPE plots, EIS set-up, equivalent circuits,
Nyquist/Bode, humidity EIS, smart vs conventional sensor."""
from figlib import *
import numpy as np
from matplotlib.patches import Rectangle

# ---------- Fig 3.2 Accuracy vs precision (dartboards) ----------
fig, axs = plt.subplots(1, 4, figsize=(13, 3.8), dpi=110)
rng = np.random.default_rng(4)
cases = [("Accurate + precise", (0, 0), 0.12, C["green"]), ("Precise, NOT accurate", (0.55, 0.45), 0.12, C["orange"]),
         ("Accurate, NOT precise", (0, 0), 0.45, C["blue"]), ("Neither", (0.5, -0.4), 0.45, C["red"])]
for ax, (t, (mx, my), s, col) in zip(axs, cases):
    for r, fc in ((1.0, "#f3f3f3"), (0.66, "#e6e6e6"), (0.33, "#d6d6d6")):
        ax.add_patch(Circle((0, 0), r, fc=fc, ec="#aaaaaa"))
    ax.plot(0, 0, "+", color=C["ink"], ms=14, mew=2)
    pts = rng.normal([mx, my], s, (8, 2))
    ax.scatter(pts[:, 0], pts[:, 1], color=col, s=34, zorder=5, edgecolor="white")
    ax.set_xlim(-1.15, 1.15); ax.set_ylim(-1.15, 1.15); ax.set_aspect("equal"); ax.axis("off")
    ax.set_title(t, fontsize=11.5, fontweight="bold", color=C["ink"])
fig.suptitle("Accuracy = closeness to the TRUE value (centre)  ·  Precision = closeness of readings to EACH OTHER",
             fontsize=11.5, color=C["grey"], y=0.04)
fig.tight_layout(rect=(0, 0.07, 1, 1))
save(fig, "03_accuracy_precision")

# ---------- Fig 3.3 Static characteristics: sensitivity/linearity, hysteresis, offset & drift ----------
fig, axs = plt.subplots(1, 3, figsize=(13.5, 4.2), dpi=110)
x = np.linspace(0, 100, 100)
axs[0].plot(x, 124 + 0.106 * x, "--", color=C["grey"], lw=1.6, label="ideal straight line")
axs[0].plot(x, 124 + 0.106 * x + 0.9 * np.sin(np.pi * x / 100), color=C["blue"], lw=2.4, label="real sensor")
axs[0].annotate("max deviation\n→ non-linearity\n(% of full scale)", (50, 124 + 5.3 + 0.9), (5, 132), fontsize=9,
                arrowprops=dict(arrowstyle="->"))
axs[0].annotate("slope = SENSITIVITY\n= Δoutput / Δinput", (80, 124 + 8.48), (55, 126), fontsize=9,
                arrowprops=dict(arrowstyle="->"))
axs[0].legend(frameon=False, fontsize=8.8, loc="lower right")
styled_axes(axs[0], "Input (e.g. % RH)", "Output (pF)", "Sensitivity & linearity")
up = 124 + 0.106 * x; dn = up + 0.45 * np.sin(np.pi * x / 100)
axs[1].plot(x, up, color=C["blue"], lw=2.4, label="input increasing ↑")
axs[1].plot(x, dn, color=C["red"], lw=2.4, label="input decreasing ↓")
axs[1].annotate("", (50, up[50]), (50, dn[50] + 0.02), arrowprops=dict(arrowstyle="<->"))
axs[1].text(52, up[49] + 0.05, "hysteresis", fontsize=9)
axs[1].legend(frameon=False, fontsize=8.8, loc="lower right")
styled_axes(axs[1], "Input", "Output", "Hysteresis: up ≠ down")
t = np.linspace(0, 12, 100)
axs[2].plot(t, 0 * t + 50, "--", color=C["grey"], lw=1.6, label="true value")
axs[2].plot(t, 50 + 2 + 0 * t, color=C["orange"], lw=2.4, label="offset (zero error): fixed shift")
axs[2].plot(t, 50 + 0.5 * t, color=C["violet"], lw=2.4, label="drift: slow change with time")
axs[2].legend(frameon=False, fontsize=8.8, loc="upper left"); axs[2].set_ylim(46, 60)
styled_axes(axs[2], "Time (months)", "Reading", "Offset and drift")
fig.tight_layout()
save(fig, "03_static_characteristics")

# ---------- Fig 3.4 Dynamic: first-order step response + gas response/recovery ----------
fig, axs = plt.subplots(1, 2, figsize=(13, 4.3), dpi=110)
tau = 4.0
t = np.linspace(0, 25, 400)
y = 1 - np.exp(-t / tau)
axs[0].plot(t, y * 100, color=C["blue"], lw=2.6)
for k, lab, dx, dy in ((1, "63.2 % at t = τ", 0.5, -6), (2.303, "90 % at t = 2.303τ (t₉₀)", 0.6, -9), (3, "95 % at t = 3τ", 0.8, -21)):
    yy = (1 - np.exp(-k)) * 100
    axs[0].plot([k * tau, k * tau], [0, yy], ":", color=C["grey"]); axs[0].plot([0, k * tau], [yy, yy], ":", color=C["grey"])
    axs[0].scatter([k * tau], [yy], color=C["red"], zorder=5)
    axs[0].text(k * tau + dx, yy + dy, lab, fontsize=9)
axs[0].set_ylim(0, 105)
styled_axes(axs[0], "Time (s)   (τ = 4 s)", "Output (% of final value)", "First-order sensor: y = 1 − e^(−t/τ)")
tt = np.linspace(0, 120, 600)
g = np.where(tt < 20, 0, np.where(tt < 70, 1 - np.exp(-(tt - 20) / 5), (1 - np.exp(-50 / 5)) * np.exp(-(tt - 70) / 12)))
axs[1].plot(tt, g * 100, color=C["orange"], lw=2.6)
axs[1].axvspan(20, 70, color=T["yellow"], alpha=0.6); axs[1].text(45, 50, "gas ON", ha="center", fontsize=10)
axs[1].annotate("response time\n(t₉₀ after gas ON)", (31.5, 90), (0, 70), fontsize=9, arrowprops=dict(arrowstyle="->"))
axs[1].annotate("recovery time\n(back to 10 %\nafter gas OFF)", (97.6, 10), (88, 45), fontsize=9, arrowprops=dict(arrowstyle="->"))
styled_axes(axs[1], "Time (s)", "Sensor response (%)", "Gas sensor: response and recovery time")
fig.tight_layout()
save(fig, "03_dynamic_response")

# ---------- Fig 3.6 Calibration curve with least-squares fit ----------
xd = np.array([0, 20, 40, 60, 80, 100.]); yd = np.array([124.0, 126.2, 128.3, 130.6, 132.5, 134.6])
dn = np.array([124.2, 126.5, 128.7, 130.9, 132.7, 134.6])
m, c = np.polyfit(xd, yd, 1)
fig, ax = plt.subplots(figsize=(10, 4.6), dpi=110)
ax.plot(xd, m * xd + c, "--", color=C["grey"], lw=1.6, label=f"least-squares line: C = {m:.3f}·RH + {c:.2f}")
ax.plot(xd, yd, "o-", color=C["blue"], lw=2, label="readings, RH going UP")
ax.plot(xd, dn, "s-", color=C["red"], lw=2, label="readings, RH coming DOWN")
ax.legend(frameon=False, fontsize=9.5)
styled_axes(ax, "Reference humidity (% RH)", "Sensor capacitance (pF)",
            "Calibration: sensitivity = 0.106 pF/%RH · max non-linearity 1.6 % FS · hysteresis 3.8 % FS")
fig.tight_layout()
save(fig, "03_calibration")

# ---------- Fig 3.7 CPE: phase and |Z| vs frequency ----------
f = np.logspace(0, 6, 300); w = 2 * np.pi * f
fig, axs = plt.subplots(1, 2, figsize=(13, 4.4), dpi=110)
for n_, col, lab in ((0, C["grey"], "n = 0  → pure resistor (0°)"), (0.5, C["green"], "n = 0.5 → Warburg (−45°)"),
                     (0.8, C["orange"], "n = 0.8 → typical CPE (−72°)"), (1, C["blue"], "n = 1  → ideal capacitor (−90°)")):
    Z = 1 / (1e-6 * (1j * w) ** n_)
    axs[0].semilogx(f, np.degrees(np.angle(Z)), color=col, lw=2.4, label=lab)
    axs[1].loglog(f, np.abs(Z), color=col, lw=2.4, label=lab)
axs[0].set_ylim(-95, 5); axs[0].legend(frameon=False, fontsize=9, loc="center right")
styled_axes(axs[0], "Frequency (Hz)", "Phase angle (degrees)", "CPE phase = −n·90°: FLAT at every frequency")
axs[1].legend(frameon=False, fontsize=9, loc="lower left")
styled_axes(axs[1], "Frequency (Hz)", "|Z| (Ω)", "|Z| = 1/(Q·ωⁿ): slope −n on a log-log plot")
fig.tight_layout()
save(fig, "03_cpe_phase")

# ---------- Fig 3.8 Nyquist: R || CPE, depressed semicircles ----------
fig, ax = plt.subplots(figsize=(10, 4.9), dpi=110)
w = 2 * np.pi * np.logspace(-2, 7, 2000)
R = 1000; Q = 1e-6
for n_, col in ((1, C["blue"]), (0.9, C["green"]), (0.8, C["orange"]), (0.7, C["red"])):
    Z = 1 / (1 / R + Q * (1j * w) ** n_)
    ax.plot(Z.real, -Z.imag, color=col, lw=2.4, label=f"n = {n_}" + ("  (ideal R ‖ C: full semicircle)" if n_ == 1 else ""))
ax.set_aspect("equal"); ax.set_xlim(-30, 1080); ax.set_ylim(0, 720)
ax.annotate("centre drops BELOW the axis\nas n falls → 'depressed' semicircle", (500, 330), (30, 640), fontsize=9.5,
            arrowprops=dict(arrowstyle="->"))
ax.annotate("high f", (20, 30), (60, 120), fontsize=9.5, arrowprops=dict(arrowstyle="->"))
ax.annotate("low f → R", (995, 20), (860, 120), fontsize=9.5, arrowprops=dict(arrowstyle="->"))
ax.legend(frameon=False, fontsize=9.5, loc="lower center", bbox_to_anchor=(0.47, 0.06))
styled_axes(ax, "Z′ (real part, Ω)", "−Z″ (minus imaginary part, Ω)", "Nyquist plot of R (1 kΩ) in parallel with a CPE (Q = 1 µF·sⁿ⁻¹)")
fig.tight_layout()
save(fig, "03_cpe_nyquist")

# ---------- Fig 3.9 CPE sensing applications ----------
card_grid("03_cpe_apps", "Constant phase impedance (CPE) sensors: where they are used",
          "the sensor's PHASE ANGLE (or Q and n) becomes the reading · one cheap electrode pair, many liquids", [
              ("Humidity", "γ-Al₂O₃ (alumina) film on\ninterdigitated electrodes;\nphase ≈ −90° when dry, phase\nmagnitude falls as RH rises", "phase angle = output", "aqua"),
              ("Water quality", "dissolved ions change\nconductivity → Q and n change;\ndetects salts, hardness,\nsome contaminants", "phase / |Z| at fixed f", "blue"),
              ("Milk quality", "fat, added water, urea,\ndetergent, spoilage (lactic acid ↑\n→ conductivity ↑) change\nthe CPE parameters", "cheap adulteration test", "yellow"),
          ], ncol=3, w=13, h=7.4)

# ---------- Fig 3.10 Impedance spectroscopy set-up ----------
fig, ax = canvas(13.5, 5.2, 120, 44)
title(ax, "Impedance spectroscopy: measure Z at many frequencies, then fit a model",
      "small AC signal (≈ 5–10 mV) swept from mHz–Hz up to MHz", W=120, H=44)
blocks = [("Signal\ngenerator\nv(t) = V₀ sin ωt\nsweep f", "orange"), ("SENSOR\n(electrodes +\nsensing film)", "green"),
          ("Measure V and I\n(potentiostat /\nimpedance analyser /\nLCR meter)", "aqua"),
          ("Compute\nZ(ω) = V/I\n|Z| and phase θ\nat each f", "blue"), ("Plot Nyquist\n+ Bode;\nfit equivalent\ncircuit (CNLS)", "violet")]
x = 2
for i, (t, col) in enumerate(blocks):
    box(ax, x, 8, 20.5, 24, t, fill=col, fs=9.4)
    if i < len(blocks) - 1:
        arrow(ax, (x + 20.5, 20), (x + 23.5, 20))
    x += 23.5
note(ax, 60, 3, "Z(ω) = Z′ + jZ″ = |Z|·e^(jθ)   ·   each physical process has its own time constant, so it shows up at its own frequency",
     ha="center", fs=9.5, color=C["ink"], style="normal")
ax.set_ylim(0, 44)
save(fig, "03_eis_setup")

# ---------- Fig 3.13 Four equivalent circuits ----------
fig, ax = canvas(13.5, 8.2, 120, 74)
title(ax, "Common equivalent circuits of sensors", "learn to draw all four; (b) is the 'Randles circuit'", W=120, H=74)
# (a) Rs + R||C
y0 = 52
ax.text(2, y0 + 11, "(a) Simple film / electrolyte: Rs + (R ‖ C)", fontsize=10.5, fontweight="bold")
resistor(ax, (4, y0), (18, y0), "Rs")
dot(ax, (18, y0)); wire(ax, (18, y0), (18, y0 + 5)); wire(ax, (18, y0), (18, y0 - 5))
resistor(ax, (18, y0 + 5), (40, y0 + 5), "R (film)")
capacitor(ax, (18, y0 - 5), (40, y0 - 5), "C", loff=-3)
wire(ax, (40, y0 + 5), (40, y0 - 5)); dot(ax, (40, y0)); wire(ax, (40, y0), (48, y0))
ax.text(26, y0 - 13, "Rs = leads/solution · R = film or\nbulk resistance · C = film capacitance", ha="center", fontsize=8.8, color=C["grey"])
# (b) Randles
x0 = 64
ax.text(x0 - 2, y0 + 11, "(b) Randles: electrode–electrolyte interface", fontsize=10.5, fontweight="bold")
resistor(ax, (x0, y0), (x0 + 12, y0), "Rs")
dot(ax, (x0 + 12, y0)); wire(ax, (x0 + 12, y0), (x0 + 12, y0 + 5)); wire(ax, (x0 + 12, y0), (x0 + 12, y0 - 5))
capacitor(ax, (x0 + 12, y0 + 5), (x0 + 46, y0 + 5), "Cdl (double layer)")
resistor(ax, (x0 + 12, y0 - 5), (x0 + 28, y0 - 5), "Rct", loff=-2.5)
ax.add_patch(Rectangle((x0 + 31, y0 - 7), 10, 4, fc="white", ec="#222", lw=1.6)); ax.text(x0 + 36, y0 - 5, "W", ha="center", va="center")
wire(ax, (x0 + 28, y0 - 5), (x0 + 31, y0 - 5)); wire(ax, (x0 + 41, y0 - 5), (x0 + 46, y0 - 5))
wire(ax, (x0 + 46, y0 + 5), (x0 + 46, y0 - 5)); dot(ax, (x0 + 46, y0)); wire(ax, (x0 + 46, y0), (x0 + 52, y0))
ax.text(x0 + 26, y0 - 13, "Rct = charge transfer · W = Warburg\n(diffusion) · Cdl = double-layer capacitance", ha="center", fontsize=8.8, color=C["grey"])
# (c) Rs + R||CPE
y1 = 18
ax.text(2, y1 + 11, "(c) Real (rough, porous) sensor: C → CPE", fontsize=10.5, fontweight="bold")
resistor(ax, (4, y1), (18, y1), "Rs")
dot(ax, (18, y1)); wire(ax, (18, y1), (18, y1 + 5)); wire(ax, (18, y1), (18, y1 - 5))
resistor(ax, (18, y1 + 5), (40, y1 + 5), "R")
cpe(ax, (18, y1 - 5), (40, y1 - 5), "CPE (Q, n)", loff=-3)
wire(ax, (40, y1 + 5), (40, y1 - 5)); dot(ax, (40, y1)); wire(ax, (40, y1), (48, y1))
ax.text(26, y1 - 13, "Z_CPE = 1 / [Q (jω)ⁿ], 0 ≤ n ≤ 1\n→ depressed semicircle (Fig 3.8)", ha="center", fontsize=8.8, color=C["grey"])
# (d) BVD
ax.text(x0 - 2, y1 + 11, "(d) Butterworth–Van Dyke: SAW / QCM / piezo", fontsize=10.5, fontweight="bold")
wire(ax, (x0, y1), (x0 + 6, y1)); dot(ax, (x0 + 6, y1))
wire(ax, (x0 + 6, y1), (x0 + 6, y1 + 5)); wire(ax, (x0 + 6, y1), (x0 + 6, y1 - 5))
resistor(ax, (x0 + 6, y1 + 5), (x0 + 20, y1 + 5), "R₁")
inductor(ax, (x0 + 20, y1 + 5), (x0 + 34, y1 + 5), "L₁")
capacitor(ax, (x0 + 34, y1 + 5), (x0 + 46, y1 + 5), "C₁")
capacitor(ax, (x0 + 6, y1 - 5), (x0 + 46, y1 - 5), "C₀ (static, electrodes)", loff=-3)
wire(ax, (x0 + 46, y1 + 5), (x0 + 46, y1 - 5)); dot(ax, (x0 + 46, y1)); wire(ax, (x0 + 46, y1), (x0 + 52, y1))
ax.text(x0 + 26, y1 - 13, "motional arm R₁L₁C₁ = the vibrating crystal\nmass on surface ↑ → L₁ ↑ → resonance f ↓", ha="center", fontsize=8.8, color=C["grey"])
ax.set_ylim(0, 74)
save(fig, "03_equivalent_circuits")

# ---------- Fig 3.11 Nyquist + Bode of Rs + R||C with numbers ----------
Rs, R, Cc = 100, 1000, 1e-6
f = np.logspace(-1, 6, 800); w = 2 * np.pi * f
Z = Rs + 1 / (1 / R + 1j * w * Cc)
fig, axs = plt.subplots(1, 2, figsize=(13.5, 4.7), dpi=110, gridspec_kw=dict(width_ratios=[1.25, 1]))
ax = axs[0]
ax.plot(Z.real, -Z.imag, color=C["blue"], lw=2.6)
fp = 1 / (2 * np.pi * R * Cc); Zp = Rs + 1 / (1 / R + 1j * 2 * np.pi * fp * Cc)
ax.scatter([Zp.real], [-Zp.imag], color=C["red"], zorder=5)
ax.annotate(f"top: f = 1/(2πRC) = {fp:.0f} Hz\n−Z″ = R/2 = 500 Ω", (Zp.real, -Zp.imag), (640, 560), fontsize=9.5,
            arrowprops=dict(arrowstyle="->"))
ax.annotate("high f: Z → Rs = 100 Ω", (100, 0), (60, 180), fontsize=9.5, arrowprops=dict(arrowstyle="->"))
ax.annotate("low f: Z → Rs + R = 1100 Ω", (1100, 0), (780, 160), fontsize=9.5, arrowprops=dict(arrowstyle="->"))
ax.annotate("", (100, -25), (1100, -25), arrowprops=dict(arrowstyle="<->", color=C["green"]))
ax.text(600, -60, "diameter = R", ha="center", fontsize=9.5, color=C["green"])
ax.set_aspect("equal"); ax.set_xlim(0, 1250); ax.set_ylim(-90, 700)
styled_axes(ax, "Z′ (Ω)", "−Z″ (Ω)", "Nyquist: Rs = 100 Ω, R = 1 kΩ, C = 1 µF")
ax = axs[1]
ax.semilogx(f, np.abs(Z), color=C["blue"], lw=2.4, label="|Z| (Ω)")
ax.set_ylim(0, 1250)
ax2 = ax.twinx(); ax2.semilogx(f, np.degrees(np.angle(Z)), color=C["orange"], lw=2.4, label="phase (°)")
ax2.set_ylim(-60, 5); ax2.tick_params(colors=C["grey"])
ax.axvline(fp, color=C["grey"], ls=":")
styled_axes(ax, "Frequency (Hz)", "|Z| (Ω)", "Bode: plateaus = resistors, slope = capacitor")
ax2.set_ylabel("Phase (°)", color=C["orange"])
h1, l1 = ax.get_legend_handles_labels(); h2, l2 = ax2.get_legend_handles_labels()
ax.legend(h1 + h2, l1 + l2, frameon=False, loc="lower left", fontsize=9.5)
fig.tight_layout()
save(fig, "03_nyquist_bode")

# ---------- Fig 3.12 Humidity sensor EIS (illustrative) ----------
fig, ax = plt.subplots(figsize=(10, 4.6), dpi=110)
w = 2 * np.pi * np.logspace(-1, 6, 1500)
for rh, Rf, col in ((33, 4.0e6, C["blue"]), (53, 1.2e6, C["green"]), (75, 3.0e5, C["orange"]), (90, 8e4, C["red"])):
    Zf = 1 / (1 / Rf + 2e-10 * (1j * w) ** 0.85)
    Ze = 1 / (2e-6 * (1j * w) ** 0.5) if rh >= 75 else 0
    Z = Zf + Ze
    ax.plot(Z.real / 1e6, -Z.imag / 1e6, color=col, lw=2.3, label=f"{rh} % RH")
ax.set_xlim(0, 4.4); ax.set_ylim(0, 2.6); ax.set_aspect("equal")
ax.annotate("at high RH a straight 'tail' appears:\nions reach the electrodes (Warburg)", (0.22, 0.32), (1.4, 1.9), fontsize=9.5,
            arrowprops=dict(arrowstyle="->"))
ax.legend(frameon=False, fontsize=9.5, loc="upper right")
styled_axes(ax, "Z′ (MΩ)", "−Z″ (MΩ)", "Illustrative: humidity sensor Nyquist plots (semicircle shrinks as RH rises)")
fig.tight_layout()
save(fig, "03_humidity_eis")

# ---------- Fig 3.15 Conventional vs smart sensor ----------
fig, ax = canvas(13.5, 6.4, 120, 54)
title(ax, "Conventional sensor vs smart sensor", "a smart sensor carries its own 'brain', memory and voice", W=120, H=54)
ax.text(2, 41, "CONVENTIONAL", fontsize=11, fontweight="bold", color=C["grey"])
box(ax, 2, 28, 22, 10, "sensing\nelement", fill="green", fs=9.5)
arrow(ax, (24, 33), (34, 33), "raw analog\nsignal (mV)", toff=(0, 3.4))
box(ax, 34, 28, 38, 10, "long analog cable → noise, loss", fill="grey", fs=9.3)
arrow(ax, (72, 33), (80, 33))
box(ax, 80, 28, 38, 10, "central PLC / computer does ALL\nconditioning, calibration, processing", fill="grey", fs=9.1)
ax.text(2, 21, "SMART", fontsize=11, fontweight="bold", color=C["green"])
parts = [("sensing\nelement", "green"), ("amplify\n+ filter", "aqua"), ("ADC", "aqua"), ("MCU / DSP\ncalibrate, compensate,\nself-test, decide", "blue"),
         ("memory\nTEDS", "yellow"), ("digital / wireless\ninterface\nI²C, BLE, LoRa", "violet")]
x = 2; ws = [13, 13, 9, 26, 13, 20]
for (t, col), wd in zip(parts, ws):
    box(ax, x, 6, wd, 12, t, fill=col, fs=8.9)
    if x + wd < 100:
        arrow(ax, (x + wd, 12), (x + wd + 3, 12), lw=1.4)
    x += wd + 3
ax.add_patch(Rectangle((1, 4.5), 113, 15, fill=False, ec=C["green"], lw=2, ls="--"))
ax.text(60, 1.5, "all on one chip or one package  →  digital, accurate, self-checking, network-ready output", ha="center", fontsize=9.6, color=C["green"])
ax.set_ylim(0, 54)
save(fig, "03_smart_vs_conventional")

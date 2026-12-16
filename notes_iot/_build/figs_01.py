"""Unit 1 figures: monitoring system, parameter families, AQI scale, adverse effects, coal-mine gases + system."""
from figlib import *
import numpy as np

# ---------- Fig 1.3 IoT environmental monitoring system (block chain) ----------
fig, ax = canvas(13.5, 6.4, 110, 52)
title(ax, "IoT environmental monitoring system: from air to action",
      "every IoT monitoring answer can be drawn as this chain", W=110, H=52)
steps = [("SENSE", "sensors\ntemperature, RH,\ngas, PM2.5, pH,\nnoise, light", "green"),
         ("CONDITION", "signal\nconditioning\namplify, filter,\nADC", "aqua"),
         ("PROCESS", "micro-\ncontroller\ncalibrate,\naverage, check", "blue"),
         ("SEND", "communication\nWi-Fi, LoRa,\nZigBee, GSM,\nNB-IoT", "violet"),
         ("STORE &\nANALYSE", "cloud / server\ndatabase,\ndashboards,\nAI prediction", "yellow"),
         ("ACT", "alerts & control\nSMS alarm, fan ON,\nshut valve,\npublic AQI board", "red")]
x = 2
for i, (h, b, col) in enumerate(steps):
    box(ax, x, 12, 15.5, 26, "", fill=col)
    ax.text(x + 7.75, 34.2, h, ha="center", va="center", fontsize=10.5, fontweight="bold")
    ax.text(x + 7.75, 22, b, ha="center", va="center", fontsize=9.2)
    if i < len(steps) - 1:
        arrow(ax, (x + 15.5, 25), (x + 18, 25))
    x += 18
arrow(ax, (100, 11.5), (10, 11.5), color=C["red"], rad=-0.12, ls="--")
note(ax, 55, 3.2, "feedback loop: the action changes the environment, the sensors measure it again", ha="center",
     fs=9.8, color=C["red"])
ax.set_ylim(0, 52)
save(fig, "01_monitoring_system")

# ---------- Fig 1.2 Families of environmental parameters ----------
card_grid("01_parameters", "What do we measure? Environmental parameters",
          "group them in 4 families: Air, Water, Soil, Physical  (mnemonic: 'AWSP' = 'A Wise Student Prepares')", [
              ("AIR (chemical)", "PM2.5, PM10, CO, CO₂,\nNO₂, SO₂, O₃, NH₃, VOCs,\nH₂S, CH₄, lead", "city AQI stations, coal mines", "red"),
              ("WATER", "pH, dissolved oxygen (DO),\nBOD, COD, turbidity,\nTDS / conductivity, nitrate", "rivers, tanks, fish farms, milk", "blue"),
              ("SOIL", "moisture, pH, temperature,\nN-P-K nutrients,\nsalinity (EC)", "smart irrigation, farms", "green"),
              ("PHYSICAL", "temperature, relative humidity,\npressure, light / UV, noise (dB),\nwind, rain, radiation", "weather stations, smart homes", "yellow"),
          ], ncol=2, w=12, h=6.4)

# ---------- Fig 1.5 Indian AQI scale ----------
fig, ax = plt.subplots(figsize=(12, 3.6), dpi=110)
cats = [(0, 50, "Good", "#009966", "minimal impact"),
        (51, 100, "Satisfactory", "#8dc63f", "minor breathing\ndiscomfort (sensitive)"),
        (101, 200, "Moderate", "#f2c21a", "discomfort for asthma,\nheart, lung patients"),
        (201, 300, "Poor", "#f47230", "discomfort to most\non long exposure"),
        (301, 400, "Very poor", "#e0262b", "respiratory illness\non long exposure"),
        (401, 500, "Severe", "#7e0023", "affects healthy people,\nserious for the sick")]
for lo, hi, name, col, eff in cats:
    ax.barh(0, hi - lo + 1, left=lo, color=col, height=0.55, edgecolor="white", lw=2)
    ax.text((lo + hi) / 2, 0.02, f"{name}\n{lo}–{hi}", ha="center", va="center", fontsize=9.6,
            color="white" if name in ("Very poor", "Severe", "Good") else C["ink"], fontweight="bold")
    ax.text((lo + hi) / 2, -0.58, eff, ha="center", va="center", fontsize=8.6, color=C["grey"])
ax.set_xlim(0, 501); ax.set_ylim(-0.95, 0.55); ax.axis("off")
ax.set_title("India's National Air Quality Index (CPCB, 2014): 6 colour bands, 8 pollutants",
             fontsize=12, fontweight="bold", loc="left", color=C["ink"])
ax.text(0, 0.45, "AQI = worst sub-index among PM10, PM2.5, NO₂, SO₂, CO, O₃, NH₃, Pb", fontsize=9.5, color=C["grey"])
fig.tight_layout()
save(fig, "01_aqi_scale")

# ---------- Fig 1.6 Effects of adverse parameters on living beings ----------
card_grid("01_effects", "Effects of adverse environmental parameters on living beings",
          "humans · animals · plants: every bad reading means a real harm", [
              ("Heat / cold", "heat stroke (body > 40 °C),\ndehydration; cold → hypothermia\n(body < 35 °C), frostbite", "livestock milk yield drops", "orange"),
              ("Humidity", "high RH: sweat can't evaporate,\nmould, asthma; low RH: dry skin,\nirritated airways, static", "fungal crop disease", "aqua"),
              ("Particulate matter", "PM2.5 goes deep into lungs\nand blood: asthma, heart attack,\nlung cancer, low birth weight", "leaves coated, less photosynthesis", "grey"),
              ("Toxic gases", "CO grabs haemoglobin (~200×\nstronger than O₂); H₂S, NO₂, SO₂\nirritate lungs, can kill", "SO₂/NO₂ → acid rain", "red"),
              ("Low O₂ / high CO₂", "O₂ < 19.5 %: deficient air;\n< 16 %: confusion; high CO₂:\nheadache, drowsiness, suffocation", "fish die when water DO is low", "violet"),
              ("Noise", "hearing loss (long exposure\n> 85 dB), stress, high BP,\nsleep loss", "birds & animals leave habitat", "yellow"),
              ("Bad water", "wrong pH, heavy metals (As, Pb),\nnitrate, germs: diarrhoea,\ncholera, arsenic poisoning", "fish kill, algal bloom", "blue"),
              ("UV / radiation", "sunburn, skin cancer,\ncataract; ionising radiation:\nDNA damage", "crop yield loss", "magenta"),
              ("Soil problems", "too dry / salty / acidic soil:\nlow yield → food shortage;\npesticide residue in food", "plants wilt, die", "green"),
          ], ncol=3, w=13.5, h=7.2)

# ---------- Fig 1.7 Coal-mine gases ("damps") ----------
card_grid("01_coalmine_gases", "Toxic and dangerous gases in coal mines (the 'damps')",
          "'damp' comes from the German 'Dampf' = vapour · mnemonic: 'My Cat Can Hear Nine Small Hens' = CH₄, CO, CO₂, H₂S, NOₓ, SO₂, H₂", [
              ("CH₄ methane = FIREDAMP", "from coal seams · lighter than air\n(collects near roof) · EXPLOSIVE\nat 5–15 % in air", "main cause of mine explosions", "red"),
              ("CO = WHITEDAMP", "incomplete burning, coal\nself-heating, fires, blasting;\ncolourless, odourless, poisonous", "main poison after fires", "orange"),
              ("CO₂ (+ N₂) = BLACKDAMP", "'chokedamp': heavier than air,\npools in low places;\nO₂-deficient → suffocation", "", "grey"),
              ("H₂S = STINKDAMP", "rotten-egg smell; from rotting\ntimber, pyrite + water; toxic,\nkills the sense of smell", "", "yellow"),
              ("NO, NO₂ (NOₓ)", "from blasting explosives and\ndiesel machines; lung damage", "", "magenta"),
              ("SO₂", "from burning sulphur-rich coal\nand pyrite (mine fires);\nchoking, eye & lung irritation", "", "violet"),
              ("H₂ hydrogen", "battery charging, water on\nhot coal in fires;\nexplosive (4–75 %)", "", "aqua"),
              ("AFTERDAMP", "mixture left after an explosion:\nCO + CO₂ + N₂, little O₂", "historically killed more miners than the blast itself", "red"),
              ("O₂ deficiency", "normal air 20.9 % O₂;\nother gases push O₂ out", "measured with every gas", "blue"),
          ], ncol=3, w=13.5, h=7.4)

# ---------- Fig 1.8 Coal-mine gas monitoring system ----------
fig, ax = canvas(13.5, 7.6, 110, 62)
title(ax, "IoT gas monitoring system in an underground coal mine",
      "sensors underground → network → surface control room → alarm / power trip / ventilation", W=110, H=62)
# ground line
ax.fill_between([0, 110], 34, 36, color="#d9c6a5", zorder=0)
ax.text(1, 37, "SURFACE", fontsize=10, fontweight="bold", color=C["grey"])
ax.text(1, 31.6, "UNDERGROUND", fontsize=10, fontweight="bold", color=C["grey"])
# underground sensor nodes
nodes = [(3, "Working face\nCH₄ (catalytic\n+ NDIR), CO, O₂"), (25, "Return airway\nCH₄, CO, CO₂,\nair velocity"),
         (47, "Belt conveyor\nCO, smoke\n(early fire)"), (69, "Miner's cap-lamp\n/ portable multi-gas\n(CH₄, CO, H₂S, O₂)")]
for x, t in nodes:
    box(ax, x, 6, 19, 13, t, fill="green", fs=8.8)
    arrow(ax, (x + 9.5, 19), (x + 9.5, 24.5))
box(ax, 3, 24.5, 85, 6, "Underground network: cable / PLC outstations / leaky feeder / wireless mesh (ZigBee, LoRa)", fill="violet", fs=9.3)
box(ax, 91, 6, 17, 24.5, "ACTION\nunderground\n\n• siren +\nflashing light\n• auto power\ncut-off\n(methane trip)\n• evacuate", fill="red", fs=8.8)
arrow(ax, (88, 27.5), (91, 22))
arrow(ax, (45, 30.5), (45, 40))
box(ax, 26, 40, 40, 13, "Surface control room (SCADA)\nlive dashboard · trend graphs · alarm limits ·\ndata logging · tube-bundle gas analyser", fill="blue", fs=9.3)
box(ax, 72, 40, 34, 13, "Decisions\nboost ventilation fans · send rescue team ·\ncloud records for DGMS / management", fill="yellow", fs=9)
arrow(ax, (66, 46.5), (72, 46.5))
arrow(ax, (95, 40), (100, 30.6), color=C["red"])
ax.set_ylim(2, 62)
save(fig, "01_coalmine_system")

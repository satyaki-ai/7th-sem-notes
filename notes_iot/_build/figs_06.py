"""Unit 6 figures: evolution of sensors, smartphone sensors, daily-life map, healthcare, smart farm,
edge-fog-cloud, AI roles, AI pipeline, drift compensation, consumer-electronics future."""
from figlib import *
import numpy as np
from matplotlib.patches import FancyBboxPatch, Circle

# ---------- Fig 6.2 Evolution of sensors (4 generations staircase) ----------
fig, ax = canvas(14, 6.4, 124, 58)
title(ax, "Evolving sensors: from a plain sensor to an intelligent sensor",
      "each generation moves more 'brain' closer to the sensing element", W=124, H=58)
gens = [("1  Conventional sensor", "sensing element only;\nanalog output; separate\namplifier, ADC, computer", "thermistor, strain gauge\n(1950s →)", "grey"),
        ("2  Smart sensor", "+ signal conditioning, ADC,\nmicrocontroller, self-test,\ndigital output, TEDS", "IEEE 1451, digital\nhumidity sensor (1990s →)", "blue"),
        ("3  Networked / wireless\nsmart sensor", "+ radio, protocol stack,\npower management,\nmesh / star networks", "WSN nodes, BLE / LoRa\nsensors (2000s →)", "green"),
        ("4  Intelligent (AI) sensor", "+ on-chip ML, sensor fusion,\nself-calibration, decides\nlocally (edge AI)", "LSM6DSOX MLC, Sony\nIMX500 (2019 →)", "orange")]
for i, (h, b, ex, col) in enumerate(gens):
    x, y = 3 + i * 30, 6 + i * 8
    box(ax, x, y, 27, 22, "", fill=col)
    ax.text(x + 13.5, y + 18.2, h, ha="center", va="center", fontsize=9.8, fontweight="bold")
    ax.text(x + 13.5, y + 10.2, b, ha="center", va="center", fontsize=8.5)
    ax.text(x + 13.5, y + 3.2, ex, ha="center", va="center", fontsize=7.9, style="italic", color=C["grey"])
    if i < 3:
        arrow(ax, (x + 27, y + 11), (x + 30, y + 19), lw=1.6)
ax.text(8, 44, "more intelligence, less data sent,\nlower power per decision →", fontsize=9.4, color=C["red"])
ax.set_ylim(0, 58)
save(fig, "06_evolution")

# ---------- Fig 6.3 Smartphone: a bag of sensors ----------
fig, ax = canvas(12, 7.4, 100, 62)
title(ax, "A smartphone is a pocket full of smart sensors", "about 10–15 sensors, most of them silicon MEMS or CMOS", W=100, H=62)
ax.add_patch(FancyBboxPatch((40, 4), 20, 46, boxstyle="round,pad=0,rounding_size=3", fc="#f4f4f4", ec="#333", lw=2))
ax.add_patch(FancyBboxPatch((42, 9), 16, 36, boxstyle="round,pad=0,rounding_size=1", fc=T["blue"], ec=C["blue"], lw=1))
ax.add_patch(Circle((50, 47.5), 0.9, color="#333"))
ax.text(50, 27, "touch\nscreen\n(capacitive)", ha="center", va="center", fontsize=8.5)
left = [("Accelerometer (MEMS)", "screen rotation, step count, fall detection", 44),
        ("Gyroscope (MEMS)", "gaming, image stabilisation, AR", 36.5),
        ("Magnetometer (Hall/AMR)", "compass, maps", 29),
        ("Barometer (piezoresistive)", "floor level, weather, GPS assist", 21.5),
        ("Microphone (MEMS)", "voice assistant, noise cancelling", 14),
        ("GNSS receiver", "location (GPS / NavIC)", 6.5)]
right = [("Proximity (IR)", "screen off near the ear", 44),
         ("Ambient light (photodiode)", "auto brightness", 36.5),
         ("Camera (CMOS image sensor)", "photos, face unlock, scanning", 29),
         ("Fingerprint (capacitive/optical)", "secure unlock, payments", 21.5),
         ("Face ID / ToF depth (IR)", "3-D face unlock, portrait mode", 14),
         ("Temperature, Hall (cover)", "battery safety, flip cover", 6.5)]
for t, d, y in left:
    ax.text(37, y + 1.2, t, ha="right", fontsize=9.2, fontweight="bold"); ax.text(37, y - 1.6, d, ha="right", fontsize=8, color=C["grey"])
    ax.plot([37.6, 40], [y, y], color=C["grey"], lw=1)
for t, d, y in right:
    ax.text(63, y + 1.2, t, ha="left", fontsize=9.2, fontweight="bold"); ax.text(63, y - 1.6, d, ha="left", fontsize=8, color=C["grey"])
    ax.plot([60, 62.4], [y, y], color=C["grey"], lw=1)
ax.set_ylim(0, 62)
save(fig, "06_smartphone")

# ---------- Fig 6.4 Smart sensors in day-to-day life ----------
card_grid("06_daily_life", "Smart sensors in day-to-day life", "one morning-to-night day, nine places", [
    ("Smart home", "motion (PIR), door, smoke & CO\nalarms, smart thermostat,\nvoice assistant mic", "Alexa, Google Home", "blue"),
    ("Phone & wearables", "step count, heart rate (PPG),\nSpO₂, sleep, ECG, fall\ndetection", "smartwatch, fitness band", "green"),
    ("Car", "airbag accelerometer, TPMS,\nparking ultrasonic, rain/light,\ndriver drowsiness camera", "ADAS, ABS", "orange"),
    ("Kitchen & appliances", "load sensor in washing machine,\nturbidity, fridge temperature,\ninduction-cooktop temperature", "", "yellow"),
    ("Health", "CGM glucose patch, digital\nthermometer, BP monitor,\nsmart pill dispenser", "remote monitoring", "red"),
    ("Smart city", "smart streetlights, parking,\nAQI stations, traffic cameras,\nsmart water/electric meters", "", "aqua"),
    ("Farming", "soil moisture, weather, leaf\nwetness, drone cameras", "drip automation", "green"),
    ("Shopping & payments", "RFID/NFC tags, barcode\ncameras, people counters,\ncontactless payment", "UPI QR, FASTag", "violet"),
    ("Safety & energy", "smoke, gas leak (LPG), smart\nplug energy metering,\nsolar inverter sensing", "", "magenta"),
], ncol=3, w=13.5, h=7.6)

# ---------- Fig 6.5 Healthcare applications ----------
card_grid("06_healthcare", "Emerging smart-sensor applications in healthcare",
          "move from 'hospital, once in a while' to 'home, all the time' (B-6, part 1)", [
              ("Wearable vital-sign monitors", "PPG heart rate, SpO₂, skin\ntemperature, ECG on a watch;\nirregular-rhythm alerts", "smartwatch ECG", "red"),
              ("Continuous glucose monitoring", "tiny electrochemical needle\nsensor reads glucose every\nfew minutes, sends to phone", "CGM patches", "orange"),
              ("Remote patient monitoring", "BP, weight, SpO₂ at home →\ncloud → doctor dashboard;\nfewer hospital visits", "telemedicine", "blue"),
              ("Fall detection & elderly care", "accelerometer + gyroscope +\nAI detect falls and call\nfamily or ambulance", "", "violet"),
              ("Smart patches & e-skin", "flexible, stretchable patches\nfor sweat, hydration,\nwound healing", "", "magenta"),
              ("Ingestible & implantable", "camera pills, smart pills that\nconfirm medicine was taken,\nimplanted pressure sensors", "", "aqua"),
              ("Breath analysis (e-nose)", "gas-sensor arrays + AI sniff\nbreath markers of disease", "research stage", "yellow"),
              ("Smart hospital", "smart beds, infusion-pump\nsensors, asset tags, ICU\nalarms with AI triage", "", "green"),
              ("Epidemic screening", "IR thermal cameras, contact-\nless thermometers, wearable\ncontact tracing", "COVID-19", "grey"),
          ], ncol=3, w=13.5, h=7.6)

# ---------- Fig 6.6 Smart farm system ----------
fig, ax = canvas(14, 6.2, 124, 56)
title(ax, "Smart-sensor based precision agriculture (smart farm)",
      "sense the field → send over long-range radio → decide in the cloud/edge → act automatically", W=124, H=56)
field = [("Soil moisture\n(capacitive)", "green"), ("Soil NPK, pH,\nEC", "yellow"), ("Air T & RH,\nrain, wind", "blue"),
         ("Leaf wetness\n(disease risk)", "aqua"), ("Water level\n(ultrasonic)", "violet"), ("Livestock collar\n(GPS + temp)", "orange")]
for i, (t, col) in enumerate(field):
    box(ax, 2, 40 - i * 7, 22, 6, t, fill=col, fs=8.4)
    arrow(ax, (24, 43 - i * 7), (33, 24), lw=1)
box(ax, 33, 18, 20, 12, "Gateway\n(LoRaWAN /\nNB-IoT / Wi-Fi)", fill="grey", fs=9)
arrow(ax, (53, 24), (60, 24), lw=1.6)
box(ax, 60, 16, 24, 16, "Cloud / edge\nanalytics + AI\n(weather forecast,\ncrop models)", fill="blue", fs=9)
arrow(ax, (84, 28), (92, 38), lw=1.4); arrow(ax, (84, 24), (92, 24), lw=1.4); arrow(ax, (84, 20), (92, 10), lw=1.4)
box(ax, 92, 33, 30, 10, "Actuate: drip valve / pump\nON only where soil is dry", fill="green", fs=8.8)
box(ax, 92, 19, 30, 10, "Farmer's app: alerts\n(pest risk, frost, theft)", fill="yellow", fs=8.8)
box(ax, 92, 5, 30, 10, "Drones / satellites: NDVI\ncrop-health maps", fill="orange", fs=8.8)
ax.text(62, 7, "results: 30–50% water saved*,\nless fertiliser, higher yield", ha="center", fontsize=8.8, color=C["red"])
ax.text(62, 1.8, "*typical figure quoted for drip + soil-moisture control; varies by crop and site", ha="center", fontsize=7.4, color=C["grey"])
ax.set_ylim(0, 56)
save(fig, "06_smart_farm")

# ---------- Fig 6.7 Edge - fog - cloud architecture ----------
fig, ax = canvas(13, 6.6, 116, 60)
title(ax, "Evolving sensor architecture: edge → fog → cloud",
      "process data where it makes most sense: fast decisions near the sensor, heavy learning in the cloud", W=116, H=60)
layers = [("CLOUD", "data centres: big storage, training AI models,\nlong-term analytics, dashboards", "latency: 100 ms – s · power: huge", "violet", 40),
          ("FOG (gateway / local server)", "aggregates many sensors, filters, local\nrules, protocol translation, short-term storage", "latency: 10–100 ms", "blue", 26),
          ("EDGE (smart / intelligent sensor)", "sensing + conditioning + TinyML inference;\ninstant decisions, sends only events", "latency: < 10 ms · power: µW–mW", "green", 12)]
for name, d, lat, col, y in layers:
    box(ax, 6, y, 70, 11, "", fill=col)
    ax.text(9, y + 8, name, fontsize=10.5, fontweight="bold", va="center")
    ax.text(9, y + 3.6, d, fontsize=8.6, va="center")
    ax.text(73, y + 8, lat, fontsize=8, va="center", ha="right", color=C["grey"])
for y in (23, 37):
    arrow(ax, (30, y), (30, y + 3), lw=1.4); arrow(ax, (52, y + 3), (52, y), lw=1.4)
ax.text(31, 52.5, "", fontsize=8)
for y in (24.5, 38.5):
    ax.text(29, y, "data, events", fontsize=8.4, ha="right", color=C["grey"]); ax.text(53, y, "models, commands", fontsize=8.4, color=C["grey"])
for i, (t, s) in enumerate([("Why move to the edge?", ""), ("• faster (no round trip)", ""), ("• less bandwidth", ""),
                            ("• lower power (radio is costly)", ""), ("• privacy (raw data stays)", ""), ("• works offline", "")]):
    ax.text(81, 47 - i * 6, t, fontsize=10 if i == 0 else 9.4, fontweight="bold" if i == 0 else "normal")
ax.set_ylim(9, 60)
save(fig, "06_edge_fog_cloud")

# ---------- Fig 6.8 Roles of AI ----------
card_grid("06_ai_roles", "Role of AI in enhancing smart-sensor performance (C-9a)",
          "mnemonic in card order: 'Calm Dogs Find Snacks And Play Very Energetically Everyday'", [
              ("1 Calibration & linearity", "ML regression maps raw, non-\nlinear output to the true value;\nfewer calibration points", "neural-net calibration", "blue"),
              ("2 Drift compensation", "learns how T, RH and ageing\nshift the output (also cross-\nsensitivity) and removes it", "gas sensors", "green"),
              ("3 Multi-sensor fusion", "combines accel + gyro + mag,\nor camera + radar, for a\nbetter estimate than any one", "phone orientation, cars", "aqua"),
              ("4 Selectivity (e-nose)", "pattern recognition on a sensor\narray tells gases/odours apart\n(PCA, SVM, neural nets)", "food freshness", "yellow"),
              ("5 Anomaly & fault detection", "spots unusual readings, faulty\nor tampered sensors; self-\ndiagnosis", "industrial IoT", "red"),
              ("6 Predictive maintenance", "vibration + temperature patterns\npredict machine failure\nbefore it happens", "motors, pumps", "orange"),
              ("7 Soft / virtual sensors", "estimates a hard-to-measure\nquantity from easy ones", "fuel quality, SoC of battery", "violet"),
              ("8 Edge AI / TinyML", "on-chip inference: activity,\nkeyword, gesture recognition\nat µW–mW", "LSM6DSOX MLC, IMX500", "magenta"),
              ("9 Energy & data saving", "send events, not raw streams;\nadaptive sampling; longer\nbattery life", "", "grey"),
          ], ncol=3, w=13.5, h=7.8)

# ---------- Fig 6.9 AI pipeline (train in cloud, run at edge) ----------
fig, ax = canvas(14, 5.4, 124, 48)
title(ax, "How AI is added to a smart sensor", "collect → train (cloud) → compress → deploy to the sensor → infer locally → keep learning", W=124, H=48)
steps = [("Raw signal", "accel, gas,\naudio, image", "green"), ("Pre-process", "filter, normalise,\nwindow", "aqua"),
         ("Features", "mean, RMS, FFT\npeaks, spectra", "yellow"), ("ML model", "decision tree,\nSVM, small CNN", "orange"),
         ("Decision", "'walking', 'CO leak',\n'fault', 'wake word'", "red"), ("Action / send", "alarm, actuator,\nsend event only", "blue")]
for i, (h, b, col) in enumerate(steps):
    x = 2 + i * 20.5
    box(ax, x, 18, 17.5, 14, "", fill=col)
    ax.text(x + 8.75, 28.4, h, ha="center", va="center", fontsize=9.8, fontweight="bold")
    ax.text(x + 8.75, 22.4, b, ha="center", va="center", fontsize=8.4)
    if i < 5:
        arrow(ax, (x + 17.5, 25), (x + 20.5, 25), lw=1.5)
ax.text(62, 35, "all six steps run ON the sensor / MCU (inference)", fontsize=9, color=C["grey"], ha="center")
box(ax, 36, 3, 52, 10, "Cloud: train on labelled data → quantise / prune (TinyML) →\nOTA update to the sensor; new data improves the next model", fill="violet", fs=8.8)
arrow(ax, (75, 13), (75, 17.6), lw=1.3); arrow(ax, (25, 17.6), (36, 9), lw=1.3, rad=0.25)
ax.set_ylim(0, 48)
save(fig, "06_ai_pipeline")

# ---------- Fig 6.10 Drift compensation example ----------
rng = np.random.default_rng(3)
d = np.arange(0, 181)
true = 400 + 40 * np.sin(d / 9) * (d % 30 < 15)
temp = 25 + 7 * np.sin(2 * np.pi * d / 60)
raw = true + 0.35 * d + 2.6 * (temp - 25) + rng.normal(0, 6, d.size)
ai = true + rng.normal(0, 5, d.size)
fig, ax = plt.subplots(figsize=(12.5, 4.4), dpi=110)
ax.plot(d, raw, color=C["red"], lw=1.4, label="raw sensor (drifts + temperature error)")
ax.plot(d, ai, color=C["blue"], lw=1.4, label="after AI compensation (model uses T, age)")
ax.plot(d, true, color="#222", lw=1.2, ls="--", label="true CO₂ (reference)")
ax.legend(frameon=False, fontsize=9.5, loc="upper left")
ax.annotate("after 6 months the raw error is ~60 ppm;\nAI-corrected error stays within ~±10 ppm", (170, 470), (105, 555), fontsize=9.4,
            arrowprops=dict(arrowstyle="->"))
styled_axes(ax, "Days in the field", "CO₂ reading (ppm)", "Illustration: AI drift + temperature compensation of a CO₂ sensor (simulated data)")
ax.set_ylim(330, 600)
fig.tight_layout()
save(fig, "06_drift")

# ---------- Fig 6.11 Future of consumer electronics ----------
card_grid("06_consumer_future", "Future impact of smart sensors on consumer electronics (C-9b)",
          "devices that sense, understand and respond, without being asked", [
              ("Health on the wrist & ear", "watch/earbuds/ring measure BP,\nglucose trends, stress, sleep\nstages; early warnings", "medical-grade wearables", "red"),
              ("Context-aware devices", "phone knows if you're driving,\nsleeping or in a meeting and\nadapts automatically", "", "blue"),
              ("Natural interfaces", "voice, gesture (radar), gaze,\nfacial expression replace\nbuttons", "", "green"),
              ("AR / VR & spatial computing", "depth (ToF, LiDAR), eye-\ntracking, IMUs build a 3-D\nmap of the room", "", "violet"),
              ("Smart home that learns", "occupancy, air quality, energy\nsensing → automatic comfort\nand savings (Matter standard)", "", "aqua"),
              ("Always-on, ultra-low power", "edge AI at µW; battery-free\nsensors powered by light or\nradio waves", "", "yellow"),
              ("Cars as consumer devices", "driver monitoring, cabin air\nquality, ADAS sensor fusion", "", "orange"),
              ("Cheaper, smaller, flexible", "printed and foldable sensors\nin clothes, packaging, toys", "", "magenta"),
              ("Challenges to manage", "privacy, data security, e-waste,\nbattery life, accuracy claims,\nover-dependence", "", "grey"),
          ], ncol=3, w=13.5, h=7.6)

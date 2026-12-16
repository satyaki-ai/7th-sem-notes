# Internet of Things (Smart Sensors): Exam Notes (MAKAUT B.Tech AIML, Sem 7)

**Paper:** OEC-AIML 701A · 70 marks · 3 hours · Group A 10×1, Group B 3×5, Group C 3×15
**Built from:** the official syllabus (`sem720.pdf`) and the **2024-25 question paper** (the only IoT paper on file).

📱 **How to read:** open this folder in VS Code and press **Ctrl + Shift + V** for preview (images show). On GitHub or any Markdown viewer the PNGs display directly; each Mermaid diagram's source is in a collapsible "Mermaid source" box.

> **What this subject really is:** despite the name, the MAKAUT syllabus for this paper is about **smart sensors**: environmental monitoring, sensor types (capacitive, resistive, SAW), characteristics and impedance modelling, fabrication, interface electronics, silicon technology and recent trends. General IoT (architecture, protocols) is **not** in the syllabus; it is covered briefly in the extra Unit 7 because one 1-mark question (IoT-A) came from it.

![Fig 0.2: marks vs hours](assets/00_unit_marks_vs_hours.png)

---

## Start here

1. 📊 [**00 · PYQ Analysis**](00_PYQ_Analysis.md): every question mapped, frequency table, tiers, 1-day / 3-day / 1-week plans.
2. ✅ [**PYQ 2024-25, fully solved**](PYQ_Solutions/PYQ_2024-25.md): all 28 answer parts, with diagrams.
3. ⚡ [**99 · Last-minute revision**](99_Last_Minute_Revision.md): one block per unit, Group A rapid-fire and a formula card.

## Units (in syllabus order)

| # | File | Tier | Marks in 2024-25 | Must-draw figures |
|---|---|---|---|---|
| 1 | [Environmental monitoring, why monitor, coal-mine gases](01_Environmental_Monitoring.md) | 🔴 | 12 | Fig 1.3 monitoring system, 1.7 coal-mine gases, 1.8 mine monitoring system |
| 2 | [Sensors: classification, capacitive, resistive, SAW, humidity, gas](02_Sensors.md) | 🔴🔴 | **33** | Fig 2.3 classification, 2.9 SAW device, 2.11 SAW vs temperature, 2.12 humidity, 2.14 pellistor |
| 3 | [Characteristics, CPE, impedance spectroscopy, equivalent circuits, smart sensors](03_Characteristics_CPE_Impedance.md) | 🔴 | 23 | Fig 3.3 static characteristics, 3.10 EIS set-up, 3.11 Nyquist/Bode, 3.13 equivalent circuits, 3.15 smart vs conventional |
| 4 | [Smart-sensor architecture and fabrication (screen printing … sol-gel)](04_Architecture_Fabrication.md) | 🟠 | 6 | Fig 4.2 architecture, 4.6 photolithography, 4.11 anodization |
| 5 | [Interface circuits, silicon technology, future research](05_Interface_Silicon_Future.md) | 🔴 | 17 | Fig 5.2 interface chain, 5.3 bridge, 5.8 silicon advantages, 5.9 micromachining |
| 6 | [Recent trends: daily life, healthcare, agriculture, AI, consumer electronics](06_Recent_Trends.md) | 🔴 | 20 | Fig 6.5 smart farm, 6.6 evolution, 6.9 AI pipeline, 6.11 consumer future |
| 7 | [**Extra (outside syllabus):** IoT basics, IoT-A, protocols](07_IoT_Basics_Extra.md) | 🟢 | 1 | Fig 7.2 layers, 7.4 communication models |

## Outside the syllabus

Only **A-VII "IoT-A stands for ___"** (1 mark) is outside the official syllabus. Answer: **Internet of Things – Architecture** (an EU FP7 project that produced the IoT Architectural Reference Model). Everything else in the 2024-25 paper maps to Units 1–6, including the AI and consumer-electronics questions (Unit 6, "recent trends").

## Tier map

- 🔴 **Tier 1, the "20%" that carried most of the marks:** SAW temperature sensor · humidity sensors · gas sensors and coal-mine gases · silicon advantages · interface circuits · equivalent circuits + impedance spectroscopy · role of AI · consumer-electronics future · why monitor · sensor classification · smart-sensor importance · healthcare/agriculture applications · anodization.
- 🟠 **Tier 2:** sensor characteristics (static/dynamic, calibration), CPE, smart-sensor architecture, fabrication processes (screen printing, photolithography, electroplating, PVD, CVD, sol-gel), interfacing challenges, future research.
- 🟢 **Tier 3:** environmental effects table, AQI details, sensor selection steps, IEEE 1451 details, extra Unit 7.

## Study plans (details in [00 · PYQ Analysis](00_PYQ_Analysis.md#6-study-plans))

| Time | Plan |
|---|---|
| **1 day** | Unit 2 → Unit 3 (EIS + equivalent circuits + smart sensors) → Unit 5 → Unit 6 → Unit 1, then the revision sheet |
| **3 days** | Day 1: Units 2 + 1 · Day 2: Units 3 + 5 · Day 3: Units 4 + 6, then a 3-hour mock with the 2024-25 paper |
| **1 week** | One unit a day (1 → 6), then extra Unit 7 + mock exam + revision sheet |

## Numericals worked in the notes

| Numerical | Location |
|---|---|
| ppm ↔ mg/m³, AQI sub-index | [Unit 1](01_Environmental_Monitoring.md#t-limits) |
| Capacitive sensor, Pt100, NTC thermistor, strain gauge, SAW f₀/τ/Δf, RH | [Unit 2](02_Sensors.md) |
| Least-squares calibration, non-linearity, hysteresis, time constant, CPE impedance, EIS semicircle | [Unit 3](03_Characteristics_CPE_Impedance.md) |
| Electroplating (Faraday's law) | [Unit 4](04_Architecture_Fabrication.md#t-electroplating) |
| Wheatstone bridge, INA gain resistor, TIA, charge amp, ADC resolution | [Unit 5](05_Interface_Silicon_Future.md#t-interface) |

## Common comparison tables (where to find them)

| Comparison | Location |
|---|---|
| Capacitive vs resistive humidity sensor | [Unit 2](02_Sensors.md#t-humidity) |
| MOS vs catalytic vs electrochemical vs NDIR vs SAW gas sensors | [Unit 2](02_Sensors.md#t-gas) |
| Conventional vs smart sensor | [Unit 3](03_Characteristics_CPE_Impedance.md#t-smart) |
| Fabrication processes compared | [Unit 4](04_Architecture_Fabrication.md#t-compare) |
| Bulk vs surface micromachining | [Unit 5](05_Interface_Silicon_Future.md#t-silicon) |
| Edge vs fog vs cloud | [Unit 6](06_Recent_Trends.md#t-arch) |
| M2M vs IoT, MQTT vs CoAP | [Unit 7](07_IoT_Basics_Extra.md#t-levels) |

## Folder layout

```
notes_iot/
  README.md  00_PYQ_Analysis.md  01_ ... 06_ unit files  07_IoT_Basics_Extra.md  99_Last_Minute_Revision.md
  PYQ_Solutions/PYQ_2024-25.md
  assets/              all images (PNG; matplotlib figures also as SVG)
  assets/mermaid_src/  sources of the Mermaid diagrams
  _build/              figlib.py, figs_XX.py (matplotlib), build.py (renders Mermaid + checks links)
```

**Accuracy notes:** facts that could not be verified, or where books disagree, are marked ⚠️ in the unit files (e.g., active/passive sensor naming, exact Indian mine gas limits, two fuzzy MCQs). Not official MAKAUT material.

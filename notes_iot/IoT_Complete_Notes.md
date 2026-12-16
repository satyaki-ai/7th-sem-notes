# Internet of Things (Smart Sensors): Complete Notes (single file)

All notes merged in one document, in this order: index, PYQ analysis, Units 1–6, extra Unit 7, last-minute revision, solved 2024-25 paper. The separate topic files are unchanged.

## Contents

- [Internet of Things (Smart Sensors): Exam Notes (MAKAUT B.Tech AIML, Sem 7)](#readme-start)
- [00 · PYQ Analysis: the 80/20 engine](#u00-start)
- [Unit 1 · Environmental Parameters: Measurement and Monitoring](#u01-start)
- [Unit 2 · Sensors: Working Principles, Types, Selection](#u02-start)
- [Unit 3 · Sensor Characteristics, Constant Phase Impedance, Impedance Spectroscopy, Smart Sensors](#u03-start)
- [Unit 4 · Architecture of Smart Sensors and Fabrication of Sensors](#u04-start)
- [Unit 5 · Interface Electronics, Silicon Technology and the Future of Smart Sensors](#u05-start)
- [Unit 6 · Recent Trends in Smart Sensors: Day-to-Day Life, Evolving Sensors and Their Architecture](#u06-start)
- [Extra Unit 7 · IoT Basics (OUTSIDE the syllabus)](#u07-start)
- [99 · Last-Minute Revision (1 block per unit)](#u99-start)
- [PYQ 2024-25 · Internet of Things: fully solved](#pyq-start)


---

<a id="readme-start"></a>

<a id="readme-internet-of-things-smart-sensors-exam-notes-makaut-btech-aiml-sem-7"></a>
# Internet of Things (Smart Sensors): Exam Notes (MAKAUT B.Tech AIML, Sem 7)

**Paper:** OEC-AIML 701A · 70 marks · 3 hours · Group A 10×1, Group B 3×5, Group C 3×15
**Built from:** the official syllabus (`sem720.pdf`) and the **2024-25 question paper** (the only IoT paper on file).

📱 **How to read:** open this folder in VS Code and press **Ctrl + Shift + V** for preview (images show). On GitHub or any Markdown viewer the PNGs display directly; each Mermaid diagram's source is in a collapsible "Mermaid source" box.

> **What this subject really is:** despite the name, the MAKAUT syllabus for this paper is about **smart sensors**: environmental monitoring, sensor types (capacitive, resistive, SAW), characteristics and impedance modelling, fabrication, interface electronics, silicon technology and recent trends. General IoT (architecture, protocols) is **not** in the syllabus; it is covered briefly in the extra Unit 7 because one 1-mark question (IoT-A) came from it.

![Fig 0.2: marks vs hours](assets/00_unit_marks_vs_hours.png)

---

<a id="readme-start-here"></a>
## Start here

1. 📊 [**00 · PYQ Analysis**](#u00-start): every question mapped, frequency table, tiers, 1-day / 3-day / 1-week plans.
2. ✅ [**PYQ 2024-25, fully solved**](#pyq-start): all 28 answer parts, with diagrams.
3. ⚡ [**99 · Last-minute revision**](#u99-start): one block per unit, Group A rapid-fire and a formula card.

<a id="readme-units-in-syllabus-order"></a>
## Units (in syllabus order)

| # | File | Tier | Marks in 2024-25 | Must-draw figures |
|---|---|---|---|---|
| 1 | [Environmental monitoring, why monitor, coal-mine gases](#u01-start) | 🔴 | 12 | Fig 1.3 monitoring system, 1.7 coal-mine gases, 1.8 mine monitoring system |
| 2 | [Sensors: classification, capacitive, resistive, SAW, humidity, gas](#u02-start) | 🔴🔴 | **33** | Fig 2.3 classification, 2.9 SAW device, 2.11 SAW vs temperature, 2.12 humidity, 2.14 pellistor |
| 3 | [Characteristics, CPE, impedance spectroscopy, equivalent circuits, smart sensors](#u03-start) | 🔴 | 23 | Fig 3.3 static characteristics, 3.10 EIS set-up, 3.11 Nyquist/Bode, 3.13 equivalent circuits, 3.15 smart vs conventional |
| 4 | [Smart-sensor architecture and fabrication (screen printing … sol-gel)](#u04-start) | 🟠 | 6 | Fig 4.2 architecture, 4.6 photolithography, 4.11 anodization |
| 5 | [Interface circuits, silicon technology, future research](#u05-start) | 🔴 | 17 | Fig 5.2 interface chain, 5.3 bridge, 5.8 silicon advantages, 5.9 micromachining |
| 6 | [Recent trends: daily life, healthcare, agriculture, AI, consumer electronics](#u06-start) | 🔴 | 20 | Fig 6.5 smart farm, 6.6 evolution, 6.9 AI pipeline, 6.11 consumer future |
| 7 | [**Extra (outside syllabus):** IoT basics, IoT-A, protocols](#u07-start) | 🟢 | 1 | Fig 7.2 layers, 7.4 communication models |

<a id="readme-outside-the-syllabus"></a>
## Outside the syllabus

Only **A-VII "IoT-A stands for ___"** (1 mark) is outside the official syllabus. Answer: **Internet of Things – Architecture** (an EU FP7 project that produced the IoT Architectural Reference Model). Everything else in the 2024-25 paper maps to Units 1–6, including the AI and consumer-electronics questions (Unit 6, "recent trends").

<a id="readme-tier-map"></a>
## Tier map

- 🔴 **Tier 1, the "20%" that carried most of the marks:** SAW temperature sensor · humidity sensors · gas sensors and coal-mine gases · silicon advantages · interface circuits · equivalent circuits + impedance spectroscopy · role of AI · consumer-electronics future · why monitor · sensor classification · smart-sensor importance · healthcare/agriculture applications · anodization.
- 🟠 **Tier 2:** sensor characteristics (static/dynamic, calibration), CPE, smart-sensor architecture, fabrication processes (screen printing, photolithography, electroplating, PVD, CVD, sol-gel), interfacing challenges, future research.
- 🟢 **Tier 3:** environmental effects table, AQI details, sensor selection steps, IEEE 1451 details, extra Unit 7.

<a id="readme-study-plans-details-in-00--pyq-analysis00_pyq_analysismd6-study-plans"></a>
## Study plans (details in [00 · PYQ Analysis](#u00-6-study-plans))

| Time | Plan |
|---|---|
| **1 day** | Unit 2 → Unit 3 (EIS + equivalent circuits + smart sensors) → Unit 5 → Unit 6 → Unit 1, then the revision sheet |
| **3 days** | Day 1: Units 2 + 1 · Day 2: Units 3 + 5 · Day 3: Units 4 + 6, then a 3-hour mock with the 2024-25 paper |
| **1 week** | One unit a day (1 → 6), then extra Unit 7 + mock exam + revision sheet |

<a id="readme-numericals-worked-in-the-notes"></a>
## Numericals worked in the notes

| Numerical | Location |
|---|---|
| ppm ↔ mg/m³, AQI sub-index | [Unit 1](#u01-t-limits) |
| Capacitive sensor, Pt100, NTC thermistor, strain gauge, SAW f₀/τ/Δf, RH | [Unit 2](#u02-start) |
| Least-squares calibration, non-linearity, hysteresis, time constant, CPE impedance, EIS semicircle | [Unit 3](#u03-start) |
| Electroplating (Faraday's law) | [Unit 4](#u04-t-electroplating) |
| Wheatstone bridge, INA gain resistor, TIA, charge amp, ADC resolution | [Unit 5](#u05-t-interface) |

<a id="readme-common-comparison-tables-where-to-find-them"></a>
## Common comparison tables (where to find them)

| Comparison | Location |
|---|---|
| Capacitive vs resistive humidity sensor | [Unit 2](#u02-t-humidity) |
| MOS vs catalytic vs electrochemical vs NDIR vs SAW gas sensors | [Unit 2](#u02-t-gas) |
| Conventional vs smart sensor | [Unit 3](#u03-t-smart) |
| Fabrication processes compared | [Unit 4](#u04-t-compare) |
| Bulk vs surface micromachining | [Unit 5](#u05-t-silicon) |
| Edge vs fog vs cloud | [Unit 6](#u06-t-arch) |
| M2M vs IoT, MQTT vs CoAP | [Unit 7](#u07-t-levels) |

<a id="readme-folder-layout"></a>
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


---

<a id="u00-start"></a>

<a id="u00-00--pyq-analysis-the-8020-engine"></a>
# 00 · PYQ Analysis: the 80/20 engine

**Subject:** Internet of Things · **Paper code:** OEC-AIML 701A (paper printed as *OECAIDS701A / OECAIML701A*) · **Exam:** 70 marks, 3 hours · **Credits:** 3 · **Pre-requisite:** Wireless Networks

> ⚠️ **Honest limit first.** Your folder has **only one** IoT paper (**2024-25**, inside `AIML 7th SEM.pdf`). So "asked 3+ times" cannot be measured yet. The tiers below use **marks in that paper + how heavy the topic is in the syllabus (lecture hours)**. Add more years' papers to the folder and this table can be redone.

[⬅ Back to README](#readme-start) · [Full solutions of the 2024-25 paper](#pyq-start)

---

<a id="u00-1-the-paper-at-a-glance"></a>
## 1. The paper at a glance

| Group | What | Choice | Marks you write |
|---|---|---|---|
| A | 12 one-liners (11 MCQs + 1 fill-in-the-blank), 1 mark each | Answer **any 10** | 10 |
| B | 5 short questions, 5 marks each | Answer **any 3** | 15 |
| C | 5 long questions, 15 marks each (split into a/b/c) | Answer **any 3** | 45 |

**Group C = 45 of 70 marks.** You choose 3 out of 5, so you only need to be *strong* in about 4 long-answer areas (one spare).

**Big surprise in this paper:** although the subject is called "Internet of Things", the questions are almost **all about sensors and smart sensors**, exactly like the syllabus. Only **one 1-mark question (IoT-A)** is general IoT. Don't spend your time on IoT protocols at the cost of sensors.

---

<a id="u00-2-every-question-mapped-to-a-unit"></a>
## 2. Every question, mapped to a unit

<a id="u00-group-a-1-mark-each"></a>
### Group A (1 mark each)

| # | Exact wording (short) | Answer | Unit | Topic |
|---|---|---|---|---|
| 1(I) | Which component is critical in enhancing the accuracy of smart sensors? | a) Interface circuits | 5 | Interface circuits |
| 1(II) | Why is environmental parameter monitoring important for IoT systems? | c) Enhances real-time decision making | 1 | Why monitor |
| 1(III) | Resistive sensors are commonly used to measure: | d) All of the above | 2 | Resistive sensors |
| 1(IV) | Which of the following is a key characteristic of sensors? | a) Sensitivity | 3 | Characteristics |
| 1(V) | SAW sensors are typically used for: | b) Gas detection (see note) | 2 | SAW sensors |
| 1(VI) | Why is silicon technology commonly used in smart sensors? | c) Scalability and flexibility (see note) | 5 | Silicon technology |
| 1(VII) | IoT-A stands for ______. | Internet of Things – Architecture | **Extra** | IoT reference model |
| 1(VIII) | Primary role of IoT in environmental monitoring? | c) Real-time data collection and analysis | 1 | Why monitor |
| 1(IX) | Primary function of pressure sensors? | c) Measuring force exerted by a fluid | 2 | Pressure sensors |
| 1(X) | What does fractional-order element refer to in sensor design? | b) Constant phase impedance | 3 | CPE |
| 1(XI) | Adoption of smart sensors is important because they: | b) Provide real-time data with better accuracy | 3 | Adoption of smart sensors |
| 1(XII) | The sol-gel process is used in sensor fabrication for: | d) Film deposition | 4 | Sensing-film deposition |

> ⚠️ **Note on two "fuzzy" MCQs.** (V) SAW devices measure temperature, gas, humidity *and* pressure, so all four options are true in real life. **Gas detection** is the classic, most-quoted use (Wohltjen's SAW vapour sensor, 1979), so it is the safest pick. (VI) Silicon is both **cost-effective** (batch fabrication) and **scalable/flexible** (same process makes sensor + electronics, from one chip to millions). The intended answer is most likely (c); if you get space, add "also cost-effective due to batch fabrication". Full reasoning in the [solved paper](#pyq-q1).

<a id="u00-group-b-5-marks-each"></a>
### Group B (5 marks each)

| # | Exact wording | Unit | Topic |
|---|---|---|---|
| 2 | Why is the measurement and monitoring of environmental parameters crucial in IoT applications? | 1 | Why monitor |
| 3 | Classify different types of sensors used in IoT applications. | 2 | Classification of sensors |
| 4 | Discuss the importance of smart sensors in modern IoT systems. | 3 | Importance & adoption of smart sensors |
| 5 | How is anodization used in smart sensor fabrication? | 4 | Anodization |
| 6 | What are the emerging applications of smart sensors in healthcare and agriculture? | 6 | Recent trends |

<a id="u00-group-c-15-marks-each"></a>
### Group C (15 marks each)

| # | Part | Exact wording | Marks | Unit |
|---|---|---|---|---|
| 7 | a | Explain the working principle of Acoustic Wave based Temperature sensor used in temperature measurement. | 8 | 2 |
| 7 | b | Explain the working principle of Humidity type sensors used in IoT applications. | 7 | 2 |
| 8 | a | Explain the advantages of using silicon technology in smart sensors. | 10 | 5 |
| 8 | b | How do interface circuits affect the performance of smart sensors? | 5 | 5 |
| 9 | a | Discuss the role of AI in enhancing the performance of smart sensors. | 8 | 6 (+5 future scope) |
| 9 | b | Predict the future impact of smart sensor technologies on consumer electronics. | 7 | 6 |
| 10 | a | What is an equivalent circuit of a sensor, and why is it important in sensor design? | 8 | 3 |
| 10 | b | Describe impedance spectroscopy and its significance in sensor modeling. | 7 | 3 |
| 11 | a | What are the different types of toxic gas present in the coal mines? | 5 | 1 |
| 11 | b | What types of sensors used to detect those? | 5 | 2 |
| 11 | c | How toxic gas is detected by using sensor in the coal mines. | 5 | 2 (+1) |

> 📝 **Outside-syllabus check (as you asked).** Only **1(VII) IoT-A** is outside the six syllabus units. "Role of AI" (9a) and "consumer electronics" (9b) are not named in the syllabus, but they fall under Unit 5 *"future scope of research in smart sensor"* and Unit 6 *"recent trends in smart sensor for day to day life"*, so they are covered there. General IoT basics (IoT-A, layered architecture, protocols, M2M, cloud/fog/edge) are in the extra [Unit 7 · IoT basics](#u07-start), clearly marked as outside the syllabus.

---

<a id="u00-3-frequency-table-topic--times-asked--marks"></a>
## 3. Frequency table (topic → times asked → marks)

![Fig 0.1: Marks per topic in the 2024-25 IoT paper](assets/pyq_frequency.png)

*Fig 0.1: Marks per topic in the 2024-25 IoT paper (red = Tier 1)*

| Topic | Times asked | Marks available | Where asked | Tier |
|---|---|---|---|---|
| Toxic gases in coal mines + gas sensors + detection | 3 parts | 15 | C11a, b, c | 🔴 |
| Equivalent circuit of a sensor + impedance spectroscopy | 2 parts | 15 | C10a, C10b | 🔴 |
| Applications: healthcare, agriculture, consumer electronics | 2 | 12 | B6, C9b | 🔴 |
| Silicon technology in smart sensors | 2 | 11 | A-VI, C8a | 🔴 |
| SAW sensors (temperature + gas) | 2 | 9 | A-V, C7a | 🔴 |
| AI in smart sensors | 1 | 8 | C9a | 🔴 |
| Humidity sensors (capacitive, resistive) | 1 | 7 | C7b | 🔴 |
| Why monitor environmental parameters | **3** | 7 | A-II, A-VIII, B2 | 🔴 |
| Types / classification of sensors (incl. resistive, pressure) | **3** | 7 | A-III, A-IX, B3 | 🔴 |
| Importance & adoption of smart sensors | 2 | 6 | A-XI, B4 | 🔴 |
| Interface circuits | 2 | 6 | A-I, C8b | 🔴 |
| Anodization | 1 | 5 | B5 | 🔴 |
| Sensor characteristics (sensitivity etc.) | 1 | 1 | A-IV | 🟠 *(core of Unit 3, 11 L)* |
| Fractional-order element / constant phase impedance | 1 | 1 | A-X | 🟠 *(syllabus-specific: a 5/15-mark question is likely)* |
| Sol-gel / sensing-film deposition | 1 | 1 | A-XII | 🟠 |
| **Smart-sensor architecture** | 0 | 0 | none | 🟠 *(Unit 4 heading)* |
| **Electrode fabrication: screen printing, photolithography, electroplating** | 0 | 0 | none | 🟠 *(10 L unit)* |
| **PVD, CVD** | 0 | 0 | none | 🟠 |
| Effects of adverse parameters on living beings | (inside B2, C11a) | – | – | 🟠 |
| IoT-A and general IoT | 1 | 1 | A-VII | 🟢 *(outside syllabus)* |

<a id="u00-unit-view-the-real-8020"></a>
### Unit view: the real 80/20

![Fig 0.2: Share of marks vs share of lecture hours per unit](assets/00_unit_marks_vs_hours.png)

*Fig 0.2: Units 2, 5 and 6 take 20 of 48 lecture hours (42%) but carried 70 of 112 available marks (62%). Unit 4 is the opposite.*

| Unit | Lecture hours | Marks available 2024-25 | Verdict |
|---|---|---|---|
| 1 Environmental monitoring | 7 | 12 | 🔴 why-monitor answer + coal-mine gases |
| 2 Sensors (capacitive, resistive, SAW) | 8 | **33** | 🔴🔴 biggest unit in the paper: learn first |
| 3 Characteristics, CPE, impedance spectroscopy | 11 | 23 | 🔴 equivalent circuit + EIS; CPE is a likely long question next |
| 4 Smart-sensor architecture & fabrication | 10 | 6 | 🟠 under-asked: learn the 7 processes + architecture block diagram |
| 5 Interface circuits, silicon, future | 7 | 17 | 🔴 silicon advantages (10 marks!) + interface circuits |
| 6 Recent trends | 5 | 20 | 🔴 applications + AI: easy marks if you know examples |
| Extra: IoT basics | 0 | 1 | 🟢 one-liners only |

---

<a id="u00-4-tiers"></a>
## 4. Tiers

**How tiers were set (one paper only):**
- 🔴 **Tier 1:** asked as a 5-mark or 15-mark question, or asked 3+ times in the paper.
- 🟠 **Tier 2:** asked only as a 1-mark question, **or** not asked but heavy in the syllabus (Unit 4 fabrication, CPE).
- 🟢 **Tier 3:** never asked and light in the syllabus, or outside it. Read once.

<a id="u00--tier-1-the-20-learn-these-first"></a>
### 🔴 Tier 1: the "20%" (learn these first)

1. **Sensors** (Unit 2): classification, capacitive, resistive, **SAW temperature sensor**, **humidity sensors**, **gas sensors** (MOS, catalytic, electrochemical, NDIR, SAW)
2. **Coal-mine gases** (Units 1 + 2): CH₄, CO, CO₂, H₂S, NOₓ, SO₂, O₂ deficiency; sensors for each; the monitoring system
3. **Equivalent circuit + impedance spectroscopy** (Unit 3): Randles circuit, Nyquist & Bode plots, fitting
4. **Silicon technology** (Unit 5): 10-mark list of advantages + MEMS
5. **Interface circuits** (Unit 5): bridge, instrumentation amplifier, ADC, and how they affect accuracy, noise, resolution
6. **AI in smart sensors + applications** (Unit 6): healthcare, agriculture, consumer electronics
7. **Why monitor environmental parameters** (Unit 1)
8. **Importance of smart sensors** (Unit 3) + **anodization** (Unit 4)

<a id="u00--tier-2-likely-learn-the-exam-ready-answers"></a>
### 🟠 Tier 2: likely (learn the exam-ready answers)

- **Sensor characteristics** and how to determine them (static + dynamic, calibration) (Unit 3)
- **Fractional-order element / constant phase element (CPE)** for humidity, water quality, milk quality (Unit 3)
- **Smart-sensor architecture** block diagram (Unit 4)
- **Fabrication:** screen printing, photolithography, electroplating, PVD, CVD, sol-gel (Unit 4)
- Effects of adverse environmental parameters on living beings (Unit 1)
- Future scope of research in smart sensors (Unit 5)

<a id="u00--tier-3-read-once"></a>
### 🟢 Tier 3: read once

- General IoT: IoT-A reference model, IoT layers, protocols (MQTT, CoAP), M2M vs IoT, cloud/fog/edge (extra Unit 7)
- Sensor selection checklist details, IEEE 1451 internals

---

<a id="u00-5-repeated-and-linked-questions-same-idea-different-wording"></a>
## 5. Repeated and linked questions (same idea, different wording)

With one paper, repeats show up **inside** the paper, from a 1-mark question growing into a 5- or 15-mark one. Learn the long version and you get the short one for free.

| Idea | Short form | Long form | Learn once at |
|---|---|---|---|
| Why environmental monitoring matters | A-II, A-VIII | B2 | [Unit 1](#u01-t-why) |
| Sensor types | A-III (resistive), A-IX (pressure) | B3 (classify) | [Unit 2](#u02-t-classify) |
| SAW sensors | A-V | C7a (SAW temperature, 8) | [Unit 2](#u02-t-saw) |
| Silicon technology | A-VI | C8a (10 marks) | [Unit 5](#u05-t-silicon) |
| Interface circuits | A-I | C8b | [Unit 5](#u05-t-interface) |
| Smart sensors: importance/adoption | A-XI | B4 | [Unit 3](#u03-t-smart) |
| Fabrication of sensing films | A-XII (sol-gel) | B5 (anodization) | [Unit 4](#u04-t-film) |

**Likely re-wordings to expect next time:**
- "SAW temperature sensor" ≈ "Explain a SAW delay-line / resonator sensor" ≈ "What is an interdigital transducer?" ≈ "SAW gas sensor"
- "Humidity sensors" ≈ "Capacitive vs resistive humidity sensor" ≈ "Explain a CPE-based humidity sensor"
- "Equivalent circuit" ≈ "Randles circuit" ≈ "Butterworth–Van Dyke model of a SAW/QCM sensor"
- "Impedance spectroscopy" ≈ "Nyquist plot of a sensor" ≈ "How is a sensor modelled from its impedance?"
- "Fractional-order element" ≈ "Constant phase element and its use in milk / water quality sensing"
- "Anodization" ≈ "Sol-gel" ≈ "PVD vs CVD" ≈ "Photolithography steps" ≈ "Screen printing of electrodes"
- "Silicon technology" ≈ "MEMS sensors" ≈ "Why CMOS smart sensors?"

---

<a id="u00-6-study-plans"></a>
## 6. Study plans

<a id="u00--if-i-only-have-1-day-about-8-hours"></a>
### ⏱️ If I only have 1 day (about 8 hours)

| Time | Do this |
|---|---|
| 2 h | [Unit 2 Sensors](#u02-start): classification, capacitive, resistive, **SAW** (draw Fig 2.9 twice), **humidity**, **gas sensors** |
| 1 h | [Unit 1](#u01-start): why monitor + coal-mine gases and the monitoring system |
| 1.5 h | [Unit 3](#u03-start): equivalent circuit, Nyquist plot, impedance spectroscopy, CPE, smart-sensor importance |
| 1.5 h | [Unit 5](#u05-start): silicon advantages (10 points), interface chain |
| 0.5 h | [Unit 6](#u06-start): AI + healthcare/agriculture/consumer examples |
| 0.5 h | [Unit 4](#u04-start): anodization + architecture block diagram |
| 1 h | [Last-minute revision](#u99-start) + all Group A one-liners |

**Target:** 3 strong Group C answers (Q7 sensors, Q10 equivalent circuit/EIS, Q11 coal mine or Q8 silicon) + 3 Group B + all of Group A ≈ 55–62/70.

<a id="u00--if-i-have-3-days"></a>
### 📅 If I have 3 days

| Day | Morning | Evening |
|---|---|---|
| 1 | Unit 2 fully (all sensor types + numericals) | Unit 1 + coal-mine gas question |
| 2 | Unit 3 (characteristics, CPE, EIS numericals) | Unit 5 (interface circuits, silicon, future) |
| 3 | Unit 4 (architecture + 7 fabrication processes) + Unit 6 | Full mock with the 2024-25 paper (3 h), then revision sheet |

<a id="u00--if-i-have-1-week"></a>
### 🗓️ If I have 1 week

| Day | Study | Practise |
|---|---|---|
| 1 | Unit 1 | Write B2, C11a |
| 2 | Unit 2 | Write B3, C7a, C7b, C11b, C11c; SAW + capacitive numericals |
| 3 | Unit 3 | Write B4, C10; CPE + Nyquist numericals |
| 4 | Unit 4 | Write B5 + a 15-mark "photolithography + screen printing + electroplating" answer |
| 5 | Unit 5 | Write C8; bridge + ADC numericals |
| 6 | Unit 6 + extra Unit 7 | Write B6, C9 |
| 7 | 3-hour mock (2024-25 paper) | Fix weak spots, then the [revision sheet](#u99-start) |

---

<a id="u00-7-exam-strategy-3-hours"></a>
## 7. Exam strategy (3 hours)

- **Group A (15 min):** 10 of 12. The two fuzzy MCQs (V, VI) are the ones to skip if you're unsure.
- **Group B (35 min):** B2, B3 and B6 are the easiest to score (lists + examples). ~250 words + 1 small diagram each.
- **Group C (115 min):** Q7 (sensors), Q10 (equivalent circuit + EIS) and Q11 (coal mine) have the clearest "textbook" answers. Q8 (silicon) is easy if you remember the 10 advantages. **Draw at least 1 diagram per sub-part.**
- **Numericals win marks:** in sensor answers, add one formula (C = ε₀εᵣA/d, f₀ = v/λ, |Z| = 1/(Qωⁿ)) and one worked number; examiners notice it.
- **Last 15 min:** underline keywords and label every diagram.
- The paper says *"in their own words"*: restate the model answers; don't copy them word for word.


---

<a id="u01-start"></a>

<a id="u01-unit-1--environmental-parameters-measurement-and-monitoring"></a>
# Unit 1 · Environmental Parameters: Measurement and Monitoring

[⬅ README](#readme-start) · [PYQ Analysis](#u00-start) · [Next: Unit 2 ➡](#u02-start)

**Syllabus (7 L):** Environmental parameters measurement and monitoring: why measurement and monitoring are important, effects of adverse parameters for the living being, for IoT.

**PYQ hits: 5 questions, 12 marks (2024-25): A-II, A-VIII (why monitor), B-2 (why monitor, 5), C-11a (toxic gases in coal mines, 5) + C-11c (detection, shared with Unit 2).**
🔴 **The "why monitor" answer is asked three times in one paper.** Learn it once, well.

| Topic | Tier | PYQ hits |
|---|---|---|
| [1.1 What are environmental parameters?](#u01-t-params) | 🔴 | base for all |
| [1.2 Why measure and monitor? (the B-2 answer)](#u01-t-why) | 🔴 | A-II, A-VIII, B-2 |
| [1.3 How an IoT monitoring system works](#u01-t-system) | 🔴 | B-2, C-11c |
| [1.4 Safe limits: AQI, NAAQS, water, noise (+ numericals)](#u01-t-limits) | 🟠 | – |
| [1.5 Effects of adverse parameters on living beings](#u01-t-effects) | 🟠 | inside B-2, C-11a |
| [1.6 Toxic gases in coal mines](#u01-t-coalmine) | 🔴 | C-11a (5) |
| [1.7 Coal-mine gas monitoring system](#u01-t-minesystem) | 🔴 | C-11c (5) |

<!-- fig 01_mindmap | Fig 1.1: Unit 1 mind map -->
![Fig 1.1: Unit 1 mind map](assets/01_mindmap.png)

*Fig 1.1: Unit 1 mind map*

<details><summary>Mermaid source (01_mindmap)</summary>

```mermaid
mindmap
  root((Unit 1 Environmental monitoring))
    Parameters
      Air gases PM
      Water pH DO
      Soil moisture NPK
      Physical temp RH noise
    Why monitor
      Health and safety
      Early warning
      Real time decisions
      Laws and policy
    IoT system
      Sense condition process
      Send store act
    Adverse effects
      Humans animals plants
    Coal mines
      Firedamp methane
      Whitedamp CO
      Blackdamp CO2
      Stinkdamp H2S
```

</details>
<!-- /fig -->

---

<a id="u01-t-params"></a>
<a id="u01-11-what-are-environmental-parameters-"></a>
## 1.1 What are environmental parameters? 🔴

> **Definition:** *Environmental parameters are the measurable physical, chemical and biological properties of our surroundings (air, water, soil) that affect the health and comfort of living beings, for example temperature, humidity, gas concentration, particulate matter, pH and noise level.*

**Kid version:** the environment is like a patient. Temperature, humidity, gases and noise are its "pulse, blood pressure and fever". A **sensor** is the thermometer; **IoT** is the nurse who checks it every minute and phones the doctor when something is wrong.

![Fig 1.2: Families of environmental parameters](assets/01_parameters.png)

*Fig 1.2: The four families of environmental parameters. **Draw this** as a 2×2 grid in any "what parameters are monitored" answer.*

| Parameter | Unit | Typical sensor (Unit 2) | Where it matters |
|---|---|---|---|
| Temperature | °C, K | thermistor, RTD, thermocouple, SAW | weather, cold chain, greenhouses |
| Relative humidity (RH) | % RH | capacitive / resistive humidity sensor | comfort, storage, crops |
| Pressure | Pa, hPa, bar | piezoresistive, capacitive MEMS | weather, altitude, pipelines |
| Gases: CO, NO₂, SO₂, H₂S, O₃ | ppm, ppb | electrochemical, metal-oxide (MOS), SAW | cities, factories, mines |
| CO₂, CH₄ | ppm, % | NDIR (infrared), catalytic bead | buildings, mines, biogas |
| Particulate matter PM2.5 / PM10 | µg/m³ | laser light-scattering sensor | air quality index |
| Water pH, DO, turbidity, TDS | pH, mg/L, NTU, ppm | glass electrode, optical, conductivity | drinking water, fish farms |
| Soil moisture | % VWC | capacitive / resistive probe | smart irrigation |
| Noise | dB(A) | MEMS microphone | traffic, factories, hospitals |
| Light / UV | lux, UV index | photodiode | smart lighting, skin safety |

**PM2.5** = particles smaller than 2.5 micrometres (about 1/30th of a hair's width). Small enough to enter the blood from the lungs.

---

<a id="u01-t-why"></a>
<a id="u01-12-why-are-measurement-and-monitoring-important-"></a>
## 1.2 Why are measurement and monitoring important? 🔴

**PYQ hits: A-II (c: enhances real-time decision making), A-VIII (c: real-time data collection and analysis), B-2 (5 marks).**

**Measurement** = finding the value once (e.g., "PM2.5 is 180 µg/m³ now").
**Monitoring** = measuring **again and again over time**, comparing with safe limits and **acting** when needed.

**Kid version:** a smoke alarm doesn't check the air once a year. It checks every second, and it screams the moment there's smoke. That is monitoring.

<a id="u01-the-10-reasons-learn-the-mnemonic"></a>
### The 10 reasons (learn the mnemonic)

**Mnemonic: "HEAL PRICES"**: **H**ealth, **E**arly warning, **A**ction in real time, **L**aws (compliance), **P**olicy & planning, **R**esource saving, **I**ndustry safety, **C**limate research, **E**cosystem protection, **S**mart cities & farms.

| # | Reason | One-line example |
|---|---|---|
| 1 | **Protect human health** | AQI alert tells asthma patients to stay indoors |
| 2 | **Early warning of disasters** | gas leak, flood level, forest fire, heat wave alerts before harm |
| 3 | **Real-time decision making** (A-II) | ventilation fan switches on automatically when CO rises |
| 4 | **Legal compliance** | factories must report emissions to the Pollution Control Board (CPCB/SPCB) |
| 5 | **Policy and planning** | Delhi's GRAP (Graded Response Action Plan) stages are triggered by AQI data |
| 6 | **Resource saving** | soil-moisture sensors water crops only when needed; smart HVAC saves power |
| 7 | **Industrial and mine safety** | methane monitor cuts power before an explosion can happen |
| 8 | **Climate and scientific research** | long-term temperature, CO₂ and rainfall records |
| 9 | **Protect ecosystems** | low dissolved oxygen alarm saves fish in a pond |
| 10 | **Smart cities, homes and farms** | data drives automation, comfort and higher crop yield |

<a id="u01-why-iot-makes-monitoring-better-than-the-old-way"></a>
### Why IoT makes monitoring better than the old way

| Old way (manual sampling) | IoT way |
|---|---|
| Person visits, takes a sample, lab test | Sensors measure automatically, 24 × 7 |
| Result after days | Result in seconds (**real time**) |
| Few locations | Hundreds of cheap nodes = dense map |
| Data on paper | Data in the cloud: graphs, history, AI prediction |
| Someone must notice the problem | Automatic alarm + automatic action |
| Costly labour | Low running cost; remote and dangerous places covered (mines, volcano, sewer) |

<a id="u01--exam-ready-answer-b-2-5-marks"></a>
### ✍️ Exam-ready answer (B-2, 5 marks)

> **Answer:** *Environmental parameters such as temperature, humidity, toxic gases, particulate matter, water quality and noise directly decide the health and safety of living beings. **Measurement** gives their value; **monitoring** measures them continuously and compares them with safe limits. In IoT applications this is crucial because:*
> 1. *It **protects health**: people get alerts when air or water quality becomes harmful (AQI alerts, CO alarms).*
> 2. *It gives **early warning** of disasters such as gas leaks, fires, floods and heat waves.*
> 3. *It enables **real-time decision making and automatic control**: IoT sends data instantly, so fans, valves, pumps or sirens can act without waiting for a human.*
> 4. *It ensures **legal compliance** with pollution norms and helps the government make **policy** (e.g., GRAP in Delhi).*
> 5. *It **saves resources** (water, energy) in smart farms, buildings and factories.*
> 6. *It protects **workers in industries and mines** from toxic and explosive gases.*
> 7. *It builds long-term data for **climate research** and protects **ecosystems**.*
>
> *An IoT monitoring system works in the chain **sense → condition → process → send → analyse → act** (draw Fig 1.3). Without continuous monitoring, a problem is found only after the damage is done.*

> 📝 **Exam tip:** write 6–7 points with one example each, then draw Fig 1.3. That alone is a full 5 marks.

---

<a id="u01-t-system"></a>
<a id="u01-13-how-an-iot-environmental-monitoring-system-works-"></a>
## 1.3 How an IoT environmental monitoring system works 🔴

![Fig 1.3: IoT environmental monitoring system](assets/01_monitoring_system.png)

*Fig 1.3: The six blocks of any IoT monitoring system. **Draw this in the exam**: six boxes in a row + a dashed feedback arrow back to the start.*

| Block | What it does | Example parts |
|---|---|---|
| **1. Sense** | Sensor converts a physical/chemical quantity into an electrical signal | DHT22 (temp + RH), MQ-7 (CO), PMS5003 (PM2.5), pH probe |
| **2. Condition** | Amplify the tiny signal, remove noise, convert to digital | op-amp, filter, ADC (Unit 5) |
| **3. Process** | Calibrate, average, check limits, save power | microcontroller (ESP32, Arduino, STM32) |
| **4. Send** | Transmit the data | Wi-Fi, LoRaWAN, ZigBee, GSM/4G, NB-IoT |
| **5. Store & analyse** | Database, dashboard, trends, AI prediction | cloud server (e.g., ThingSpeak, AWS IoT), mobile app |
| **6. Act** | Alert and control | SMS / app alarm, buzzer, exhaust fan, valve, public display board |

<!-- fig 01_sense_decide | Fig 1.4: The monitoring loop (sense, compare, decide, act) -->
![Fig 1.4: The monitoring loop (sense, compare, decide, act)](assets/01_sense_decide.png)

*Fig 1.4: The monitoring loop (sense, compare, decide, act)*

<details><summary>Mermaid source (01_sense_decide)</summary>

```mermaid
flowchart LR
  A[Measure the parameter] --> B{Inside the safe limit?}
  B -- Yes --> C[Store data and keep watching]
  C --> A
  B -- No --> D[Raise an alert: SMS, siren, app]
  D --> E[Take action: fan on, valve shut, evacuate]
  E --> A
```

</details>
<!-- /fig -->

*Fig 1.4 is the **logic** inside the processing block. Draw it when the question says "explain the monitoring process".*

**Real examples in India:**
- **CPCB's CAAQMS** (Continuous Ambient Air Quality Monitoring Stations) feed the live **National AQI**.
- **SAFAR** (System of Air quality and weather Forecasting And Research, IITM Pune) for city air-quality forecasts.
- Smart-city projects (Pune, Bhopal, Surat…) put environmental sensors on street poles.
- Farm IoT: soil-moisture sensors + automatic drip irrigation.

---

<a id="u01-t-limits"></a>
<a id="u01-14-safe-limits-knowing-when-a-reading-is-adverse-"></a>
## 1.4 Safe limits: knowing when a reading is "adverse" 🟠

A reading is "adverse" only when compared with a **limit**. Learn a few numbers; examiners love one or two real values in an answer.

<a id="u01-air-indias-national-aqi-cpcb-2014"></a>
### Air: India's National AQI (CPCB, 2014)

![Fig 1.5: Indian AQI scale](assets/01_aqi_scale.png)

*Fig 1.5: The six AQI bands. **Draw this** as a coloured bar (or label the bands if you have no colours).*

**AQI = the worst (highest) sub-index** among 8 pollutants: PM10, PM2.5, NO₂, SO₂, CO, O₃, NH₃, Pb.

| Pollutant (NAAQS 2009, residential) | Averaging time | Limit |
|---|---|---|
| PM2.5 | 24 h | 60 µg/m³ |
| PM10 | 24 h | 100 µg/m³ |
| NO₂ | 24 h | 80 µg/m³ |
| SO₂ | 24 h | 80 µg/m³ |
| CO | 8 h | 2 mg/m³ |
| O₃ | 8 h | 100 µg/m³ |

(The NAAQS list has **12 pollutants** in total; also NH₃, Pb, benzene, benzo(a)pyrene, arsenic, nickel.)

<a id="u01-water-noise-and-indoor-air"></a>
### Water, noise and indoor air

| Parameter | Safe value / limit | Source |
|---|---|---|
| Drinking-water pH | 6.5 – 8.5 | BIS IS 10500 |
| Drinking-water TDS | ≤ 500 mg/L acceptable (≤ 2000 if no other source) | BIS IS 10500 |
| Dissolved oxygen for fish | about ≥ 5 mg/L | common water-quality criterion |
| Noise, residential area | 55 dB(A) day / 45 dB(A) night | Noise Pollution Rules 2000 |
| Noise, industrial / silence zone | 75/70 dB(A) · 50/40 dB(A) | same |
| Oxygen in air | 20.9 % normal; < 19.5 % = oxygen-deficient | OSHA definition |
| Indoor CO₂ | outdoor ≈ 420 ppm; > 1000 ppm = stuffy, drowsy | building guidelines |
| Comfortable indoor RH | about 30 – 60 % | ASHRAE-type comfort range |

<a id="u01-numerical-1-aqi-sub-index-linear-interpolation"></a>
### Numerical 1: AQI sub-index (linear interpolation)

**Formula:**
I = [(I_hi − I_lo) / (B_hi − B_lo)] × (C − B_lo) + I_lo

where C = measured concentration, B_lo–B_hi = the concentration band it falls in, I_lo–I_hi = the AQI band.

**Q.** A sensor reads 24-h PM2.5 = 75 µg/m³. The CPCB band 61–90 µg/m³ maps to AQI 101–200. Find the sub-index.

**Solution:**
- I = [(200 − 101) / (90 − 61)] × (75 − 61) + 101
- = (99 / 29) × 14 + 101 = 3.414 × 14 + 101 = 47.8 + 101
- **I ≈ 149 → "Moderate"**

<a id="u01-numerical-2-ppm--mgm³-gas-sensors-often-give-ppm-laws-give-mgm³"></a>
### Numerical 2: ppm ↔ mg/m³ (gas sensors often give ppm, laws give mg/m³)

At 25 °C and 1 atm, one mole of gas fills 24.45 L, so:
**mg/m³ = ppm × M / 24.45** (M = molar mass in g/mol)

**Q.** A CO sensor reads 50 ppm. Convert to mg/m³. (M of CO = 28.01)
- mg/m³ = 50 × 28.01 / 24.45 = **57.3 mg/m³** → far above the 8-h NAAQS limit of 2 mg/m³ (that limit is outdoor air; 50 ppm is a workplace-level exposure).

> 📝 **Exam tip:** a single worked number like this turns an ordinary answer into a 5/5 answer.

---

<a id="u01-t-effects"></a>
<a id="u01-15-effects-of-adverse-parameters-on-living-beings-"></a>
## 1.5 Effects of adverse parameters on living beings 🟠

![Fig 1.6: Effects of adverse parameters](assets/01_effects.png)

*Fig 1.6: What each bad parameter does to humans, animals and plants. **Draw** a 3×3 table of these in a long answer.*

| Parameter going wrong | Humans | Animals | Plants |
|---|---|---|---|
| **High temperature** | heat stroke (> 40 °C body), dehydration, heart strain | lower milk / egg yield, heat stress | wilting, flower drop, lower yield |
| **Low temperature** | hypothermia (< 35 °C body), frostbite | cold stress, death of young | frost damage |
| **High humidity** | sweat can't evaporate → heat stroke; mould → asthma | fungal infections | fungal diseases, rot in storage |
| **Low humidity** | dry skin, eyes, irritated airways | dehydration | high water loss |
| **PM2.5 / PM10** | asthma, bronchitis, heart attack, stroke, lung cancer | same lung damage | dust blocks leaf pores |
| **CO** | binds haemoglobin ~200× more strongly than O₂ → headache, collapse, death | same | – |
| **SO₂, NO₂** | lung irritation, asthma | – | **acid rain** burns leaves, acidifies soil and lakes |
| **O₃ (ground level)** | chest pain, cough | – | crop damage (wheat, rice) |
| **H₂S** | eye irritation; at high level knocks out smell, then breathing | – | – |
| **Low O₂ / high CO₂** | headache, drowsiness, confusion, suffocation | – | – |
| **Water pollution** | cholera, typhoid, arsenic / fluoride poisoning | **fish kill** at low dissolved oxygen | toxic metals enter food chain |
| **Noise** | hearing loss (long exposure > 85 dB), stress, high BP, sleep loss | birds abandon nests | – |
| **UV radiation** | sunburn, skin cancer, cataract | eye damage | lower photosynthesis |

**Story to remember (Bhopal, 1984):** on the night of 2–3 December 1984, about 40 tonnes of **methyl isocyanate (MIC)** gas leaked from the Union Carbide pesticide plant in Bhopal. The warning to the sleeping city came far too late. Thousands died that week and hundreds of thousands were injured. A network of gas sensors with automatic sirens is exactly the kind of system Unit 1 is about.

---

<a id="u01-t-coalmine"></a>
<a id="u01-16-toxic-gases-in-coal-mines-"></a>
## 1.6 Toxic gases in coal mines 🔴

**PYQ hit: C-11a "What are the different types of toxic gas present in the coal mines?" (5 marks).**

**Kid version:** coal is a rock that "breathes out" gas. Deep under the ground, with little fresh air, these gases build up. Some explode, some poison, some just push the oxygen away. Miners call them **"damps"** (from German *Dampf* = vapour).

![Fig 1.7: Coal-mine gases](assets/01_coalmine_gases.png)

*Fig 1.7: The coal-mine "damps". **Draw this** as a table in C-11a.*

| Gas | Miners' name | Where it comes from | Why dangerous | Heavier / lighter than air |
|---|---|---|---|---|
| **Methane (CH₄)** | **Firedamp** | trapped in coal seams, released while cutting | **explosive at 5–15 % in air**; also displaces O₂ | lighter → collects at the **roof** |
| **Carbon monoxide (CO)** | **Whitedamp** | incomplete burning, spontaneous heating of coal, fires, blasting, diesel engines | **poisonous**: blocks oxygen transport in blood; colourless and odourless | about the same |
| **Carbon dioxide (CO₂)** with N₂ | **Blackdamp / chokedamp** | oxidation of coal, breathing, fires | **suffocation**: oxygen-deficient air | heavier → collects at the **floor**, low spots |
| **Hydrogen sulphide (H₂S)** | **Stinkdamp** | rotting timber, water acting on pyrite, sulphur-rich strata | very **toxic**; rotten-egg smell at low levels, but at high levels it **kills the sense of smell** | heavier |
| **Nitrogen oxides (NO, NO₂)** | (blasting fumes) | explosives, diesel exhaust | lung damage, delayed pulmonary oedema | NO₂ heavier |
| **Sulphur dioxide (SO₂)** | – | burning of sulphur-bearing coal / pyrite in mine fires | choking, eye and lung irritation | heavier |
| **Hydrogen (H₂)** | – | battery charging stations, water on hot coal during fires | explosive (about 4–75 % in air) | lighter |
| **Afterdamp** | – | mixture left after an explosion or fire: CO + CO₂ + N₂, little O₂ | the CO in it historically killed more miners than the blast itself | – |
| **Oxygen deficiency** | – | the other gases push O₂ out; coal oxidation uses O₂ | below 19.5 % is deficient; below ~16 % judgement fails | – |

**Mnemonic for the list: "My Cat Can Hear Nine Small Hens"** = **M**ethane, **C**O, **C**O₂, **H**₂S, **N**Oₓ, **S**O₂, **H**₂.
**Mnemonic for the damps: "Fire-White-Black-Stink"**: Firedamp = CH₄, Whitedamp = CO, Blackdamp = CO₂, Stinkdamp = H₂S.

**Exposure limits (useful numbers):** CO alarms are usually set around 25–50 ppm; H₂S alarms around 10 ppm; CH₄ alarms at about 1 % (one-fifth of the 5 % lower explosive limit). Exact legal limits in Indian coal mines are set by the **Coal Mines Regulations** (enforced by **DGMS**, Directorate General of Mines Safety); ⚠️ check your textbook for the exact percentages before quoting them, as they differ between countries.

> 📝 **Exam tip (C-11a):** draw the table, give the "damp" names, and add **one line each** on source and danger. Mention that CH₄ rises (roof) and CO₂ sinks (floor); that's why sensors are placed at different heights.

---

<a id="u01-t-minesystem"></a>
<a id="u01-17-coal-mine-gas-monitoring-system-"></a>
## 1.7 Coal-mine gas monitoring system 🔴

**PYQ hit: C-11c "How toxic gas is detected by using sensor in the coal mines" (5 marks; the sensor principles themselves are in [Unit 2](#u02-t-gas)).**

![Fig 1.8: Coal-mine gas monitoring system](assets/01_coalmine_system.png)

*Fig 1.8: IoT gas monitoring in an underground coal mine. **Draw this in the exam**: ground line in the middle, sensors below, control room above, red action box.*

<a id="u01-step-by-step"></a>
### Step by step

1. **Sensing:** fixed sensors are placed at the **working face**, **return airways**, **belt conveyors** and **near the roof** (for CH₄). Every miner also carries a **portable multi-gas detector** (CH₄, CO, H₂S, O₂), often built into the cap-lamp.
2. **Conversion:** each sensor turns gas concentration into an electrical signal (catalytic bead → bridge voltage; electrochemical cell → current; NDIR → light intensity). Details in [Unit 2](#u02-t-gas).
3. **Local processing:** an outstation / microcontroller converts it to ppm or %, compares with the alarm levels and adds time stamps.
4. **Communication:** data travels over underground cable, **leaky-feeder** radio, or a wireless mesh (ZigBee, LoRa) to the surface.
5. **Surface control room (SCADA):** live dashboard, trend graphs, data logging; a **tube-bundle system** also pumps air samples up through tubes for lab analysis (works even when underground electronics are damaged).
6. **Action:**
   - **Alarm**: siren and flashing lamps underground + on the screen.
   - **Methane trip**: power to machines in that area is **cut automatically** (sparks can ignite methane).
   - **Ventilation**: main fans boosted to dilute the gas.
   - **Evacuation / rescue team** sent; records kept for DGMS.

**Why IoT here?** Mines are dark, deep and dangerous. Humans can't check gas every minute, but sensors can. One saved second can mean a prevented explosion.

---

<a id="u01-unit-1-15-mark-answer-skeleton-matches-c-11-of-2024-25"></a>
## Unit 1: 15-mark answer skeleton (matches C-11 of 2024-25)

| Part | Headings | Draw |
|---|---|---|
| (a) Toxic gases in coal mines [5] | "damps" intro → table of CH₄, CO, CO₂, H₂S, NOₓ, SO₂, H₂ (source + danger) → afterdamp | **Fig 1.7** table |
| (b) Sensors to detect them [5] | CH₄ → catalytic + NDIR; CO, H₂S, NO₂, SO₂, O₂ → electrochemical; CO₂ → NDIR; MOS & SAW as low-cost / research | Gas → sensor table ([Unit 2](#u02-t-gas)) |
| (c) How detection works [5] | one principle (catalytic bead or electrochemical) + system: sense → outstation → network → SCADA → alarm / trip | **Fig 1.8** |

Full answer: [PYQ 2024-25, Q11](#pyq-q11).

---

<a id="u01-likely-mcqs-unit-1"></a>
## Likely MCQs (Unit 1)

1. The primary role of IoT in environmental monitoring is: (a) increasing storage (b) reducing pollution (c) real-time data collection and analysis (d) enhancing sensor life
2. "Firedamp" in coal mines is: (a) CO (b) CH₄ (c) CO₂ (d) H₂S
3. Methane is explosive in air between: (a) 1–2 % (b) 5–15 % (c) 20–30 % (d) 50–75 %
4. Which gas binds haemoglobin about 200 times more strongly than oxygen? (a) CO₂ (b) CO (c) N₂ (d) O₃
5. The Indian AQI band "Moderate" covers: (a) 0–50 (b) 51–100 (c) 101–200 (d) 301–400
6. Air with oxygen below ____ is called oxygen-deficient: (a) 23.5 % (b) 20.9 % (c) 19.5 % (d) 10 %
7. "Blackdamp" collects near the floor because CO₂ is: (a) lighter than air (b) heavier than air (c) explosive (d) coloured
8. The BIS acceptable pH range of drinking water is: (a) 4–6 (b) 6.5–8.5 (c) 8–10 (d) 7 only
9. PM2.5 means particles smaller than: (a) 2.5 mm (b) 2.5 µm (c) 25 µm (d) 2.5 nm

<details><summary>Answers</summary>

1-c, 2-b, 3-b, 4-b, 5-c, 6-c, 7-b, 8-b, 9-b
</details>

<a id="u01-quick-quiz-write-23-lines-each"></a>
## Quick quiz (write 2–3 lines each)

1. What is the difference between measurement and monitoring?
2. Give any five reasons why environmental monitoring is important in IoT.
3. Name the six blocks of an IoT monitoring system.
4. Why are methane sensors fixed near the roof of a mine gallery?
5. A CO sensor shows 100 ppm. Convert it to mg/m³ (M = 28.01).

<details><summary>Answers</summary>

1. Measurement finds a value once; monitoring measures repeatedly over time, compares with limits and triggers action.
2. Health protection, early warning, real-time decisions/automatic control, legal compliance, resource saving (any five from "HEAL PRICES").
3. Sense → condition → process → send → store & analyse → act.
4. Methane is lighter than air, so it collects near the roof.
5. 100 × 28.01 / 24.45 = **114.6 mg/m³**.
</details>

<a id="u01-pyqs-from-this-unit"></a>
## PYQs from this unit

| Question | Marks | Solution |
|---|---|---|
| Why is environmental parameter monitoring important for IoT? (A-II) | 1 | [Solved](#pyq-q1) |
| Primary role of IoT in environmental monitoring (A-VIII) | 1 | [Solved](#pyq-q1) |
| Why is measurement and monitoring of environmental parameters crucial in IoT? (B-2) | 5 | [Solved](#pyq-q2) |
| Toxic gases in coal mines (C-11a) | 5 | [Solved](#pyq-q11) |
| How toxic gas is detected in coal mines (C-11c) | 5 | [Solved](#pyq-q11) |


---

<a id="u02-start"></a>

<a id="u02-unit-2--sensors-working-principles-types-selection"></a>
# Unit 2 · Sensors: Working Principles, Types, Selection

[⬅ Unit 1](#u01-start) · [README](#readme-start) · [Next: Unit 3 ➡](#u03-start)

**Syllabus (8 L):** Sensors: working principles; different types; selection of sensors for practical applications. Introduction of different types of sensors such as **capacitive, resistive, Surface Acoustic Wave (SAW)** for temperature, pressure, humidity, toxic gas etc.

**PYQ hits: 8 questions, 33 marks (2024-25): A-III (resistive), A-V (SAW), A-IX (pressure), B-3 (classify sensors, 5), C-7a (SAW temperature sensor, 8), C-7b (humidity sensors, 7), C-11b (gas sensors for coal mines, 5), C-11c (how gas is detected, 5).**
🔴🔴 **The highest-scoring unit in the paper. Learn this one first.**

| Topic | Tier | PYQ hits |
|---|---|---|
| [2.1 Sensor, transducer, actuator](#u02-t-basics) | 🔴 | base for all |
| [2.2 Classification of sensors](#u02-t-classify) | 🔴 | B-3 (5) |
| [2.3 Selecting a sensor for a practical application](#u02-t-selection) | 🟠 | syllabus line |
| [2.4 Capacitive sensors (+ numerical)](#u02-t-capacitive) | 🔴 | base of humidity, pressure |
| [2.5 Resistive sensors: RTD, thermistor, strain gauge (+ numericals)](#u02-t-resistive) | 🔴 | A-III |
| [2.6 Pressure sensors](#u02-t-pressure) | 🔴 | A-IX |
| [2.7 SAW sensors and the SAW temperature sensor (+ numerical)](#u02-t-saw) | 🔴🔴 | A-V, C-7a (8) |
| [2.8 Humidity sensors](#u02-t-humidity) | 🔴 | C-7b (7) |
| [2.9 Toxic-gas sensors: MOS, catalytic, electrochemical, NDIR, SAW](#u02-t-gas) | 🔴 | C-11b, C-11c (10) |

<!-- fig 02_mindmap | Fig 2.1: Unit 2 mind map -->
![Fig 2.1: Unit 2 mind map](assets/02_mindmap.png)

*Fig 2.1: Unit 2 mind map*

<details><summary>Mermaid source (02_mindmap)</summary>

```mermaid
mindmap
  root((Unit 2 Sensors))
    Basics
      Sensor transducer actuator
      Classification 6 ways
      Selection checklist
    Capacitive
      C equals e0 er A over d
      Pressure humidity level
    Resistive
      RTD thermistor
      Strain gauge
      Chemiresistor gas
    SAW
      IDT on piezo substrate
      Delay line resonator
      Temperature gas wireless
    Humidity
      Capacitive polymer
      Resistive salt polymer
    Toxic gas
      MOS catalytic
      Electrochemical NDIR
```

</details>
<!-- /fig -->

---

<a id="u02-t-basics"></a>
<a id="u02-21-sensor-transducer-and-actuator-"></a>
## 2.1 Sensor, transducer and actuator 🔴

> **Definition (sensor):** *A sensor is a device that detects a physical, chemical or biological quantity (the **measurand**) and converts it into a signal, usually electrical, that can be measured and processed.*

> **Definition (transducer):** *A transducer converts energy from one form into another. A sensor is an **input transducer** (world → electrical); an **actuator** is an **output transducer** (electrical → action/motion).*

**Kid version:** a sensor is like your **skin**: it feels heat and sends a signal to your brain. An actuator is like your **hand**: the brain says "move!", and the hand pulls away from the hot pan.

![Fig 2.2: Sensor to actuator chain](assets/02_sensor_chain.png)

*Fig 2.2: Sensor → conditioning → processor → actuator. **Draw this** at the start of any sensor answer.*

| Term | Direction | Examples |
|---|---|---|
| **Sensor** | physical world → electrical signal | thermistor, microphone, gas sensor |
| **Actuator** | electrical signal → physical action | motor, relay, valve, speaker, buzzer |
| **Transducer** | any energy → any other energy | both of the above, loudspeaker, solar cell |

Every sensor has a **sensing element** (the part that changes, e.g., a polymer film whose permittivity changes with moisture) and a **transduction element** (turns that change into R, C, V, I or frequency).

---

<a id="u02-t-classify"></a>
<a id="u02-22-classification-of-sensors-"></a>
## 2.2 Classification of sensors 🔴

**PYQ hit: B-3 "Classify different types of sensors used in IoT applications." (5 marks).**

![Fig 2.3: Classification of sensors](assets/02_classification.png)

*Fig 2.3: Six ways to classify sensors. **Draw this tree in B-3**: one root, six branches, 2–3 examples each.*

**Mnemonic: "MP-OCPA"** → **M**easurand, **P**ower, **O**utput, **C**ontact, **P**rinciple, **A**pplication ("**M**y **P**hone **O**ften **C**atches **P**oor **A**udio").

<a id="u02-1-by-measurand-what-is-sensed"></a>
### 1. By measurand (what is sensed)

| Class | Measures | IoT examples |
|---|---|---|
| **Physical** | temperature, pressure, force, motion, light, sound, flow, level | LM35, BMP280 (pressure), MPU6050 (accelerometer + gyro), LDR |
| **Chemical** | gases, humidity, pH, ions | MQ-7 (CO), DHT22 (RH), pH probe |
| **Biological (biosensors)** | glucose, DNA, enzymes, bacteria | glucose strip, continuous glucose monitor |

<a id="u02-2-by-power-need"></a>
### 2. By power need

| Class | Idea | Examples |
|---|---|---|
| **Self-generating** | produces its own electrical output from the measurand, no supply needed | thermocouple (Seebeck voltage), piezoelectric, photovoltaic cell |
| **Needs excitation** | needs an external voltage/current to read the change | RTD, thermistor, strain gauge, capacitive, LDR |

> ⚠️ **Careful with "active/passive":** books disagree. Instrumentation books (e.g., Indian measurement texts) call self-generating sensors **active**; Fraden's *Handbook of Modern Sensors* calls them **passive** (because they need no external power) and calls sensors that need excitation **active**. In the exam, write the definition you're using in one line; then either way is correct.

<a id="u02-3-by-output-signal"></a>
### 3. By output signal
- **Analog**: continuous voltage/current (LM35: 10 mV/°C; thermistor divider).
- **Digital**: data bits over I²C, SPI, UART or 1-Wire (DHT22, BME280, DS18B20). Most **smart sensors** (Unit 3–4) are digital.

<a id="u02-4-by-contact"></a>
### 4. By contact
- **Contact**: must touch the object (thermocouple, soil probe, pH electrode).
- **Non-contact**: senses from a distance (IR thermometer, ultrasonic, radar, LiDAR, camera, PIR).

<a id="u02-5-by-working-transduction-principle"></a>
### 5. By working (transduction) principle
**Resistive · capacitive · inductive · piezoelectric · optical · acoustic (SAW) · electrochemical · thermoelectric · magnetic (Hall effect)**.

<a id="u02-6-by-application-field"></a>
### 6. By application field
Environmental, medical/wearable, automotive, agriculture, industrial, consumer (smartphones), smart home, security.

<a id="u02--exam-ready-answer-b-3-5-marks"></a>
### ✍️ Exam-ready answer (B-3, 5 marks)

> **Answer:** *A sensor converts a physical, chemical or biological quantity into an electrical signal. Sensors used in IoT can be classified in six ways:*
> 1. ***By measurand:** physical (temperature, pressure, motion, light), chemical (gas, humidity, pH) and biological (glucose, DNA).*
> 2. ***By power requirement:** self-generating sensors produce their own output (thermocouple, piezoelectric, solar cell); others need an external excitation (RTD, thermistor, strain gauge, capacitive).*
> 3. ***By output:** analog (LM35, thermistor) and digital (DHT22, BME280 with I²C/SPI).*
> 4. ***By contact:** contact (thermocouple, soil-moisture probe) and non-contact (IR thermometer, ultrasonic, LiDAR).*
> 5. ***By working principle:** resistive, capacitive, inductive, piezoelectric, optical, acoustic (SAW), electrochemical, thermoelectric, Hall-effect.*
> 6. ***By application:** environmental, healthcare, automotive, agriculture, industrial and consumer electronics.*
>
> *(Draw Fig 2.3.) In IoT, digital, low-power, smart sensors are preferred because they connect directly to microcontrollers and networks.*

---

<a id="u02-t-selection"></a>
<a id="u02-23-selecting-a-sensor-for-a-practical-application-"></a>
## 2.3 Selecting a sensor for a practical application 🟠

**Kid version:** buying shoes. You don't just pick the prettiest pair: you check size (range), comfort (accuracy), price (cost), whether they survive rain (environment) and how long they last (lifetime). Choosing a sensor is the same.

**Mnemonic: "RASS-PIECE"** → **R**ange, **A**ccuracy, **S**ensitivity/resolution, **S**electivity, **P**ower, **I**nterface, **E**nvironment, **C**ost, **E**ndurance (lifetime, drift, response time).

| Factor | Question to ask | Example decision |
|---|---|---|
| **Range** | What minimum and maximum values must it read? | CH₄ up to 5 % → catalytic; up to 100 % → NDIR |
| **Accuracy / resolution** | How close and how fine? | medical thermometer ±0.1 °C → RTD / digital IC, not a cheap thermistor |
| **Sensitivity** | How much output per unit input? | thermistor > RTD for tiny changes |
| **Selectivity** | Will other gases/conditions fool it? | electrochemical CO sensor beats a MOS sensor for CO alone |
| **Response time** | How fast must it react? | gas leak alarm: seconds; soil moisture: minutes is fine |
| **Power** | Battery for years? | capacitive / electrochemical (µW) beat heated MOS (~hundreds of mW) |
| **Interface / output** | Analog or I²C/SPI? Voltage level? | ESP32 project → digital I²C sensor |
| **Environment** | Temperature, humidity, dust, explosion risk, vibration? | mines need **intrinsically safe** (spark-proof) certified sensors |
| **Size & weight** | Wearable or fixed? | MEMS for wearables |
| **Cost** | How many nodes? | 1000-node city network → low-cost sensors + calibration |
| **Lifetime, drift, calibration** | How long before replacement/recalibration? | electrochemical ≈ 2–3 years |

![Fig 2.4: Steps to select a sensor](assets/02_selection.png)

*Fig 2.4: Sensor selection in six steps. Draw as six boxes in a row.*

---

<a id="u02-t-capacitive"></a>
<a id="u02-24-capacitive-sensors-"></a>
## 2.4 Capacitive sensors 🔴

> **Definition:** *A capacitive sensor converts the measurand into a change of **capacitance**, by changing the gap between plates, their overlapping area, or the permittivity of the material between them.*

**Formula (parallel plate):** **C = ε₀ εᵣ A / d**
- ε₀ = 8.854 × 10⁻¹² F/m (permittivity of free space)
- εᵣ = relative permittivity (air ≈ 1, polymers ≈ 3–4, **water ≈ 80**)
- A = overlapping plate area, d = gap between plates

**Kid version:** two metal plates are like two friends holding hands across a table. Bring them closer (d ↓), give them bigger hands (A ↑) or put a "better carpet" between them (εᵣ ↑): they hold more charge, so C goes up.

![Fig 2.5: Three ways to change capacitance](assets/02_capacitive.png)

*Fig 2.5: Change d, A or εᵣ. **Draw this in the exam** for any capacitive-sensor question.*

| Change | Used for |
|---|---|
| **Gap d** | pressure (diaphragm), force, displacement, MEMS accelerometers, microphones |
| **Area A** | angle/position, touch sliders, level (rotating plates) |
| **Permittivity εᵣ** | **humidity**, liquid level, soil moisture, grain moisture |

**Advantages:** very low power (no DC current), high sensitivity, simple structure, works with many materials, small temperature drift, easy to make with MEMS.
**Disadvantages:** small capacitance (pF) → affected by **stray/parasitic capacitance** of cables; needs a **guard/shield** and careful interface electronics (C-to-V or C-to-frequency, [Unit 5](#u05-t-interface)); non-linear when d changes (C ∝ 1/d).

<a id="u02-numerical-capacitive-pressure-sensor"></a>
### Numerical (capacitive pressure sensor)

**Q.** Two plates, area A = 1 cm², gap d = 0.1 mm, air between (εᵣ = 1). Find C. If pressure pushes the gap to 0.09 mm, find the new C and the change.

- A = 1 cm² = 1 × 10⁻⁴ m², d = 0.1 mm = 1 × 10⁻⁴ m
- C₁ = 8.854 × 10⁻¹² × 1 × 10⁻⁴ / 1 × 10⁻⁴ = **8.854 pF**
- C₂ = 8.854 × 10⁻¹² × 1 × 10⁻⁴ / 0.9 × 10⁻⁴ = **9.838 pF**
- ΔC = **+0.984 pF (≈ +11 %)** for a 10 % smaller gap. Note: C rises by 11 %, not 10 %, because C ∝ 1/d is non-linear.

---

<a id="u02-t-resistive"></a>
<a id="u02-25-resistive-sensors-"></a>
## 2.5 Resistive sensors 🔴

**PYQ hit: A-III "Resistive sensors are commonly used to measure: a) Pressure b) Temperature c) Humidity d) All of the above" → (d) All of the above.**

> **Definition:** *A resistive sensor converts the measurand into a change of **electrical resistance**, R = ρL/A, by changing the material's resistivity ρ, its length L or its cross-section A.*

| Resistive sensor | What changes | Measures |
|---|---|---|
| **RTD** (Pt100, Pt1000) | ρ of metal rises with temperature | temperature (−200 to +600 °C), linear |
| **Thermistor** (NTC / PTC) | ρ of semiconductor oxide falls (NTC) or rises (PTC) sharply | temperature (−50 to ~150 °C), very sensitive |
| **Strain gauge** | L ↑, A ↓ when stretched | strain, force, weight (load cell), pressure |
| **Piezoresistive** (silicon) | ρ changes with stress | pressure (MEMS), acceleration |
| **Potentiometer** | sliding contact changes L | position, angle, level |
| **LDR** (CdS) | light frees electrons | light intensity |
| **Resistive humidity** | ions in a hygroscopic film | humidity ([2.8](#u02-t-humidity)) |
| **Chemiresistor (MOS)** | surface reactions change conductivity | toxic gases ([2.9](#u02-t-gas)) |
| **Soil-moisture probe** | water lowers soil resistance | soil moisture |

![Fig 2.6: RTD vs NTC thermistor](assets/02_resistive_temp.png)

*Fig 2.6: An RTD is linear; an NTC thermistor is steep and non-linear. **Draw both curves** on one sketch in a comparison answer.*

<a id="u02-formulas-and-numericals"></a>
### Formulas and numericals

**RTD:** R(T) = R₀ (1 + αT), with α = 0.00385 /°C for platinum (Pt100: R₀ = 100 Ω at 0 °C).
- At 100 °C: R = 100 × (1 + 0.00385 × 100) = **138.5 Ω**.

**NTC thermistor (β-equation):** R(T) = R₀ · e^{β(1/T − 1/T₀)} (T in kelvin).
- 10 kΩ at 25 °C, β = 3950 K. At 50 °C: 1/323.15 − 1/298.15 = −2.595 × 10⁻⁴; × 3950 = −1.025; e^(−1.025) = 0.359 → R = **3.59 kΩ**.
- The resistance more than halves for a 25 °C rise: very sensitive, but non-linear.

**Strain gauge:** gauge factor GF = (ΔR/R) / ε.

![Fig 2.7: Strain gauge](assets/02_strain_gauge.png)

*Fig 2.7: Foil strain gauge with a worked example: 120 Ω, GF = 2, ε = 500 µε → ΔR = 0.12 Ω, which is why a Wheatstone bridge + amplifier is needed (Unit 5).*

| | RTD | NTC thermistor | Thermocouple (for comparison) |
|---|---|---|---|
| Principle | metal resistance | semiconductor resistance | Seebeck voltage (self-generating) |
| Linearity | very good | poor (exponential) | fair |
| Sensitivity | low (0.385 Ω/°C) | very high | low (~41 µV/°C, type K) |
| Range | −200 to 600 °C | −50 to 150 °C | up to ~1250 °C (type K) |
| Cost | high | very low | low |
| Needs supply? | yes | yes | no |

---

<a id="u02-t-pressure"></a>
<a id="u02-26-pressure-sensors-"></a>
## 2.6 Pressure sensors 🔴

**PYQ hit: A-IX "What is the primary function of pressure sensors?" → (c) Measuring force exerted by a fluid.**

> **Definition:** *A pressure sensor measures the **force per unit area** (P = F/A) exerted by a gas or liquid, and converts it into an electrical signal, usually through the bending of a thin diaphragm.*

- **Absolute** (vs vacuum, e.g., barometer, altimeter), **gauge** (vs atmosphere, e.g., tyre pressure), **differential** (difference between two points, e.g., air filter clogging, flow).
- Units: pascal (Pa = N/m²), hPa, bar (10⁵ Pa), psi.

![Fig 2.8: Capacitive and piezoresistive pressure sensors](assets/02_pressure.png)

*Fig 2.8: Two MEMS pressure sensors. **Draw the left one** for a capacitive question and the **right one** for a "silicon / MEMS" question ([Unit 5](#u05-t-silicon)).*

| Type | How it works | Note |
|---|---|---|
| **Capacitive** | diaphragm bends → gap d ↓ → C ↑ | low power, low drift (e.g., weather, medical) |
| **Piezoresistive** | 4 resistors diffused in a silicon diaphragm, in a Wheatstone bridge | most common MEMS type (car MAP sensors, BMP280-type barometers) |
| **Strain-gauge** | metal gauges glued on a diaphragm | industrial, high pressure |
| **Piezoelectric** | crystal gives charge when squeezed | only **changing** pressure (engine knock, blast) |
| **Resonant / SAW** | diaphragm stress changes a resonant frequency | high accuracy; wireless SAW TPMS (tyre pressure) |

IoT uses: smart weather stations, altitude in phones and drones, **tyre pressure monitoring (TPMS)**, water-tank level, pipeline leaks, blood-pressure cuffs.

---

<a id="u02-t-saw"></a>
<a id="u02-27-surface-acoustic-wave-saw-sensors-"></a>
## 2.7 Surface Acoustic Wave (SAW) sensors 🔴🔴

**PYQ hits: A-V "SAW sensors are typically used for:" (gas detection is the classic answer) and C-7a "Explain the working principle of Acoustic Wave based Temperature sensor used in temperature measurement." (8 marks).**

> **Definition:** *A SAW sensor is a device in which an **interdigital transducer (IDT)** on a **piezoelectric substrate** launches an acoustic (sound) wave that travels along the surface. Any change in the measurand (temperature, mass, pressure, gas) changes the wave's **velocity**, and therefore its **frequency, phase or time delay**, which is measured as the sensor output.*

**Kid version:** imagine a ripple running across the skin of a drum. Heat the drum and the skin loosens, so the ripple slows down. If you time the ripple very precisely, you know how hot the drum is. A SAW sensor does this on a crystal chip, with ripples only a few micrometres long, at millions of ripples per second.

<a id="u02-key-ideas-learn-these-words"></a>
### Key ideas (learn these words)

| Word | Meaning |
|---|---|
| **Piezoelectric effect** | squeeze certain crystals → voltage appears; apply voltage → crystal deforms (Curie brothers, 1880) |
| **Substrate** | the crystal chip: **quartz**, **lithium niobate (LiNbO₃)**, **lithium tantalate (LiTaO₃)**, or a thin ZnO/AlN film on silicon |
| **Rayleigh wave** | the surface wave (Lord Rayleigh, 1885); its energy stays within about **one wavelength of the surface**, so anything touching the surface affects it strongly |
| **IDT (interdigital transducer)** | two interlocking metal "combs" on the surface (White & Voltmer, 1965); converts electrical ⇄ acoustic |
| **Delay line** | input IDT and output IDT separated by a path L |
| **Resonator** | one IDT between two reflector gratings; standing wave, very sharp frequency (high Q) |

![Fig 2.9: SAW delay-line sensor](assets/02_saw_device.png)

*Fig 2.9: SAW delay-line sensor. **This is THE diagram for C-7a**: substrate, two IDTs, wave between them, RF in/out, formulas.*

![Fig 2.10: Interdigital transducer](assets/02_idt.png)

*Fig 2.10: IDT geometry. Finger width = gap = λ/4, so one period = λ. Draw it small, beside Fig 2.9.*

<a id="u02-how-it-works-step-by-step"></a>
### How it works (step by step)

1. An RF voltage at frequency f is applied to the **input IDT**.
2. Because the substrate is **piezoelectric**, the alternating electric field between neighbouring fingers squeezes and stretches the crystal surface → a **surface acoustic (Rayleigh) wave** is launched.
3. The wave is strongest when the IDT period matches the wavelength: **f₀ = v / λ** (synchronous frequency).
4. The wave travels along the **delay path L** at velocity v (about 3000–4000 m/s, ~100 000 times slower than light, so a long delay fits on a tiny chip). Delay: **τ = L / v**.
5. At the **output IDT**, the wave squeezes the crystal again, and the piezoelectric effect turns it back into an RF voltage.
6. The **measurand changes v (and L)** → the output's **frequency, phase (φ = 2πf₀L/v) or delay** shifts. Measuring that shift gives the reading.

<a id="u02-the-saw-temperature-sensor-c-7a"></a>
### The SAW temperature sensor (C-7a)

**Why temperature changes the signal:**
- Heat changes the crystal's **elastic constants and density** → the wave velocity v changes.
- Heat also **expands the substrate** → the path L and the IDT period λ grow.
- Result: the time delay changes by the **temperature coefficient of delay (TCD)**:
  **TCD = (1/τ)(dτ/dT) = α − (1/v)(dv/dT)** (α = thermal expansion coefficient)
- and the frequency changes by the **temperature coefficient of frequency, TCF = −TCD**:
  **Δf = TCF × f₀ × ΔT**

**Choice of crystal cut** (this is the clever part):
- **YZ-LiNbO₃**: TCF ≈ **−94 ppm/°C** → large, almost linear change → **good temperature sensor**.
- **ST-cut quartz**: TCF ≈ **0 near room temperature** (parabolic curve) → stable → used for **filters, references, and as the reference line** in gas sensors.

![Fig 2.11: SAW frequency vs temperature and a wireless SAW tag](assets/02_saw_temperature.png)

*Fig 2.11: Left: frequency falls linearly with temperature on LiNbO₃; quartz stays flat. Right: wireless, battery-free SAW temperature tag. **Draw the left graph** in C-7a; add the right one for full marks.*

**Two configurations:**
- **Delay-line oscillator:** the SAW delay line is placed in the feedback loop of an amplifier → it oscillates at a frequency set by v → frequency counter reads temperature.
- **Resonator:** sharper peak (high Q), better resolution.

**Wireless, passive (battery-free) operation:** an antenna is connected to the IDT. A **reader sends a radio pulse** → the IDT turns it into a SAW → **reflectors** at known positions send echoes back → the IDT re-radiates them → the reader measures the **echo delays/phases** → temperature. No battery, no chip electronics on the sensor.

**Advantages:** high sensitivity and resolution, **frequency output** (easy to digitise, noise-resistant), small, rugged, **passive and wireless** possible, works at **high temperatures and on rotating or high-voltage parts** (motor rotors, switchgear busbars, turbines), cheap batch fabrication (photolithography, [Unit 4](#u04-t-photolitho)).
**Limitations:** **cross-sensitivity** (pressure, mass, humidity also shift f), needs RF electronics, substrate cut must be chosen carefully, packaging must avoid strain.

<a id="u02-numerical-saw-temperature-sensor"></a>
### Numerical (SAW temperature sensor)

**Q.** A SAW delay line on YZ-LiNbO₃ (v = 3488 m/s) has IDT period λ = 40 µm and path L = 5 mm. TCF = −94 ppm/°C. Find (i) f₀, (ii) delay τ, (iii) frequency shift for a +50 °C rise, (iv) sensitivity.

- (i) f₀ = v / λ = 3488 / (40 × 10⁻⁶) = **87.2 MHz**
- (ii) τ = L / v = 5 × 10⁻³ / 3488 = **1.43 µs**
- (iii) Δf = TCF × f₀ × ΔT = (−94 × 10⁻⁶) × 87.2 × 10⁶ × 50 = **−409.8 kHz** (frequency falls by about 0.41 MHz)
- (iv) Sensitivity = Δf/ΔT = −94 × 10⁻⁶ × 87.2 × 10⁶ = **−8.2 kHz/°C**. A counter that resolves 100 Hz can resolve about **0.01 °C**.

<a id="u02-saw-for-other-measurands-a-v"></a>
### SAW for other measurands (A-V)

| Measurand | What changes v | Note |
|---|---|---|
| **Gas / vapour** (classic use, Wohltjen 1979) | a **selective film** (polymer, metal oxide, Pd for H₂) on the path absorbs gas → **mass loading** and film stiffness/conductivity change → v ↓ | Δf ∝ −f₀² × (mass per area): higher f₀ = more sensitive. A **dual delay line** (coated + uncoated reference) cancels temperature. |
| **Humidity** | hygroscopic film absorbs water → mass ↑ | |
| **Pressure** | thin substrate bends → strain changes v | wireless **TPMS** (tyre pressure) |
| **Temperature** | substrate itself | above |
| **Torque / strain** | strain on the shaft | wireless sensors on rotating shafts |

> 🧠 **Memory trick: "SAW = Sound Across Wafer".** Everything changes the **speed of the sound** → speed changes the **frequency** → frequency is the reading.

---

<a id="u02-t-humidity"></a>
<a id="u02-28-humidity-sensors-"></a>
## 2.8 Humidity sensors 🔴

**PYQ hit: C-7b "Explain the working principle of Humidity type sensors used in IoT applications." (7 marks).**

> **Definition:** *A humidity sensor measures the amount of water vapour in air, usually as **relative humidity (RH)**: RH = (actual vapour pressure p_v / saturation vapour pressure p_s at that temperature) × 100 %.*

- **Absolute humidity** = grams of water per m³ of air.
- **Dew point** = temperature at which the air becomes saturated (RH = 100 %) and water condenses.

**Numerical:** p_v = 1.6 kPa, p_s at 25 °C = 3.17 kPa → RH = 1.6/3.17 × 100 = **50.5 %**.

**Kid version:** a humidity sensor has a **sponge-like layer**. Damp air → the sponge drinks water → its electrical property changes: it stores more charge (capacitive) or conducts more easily (resistive).

![Fig 2.12: Capacitive humidity sensor and response curves](assets/02_humidity.png)

*Fig 2.12: Left: capacitive humidity sensor cross-section. Middle: C rises linearly with RH. Right: a resistive sensor's impedance falls exponentially. **Draw the cross-section + one curve** in C-7b.*

<a id="u02-type-1-capacitive-humidity-sensor-most-common-dht22-sht3x-hih-series"></a>
### Type 1: Capacitive humidity sensor (most common: DHT22, SHT3x, HIH-series)

- **Structure:** substrate → bottom electrode → **hygroscopic dielectric** (polyimide polymer, cellulose acetate, or **porous Al₂O₃ made by anodization**, [Unit 4](#u04-t-anodization)) → **thin porous top electrode** that lets water vapour through. Often made as **interdigitated electrodes (IDE)** with the film on top.
- **Principle:** the film absorbs water molecules in proportion to RH. Water has **εᵣ ≈ 80**; the polymer has εᵣ ≈ 3–4. So more water → εᵣ of the film ↑ → **C ↑** (C = ε₀εᵣA/d).
- **Output:** capacitance changes almost **linearly** with RH (0–100 %), read by a C-to-frequency or C-to-digital circuit.
- **Pros:** linear, wide range (0–100 % RH), low power, low temperature dependence, long life. **Cons:** small signal (pF), needs good electronics; can drift after long exposure to very high humidity or chemicals.

**Worked number:** polyimide film, A = 4 mm², d = 1 µm. If εᵣ rises from 3.5 (dry) to 3.8 (humid): C goes from 8.854×10⁻¹² × 3.5 × 4×10⁻⁶ / 10⁻⁶ = **124 pF** to **134.6 pF**.

<a id="u02-type-2-resistive-impedance-humidity-sensor-dht11-type"></a>
### Type 2: Resistive (impedance) humidity sensor (DHT11-type)

- **Structure:** interdigitated electrodes covered with a hygroscopic **conductive** film: salts (LiCl), conductive polymers, or ceramic metal oxides.
- **Principle:** absorbed water lets **ions move** (and water forms conducting paths) → resistance **falls exponentially** as RH rises (e.g., MΩ at 20 % RH to kΩ at 90 % RH).
- **Must use AC excitation** (not DC): DC would polarise and electrolyse the film.
- **Pros:** cheap, simple, interchangeable. **Cons:** non-linear (needs a log/lookup table), poor at very low RH, temperature-dependent, less accurate.

<a id="u02-type-3-other-humidity-sensors-one-line-each"></a>
### Type 3: Other humidity sensors (one line each)
- **Thermal-conductivity** sensor: two thermistors, one sealed in dry nitrogen, one exposed; humid air conducts heat differently → **absolute humidity**.
- **Gravimetric (QCM / SAW)**: hygroscopic film on a crystal; absorbed water adds mass → frequency falls ([2.7](#u02-t-saw)).
- **Chilled-mirror (optical) dew-point hygrometer**: cools a mirror until dew forms; the most accurate, used as a **reference** for calibration.
- **CPE / phase-angle sensor**: the **phase angle** of a γ-Al₂O₃ film on interdigitated electrodes changes with RH ([Unit 3, CPE](#u03-t-cpe)).

| | Capacitive | Resistive |
|---|---|---|
| Measured change | capacitance ↑ with RH | resistance ↓ with RH |
| Response | ~linear | exponential |
| Range | 0–100 % RH | ~20–90 % RH |
| Accuracy | ±2–3 % RH | ±5 % RH |
| Excitation | AC (C measurement) | AC (to avoid polarisation) |
| Example | DHT22, SHT31, BME280 | DHT11 |

**IoT uses:** smart homes (HVAC), greenhouses, grain and medicine storage, museums, data centres, weather stations, breath monitoring in wearables.

> 📝 **Exam tip (C-7b, 7 marks):** define RH (+ formula) → capacitive (diagram + C = ε₀εᵣA/d + why water raises εᵣ) → resistive (IDE + exponential curve + AC) → small comparison table → 2 IoT uses.

---

<a id="u02-t-gas"></a>
<a id="u02-29-toxic-gas-sensors-"></a>
## 2.9 Toxic-gas sensors 🔴

**PYQ hits: C-11b "What types of sensors are used to detect those (coal-mine gases)?" and C-11c "How is toxic gas detected using sensors in coal mines?" (5 + 5 marks).** The gases themselves are in [Unit 1](#u01-t-coalmine).

<a id="u02-which-sensor-for-which-gas-c-11b-table"></a>
### Which sensor for which gas (C-11b table)

| Gas | Best sensor | Also used |
|---|---|---|
| **CH₄** (methane) | **catalytic bead (pellistor)** for 0–5 % (0–100 % LEL); **NDIR** for 0–100 % | MOS (low cost), laser (TDLAS) |
| **CO** | **electrochemical** | MOS (SnO₂), SAW |
| **CO₂** | **NDIR** | – |
| **H₂S** | **electrochemical** | MOS |
| **NO₂, SO₂** | **electrochemical** | MOS |
| **O₂** (deficiency) | **electrochemical (galvanic)** | paramagnetic, zirconia |
| **H₂** | catalytic bead, MOS | SAW with palladium film |

**Mnemonic: "Methane goes to CAtalytic, CO₂ goes to IR, the rest go to ELECTRO"** (CAT-IR-ELECTRO).

<a id="u02-a-metal-oxide-semiconductor-mos--chemiresistor-sensor"></a>
### (a) Metal-oxide semiconductor (MOS / chemiresistor) sensor

![Fig 2.13: MOS gas sensor mechanism](assets/02_mos_gas.png)

*Fig 2.13: SnO₂ grains in air (thick depletion layer, high R) and in CO (thin layer, low R). **Draw two rows of circles** with "O⁻" around them.*

1. A thin/thick film of **n-type SnO₂** (also ZnO, WO₃) on a ceramic substrate is **heated to 200–400 °C** by a built-in heater.
2. **In clean air**, oxygen adsorbs on the grain surfaces and **traps electrons** (as O₂⁻ / O⁻). An electron-poor **depletion layer** forms at grain boundaries → high barrier → **high resistance Rₐ**.
3. **A reducing gas** (CO, CH₄, H₂, alcohol) reacts with surface oxygen: **CO + O⁻ → CO₂ + e⁻**. Electrons return to the grain → barrier falls → **resistance drops to R_g**.
4. **Sensitivity S = Rₐ / R_g.** Oxidising gases (NO₂, O₃) do the opposite (R rises).
- Examples: Figaro TGS series (invented by **Naoyoshi Taguchi, Japan, 1960s**); hobby **MQ-2** (LPG, smoke), **MQ-4** (methane), **MQ-7** (CO), **MQ-135** (air quality).
- **Pros:** cheap, sensitive, long life. **Cons:** **poor selectivity** (reacts to many gases), needs heater power, affected by humidity, drifts.

<a id="u02-b-catalytic-bead-pellistor-the-methane-workhorse"></a>
### (b) Catalytic bead (pellistor): the methane workhorse

![Fig 2.14: Catalytic bead in a Wheatstone bridge](assets/02_pellistor.png)

*Fig 2.14: Active and compensator beads in a Wheatstone bridge. **Draw this for CH₄ in C-11c.***

1. A tiny **platinum coil** inside a ceramic (alumina) **bead coated with a catalyst** (Pd/Pt) is heated to about 450 °C.
2. Methane touching the hot bead **burns without flame**: CH₄ + 2O₂ → CO₂ + 2H₂O + heat.
3. The bead gets hotter → Pt coil **resistance rises**.
4. A second, **inactive "compensator" bead** (no catalyst) sits in the other arm of a **Wheatstone bridge** to cancel ambient temperature and humidity.
5. Bridge **output voltage ∝ methane concentration**, read as **% LEL** (lower explosive limit; 100 % LEL of CH₄ ≈ 5 % by volume, so a 1 % alarm = 20 % LEL).
- **Limits:** needs oxygen; **poisoned** by silicones and lead, inhibited by H₂S; ambiguous above the LEL → combine with **NDIR**.

<a id="u02-c-electrochemical-sensor-co-h₂s-no₂-so₂-o₂"></a>
### (c) Electrochemical sensor: CO, H₂S, NO₂, SO₂, O₂

![Fig 2.15: Electrochemical gas sensor](assets/02_electrochemical.png)

*Fig 2.15: Three-electrode electrochemical cell. **Draw this for CO / H₂S.***

1. Gas diffuses through a **capillary/membrane** into the cell.
2. At the **working (sensing) electrode** it is oxidised or reduced: CO + H₂O → CO₂ + 2H⁺ + 2e⁻.
3. The **counter electrode** completes the reaction (½O₂ + 2H⁺ + 2e⁻ → H₂O); the **reference electrode** keeps the working electrode at a fixed potential (via a **potentiostat**).
4. The **current** (nA–µA) is **proportional to gas concentration**; a transimpedance amplifier turns it into a voltage ([Unit 5](#u05-t-interface)).
- **Pros:** **selective, linear, very low power**, ppm-level sensitivity. **Cons:** limited life (2–3 years), electrolyte can dry out, needs calibration.
- **O₂ sensor (galvanic):** a lead anode is consumed; current ∝ O₂ partial pressure.

<a id="u02-d-ndir-non-dispersive-infrared-sensor-co₂-and-ch₄"></a>
### (d) NDIR (non-dispersive infrared) sensor: CO₂ and CH₄

![Fig 2.16: NDIR sensor](assets/02_ndir.png)

*Fig 2.16: IR lamp → gas chamber → filters → detectors. **Draw this for CO₂ / high-range CH₄.***

1. An IR lamp shines through a chamber containing the sample.
2. Each gas absorbs its own wavelength: **CO₂ ≈ 4.26 µm, CH₄ ≈ 3.3 µm**.
3. A filter passes only that wavelength to the detector; more gas → less light (**Beer–Lambert: I = I₀ e^(−εcl)**).
4. A **reference channel** (non-absorbed wavelength, e.g., 3.9 µm) cancels lamp ageing and dirt.
- **Pros:** no oxygen needed, **not poisoned**, stable, full 0–100 % range. **Cons:** costlier, larger, more power than electrochemical.

<a id="u02-e-saw-gas-sensor"></a>
### (e) SAW gas sensor
Selective film on a SAW delay line → absorbed gas changes mass → frequency shift ([2.7](#u02-t-saw)). Very sensitive (ppb); still mostly research/special use.

<a id="u02-comparison-table-draw-in-c-11b"></a>
### Comparison table (draw in C-11b)

| | MOS | Catalytic | Electrochemical | NDIR | SAW |
|---|---|---|---|---|---|
| Output | resistance | bridge voltage | current | light intensity | frequency |
| Gases | many (reducing) | combustibles (CH₄, H₂) | toxic (CO, H₂S, NO₂, SO₂), O₂ | CO₂, CH₄, hydrocarbons | many (with film) |
| Selectivity | poor | medium | **good** | **very good** | depends on film |
| Power | high (heater) | high (heater) | **very low** | medium | medium |
| Life | 5–10 y | 3–5 y | 2–3 y | 10+ y | long |
| Weak point | humidity, drift | poisoning, needs O₂ | ageing | cost | cross-sensitivity |

---

<a id="u02-unit-2-15-mark-answer-skeletons-match-c-7-and-c-11-of-2024-25"></a>
## Unit 2: 15-mark answer skeletons (match C-7 and C-11 of 2024-25)

| Question | Headings | Draw |
|---|---|---|
| C-7a SAW temperature sensor [8] | definition → piezoelectric + IDT → working steps → f₀ = v/λ, τ = L/v → why T changes v (TCD/TCF) → LiNbO₃ vs quartz → delay line / resonator / wireless → pros & cons → numerical | **Fig 2.9**, Fig 2.11 |
| C-7b Humidity sensors [7] | RH definition + formula → capacitive (structure, εᵣ of water, linear) → resistive (IDE, ions, exponential, AC) → table → uses | **Fig 2.12** |
| C-11b Sensors for mine gases [5] | gas → sensor table + one line on each principle | table |
| C-11c How gas is detected [5] | one sensor principle (catalytic or electrochemical) + the system chain ([Unit 1, Fig 1.8](#u01-t-minesystem)) | **Fig 2.14** or 2.14 + Fig 1.8 |

Full answers: [PYQ 2024-25, Q7](#pyq-q7) and [Q11](#pyq-q11).

---

<a id="u02-likely-mcqs-unit-2"></a>
## Likely MCQs (Unit 2)

1. A capacitive humidity sensor works because water has a high: (a) resistivity (b) permittivity (c) density (d) viscosity
2. The comb-like electrodes of a SAW device are called: (a) IDT (b) MEMS (c) TEDS (d) CPE
3. SAW frequency f₀ equals: (a) vλ (b) v/λ (c) λ/v (d) 1/vλ
4. Which crystal cut gives near-zero temperature coefficient in SAW devices? (a) YZ-LiNbO₃ (b) ST-cut quartz (c) LiTaO₃ (d) ZnO
5. The best sensor for 0–100 % CO₂ is: (a) MOS (b) catalytic (c) NDIR (d) thermistor
6. In an n-type SnO₂ sensor, CO makes the resistance: (a) increase (b) decrease (c) stay constant (d) oscillate
7. Pt100 means: (a) 100 Ω at 0 °C (b) 100 °C maximum (c) 100 kΩ (d) platinum 100 % pure
8. Gauge factor of a metal-foil strain gauge is about: (a) 0.02 (b) 2 (c) 200 (d) 2000
9. A resistive humidity sensor is excited with AC to avoid: (a) heating (b) polarisation (c) magnetism (d) noise
10. Which is a self-generating sensor? (a) RTD (b) thermistor (c) thermocouple (d) strain gauge

<details><summary>Answers</summary>

1-b, 2-a, 3-b, 4-b, 5-c, 6-b, 7-a, 8-b, 9-b, 10-c
</details>

<a id="u02-quick-quiz-write-23-lines-each"></a>
## Quick quiz (write 2–3 lines each)

1. Name the three quantities you can change in a capacitive sensor and one application of each.
2. Why is the SAW wave so sensitive to anything on the surface?
3. A SAW device has v = 3158 m/s and λ = 20 µm. Find f₀.
4. Why does a pellistor need a compensator bead?
5. An NTC thermistor reads 10 kΩ at 25 °C (β = 3950 K). Is its resistance at 0 °C higher or lower? Why?

<details><summary>Answers</summary>

1. Gap d (pressure), area A (position/touch), permittivity εᵣ (humidity).
2. A Rayleigh wave's energy stays within about one wavelength of the surface, so mass, temperature or stress at the surface changes its velocity.
3. f₀ = 3158 / 20×10⁻⁶ = **157.9 MHz**.
4. To cancel changes in ambient temperature and humidity, so only the heat of burning gas unbalances the bridge.
5. **Higher** (about 33.6 kΩ): NTC resistance falls as temperature rises, so it rises as temperature falls.
</details>

<a id="u02-pyqs-from-this-unit"></a>
## PYQs from this unit

| Question | Marks | Solution |
|---|---|---|
| Resistive sensors are used to measure… (A-III) | 1 | [Solved](#pyq-q1) |
| SAW sensors are typically used for… (A-V) | 1 | [Solved](#pyq-q1) |
| Primary function of pressure sensors (A-IX) | 1 | [Solved](#pyq-q1) |
| Classify sensors used in IoT (B-3) | 5 | [Solved](#pyq-q3) |
| Acoustic-wave temperature sensor (C-7a) | 8 | [Solved](#pyq-q7) |
| Humidity sensors (C-7b) | 7 | [Solved](#pyq-q7) |
| Sensors for coal-mine gases (C-11b) | 5 | [Solved](#pyq-q11) |
| How toxic gas is detected (C-11c) | 5 | [Solved](#pyq-q11) |


---

<a id="u03-start"></a>

<a id="u03-unit-3--sensor-characteristics-constant-phase-impedance-impedance-spectroscopy-smart-sensors"></a>
# Unit 3 · Sensor Characteristics, Constant Phase Impedance, Impedance Spectroscopy, Smart Sensors

[⬅ Unit 2](#u02-start) · [README](#readme-start) · [Next: Unit 4 ➡](#u04-start)

**Syllabus (11 L):** Important characteristics of sensors: determination of the characteristics. Fractional-order element: constant phase impedance for sensing applications such as humidity, water quality, milk quality. Impedance spectroscopy: equivalent circuit of sensors and modelling of sensors. Importance and adoption of smart sensors.

**PYQ hits: 6 questions, 23 marks (2024-25): A-IV (sensitivity), A-X (fractional order = constant phase impedance), A-XI (adoption of smart sensors), B-4 (importance of smart sensors, 5), C-10a (equivalent circuit, 8), C-10b (impedance spectroscopy, 7).**
🔴 **The largest unit by lecture hours (11 L).** C-10 is a full 15-mark question; CPE got only 1 mark, so a long CPE question next time is quite likely.

| Topic | Tier | PYQ hits |
|---|---|---|
| [3.1 Static characteristics](#u03-t-static) | 🟠 | A-IV |
| [3.2 Dynamic characteristics](#u03-t-dynamic) | 🟠 | – |
| [3.3 Determining the characteristics: calibration (+ numericals)](#u03-t-determine) | 🟠 | syllabus line |
| [3.4 Fractional-order element: constant phase impedance (CPE)](#u03-t-cpe) | 🟠 (likely long Q) | A-X |
| [3.5 Impedance spectroscopy](#u03-t-eis) | 🔴 | C-10b (7) |
| [3.6 Equivalent circuits and modelling of sensors](#u03-t-equiv) | 🔴 | C-10a (8) |
| [3.7 Importance and adoption of smart sensors](#u03-t-smart) | 🔴 | A-XI, B-4 (5) |

<!-- fig 03_mindmap | Fig 3.1: Unit 3 mind map -->
![Fig 3.1: Unit 3 mind map](assets/03_mindmap.png)

*Fig 3.1: Unit 3 mind map*

<details><summary>Mermaid source (03_mindmap)</summary>

```mermaid
mindmap
  root((Unit 3))
    Characteristics
      Static accuracy sensitivity
      Linearity hysteresis drift
      Dynamic response time
      Calibration
    CPE
      Z equals 1 over Q jw power n
      Constant phase angle
      Humidity water milk
    Impedance spectroscopy
      AC sweep
      Nyquist and Bode
      CNLS fitting
    Equivalent circuit
      Rs R C
      Randles
      BVD for SAW
    Smart sensors
      Importance
      Adoption drivers
      Barriers
```

</details>
<!-- /fig -->

---

<a id="u03-t-static"></a>
<a id="u03-31-static-characteristics-"></a>
## 3.1 Static characteristics 🟠

**PYQ hit: A-IV "Which of the following is a key characteristic of sensors? a) Sensitivity b) Cost c) Brand d) Color" → (a) Sensitivity.**

> **Definition:** *Static characteristics describe how a sensor's output relates to its input when the input is **steady** (not changing with time). Dynamic characteristics describe how the output follows an input that **changes with time**.*

**Kid version:** imagine a weighing scale. **Static** questions: does it show 50 kg when you weigh 50 kg? Does it show the same number every time? **Dynamic** questions: when you step on it, how quickly does the needle settle?

![Fig 3.2: Accuracy vs precision](assets/03_accuracy_precision.png)

*Fig 3.2: Four dartboards. **Draw this** whenever "accuracy and precision" is asked; it's the fastest way to show the difference.*

![Fig 3.3: Sensitivity, linearity, hysteresis, offset and drift](assets/03_static_characteristics.png)

*Fig 3.3: The four graphs every characteristics answer needs. **Draw the hysteresis loop and the non-linearity curve** at least.*

| Characteristic | Meaning (one line) | Example / formula |
|---|---|---|
| **Accuracy** | how close the reading is to the **true value** | ±0.5 °C; error = measured − true |
| **Precision (repeatability)** | how close repeated readings are **to each other** (same conditions) | 25.1, 25.1, 25.2 °C |
| **Reproducibility** | same as precision but under changed conditions (another day, operator, lab) | |
| **Sensitivity** | change in output per unit change in input = **slope** of the curve | S = Δoutput / Δinput (e.g., 10 mV/°C for LM35) |
| **Resolution** | smallest input change that gives a **detectable** output change | 0.01 °C |
| **Range / span** | min to max input it can measure / max − min | −40 to 125 °C; span 165 °C |
| **Linearity (non-linearity)** | how close the curve is to a straight line; max deviation as % of full scale | 1.6 % FS |
| **Hysteresis** | different output for the same input depending on whether input is rising or falling | (max up–down difference) / FS × 100 % |
| **Offset (zero error)** | output when the input is zero (should be zero) | 2 mV at 0 °C |
| **Drift** | slow change of output with time (or temperature) for a constant input | 0.1 % per year |
| **Threshold / dead band** | smallest input at which output **starts** to change / range with no output change | |
| **Selectivity** | responds only to the target, not to interfering quantities (key for gas sensors) | CO sensor ignoring H₂ |
| **Stability** | keeps the same characteristics over long time | |
| **Noise** | random fluctuations in output | µV rms |

**Mnemonic: "A PRS LHO DTSS"** → "**A P**oor **R**ich **S**tudent **L**oves **H**ot **O**melettes, **D**rinks **T**ea, **S**leeps **S**oundly": Accuracy, Precision, Resolution, Sensitivity, Linearity, Hysteresis, Offset, Drift, Threshold, Selectivity, Stability.

> 📝 **Accuracy vs resolution trap:** a thermometer showing 25.37 °C (fine resolution) can still be 2 °C wrong (poor accuracy). Resolution is about *how finely* it reads; accuracy is about *how truly* it reads.

---

<a id="u03-t-dynamic"></a>
<a id="u03-32-dynamic-characteristics-"></a>
## 3.2 Dynamic characteristics 🟠

Most sensors behave like a **first-order system** (e.g., a thermometer must warm up): output = final value × (1 − e^(−t/τ)).

![Fig 3.4: Step response and gas-sensor response/recovery](assets/03_dynamic_response.png)

*Fig 3.4: Left: first-order step response with τ, t₉₀. Right: a gas sensor's response and recovery time. **Draw the left curve** with the 63.2 % point marked.*

| Characteristic | Meaning |
|---|---|
| **Time constant τ** | time to reach **63.2 %** of the final change (first-order sensor) |
| **Response time (t₉₀)** | time to reach 90 % of the final value = **2.303 τ** for first order |
| **Rise time** | time from 10 % to 90 % of the final value |
| **Settling time** | time to stay within a band (e.g., ±2 %) of the final value |
| **Recovery time** | (gas/humidity sensors) time to return to the baseline after the gas is removed |
| **Dynamic error / lag** | difference between true and indicated value while the input changes |
| **Frequency response / bandwidth** | range of input frequencies the sensor follows faithfully |
| **Overshoot** | (second-order sensors, e.g., accelerometers) output goes past the final value before settling |

**Numerical:** a humidity sensor has τ = 4 s. Find t₉₀ and the reading 4 s after RH jumps from 30 % to 70 %.
- t₉₀ = 2.303 × 4 = **9.2 s**
- At t = τ = 4 s: change = 0.632 × (70 − 30) = 25.3 % → reading = 30 + 25.3 = **55.3 % RH**

---

<a id="u03-t-determine"></a>
<a id="u03-33-determining-the-characteristics-calibration-"></a>
## 3.3 Determining the characteristics: calibration 🟠

> **Definition:** *Calibration is the process of applying **known, traceable reference inputs** to a sensor, recording its outputs, and finding the relationship (calibration curve) and errors (sensitivity, linearity, hysteresis, repeatability, drift).*

![Fig 3.5: How sensor characteristics are determined](assets/03_calibration_flow.png)

*Fig 3.5: Calibration steps. **Draw as a 7-box flow** in a "determination of characteristics" answer.*

<a id="u03-how-each-characteristic-is-found"></a>
### How each characteristic is found

| Characteristic | Test |
|---|---|
| Sensitivity, offset | apply several known inputs; **slope** and **intercept** of the least-squares line |
| Linearity | max deviation of readings from the fitted line ÷ full-scale output × 100 % |
| Hysteresis | readings with input **increasing**, then **decreasing**; max difference ÷ FS × 100 % |
| Repeatability | repeat the same input many times; standard deviation |
| Accuracy | compare with a better **reference instrument** (traceable to national standards, e.g., NPL India) |
| Resolution / threshold | increase the input in tiny steps until the output changes |
| Response & recovery time | apply a **step** (switch gas on/off, move sensor between two chambers) and time 10 %→90 % |
| Drift / stability | keep the input constant for days–months, log output |
| Selectivity | expose to interfering gases / quantities one by one |
| Temperature effect | repeat the calibration at several temperatures |

**Reference inputs used in practice:**
- **Humidity:** sealed jars over **saturated salt solutions**, each fixing a known RH at 25 °C: LiCl ≈ 11 %, MgCl₂ ≈ 33 %, Mg(NO₃)₂ ≈ 53 %, NaCl ≈ 75 %, KCl ≈ 84 %, K₂SO₄ ≈ 97 % RH; or a two-pressure humidity generator; reference = chilled-mirror hygrometer.
- **Gas:** certified gas cylinders diluted with clean air by **mass-flow controllers**.
- **Temperature:** stirred oil/water bath or dry-block calibrator with a reference platinum thermometer.
- **Pressure:** dead-weight tester.

<a id="u03-numerical-calibration-of-a-humidity-sensor"></a>
### Numerical: calibration of a humidity sensor

| RH (%) | 0 | 20 | 40 | 60 | 80 | 100 |
|---|---|---|---|---|---|---|
| C, RH going up (pF) | 124.0 | 126.2 | 128.3 | 130.6 | 132.5 | 134.6 |
| C, RH coming down (pF) | 124.2 | 126.5 | 128.7 | 130.9 | 132.7 | 134.6 |

![Fig 3.6: Calibration curve](assets/03_calibration.png)

*Fig 3.6: Calibration data with the least-squares line.*

**(i) Sensitivity by least squares** (on the "up" data): slope m = [nΣxy − ΣxΣy] / [nΣx² − (Σx)²]
- n = 6, Σx = 300, Σy = 776.2, Σxy = 39 552, Σx² = 22 000
- m = (6 × 39 552 − 300 × 776.2) / (6 × 22 000 − 300²) = (237 312 − 232 860) / (132 000 − 90 000) = 4452 / 42 000 = **0.106 pF/%RH**
- intercept c = (Σy − mΣx)/n = (776.2 − 0.106 × 300)/6 = 744.4/6 = **124.07 pF**

**(ii) Non-linearity:** largest deviation from the line is at 60 % RH: 130.6 − (0.106 × 60 + 124.07) = 130.6 − 130.43 = 0.17 pF. Full-scale output = 0.106 × 100 = 10.6 pF → **0.17/10.6 × 100 = 1.6 % FS**.

**(iii) Hysteresis:** largest up–down difference = 128.7 − 128.3 = 0.4 pF at 40 % RH → **0.4/10.6 × 100 = 3.8 % FS**.

> 📝 **Exam tip:** you don't need the long sums in the exam; showing the formula + the slope from two points ((134.6 − 124.0)/100 = 0.106 pF/%RH) is accepted for "sensitivity".

---

<a id="u03-t-cpe"></a>
<a id="u03-34-fractional-order-element-constant-phase-impedance-cpe-"></a>
## 3.4 Fractional-order element: constant phase impedance (CPE) 🟠

**PYQ hit: A-X "What does fractional-order element refer to in sensor design?" → (b) Constant phase impedance.**

<a id="u03-first-the-idea-of-phase"></a>
### First, the idea of "phase"
In AC, a **resistor's** current is in step with the voltage (phase 0°). An **ideal capacitor's** current leads by 90° (impedance phase **−90°**). Real sensor electrodes (rough, porous, coated with films) behave **in between**: the phase is, say, −70°, and it stays **the same at every frequency**. That "in-between, constant-phase" element is the **CPE**.

> **Definition:** *A **fractional-order element (FOE)**, also called a **constant phase element (CPE)** or "fractance", is a circuit element whose impedance is*
> ***Z_CPE = 1 / [Q (jω)ⁿ]**,  with 0 ≤ n ≤ 1,*
> *so its **phase angle is constant, θ = −n × 90°**, independent of frequency. It is called "fractional-order" because ωⁿ with a fractional n comes from a **fractional derivative** (calculus of non-integer order).*

- **Q** = CPE coefficient (units F·sⁿ⁻¹, "pseudo-capacitance")
- **n** (also written α) = fractional order / exponent

| n | Behaves like | Phase |
|---|---|---|
| 0 | pure resistor (R = 1/Q) | 0° |
| 0.5 | **Warburg** (diffusion) element | −45° |
| 0 < n < 1 | **CPE**: "leaky / imperfect capacitor" | −n × 90° |
| 1 | ideal capacitor (C = Q) | −90° |

**Kid version:** a resistor is a straight road (no delay), a capacitor is a full U-turn (90° delay). A CPE is a road that always turns by the **same angle**, however fast you drive. Sensor scientists measure that angle; if the liquid or air changes, the angle changes.

![Fig 3.7: CPE phase and magnitude vs frequency](assets/03_cpe_phase.png)

*Fig 3.7: Left: CPE phase is a flat line at −n × 90°. Right: |Z| falls with slope −n on a log-log plot. **Draw the left graph** in any CPE answer.*

![Fig 3.8: Nyquist plot of R parallel CPE](assets/03_cpe_nyquist.png)

*Fig 3.8: R in parallel with a CPE gives a **depressed semicircle**: the lower n, the flatter it gets. **Draw this** next to Fig 3.7.*

<a id="u03-why-do-real-sensors-show-cpe-behaviour"></a>
### Why do real sensors show CPE behaviour?
- **Surface roughness and porosity** of electrodes and sensing films.
- **Non-uniform current distribution** across the electrode.
- **Distribution of relaxation times**: many tiny RC paths with different time constants (e.g., in a porous film) add up to a CPE.
- **Ion diffusion** (n = 0.5, Warburg).
- **Distributed RC structures** (a resistive film on a dielectric layer): researchers have built fractional-order elements on purpose by coating electrodes with polymer films.

<a id="u03-using-the-cpe-for-sensing"></a>
### Using the CPE for sensing
The trick: one measurement at one frequency gives the **phase angle θ = −n·90°** and **|Z| = 1/(Q ωⁿ)**. When the medium changes, **Q and n change**, so **θ** (and |Z|) becomes the sensor output. Phase is attractive because it is **independent of frequency** and less sensitive to electrode area and amplitude drift.

![Fig 3.9: CPE sensing applications](assets/03_cpe_apps.png)

*Fig 3.9: Humidity, water quality, milk quality. **Draw three boxes** in a CPE-applications answer.*

| Application | What happens | Output |
|---|---|---|
| **Humidity** | a porous **γ-Al₂O₃** (alumina) film on interdigitated electrodes absorbs water; reported phase is close to −90° at very low RH and its magnitude **falls as RH rises** (more conduction) | phase angle (also n, Q) |
| **Water quality** | dissolved ions (salts, hardness, some pollutants) change conductivity and the electrode–water interface → Q and n change | phase / |Z| at a fixed frequency |
| **Milk quality** | milk is an emulsion (fat, protein, lactose, salts in water); **added water** lowers ions, **urea/salt/detergent** adulteration changes conductivity, **fat content** changes the dielectric part, **spoilage** (lactose → lactic acid) raises conductivity → CPE parameters shift | phase angle, Q, n vs reference milk |
| Others (research) | soil moisture, liquid level, fruit ripeness, bio-tissue | |

**Advantages of CPE sensing:** simple and cheap (two electrodes + AC source), single-frequency measurement possible, phase output is robust, works on liquids directly (no chemicals), can be made portable for dairy/water testing in villages.
**Limitations:** many factors (temperature, electrode fouling) change Q and n, so it needs temperature compensation, cleaning and calibration against reference samples; selectivity is limited (it tells "something changed", not always exactly what).

<a id="u03-numerical-cpe"></a>
### Numerical (CPE)

**Q.** A CPE has Q = 1 × 10⁻⁶ F·sⁿ⁻¹ and n = 0.8. Find |Z|, phase and Z′, Z″ at f = 1 kHz.
- ω = 2π × 1000 = 6283.2 rad/s
- ωⁿ = 6283.2^0.8 = e^(0.8 × ln 6283.2) = e^(0.8 × 8.746) = e^(6.997) = 1092.6
- |Z| = 1/(Q ωⁿ) = 1/(10⁻⁶ × 1092.6) = **915 Ω**
- θ = −n × 90° = **−72°** (at every frequency!)
- Z′ = |Z| cos 72° = 915 × 0.309 = **283 Ω**; Z″ = −|Z| sin 72° = −915 × 0.951 = **−870 Ω**

**Bonus (equivalent capacitance):** for R ‖ CPE, the effective capacitance can be estimated as C_eff = Q^(1/n) · R^((1−n)/n) (Hsu–Mansfeld formula). With R = 1 kΩ: C_eff = (10⁻⁶)^1.25 × 1000^0.25 = 3.16×10⁻⁸ × 5.62 = **0.18 µF**.

---

<a id="u03-t-eis"></a>
<a id="u03-35-impedance-spectroscopy-"></a>
## 3.5 Impedance spectroscopy 🔴

**PYQ hit: C-10b "Describe impedance spectroscopy and its significance in sensor modeling." (7 marks).**

> **Definition:** *Impedance spectroscopy (electrochemical impedance spectroscopy, EIS) is a technique in which a **small AC voltage** (typically 5–10 mV) is applied to a sensor over a **wide range of frequencies** (from mHz–Hz up to MHz), the resulting current is measured, and the complex impedance **Z(ω) = V(ω)/I(ω) = Z′ + jZ″** is calculated at each frequency. The spectrum is then **fitted to an equivalent-circuit model** to understand and quantify the processes inside the sensor.*

**Kid version:** a doctor taps your knee with small taps at different speeds and watches how you react. EIS "taps" the sensor gently at hundreds of frequencies. Slow taps (low f) reach deep processes (ions moving to electrodes); fast taps (high f) only feel the quick ones (the film itself). The pattern of reactions tells what's inside.

![Fig 3.10: Impedance spectroscopy set-up](assets/03_eis_setup.png)

*Fig 3.10: The five steps of an EIS measurement. **Draw this block diagram in C-10b.***

<a id="u03-procedure"></a>
### Procedure
1. Connect the sensor (two or three electrodes) to an **impedance analyser / LCR meter / potentiostat with a frequency-response analyser (FRA)**.
2. Apply a **small sinusoidal voltage**, small enough that the sensor behaves **linearly** (and is not disturbed).
3. **Sweep the frequency** (e.g., 10 points per decade from 0.1 Hz to 1 MHz).
4. At each frequency, measure the **amplitude ratio |Z| = V₀/I₀** and the **phase shift θ** between V and I.
5. Plot the data:
   - **Nyquist plot:** −Z″ (y-axis) vs Z′ (x-axis), one point per frequency.
   - **Bode plot:** |Z| and θ vs log f.
6. Choose an **equivalent circuit** and **fit** it to the data by **complex non-linear least squares (CNLS)** (software such as ZView or EIS Spectrum Analyser) → values of R, C, CPE(Q, n), W.
7. Check data quality with the **Kramers–Kronig** test (the system must be linear, causal and stable).

![Fig 3.11: Nyquist and Bode plots of Rs + R‖C](assets/03_nyquist_bode.png)

*Fig 3.11: Reading the plots: the semicircle starts at Rs (high f), ends at Rs + R (low f), its top is at f = 1/(2πRC). **Draw the Nyquist semicircle with these three labels** in every EIS answer.*

<a id="u03-how-to-read-a-nyquist-plot-the-4-rules"></a>
### How to read a Nyquist plot (the 4 rules)
1. **Each semicircle = one R ‖ C process** (bulk film, grain boundary, electrode interface…).
2. **Left intercept** (high f) = series resistance Rs; **diameter** = R of that process.
3. **Top of the semicircle** at ω = 1/(RC) → gives C.
4. A **45° straight line** at low frequency = **Warburg diffusion** (ions diffusing to the electrode); a **depressed** semicircle = CPE behaviour (n < 1).

<a id="u03-significance-in-sensor-modelling-why-it-matters"></a>
### Significance in sensor modelling (why it matters)

| # | Significance |
|---|---|
| 1 | **Separates** processes that happen at the same time (film resistance, grain boundaries, electrode polarisation, diffusion) because each has its own time constant |
| 2 | Gives the **equivalent-circuit model** and the **numerical values** of its elements |
| 3 | Shows **which element changes** with the measurand (e.g., film R falls with RH) → that element becomes the sensing parameter |
| 4 | Finds the **best operating frequency** where sensitivity is highest and interference lowest |
| 5 | **Non-destructive**, uses tiny signals, works in situ |
| 6 | Helps **design interface electronics** (excitation frequency, amplifier range) |
| 7 | Detects **ageing, fouling, degradation** (drift diagnosis) |
| 8 | Basis of **biosensors** (Rct changes when molecules bind), corrosion, battery and fuel-cell studies |

![Fig 3.12: Humidity sensor Nyquist plots](assets/03_humidity_eis.png)

*Fig 3.12 (illustrative): a ceramic/polymer humidity sensor's semicircle shrinks as RH rises (film resistance falls); at high RH a Warburg tail appears because ions reach the electrodes. This is how EIS explains the sensing mechanism.*

<a id="u03-numerical-eis"></a>
### Numerical (EIS)

**Q.** A sensor fits Rs = 100 Ω, R = 1 kΩ, C = 1 µF (Rs in series with R ‖ C). Find the Nyquist intercepts, the peak frequency and the impedance at the peak.
- High-f intercept = Rs = **100 Ω**; low-f intercept = Rs + R = **1100 Ω**; diameter = **1 kΩ**
- Peak: f = 1/(2πRC) = 1/(2π × 1000 × 10⁻⁶) = **159 Hz**
- At the peak, Z_RC = R/2 − jR/2 = 500 − j500 Ω → Z = 100 + 500 − j500 = **600 − j500 Ω**, |Z| = √(600² + 500²) = **781 Ω**, θ = −tan⁻¹(500/600) = **−39.8°**

---

<a id="u03-t-equiv"></a>
<a id="u03-36-equivalent-circuits-and-modelling-of-sensors-"></a>
## 3.6 Equivalent circuits and modelling of sensors 🔴

**PYQ hit: C-10a "What is an equivalent circuit of a sensor, and why is it important in sensor design?" (8 marks).**

> **Definition:** *An **equivalent circuit** of a sensor is a network of ideal electrical elements (resistors, capacitors, inductors, CPEs, Warburg elements, sources) whose electrical behaviour (impedance vs frequency, or output vs input) is the **same as the real sensor's**. Each element stands for a **physical process** inside the sensor.*

**Kid version:** a real sensor is a messy box of chemistry. The equivalent circuit is its "cartoon drawing" made from simple electronic parts that behave the same way. Engineers can't easily calculate with chemistry, but they can calculate with resistors and capacitors.

![Fig 3.13: Four common equivalent circuits](assets/03_equivalent_circuits.png)

*Fig 3.13: (a) Rs + R‖C, (b) Randles, (c) R‖CPE, (d) Butterworth–Van Dyke. **Draw (a) or (b) and (d)** in C-10a.*

<a id="u03-what-each-element-means-physically"></a>
### What each element means physically

| Element | Physical meaning in a sensor |
|---|---|
| **Rs** (series/solution resistance) | leads, contacts, electrolyte between electrodes |
| **R (film / bulk / grain) resistance** | conduction through the sensing film; for MOS gas and humidity sensors this is what changes |
| **C** (geometric/film capacitance) | the dielectric film between electrodes (changes with εᵣ: humidity) |
| **Cdl** (double-layer capacitance) | charge layer at the electrode–electrolyte interface |
| **Rct** (charge-transfer resistance) | how hard it is for the reaction to happen at the electrode (biosensors, electrochemical) |
| **W** (Warburg) | diffusion of ions/molecules to the electrode (45° line) |
| **CPE** | non-ideal (rough, porous) capacitor; replaces C in real fits |
| **R₁, L₁, C₁** (motional arm, BVD) | mechanical vibration of a piezo crystal (damping, mass, stiffness) |
| **C₀** (static) | capacitance of the electrodes on the piezo substrate |

<a id="u03-common-sensors-and-their-equivalent-circuits"></a>
### Common sensors and their equivalent circuits

| Sensor | Equivalent circuit |
|---|---|
| Resistive / chemiresistive gas sensor (MOS) | grain R ‖ C + grain-boundary R ‖ C in series (two semicircles) |
| Capacitive humidity sensor | C (varies) in parallel with a large leakage R; CPE in real fits |
| Electrochemical / biosensor | **Randles circuit** (Fig 3.13b) |
| SAW / QCM / piezoelectric | **Butterworth–Van Dyke (BVD)** model (Fig 3.13d): series resonance f_s = 1/(2π√(L₁C₁)); added mass ↑ L₁ → f_s ↓ |
| Piezoelectric sensor (charge output) | charge source Q = d·F in parallel with C_p and leakage R |
| Thermocouple | voltage source + small series R |
| Strain gauge / RTD | variable R (in a Wheatstone bridge) |
| Photodiode | current source ‖ diode ‖ junction C + shunt R |

<a id="u03-why-the-equivalent-circuit-is-important-in-sensor-design-c-10a-list"></a>
### Why the equivalent circuit is important in sensor design (C-10a list)

**Mnemonic: "U-PIE-SCOFF"** → **U**nderstand, **P**arameters, **I**nterface design, **E**xcitation frequency, **S**imulation, **C**ompensation, **O**ptimise design, **F**ault diagnosis, **F**ewer experiments.

1. **Understand the physics**: shows which process (film, interface, diffusion) controls the response.
2. **Extract parameters**: R, C, Q, n become numbers you can track; the one that changes most with the measurand becomes the **sensing parameter**.
3. **Design the interface electronics**: knowing Rs, C and the impedance range tells you the amplifier type, gain, input impedance and ADC range ([Unit 5](#u05-t-interface)).
4. **Choose the excitation frequency** with maximum sensitivity and minimum interference.
5. **Simulate** the whole sensor + circuit in **SPICE** before building hardware.
6. **Compensate** temperature, drift and cross-sensitivity by modelling how each element changes.
7. **Optimise the sensor design** (electrode gap, film thickness, material) by seeing how elements change with geometry.
8. **Diagnose faults and ageing** (e.g., electrode fouling raises Rct; delamination changes C).
9. **Fewer experiments, faster development**, and an easy way to **compare** different sensors.

<a id="u03-modelling-workflow"></a>
### Modelling workflow

![Fig 3.14: Modelling a sensor from its impedance data](assets/03_modelling.png)

*Fig 3.14: Modelling loop. **Draw this** for "modelling of sensors".*

> 📝 **Exam tip (C-10a, 8 marks):** definition → Fig 3.13 (two circuits) → table of physical meanings → 8–9 importance points → one example (humidity sensor: film R falls with RH, read at the best frequency).

---

<a id="u03-t-smart"></a>
<a id="u03-37-importance-and-adoption-of-smart-sensors-"></a>
## 3.7 Importance and adoption of smart sensors 🔴

**PYQ hits: A-XI "The adoption of smart sensors is important because they:" → (b) Provide real-time data with better accuracy; B-4 "Discuss the importance of smart sensors in modern IoT systems." (5 marks).**

> **Definition:** *A **smart sensor** is a sensor that has its **sensing element, signal conditioning, analog-to-digital conversion, a processor (microcontroller/DSP), memory and a communication interface** integrated in one package or chip, so it can **process, calibrate, check itself and communicate** digitally over a network. The **IEEE 1451** family of standards defines smart transducer interfaces, including the **TEDS** (Transducer Electronic Data Sheet) stored in the sensor.*

**Kid version:** a normal sensor is a **thermometer**: it only shows a number, and someone has to read it. A smart sensor is a **thermometer with a phone**: it reads, corrects its own mistakes, decides if it's a fever, and messages the doctor.

![Fig 3.15: Conventional vs smart sensor](assets/03_smart_vs_conventional.png)

*Fig 3.15: Conventional vs smart sensor. **Draw the smart chain** (6 boxes in a dashed border) in B-4. Full architecture in [Unit 4](#u04-t-architecture).*

<a id="u03-importance-of-smart-sensors-in-modern-iot-b-4"></a>
### Importance of smart sensors in modern IoT (B-4)

**Mnemonic: "ACCURATE-NET"** helps you remember the first points: **Accuracy, Calibration (self), Compensation, Unattended self-test, Real-time decisions, Analytics at the edge, Traffic reduction, Energy saving, NETworking (plug-and-play).**

| # | Why it matters | Example |
|---|---|---|
| 1 | **Higher accuracy**: on-chip calibration, linearisation, temperature compensation | BME280 stores calibration constants inside |
| 2 | **Self-diagnosis / self-test**: reports its own faults | airbag accelerometer self-test at start-up |
| 3 | **Real-time decisions at the edge**: no round trip to the cloud | smoke detector triggers instantly |
| 4 | **Less data to send**: sends events/averages, not raw streams → saves bandwidth and battery | vibration sensor sends "bearing fault" instead of raw waveforms |
| 5 | **Digital, noise-free output** over I²C/SPI/wireless: no long analog wires | |
| 6 | **Plug-and-play** via TEDS (IEEE 1451): the system reads the sensor's ID, range and calibration automatically | |
| 7 | **Networking and interoperability**: directly joins IoT networks (BLE, Zigbee, LoRa, Wi-Fi) | smart meters |
| 8 | **Low power**: sleeps and wakes on events | wearables run for days |
| 9 | **Small size, lower system cost** (MEMS + CMOS on one chip) | phone has 10+ smart sensors |
| 10 | **Security** features (encryption, authentication) built in | |
| 11 | **Enables new applications**: wearables, smart farming, predictive maintenance, smart cities | |

<a id="u03-adoption-what-pushes-it-and-what-holds-it-back"></a>
### Adoption: what pushes it and what holds it back

| Drivers (why adoption is growing) | Barriers (why some still hesitate) |
|---|---|
| Falling cost of MEMS + CMOS chips | higher unit cost than a bare sensor |
| Growth of IoT, Industry 4.0, smart cities, smartphones | **power** limits for battery nodes |
| Need for real-time, accurate data | **interoperability / standards** gaps (many protocols) |
| Edge AI (TinyML) on tiny chips | **cybersecurity and privacy** risks |
| Wireless networks: 5G, NB-IoT, LoRa | calibration and maintenance of thousands of nodes |
| Government programmes (Smart Cities Mission, Digital India), regulations (emission monitoring) | skills and integration effort |

<a id="u03--exam-ready-answer-b-4-5-marks"></a>
### ✍️ Exam-ready answer (B-4, 5 marks)

> **Answer:** *A smart sensor combines a sensing element with signal conditioning, ADC, a microprocessor, memory and a communication interface in one unit (IEEE 1451). Its importance in modern IoT systems:*
> 1. *It gives **accurate** data by self-calibration, linearisation and temperature compensation.*
> 2. *It **checks itself** (self-diagnosis), so faulty data is flagged.*
> 3. *It **processes data at the edge** and takes **real-time decisions**, reducing delay.*
> 4. *It sends only useful information, **reducing network traffic and power**.*
> 5. *Its **digital/wireless output** connects directly to IoT networks; TEDS gives **plug-and-play** installation.*
> 6. *Being small, low-power and cheap (MEMS + CMOS), it enables **wearables, smart homes, smart farming, industrial predictive maintenance and smart cities**.*
>
> *(Draw Fig 3.15.) In short, smart sensors turn raw measurements into trusted, network-ready information, which is exactly what IoT needs.*

---

<a id="u03-unit-3-15-mark-answer-skeleton-matches-c-10-of-2024-25"></a>
## Unit 3: 15-mark answer skeleton (matches C-10 of 2024-25)

| Part | Headings | Draw |
|---|---|---|
| (a) Equivalent circuit + importance [8] | definition → 2 circuits (Rs + R‖C, Randles or BVD) → meaning of each element → 8–9 importance points → example | **Fig 3.13** |
| (b) Impedance spectroscopy + significance [7] | definition → set-up and procedure → Nyquist rules (Rs, R, f = 1/2πRC, Warburg, CPE) → significance list → small numerical | **Fig 3.10, Fig 3.11** |

Full answer: [PYQ 2024-25, Q10](#pyq-q10).

---

<a id="u03-likely-mcqs-unit-3"></a>
## Likely MCQs (Unit 3)

1. The impedance of a CPE is: (a) R + jωL (b) 1/[Q(jω)ⁿ] (c) jωC (d) R/(1 + jωRC)
2. A CPE with n = 1 behaves like: (a) a resistor (b) an inductor (c) an ideal capacitor (d) a Warburg element
3. The phase angle of a CPE with n = 0.6 is: (a) −30° (b) −54° (c) −60° (d) −90°
4. In a Nyquist plot of Rs + R‖C, the semicircle diameter equals: (a) Rs (b) R (c) Rs + R (d) 1/C
5. The time to reach 63.2 % of the final value is the: (a) rise time (b) time constant (c) settling time (d) dead time
6. Different outputs for rising and falling inputs is called: (a) drift (b) offset (c) hysteresis (d) resolution
7. A 45° line at low frequency in a Nyquist plot shows: (a) charge transfer (b) diffusion (Warburg) (c) inductance (d) leakage
8. The model used for SAW/QCM resonators is: (a) Randles (b) Butterworth–Van Dyke (c) Thevenin (d) Debye
9. TEDS in a smart sensor stands for: (a) Transducer Electronic Data Sheet (b) Thermal Error Detection System (c) Total Error Data Set (d) Transmit Enable Data Signal

<details><summary>Answers</summary>

1-b, 2-c, 3-b, 4-b, 5-b, 6-c, 7-b, 8-b, 9-a
</details>

<a id="u03-quick-quiz-write-23-lines-each"></a>
## Quick quiz (write 2–3 lines each)

1. Give the difference between accuracy and precision with one example.
2. Why is a CPE called a "fractional-order" element?
3. What do the left intercept, diameter and peak frequency of a Nyquist semicircle tell you?
4. A CPE has Q = 2 × 10⁻⁶ F·sⁿ⁻¹, n = 1 at f = 1 kHz. What is |Z|?
5. Write any four reasons why an equivalent circuit is important in sensor design.

<details><summary>Answers</summary>

1. Accuracy = closeness to the true value; precision = closeness of repeated readings to each other. A scale reading 51.0, 51.0, 51.0 kg for a 50 kg mass is precise but not accurate.
2. Its impedance contains (jω)ⁿ with a non-integer n, which corresponds to a fractional (non-integer order) derivative.
3. Left intercept = Rs; diameter = R of the process; peak at ω = 1/RC gives C.
4. n = 1 → ideal capacitor C = 2 µF: |Z| = 1/(2π × 1000 × 2×10⁻⁶) = **79.6 Ω**.
5. Understand physics, extract parameters, design interface electronics, choose excitation frequency (also: simulation, compensation, fault diagnosis).
</details>

<a id="u03-pyqs-from-this-unit"></a>
## PYQs from this unit

| Question | Marks | Solution |
|---|---|---|
| Key characteristic of sensors (A-IV) | 1 | [Solved](#pyq-q1) |
| Fractional-order element refers to… (A-X) | 1 | [Solved](#pyq-q1) |
| Adoption of smart sensors is important because… (A-XI) | 1 | [Solved](#pyq-q1) |
| Importance of smart sensors in modern IoT (B-4) | 5 | [Solved](#pyq-q4) |
| Equivalent circuit of a sensor and its importance (C-10a) | 8 | [Solved](#pyq-q10) |
| Impedance spectroscopy and its significance (C-10b) | 7 | [Solved](#pyq-q10) |


---

<a id="u04-start"></a>

<a id="u04-unit-4--architecture-of-smart-sensors-and-fabrication-of-sensors"></a>
# Unit 4 · Architecture of Smart Sensors and Fabrication of Sensors

[⬅ Unit 3](#u03-start) · [README](#readme-start) · [Next: Unit 5 ➡](#u05-start)

**Syllabus (10 L):** Architecture of smart sensors: important components, their features. Fabrication of sensor and smart sensor. Electrode fabrication: screen printing, photolithography, electroplating. Sensing film deposition: physical and chemical vapour deposition, anodization, sol-gel.

**PYQ hits: 2 questions, 6 marks (2024-25): A-XII (sol-gel → film deposition), B-5 (anodization, 5).**
🟠 **Danger zone:** 10 lecture hours (21 % of the syllabus) but only 6 marks last time. Like ERP in E-Commerce, this makes a **15-mark question on fabrication or architecture quite possible next time**. Learn the 7 processes as numbered steps + one diagram each.

| Topic | Tier | PYQ hits |
|---|---|---|
| [4.1 Architecture of a smart sensor](#u04-t-architecture) | 🟠 | link to B-4 |
| [4.2 Fabrication of a sensor / smart sensor: the big picture](#u04-t-fab) | 🟠 | – |
| [4.3 Electrode fabrication: screen printing](#u04-t-screen) | 🟠 | – |
| [4.4 Electrode fabrication: photolithography](#u04-t-photolitho) | 🟠 | – |
| [4.5 Electrode fabrication: electroplating (+ numerical)](#u04-t-electroplating) | 🟠 | – |
| [4.6 Sensing-film deposition: overview](#u04-t-film) | 🔴 | A-XII |
| [4.7 Physical vapour deposition (PVD)](#u04-t-pvd) | 🟠 | – |
| [4.8 Chemical vapour deposition (CVD)](#u04-t-cvd) | 🟠 | – |
| [4.9 Anodization](#u04-t-anodization) | 🔴 | B-5 (5) |
| [4.10 Sol-gel](#u04-t-solgel) | 🔴 | A-XII |
| [4.11 Comparison tables](#u04-t-compare) | 🟠 | – |

<!-- fig 04_mindmap | Fig 4.1: Unit 4 mind map -->
![Fig 4.1: Unit 4 mind map](assets/04_mindmap.png)

*Fig 4.1: Unit 4 mind map*

<details><summary>Mermaid source (04_mindmap)</summary>

```mermaid
mindmap
  root((Unit 4))
    Architecture
      Sensing element
      Conditioning ADC
      MCU memory TEDS
      Communication power
    Electrodes
      Screen printing
      Photolithography
      Electroplating
    Sensing film
      PVD evaporation sputtering
      CVD
      Anodization
      Sol gel
    Packaging
      Bonding
      Calibration
```

</details>
<!-- /fig -->

---

<a id="u04-t-architecture"></a>
<a id="u04-41-architecture-of-a-smart-sensor-"></a>
## 4.1 Architecture of a smart sensor 🟠

> **Definition:** *The architecture of a smart sensor is the arrangement of its building blocks (sensing element, signal conditioning, ADC, processor, memory, communication interface and power management) integrated in one chip or package, so that it outputs **processed, calibrated, digital** information and can **test, calibrate and identify itself**.*

**Kid version:** think of a tiny robot reporter. **Eyes** (sensing element) see the event; **glasses** (signal conditioning) make the picture clear; a **translator** (ADC) turns it into numbers; a **brain** (MCU) thinks about it; a **diary** (memory) remembers facts about itself; a **phone** (communication) sends the story; and a **lunch box** (power) keeps it going.

![Fig 4.2: Architecture of a smart sensor](assets/04_architecture.png)

*Fig 4.2: Smart-sensor architecture. **Draw this in the exam**: 7 inner blocks in a dashed box, the measurand going in, digital data going out. Mnemonic: "**S**ome **S**mart **A**nimals **M**ake **M**any **C**lever **P**hone-calls".*

<a id="u04-components-and-their-features"></a>
### Components and their features

| # | Block | What it does | Features / examples |
|---|---|---|---|
| 1 | **Sensing element (transducer)** | converts measurand → R, C, V, I or f | MEMS diaphragm, polymer film, SAW delay line, photodiode |
| 2 | **Signal conditioning** | excitation, amplification, filtering, bridge, C-to-V conversion | low-noise op-amps, instrumentation amplifier, anti-alias filter ([Unit 5](#u05-t-interface)) |
| 3 | **Multiplexer + ADC** | selects channels, converts analog → digital | 12–24-bit sigma-delta or SAR ADC |
| 4 | **Processor (MCU / DSP / AI core)** | linearisation, calibration, temperature compensation, filtering, data fusion, decision, compression | ARM Cortex-M, DSP; newer chips add a tiny **machine-learning core** |
| 5 | **Memory** | program, data buffer, **calibration coefficients**, **TEDS** (sensor ID, range, units, calibration date) | Flash, EEPROM, RAM |
| 6 | **Communication interface** | sends data, receives commands | wired: I²C, SPI, UART, CAN, 4–20 mA/HART; wireless: BLE, Zigbee, Wi-Fi, LoRa, NB-IoT |
| 7 | **Power management** | regulators, sleep modes, battery, **energy harvesting** (solar, vibration, thermal) | µA sleep current |
| 8 | (optional) **Actuator / output**, **clock/timer**, **security** (encryption, secure ID), **self-test (BIST)** circuits | |

<a id="u04-features-abilities-of-a-smart-sensor-self-features"></a>
### Features (abilities) of a smart sensor ("SELF-features")
- **Self-calibration**: corrects offset and gain using stored constants or a reference.
- **Self-identification**: tells the system who it is (TEDS).
- **Self-diagnosis / self-test**: detects its own faults.
- **Self-compensation**: corrects for temperature, humidity, ageing.
- **Self-adaptation**: changes sampling rate or range as needed.
- **Data processing and fusion**: combines several sensors (e.g., accelerometer + gyroscope).
- **Digital, networked output**, time stamping, low power, programmability, security.

<a id="u04-the-ieee-1451-smart-transducer-standard"></a>
### The IEEE 1451 smart transducer standard

![Fig 4.3: IEEE 1451 model](assets/04_ieee1451.png)

*Fig 4.3: IEEE 1451: TIM (with TEDS) + NCAP. **Draw** when "standards for smart sensors" or "TEDS" is asked.*

- **TIM** (Transducer Interface Module): sensors/actuators + signal conditioning + ADC/DAC + **TEDS**.
- **TEDS** (Transducer Electronic Data Sheet): memory inside the sensor with its ID, type, range, units, calibration. Lets the system configure the sensor **automatically: plug-and-play**.
- **NCAP** (Network Capable Application Processor): reads TEDS, runs the application, connects to the network.
- Family: 1451.0 (common functions), 1451.1 (NCAP object model), 1451.2 (point-to-point wired), 1451.3 (multidrop), 1451.4 (mixed-mode: analog signal + digital TEDS), 1451.5 (wireless), 1451.7 (RFID).

---

<a id="u04-t-fab"></a>
<a id="u04-42-fabrication-of-a-sensor-and-smart-sensor-the-big-picture-"></a>
## 4.2 Fabrication of a sensor and smart sensor: the big picture 🟠

**Kid version:** making a sensor is like making a sandwich on a plate. The **plate** is the substrate, the **bread slices** are the electrodes (they carry the signal), and the **filling** is the sensing film (the part that reacts to gas, humidity or heat). Then you wrap it (packaging) and test it (calibration).

![Fig 4.4: Fabrication flow of a sensor and a smart sensor](assets/04_fab_flow.png)

*Fig 4.4: Eight steps from bare substrate to a calibrated smart sensor. **Draw this flow** as the opening of any fabrication answer.*

| Step | Notes |
|---|---|
| **Substrate** | **alumina** (thick-film gas sensors: heat-proof), **silicon** (MEMS + CMOS), glass/quartz (optical, SAW), **piezoelectric crystals** (SAW), **polymers** PET/Kapton (flexible, wearable) |
| **Electrodes** | metal patterns (often **interdigitated electrodes, IDE**) that carry current in/out: Au, Pt, Ag, Cu, Al, carbon |
| **Sensing film** | the active layer: metal oxides (SnO₂, ZnO, WO₃, TiO₂, Al₂O₃), polymers, nanomaterials (CNT, graphene) |
| **Integration** | **monolithic** (sensor and electronics on the same silicon chip, CMOS-MEMS) or **hybrid** (sensor die + ASIC die in one package, system-in-package) |
| **Packaging** | protects but must let the measurand in (gas membranes, humidity filters), bond wires, encapsulation |
| **Calibration** | store the constants in memory/TEDS |

---

<a id="u04-part-a-electrode-fabrication"></a>
## Part A: Electrode fabrication

<a id="u04-t-screen"></a>
<a id="u04-43-screen-printing-"></a>
## 4.3 Screen printing 🟠

> **Definition:** *Screen printing is a **thick-film** technique in which a paste (ink) is forced through the open areas of a patterned mesh screen onto a substrate with a squeegee, then dried and fired/cured to form electrodes or sensing layers.*

**Kid version:** like making a T-shirt print: a stencil on a fine net, ink on top, swipe with a rubber blade, and the picture appears on the shirt.

![Fig 4.5: Screen printing](assets/04_screen_printing.png)

*Fig 4.5: Screen printing set-up and the 5 steps. **Draw the side view**: substrate, screen with gaps, paste, squeegee and arrow.*

<a id="u04-steps"></a>
### Steps
1. **Design** the electrode pattern; make the **screen**: a stainless-steel or polyester **mesh** coated with photo-emulsion, patterned so only the electrode areas are open.
2. Place the substrate under the screen with a small **snap-off gap**.
3. Put **paste** on the screen: conductive (Ag, Au, Pt, Ag/AgCl, carbon), dielectric, or sensing paste (e.g., SnO₂ powder + binder + solvent).
4. A **squeegee** sweeps across, pressing paste through the open mesh onto the substrate.
5. **Level** (let the paste flow flat), then **dry** (~100–150 °C) to remove solvent.
6. **Fire / cure**: cermet pastes on alumina ~850 °C; polymer pastes on plastic ~120–150 °C.
7. Repeat for further layers (insulation, sensing film, heater on the back side).

**Typical numbers:** film thickness ~10–50 µm; minimum line width ~50–100 µm.
**Advantages:** cheap, simple, fast, no vacuum, mass production, many substrate types, thick robust films.
**Disadvantages:** low resolution (not for µm features), thickness variation, paste wastage, high firing temperature for cermets.
**Sensor uses:** **screen-printed electrodes (SPEs)** for disposable **glucose strips** and electrochemical biosensors, heaters and IDEs of thick-film **gas sensors** on alumina, humidity sensors, printed flexible sensors.

---

<a id="u04-t-photolitho"></a>
<a id="u04-44-photolithography-"></a>
## 4.4 Photolithography 🟠

> **Definition:** *Photolithography ("light-stone-writing") transfers a pattern from a **photomask** onto a substrate using a **light-sensitive polymer (photoresist)** and UV light; the patterned resist then protects the layer below during **etching**, or defines where metal stays in **lift-off**. It is the main way to make fine (µm to sub-µm) electrodes such as SAW IDTs and MEMS structures.*

**Kid version:** like a sun-print: put a paper cut-out on special paper in the sun. Where the sun hits, the paper changes; where the cut-out blocks it, it doesn't. Wash it and the shape appears.

![Fig 4.6: Photolithography steps](assets/04_photolithography.png)

*Fig 4.6: The 7 steps with positive resist and etching. **Draw at least 5 small cross-sections** in a long answer; label substrate, metal and resist.*

<a id="u04-steps-positive-resist--etching"></a>
### Steps (positive resist + etching)
1. **Clean** the substrate (solvents, RCA clean, piranha) and **dehydrate**; deposit the metal film (e.g., Au/Cr or Al by PVD, [4.7](#u04-t-pvd)).
2. **Prime** (HMDS adhesion promoter) and **spin-coat photoresist** (~0.5–2 µm, 3000–5000 rpm).
3. **Soft-bake** (~90–100 °C) to remove solvent.
4. **Align the mask and expose** to UV light (e.g., 365 nm). Clear parts of the mask let light through.
5. **Develop**: for a **positive resist**, the exposed resist dissolves; for a **negative resist**, the exposed resist cross-links and stays.
6. **Hard-bake** (~120 °C) to toughen the resist.
7. **Etch** the uncovered metal (wet chemical or dry **RIE** plasma) → **strip** the remaining resist (acetone or O₂ plasma).

![Fig 4.7: Positive vs negative resist, lift-off](assets/04_resist_types.png)

*Fig 4.7: Positive vs negative resist and the lift-off process.*

**Lift-off (alternative to etching):** pattern the resist **first**, deposit metal **over** everything, then dissolve the resist → metal on top of the resist "lifts off", metal in the openings stays. Used for **Au, Pt** electrodes and **SAW IDTs** that are hard to etch.

| | Positive resist | Negative resist |
|---|---|---|
| Exposed part | becomes soluble → removed | cross-links → stays |
| Pattern | same as the mask's opaque parts | inverse of the mask |
| Resolution | better (common in ICs) | poorer (swelling) |

**Advantages:** very high resolution (µm and below), excellent repeatability, batch processing of whole wafers, compatible with CMOS/MEMS.
**Disadvantages:** costly equipment and clean room, many steps, chemicals; flat substrates needed.
**Sensor uses:** **IDTs of SAW sensors**, IDE for capacitive humidity/gas sensors, MEMS diaphragms (pressure), micro-heaters, CMOS smart sensors.

---

<a id="u04-t-electroplating"></a>
<a id="u04-45-electroplating-"></a>
## 4.5 Electroplating 🟠

> **Definition:** *Electroplating (electrodeposition) deposits a metal layer on a conductive surface by passing a **direct current** through an **electrolyte** containing ions of that metal; the substrate is the **cathode**, where the metal ions are **reduced** to metal.*

**Kid version:** metal "fishes" swim in a tank of liquid. Switch on the battery: the substrate becomes a magnet that pulls them in, and they stick on it layer by layer.

![Fig 4.8: Electroplating](assets/04_electroplating.png)

*Fig 4.8: Electroplating cell with reactions and Faraday's law. **Draw this** for any electroplating question.*

<a id="u04-steps-1"></a>
### Steps
1. Deposit a thin conductive **seed layer** (e.g., sputtered Cu or Au) on the substrate.
2. Pattern a thick **photoresist mould** by photolithography (through-mask plating; the LIGA idea for tall structures).
3. Dip the substrate (**cathode, −**) and the metal source or an inert electrode (**anode, +**) in the **electrolyte** (CuSO₄ + H₂SO₄ for Cu; nickel sulphamate for Ni; gold baths for Au).
4. Pass **DC current** at a controlled current density (e.g., ~10 mA/cm²) for a set time: **Mⁿ⁺ + ne⁻ → M** at the cathode.
5. Remove the resist and etch away the exposed seed layer.

**Faraday's law:** **m = (I × t × M) / (n × F)** (F = 96 485 C/mol); **thickness = m / (ρ × A)**.

<a id="u04-numerical-electroplating"></a>
### Numerical (electroplating)
**Q.** Copper is plated at I = 10 mA on 1 cm² for 30 minutes. Find the mass and thickness. (M = 63.55 g/mol, n = 2, ρ = 8.96 g/cm³)
- Charge Q = I × t = 0.010 × 1800 = **18 C**
- m = (18 × 63.55)/(2 × 96 485) = 1143.9/192 970 = **5.93 × 10⁻³ g = 5.93 mg**
- thickness = 5.93 × 10⁻³ / (8.96 × 1) = 6.62 × 10⁻⁴ cm = **6.6 µm**

**Advantages:** thick metal (µm to hundreds of µm) at low cost and room temperature; fills deep moulds; good conductivity.
**Disadvantages:** needs a conductive seed layer, thickness uniformity depends on current distribution, chemical waste, possible stress and roughness.
**Sensor uses:** thick electrodes and contacts, MEMS coils and microstructures (magnetic sensors), Ag/AgCl reference electrodes, Pt/Pd catalytic layers, gold for biosensors, **electrodeposited sensing films** (e.g., ZnO, conducting polymers).

---

<a id="u04-part-b-sensing-film-deposition"></a>
## Part B: Sensing-film deposition

<a id="u04-t-film"></a>
<a id="u04-46-sensing-film-deposition-overview-"></a>
## 4.6 Sensing-film deposition: overview 🔴

**PYQ hit: A-XII "The sol-gel process is used in sensor fabrication for: a) Gas sensing b) Vapor deposition c) Electrode deposition d) Film deposition" → (d) Film deposition.**

> **Definition:** *Sensing-film deposition puts the **active layer** (the part that reacts with gas, humidity, light or heat) on top of or between the electrodes. Its thickness, porosity, grain size and composition decide the sensor's sensitivity, selectivity and response time.*

| Method | Family | One-line idea |
|---|---|---|
| **PVD** | physical, vacuum | vaporise a solid physically (heat or ion bombardment), condense it as a film |
| **CVD** | chemical, gas phase | gases **react** on a hot surface to form the film |
| **Anodization** | electrochemical | **oxidise** a metal electrochemically (metal = anode) to grow a (porous) oxide |
| **Sol-gel** | wet chemical | liquid precursor → sol → gel → oxide film after heating |
| (Others) | | spin/dip coating, drop-casting, spray pyrolysis, electrodeposition, screen printing of sensing paste |

**Thin film vs thick film:** thin films (< ~1 µm: PVD, CVD, sol-gel) are faster and more reproducible; thick films (~10–50 µm: screen printing) are cheaper and more robust.

---

<a id="u04-t-pvd"></a>
<a id="u04-47-physical-vapour-deposition-pvd-"></a>
## 4.7 Physical vapour deposition (PVD) 🟠

> **Definition:** *PVD is a family of **vacuum** processes in which the coating material is turned into vapour by **physical** means (heating or ion bombardment) and condenses on the substrate as a thin film, **without chemical reaction** (except in "reactive" PVD).*

![Fig 4.9: Thermal evaporation and sputtering](assets/04_pvd.png)

*Fig 4.9: (a) thermal / e-beam evaporation, (b) sputtering. **Draw both chambers**: source at the bottom/top, substrate opposite, arrows of vapour.*

<a id="u04-a-thermal--e-beam-evaporation"></a>
### (a) Thermal / e-beam evaporation
1. Load the substrate and the source material in a chamber; pump to **high vacuum** (~10⁻⁶ Torr) so atoms travel without collisions.
2. Heat the source: **resistive boat** (thermal) or **electron beam** (for high-melting metals/oxides).
3. Atoms evaporate, travel in **straight lines** (line-of-sight) and condense on the cooler substrate.
- Good for: Au, Al, Cr electrodes; simple, fast, pure films. Weak: poor coverage of steps, poor for alloys/compounds.

<a id="u04-b-sputtering"></a>
### (b) Sputtering
1. Fill the chamber with **argon** at low pressure (mTorr); apply high voltage → **plasma**.
2. **Ar⁺ ions** hit the **target** (cathode) and knock out atoms ("atomic billiards").
3. The atoms land on the substrate and build the film.
- **DC** sputtering for metals, **RF** for insulators (oxides), **magnetron** (magnets trap electrons → faster), **reactive** sputtering (add O₂/N₂: Sn target + O₂ → **SnO₂** gas-sensing film; Al + N₂ → **AlN** piezo film).
- Good: excellent adhesion, uniform, alloys and oxides, good thickness control. Weak: slower, costlier, substrate heating.

(Also: **pulsed laser deposition (PLD)**: a laser blasts the target; keeps complex oxide composition.)

**Sensor uses of PVD:** Pt/Au electrodes and heaters, Al IDTs on SAW devices, **SnO₂, ZnO, WO₃ gas-sensing films**, **ZnO / AlN piezoelectric films** for thin-film SAW/BAW sensors, Pd films for H₂ sensors.

---

<a id="u04-t-cvd"></a>
<a id="u04-48-chemical-vapour-deposition-cvd-"></a>
## 4.8 Chemical vapour deposition (CVD) 🟠

> **Definition:** *CVD forms a solid thin film on a heated substrate by **chemical reaction or decomposition of gaseous precursors**; by-product gases are pumped away.*

![Fig 4.10: CVD reactor](assets/04_cvd.png)

*Fig 4.10: CVD tube reactor: gases in → react on hot wafers → by-products out. **Draw this** with one reaction written above it.*

<a id="u04-steps-2"></a>
### Steps
1. **Transport** precursor gases (with a carrier gas) into the reactor.
2. Gases **adsorb** on the heated substrate surface.
3. **Surface reaction** forms the solid film.
4. The film **grows** (nucleation → continuous layer).
5. Gaseous **by-products desorb** and are pumped out.

**Example reactions:**
- Polysilicon: SiH₄ → Si + 2H₂ (LPCVD, ~600–650 °C)
- Silicon dioxide: SiH₄ + O₂ → SiO₂ + 2H₂
- Silicon nitride: 3SiH₂Cl₂ + 4NH₃ → Si₃N₄ + 6HCl + 6H₂
- Graphene: CH₄ on copper foil at ~1000 °C

**Types:** APCVD (atmospheric), **LPCVD** (low pressure, very uniform), **PECVD** (plasma-enhanced, low temperature ~300 °C: good for finished chips), **MOCVD** (metal-organic precursors), **ALD** (atomic layer deposition: one atomic layer per cycle, ultra-thin and conformal).

**Advantages:** **conformal** (coats all surfaces, even trenches), dense, pure, good control, large batches.
**Disadvantages:** high temperature (except PECVD), toxic/flammable precursors (SiH₄), expensive equipment.
**Sensor uses:** insulating and passivation layers (SiO₂, Si₃N₄) and polysilicon in MEMS/CMOS smart sensors, **graphene and CNT** sensing layers, metal-oxide gas-sensing films, ALD coatings for selectivity.

---

<a id="u04-t-anodization"></a>
<a id="u04-49-anodization-"></a>
## 4.9 Anodization 🔴

**PYQ hit: B-5 "How is anodization used in smart sensor fabrication?" (5 marks).**

> **Definition:** *Anodization is an **electrochemical oxidation** process in which the metal to be coated is made the **anode** in an electrolytic cell. Applying a voltage grows a controlled **oxide layer** on its surface. For aluminium in acid electrolytes the oxide is **porous anodic aluminium oxide (AAO)**, with self-ordered, honeycomb nano-pores.*

**Kid version:** rust is uncontrolled oxidation. Anodization is **controlled rusting**: we choose the voltage, acid and time, and the metal grows a neat oxide skin full of tiny straight tunnels, like a honeycomb seen from above.

![Fig 4.11: Anodization cell and porous alumina](assets/04_anodization.png)

*Fig 4.11: (a) The cell: metal = anode (+), Pt/graphite = cathode (−). (b) The porous alumina it creates. **Draw both** in B-5.*

<a id="u04-process-steps"></a>
### Process (steps)
1. **Prepare** the metal (Al, Ti, Ta, Nb…): degrease, clean, **electropolish** to make it smooth.
2. Set up the cell: **metal = anode (+)**, Pt or graphite = **cathode (−)**, in an **acid electrolyte**: oxalic (~40 V), sulphuric (~20–25 V), phosphoric (higher voltage, larger pores); for TiO₂ nanotubes, a **fluoride** electrolyte (NH₄F in ethylene glycol).
3. Apply a **constant DC voltage** (or current), keep the bath **cold (0–10 °C)** and stirred.
4. Reactions: anode **2Al + 3H₂O → Al₂O₃ + 6H⁺ + 6e⁻**; cathode **6H⁺ + 6e⁻ → 3H₂↑**.
5. The oxide grows as a thin **barrier layer** plus a thick **porous layer**; acid dissolves the oxide at the pore bottoms, so pores keep growing straight down.
6. **Two-step anodization** (Masuda & Fukuda, 1995): anodize, strip the first oxide, anodize again → highly ordered hexagonal pores.
7. Optional **pore widening** (dilute phosphoric acid), then **annealing**, and deposition of the top electrode or catalyst.

**Control knobs:** voltage (sets pore spacing: about **2.5 nm per volt**, e.g., 40 V → ~100 nm), acid type and concentration, temperature, time (sets thickness).

<a id="u04-how-anodization-is-used-in-smart-sensor-fabrication-b-5-points"></a>
### How anodization is used in smart-sensor fabrication (B-5 points)
1. **Capacitive humidity sensors:** porous Al₂O₃ is the dielectric. Its huge internal surface absorbs water; εᵣ changes → C changes. Very fast and sensitive ([Unit 2](#u02-t-humidity)).
2. **Gas sensors:** anodized **TiO₂ nanotubes** (and porous WO₃, ZnO) give high surface area → high sensitivity (e.g., H₂, NH₃, ethanol).
3. **Templates for nanostructures:** AAO pores are filled (by electroplating!) to make **nanowires/nanorods** of metals, oxides or polymers for nano-sensors.
4. **Biosensors:** porous alumina holds enzymes/antibodies; impedance changes when molecules bind.
5. **Dielectric and insulation layers:** a thin, dense **barrier-type** oxide insulates electrodes or forms capacitor dielectrics in sensor chips.
6. **Protection and packaging:** hard, corrosion-resistant anodic coatings on aluminium sensor housings.
7. **Optical sensors:** porous oxides change colour/reflectance when they absorb vapours.

**Advantages:** cheap, simple, room-to-low temperature, no vacuum, **precisely controlled nano-porosity**, large area, good adhesion (the oxide grows *from* the metal).
**Disadvantages:** only for "valve metals" (Al, Ti, Ta, Nb, Zr…), acid handling, brittle oxide, pore order needs careful control.

<a id="u04--exam-ready-answer-b-5-5-marks"></a>
### ✍️ Exam-ready answer (B-5, 5 marks)

> **Answer:** *Anodization is the electrochemical oxidation of a metal (Al, Ti, Ta) used as the **anode** in an acid electrolyte. A DC voltage drives the reaction 2Al + 3H₂O → Al₂O₃ + 6H⁺ + 6e⁻ at the anode, while hydrogen is released at the cathode. The oxide grows as a thin barrier layer plus a porous layer of self-ordered hexagonal nano-pores whose size is fixed by voltage, acid and temperature (about 2.5 nm of pore spacing per volt).*
>
> *In smart-sensor fabrication it is used for: (1) **porous Al₂O₃ dielectric** in capacitive humidity sensors; (2) **TiO₂ nanotube** and other porous oxide films for gas sensors, giving very high surface area; (3) **AAO templates** to grow nanowires for nano-sensors; (4) enzyme/antibody support in **biosensors**; (5) thin **insulating** layers and protective coatings. It is cheap, low-temperature and gives precise nano-scale control. (Draw Fig 4.11.)*

---

<a id="u04-t-solgel"></a>
<a id="u04-410-sol-gel-"></a>
## 4.10 Sol-gel 🔴

**PYQ hit: A-XII → sol-gel is used for (d) film deposition.**

> **Definition:** *Sol-gel is a **wet-chemical** process in which metal precursors (usually metal alkoxides) in solution undergo **hydrolysis and condensation** to form a **sol** (colloidal particles in liquid), which is coated on a substrate and turns into a **gel** (a 3-D solid network); drying and **annealing** convert it into a porous oxide film.*

**Kid version:** like making jelly: liquid mix → it thickens → it sets. Spread the liquid on the sensor before it sets, then bake it, and you get a thin ceramic coating full of tiny pores.

![Fig 4.12: Sol-gel process](assets/04_solgel.png)

*Fig 4.12: The 6 steps of sol-gel. **Draw this flow** with the two reactions written in.*

<a id="u04-steps-3"></a>
### Steps
1. **Precursor solution:** metal alkoxide M(OR)ₙ (e.g., **TEOS** for SiO₂, **titanium isopropoxide** for TiO₂; SnCl₄ / zinc acetate for SnO₂ / ZnO) + alcohol + water + acid or base catalyst. Dopants (Pd, Pt) can be added here.
2. **Hydrolysis:** M–OR + H₂O → M–OH + R–OH
3. **Condensation:** M–OH + HO–M → M–O–M + H₂O (forms the **sol**)
4. **Coating:** **dip-coating**, **spin-coating** or spraying onto the electrodes.
5. **Gelation + drying:** a 3-D M–O–M network forms (**gel**) and the solvent evaporates (**xerogel**).
6. **Annealing / calcination** (~300–600 °C): removes organics, crystallises the oxide, fixes porosity.

**Advantages:** low temperature, **no vacuum**, cheap, uniform films over large areas, easy **doping** and composition control, controllable porosity and grain size (high surface area for gas/humidity sensing).
**Disadvantages:** shrinkage and **cracking** during drying, limited thickness per coat (often needs many coats), long processing time, solvent handling.
**Sensor uses:** SnO₂, ZnO, TiO₂, WO₃ **gas-sensing films**, humidity-sensing films, optical-fibre sensor coatings, enzyme-trapping matrices for **biosensors**, protective coatings.

---

<a id="u04-t-compare"></a>
<a id="u04-411-comparison-tables-"></a>
## 4.11 Comparison tables 🟠

<a id="u04-electrode-fabrication"></a>
### Electrode fabrication

| | Screen printing | Photolithography | Electroplating |
|---|---|---|---|
| Type | thick-film printing | optical patterning + etch/lift-off | electrochemical deposition |
| Resolution | ~50–100 µm | µm to sub-µm | set by the resist mould |
| Thickness | 10–50 µm | thin film (deposited separately) | µm to hundreds of µm |
| Cost / equipment | low | high (clean room) | low–medium |
| Vacuum needed? | no | for the metal film, yes | no |
| Typical sensor | glucose strips, thick-film gas sensors | SAW IDTs, MEMS, CMOS sensors | thick contacts, coils, Ag/AgCl, nanowires |

<a id="u04-film-deposition"></a>
### Film deposition

| | PVD | CVD | Anodization | Sol-gel |
|---|---|---|---|---|
| Principle | physical vaporisation | chemical reaction of gases | electrochemical oxidation | hydrolysis + condensation |
| Phase | vapour (vacuum) | gas | liquid electrolyte | liquid |
| Temperature | low–medium | high (PECVD lower) | low (0–25 °C) | low + anneal 300–600 °C |
| Coverage | line-of-sight | **conformal** | follows the metal | follows the coating |
| Cost | high | high | **low** | **low** |
| Typical films | Pt, Au, Al, SnO₂, ZnO, AlN | SiO₂, Si₃N₄, poly-Si, graphene | porous Al₂O₃, TiO₂ nanotubes | SnO₂, TiO₂, ZnO, SiO₂ |

**Mnemonic for the four film methods: "People Can Always Smile"** → **P**VD, **C**VD, **A**nodization, **S**ol-gel.

---

<a id="u04-unit-4-15-mark-answer-skeletons-likely-next-time"></a>
## Unit 4: 15-mark answer skeletons (likely next time)

| Likely question | Headings | Draw |
|---|---|---|
| Architecture of a smart sensor + features [15] | definition → block diagram → each block's job → SELF-features → IEEE 1451 / TEDS → example (BME280 or smartphone IMU) | **Fig 4.2**, Fig 4.3 |
| Electrode fabrication: screen printing, photolithography, electroplating [15] | for each: definition → steps → diagram → pros/cons → sensor use; end with comparison table | **Fig 4.5, 4.6, 4.8** |
| Sensing-film deposition: PVD, CVD, anodization, sol-gel [15] | same pattern for each + comparison table | **Fig 4.9–4.12** |

Full B-5 answer: [PYQ 2024-25, Q5](#pyq-q5).

---

<a id="u04-likely-mcqs-unit-4"></a>
## Likely MCQs (Unit 4)

1. In anodization the metal to be coated is the: (a) cathode (b) anode (c) electrolyte (d) reference
2. Porous anodic alumina is used in capacitive sensors mainly for: (a) pressure (b) humidity (c) light (d) sound
3. In a positive photoresist, the exposed area: (a) stays (b) dissolves in the developer (c) turns into metal (d) becomes conductive
4. Which method coats all surfaces conformally? (a) thermal evaporation (b) CVD (c) screen printing (d) lift-off
5. TEDS in a smart sensor is stored in: (a) the ADC (b) memory (c) the antenna (d) the battery
6. In sputtering the atoms are knocked out of the target by: (a) electrons (b) Ar⁺ ions (c) photons (d) neutrons
7. Hydrolysis and condensation are steps of: (a) PVD (b) sol-gel (c) electroplating (d) screen printing
8. Faraday's law of electrolysis gives the mass deposited as: (a) ItM/nF (b) nF/ItM (c) IM/nFt (d) ItnF/M
9. Typical thick-film thickness by screen printing is: (a) 1–5 nm (b) 10–50 µm (c) 1–5 mm (d) 1 cm

<details><summary>Answers</summary>

1-b, 2-b, 3-b, 4-b, 5-b, 6-b, 7-b, 8-a, 9-b
</details>

<a id="u04-quick-quiz-write-23-lines-each"></a>
## Quick quiz (write 2–3 lines each)

1. Name the seven blocks of a smart sensor.
2. Why is lift-off preferred for gold or platinum IDTs?
3. How much nickel is plated by 20 mA for 1 hour? (M = 58.69, n = 2)
4. Give two differences between PVD and CVD.
5. Why is two-step anodization used?

<details><summary>Answers</summary>

1. Sensing element, signal conditioning, ADC (+ MUX), processor, memory (TEDS), communication interface, power management.
2. Au and Pt are hard to etch chemically; lift-off patterns them without etching.
3. Q = 0.020 × 3600 = 72 C; m = 72 × 58.69 / (2 × 96 485) = **21.9 mg**.
4. PVD is physical vaporisation in vacuum, line-of-sight; CVD is a chemical reaction of gases on a hot surface, conformal.
5. The first anodization creates ordered dimples on the metal; after stripping the oxide, the second anodization starts from them and gives highly ordered pores.
</details>

<a id="u04-pyqs-from-this-unit"></a>
## PYQs from this unit

| Question | Marks | Solution |
|---|---|---|
| Sol-gel process is used for… (A-XII) | 1 | [Solved](#pyq-q1) |
| How is anodization used in smart sensor fabrication? (B-5) | 5 | [Solved](#pyq-q5) |


---

<a id="u05-start"></a>

<a id="u05-unit-5--interface-electronics-silicon-technology-and-the-future-of-smart-sensors"></a>
# Unit 5 · Interface Electronics, Silicon Technology and the Future of Smart Sensors

[⬅ Unit 4](#u04-start) · [README](#readme-start) · [Next: Unit 6 ➡](#u06-start)

**Syllabus (7 L):** Interface electronic circuit for smart sensors and challenges for interfacing the smart sensor; usefulness of silicon technology in smart sensors; future scope of research in smart sensors.

**PYQ hits: 4 questions, 17 marks (2024-25): A-I (interface circuits → accuracy), A-VI (why silicon), C-8a (advantages of silicon technology, 10 marks!), C-8b (how interface circuits affect performance, 5).**
🔴 **C-8a is a single 10-mark part:** learn the 10 silicon advantages as a numbered list with one example each.

| Topic | Tier | PYQ hits |
|---|---|---|
| [5.1 Interface electronic circuits for smart sensors](#u05-t-interface) | 🔴 | A-I |
| [5.2 How interface circuits affect performance](#u05-t-effect) | 🔴 | C-8b (5) |
| [5.3 Challenges in interfacing smart sensors](#u05-t-challenges) | 🟠 | syllabus line |
| [5.4 Usefulness of silicon technology in smart sensors](#u05-t-silicon) | 🔴🔴 | A-VI, C-8a (10) |
| [5.5 Future scope of research in smart sensors](#u05-t-future) | 🟠 | links to C-9 |

<!-- fig 05_mindmap | Fig 5.1: Unit 5 mind map -->
![Fig 5.1: Unit 5 mind map](assets/05_mindmap.png)

*Fig 5.1: Unit 5 mind map*

<details><summary>Mermaid source (05_mindmap)</summary>

```mermaid
mindmap
  root((Unit 5))
    Interface circuits
      Bridge
      Instrumentation amp
      TIA charge amp
      Filter ADC
    Effect on performance
      Accuracy noise
      Resolution speed
      Power
    Challenges
      Tiny signals
      Drift
      Many output types
      Standards security
    Silicon
      Mechanical
      CMOS integration
      Batch MEMS
      Many effects
    Future
      Edge AI
      Self powered
      Flexible nano
```

</details>
<!-- /fig -->

---

<a id="u05-t-interface"></a>
<a id="u05-51-interface-electronic-circuits-for-smart-sensors-"></a>
## 5.1 Interface electronic circuits for smart sensors 🔴

**PYQ hit: A-I "Which component is critical in enhancing the accuracy of smart sensors? a) Interface circuits b) External memory c) Power circuits d) Fiber optics" → (a) Interface circuits.**

> **Definition:** *The interface electronic circuit is the set of circuits between the sensing element and the digital processor: it **excites** the sensor, **converts** its output (R, C, charge, current) into a voltage, **amplifies, filters and digitises** it, and passes it to the processor. It decides how much of the sensor's real information survives.*

**Kid version:** the sensor whispers; the interface circuit is the microphone + amplifier + translator that turns the whisper into clear words the computer understands, without adding its own noise.

![Fig 5.2: Interface electronics chain](assets/05_interface_chain.png)

*Fig 5.2: The 8 blocks between a sensor and the digital interface; red arrows show where errors creep in. **Draw this chain** in any interface question.*

<a id="u05-which-front-end-for-which-sensor"></a>
### Which front-end for which sensor

| Sensor output | Front-end circuit | Example |
|---|---|---|
| Resistance change (RTD, strain gauge, piezoresistive, MOS gas) | **Wheatstone bridge** (+ constant-current excitation) | MEMS pressure sensor, load cell |
| Small differential voltage | **Instrumentation amplifier** (high CMRR) | bridge output, thermocouple, ECG |
| Current (photodiode, electrochemical gas sensor) | **Transimpedance amplifier (TIA)**, potentiostat | CO sensor, light sensor, SpO₂ |
| Charge (piezoelectric) | **Charge amplifier** | accelerometer, vibration, knock sensor |
| Capacitance | **C-to-V** (AC bridge, switched-capacitor), **C-to-frequency** (relaxation oscillator, 555), **C-to-digital** (Σ-Δ CDC) | humidity, touch, MEMS accelerometer |
| Frequency (SAW, QCM, resonant) | frequency counter / mixer with a reference oscillator | SAW temperature sensor |
| High impedance (pH glass electrode ~10⁸ Ω) | **electrometer buffer** with input impedance ≥ 10¹² Ω | pH meter |
| Thermocouple | INA + **cold-junction compensation** | furnace temperature |

<a id="u05-a-wheatstone-bridge"></a>
### (a) Wheatstone bridge

![Fig 5.3: Wheatstone bridge](assets/05_wheatstone.png)

*Fig 5.3: Quarter bridge with a worked example. **Draw this** for any resistive-sensor interface.*

- Balanced when R₁/R₂ = R₃/R₄ → V_out = 0. A small sensor change ΔR unbalances it.
- **Quarter bridge:** V_out ≈ (V_s / 4)(ΔR / R). **Half bridge** (2 active arms): ≈ (V_s/2)(ΔR/R). **Full bridge** (4 active arms, as in a piezoresistive pressure sensor): ≈ V_s (ΔR/R): 4× more output and better linearity and temperature cancellation.
- **Numerical:** R = 120 Ω, ΔR = 0.12 Ω, V_s = 5 V → V_out ≈ 5 × 0.12 / 480 = **1.25 mV** (exact: 1.249 mV).

<a id="u05-b-instrumentation-amplifier-ina"></a>
### (b) Instrumentation amplifier (INA)

![Fig 5.4: Instrumentation amplifier](assets/05_inamp.png)

*Fig 5.4: Three-op-amp INA. **Draw this** (or the block "INA, gain G, inputs V₁ and V₂") in C-8b.*

- **G = (1 + 2R/R_G)(R₃/R₂)**: one resistor R_G sets the gain.
- **Why it's used:** very **high input impedance** (doesn't load the sensor), **high CMRR** (rejects noise that appears on both wires, like 50 Hz hum), low offset and drift, accurate gain.
- **Numerical:** R = 25 kΩ, R₃ = R₂, G = 1000 → R_G = 2R/(G − 1) = 50 kΩ/999 ≈ **50 Ω**. The 1.25 mV bridge signal becomes **1.25 V**.

<a id="u05-c-transimpedance-and-charge-amplifiers"></a>
### (c) Transimpedance and charge amplifiers

![Fig 5.5: TIA and charge amplifier](assets/05_tia_charge.png)

*Fig 5.5: (a) TIA: V_out = −I·R_f. (b) Charge amplifier: V_out = −Q/C_f.*

- **TIA numerical:** CO sensor 50 nA/ppm (example value), 100 ppm → 5 µA; R_f = 100 kΩ → V_out = **0.5 V**.
- **Charge-amp numerical:** Q = 100 pC, C_f = 100 pF → V_out = **1 V**. Cable capacitance doesn't change the gain, which is why charge amps are used with piezo sensors.

<a id="u05-d-filtering-adc-and-digital-interface"></a>
### (d) Filtering, ADC and digital interface

![Fig 5.6: ADC quantisation](assets/05_adc.png)

*Fig 5.6: An ADC turns the voltage into a staircase of codes. 1 LSB = V_ref/2ᴺ.*

- **Anti-aliasing low-pass filter** before the ADC; **sampling rate f_s ≥ 2 f_max** (Nyquist).
- **ADC resolution:** 1 LSB = V_ref / 2ᴺ. Ideal SNR ≈ 6.02 N + 1.76 dB.
- **Numerical:** V_ref = 3.3 V, 12-bit → 1 LSB = 3.3/4096 = **0.806 mV**; for an LM35 (10 mV/°C) this is a **0.08 °C** step. A 24-bit Σ-Δ ADC gives 0.197 µV steps (useful for bridges and thermocouples).
- **Types:** SAR (fast, medium resolution, low power), **Σ-Δ** (very high resolution, slower: ideal for sensors), flash (very fast, low resolution).
- **Ratiometric measurement:** use the same supply as bridge excitation and ADC reference, so supply drift cancels out.
- **Digital interface:** I²C, SPI, UART, 1-Wire, CAN, 4–20 mA (industrial), wireless.

**Other useful tricks:** auto-zero / **chopper** amplifiers (remove offset and 1/f noise), **shielding and guarding** (capacitive sensors), lock-in amplifier (pull a tiny AC signal out of noise), constant-current excitation for RTDs (low current to avoid **self-heating**), **cold-junction compensation** for thermocouples.

---

<a id="u05-t-effect"></a>
<a id="u05-52-how-interface-circuits-affect-the-performance-of-smart-sensors-"></a>
## 5.2 How interface circuits affect the performance of smart sensors 🔴

**PYQ hit: C-8b "How do interface circuits affect the performance of smart sensors?" (5 marks).**

**Kid version:** a great singer with a broken microphone sounds bad. The best sensor with a poor interface gives poor readings. The interface can only **keep** or **lose** information; it can never add accuracy the sensor didn't capture.

| Performance parameter | How the interface affects it | Good design choice |
|---|---|---|
| **Accuracy** | amplifier offset, gain error, reference error add directly to the reading | precision INA, stable V_ref, calibration |
| **Resolution** | ADC bits and the noise floor set the smallest step that can be seen | Σ-Δ ADC, low-noise front-end |
| **Sensitivity** | gain of the front-end decides output per unit input | right bridge type, INA gain |
| **Signal-to-noise ratio** | thermal (Johnson) noise of resistors, 1/f noise, pick-up of 50 Hz | shielding, high CMRR, filtering, chopper amps |
| **Linearity** | bridges and oscillators can be non-linear; digital linearisation corrects it | full bridge, look-up table / polynomial in MCU |
| **Stability / drift** | component temperature coefficients and ageing | low-drift parts, auto-zero, ratiometric design |
| **Response time / bandwidth** | filters, sampling rate and processing delay | match bandwidth to the signal |
| **Loading** | low input impedance draws current and changes the sensor's own output | buffer / electrometer input |
| **Self-heating** | too much excitation current warms an RTD or thermistor | small excitation, pulsed |
| **Power consumption** | excitation, heater, amplifiers and ADC use energy | duty cycling, low-power ADC |
| **Robustness** | ESD/EMI protection and isolation | TVS diodes, filtering, isolation |

<a id="u05--exam-ready-answer-c-8b-5-marks"></a>
### ✍️ Exam-ready answer (C-8b, 5 marks)

> **Answer:** *The interface circuit (excitation → front-end → amplifier → filter → ADC → digital interface, Fig 5.2) sits between the sensing element and the processor, so it directly decides the smart sensor's performance:*
> 1. ***Accuracy:** offset and gain errors of amplifiers and the ADC reference add to the reading; precision INAs and stable references keep accuracy high (that's why "interface circuits" is the answer to A-I).*
> 2. ***Resolution and SNR:** amplifier noise, 50 Hz pick-up and ADC bits set the smallest detectable change; high-CMRR INAs, filters and Σ-Δ ADCs improve it (e.g., 12-bit, 3.3 V → 0.8 mV steps).*
> 3. ***Sensitivity and linearity:** bridge type and gain decide output per unit input; full bridges and digital linearisation improve linearity.*
> 4. ***Stability:** temperature drift of components causes slow errors; auto-zero, ratiometric design and compensation reduce it.*
> 5. ***Loading and self-heating:** low input impedance or large excitation current change the sensor's own output.*
> 6. ***Speed and power:** filter bandwidth and sampling rate set response time; excitation and ADC power decide battery life.*
>
> *Example: a strain gauge gives only 1.25 mV; without a bridge + INA (gain 1000) and a good ADC it would be lost in noise.*

---

<a id="u05-t-challenges"></a>
<a id="u05-53-challenges-in-interfacing-smart-sensors-"></a>
## 5.3 Challenges in interfacing smart sensors 🟠

![Fig 5.7: Interfacing challenges](assets/05_challenges.png)

*Fig 5.7: Nine interfacing challenges, each with its usual fix. **Draw 6 boxes** in a challenges answer.*

**Mnemonic: "SNOW-PEACH-S"** → **S**mall signals, **N**oise, **O**ffset/drift, **W**ide variety of outputs, **P**ower, **E**MI/harsh environment, **A**ccuracy/non-linearity, **C**alibration, **H**eterogeneous protocols & standards, **S**ecurity.

1. **Very small signals** (µV–mV) buried in noise.
2. **Noise and interference**: thermal, 1/f, 50 Hz mains, RF.
3. **Offset and drift** with temperature and time (in both sensor and electronics).
4. **Wide variety of outputs** (R, C, V, I, charge, frequency, impedance): no single universal interface; each needs its own front-end.
5. **Power budget** for battery/energy-harvesting nodes.
6. **EMI, ESD, harsh environments** (heat, moisture, vibration, explosive atmospheres).
7. **Non-linearity and cross-sensitivity** (gas sensors react to temperature and humidity too).
8. **Calibration and compensation** of each unit, and keeping it valid over years.
9. **Heterogeneous protocols and standards** (I²C, SPI, BLE, LoRa, Zigbee…); IEEE 1451 isn't used everywhere → interoperability problems.
10. **Mixed-signal integration**: digital switching noise leaking into analog parts on the same chip; layout and isolation are hard.
11. **Loading / impedance matching** for very high-impedance sensors (pH, piezo); stray capacitance for capacitive sensors.
12. **Security, size and cost**: secure communication, small packages, low price.

---

<a id="u05-t-silicon"></a>
<a id="u05-54-usefulness-of-silicon-technology-in-smart-sensors-"></a>
## 5.4 Usefulness of silicon technology in smart sensors 🔴🔴

**PYQ hits: A-VI "Why is silicon technology commonly used in smart sensors?" (most likely intended answer: (c) Scalability and flexibility; cost-effectiveness is also true) and C-8a "Explain the advantages of using silicon technology in smart sensors." (10 marks).**

> **One-liner:** *Silicon is the material of the electronics industry. It is also an excellent mechanical material with many sensing effects, so the **sensor and its electronics can be made together, in batches, on one chip**. That makes smart sensors small, cheap, accurate and reliable.*

**Kid version:** silicon is like a **Swiss army knife**: one material that can be a spring (mechanical), an eye (light), a compass (Hall effect), a thermometer (junction voltage), and also the brain (CMOS chip). And a factory can stamp out thousands of these knives on one wafer at once.

![Fig 5.8: 10 advantages of silicon](assets/05_silicon_advantages.png)

*Fig 5.8: Ten advantages of silicon. **Draw a 10-row table** with these headings in C-8a. Mnemonic in card order: "**M**y **S**illy **C**at **B**ites **M**any **M**ice, **N**ever **P**urrs, **L**oves **M**ilk".*

<a id="u05-the-10-advantages-c-8a-answer-body"></a>
### The 10 advantages (C-8a answer body)

| # | Advantage | Explanation | Example |
|---|---|---|---|
| 1 | **Excellent mechanical properties** | Young's modulus ~130–190 GPa (close to steel) but much lighter (2.33 g/cm³); perfectly elastic at room temperature with **no plastic deformation → almost no mechanical hysteresis or fatigue** | diaphragms, cantilevers, springs (K. Petersen, "Silicon as a Mechanical Material", 1982) |
| 2 | **Many sensing effects in one material** | **piezoresistive** (large gauge factor), **Hall effect** (magnetic), **photoelectric** (band gap 1.12 eV → senses light up to ~1.1 µm), **Seebeck** (thermopiles), **PN-junction temperature** dependence, field effect (ISFET for pH) | pressure sensor, compass, camera, IR thermometer, on-chip temperature sensor |
| 3 | **Integration with CMOS electronics** | sensing element + amplifier + ADC + MCU + radio on one chip (**monolithic**) or in one package; short wires → less noise, smaller size: the definition of a **smart sensor** | CMOS image sensors, single-chip MEMS accelerometers |
| 4 | **Batch fabrication → low cost** | thousands of identical sensors per wafer using the same IC processes → very low cost per sensor, excellent matching | MEMS microphones cost a few rupees each |
| 5 | **Miniaturisation (MEMS)** | µm-scale parts → tiny, light, low-power sensors that fit phones, wearables, implants | 3-axis accelerometer smaller than a rice grain |
| 6 | **Micromachining** | **bulk** (anisotropic KOH etch, walls at 54.7°), **surface** (sacrificial layers), **DRIE** → diaphragms, beams, comb drives, cavities | pressure sensors, gyroscopes |
| 7 | **Native oxide and nitride** | SiO₂ and Si₃N₄ are excellent insulators, masks, passivation and sacrificial layers, grown or deposited easily | insulation of electrodes, membranes for gas-sensor micro-heaters |
| 8 | **High purity, reproducibility, reliability** | single-crystal wafers with well-known properties → stable, repeatable, long-life sensors; automotive and medical grade | airbag accelerometers, TPMS |
| 9 | **Low power and high speed** | on-chip processing at mW–µW, fast response | battery IoT nodes, wearables |
| 10 | **Mature ecosystem, scalability and flexibility** | decades of IC know-how, foundries, CAD tools; the same process scales from prototypes to millions and adapts to many sensor designs | fast time-to-market (A-VI answer) |

**Extra points if space allows:** good thermal conductivity (~150 W/m·K) helps temperature uniformity; thin Si/SiN membranes give thermal isolation for micro-heaters; silicon is abundant (from sand); **SOI** wafers extend operation to higher temperatures.

![Fig 5.9: Bulk vs surface micromachining](assets/05_micromachining.png)

*Fig 5.9: (a) bulk micromachining (pressure diaphragm), (b) surface micromachining (free-standing beam). **Draw (a)** in C-8a as your "silicon diagram".*

<a id="u05-famous-silicon-smart-sensors-examples-to-quote"></a>
### Famous silicon smart sensors (examples to quote)
- **ADXL50** (Analog Devices, early 1990s): one of the first commercial MEMS accelerometers with on-chip electronics, used for **car airbags**.
- **Piezoresistive MEMS pressure sensors**: car engine (MAP), tyre pressure (TPMS), blood pressure.
- **Bosch BME280-type** combo sensors: humidity + pressure + temperature in one tiny package (phones, weather stations).
- **CMOS image sensors** in every phone camera; **MEMS microphones**; **gyroscopes** for image stabilisation.

<a id="u05-limitations-of-silicon-shows-balanced-thinking"></a>
### Limitations of silicon (shows balanced thinking)
- Ordinary silicon electronics struggle above ~**150 °C** (leakage) → **SOI, SiC** for harsh environments.
- **Brittle** (cracks under shock if badly designed).
- **Not piezoelectric** → needs ZnO/AlN films for SAW/BAW sensors; senses light only below ~1.1 µm wavelength (IR needs other materials).
- Piezoresistance is **temperature-sensitive** → needs compensation.
- Needs coatings for **chemical and biological** sensing and for biocompatibility.
- Clean-room fabrication is costly for **small volumes**.

> 📝 **Exam tip (C-8a, 10 marks):** one-line definition → 10 numbered advantages with one example each → Fig 5.9 (bulk micromachined diaphragm) → 3 real examples → 2–3 limitations. That's about 2 pages and safely 10/10.

---

<a id="u05-t-future"></a>
<a id="u05-55-future-scope-of-research-in-smart-sensors-"></a>
## 5.5 Future scope of research in smart sensors 🟠

![Fig 5.10: Future research directions](assets/05_future.png)

*Fig 5.10: Nine research directions. **Draw 6 of these as boxes** for "future scope" or "emerging trends".*

| Direction | What researchers are working on |
|---|---|
| **Edge AI / TinyML** | running machine learning **inside** the sensor or its microcontroller; neuromorphic and in-sensor computing ([Unit 6](#u06-t-ai)) |
| **Self-powered sensors** | energy harvesting from light, vibration (piezo), heat (thermoelectric), radio waves, and **triboelectric nanogenerators** → battery-free IoT |
| **Flexible, stretchable, printed** | electronic skin, tattoo and textile sensors, roll-to-roll printing |
| **Nanomaterials** | graphene, carbon nanotubes, MXenes, MOFs, metal-oxide nanowires for **ppb sensitivity and better selectivity** |
| **Bio and medical sensing** | non-invasive glucose, sweat and breath analysis, implantable and **biodegradable** sensors |
| **Multi-sensor fusion, e-nose, e-tongue** | sensor arrays + pattern recognition to "smell" and "taste" (food freshness, disease detection) |
| **Ultra-low-power communication** | BLE, NB-IoT, LoRa, backscatter, 5G/6G massive IoT |
| **Security and trust** | on-chip encryption, PUF (physically unclonable function) IDs, tamper detection, privacy |
| **New platforms** | 3-D/chiplet integration, **quantum sensors** (e.g., NV-centre magnetometers), digital twins, green and recyclable electronics |
| **Self-calibration and long life** | drift correction, self-healing materials, remote recalibration |
| **Standardisation** | interoperability (IEEE 1451, Matter, oneM2M) |

**Mnemonic: "A SEN-SMART future"** → **A**I, **S**elf-power, **E**-skin (flexible), **N**anomaterials, **S**ecurity, **M**edical, **A**rrays (e-nose), **R**adio (low-power), **T**iny new platforms.

---

<a id="u05-unit-5-15-mark-answer-skeleton-matches-c-8-of-2024-25"></a>
## Unit 5: 15-mark answer skeleton (matches C-8 of 2024-25)

| Part | Headings | Draw |
|---|---|---|
| (a) Advantages of silicon technology [10] | one-liner → 10 numbered advantages with examples → micromachining diagram → real products → limitations | **Fig 5.8 table**, **Fig 5.9a** |
| (b) How interface circuits affect performance [5] | interface chain → 6 parameters (accuracy, resolution/SNR, sensitivity/linearity, stability, loading/self-heating, speed/power) → bridge + INA example | **Fig 5.2**, Fig 5.3 |

Full answer: [PYQ 2024-25, Q8](#pyq-q8).

---

<a id="u05-likely-mcqs-unit-5"></a>
## Likely MCQs (Unit 5)

1. The component that most enhances smart-sensor accuracy is the: (a) interface circuit (b) external memory (c) power circuit (d) fibre optic
2. An instrumentation amplifier is preferred because it has high: (a) output impedance (b) CMRR and input impedance (c) noise (d) offset
3. A 12-bit ADC with V_ref = 3.3 V has an LSB of about: (a) 3.3 mV (b) 0.8 mV (c) 80 µV (d) 8 mV
4. Piezoelectric sensors are interfaced using a: (a) TIA (b) charge amplifier (c) Wheatstone bridge (d) comparator
5. Silicon's band gap is about: (a) 0.67 eV (b) 1.12 eV (c) 3.4 eV (d) 5.5 eV
6. Anisotropic KOH etching of (100) silicon gives walls at: (a) 45° (b) 54.7° (c) 60° (d) 90°
7. The quarter-bridge output is approximately: (a) V_s ΔR/R (b) V_s ΔR/(2R) (c) V_s ΔR/(4R) (d) V_s R/ΔR
8. Removing a sacrificial layer to free a beam is: (a) bulk micromachining (b) surface micromachining (c) screen printing (d) anodization
9. The minimum sampling rate for a signal with highest frequency f_max is: (a) f_max (b) 2 f_max (c) f_max/2 (d) 10 f_max

<details><summary>Answers</summary>

1-a, 2-b, 3-b, 4-b, 5-b, 6-b, 7-c, 8-b, 9-b
</details>

<a id="u05-quick-quiz-write-23-lines-each"></a>
## Quick quiz (write 2–3 lines each)

1. Name the front-end circuit for (i) an RTD, (ii) a photodiode, (iii) a piezo sensor, (iv) a humidity capacitor.
2. Why does high CMRR matter for a sensor connected by long wires?
3. Give any five advantages of silicon for smart sensors.
4. A full bridge with V_s = 10 V and ΔR/R = 0.001 gives what output?
5. Name three future research directions in smart sensors.

<details><summary>Answers</summary>

1. (i) Wheatstone bridge / constant-current + INA, (ii) TIA, (iii) charge amplifier, (iv) C-to-frequency or C-to-digital converter.
2. Noise (e.g., 50 Hz hum) is picked up equally on both wires (common mode); a high-CMRR amplifier rejects it and keeps only the difference signal.
3. Mechanical strength, many sensing effects, CMOS integration, batch fabrication/low cost, miniaturisation (MEMS) (also micromachining, native oxide, reliability, low power, mature ecosystem).
4. V_out ≈ V_s × ΔR/R = 10 × 0.001 = **10 mV**.
5. Edge AI/TinyML, self-powered (energy harvesting) sensors, flexible/wearable and nanomaterial sensors (also bio-sensing, security, quantum).
</details>

<a id="u05-pyqs-from-this-unit"></a>
## PYQs from this unit

| Question | Marks | Solution |
|---|---|---|
| Component critical for accuracy of smart sensors (A-I) | 1 | [Solved](#pyq-q1) |
| Why silicon technology is used in smart sensors (A-VI) | 1 | [Solved](#pyq-q1) |
| Advantages of silicon technology in smart sensors (C-8a) | 10 | [Solved](#pyq-q8) |
| How interface circuits affect smart-sensor performance (C-8b) | 5 | [Solved](#pyq-q8) |


---

<a id="u06-start"></a>

<a id="u06-unit-6--recent-trends-in-smart-sensors-day-to-day-life-evolving-sensors-and-their-architecture"></a>
# Unit 6 · Recent Trends in Smart Sensors: Day-to-Day Life, Evolving Sensors and Their Architecture

[⬅ Unit 5](#u05-start) · [README](#readme-start) · [Next: Extra Unit 7 ➡](#u07-start)

**Syllabus (5 L):** Recent trends in smart sensors for day-to-day life, evolving sensors and their architecture.

**PYQ hits: 3 questions, 20 marks (2024-25): B-6 (healthcare and agriculture applications, 5), C-9a (role of AI, 8), C-9b (future impact on consumer electronics, 7).**
🔴 **Only 5 lecture hours but 20 marks: the best marks-per-hour unit in the paper.** Questions here are "discuss / predict" type: a good structure and examples score well.

| Topic | Tier | PYQ hits |
|---|---|---|
| [6.1 Smart sensors in day-to-day life](#u06-t-daily) | 🟠 | links to B-4, A-XI |
| [6.2 Emerging applications: healthcare and agriculture](#u06-t-health-agri) | 🔴 | B-6 (5) |
| [6.3 Evolving sensors (four generations)](#u06-t-evolving) | 🟠 | syllabus line |
| [6.4 Evolving architecture: edge, fog, cloud](#u06-t-arch) | 🟠 | syllabus line |
| [6.5 Role of AI in smart-sensor performance](#u06-t-ai) | 🔴🔴 | C-9a (8) |
| [6.6 Future impact on consumer electronics](#u06-t-consumer) | 🔴 | C-9b (7) |

<!-- fig 06_mindmap | Fig 6.1: Unit 6 mind map -->
![Fig 6.1: Unit 6 mind map](assets/06_mindmap.png)

*Fig 6.1: Unit 6 mind map*

<details><summary>Mermaid source (06_mindmap)</summary>

```mermaid
mindmap
  root((Unit 6))
    Day to day life
      Smartphone
      Home car city
    Healthcare
      Wearables CGM
      Remote monitoring
    Agriculture
      Soil moisture
      LoRa gateway
      Drip automation
    Evolving sensors
      Conventional
      Smart
      Networked
      Intelligent AI
    Architecture
      Edge
      Fog
      Cloud
    AI role
      Calibration drift
      Fusion e-nose
      TinyML
    Consumer future
      Health wearables
      Context aware
      AR VR
```

</details>
<!-- /fig -->

---

<a id="u06-t-daily"></a>
<a id="u06-61-smart-sensors-in-day-to-day-life-"></a>
## 6.1 Smart sensors in day-to-day life 🟠

**Kid version:** from the moment your phone alarm rings (it knew you were asleep from the accelerometer) to the moment the streetlight switches on (light sensor), smart sensors are quietly watching and helping. You meet **dozens of them every day** without noticing.

![Fig 6.2: Smartphone sensors](assets/06_smartphone.png)

*Fig 6.2: A smartphone holds 10–15 smart sensors. **Draw a phone outline with 6 labelled sensors**, a quick, high-scoring diagram for any "day-to-day life" question.*

![Fig 6.3: Smart sensors in daily life](assets/06_daily_life.png)

*Fig 6.3: Smart sensors in nine everyday places.*

| Place | Smart sensors | What they do for you |
|---|---|---|
| **Phone** | accelerometer, gyro, magnetometer, barometer, proximity, light, fingerprint, camera, MEMS mic | auto-rotate, steps, maps, unlock, photos, voice assistant |
| **Wearables** | PPG (optical heart rate), SpO₂, ECG, skin temperature, IMU | fitness, sleep, health alerts, fall detection |
| **Home** | PIR motion, door/window contact, smoke and CO alarms, smart thermostat, smart meter | security, safety, comfort, energy saving |
| **Car** | airbag accelerometer, TPMS, parking ultrasonic, rain and light sensors, lidar/radar/camera (ADAS) | safety, comfort, driver assistance |
| **Appliances** | washing-machine load and turbidity sensors, fridge temperature, AC with room sensor, robot vacuum lidar | saves water, power and effort |
| **City** | AQI stations, smart streetlights, smart parking, traffic cameras, water-level sensors | cleaner, safer, less wasteful city |
| **Shopping and travel** | RFID/NFC, FASTag (RFID), QR/barcode cameras, people counters | contactless payment and toll, stock tracking |

**Recent trends in a nutshell (mnemonic "SMALL-WISE"):** **S**maller (MEMS), **M**ulti-sensor combo chips, **A**I on the chip, **L**ow power / energy harvesting, **L**ow cost; **W**ireless, **I**ntegrated with the cloud, **S**ecure, **E**verywhere (wearable, flexible).

---

<a id="u06-t-health-agri"></a>
<a id="u06-62-emerging-applications-of-smart-sensors-in-healthcare-and-agriculture-"></a>
## 6.2 Emerging applications of smart sensors in healthcare and agriculture 🔴

**PYQ hit: B-6 "What are the emerging applications of smart sensors in healthcare and agriculture?" (5 marks).**

<a id="u06-a-healthcare"></a>
### (a) Healthcare

![Fig 6.4: Healthcare applications](assets/06_healthcare.png)

*Fig 6.4: Nine emerging healthcare uses. The big idea: from "hospital, once in a while" to "home, all the time".*

| Application | Sensor | Example |
|---|---|---|
| **Wearable vital-sign monitoring** | PPG (light shone into skin, reflected light varies with blood flow), ECG electrodes, temperature | smartwatches detect irregular heart rhythm, track SpO₂ |
| **Continuous glucose monitoring (CGM)** | tiny electrochemical (enzyme) needle sensor under the skin | patch reads glucose every few minutes; no finger pricks (e.g., Abbott FreeStyle Libre, Dexcom) |
| **Remote patient monitoring / telemedicine** | BP cuff, SpO₂, weight, ECG → Bluetooth → phone → cloud | doctor sees trends; elderly and rural patients avoid travel |
| **Fall detection and elderly care** | accelerometer + gyroscope + AI | watch calls emergency contacts after a hard fall |
| **Smart patches, e-skin** | flexible printed sensors | sweat analysis, wound monitoring, hydration |
| **Ingestible and implantable** | capsule camera, pill with sensor, implanted pressure sensors | gut imaging, medicine adherence, heart-failure monitoring |
| **Smart hospital** | smart beds (pressure), infusion-pump sensors, RFID asset tags | prevents bedsores, tracks equipment, ICU alarms |
| **Breath analysis (e-nose)** | gas-sensor arrays + AI | research on early detection of some diseases |
| **Epidemic screening** | IR thermal cameras, contactless thermometers | fever screening during COVID-19 |

<a id="u06-b-agriculture-precision--smart-farming"></a>
### (b) Agriculture (precision / smart farming)

![Fig 6.5: Smart farm system](assets/06_smart_farm.png)

*Fig 6.5: Field sensors → long-range gateway → cloud/edge AI → automatic irrigation and alerts. **Draw this** for the agriculture half of B-6.*

| Application | Sensor | Benefit |
|---|---|---|
| **Smart irrigation** | capacitive soil-moisture sensors, weather station | water only where and when needed (drip + valve) |
| **Soil health** | NPK, pH, electrical conductivity (EC), soil temperature | right fertiliser dose, less waste |
| **Crop health and disease warning** | leaf-wetness, T & RH (fungal-risk models), multispectral cameras on drones (NDVI) | spray early, only on affected patches |
| **Greenhouse automation** | T, RH, CO₂, light | fans, foggers, shades and CO₂ dosing automatically |
| **Livestock monitoring** | collars with GPS, accelerometer, temperature | detects illness, heat (oestrus), theft |
| **Storage and supply chain** | T, RH, gas (ethylene, CO₂) in warehouses and trucks | less spoilage of grain and fruit |
| **Water management** | ultrasonic water-level, flow meters | tank and canal monitoring |

<a id="u06--exam-ready-answer-b-6-5-marks"></a>
### ✍️ Exam-ready answer (B-6, 5 marks)

> **Answer:** *Smart sensors (sensors with on-board processing and communication) are creating new applications in both fields:*
>
> ***Healthcare:** (1) wearable monitors measure heart rate (PPG), SpO₂ and ECG continuously and alert for irregular rhythm; (2) continuous glucose monitors replace finger pricks for diabetics; (3) remote patient monitoring sends BP, SpO₂ and weight to doctors through the cloud (telemedicine); (4) accelerometer + AI give fall detection for the elderly; (5) flexible patches, ingestible pills and smart hospital beds are emerging.*
>
> ***Agriculture:** (1) soil-moisture sensors + drip valves give smart irrigation and save water; (2) NPK, pH and EC sensors guide fertiliser use; (3) leaf-wetness and weather sensors warn of disease, and drones map crop health (NDVI); (4) greenhouse T/RH/CO₂ control; (5) livestock collars track health and location; data goes over LoRaWAN/NB-IoT to a cloud dashboard on the farmer's phone (Fig 6.5).*
>
> *Overall they give real-time data, early warning, lower cost and less waste.*

---

<a id="u06-t-evolving"></a>
<a id="u06-63-evolving-sensors-"></a>
## 6.3 Evolving sensors 🟠

**Kid version:** sensors grew up like people. Baby sensor (just feels), school kid (can do sums: smart sensor), teenager with a phone (talks to the network), and adult (thinks and decides alone: AI sensor).

![Fig 6.6: Evolution of sensors](assets/06_evolution.png)

*Fig 6.6: Four generations of sensors. **Draw this staircase** for "evolving sensors".*

| Generation | What is added | Output | Example |
|---|---|---|---|
| **1 Conventional sensor** | only the sensing element | analog, needs external electronics | thermistor, strain gauge |
| **2 Smart sensor** | signal conditioning, ADC, microcontroller, self-test, calibration memory (TEDS) | digital, calibrated | digital humidity/temperature chip, IEEE 1451 transducers |
| **3 Networked / wireless smart sensor** | radio, protocol stack, power management | packets over a network | wireless sensor network (WSN) nodes, BLE/LoRa sensors |
| **4 Intelligent (AI) sensor** | on-chip machine learning, sensor fusion, self-calibration, local decisions | events/decisions ("fall detected") | IMUs with a built-in ML core (e.g., ST LSM6DSOX), image sensors with on-chip AI (e.g., Sony IMX500) |

> ⚠️ **Note:** books number these stages differently (some say "smart → intelligent → cognitive"). The idea that is always rewarded: **each step moves processing closer to the sensing element**.

**Other "evolving sensor" trends worth naming:** MEMS and NEMS miniaturisation; **combo sensors** (pressure + humidity + temperature + gas in one package); **sensor hubs** in phones (a low-power co-processor that handles sensors while the main CPU sleeps); **flexible / printed** sensors; **self-powered** sensors; **software-defined / virtual sensors**.

---

<a id="u06-t-arch"></a>
<a id="u06-64-evolving-sensor-architecture-edge-fog-and-cloud-"></a>
## 6.4 Evolving sensor architecture: edge, fog and cloud 🟠

![Fig 6.7: Edge, fog and cloud](assets/06_edge_fog_cloud.png)

*Fig 6.7: Three-tier architecture. **Draw three stacked boxes** with arrows up (data) and down (commands).*

| | **Edge** (smart sensor / device) | **Fog** (gateway / local server) | **Cloud** (data centre) |
|---|---|---|---|
| Where | on or next to the sensor | in the building, farm or factory | far away, on the internet |
| Job | sense, condition, filter, TinyML inference, instant decisions | collect from many sensors, local rules, protocol translation, short-term storage | big storage, training AI, long-term analytics, dashboards |
| Delay (typical) | < 10 ms | 10–100 ms | 100 ms to seconds |
| Example | smartwatch detects a fall | farm gateway turns pumps on | hospital analytics over months |

**How the architecture evolved:**
1. **Centralised:** analog sensors wired to one computer/PLC.
2. **Distributed (fieldbus):** digital smart sensors on a bus (CAN, Modbus, HART).
3. **Wireless sensor networks:** battery nodes in star or mesh topologies.
4. **IoT cloud:** sensors → gateway → internet → cloud.
5. **Edge–fog–cloud (today):** decisions pushed back to the edge, because sending everything to the cloud is slow, power-hungry, costly and a privacy risk.

**Why move intelligence to the edge (mnemonic "FLiP-PO"):** **F**aster, **L**ess bandwidth, **P**ower saving (radio costs most energy), **P**rivacy, works **O**ffline.

---

<a id="u06-t-ai"></a>
<a id="u06-65-role-of-ai-in-enhancing-the-performance-of-smart-sensors-"></a>
## 6.5 Role of AI in enhancing the performance of smart sensors 🔴🔴

**PYQ hit: C-9a "Discuss the role of AI in enhancing the performance of smart sensors." (8 marks).**

**Kid version:** a sensor is like a new employee who reports numbers. AI is the experienced manager who knows "that number is wrong because it's hot today", "these three reports together mean a fire", and "only call me when something important happens".

![Fig 6.8: Roles of AI](assets/06_ai_roles.png)

*Fig 6.8: Nine ways AI improves smart sensors. Mnemonic in card order: "**C**alm **D**ogs **F**ind **S**nacks **A**nd **P**lay **V**ery **E**nergetically **E**veryday" → Calibration, Drift, Fusion, Selectivity, Anomaly, Prediction, Virtual sensors, Edge AI, Energy saving.*

| # | Role of AI | How it works | Example |
|---|---|---|---|
| 1 | **Calibration and linearisation** | regression / neural network maps the raw non-linear output to the true value; needs fewer calibration points | thermistor or gas-sensor calibration |
| 2 | **Drift and cross-sensitivity compensation** | model learns how temperature, humidity and ageing shift the output and subtracts the effect | MOS gas and CO₂ sensors (Fig 6.10) |
| 3 | **Multi-sensor fusion** | combines several sensors (Kalman filter, neural nets) for an estimate better than any single one | phone orientation from accel + gyro + magnetometer; cars fuse camera + radar + lidar |
| 4 | **Selectivity (e-nose / e-tongue)** | pattern recognition (PCA, SVM, neural nets) on an array of partly-selective sensors identifies gases or odours | food freshness, leak identification |
| 5 | **Anomaly and fault detection, self-diagnosis** | learns normal behaviour, flags unusual readings, stuck or tampered sensors | industrial IoT, security |
| 6 | **Predictive maintenance** | vibration, temperature and current patterns predict failure | motors, pumps, wind turbines |
| 7 | **Soft (virtual) sensors** | estimates a hard-to-measure quantity from easy measurements | battery state of charge; product quality in a chemical plant |
| 8 | **Edge AI / TinyML** | small quantised models run on a microcontroller or on the sensor itself | activity recognition in an IMU's ML core, keyword spotting, on-chip person detection in image sensors |
| 9 | **Data reduction and energy saving** | send events, not raw data; adaptive sampling; wake the main CPU only when needed | months more battery life |

![Fig 6.9: AI pipeline](assets/06_ai_pipeline.png)

*Fig 6.9: AI pipeline of an intelligent sensor: trained in the cloud, compressed (TinyML), run on the sensor. **Draw this** in C-9a.*

![Fig 6.10: AI drift compensation](assets/06_drift.png)

*Fig 6.10: Illustration (simulated data) of AI drift and temperature compensation of a CO₂ sensor.*

**Real examples to quote:**
- **ST LSM6DSOX:** an inertial sensor with a built-in **Machine Learning Core** (decision trees) that recognises activities (walking, running, driving) inside the sensor, so the main processor can sleep.
- **Sony IMX500:** an **intelligent vision sensor** that runs AI (e.g., person detection) on the image-sensor chip and sends only metadata, not video, which also helps privacy.
- **Smartwatches:** AI on PPG/ECG data flags irregular heart rhythm; IMU + AI detects hard falls.
- **Phones:** sensor fusion + AI for step counting, screen-on gestures and image processing.

**Challenges of AI in sensors (add 2 lines for balance):** small memory and power on MCUs, need for labelled training data, models can drift as sensors age (need retraining / OTA updates), explainability, security of models and data.

<a id="u06--exam-ready-answer-c-9a-8-marks--outline"></a>
### ✍️ Exam-ready answer (C-9a, 8 marks) — outline

1. **Intro (2 lines):** a smart sensor senses and processes; AI (machine learning) adds the ability to learn patterns, so the sensor becomes **intelligent**.
2. **Roles (8 points, 2 lines each):** calibration/linearisation; drift and cross-sensitivity compensation; sensor fusion; selectivity (e-nose); anomaly/fault detection; predictive maintenance; soft sensors; edge AI/TinyML + data and energy saving.
3. **Diagram:** Fig 6.9 (pipeline) or Fig 6.8 as a 3×3 table.
4. **Examples:** LSM6DSOX MLC, Sony IMX500, smartwatch fall detection.
5. **Conclusion:** AI improves accuracy, reliability, selectivity, speed and battery life; challenges are limited resources and the need for data.

Full answer: [PYQ 2024-25, Q9](#pyq-q9).

---

<a id="u06-t-consumer"></a>
<a id="u06-66-future-impact-of-smart-sensor-technologies-on-consumer-electronics-"></a>
## 6.6 Future impact of smart-sensor technologies on consumer electronics 🔴

**PYQ hit: C-9b "Predict the future impact of smart sensor technologies on consumer electronics." (7 marks).**

**Kid version:** today you tell your gadgets what to do. Tomorrow's gadgets will **notice** what you need and do it: the light dims when you fall asleep, the watch warns you before you feel ill.

![Fig 6.11: Future of consumer electronics](assets/06_consumer_future.png)

*Fig 6.11: Nine predictions (eight impacts + challenges). **Draw 6 of these as boxes** for C-9b.*

| Prediction | What will change |
|---|---|
| **1 Health on the wrist and in the ear** | watches, rings and earbuds moving towards medical-grade tracking (BP, glucose trends, stress, sleep stages), with early-warning alerts |
| **2 Context-aware devices** | phones and laptops sense where you are and what you're doing and adapt (silent in meetings, driving mode) |
| **3 Natural interfaces** | voice, gesture (radar, ToF), gaze and expression instead of buttons and touch |
| **4 AR/VR and spatial computing** | depth sensors (ToF, LiDAR), eye-tracking and IMUs build a live 3-D map of the room |
| **5 Smart homes that learn** | occupancy, air-quality and energy sensors give automatic comfort and savings; common standards (e.g., Matter) improve interoperability |
| **6 Always-on, ultra-low power** | edge AI at µW, energy-harvesting and battery-free sensors |
| **7 Cars as consumer devices** | driver-monitoring cameras, cabin air quality, ADAS sensor fusion |
| **8 Cheaper, smaller, flexible** | printed and foldable sensors in clothes, packaging and toys |
| **Challenges** | privacy and data security, e-waste, battery life, accuracy of health claims, over-dependence |

> 📝 **Exam tip:** "Predict" questions reward **specific, reasoned predictions** ("because MEMS cost is falling and edge AI runs at µW, …") plus a short **challenges** paragraph. Use present examples (smartwatch ECG, phone face unlock, smart speakers) as evidence.

---

<a id="u06-unit-6-15-mark-answer-skeleton-matches-c-9-of-2024-25"></a>
## Unit 6: 15-mark answer skeleton (matches C-9 of 2024-25)

| Part | Headings | Draw |
|---|---|---|
| (a) Role of AI [8] | intro → 8 roles with examples → real chips → challenges → conclusion | **Fig 6.9** (pipeline) |
| (b) Future impact on consumer electronics [7] | intro → 6–8 predictions with reasons → challenges → conclusion | **Fig 6.11** as boxes, or Fig 6.7 |

---

<a id="u06-likely-mcqs-unit-6"></a>
## Likely MCQs (Unit 6)

1. Smart sensors are important because they: (a) are always cheaper (b) provide real-time data with better accuracy (c) have limited range (d) are manually operated
2. PPG sensors in smartwatches measure heart rate using: (a) sound (b) light (c) magnetism (d) pressure
3. Running ML inference on a microcontroller is called: (a) cloud computing (b) TinyML (c) big data (d) SCADA
4. Combining accelerometer, gyroscope and magnetometer data is: (a) sensor fusion (b) calibration (c) anodization (d) quantisation
5. The layer with the lowest latency is the: (a) cloud (b) fog (c) edge (d) data centre
6. A sensor array + pattern recognition used to identify smells is an: (a) e-nose (b) e-ink (c) e-skin (d) e-paper
7. NDVI maps in farming come from: (a) soil sensors (b) multispectral cameras on drones/satellites (c) pH sensors (d) RFID
8. A "soft sensor" is: (a) a flexible sensor (b) a model that estimates a quantity from other measurements (c) a rubber sensor (d) a cheap sensor

<details><summary>Answers</summary>

1-b, 2-b, 3-b, 4-a, 5-c, 6-a, 7-b, 8-b
</details>

<a id="u06-quick-quiz-write-23-lines-each"></a>
## Quick quiz (write 2–3 lines each)

1. Name six sensors in a smartphone and one use of each.
2. Give three healthcare and three agriculture applications of smart sensors.
3. What does each generation add in the evolution conventional → smart → networked → intelligent sensor?
4. Why is processing moved from the cloud to the edge? Give four reasons.
5. Explain, with an example, how AI compensates sensor drift.

<details><summary>Answers</summary>

1. Accelerometer (rotation, steps), gyroscope (gaming, stabilisation), magnetometer (compass), barometer (floor level), proximity (screen off near ear), ambient light (brightness); also fingerprint, camera, MEMS mic.
2. Healthcare: wearable ECG/PPG, CGM, remote patient monitoring (also fall detection). Agriculture: smart irrigation with soil moisture, soil NPK/pH, livestock collars (also disease warning, greenhouse control).
3. Smart adds conditioning + ADC + MCU + self-test; networked adds radio and protocols; intelligent adds on-chip ML, fusion and local decisions.
4. Faster response, less bandwidth, lower power (radio is costly), privacy, works offline.
5. A model is trained on data from the sensor and a reference at different temperatures, humidities and ages; it learns the error pattern and subtracts it. Example: a CO₂ sensor whose raw reading drifts ~60 ppm in 6 months stays within ~±10 ppm after AI correction (Fig 6.10, illustrative).
</details>

<a id="u06-pyqs-from-this-unit"></a>
## PYQs from this unit

| Question | Marks | Solution |
|---|---|---|
| Emerging applications in healthcare and agriculture (B-6) | 5 | [Solved](#pyq-q6) |
| Role of AI in enhancing smart-sensor performance (C-9a) | 8 | [Solved](#pyq-q9) |
| Future impact on consumer electronics (C-9b) | 7 | [Solved](#pyq-q9) |
| Adoption of smart sensors is important because… (A-XI) | 1 | [Solved](#pyq-q1) |


---

<a id="u07-start"></a>

<a id="u07-extra-unit-7--iot-basics-outside-the-syllabus"></a>
# Extra Unit 7 · IoT Basics (OUTSIDE the syllabus)

[⬅ Unit 6](#u06-start) · [README](#readme-start) · [Next: Last-minute revision ➡](#u99-start)

> ⚠️ **Why this unit exists:** the official OEC-AIML 701A syllabus is about **smart sensors** (Units 1–6). It has no unit on IoT architecture, protocols or communication models. But the 2024-25 paper asked **A-VII "What does IoT-A stand for?"**, which is general IoT knowledge. This short unit covers the general IoT basics most likely to appear as **1-mark MCQs**. Read it **last**, after Units 1–6.
>
> **Outside-syllabus questions in the 2024-25 paper: only A-VII (1 mark).** Everything else maps to Units 1–6.

**PYQ hit: A-VII (1 mark).**

| Topic | Tier | PYQ hits |
|---|---|---|
| [7.1 What is IoT?](#u07-t-def) | 🟢 | |
| [7.2 Layered IoT architectures](#u07-t-layers) | 🟢 | |
| [7.3 IoT-A and the Architectural Reference Model](#u07-t-iota) | 🟠 | A-VII |
| [7.4 Physical and logical design, communication models](#u07-t-design) | 🟢 | |
| [7.5 IoT protocols and wireless technologies](#u07-t-protocols) | 🟢 | |
| [7.6 IoT levels, M2M vs IoT, SDN/NFV](#u07-t-levels) | 🟢 | |

<!-- fig 07_mindmap | Fig 7.1: Extra Unit 7 mind map -->
![Fig 7.1: Extra Unit 7 mind map](assets/07_mindmap.png)

*Fig 7.1: Extra Unit 7 mind map*

<details><summary>Mermaid source (07_mindmap)</summary>

```mermaid
mindmap
  root((IoT basics))
    Definition
      Things
      Connectivity
      Data and action
    Architecture
      3 layer
      5 layer
      IoT-A ARM
    Design
      Physical
      Logical
      Comm models
    Protocols
      MQTT CoAP
      6LoWPAN
      BLE LoRaWAN NB-IoT
    Levels
      1 to 6
      M2M vs IoT
      SDN NFV
```

</details>
<!-- /fig -->

---

<a id="u07-t-def"></a>
<a id="u07-71-what-is-iot-"></a>
## 7.1 What is IoT? 🟢

> **Definition:** *The Internet of Things (IoT) is a network of physical objects ("things") with **sensors, actuators, processing and communication** that collect and exchange data over the internet, so that the data can be analysed and used to take **actions** with little or no human help.*

- The term "Internet of Things" is usually credited to **Kevin Ashton (1999)**, from his RFID supply-chain work at Procter & Gamble / MIT Auto-ID Center.
- **Characteristics (mnemonic "DISH-CC"):** **D**ynamic and self-adapting, **I**nteroperable protocols, **S**elf-configuring, **H**eterogeneous, **C**onnectivity with unique **identity** (IP address / ID), **C**ontext-aware and huge scale.
- **Building blocks:** things (sensors/actuators) → connectivity → gateway → cloud/data processing → user interface/application.

**Kid version:** IoT is like giving every object eyes (sensors), a mouth (network) and sometimes hands (actuators), and connecting them all to one big brain (the cloud) that helps them work together.

---

<a id="u07-t-layers"></a>
<a id="u07-72-layered-iot-architectures-"></a>
## 7.2 Layered IoT architectures 🟢

![Fig 7.2: 3-layer and 5-layer architectures](assets/07_layers.png)

*Fig 7.2: 3-layer and 5-layer IoT architectures. **Draw the 3-layer stack** for any "IoT architecture" question.*

| 3-layer | 5-layer |
|---|---|
| **Perception**: sensors, actuators, RFID | **Perception**: same |
| **Network**: moves data (Wi-Fi, BLE, LoRa, cellular, gateways) | **Transport**: moves data · **Processing (middleware)**: stores and analyses (cloud, databases, edge) |
| **Application**: delivers services (smart home, health) | **Application**: services · **Business**: manages the whole system, business models, privacy |

> 📝 **Link to our syllabus:** the **perception layer** is where all the smart sensors of Units 2–6 live; the **edge–fog–cloud** model ([Unit 6.4](#u06-t-arch)) shows where the processing happens.

---

<a id="u07-t-iota"></a>
<a id="u07-73-iot-a-and-the-iot-architectural-reference-model-arm-"></a>
## 7.3 IoT-A and the IoT Architectural Reference Model (ARM) 🟠

**PYQ hit: A-VII "What does IoT-A stand for?" → *Internet of Things – Architecture*.**

> ✅ **Verified:** **IoT-A = "Internet of Things – Architecture"**, a **European Union FP7 "lighthouse" research project (2010–2013)**. Its main result was the **IoT Architectural Reference Model (IoT ARM)**, published in the book *Enabling Things to Talk* (Bassi et al., Springer, 2013). (Sources: EU CORDIS project page 257521; the Springer book.)
> If the exam options say "IoT Architecture" or "Internet of Things Architecture", choose that one.

![Fig 7.3: IoT-A ARM](assets/07_iota_arm.png)

*Fig 7.3: IoT-A ARM: reference model → reference architecture → concrete architectures.*

**What it gives (3 levels):**
1. **Reference model:** common terms and concepts.
   - *Domain model:* users, physical entities, **virtual entities** (digital twins), devices (sensors, actuators, tags), resources, services.
   - *Information, functional, communication* models; and a *trust, security and privacy* model.
2. **Reference architecture:** a blueprint seen through **views** (functional, information, deployment) and **perspectives** (security and privacy, performance and scalability, availability and resilience, evolution and interoperability). The functional view has **functional groups**: Application, IoT Process Management, Service Organisation, Virtual Entity, IoT Service, Communication, Device, plus Management and Security across all of them.
3. **Guidelines** for deriving **concrete architectures** for real systems.

**Why it matters:** different IoT systems (different vendors, protocols) can be designed with the same vocabulary and blueprint, which improves **interoperability**.

**Kid version:** IoT-A is a "dictionary + house plan" for IoT. Everyone uses the same words (dictionary) and the same rooms (plan), but each family still builds their own house.

---

<a id="u07-t-design"></a>
<a id="u07-74-physical-and-logical-design-communication-models-"></a>
## 7.4 Physical and logical design; communication models 🟢

*(Terms from Bahga & Madisetti, "Internet of Things: A Hands-On Approach", the most common Indian IoT textbook.)*

- **Physical design:** the **things** (devices with unique IDs, sensors, actuators, processing, interfaces) and the **IoT protocols** at link, network, transport and application layers.
- **Logical design:** **functional blocks** (Device, Communication, Services, Management, Security, Application), **communication models** and **communication APIs** (**REST**-based: request–response over HTTP; **WebSocket**-based: full-duplex exclusive pair).

![Fig 7.4: Communication models](assets/07_comm_models.png)

*Fig 7.4: The four IoT communication models.*

| Model | How | Example |
|---|---|---|
| **Request–Response** | client sends a request, server replies; stateless | HTTP REST, CoAP |
| **Publish–Subscribe** | publishers send to a **topic** on a **broker**; subscribers to that topic receive it | MQTT |
| **Push–Pull** | producers push into a **queue**; consumers pull from it | message queues |
| **Exclusive Pair** | one long-lived, bi-directional, stateful connection | WebSocket |

<!-- fig 07_mqtt | Fig 7.5: MQTT publish-subscribe sequence -->
![Fig 7.5: MQTT publish-subscribe sequence](assets/07_mqtt.png)

*Fig 7.5: MQTT publish-subscribe sequence*

<details><summary>Mermaid source (07_mqtt)</summary>

```mermaid
sequenceDiagram
  participant S as Temperature sensor
  participant B as MQTT broker
  participant A as Phone app
  participant D as Dashboard
  A->>B: SUBSCRIBE home/kitchen/temp
  D->>B: SUBSCRIBE home/+/temp
  S->>B: PUBLISH home/kitchen/temp = 31.5
  B->>A: home/kitchen/temp = 31.5
  B->>D: home/kitchen/temp = 31.5
  Note over B: broker decouples sender and receivers
```

</details>
<!-- /fig -->

---

<a id="u07-t-protocols"></a>
<a id="u07-75-iot-protocols-and-wireless-technologies-"></a>
## 7.5 IoT protocols and wireless technologies 🟢

![Fig 7.6: IoT protocol stack](assets/07_protocol_stack.png)

*Fig 7.6: Example protocols at each layer.*

| Protocol | One-line meaning |
|---|---|
| **MQTT** | Message Queuing Telemetry Transport: light-weight **publish–subscribe** over **TCP**, via a broker; QoS levels 0, 1, 2 |
| **CoAP** | Constrained Application Protocol: REST-like (GET/PUT/POST/DELETE) over **UDP** for tiny devices |
| **HTTP / REST** | web request–response; heavier |
| **AMQP, XMPP, DDS** | enterprise messaging, chat-style messaging, real-time data distribution |
| **6LoWPAN** | IPv6 over Low-power Wireless Personal Area Networks: compresses IPv6 headers to fit 802.15.4 frames |
| **RPL** | routing protocol for low-power and lossy networks |
| **IEEE 802.15.4** | low-power, low-rate radio (PHY + MAC) used by **Zigbee**, Thread, 6LoWPAN |
| **BLE** | Bluetooth Low Energy: short range, phones and wearables |
| **LoRaWAN** | long range (km), very low data rate, years of battery: **LPWAN** in unlicensed bands |
| **NB-IoT / LTE-M** | cellular LPWAN in licensed bands |
| **RFID / NFC** | tag identification; NFC ≈ 4–10 cm, contactless payment |

![Fig 7.7: Range vs data rate](assets/07_range_rate.png)

*Fig 7.7: Range vs data rate for IoT wireless choices (typical, approximate values; real numbers depend on conditions and settings).*

**Mnemonic for MQTT vs CoAP:** "**M**QTT = **M**ailman with a post office (broker, TCP); **C**oAP = **C**ourier at your door (direct request, UDP)".

---

<a id="u07-t-levels"></a>
<a id="u07-76-iot-levels-m2m-vs-iot-sdn-and-nfv-"></a>
## 7.6 IoT levels, M2M vs IoT, SDN and NFV 🟢

![Fig 7.8: IoT levels](assets/07_levels.png)

*Fig 7.8: IoT deployment levels 1–6 (Bahga & Madisetti).*

<a id="u07-m2m-vs-iot"></a>
### M2M vs IoT

| | M2M (machine-to-machine) | IoT |
|---|---|---|
| Communication | point-to-point, often proprietary, non-IP (e.g., SMS, serial) | IP-based, internet scale |
| Focus | hardware, single application | software, data analytics, many applications |
| Data | stored on-premise | cloud |
| Example | vending machine reports stock by SMS | smart home with many devices and apps |

<a id="u07-sdn-and-nfv-one-line-each"></a>
### SDN and NFV (one line each)
- **SDN (Software-Defined Networking):** separates the **control plane** (decisions, in a central controller) from the **data plane** (forwarding, in switches), so the network is programmable.
- **NFV (Network Function Virtualisation):** runs network functions (firewall, router, load balancer) as **software on ordinary servers** instead of special boxes.

---

<a id="u07-likely-mcqs-extra-unit-7"></a>
## Likely MCQs (Extra Unit 7)

1. IoT-A stands for: (a) IoT Analytics (b) Internet of Things – Architecture (c) IoT Application (d) IoT Alliance
2. MQTT follows which model? (a) request–response (b) publish–subscribe (c) exclusive pair (d) push–pull
3. CoAP runs over: (a) TCP (b) UDP (c) FTP (d) SMTP
4. 6LoWPAN carries: (a) IPv4 over Wi-Fi (b) IPv6 over low-power radio (c) Bluetooth over IP (d) HTTP over LoRa
5. Zigbee is based on: (a) IEEE 802.11 (b) IEEE 802.15.4 (c) IEEE 802.3 (d) IEEE 1451
6. The layer where sensors sit is the: (a) application (b) perception (c) business (d) transport
7. Which is an LPWAN technology? (a) NFC (b) LoRaWAN (c) Ethernet (d) USB
8. SDN separates the: (a) sensor and actuator (b) control plane and data plane (c) cloud and fog (d) TCP and UDP

<details><summary>Answers</summary>

1-b, 2-b, 3-b, 4-b, 5-b, 6-b, 7-b, 8-b
</details>

<a id="u07-quick-quiz"></a>
## Quick quiz

1. Expand IoT-A and name its main output.
2. Name the layers of the 3-layer and 5-layer IoT architectures.
3. Compare MQTT and CoAP in two lines.
4. What is the difference between M2M and IoT?

<details><summary>Answers</summary>

1. Internet of Things – Architecture (EU FP7 project); main output: the IoT Architectural Reference Model (ARM).
2. 3-layer: perception, network, application. 5-layer: perception, transport, processing, application, business.
3. MQTT: publish–subscribe through a broker over TCP. CoAP: REST-style request–response over UDP for constrained devices.
4. M2M is point-to-point, often non-IP and single-application; IoT is IP-based, internet-scale, cloud and analytics, many applications.
</details>

<a id="u07-pyqs-from-this-unit"></a>
## PYQs from this unit

| Question | Marks | Solution |
|---|---|---|
| What does IoT-A stand for? (A-VII) | 1 | [Solved](#pyq-q1) |


---

<a id="u99-start"></a>

<a id="u99-99--last-minute-revision-1-block-per-unit"></a>
# 99 · Last-Minute Revision (1 block per unit)

[⬅ README](#readme-start) · Read this the night before and on the morning of the exam. 🔴 = Tier 1.

---

<a id="u99-unit-1--environmental-monitoring--12-marks-last-time"></a>
## Unit 1 · Environmental monitoring 🔴 (12 marks last time)

<img src="assets/01_monitoring_system.png" width="360" alt="IoT monitoring system thumbnail">

- **Parameters:** air (PM2.5, PM10, CO, NO₂, SO₂, O₃, CO₂), water (pH, DO, turbidity, TDS), soil (moisture, NPK), weather (T, RH, pressure), noise, radiation.
- **Measurement** = value once; **monitoring** = repeated measurement + compare with limits + act.
- **Why monitor ("HEAL PRICES"):** Health, Early warning, Action in real time, Laws, Policy, Resource saving, Industry/mine safety, Climate research, Ecosystems, Smart cities/farms.
- **IoT chain:** sense → condition → process → send → analyse → act (Fig 1.3).
- **Coal-mine damps:** Firedamp CH₄ (explosive 5–15 %, at roof) · Whitedamp CO (poison) · Blackdamp CO₂ (suffocation, at floor) · Stinkdamp H₂S · NOₓ, SO₂, H₂ · Afterdamp. Mnemonic **"My Cat Can Hear Nine Small Hens"**.
- **Mine system:** fixed + portable detectors → outstation → cable / leaky feeder / mesh → SCADA + tube bundle → alarm, **methane power trip**, ventilation, evacuation.
- **Top PYQs:** B-2 (why monitor) · C-11a (gases) · A-II, A-VIII → "real-time".

<a id="u99-unit-2--sensors--33-marks"></a>
## Unit 2 · Sensors 🔴🔴 (33 marks)

<img src="assets/02_saw_device.png" width="360" alt="SAW device thumbnail">

- **Classify 6 ways:** measurand · power (self-generating vs needs excitation) · output (analog/digital) · contact · principle · application.
- **Capacitive:** C = ε₀εᵣA/d; change ε (humidity), d (pressure) or A (position).
- **Resistive:** RTD R = R₀(1+αT) (Pt100 at 100 °C = 138.5 Ω) · NTC thermistor · strain gauge ΔR/R = GF·ε · piezoresistive pressure (full bridge on Si diaphragm).
- **SAW:** IDT on piezo substrate → Rayleigh wave · **f₀ = v/λ**, **τ = L/v**, **Δf = TCF·f₀·ΔT** · LiNbO₃ TCF ≈ −94 ppm/°C (sensor), ST-quartz ≈ 0 (reference) · wireless passive tags. Example: 87.2 MHz, −8.2 kHz/°C.
- **Humidity:** RH = p_v/p_s × 100 % · **capacitive** (polyimide / porous Al₂O₃, εᵣ water ≈ 80, linear) · **resistive** (ions, R falls exponentially, AC drive).
- **Gas sensors "CAT-IR-ELECTRO":** CH₄ → catalytic bead (bridge, % LEL) + NDIR · CO₂ → NDIR (4.26 µm) · CO, H₂S, NO₂, SO₂, O₂ → electrochemical (current ∝ ppm) · MOS SnO₂ (R falls in reducing gas, poor selectivity).
- **Top PYQs:** C-7a SAW · C-7b humidity · C-11b/c gas sensors · B-3 classify · A-III (all), A-V (gas), A-IX (fluid force).

<a id="u99-unit-3--characteristics-cpe-impedance--23-marks"></a>
## Unit 3 · Characteristics, CPE, impedance 🔴 (23 marks)

<img src="assets/03_nyquist_bode.png" width="360" alt="Nyquist and Bode thumbnail">

- **Static:** accuracy, precision, **sensitivity = Δout/Δin**, resolution, range/span, linearity (% FS), hysteresis, repeatability, drift, offset, selectivity.
- **Dynamic:** first-order y = 1 − e^(−t/τ); t₆₃ = τ, **t₉₀ = 2.3τ**; response and recovery time; bandwidth.
- **Calibration:** known inputs up and down, repeat, least-squares line, compute errors.
- **CPE:** Z = 1/[Q(jω)ⁿ], phase = −n·90° (n = 1 capacitor, 0.5 Warburg, 0 resistor); depressed semicircle. Uses: humidity phase angle, milk fat, biosensors.
- **EIS:** small AC (5–10 mV), sweep mHz–MHz, Nyquist + Bode, fit circuit (CNLS). Semicircle: Rs at left, Rs+R at right, top at **f = 1/(2πRC)**.
- **Equivalent circuits:** Rs + R‖C · Randles · R‖CPE · BVD for SAW/QCM. Importance **"U-PIE-SCOFF"**.
- **Smart sensor** = sensing + conditioning + ADC + MCU + memory + comms (IEEE 1451, TEDS).
- **Top PYQs:** C-10a/b · B-4 · A-IV (sensitivity), A-X (constant phase impedance), A-XI (real-time, accurate).

<a id="u99-unit-4--architecture--fabrication--6-marks"></a>
## Unit 4 · Architecture & fabrication 🟠 (6 marks)

<img src="assets/04_architecture.png" width="360" alt="Smart sensor architecture thumbnail">

- **Architecture:** sensing element → amp → filter → ADC → MCU (+ memory, TEDS) → comms; power management; actuator output.
- **Processes:** screen printing (thick film, paste, squeegee, firing) · photolithography (coat, bake, expose through mask, develop, etch, strip; positive vs negative resist) · electroplating (Faraday m = MIt/nF) · PVD (evaporation, sputtering) · CVD (gas reacts on hot substrate; LPCVD, PECVD) · **anodization** · **sol-gel** (sol → gel → dry → anneal; dip/spin coat).
- **Anodization:** metal = anode; 2Al + 3H₂O → Al₂O₃ + 6H⁺ + 6e⁻; porous honeycomb, ~2.5 nm/V. Uses: humidity dielectric, TiO₂ nanotube gas sensors, templates.
- **Top PYQs:** B-5 anodization · A-XII sol-gel → film deposition.

<a id="u99-unit-5--interface-silicon-future--17-marks"></a>
## Unit 5 · Interface, silicon, future 🔴 (17 marks)

<img src="assets/05_interface_chain.png" width="360" alt="Interface chain thumbnail">

- **Chain:** excitation → front-end → INA → filter → ADC → MCU → digital I/F.
- **Front-ends:** bridge (quarter: V_s·ΔR/4R) · INA G = (1 + 2R/R_G)(R₃/R₂), high CMRR · TIA V = −IR_f · charge amp V = −Q/C_f · C-to-f · ADC LSB = V_ref/2ᴺ (12-bit, 3.3 V → 0.806 mV).
- **Effect on performance:** accuracy, resolution/SNR, sensitivity/linearity, drift, loading/self-heating, speed/power.
- **Silicon (10):** mechanical, many effects, CMOS integration, batch/low cost, MEMS, micromachining (KOH 54.7°, sacrificial), SiO₂/Si₃N₄, purity/reliability, low power, mature ecosystem/scalability. Limits: >150 °C, brittle, not piezoelectric.
- **Future:** edge AI/TinyML, self-powered, flexible/wearable, nanomaterials, bio, e-nose, LPWAN, security, quantum/3-D.
- **Top PYQs:** C-8a (10!) · C-8b · A-I (interface circuits) · A-VI (scalability).

<a id="u99-unit-6--recent-trends--20-marks"></a>
## Unit 6 · Recent trends 🔴 (20 marks)

<img src="assets/06_ai_roles.png" width="360" alt="AI roles thumbnail">

- **Daily life:** phone (accel, gyro, mag, baro, proximity, light, fingerprint, camera, mic), wearables, home, car, city, farm.
- **Healthcare:** wearables (PPG, ECG, SpO₂), CGM, remote monitoring, fall detection, e-skin, smart pills. **Agriculture:** soil moisture + drip, NPK/pH, leaf wetness, NDVI drones, greenhouse, livestock collars, LoRaWAN.
- **Evolution:** conventional → smart → networked → intelligent (AI). **Architecture:** edge (<10 ms) → fog → cloud.
- **AI roles ("Calm Dogs Find Snacks And Play Very Energetically Everyday"):** Calibration, Drift, Fusion, Selectivity (e-nose), Anomaly, Prediction (maintenance), Virtual sensors, Edge AI/TinyML, Energy saving. Examples: LSM6DSOX MLC, Sony IMX500.
- **Consumer future:** health wearables, context-aware, natural UI, AR/VR, learning homes, always-on µW, cars, flexible; challenges: privacy, security, e-waste.
- **Top PYQs:** C-9a/b · B-6.

<a id="u99-extra-unit-7--iot-basics-outside-syllabus-"></a>
## Extra Unit 7 · IoT basics (outside syllabus) 🟢

- **IoT-A = Internet of Things – Architecture** (EU FP7, 2010–13) → IoT Architectural Reference Model (ARM).
- 3-layer: perception, network, application · 5-layer adds transport, processing, business.
- MQTT (pub-sub, TCP, broker) · CoAP (REST, UDP) · 6LoWPAN (IPv6 over 802.15.4) · LoRaWAN/NB-IoT (LPWAN).

---

<a id="u99-group-a-rapid-fire-2024-25-answers"></a>
## Group A rapid-fire (2024-25 answers)

| Q | Answer |
|---|---|
| I accuracy component | interface circuits |
| II env monitoring importance | real-time decision making |
| III resistive sensors measure | all of the above |
| IV key characteristic | sensitivity |
| V SAW typically for | gas detection (fuzzy) |
| VI why silicon | scalability and flexibility (fuzzy) |
| VII IoT-A | Internet of Things – Architecture |
| VIII IoT role in env monitoring | real-time data collection and analysis |
| IX pressure sensor function | measuring force exerted by a fluid |
| X fractional-order element | constant phase impedance |
| XI why adopt smart sensors | real-time data with better accuracy |
| XII sol-gel used for | film deposition |

<a id="u99-formulas-on-one-card"></a>
## Formulas on one card

| Formula | Use |
|---|---|
| C = ε₀εᵣA/d | capacitive sensors |
| R = R₀(1 + αT); ΔR/R = GF·ε | RTD; strain gauge |
| f₀ = v/λ; τ = L/v; Δf = TCF·f₀·ΔT | SAW |
| RH = p_v/p_s × 100 % | humidity |
| t₉₀ = 2.3τ | first-order response |
| Z_CPE = 1/[Q(jω)ⁿ]; θ = −n·90° | CPE |
| f_peak = 1/(2πRC) | Nyquist semicircle top |
| m = MIt/(nF) | electroplating |
| V_out ≈ V_s·ΔR/(4R) | quarter bridge |
| G = (1 + 2R/R_G)(R₃/R₂) | instrumentation amp |
| LSB = V_ref/2ᴺ; SNR ≈ 6.02N + 1.76 dB | ADC |


---

<a id="pyq-start"></a>

<a id="pyq-pyq-2024-25--internet-of-things-fully-solved"></a>
# PYQ 2024-25 · Internet of Things: fully solved

**Paper code:** OECAIDS701A / OECAIML701A · **Time:** 3 hours · **Full marks:** 70 · Source: `AIML 7th SEM.pdf` (IoT pages)

[⬅ README](#readme-start) · [PYQ analysis](#u00-start)

> ✍️ The paper asks for answers **"in their own words"**. Read these model answers, understand them, then **write them in your own sentences**. Draw every diagram marked **"Draw"**.
>
> 🔁 = the same idea appears elsewhere in this paper (no other years are on file yet).
> ⚠️ **Fuzzy** = the question or its options are unclear; the reason is given next to the answer.

**Jump to:** [Q1 Group A](#pyq-q1) · [Q2](#pyq-q2) · [Q3](#pyq-q3) · [Q4](#pyq-q4) · [Q5](#pyq-q5) · [Q6](#pyq-q6) · [Q7](#pyq-q7) · [Q8](#pyq-q8) · [Q9](#pyq-q9) · [Q10](#pyq-q10) · [Q11](#pyq-q11)

---

<a id="pyq-q1"></a>
<a id="pyq-q1--group-a-answer-any-ten-1--10"></a>
## Q1 · Group A (answer any ten, 1 × 10)

| # | Question | Answer (1 mark) | Notes |
|---|---|---|---|
| I | Which component is critical in enhancing the accuracy of smart sensors? | **(a) Interface circuits** | 🔁 C-8b · [Unit 5](#u05-t-interface) |
| II | Why is environmental parameter monitoring important for IoT systems? | **(c) Enhances real-time decision making** | 🔁 B-2 · [Unit 1](#u01-t-why) |
| III | Resistive sensors are commonly used to measure: | **(d) All of the above** (pressure: piezoresistive; temperature: RTD/thermistor; humidity: resistive RH sensor) | [Unit 2](#u02-t-resistive) |
| IV | Which of the following is a key characteristic of sensors? | **(a) Sensitivity** | [Unit 3](#u03-t-static) |
| V | Surface Acoustic Wave (SAW) sensors are typically used for: | **(b) Gas detection** ⚠️ *fuzzy* | SAW devices can sense all four; **gas/vapour sensing with a selective film is the classic SAW sensor use** (Wohltjen, 1979), so (b) is the most likely key. If your teacher's key says temperature, that is because of C-7a. 🔁 C-7a · [Unit 2](#u02-t-saw) |
| VI | Why is silicon technology commonly used in smart sensors? | **(c) Scalability and flexibility** ⚠️ *fuzzy* | (a) "cost effectiveness" is also true (batch fabrication). (c) is the broader, most likely intended answer. 🔁 C-8a · [Unit 5](#u05-t-silicon) |
| VII | IoT-A stands for ______. | **Internet of Things – Architecture** (EU FP7 project that produced the IoT Architectural Reference Model) | **Outside the syllabus** · [Extra Unit 7](#u07-t-iota) |
| VIII | What is the primary role of IoT in environmental monitoring? | **(c) Real-time data collection and analysis** | 🔁 B-2 · [Unit 1](#u01-t-why) |
| IX | What is the primary function of pressure sensors? | **(c) Measuring force exerted by a fluid** (pressure = force per unit area) | [Unit 2](#u02-t-pressure) |
| X | What does fractional-order element refer to in sensor design? | **(b) Constant phase impedance** (the constant phase element, CPE: Z = 1/[Q(jω)ⁿ]) | 🔁 C-10 · [Unit 3](#u03-t-cpe) |
| XI | The adoption of smart sensors is important because they: | **(b) Provide real-time data with better accuracy** | 🔁 B-4 · [Unit 3](#u03-t-smart) |
| XII | The sol-gel process is used in sensor fabrication for: | **(d) Film deposition** (thin oxide films by dip/spin coating) | [Unit 4](#u04-t-solgel) |

**Tip:** skip V and VI (the two fuzzy ones) if you are sure of the other ten.

---

<a id="pyq-group-b-answer-any-three-5--3"></a>
## Group B (answer any three, 5 × 3)

<a id="pyq-q2"></a>
<a id="pyq-q2--why-is-the-measurement-and-monitoring-of-environmental-parameters-crucial-in-iot-applications-5"></a>
### Q2 · Why is the measurement and monitoring of environmental parameters crucial in IoT applications? [5]
🔁 Linked: A-II, A-VIII · Notes: [Unit 1, §1.2](#u01-t-why)

**Environmental parameters** (temperature, humidity, toxic gases, particulate matter PM2.5/PM10, water quality, noise, radiation) decide the health and safety of people, animals and machines. **Measurement** finds the value once; **monitoring** measures it **continuously**, compares it with safe limits and triggers action.

**Why it is crucial in IoT applications:**
1. **Protects health:** people get alerts when air or water becomes harmful (AQI alerts for asthma patients, CO alarms at home).
2. **Early warning of disasters:** gas leaks, fires, floods and heat waves are caught **before** they cause damage.
3. **Real-time decisions and automatic control:** IoT sends data instantly, so fans, valves, pumps or sirens act without waiting for a person (e.g., a ventilation fan switches on when CO rises).
4. **Legal compliance and policy:** industries must report emissions to pollution control boards; city action plans (e.g., Delhi's GRAP) are triggered by AQI data.
5. **Saves resources:** soil-moisture sensors water crops only when needed; smart buildings save energy.
6. **Industrial and mine safety:** methane monitors cut power before an explosion can happen.
7. **Research and ecosystems:** long-term data for climate studies; dissolved-oxygen alarms save fish.

**Why IoT does it better than manual sampling:** 24 × 7 automatic readings, results in seconds instead of days, many cheap nodes for a dense map, cloud storage and AI prediction, and coverage of dangerous places (mines, sewers).

*Draw:* the monitoring chain **sense → condition → process → send → analyse → act** ([Fig 1.3](assets/01_monitoring_system.png)).

**Conclusion:** without continuous monitoring, problems are found only after the damage is done.

---

<a id="pyq-q3"></a>
<a id="pyq-q3--classify-different-types-of-sensors-used-in-iot-applications-5"></a>
### Q3 · Classify different types of sensors used in IoT applications. [5]
Notes: [Unit 2, §2.2](#u02-t-classify)

A **sensor** converts a physical, chemical or biological quantity into an electrical signal. IoT sensors can be classified in six ways:

1. **By measurand (what is measured):**
   - *Physical:* temperature, pressure, force, motion/acceleration, light, sound.
   - *Chemical:* gas, humidity, pH.
   - *Biological:* glucose, DNA, bacteria.
2. **By power requirement:**
   - *Self-generating:* produce their own output (thermocouple, piezoelectric, solar cell).
   - *Excitation-needing (modulating):* need an external supply (RTD, thermistor, strain gauge, capacitive sensor).
   - ⚠️ Books disagree on which group to call "active" and which "passive", so **describe both groups** instead of only naming them.
3. **By output:** *analog* (LM35, thermistor) and *digital* (DHT22, BME280 over I²C/SPI).
4. **By contact:** *contact* (thermocouple, soil probe) and *non-contact* (IR thermometer, ultrasonic, LiDAR).
5. **By working principle:** resistive, capacitive, inductive, piezoelectric, optical, acoustic (SAW), electrochemical, thermoelectric, Hall-effect.
6. **By application:** environmental, healthcare, automotive, agriculture, industrial and consumer.

*Draw:* the classification tree ([Fig 2.3](assets/02_classification.png)).

**In IoT**, digital, low-power smart sensors are preferred because they connect directly to microcontrollers and networks.

---

<a id="pyq-q4"></a>
<a id="pyq-q4--discuss-the-importance-of-smart-sensors-in-modern-iot-systems-5"></a>
### Q4 · Discuss the importance of smart sensors in modern IoT systems. [5]
🔁 Linked: A-XI · Notes: [Unit 3, §3.7](#u03-t-smart)

A **smart sensor** combines the sensing element with **signal conditioning, ADC, a microprocessor, memory and a communication interface** in one unit; the **IEEE 1451** standards define its interface and its **TEDS** (Transducer Electronic Data Sheet).

**Importance in modern IoT systems:**
1. **Accuracy:** self-calibration, linearisation and temperature compensation on the chip (e.g., the BME280 stores its own calibration constants).
2. **Self-diagnosis:** the sensor tests itself and flags faulty data (an airbag accelerometer runs a self-test at start-up).
3. **Real-time decisions at the edge:** processing on the sensor avoids a round trip to the cloud (a smoke detector acts instantly).
4. **Less data, less power:** sends events or averages instead of raw streams, saving bandwidth and battery.
5. **Digital, networked output:** I²C/SPI or wireless (BLE, Zigbee, LoRa) joins IoT networks directly; **TEDS gives plug-and-play** set-up.
6. **Small, cheap and low-power** (MEMS + CMOS), which makes **wearables, smart homes, smart farming, predictive maintenance and smart cities** possible.
7. **Security** features such as encryption can be built in.

*Draw:* conventional vs smart sensor chain ([Fig 3.15](assets/03_smart_vs_conventional.png)).

**Conclusion:** smart sensors turn raw measurements into trusted, network-ready information, which is what IoT needs.

---

<a id="pyq-q5"></a>
<a id="pyq-q5--how-is-anodization-used-in-smart-sensor-fabrication-5"></a>
### Q5 · How is anodization used in smart sensor fabrication? [5]
Notes: [Unit 4, §4.9](#u04-t-anodization)

**Anodization** is the **electrochemical oxidation** of a metal (Al, Ti, Ta, Nb) used as the **anode** in an acid electrolyte. It grows a controlled oxide layer on the surface.

**Process:**
1. Clean and electropolish the metal.
2. Make it the **anode (+)**, with a Pt/graphite **cathode (−)**, in oxalic, sulphuric or phosphoric acid (fluoride electrolyte for TiO₂ nanotubes).
3. Apply a constant DC voltage in a cold, stirred bath.
   - Anode: **2Al + 3H₂O → Al₂O₃ + 6H⁺ + 6e⁻**
   - Cathode: **6H⁺ + 6e⁻ → 3H₂↑**
4. A thin **barrier layer** and a thick **porous layer** of self-ordered hexagonal nano-pores grow. Pore spacing is about **2.5 nm per volt**; thickness grows with time. **Two-step anodization** gives very regular pores.

**Uses in smart-sensor fabrication:**
1. **Porous Al₂O₃ dielectric** in **capacitive humidity sensors**: water enters the pores, εᵣ rises and capacitance rises.
2. **TiO₂ nanotubes and porous oxide films** for **gas sensors**: very large surface area gives high sensitivity.
3. **AAO templates** for growing nanowires (by electroplating) for nano-sensors.
4. **Biosensors:** pores hold enzymes or antibodies; impedance changes when molecules bind.
5. **Insulating dielectric layers** and **protective coatings** on electrodes and sensor housings.

**Advantages:** cheap, low temperature, no vacuum, precise nano-scale control, strong adhesion (the oxide grows from the metal itself).

*Draw:* the anodization cell and the honeycomb porous alumina ([Fig 4.11](assets/04_anodization.png)).

---

<a id="pyq-q6"></a>
<a id="pyq-q6--what-are-the-emerging-applications-of-smart-sensors-in-healthcare-and-agriculture-5"></a>
### Q6 · What are the emerging applications of smart sensors in healthcare and agriculture? [5]
Notes: [Unit 6, §6.2](#u06-t-health-agri)

**Healthcare** (moving from "hospital, once in a while" to "home, all the time"):
1. **Wearable vital-sign monitors:** PPG heart rate, SpO₂, ECG and skin temperature on a watch; alerts for irregular heart rhythm.
2. **Continuous glucose monitoring (CGM):** a tiny electrochemical needle-sensor patch reads glucose every few minutes and sends it to a phone, with no finger pricks.
3. **Remote patient monitoring (telemedicine):** BP, SpO₂ and weight go from home through the cloud to a doctor's dashboard.
4. **Fall detection** for the elderly: accelerometer + gyroscope + AI call for help.
5. **Emerging:** flexible patches and e-skin (sweat analysis), ingestible sensor pills, smart hospital beds, breath analysis with e-nose arrays.

**Agriculture** (precision / smart farming):
1. **Smart irrigation:** capacitive soil-moisture sensors + drip valves water only where the soil is dry.
2. **Soil health:** NPK, pH and EC sensors guide fertiliser dosing.
3. **Crop protection:** leaf-wetness and weather sensors warn of fungal disease; drone multispectral cameras give **NDVI** crop-health maps.
4. **Greenhouse automation:** T, RH, CO₂ and light sensors run fans, foggers and shades.
5. **Livestock and storage:** GPS/temperature collars track animal health; T/RH/gas sensors protect stored grain.

Data travels over **LoRaWAN / NB-IoT** to a gateway and cloud, and alerts reach the farmer's phone.

*Draw:* the smart-farm system ([Fig 6.5](assets/06_smart_farm.png)).

**Result:** real-time data, early warning, lower cost and less waste in both fields.

---

<a id="pyq-group-c-answer-any-three-15--3"></a>
## Group C (answer any three, 15 × 3)

<a id="pyq-q7"></a>
<a id="pyq-q7--a-explain-the-working-principle-of-acoustic-wave-based-temperature-sensor-used-in-temperature-measurement-8-b-explain-the-working-principle-of-humidity-type-sensors-used-in-iot-applications-7"></a>
### Q7 · (a) Explain the working principle of Acoustic Wave based Temperature sensor used in temperature measurement. [8] (b) Explain the working principle of Humidity type sensors used in IoT applications. [7]
🔁 Linked: A-V · Notes: [Unit 2, §2.7](#u02-t-saw), [§2.8](#u02-t-humidity)

<a id="pyq-a-saw-acoustic-wave-temperature-sensor-8"></a>
#### (a) SAW (acoustic-wave) temperature sensor [8]

**Definition:** a **surface acoustic wave (SAW) sensor** uses an **interdigital transducer (IDT)** on a **piezoelectric substrate** (quartz, LiNbO₃, LiTaO₃) to launch a sound wave that travels along the crystal surface. Temperature changes the **velocity** of this wave, so the output **frequency, phase or time delay** shifts. That shift is the reading.

*Draw:*
![Fig 2.9: SAW delay-line sensor](assets/02_saw_device.png)

**Construction:**
- A polished piezoelectric substrate.
- Two IDTs: comb-shaped metal electrodes (Al or Au) with interleaved fingers, made by photolithography. Finger width = gap = λ/4.
- A **delay path L** between the two IDTs; absorbers at the ends stop reflections.

**Working principle (step by step):**
1. An RF voltage is applied to the **input IDT**.
2. Because the substrate is **piezoelectric**, the alternating field between the fingers squeezes and stretches the surface, launching a **Rayleigh surface wave**.
3. The wave is strongest at the **synchronous frequency f₀ = v / λ** (v = SAW velocity ≈ 3000–4000 m/s, λ = IDT period).
4. The wave crosses the path in time **τ = L / v**.
5. The **output IDT** converts the wave back into an RF voltage (reverse piezoelectric effect).
6. **Effect of temperature:** heating changes the crystal's elastic constants and density, so **v changes**; thermal expansion also changes **L and λ**. The delay changes by the **temperature coefficient of delay**:
   **TCD = (1/τ)(dτ/dT) = α − (1/v)(dv/dT)**, and the frequency changes by **TCF = −TCD**:
   **Δf = TCF × f₀ × ΔT**
7. **Choice of crystal cut:** **YZ-LiNbO₃** has TCF ≈ **−94 ppm/°C**, a large and nearly linear change, so it is good for temperature sensing. **ST-cut quartz** has TCF ≈ 0 near room temperature and is used as a **stable reference**.

**Read-out configurations:**
- **Delay-line oscillator:** the SAW line sits in the feedback loop of an amplifier; the oscillation frequency follows temperature and a counter reads it.
- **Resonator:** reflector gratings give a sharp (high-Q) resonance and better resolution.
- **Wireless passive tag:** an antenna on the IDT receives a radio pulse from a reader; reflectors send echoes back; echo delays give temperature. **No battery needed.**

*Draw:* frequency vs temperature (LiNbO₃ falling line, quartz flat), [Fig 2.11](assets/02_saw_temperature.png).

**Worked example:** YZ-LiNbO₃, v = 3488 m/s, λ = 40 µm, L = 5 mm:
- f₀ = 3488 / 40 µm = **87.2 MHz**
- τ = 5 mm / 3488 m/s = **1.43 µs**
- For +50 °C: Δf = −94 × 10⁻⁶ × 87.2 MHz × 50 = **−409.8 kHz**
- Sensitivity = **−8.2 kHz/°C**

**Advantages:** high sensitivity and resolution; frequency output (noise-resistant, easy to digitise); small and rugged; **passive and wireless**, so it works on rotating shafts, high-voltage busbars and in hot places; cheap batch fabrication.
**Limitations:** cross-sensitivity to pressure, strain and mass loading (needs careful packaging or a reference line); needs RF electronics.

<a id="pyq-b-humidity-sensors-7"></a>
#### (b) Humidity sensors [7]

**Relative humidity: RH = (p_v / p_s) × 100 %**, where p_v is the actual water-vapour pressure and p_s the saturation vapour pressure at that temperature. (Example: 1.6 kPa / 3.17 kPa = **50.5 % RH**.) A humidity sensor has a **hygroscopic layer** that absorbs water in proportion to RH; the absorbed water changes an electrical property.

*Draw:*
![Fig 2.12: Capacitive humidity sensor and response curves](assets/02_humidity.png)

**1. Capacitive humidity sensor** (most common: DHT22, SHT3x, BME280)
- **Structure:** substrate → bottom electrode → **hygroscopic dielectric** (polyimide, cellulose acetate, or **porous Al₂O₃** made by anodization) → thin **porous top electrode**; or interdigitated electrodes covered by the film.
- **Principle:** water has **εᵣ ≈ 80**, while the polymer has εᵣ ≈ 3–4. As RH rises, the film absorbs water, its εᵣ rises, so **C = ε₀εᵣA/d increases**, almost **linearly** with RH.
- **Read-out:** C-to-frequency (oscillator) or C-to-digital converter.
- **Pros:** linear, 0–100 % RH, low power, ±2–3 % RH. **Cons:** pF-level signal needs good electronics; drift after long condensation.

**2. Resistive (impedance) humidity sensor** (DHT11 type)
- **Structure:** interdigitated electrodes coated with a hygroscopic **conductive** film (LiCl salt, conductive polymer, ceramic oxide).
- **Principle:** absorbed water frees ions and forms conduction paths, so **resistance falls exponentially** as RH rises (MΩ at low RH, kΩ at high RH).
- Must use **AC excitation** (DC would polarise the film).
- **Pros:** cheap, simple. **Cons:** non-linear, poor below ~20 % RH, temperature-dependent.

**3. Others (one line each):** thermal-conductivity (absolute humidity); gravimetric QCM/SAW (water adds mass, frequency falls); chilled-mirror dew-point hygrometer (reference standard); CPE phase-angle sensor.

| | Capacitive | Resistive |
|---|---|---|
| Change with RH | C rises | R falls |
| Curve | ~linear | exponential |
| Range / accuracy | 0–100 %, ±2–3 % | ~20–90 %, ±5 % |

**IoT uses:** HVAC in smart homes, greenhouses, grain and medicine storage, data centres, weather stations.

---

<a id="pyq-q8"></a>
<a id="pyq-q8--a-explain-the-advantages-of-using-silicon-technology-in-smart-sensors-10-b-how-do-interface-circuits-affect-the-performance-of-smart-sensors-5"></a>
### Q8 · (a) Explain the advantages of using silicon technology in smart sensors. [10] (b) How do interface circuits affect the performance of smart sensors? [5]
🔁 Linked: A-I, A-VI · Notes: [Unit 5, §5.4](#u05-t-silicon), [§5.2](#u05-t-effect)

<a id="pyq-a-advantages-of-silicon-technology-in-smart-sensors-10"></a>
#### (a) Advantages of silicon technology in smart sensors [10]

**Introduction:** silicon is the base material of the electronics industry. It is also an excellent **mechanical** material and shows many **sensing effects**. So the sensing element and its electronics can be made **together, in batches, on one chip**. This is the foundation of MEMS and of most smart sensors.

**Advantages:**
1. **Excellent mechanical properties:** Young's modulus ~130–190 GPa (close to steel) but low density (2.33 g/cm³). It is perfectly elastic at room temperature, with no plastic flow, so there is **almost no mechanical hysteresis or fatigue**. Ideal for diaphragms, cantilevers and springs (Petersen, "Silicon as a Mechanical Material", 1982).
2. **Many sensing effects in one material:**
   - **piezoresistive** effect (large gauge factor) for pressure and force
   - **Hall effect** for magnetic field
   - **photoelectric** effect (band gap 1.12 eV) for light up to ~1.1 µm
   - **Seebeck** effect for thermopiles
   - **PN-junction** voltage for temperature
   - field effect for ISFET pH sensors
3. **Integration with CMOS electronics:** sensing element + amplifier + ADC + microcontroller + radio on one chip (monolithic) or in one package. Short connections mean **less noise and interference**, smaller size and true smart-sensor functions (self-calibration, digital output).
4. **Batch fabrication and low cost:** thousands of identical sensors per wafer using standard IC processes, so cost per sensor is very low and sensors match well.
5. **Miniaturisation (MEMS):** micrometre-sized structures make sensors tiny, light and low-power, fitting phones, wearables and implants.
6. **Micromachining:**
   - **bulk** micromachining: anisotropic KOH etching with {111} walls at 54.7°, used for pressure diaphragms
   - **surface** micromachining: sacrificial layers, used for accelerometer beams and comb drives
   - **DRIE** for deep 3-D structures
7. **Native oxide and nitride:** SiO₂ and Si₃N₄ grow or deposit easily and serve as insulators, masks, passivation and sacrificial layers.
8. **High purity, reproducibility and reliability:** single-crystal wafers with well-known properties give stable, long-life sensors (automotive and medical grade).
9. **Low power and high speed:** on-chip processing at µW–mW suits battery-powered IoT nodes.
10. **Mature ecosystem, scalability and flexibility:** decades of IC know-how, foundries and CAD tools. The same process scales from prototypes to millions of units and adapts to many sensor types, so time-to-market is fast.

*Draw:* bulk-micromachined pressure diaphragm ([Fig 5.9a](assets/05_micromachining.png)) and the 10-advantage table ([Fig 5.8](assets/05_silicon_advantages.png)).
![Fig 5.9: Bulk vs surface micromachining](assets/05_micromachining.png)

**Examples:** MEMS accelerometers for car airbags (e.g., Analog Devices ADXL50, one of the first with on-chip electronics); piezoresistive MAP and tyre-pressure sensors; combo humidity-pressure-temperature chips (BME280 type); CMOS image sensors and MEMS microphones in phones.

**Limitations (for balance):** ordinary Si electronics struggle above ~150 °C (SOI or SiC is used instead); silicon is brittle; it is not piezoelectric (needs ZnO/AlN films for SAW/BAW); piezoresistance needs temperature compensation; chemical and bio sensing need extra coatings.

**Conclusion:** silicon offers mechanical quality, many sensing effects, integration with electronics and low-cost mass production together. No other material offers all of these, which is why most smart sensors are silicon-based.

<a id="pyq-b-how-interface-circuits-affect-the-performance-of-smart-sensors-5"></a>
#### (b) How interface circuits affect the performance of smart sensors [5]

The **interface circuit** is everything between the sensing element and the processor: **excitation → front-end (bridge, TIA, charge amplifier, C-to-V/f) → instrumentation amplifier → filter → ADC → digital interface**. It can preserve the sensor's information or destroy it.

*Draw:*
![Fig 5.2: Interface chain](assets/05_interface_chain.png)

1. **Accuracy:** offset and gain errors of amplifiers and an unstable ADC reference add directly to the reading. Precision amplifiers and stable references are needed (that is why A-I's answer is "interface circuits").
2. **Resolution and signal-to-noise ratio:** amplifier noise, 50 Hz pick-up and the ADC's bits set the smallest visible change. Example: 12-bit, 3.3 V gives 0.8 mV steps. High-CMRR instrumentation amplifiers, filtering and Σ-Δ ADCs improve this.
3. **Sensitivity and linearity:** the bridge type and gain decide output per unit input. A full bridge and digital linearisation improve linearity.
4. **Stability and drift:** temperature coefficients of components cause slow errors. Auto-zero/chopper amplifiers and ratiometric design reduce them.
5. **Loading and self-heating:** low input impedance loads high-impedance sensors (pH, piezo); too much excitation current heats an RTD.
6. **Speed and power:** filter bandwidth and sampling rate set response time; excitation and ADC power set battery life.

**Example:** a 120 Ω strain gauge in a 5 V quarter bridge gives only **1.25 mV**. It becomes useful only after an instrumentation amplifier (gain 1000 gives 1.25 V) and a good ADC.

---

<a id="pyq-q9"></a>
<a id="pyq-q9--a-discuss-the-role-of-ai-in-enhancing-the-performance-of-smart-sensors-8-b-predict-the-future-impact-of-smart-sensor-technologies-on-consumer-electronics-7"></a>
### Q9 · (a) Discuss the role of AI in enhancing the performance of smart sensors. [8] (b) Predict the future impact of smart sensor technologies on consumer electronics. [7]
🔁 Linked: B-4, B-6 · Notes: [Unit 6, §6.5](#u06-t-ai), [§6.6](#u06-t-consumer)

<a id="pyq-a-role-of-ai-in-enhancing-smart-sensor-performance-8"></a>
#### (a) Role of AI in enhancing smart-sensor performance [8]

**Introduction:** a smart sensor senses and processes data. **Artificial intelligence (machine learning)** adds the ability to **learn patterns from data**, so the sensor can correct itself, understand what it measures and decide on its own. Such a sensor is often called an **intelligent sensor**.

*Draw:*
![Fig 6.9: AI pipeline](assets/06_ai_pipeline.png)

**Roles of AI:**
1. **Calibration and linearisation:** regression or neural-network models map a non-linear raw output (thermistor, gas sensor) to the true value, using fewer calibration points than classical methods.
2. **Drift and cross-sensitivity compensation:** a model learns how temperature, humidity and ageing shift the output and removes their effect. Example: a CO₂ or MOS gas sensor stays accurate for months instead of drifting (Fig 6.10).
3. **Multi-sensor fusion:** combining accelerometer + gyroscope + magnetometer gives correct phone orientation; cars fuse camera + radar + lidar. The fused estimate is better than any single sensor.
4. **Selectivity through pattern recognition (e-nose / e-tongue):** single gas sensors react to many gases. An array of sensors plus PCA/SVM/neural networks identifies the actual gas or smell (food freshness, leak identification).
5. **Anomaly and fault detection (self-diagnosis):** AI learns normal behaviour and flags unusual readings, stuck or tampered sensors.
6. **Predictive maintenance:** vibration, temperature and current patterns from sensors on motors and pumps predict failure before it happens.
7. **Soft (virtual) sensors:** AI estimates a hard-to-measure quantity from easy measurements, such as a battery's state of charge or product quality in a plant.
8. **Edge AI / TinyML:** small, quantised models run on a microcontroller or inside the sensor. Examples:
   - **ST LSM6DSOX:** an IMU with a built-in machine-learning core that recognises activities.
   - **Sony IMX500:** an image sensor that detects people on-chip and sends only results.
9. **Data reduction and energy saving:** the sensor sends **events** ("fall detected") instead of raw streams and samples adaptively, so the radio and main CPU sleep more and the battery lasts longer.

**Benefits in short:** higher accuracy, reliability, selectivity, faster response, lower bandwidth and power, better privacy (raw data stays on the device).

**Challenges:** limited memory and power on tiny chips; need for labelled training data; models must be retrained as sensors age (over-the-air updates); explainability and security of models.

**Conclusion:** AI turns smart sensors into intelligent sensors that understand and act on data, not just measure it.

<a id="pyq-b-future-impact-of-smart-sensor-technologies-on-consumer-electronics-7"></a>
#### (b) Future impact of smart-sensor technologies on consumer electronics [7]

**Introduction:** MEMS sensors keep getting cheaper and smaller, and edge AI now runs at microwatts. Consumer devices will move from **responding to commands** to **sensing, understanding and acting on their own**.

*Draw:*
![Fig 6.11: Future of consumer electronics](assets/06_consumer_future.png)

**Predictions:**
1. **Health on the wrist and in the ear:** watches, rings and earbuds will move towards medical-grade tracking: ECG, SpO₂, blood-pressure and glucose trends, stress and sleep stages, with early-warning alerts. Today's smartwatch ECG and fall detection are the first steps.
2. **Context-aware devices:** phones and laptops will sense location, motion, light and sound to know whether you are driving, sleeping or in a meeting, and adapt automatically.
3. **Natural interfaces:** voice, gestures (radar, time-of-flight), eye gaze and facial expression will replace many buttons and touch screens.
4. **AR/VR and spatial computing:** depth sensors (ToF, LiDAR), eye-tracking and IMUs will build live 3-D maps of rooms for games, shopping and education.
5. **Smart homes that learn:** occupancy, air-quality and energy sensors will give automatic comfort and energy savings. Common standards (e.g., Matter) will make devices from different brands work together.
6. **Always-on, ultra-low-power devices:** edge AI at µW, energy harvesting and battery-free sensors will make devices last much longer between charges.
7. **Cars as consumer devices:** driver-monitoring cameras, cabin air-quality sensing and sensor fusion for driver assistance.
8. **Cheaper, smaller, flexible electronics:** printed and foldable sensors in clothes, packaging and toys.

**Challenges to manage:** privacy and data security (always-listening, always-watching devices), e-waste, battery life, the accuracy of health claims, and over-dependence on gadgets.

**Conclusion:** smart sensors will make consumer electronics **personal, predictive and invisible**. Success will depend on solving privacy, security and power challenges.

---

<a id="pyq-q10"></a>
<a id="pyq-q10--a-what-is-an-equivalent-circuit-of-a-sensor-and-why-is-it-important-in-sensor-design-8-b-describe-impedance-spectroscopy-and-its-significance-in-sensor-modeling-7"></a>
### Q10 · (a) What is an equivalent circuit of a sensor, and why is it important in sensor design? [8] (b) Describe impedance spectroscopy and its significance in sensor modeling. [7]
🔁 Linked: A-X · Notes: [Unit 3, §3.6](#u03-t-equiv), [§3.5](#u03-t-eis)

<a id="pyq-a-equivalent-circuit-of-a-sensor-and-its-importance-8"></a>
#### (a) Equivalent circuit of a sensor and its importance [8]

**Definition:** an **equivalent circuit** is a network of ideal electrical elements (resistors, capacitors, inductors, constant phase elements, Warburg elements, sources) whose electrical behaviour (impedance vs frequency, or output vs input) is the **same as the real sensor's**. Each element represents a **physical process** inside the sensor.

*Draw:*
![Fig 3.13: Common equivalent circuits](assets/03_equivalent_circuits.png)

**Common equivalent circuits:**
- **Rs + (R ‖ C):** resistive or capacitive film sensors (humidity, MOS gas). Gives one semicircle on a Nyquist plot.
- **Randles circuit:** Rs + [Cdl ‖ (Rct + W)] for electrochemical sensors and biosensors.
- **R ‖ CPE:** real, rough or porous films. The CPE, Z = 1/[Q(jω)ⁿ], replaces the ideal capacitor.
- **Butterworth–Van Dyke (BVD):** motional R₁–L₁–C₁ in parallel with C₀ for SAW, QCM and piezoelectric sensors. Added mass raises L₁ and lowers the resonant frequency.

**Physical meaning of the elements:**

| Element | Represents |
|---|---|
| Rs | leads, contacts, electrolyte |
| R (film/bulk) | conduction through the sensing film; often the element that changes with the measurand |
| C / CPE | dielectric of the film or electrode double layer (CPE for non-ideal surfaces) |
| Rct | charge-transfer (reaction) resistance at the electrode |
| W (Warburg) | diffusion of ions to the electrode (45° line) |
| L₁, C₁, R₁ | mass, stiffness and damping of a vibrating crystal |

**Why it is important in sensor design:**
1. **Understanding the physics:** shows which process (film, grain boundary, interface, diffusion) controls the response.
2. **Parameter extraction:** R, C, Q, n become numbers. The element that changes most with the measurand becomes the **sensing parameter**.
3. **Interface-circuit design:** the impedance range tells the designer what excitation, amplifier type, gain, input impedance and ADC range to use.
4. **Choice of operating frequency:** pick the frequency of highest sensitivity and least interference.
5. **Simulation:** the sensor + electronics can be simulated in SPICE before hardware is built.
6. **Compensation:** temperature, drift and cross-sensitivity can be modelled and corrected.
7. **Design optimisation:** shows how electrode gap, film thickness or material change the elements.
8. **Fault and ageing diagnosis:** fouling raises Rct; delamination changes C.
9. **Fewer experiments and easy comparison** of different sensors.

**Example:** a capacitive humidity sensor modelled as Rs + (R ‖ CPE). As RH rises, the film R falls and the CPE's Q rises. Reading the sensor at the frequency where this change is largest gives the best sensitivity.

<a id="pyq-b-impedance-spectroscopy-and-its-significance-in-sensor-modelling-7"></a>
#### (b) Impedance spectroscopy and its significance in sensor modelling [7]

**Definition:** **impedance spectroscopy (EIS)** applies a **small AC voltage** (5–10 mV) to a sensor over a **wide frequency range** (mHz/Hz to MHz), measures the current, and calculates the complex impedance **Z(ω) = V/I = Z′ + jZ″** at each frequency. The spectrum is then **fitted to an equivalent circuit**.

*Draw:*
![Fig 3.10: EIS set-up](assets/03_eis_setup.png)

**Procedure:**
1. Connect the sensor to an impedance analyser or a potentiostat with a frequency-response analyser.
2. Apply a small sine signal, small enough that the sensor stays **linear**.
3. Sweep the frequency (e.g., 10 points per decade).
4. At each frequency, record **|Z|** and the **phase θ**.
5. Plot a **Nyquist plot** (−Z″ vs Z′) and **Bode plots** (|Z| and θ vs log f).
6. Fit an equivalent circuit by **complex non-linear least squares**; check data validity with the **Kramers–Kronig** test.

*Draw:*
![Fig 3.11: Nyquist and Bode plots](assets/03_nyquist_bode.png)

**Reading a Nyquist plot:**
- Each semicircle is one R ‖ C process.
- High-frequency intercept = **Rs**; diameter = **R**.
- The top of the semicircle is at **f = 1/(2πRC)**.
- A 45° tail means **Warburg diffusion**; a depressed semicircle means **CPE** behaviour.

**Worked example:** Rs = 100 Ω, R = 1 kΩ, C = 1 µF:
- intercepts at **100 Ω** and **1100 Ω**
- peak at f = 1/(2π × 1000 × 10⁻⁶) = **159 Hz**, where Z = 600 − j500 Ω (|Z| = 781 Ω, θ = −39.8°)

**Significance in sensor modelling:**
1. **Separates** simultaneous processes (film, grain boundary, electrode, diffusion) by their time constants.
2. Gives the **equivalent-circuit model and its numerical values**.
3. Shows **which element responds** to the measurand. For example, a humidity sensor's semicircle shrinks as RH rises.
4. Finds the **best operating frequency**.
5. **Non-destructive**, in-situ, small-signal measurement.
6. Guides **interface-electronics design**.
7. Detects **ageing, fouling and degradation**.
8. Basis of **impedimetric biosensors** (Rct changes when target molecules bind), and of battery and corrosion studies.

---

<a id="pyq-q11"></a>
<a id="pyq-q11--a-what-are-the-different-types-of-toxic-gas-present-in-the-coal-mines-5-b-what-types-of-sensors-are-used-to-detect-those-5-c-how-toxic-gas-is-detected-by-using-sensor-in-the-coal-mines-5"></a>
### Q11 · (a) What are the different types of toxic gas present in the coal mines? [5] (b) What types of sensors are used to detect those? [5] (c) How toxic gas is detected by using sensor in the coal mines. [5]
Notes: [Unit 1, §1.6–1.7](#u01-t-coalmine), [Unit 2, §2.9](#u02-t-gas)

<a id="pyq-a-toxic-gases-in-coal-mines-5"></a>
#### (a) Toxic gases in coal mines [5]

Coal seams release gases, and underground there is little fresh air, so gases build up. Miners call dangerous gas mixtures **"damps"**.

| Gas | Miners' name | Source | Danger |
|---|---|---|---|
| **Methane (CH₄)** | **Firedamp** | trapped in coal, released during cutting | **explosive at 5–15 %** in air; lighter than air, collects at the roof |
| **Carbon monoxide (CO)** | **Whitedamp** | incomplete burning, spontaneous heating, blasting, diesel engines | **poisonous**: blocks oxygen transport in blood; colourless, odourless |
| **Carbon dioxide (CO₂)** + N₂ | **Blackdamp / chokedamp** | coal oxidation, fires, breathing | **suffocation** (oxygen-deficient air); heavier than air, collects at the floor |
| **Hydrogen sulphide (H₂S)** | **Stinkdamp** | rotting timber, water on pyrite | very toxic; at high levels it **deadens the sense of smell** |
| **Nitrogen oxides (NO, NO₂)** | blasting fumes | explosives, diesel exhaust | lung damage |
| **Sulphur dioxide (SO₂)** | – | burning sulphur-rich coal / pyrite | choking, eye and lung irritation |
| **Hydrogen (H₂)** | – | battery charging, water on hot coal | explosive |
| **Afterdamp** | – | left after an explosion/fire: CO + CO₂ + N₂, little O₂ | historically killed more miners than the blast itself |

Also dangerous: **oxygen deficiency** (below 19.5 % O₂) as these gases push oxygen out.

*Draw:* the gas table ([Fig 1.7](assets/01_coalmine_gases.png)). Mnemonic: **"My Cat Can Hear Nine Small Hens"** = CH₄, CO, CO₂, H₂S, NOₓ, SO₂, H₂.

<a id="pyq-b-sensors-used-to-detect-them-5"></a>
#### (b) Sensors used to detect them [5]

| Gas | Main sensor | Also used |
|---|---|---|
| CH₄ | **catalytic bead (pellistor)** for 0–5 % (0–100 % LEL); **NDIR infrared** for high ranges | MOS, laser (TDLAS) |
| CO | **electrochemical** | MOS (SnO₂), SAW |
| CO₂ | **NDIR** | – |
| H₂S, NO₂, SO₂ | **electrochemical** | MOS |
| O₂ (deficiency) | **electrochemical (galvanic)** | paramagnetic |
| H₂ | catalytic, MOS | SAW with Pd film |

**One line on each principle:**
- **Catalytic bead:** methane burns on a hot catalyst bead and raises its resistance, measured with a Wheatstone bridge.
- **Electrochemical:** the gas reacts at an electrode and the current is proportional to concentration.
- **NDIR:** the gas absorbs its own infrared wavelength (CO₂ 4.26 µm, CH₄ 3.3 µm); less light reaches the detector.
- **MOS:** a heated SnO₂ film's resistance falls when a reducing gas reacts with surface oxygen. Cheap, but poorly selective.

Mnemonic: **"CAT-IR-ELECTRO"**: methane → catalytic, CO₂ → infrared, the toxic rest → electrochemical.

<a id="pyq-c-how-toxic-gas-is-detected-using-sensors-in-coal-mines-5"></a>
#### (c) How toxic gas is detected using sensors in coal mines [5]

**Sensor principle (catalytic bead for methane):**
1. A platinum coil inside a catalyst-coated ceramic bead is heated to ~450 °C.
2. Methane burns flamelessly on the bead: **CH₄ + 2O₂ → CO₂ + 2H₂O + heat**.
3. The bead gets hotter, so the Pt resistance rises.
4. An inactive **compensator bead** in the other arm of a **Wheatstone bridge** cancels ambient temperature and humidity.
5. The bridge output voltage is proportional to methane, shown as % LEL.

For **CO and H₂S**, an **electrochemical cell** produces a current proportional to the gas, converted to a voltage by a transimpedance amplifier.

*Draw:*
![Fig 2.14: Catalytic bead bridge](assets/02_pellistor.png)

**The detection system (IoT chain):**
1. **Sensing:** fixed sensors at the working face, return airways, conveyors and near the roof (for CH₄); each miner carries a **portable multi-gas detector** (CH₄, CO, H₂S, O₂).
2. **Local processing:** an outstation/microcontroller converts the signal to ppm or %, compares it with alarm levels and time-stamps it.
3. **Communication:** data travels over underground cable, leaky-feeder radio or a wireless mesh to the surface.
4. **Surface control room (SCADA):** live display, trends and records; a **tube-bundle system** also pumps air samples to the surface for analysis.
5. **Action:**
   - sirens and lamps underground
   - **automatic power trip** of machines in the methane zone (to avoid sparks)
   - more ventilation
   - evacuation and rescue

*Draw:*
![Fig 1.8: Coal-mine gas monitoring system](assets/01_coalmine_system.png)

**Typical alarm settings** (exact legal limits come from the Coal Mines Regulations, enforced by DGMS; check your textbook before quoting):

| Gas | Typical alarm level |
|---|---|
| CH₄ | about 1 % (one-fifth of the 5 % lower explosive limit) |
| CO | about 25–50 ppm |
| H₂S | about 10 ppm |
| O₂ | below 19.5 % |

**Keeping the readings trustworthy:**
- Sensors are **bump-tested and calibrated** regularly with certified test gas.
- Catalytic beads are checked for **poisoning** (silicones, H₂S), and NDIR is used where oxygen is low.
- Sensor placement follows gas density: CH₄ near the roof, CO₂ near the floor.

**Conclusion:** continuous, automatic detection with alarms and power trips prevents explosions and poisoning in mines.

---

<a id="pyq-count"></a>
## Count

- **Questions solved:** Group A 12 + Group B 5 + Group C 5 (11 sub-parts) = **22 questions / 28 answer parts**.
- **Outside the syllabus:** only **A-VII (IoT-A)**, 1 mark.
- **Suggested picks for a strong paper:** Group B → Q2, Q4, Q5 (Q6 if Unit 6 is your strength) · Group C → **Q7, Q8, Q11** (Q10 if you like circuits and graphs; Q9 if you write well on "discuss / predict" questions).

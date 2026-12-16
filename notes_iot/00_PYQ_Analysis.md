# 00 · PYQ Analysis: the 80/20 engine

**Subject:** Internet of Things · **Paper code:** OEC-AIML 701A (paper printed as *OECAIDS701A / OECAIML701A*) · **Exam:** 70 marks, 3 hours · **Credits:** 3 · **Pre-requisite:** Wireless Networks

> ⚠️ **Honest limit first.** Your folder has **only one** IoT paper (**2024-25**, inside `AIML 7th SEM.pdf`). So "asked 3+ times" cannot be measured yet. The tiers below use **marks in that paper + how heavy the topic is in the syllabus (lecture hours)**. Add more years' papers to the folder and this table can be redone.

[⬅ Back to README](README.md) · [Full solutions of the 2024-25 paper](PYQ_Solutions/PYQ_2024-25.md)

---

## 1. The paper at a glance

| Group | What | Choice | Marks you write |
|---|---|---|---|
| A | 12 one-liners (11 MCQs + 1 fill-in-the-blank), 1 mark each | Answer **any 10** | 10 |
| B | 5 short questions, 5 marks each | Answer **any 3** | 15 |
| C | 5 long questions, 15 marks each (split into a/b/c) | Answer **any 3** | 45 |

**Group C = 45 of 70 marks.** You choose 3 out of 5, so you only need to be *strong* in about 4 long-answer areas (one spare).

**Big surprise in this paper:** although the subject is called "Internet of Things", the questions are almost **all about sensors and smart sensors**, exactly like the syllabus. Only **one 1-mark question (IoT-A)** is general IoT. Don't spend your time on IoT protocols at the cost of sensors.

---

## 2. Every question, mapped to a unit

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

> ⚠️ **Note on two "fuzzy" MCQs.** (V) SAW devices measure temperature, gas, humidity *and* pressure, so all four options are true in real life. **Gas detection** is the classic, most-quoted use (Wohltjen's SAW vapour sensor, 1979), so it is the safest pick. (VI) Silicon is both **cost-effective** (batch fabrication) and **scalable/flexible** (same process makes sensor + electronics, from one chip to millions). The intended answer is most likely (c); if you get space, add "also cost-effective due to batch fabrication". Full reasoning in the [solved paper](PYQ_Solutions/PYQ_2024-25.md#q1).

### Group B (5 marks each)

| # | Exact wording | Unit | Topic |
|---|---|---|---|
| 2 | Why is the measurement and monitoring of environmental parameters crucial in IoT applications? | 1 | Why monitor |
| 3 | Classify different types of sensors used in IoT applications. | 2 | Classification of sensors |
| 4 | Discuss the importance of smart sensors in modern IoT systems. | 3 | Importance & adoption of smart sensors |
| 5 | How is anodization used in smart sensor fabrication? | 4 | Anodization |
| 6 | What are the emerging applications of smart sensors in healthcare and agriculture? | 6 | Recent trends |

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

> 📝 **Outside-syllabus check (as you asked).** Only **1(VII) IoT-A** is outside the six syllabus units. "Role of AI" (9a) and "consumer electronics" (9b) are not named in the syllabus, but they fall under Unit 5 *"future scope of research in smart sensor"* and Unit 6 *"recent trends in smart sensor for day to day life"*, so they are covered there. General IoT basics (IoT-A, layered architecture, protocols, M2M, cloud/fog/edge) are in the extra [Unit 7 · IoT basics](07_IoT_Basics_Extra.md), clearly marked as outside the syllabus.

---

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

## 4. Tiers

**How tiers were set (one paper only):**
- 🔴 **Tier 1:** asked as a 5-mark or 15-mark question, or asked 3+ times in the paper.
- 🟠 **Tier 2:** asked only as a 1-mark question, **or** not asked but heavy in the syllabus (Unit 4 fabrication, CPE).
- 🟢 **Tier 3:** never asked and light in the syllabus, or outside it. Read once.

### 🔴 Tier 1: the "20%" (learn these first)

1. **Sensors** (Unit 2): classification, capacitive, resistive, **SAW temperature sensor**, **humidity sensors**, **gas sensors** (MOS, catalytic, electrochemical, NDIR, SAW)
2. **Coal-mine gases** (Units 1 + 2): CH₄, CO, CO₂, H₂S, NOₓ, SO₂, O₂ deficiency; sensors for each; the monitoring system
3. **Equivalent circuit + impedance spectroscopy** (Unit 3): Randles circuit, Nyquist & Bode plots, fitting
4. **Silicon technology** (Unit 5): 10-mark list of advantages + MEMS
5. **Interface circuits** (Unit 5): bridge, instrumentation amplifier, ADC, and how they affect accuracy, noise, resolution
6. **AI in smart sensors + applications** (Unit 6): healthcare, agriculture, consumer electronics
7. **Why monitor environmental parameters** (Unit 1)
8. **Importance of smart sensors** (Unit 3) + **anodization** (Unit 4)

### 🟠 Tier 2: likely (learn the exam-ready answers)

- **Sensor characteristics** and how to determine them (static + dynamic, calibration) (Unit 3)
- **Fractional-order element / constant phase element (CPE)** for humidity, water quality, milk quality (Unit 3)
- **Smart-sensor architecture** block diagram (Unit 4)
- **Fabrication:** screen printing, photolithography, electroplating, PVD, CVD, sol-gel (Unit 4)
- Effects of adverse environmental parameters on living beings (Unit 1)
- Future scope of research in smart sensors (Unit 5)

### 🟢 Tier 3: read once

- General IoT: IoT-A reference model, IoT layers, protocols (MQTT, CoAP), M2M vs IoT, cloud/fog/edge (extra Unit 7)
- Sensor selection checklist details, IEEE 1451 internals

---

## 5. Repeated and linked questions (same idea, different wording)

With one paper, repeats show up **inside** the paper, from a 1-mark question growing into a 5- or 15-mark one. Learn the long version and you get the short one for free.

| Idea | Short form | Long form | Learn once at |
|---|---|---|---|
| Why environmental monitoring matters | A-II, A-VIII | B2 | [Unit 1](01_Environmental_Monitoring.md#t-why) |
| Sensor types | A-III (resistive), A-IX (pressure) | B3 (classify) | [Unit 2](02_Sensors.md#t-classify) |
| SAW sensors | A-V | C7a (SAW temperature, 8) | [Unit 2](02_Sensors.md#t-saw) |
| Silicon technology | A-VI | C8a (10 marks) | [Unit 5](05_Interface_Silicon_Future.md#t-silicon) |
| Interface circuits | A-I | C8b | [Unit 5](05_Interface_Silicon_Future.md#t-interface) |
| Smart sensors: importance/adoption | A-XI | B4 | [Unit 3](03_Characteristics_CPE_Impedance.md#t-smart) |
| Fabrication of sensing films | A-XII (sol-gel) | B5 (anodization) | [Unit 4](04_Architecture_Fabrication.md#t-film) |

**Likely re-wordings to expect next time:**
- "SAW temperature sensor" ≈ "Explain a SAW delay-line / resonator sensor" ≈ "What is an interdigital transducer?" ≈ "SAW gas sensor"
- "Humidity sensors" ≈ "Capacitive vs resistive humidity sensor" ≈ "Explain a CPE-based humidity sensor"
- "Equivalent circuit" ≈ "Randles circuit" ≈ "Butterworth–Van Dyke model of a SAW/QCM sensor"
- "Impedance spectroscopy" ≈ "Nyquist plot of a sensor" ≈ "How is a sensor modelled from its impedance?"
- "Fractional-order element" ≈ "Constant phase element and its use in milk / water quality sensing"
- "Anodization" ≈ "Sol-gel" ≈ "PVD vs CVD" ≈ "Photolithography steps" ≈ "Screen printing of electrodes"
- "Silicon technology" ≈ "MEMS sensors" ≈ "Why CMOS smart sensors?"

---

## 6. Study plans

### ⏱️ If I only have 1 day (about 8 hours)

| Time | Do this |
|---|---|
| 2 h | [Unit 2 Sensors](02_Sensors.md): classification, capacitive, resistive, **SAW** (draw Fig 2.9 twice), **humidity**, **gas sensors** |
| 1 h | [Unit 1](01_Environmental_Monitoring.md): why monitor + coal-mine gases and the monitoring system |
| 1.5 h | [Unit 3](03_Characteristics_CPE_Impedance.md): equivalent circuit, Nyquist plot, impedance spectroscopy, CPE, smart-sensor importance |
| 1.5 h | [Unit 5](05_Interface_Silicon_Future.md): silicon advantages (10 points), interface chain |
| 0.5 h | [Unit 6](06_Recent_Trends.md): AI + healthcare/agriculture/consumer examples |
| 0.5 h | [Unit 4](04_Architecture_Fabrication.md): anodization + architecture block diagram |
| 1 h | [Last-minute revision](99_Last_Minute_Revision.md) + all Group A one-liners |

**Target:** 3 strong Group C answers (Q7 sensors, Q10 equivalent circuit/EIS, Q11 coal mine or Q8 silicon) + 3 Group B + all of Group A ≈ 55–62/70.

### 📅 If I have 3 days

| Day | Morning | Evening |
|---|---|---|
| 1 | Unit 2 fully (all sensor types + numericals) | Unit 1 + coal-mine gas question |
| 2 | Unit 3 (characteristics, CPE, EIS numericals) | Unit 5 (interface circuits, silicon, future) |
| 3 | Unit 4 (architecture + 7 fabrication processes) + Unit 6 | Full mock with the 2024-25 paper (3 h), then revision sheet |

### 🗓️ If I have 1 week

| Day | Study | Practise |
|---|---|---|
| 1 | Unit 1 | Write B2, C11a |
| 2 | Unit 2 | Write B3, C7a, C7b, C11b, C11c; SAW + capacitive numericals |
| 3 | Unit 3 | Write B4, C10; CPE + Nyquist numericals |
| 4 | Unit 4 | Write B5 + a 15-mark "photolithography + screen printing + electroplating" answer |
| 5 | Unit 5 | Write C8; bridge + ADC numericals |
| 6 | Unit 6 + extra Unit 7 | Write B6, C9 |
| 7 | 3-hour mock (2024-25 paper) | Fix weak spots, then the [revision sheet](99_Last_Minute_Revision.md) |

---

## 7. Exam strategy (3 hours)

- **Group A (15 min):** 10 of 12. The two fuzzy MCQs (V, VI) are the ones to skip if you're unsure.
- **Group B (35 min):** B2, B3 and B6 are the easiest to score (lists + examples). ~250 words + 1 small diagram each.
- **Group C (115 min):** Q7 (sensors), Q10 (equivalent circuit + EIS) and Q11 (coal mine) have the clearest "textbook" answers. Q8 (silicon) is easy if you remember the 10 advantages. **Draw at least 1 diagram per sub-part.**
- **Numericals win marks:** in sensor answers, add one formula (C = ε₀εᵣA/d, f₀ = v/λ, |Z| = 1/(Qωⁿ)) and one worked number; examiners notice it.
- **Last 15 min:** underline keywords and label every diagram.
- The paper says *"in their own words"*: restate the model answers; don't copy them word for word.

# Unit 1 · Environmental Parameters: Measurement and Monitoring

[⬅ README](README.md) · [PYQ Analysis](00_PYQ_Analysis.md) · [Next: Unit 2 ➡](02_Sensors.md)

**Syllabus (7 L):** Environmental parameters measurement and monitoring: why measurement and monitoring are important, effects of adverse parameters for the living being, for IoT.

**PYQ hits: 5 questions, 12 marks (2024-25): A-II, A-VIII (why monitor), B-2 (why monitor, 5), C-11a (toxic gases in coal mines, 5) + C-11c (detection, shared with Unit 2).**
🔴 **The "why monitor" answer is asked three times in one paper.** Learn it once, well.

| Topic | Tier | PYQ hits |
|---|---|---|
| [1.1 What are environmental parameters?](#t-params) | 🔴 | base for all |
| [1.2 Why measure and monitor? (the B-2 answer)](#t-why) | 🔴 | A-II, A-VIII, B-2 |
| [1.3 How an IoT monitoring system works](#t-system) | 🔴 | B-2, C-11c |
| [1.4 Safe limits: AQI, NAAQS, water, noise (+ numericals)](#t-limits) | 🟠 | – |
| [1.5 Effects of adverse parameters on living beings](#t-effects) | 🟠 | inside B-2, C-11a |
| [1.6 Toxic gases in coal mines](#t-coalmine) | 🔴 | C-11a (5) |
| [1.7 Coal-mine gas monitoring system](#t-minesystem) | 🔴 | C-11c (5) |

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

<a id="t-params"></a>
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

<a id="t-why"></a>
## 1.2 Why are measurement and monitoring important? 🔴

**PYQ hits: A-II (c: enhances real-time decision making), A-VIII (c: real-time data collection and analysis), B-2 (5 marks).**

**Measurement** = finding the value once (e.g., "PM2.5 is 180 µg/m³ now").
**Monitoring** = measuring **again and again over time**, comparing with safe limits and **acting** when needed.

**Kid version:** a smoke alarm doesn't check the air once a year. It checks every second, and it screams the moment there's smoke. That is monitoring.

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

### Why IoT makes monitoring better than the old way

| Old way (manual sampling) | IoT way |
|---|---|
| Person visits, takes a sample, lab test | Sensors measure automatically, 24 × 7 |
| Result after days | Result in seconds (**real time**) |
| Few locations | Hundreds of cheap nodes = dense map |
| Data on paper | Data in the cloud: graphs, history, AI prediction |
| Someone must notice the problem | Automatic alarm + automatic action |
| Costly labour | Low running cost; remote and dangerous places covered (mines, volcano, sewer) |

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

<a id="t-system"></a>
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

<a id="t-limits"></a>
## 1.4 Safe limits: knowing when a reading is "adverse" 🟠

A reading is "adverse" only when compared with a **limit**. Learn a few numbers; examiners love one or two real values in an answer.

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

### Numerical 1: AQI sub-index (linear interpolation)

**Formula:**
I = [(I_hi − I_lo) / (B_hi − B_lo)] × (C − B_lo) + I_lo

where C = measured concentration, B_lo–B_hi = the concentration band it falls in, I_lo–I_hi = the AQI band.

**Q.** A sensor reads 24-h PM2.5 = 75 µg/m³. The CPCB band 61–90 µg/m³ maps to AQI 101–200. Find the sub-index.

**Solution:**
- I = [(200 − 101) / (90 − 61)] × (75 − 61) + 101
- = (99 / 29) × 14 + 101 = 3.414 × 14 + 101 = 47.8 + 101
- **I ≈ 149 → "Moderate"**

### Numerical 2: ppm ↔ mg/m³ (gas sensors often give ppm, laws give mg/m³)

At 25 °C and 1 atm, one mole of gas fills 24.45 L, so:
**mg/m³ = ppm × M / 24.45** (M = molar mass in g/mol)

**Q.** A CO sensor reads 50 ppm. Convert to mg/m³. (M of CO = 28.01)
- mg/m³ = 50 × 28.01 / 24.45 = **57.3 mg/m³** → far above the 8-h NAAQS limit of 2 mg/m³ (that limit is outdoor air; 50 ppm is a workplace-level exposure).

> 📝 **Exam tip:** a single worked number like this turns an ordinary answer into a 5/5 answer.

---

<a id="t-effects"></a>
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

<a id="t-coalmine"></a>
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

<a id="t-minesystem"></a>
## 1.7 Coal-mine gas monitoring system 🔴

**PYQ hit: C-11c "How toxic gas is detected by using sensor in the coal mines" (5 marks; the sensor principles themselves are in [Unit 2](02_Sensors.md#t-gas)).**

![Fig 1.8: Coal-mine gas monitoring system](assets/01_coalmine_system.png)

*Fig 1.8: IoT gas monitoring in an underground coal mine. **Draw this in the exam**: ground line in the middle, sensors below, control room above, red action box.*

### Step by step

1. **Sensing:** fixed sensors are placed at the **working face**, **return airways**, **belt conveyors** and **near the roof** (for CH₄). Every miner also carries a **portable multi-gas detector** (CH₄, CO, H₂S, O₂), often built into the cap-lamp.
2. **Conversion:** each sensor turns gas concentration into an electrical signal (catalytic bead → bridge voltage; electrochemical cell → current; NDIR → light intensity). Details in [Unit 2](02_Sensors.md#t-gas).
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

## Unit 1: 15-mark answer skeleton (matches C-11 of 2024-25)

| Part | Headings | Draw |
|---|---|---|
| (a) Toxic gases in coal mines [5] | "damps" intro → table of CH₄, CO, CO₂, H₂S, NOₓ, SO₂, H₂ (source + danger) → afterdamp | **Fig 1.7** table |
| (b) Sensors to detect them [5] | CH₄ → catalytic + NDIR; CO, H₂S, NO₂, SO₂, O₂ → electrochemical; CO₂ → NDIR; MOS & SAW as low-cost / research | Gas → sensor table ([Unit 2](02_Sensors.md#t-gas)) |
| (c) How detection works [5] | one principle (catalytic bead or electrochemical) + system: sense → outstation → network → SCADA → alarm / trip | **Fig 1.8** |

Full answer: [PYQ 2024-25, Q11](PYQ_Solutions/PYQ_2024-25.md#q11).

---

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

## PYQs from this unit

| Question | Marks | Solution |
|---|---|---|
| Why is environmental parameter monitoring important for IoT? (A-II) | 1 | [Solved](PYQ_Solutions/PYQ_2024-25.md#q1) |
| Primary role of IoT in environmental monitoring (A-VIII) | 1 | [Solved](PYQ_Solutions/PYQ_2024-25.md#q1) |
| Why is measurement and monitoring of environmental parameters crucial in IoT? (B-2) | 5 | [Solved](PYQ_Solutions/PYQ_2024-25.md#q2) |
| Toxic gases in coal mines (C-11a) | 5 | [Solved](PYQ_Solutions/PYQ_2024-25.md#q11) |
| How toxic gas is detected in coal mines (C-11c) | 5 | [Solved](PYQ_Solutions/PYQ_2024-25.md#q11) |

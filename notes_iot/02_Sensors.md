# Unit 2 · Sensors: Working Principles, Types, Selection

[⬅ Unit 1](01_Environmental_Monitoring.md) · [README](README.md) · [Next: Unit 3 ➡](03_Characteristics_CPE_Impedance.md)

**Syllabus (8 L):** Sensors: working principles; different types; selection of sensors for practical applications. Introduction of different types of sensors such as **capacitive, resistive, Surface Acoustic Wave (SAW)** for temperature, pressure, humidity, toxic gas etc.

**PYQ hits: 8 questions, 33 marks (2024-25): A-III (resistive), A-V (SAW), A-IX (pressure), B-3 (classify sensors, 5), C-7a (SAW temperature sensor, 8), C-7b (humidity sensors, 7), C-11b (gas sensors for coal mines, 5), C-11c (how gas is detected, 5).**
🔴🔴 **The highest-scoring unit in the paper. Learn this one first.**

| Topic | Tier | PYQ hits |
|---|---|---|
| [2.1 Sensor, transducer, actuator](#t-basics) | 🔴 | base for all |
| [2.2 Classification of sensors](#t-classify) | 🔴 | B-3 (5) |
| [2.3 Selecting a sensor for a practical application](#t-selection) | 🟠 | syllabus line |
| [2.4 Capacitive sensors (+ numerical)](#t-capacitive) | 🔴 | base of humidity, pressure |
| [2.5 Resistive sensors: RTD, thermistor, strain gauge (+ numericals)](#t-resistive) | 🔴 | A-III |
| [2.6 Pressure sensors](#t-pressure) | 🔴 | A-IX |
| [2.7 SAW sensors and the SAW temperature sensor (+ numerical)](#t-saw) | 🔴🔴 | A-V, C-7a (8) |
| [2.8 Humidity sensors](#t-humidity) | 🔴 | C-7b (7) |
| [2.9 Toxic-gas sensors: MOS, catalytic, electrochemical, NDIR, SAW](#t-gas) | 🔴 | C-11b, C-11c (10) |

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

<a id="t-basics"></a>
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

<a id="t-classify"></a>
## 2.2 Classification of sensors 🔴

**PYQ hit: B-3 "Classify different types of sensors used in IoT applications." (5 marks).**

![Fig 2.3: Classification of sensors](assets/02_classification.png)

*Fig 2.3: Six ways to classify sensors. **Draw this tree in B-3**: one root, six branches, 2–3 examples each.*

**Mnemonic: "MP-OCPA"** → **M**easurand, **P**ower, **O**utput, **C**ontact, **P**rinciple, **A**pplication ("**M**y **P**hone **O**ften **C**atches **P**oor **A**udio").

### 1. By measurand (what is sensed)

| Class | Measures | IoT examples |
|---|---|---|
| **Physical** | temperature, pressure, force, motion, light, sound, flow, level | LM35, BMP280 (pressure), MPU6050 (accelerometer + gyro), LDR |
| **Chemical** | gases, humidity, pH, ions | MQ-7 (CO), DHT22 (RH), pH probe |
| **Biological (biosensors)** | glucose, DNA, enzymes, bacteria | glucose strip, continuous glucose monitor |

### 2. By power need

| Class | Idea | Examples |
|---|---|---|
| **Self-generating** | produces its own electrical output from the measurand, no supply needed | thermocouple (Seebeck voltage), piezoelectric, photovoltaic cell |
| **Needs excitation** | needs an external voltage/current to read the change | RTD, thermistor, strain gauge, capacitive, LDR |

> ⚠️ **Careful with "active/passive":** books disagree. Instrumentation books (e.g., Indian measurement texts) call self-generating sensors **active**; Fraden's *Handbook of Modern Sensors* calls them **passive** (because they need no external power) and calls sensors that need excitation **active**. In the exam, write the definition you're using in one line; then either way is correct.

### 3. By output signal
- **Analog**: continuous voltage/current (LM35: 10 mV/°C; thermistor divider).
- **Digital**: data bits over I²C, SPI, UART or 1-Wire (DHT22, BME280, DS18B20). Most **smart sensors** (Unit 3–4) are digital.

### 4. By contact
- **Contact**: must touch the object (thermocouple, soil probe, pH electrode).
- **Non-contact**: senses from a distance (IR thermometer, ultrasonic, radar, LiDAR, camera, PIR).

### 5. By working (transduction) principle
**Resistive · capacitive · inductive · piezoelectric · optical · acoustic (SAW) · electrochemical · thermoelectric · magnetic (Hall effect)**.

### 6. By application field
Environmental, medical/wearable, automotive, agriculture, industrial, consumer (smartphones), smart home, security.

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

<a id="t-selection"></a>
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

<a id="t-capacitive"></a>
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
**Disadvantages:** small capacitance (pF) → affected by **stray/parasitic capacitance** of cables; needs a **guard/shield** and careful interface electronics (C-to-V or C-to-frequency, [Unit 5](05_Interface_Silicon_Future.md#t-interface)); non-linear when d changes (C ∝ 1/d).

### Numerical (capacitive pressure sensor)

**Q.** Two plates, area A = 1 cm², gap d = 0.1 mm, air between (εᵣ = 1). Find C. If pressure pushes the gap to 0.09 mm, find the new C and the change.

- A = 1 cm² = 1 × 10⁻⁴ m², d = 0.1 mm = 1 × 10⁻⁴ m
- C₁ = 8.854 × 10⁻¹² × 1 × 10⁻⁴ / 1 × 10⁻⁴ = **8.854 pF**
- C₂ = 8.854 × 10⁻¹² × 1 × 10⁻⁴ / 0.9 × 10⁻⁴ = **9.838 pF**
- ΔC = **+0.984 pF (≈ +11 %)** for a 10 % smaller gap. Note: C rises by 11 %, not 10 %, because C ∝ 1/d is non-linear.

---

<a id="t-resistive"></a>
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
| **Resistive humidity** | ions in a hygroscopic film | humidity ([2.8](#t-humidity)) |
| **Chemiresistor (MOS)** | surface reactions change conductivity | toxic gases ([2.9](#t-gas)) |
| **Soil-moisture probe** | water lowers soil resistance | soil moisture |

![Fig 2.6: RTD vs NTC thermistor](assets/02_resistive_temp.png)

*Fig 2.6: An RTD is linear; an NTC thermistor is steep and non-linear. **Draw both curves** on one sketch in a comparison answer.*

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

<a id="t-pressure"></a>
## 2.6 Pressure sensors 🔴

**PYQ hit: A-IX "What is the primary function of pressure sensors?" → (c) Measuring force exerted by a fluid.**

> **Definition:** *A pressure sensor measures the **force per unit area** (P = F/A) exerted by a gas or liquid, and converts it into an electrical signal, usually through the bending of a thin diaphragm.*

- **Absolute** (vs vacuum, e.g., barometer, altimeter), **gauge** (vs atmosphere, e.g., tyre pressure), **differential** (difference between two points, e.g., air filter clogging, flow).
- Units: pascal (Pa = N/m²), hPa, bar (10⁵ Pa), psi.

![Fig 2.8: Capacitive and piezoresistive pressure sensors](assets/02_pressure.png)

*Fig 2.8: Two MEMS pressure sensors. **Draw the left one** for a capacitive question and the **right one** for a "silicon / MEMS" question ([Unit 5](05_Interface_Silicon_Future.md#t-silicon)).*

| Type | How it works | Note |
|---|---|---|
| **Capacitive** | diaphragm bends → gap d ↓ → C ↑ | low power, low drift (e.g., weather, medical) |
| **Piezoresistive** | 4 resistors diffused in a silicon diaphragm, in a Wheatstone bridge | most common MEMS type (car MAP sensors, BMP280-type barometers) |
| **Strain-gauge** | metal gauges glued on a diaphragm | industrial, high pressure |
| **Piezoelectric** | crystal gives charge when squeezed | only **changing** pressure (engine knock, blast) |
| **Resonant / SAW** | diaphragm stress changes a resonant frequency | high accuracy; wireless SAW TPMS (tyre pressure) |

IoT uses: smart weather stations, altitude in phones and drones, **tyre pressure monitoring (TPMS)**, water-tank level, pipeline leaks, blood-pressure cuffs.

---

<a id="t-saw"></a>
## 2.7 Surface Acoustic Wave (SAW) sensors 🔴🔴

**PYQ hits: A-V "SAW sensors are typically used for:" (gas detection is the classic answer) and C-7a "Explain the working principle of Acoustic Wave based Temperature sensor used in temperature measurement." (8 marks).**

> **Definition:** *A SAW sensor is a device in which an **interdigital transducer (IDT)** on a **piezoelectric substrate** launches an acoustic (sound) wave that travels along the surface. Any change in the measurand (temperature, mass, pressure, gas) changes the wave's **velocity**, and therefore its **frequency, phase or time delay**, which is measured as the sensor output.*

**Kid version:** imagine a ripple running across the skin of a drum. Heat the drum and the skin loosens, so the ripple slows down. If you time the ripple very precisely, you know how hot the drum is. A SAW sensor does this on a crystal chip, with ripples only a few micrometres long, at millions of ripples per second.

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

### How it works (step by step)

1. An RF voltage at frequency f is applied to the **input IDT**.
2. Because the substrate is **piezoelectric**, the alternating electric field between neighbouring fingers squeezes and stretches the crystal surface → a **surface acoustic (Rayleigh) wave** is launched.
3. The wave is strongest when the IDT period matches the wavelength: **f₀ = v / λ** (synchronous frequency).
4. The wave travels along the **delay path L** at velocity v (about 3000–4000 m/s, ~100 000 times slower than light, so a long delay fits on a tiny chip). Delay: **τ = L / v**.
5. At the **output IDT**, the wave squeezes the crystal again, and the piezoelectric effect turns it back into an RF voltage.
6. The **measurand changes v (and L)** → the output's **frequency, phase (φ = 2πf₀L/v) or delay** shifts. Measuring that shift gives the reading.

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

**Advantages:** high sensitivity and resolution, **frequency output** (easy to digitise, noise-resistant), small, rugged, **passive and wireless** possible, works at **high temperatures and on rotating or high-voltage parts** (motor rotors, switchgear busbars, turbines), cheap batch fabrication (photolithography, [Unit 4](04_Architecture_Fabrication.md#t-photolitho)).
**Limitations:** **cross-sensitivity** (pressure, mass, humidity also shift f), needs RF electronics, substrate cut must be chosen carefully, packaging must avoid strain.

### Numerical (SAW temperature sensor)

**Q.** A SAW delay line on YZ-LiNbO₃ (v = 3488 m/s) has IDT period λ = 40 µm and path L = 5 mm. TCF = −94 ppm/°C. Find (i) f₀, (ii) delay τ, (iii) frequency shift for a +50 °C rise, (iv) sensitivity.

- (i) f₀ = v / λ = 3488 / (40 × 10⁻⁶) = **87.2 MHz**
- (ii) τ = L / v = 5 × 10⁻³ / 3488 = **1.43 µs**
- (iii) Δf = TCF × f₀ × ΔT = (−94 × 10⁻⁶) × 87.2 × 10⁶ × 50 = **−409.8 kHz** (frequency falls by about 0.41 MHz)
- (iv) Sensitivity = Δf/ΔT = −94 × 10⁻⁶ × 87.2 × 10⁶ = **−8.2 kHz/°C**. A counter that resolves 100 Hz can resolve about **0.01 °C**.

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

<a id="t-humidity"></a>
## 2.8 Humidity sensors 🔴

**PYQ hit: C-7b "Explain the working principle of Humidity type sensors used in IoT applications." (7 marks).**

> **Definition:** *A humidity sensor measures the amount of water vapour in air, usually as **relative humidity (RH)**: RH = (actual vapour pressure p_v / saturation vapour pressure p_s at that temperature) × 100 %.*

- **Absolute humidity** = grams of water per m³ of air.
- **Dew point** = temperature at which the air becomes saturated (RH = 100 %) and water condenses.

**Numerical:** p_v = 1.6 kPa, p_s at 25 °C = 3.17 kPa → RH = 1.6/3.17 × 100 = **50.5 %**.

**Kid version:** a humidity sensor has a **sponge-like layer**. Damp air → the sponge drinks water → its electrical property changes: it stores more charge (capacitive) or conducts more easily (resistive).

![Fig 2.12: Capacitive humidity sensor and response curves](assets/02_humidity.png)

*Fig 2.12: Left: capacitive humidity sensor cross-section. Middle: C rises linearly with RH. Right: a resistive sensor's impedance falls exponentially. **Draw the cross-section + one curve** in C-7b.*

### Type 1: Capacitive humidity sensor (most common: DHT22, SHT3x, HIH-series)

- **Structure:** substrate → bottom electrode → **hygroscopic dielectric** (polyimide polymer, cellulose acetate, or **porous Al₂O₃ made by anodization**, [Unit 4](04_Architecture_Fabrication.md#t-anodization)) → **thin porous top electrode** that lets water vapour through. Often made as **interdigitated electrodes (IDE)** with the film on top.
- **Principle:** the film absorbs water molecules in proportion to RH. Water has **εᵣ ≈ 80**; the polymer has εᵣ ≈ 3–4. So more water → εᵣ of the film ↑ → **C ↑** (C = ε₀εᵣA/d).
- **Output:** capacitance changes almost **linearly** with RH (0–100 %), read by a C-to-frequency or C-to-digital circuit.
- **Pros:** linear, wide range (0–100 % RH), low power, low temperature dependence, long life. **Cons:** small signal (pF), needs good electronics; can drift after long exposure to very high humidity or chemicals.

**Worked number:** polyimide film, A = 4 mm², d = 1 µm. If εᵣ rises from 3.5 (dry) to 3.8 (humid): C goes from 8.854×10⁻¹² × 3.5 × 4×10⁻⁶ / 10⁻⁶ = **124 pF** to **134.6 pF**.

### Type 2: Resistive (impedance) humidity sensor (DHT11-type)

- **Structure:** interdigitated electrodes covered with a hygroscopic **conductive** film: salts (LiCl), conductive polymers, or ceramic metal oxides.
- **Principle:** absorbed water lets **ions move** (and water forms conducting paths) → resistance **falls exponentially** as RH rises (e.g., MΩ at 20 % RH to kΩ at 90 % RH).
- **Must use AC excitation** (not DC): DC would polarise and electrolyse the film.
- **Pros:** cheap, simple, interchangeable. **Cons:** non-linear (needs a log/lookup table), poor at very low RH, temperature-dependent, less accurate.

### Type 3: Other humidity sensors (one line each)
- **Thermal-conductivity** sensor: two thermistors, one sealed in dry nitrogen, one exposed; humid air conducts heat differently → **absolute humidity**.
- **Gravimetric (QCM / SAW)**: hygroscopic film on a crystal; absorbed water adds mass → frequency falls ([2.7](#t-saw)).
- **Chilled-mirror (optical) dew-point hygrometer**: cools a mirror until dew forms; the most accurate, used as a **reference** for calibration.
- **CPE / phase-angle sensor**: the **phase angle** of a γ-Al₂O₃ film on interdigitated electrodes changes with RH ([Unit 3, CPE](03_Characteristics_CPE_Impedance.md#t-cpe)).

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

<a id="t-gas"></a>
## 2.9 Toxic-gas sensors 🔴

**PYQ hits: C-11b "What types of sensors are used to detect those (coal-mine gases)?" and C-11c "How is toxic gas detected using sensors in coal mines?" (5 + 5 marks).** The gases themselves are in [Unit 1](01_Environmental_Monitoring.md#t-coalmine).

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

### (a) Metal-oxide semiconductor (MOS / chemiresistor) sensor

![Fig 2.13: MOS gas sensor mechanism](assets/02_mos_gas.png)

*Fig 2.13: SnO₂ grains in air (thick depletion layer, high R) and in CO (thin layer, low R). **Draw two rows of circles** with "O⁻" around them.*

1. A thin/thick film of **n-type SnO₂** (also ZnO, WO₃) on a ceramic substrate is **heated to 200–400 °C** by a built-in heater.
2. **In clean air**, oxygen adsorbs on the grain surfaces and **traps electrons** (as O₂⁻ / O⁻). An electron-poor **depletion layer** forms at grain boundaries → high barrier → **high resistance Rₐ**.
3. **A reducing gas** (CO, CH₄, H₂, alcohol) reacts with surface oxygen: **CO + O⁻ → CO₂ + e⁻**. Electrons return to the grain → barrier falls → **resistance drops to R_g**.
4. **Sensitivity S = Rₐ / R_g.** Oxidising gases (NO₂, O₃) do the opposite (R rises).
- Examples: Figaro TGS series (invented by **Naoyoshi Taguchi, Japan, 1960s**); hobby **MQ-2** (LPG, smoke), **MQ-4** (methane), **MQ-7** (CO), **MQ-135** (air quality).
- **Pros:** cheap, sensitive, long life. **Cons:** **poor selectivity** (reacts to many gases), needs heater power, affected by humidity, drifts.

### (b) Catalytic bead (pellistor): the methane workhorse

![Fig 2.14: Catalytic bead in a Wheatstone bridge](assets/02_pellistor.png)

*Fig 2.14: Active and compensator beads in a Wheatstone bridge. **Draw this for CH₄ in C-11c.***

1. A tiny **platinum coil** inside a ceramic (alumina) **bead coated with a catalyst** (Pd/Pt) is heated to about 450 °C.
2. Methane touching the hot bead **burns without flame**: CH₄ + 2O₂ → CO₂ + 2H₂O + heat.
3. The bead gets hotter → Pt coil **resistance rises**.
4. A second, **inactive "compensator" bead** (no catalyst) sits in the other arm of a **Wheatstone bridge** to cancel ambient temperature and humidity.
5. Bridge **output voltage ∝ methane concentration**, read as **% LEL** (lower explosive limit; 100 % LEL of CH₄ ≈ 5 % by volume, so a 1 % alarm = 20 % LEL).
- **Limits:** needs oxygen; **poisoned** by silicones and lead, inhibited by H₂S; ambiguous above the LEL → combine with **NDIR**.

### (c) Electrochemical sensor: CO, H₂S, NO₂, SO₂, O₂

![Fig 2.15: Electrochemical gas sensor](assets/02_electrochemical.png)

*Fig 2.15: Three-electrode electrochemical cell. **Draw this for CO / H₂S.***

1. Gas diffuses through a **capillary/membrane** into the cell.
2. At the **working (sensing) electrode** it is oxidised or reduced: CO + H₂O → CO₂ + 2H⁺ + 2e⁻.
3. The **counter electrode** completes the reaction (½O₂ + 2H⁺ + 2e⁻ → H₂O); the **reference electrode** keeps the working electrode at a fixed potential (via a **potentiostat**).
4. The **current** (nA–µA) is **proportional to gas concentration**; a transimpedance amplifier turns it into a voltage ([Unit 5](05_Interface_Silicon_Future.md#t-interface)).
- **Pros:** **selective, linear, very low power**, ppm-level sensitivity. **Cons:** limited life (2–3 years), electrolyte can dry out, needs calibration.
- **O₂ sensor (galvanic):** a lead anode is consumed; current ∝ O₂ partial pressure.

### (d) NDIR (non-dispersive infrared) sensor: CO₂ and CH₄

![Fig 2.16: NDIR sensor](assets/02_ndir.png)

*Fig 2.16: IR lamp → gas chamber → filters → detectors. **Draw this for CO₂ / high-range CH₄.***

1. An IR lamp shines through a chamber containing the sample.
2. Each gas absorbs its own wavelength: **CO₂ ≈ 4.26 µm, CH₄ ≈ 3.3 µm**.
3. A filter passes only that wavelength to the detector; more gas → less light (**Beer–Lambert: I = I₀ e^(−εcl)**).
4. A **reference channel** (non-absorbed wavelength, e.g., 3.9 µm) cancels lamp ageing and dirt.
- **Pros:** no oxygen needed, **not poisoned**, stable, full 0–100 % range. **Cons:** costlier, larger, more power than electrochemical.

### (e) SAW gas sensor
Selective film on a SAW delay line → absorbed gas changes mass → frequency shift ([2.7](#t-saw)). Very sensitive (ppb); still mostly research/special use.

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

## Unit 2: 15-mark answer skeletons (match C-7 and C-11 of 2024-25)

| Question | Headings | Draw |
|---|---|---|
| C-7a SAW temperature sensor [8] | definition → piezoelectric + IDT → working steps → f₀ = v/λ, τ = L/v → why T changes v (TCD/TCF) → LiNbO₃ vs quartz → delay line / resonator / wireless → pros & cons → numerical | **Fig 2.9**, Fig 2.11 |
| C-7b Humidity sensors [7] | RH definition + formula → capacitive (structure, εᵣ of water, linear) → resistive (IDE, ions, exponential, AC) → table → uses | **Fig 2.12** |
| C-11b Sensors for mine gases [5] | gas → sensor table + one line on each principle | table |
| C-11c How gas is detected [5] | one sensor principle (catalytic or electrochemical) + the system chain ([Unit 1, Fig 1.8](01_Environmental_Monitoring.md#t-minesystem)) | **Fig 2.14** or 2.14 + Fig 1.8 |

Full answers: [PYQ 2024-25, Q7](PYQ_Solutions/PYQ_2024-25.md#q7) and [Q11](PYQ_Solutions/PYQ_2024-25.md#q11).

---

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

## PYQs from this unit

| Question | Marks | Solution |
|---|---|---|
| Resistive sensors are used to measure… (A-III) | 1 | [Solved](PYQ_Solutions/PYQ_2024-25.md#q1) |
| SAW sensors are typically used for… (A-V) | 1 | [Solved](PYQ_Solutions/PYQ_2024-25.md#q1) |
| Primary function of pressure sensors (A-IX) | 1 | [Solved](PYQ_Solutions/PYQ_2024-25.md#q1) |
| Classify sensors used in IoT (B-3) | 5 | [Solved](PYQ_Solutions/PYQ_2024-25.md#q3) |
| Acoustic-wave temperature sensor (C-7a) | 8 | [Solved](PYQ_Solutions/PYQ_2024-25.md#q7) |
| Humidity sensors (C-7b) | 7 | [Solved](PYQ_Solutions/PYQ_2024-25.md#q7) |
| Sensors for coal-mine gases (C-11b) | 5 | [Solved](PYQ_Solutions/PYQ_2024-25.md#q11) |
| How toxic gas is detected (C-11c) | 5 | [Solved](PYQ_Solutions/PYQ_2024-25.md#q11) |

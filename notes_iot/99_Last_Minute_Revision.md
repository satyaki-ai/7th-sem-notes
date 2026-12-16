# 99 · Last-Minute Revision (1 block per unit)

[⬅ README](README.md) · Read this the night before and on the morning of the exam. 🔴 = Tier 1.

---

## Unit 1 · Environmental monitoring 🔴 (12 marks last time)

<img src="assets/01_monitoring_system.png" width="360" alt="IoT monitoring system thumbnail">

- **Parameters:** air (PM2.5, PM10, CO, NO₂, SO₂, O₃, CO₂), water (pH, DO, turbidity, TDS), soil (moisture, NPK), weather (T, RH, pressure), noise, radiation.
- **Measurement** = value once; **monitoring** = repeated measurement + compare with limits + act.
- **Why monitor ("HEAL PRICES"):** Health, Early warning, Action in real time, Laws, Policy, Resource saving, Industry/mine safety, Climate research, Ecosystems, Smart cities/farms.
- **IoT chain:** sense → condition → process → send → analyse → act (Fig 1.3).
- **Coal-mine damps:** Firedamp CH₄ (explosive 5–15 %, at roof) · Whitedamp CO (poison) · Blackdamp CO₂ (suffocation, at floor) · Stinkdamp H₂S · NOₓ, SO₂, H₂ · Afterdamp. Mnemonic **"My Cat Can Hear Nine Small Hens"**.
- **Mine system:** fixed + portable detectors → outstation → cable / leaky feeder / mesh → SCADA + tube bundle → alarm, **methane power trip**, ventilation, evacuation.
- **Top PYQs:** B-2 (why monitor) · C-11a (gases) · A-II, A-VIII → "real-time".

## Unit 2 · Sensors 🔴🔴 (33 marks)

<img src="assets/02_saw_device.png" width="360" alt="SAW device thumbnail">

- **Classify 6 ways:** measurand · power (self-generating vs needs excitation) · output (analog/digital) · contact · principle · application.
- **Capacitive:** C = ε₀εᵣA/d; change ε (humidity), d (pressure) or A (position).
- **Resistive:** RTD R = R₀(1+αT) (Pt100 at 100 °C = 138.5 Ω) · NTC thermistor · strain gauge ΔR/R = GF·ε · piezoresistive pressure (full bridge on Si diaphragm).
- **SAW:** IDT on piezo substrate → Rayleigh wave · **f₀ = v/λ**, **τ = L/v**, **Δf = TCF·f₀·ΔT** · LiNbO₃ TCF ≈ −94 ppm/°C (sensor), ST-quartz ≈ 0 (reference) · wireless passive tags. Example: 87.2 MHz, −8.2 kHz/°C.
- **Humidity:** RH = p_v/p_s × 100 % · **capacitive** (polyimide / porous Al₂O₃, εᵣ water ≈ 80, linear) · **resistive** (ions, R falls exponentially, AC drive).
- **Gas sensors "CAT-IR-ELECTRO":** CH₄ → catalytic bead (bridge, % LEL) + NDIR · CO₂ → NDIR (4.26 µm) · CO, H₂S, NO₂, SO₂, O₂ → electrochemical (current ∝ ppm) · MOS SnO₂ (R falls in reducing gas, poor selectivity).
- **Top PYQs:** C-7a SAW · C-7b humidity · C-11b/c gas sensors · B-3 classify · A-III (all), A-V (gas), A-IX (fluid force).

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

## Unit 4 · Architecture & fabrication 🟠 (6 marks)

<img src="assets/04_architecture.png" width="360" alt="Smart sensor architecture thumbnail">

- **Architecture:** sensing element → amp → filter → ADC → MCU (+ memory, TEDS) → comms; power management; actuator output.
- **Processes:** screen printing (thick film, paste, squeegee, firing) · photolithography (coat, bake, expose through mask, develop, etch, strip; positive vs negative resist) · electroplating (Faraday m = MIt/nF) · PVD (evaporation, sputtering) · CVD (gas reacts on hot substrate; LPCVD, PECVD) · **anodization** · **sol-gel** (sol → gel → dry → anneal; dip/spin coat).
- **Anodization:** metal = anode; 2Al + 3H₂O → Al₂O₃ + 6H⁺ + 6e⁻; porous honeycomb, ~2.5 nm/V. Uses: humidity dielectric, TiO₂ nanotube gas sensors, templates.
- **Top PYQs:** B-5 anodization · A-XII sol-gel → film deposition.

## Unit 5 · Interface, silicon, future 🔴 (17 marks)

<img src="assets/05_interface_chain.png" width="360" alt="Interface chain thumbnail">

- **Chain:** excitation → front-end → INA → filter → ADC → MCU → digital I/F.
- **Front-ends:** bridge (quarter: V_s·ΔR/4R) · INA G = (1 + 2R/R_G)(R₃/R₂), high CMRR · TIA V = −IR_f · charge amp V = −Q/C_f · C-to-f · ADC LSB = V_ref/2ᴺ (12-bit, 3.3 V → 0.806 mV).
- **Effect on performance:** accuracy, resolution/SNR, sensitivity/linearity, drift, loading/self-heating, speed/power.
- **Silicon (10):** mechanical, many effects, CMOS integration, batch/low cost, MEMS, micromachining (KOH 54.7°, sacrificial), SiO₂/Si₃N₄, purity/reliability, low power, mature ecosystem/scalability. Limits: >150 °C, brittle, not piezoelectric.
- **Future:** edge AI/TinyML, self-powered, flexible/wearable, nanomaterials, bio, e-nose, LPWAN, security, quantum/3-D.
- **Top PYQs:** C-8a (10!) · C-8b · A-I (interface circuits) · A-VI (scalability).

## Unit 6 · Recent trends 🔴 (20 marks)

<img src="assets/06_ai_roles.png" width="360" alt="AI roles thumbnail">

- **Daily life:** phone (accel, gyro, mag, baro, proximity, light, fingerprint, camera, mic), wearables, home, car, city, farm.
- **Healthcare:** wearables (PPG, ECG, SpO₂), CGM, remote monitoring, fall detection, e-skin, smart pills. **Agriculture:** soil moisture + drip, NPK/pH, leaf wetness, NDVI drones, greenhouse, livestock collars, LoRaWAN.
- **Evolution:** conventional → smart → networked → intelligent (AI). **Architecture:** edge (<10 ms) → fog → cloud.
- **AI roles ("Calm Dogs Find Snacks And Play Very Energetically Everyday"):** Calibration, Drift, Fusion, Selectivity (e-nose), Anomaly, Prediction (maintenance), Virtual sensors, Edge AI/TinyML, Energy saving. Examples: LSM6DSOX MLC, Sony IMX500.
- **Consumer future:** health wearables, context-aware, natural UI, AR/VR, learning homes, always-on µW, cars, flexible; challenges: privacy, security, e-waste.
- **Top PYQs:** C-9a/b · B-6.

## Extra Unit 7 · IoT basics (outside syllabus) 🟢

- **IoT-A = Internet of Things – Architecture** (EU FP7, 2010–13) → IoT Architectural Reference Model (ARM).
- 3-layer: perception, network, application · 5-layer adds transport, processing, business.
- MQTT (pub-sub, TCP, broker) · CoAP (REST, UDP) · 6LoWPAN (IPv6 over 802.15.4) · LoRaWAN/NB-IoT (LPWAN).

---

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

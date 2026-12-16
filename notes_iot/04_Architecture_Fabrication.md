# Unit 4 · Architecture of Smart Sensors and Fabrication of Sensors

[⬅ Unit 3](03_Characteristics_CPE_Impedance.md) · [README](README.md) · [Next: Unit 5 ➡](05_Interface_Silicon_Future.md)

**Syllabus (10 L):** Architecture of smart sensors: important components, their features. Fabrication of sensor and smart sensor. Electrode fabrication: screen printing, photolithography, electroplating. Sensing film deposition: physical and chemical vapour deposition, anodization, sol-gel.

**PYQ hits: 2 questions, 6 marks (2024-25): A-XII (sol-gel → film deposition), B-5 (anodization, 5).**
🟠 **Danger zone:** 10 lecture hours (21 % of the syllabus) but only 6 marks last time. Like ERP in E-Commerce, this makes a **15-mark question on fabrication or architecture quite possible next time**. Learn the 7 processes as numbered steps + one diagram each.

| Topic | Tier | PYQ hits |
|---|---|---|
| [4.1 Architecture of a smart sensor](#t-architecture) | 🟠 | link to B-4 |
| [4.2 Fabrication of a sensor / smart sensor: the big picture](#t-fab) | 🟠 | – |
| [4.3 Electrode fabrication: screen printing](#t-screen) | 🟠 | – |
| [4.4 Electrode fabrication: photolithography](#t-photolitho) | 🟠 | – |
| [4.5 Electrode fabrication: electroplating (+ numerical)](#t-electroplating) | 🟠 | – |
| [4.6 Sensing-film deposition: overview](#t-film) | 🔴 | A-XII |
| [4.7 Physical vapour deposition (PVD)](#t-pvd) | 🟠 | – |
| [4.8 Chemical vapour deposition (CVD)](#t-cvd) | 🟠 | – |
| [4.9 Anodization](#t-anodization) | 🔴 | B-5 (5) |
| [4.10 Sol-gel](#t-solgel) | 🔴 | A-XII |
| [4.11 Comparison tables](#t-compare) | 🟠 | – |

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

<a id="t-architecture"></a>
## 4.1 Architecture of a smart sensor 🟠

> **Definition:** *The architecture of a smart sensor is the arrangement of its building blocks (sensing element, signal conditioning, ADC, processor, memory, communication interface and power management) integrated in one chip or package, so that it outputs **processed, calibrated, digital** information and can **test, calibrate and identify itself**.*

**Kid version:** think of a tiny robot reporter. **Eyes** (sensing element) see the event; **glasses** (signal conditioning) make the picture clear; a **translator** (ADC) turns it into numbers; a **brain** (MCU) thinks about it; a **diary** (memory) remembers facts about itself; a **phone** (communication) sends the story; and a **lunch box** (power) keeps it going.

![Fig 4.2: Architecture of a smart sensor](assets/04_architecture.png)

*Fig 4.2: Smart-sensor architecture. **Draw this in the exam**: 7 inner blocks in a dashed box, the measurand going in, digital data going out. Mnemonic: "**S**ome **S**mart **A**nimals **M**ake **M**any **C**lever **P**hone-calls".*

### Components and their features

| # | Block | What it does | Features / examples |
|---|---|---|---|
| 1 | **Sensing element (transducer)** | converts measurand → R, C, V, I or f | MEMS diaphragm, polymer film, SAW delay line, photodiode |
| 2 | **Signal conditioning** | excitation, amplification, filtering, bridge, C-to-V conversion | low-noise op-amps, instrumentation amplifier, anti-alias filter ([Unit 5](05_Interface_Silicon_Future.md#t-interface)) |
| 3 | **Multiplexer + ADC** | selects channels, converts analog → digital | 12–24-bit sigma-delta or SAR ADC |
| 4 | **Processor (MCU / DSP / AI core)** | linearisation, calibration, temperature compensation, filtering, data fusion, decision, compression | ARM Cortex-M, DSP; newer chips add a tiny **machine-learning core** |
| 5 | **Memory** | program, data buffer, **calibration coefficients**, **TEDS** (sensor ID, range, units, calibration date) | Flash, EEPROM, RAM |
| 6 | **Communication interface** | sends data, receives commands | wired: I²C, SPI, UART, CAN, 4–20 mA/HART; wireless: BLE, Zigbee, Wi-Fi, LoRa, NB-IoT |
| 7 | **Power management** | regulators, sleep modes, battery, **energy harvesting** (solar, vibration, thermal) | µA sleep current |
| 8 | (optional) **Actuator / output**, **clock/timer**, **security** (encryption, secure ID), **self-test (BIST)** circuits | |

### Features (abilities) of a smart sensor ("SELF-features")
- **Self-calibration**: corrects offset and gain using stored constants or a reference.
- **Self-identification**: tells the system who it is (TEDS).
- **Self-diagnosis / self-test**: detects its own faults.
- **Self-compensation**: corrects for temperature, humidity, ageing.
- **Self-adaptation**: changes sampling rate or range as needed.
- **Data processing and fusion**: combines several sensors (e.g., accelerometer + gyroscope).
- **Digital, networked output**, time stamping, low power, programmability, security.

### The IEEE 1451 smart transducer standard

![Fig 4.3: IEEE 1451 model](assets/04_ieee1451.png)

*Fig 4.3: IEEE 1451: TIM (with TEDS) + NCAP. **Draw** when "standards for smart sensors" or "TEDS" is asked.*

- **TIM** (Transducer Interface Module): sensors/actuators + signal conditioning + ADC/DAC + **TEDS**.
- **TEDS** (Transducer Electronic Data Sheet): memory inside the sensor with its ID, type, range, units, calibration. Lets the system configure the sensor **automatically: plug-and-play**.
- **NCAP** (Network Capable Application Processor): reads TEDS, runs the application, connects to the network.
- Family: 1451.0 (common functions), 1451.1 (NCAP object model), 1451.2 (point-to-point wired), 1451.3 (multidrop), 1451.4 (mixed-mode: analog signal + digital TEDS), 1451.5 (wireless), 1451.7 (RFID).

---

<a id="t-fab"></a>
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

## Part A: Electrode fabrication

<a id="t-screen"></a>
## 4.3 Screen printing 🟠

> **Definition:** *Screen printing is a **thick-film** technique in which a paste (ink) is forced through the open areas of a patterned mesh screen onto a substrate with a squeegee, then dried and fired/cured to form electrodes or sensing layers.*

**Kid version:** like making a T-shirt print: a stencil on a fine net, ink on top, swipe with a rubber blade, and the picture appears on the shirt.

![Fig 4.5: Screen printing](assets/04_screen_printing.png)

*Fig 4.5: Screen printing set-up and the 5 steps. **Draw the side view**: substrate, screen with gaps, paste, squeegee and arrow.*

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

<a id="t-photolitho"></a>
## 4.4 Photolithography 🟠

> **Definition:** *Photolithography ("light-stone-writing") transfers a pattern from a **photomask** onto a substrate using a **light-sensitive polymer (photoresist)** and UV light; the patterned resist then protects the layer below during **etching**, or defines where metal stays in **lift-off**. It is the main way to make fine (µm to sub-µm) electrodes such as SAW IDTs and MEMS structures.*

**Kid version:** like a sun-print: put a paper cut-out on special paper in the sun. Where the sun hits, the paper changes; where the cut-out blocks it, it doesn't. Wash it and the shape appears.

![Fig 4.6: Photolithography steps](assets/04_photolithography.png)

*Fig 4.6: The 7 steps with positive resist and etching. **Draw at least 5 small cross-sections** in a long answer; label substrate, metal and resist.*

### Steps (positive resist + etching)
1. **Clean** the substrate (solvents, RCA clean, piranha) and **dehydrate**; deposit the metal film (e.g., Au/Cr or Al by PVD, [4.7](#t-pvd)).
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

<a id="t-electroplating"></a>
## 4.5 Electroplating 🟠

> **Definition:** *Electroplating (electrodeposition) deposits a metal layer on a conductive surface by passing a **direct current** through an **electrolyte** containing ions of that metal; the substrate is the **cathode**, where the metal ions are **reduced** to metal.*

**Kid version:** metal "fishes" swim in a tank of liquid. Switch on the battery: the substrate becomes a magnet that pulls them in, and they stick on it layer by layer.

![Fig 4.8: Electroplating](assets/04_electroplating.png)

*Fig 4.8: Electroplating cell with reactions and Faraday's law. **Draw this** for any electroplating question.*

### Steps
1. Deposit a thin conductive **seed layer** (e.g., sputtered Cu or Au) on the substrate.
2. Pattern a thick **photoresist mould** by photolithography (through-mask plating; the LIGA idea for tall structures).
3. Dip the substrate (**cathode, −**) and the metal source or an inert electrode (**anode, +**) in the **electrolyte** (CuSO₄ + H₂SO₄ for Cu; nickel sulphamate for Ni; gold baths for Au).
4. Pass **DC current** at a controlled current density (e.g., ~10 mA/cm²) for a set time: **Mⁿ⁺ + ne⁻ → M** at the cathode.
5. Remove the resist and etch away the exposed seed layer.

**Faraday's law:** **m = (I × t × M) / (n × F)** (F = 96 485 C/mol); **thickness = m / (ρ × A)**.

### Numerical (electroplating)
**Q.** Copper is plated at I = 10 mA on 1 cm² for 30 minutes. Find the mass and thickness. (M = 63.55 g/mol, n = 2, ρ = 8.96 g/cm³)
- Charge Q = I × t = 0.010 × 1800 = **18 C**
- m = (18 × 63.55)/(2 × 96 485) = 1143.9/192 970 = **5.93 × 10⁻³ g = 5.93 mg**
- thickness = 5.93 × 10⁻³ / (8.96 × 1) = 6.62 × 10⁻⁴ cm = **6.6 µm**

**Advantages:** thick metal (µm to hundreds of µm) at low cost and room temperature; fills deep moulds; good conductivity.
**Disadvantages:** needs a conductive seed layer, thickness uniformity depends on current distribution, chemical waste, possible stress and roughness.
**Sensor uses:** thick electrodes and contacts, MEMS coils and microstructures (magnetic sensors), Ag/AgCl reference electrodes, Pt/Pd catalytic layers, gold for biosensors, **electrodeposited sensing films** (e.g., ZnO, conducting polymers).

---

## Part B: Sensing-film deposition

<a id="t-film"></a>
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

<a id="t-pvd"></a>
## 4.7 Physical vapour deposition (PVD) 🟠

> **Definition:** *PVD is a family of **vacuum** processes in which the coating material is turned into vapour by **physical** means (heating or ion bombardment) and condenses on the substrate as a thin film, **without chemical reaction** (except in "reactive" PVD).*

![Fig 4.9: Thermal evaporation and sputtering](assets/04_pvd.png)

*Fig 4.9: (a) thermal / e-beam evaporation, (b) sputtering. **Draw both chambers**: source at the bottom/top, substrate opposite, arrows of vapour.*

### (a) Thermal / e-beam evaporation
1. Load the substrate and the source material in a chamber; pump to **high vacuum** (~10⁻⁶ Torr) so atoms travel without collisions.
2. Heat the source: **resistive boat** (thermal) or **electron beam** (for high-melting metals/oxides).
3. Atoms evaporate, travel in **straight lines** (line-of-sight) and condense on the cooler substrate.
- Good for: Au, Al, Cr electrodes; simple, fast, pure films. Weak: poor coverage of steps, poor for alloys/compounds.

### (b) Sputtering
1. Fill the chamber with **argon** at low pressure (mTorr); apply high voltage → **plasma**.
2. **Ar⁺ ions** hit the **target** (cathode) and knock out atoms ("atomic billiards").
3. The atoms land on the substrate and build the film.
- **DC** sputtering for metals, **RF** for insulators (oxides), **magnetron** (magnets trap electrons → faster), **reactive** sputtering (add O₂/N₂: Sn target + O₂ → **SnO₂** gas-sensing film; Al + N₂ → **AlN** piezo film).
- Good: excellent adhesion, uniform, alloys and oxides, good thickness control. Weak: slower, costlier, substrate heating.

(Also: **pulsed laser deposition (PLD)**: a laser blasts the target; keeps complex oxide composition.)

**Sensor uses of PVD:** Pt/Au electrodes and heaters, Al IDTs on SAW devices, **SnO₂, ZnO, WO₃ gas-sensing films**, **ZnO / AlN piezoelectric films** for thin-film SAW/BAW sensors, Pd films for H₂ sensors.

---

<a id="t-cvd"></a>
## 4.8 Chemical vapour deposition (CVD) 🟠

> **Definition:** *CVD forms a solid thin film on a heated substrate by **chemical reaction or decomposition of gaseous precursors**; by-product gases are pumped away.*

![Fig 4.10: CVD reactor](assets/04_cvd.png)

*Fig 4.10: CVD tube reactor: gases in → react on hot wafers → by-products out. **Draw this** with one reaction written above it.*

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

<a id="t-anodization"></a>
## 4.9 Anodization 🔴

**PYQ hit: B-5 "How is anodization used in smart sensor fabrication?" (5 marks).**

> **Definition:** *Anodization is an **electrochemical oxidation** process in which the metal to be coated is made the **anode** in an electrolytic cell. Applying a voltage grows a controlled **oxide layer** on its surface. For aluminium in acid electrolytes the oxide is **porous anodic aluminium oxide (AAO)**, with self-ordered, honeycomb nano-pores.*

**Kid version:** rust is uncontrolled oxidation. Anodization is **controlled rusting**: we choose the voltage, acid and time, and the metal grows a neat oxide skin full of tiny straight tunnels, like a honeycomb seen from above.

![Fig 4.11: Anodization cell and porous alumina](assets/04_anodization.png)

*Fig 4.11: (a) The cell: metal = anode (+), Pt/graphite = cathode (−). (b) The porous alumina it creates. **Draw both** in B-5.*

### Process (steps)
1. **Prepare** the metal (Al, Ti, Ta, Nb…): degrease, clean, **electropolish** to make it smooth.
2. Set up the cell: **metal = anode (+)**, Pt or graphite = **cathode (−)**, in an **acid electrolyte**: oxalic (~40 V), sulphuric (~20–25 V), phosphoric (higher voltage, larger pores); for TiO₂ nanotubes, a **fluoride** electrolyte (NH₄F in ethylene glycol).
3. Apply a **constant DC voltage** (or current), keep the bath **cold (0–10 °C)** and stirred.
4. Reactions: anode **2Al + 3H₂O → Al₂O₃ + 6H⁺ + 6e⁻**; cathode **6H⁺ + 6e⁻ → 3H₂↑**.
5. The oxide grows as a thin **barrier layer** plus a thick **porous layer**; acid dissolves the oxide at the pore bottoms, so pores keep growing straight down.
6. **Two-step anodization** (Masuda & Fukuda, 1995): anodize, strip the first oxide, anodize again → highly ordered hexagonal pores.
7. Optional **pore widening** (dilute phosphoric acid), then **annealing**, and deposition of the top electrode or catalyst.

**Control knobs:** voltage (sets pore spacing: about **2.5 nm per volt**, e.g., 40 V → ~100 nm), acid type and concentration, temperature, time (sets thickness).

### How anodization is used in smart-sensor fabrication (B-5 points)
1. **Capacitive humidity sensors:** porous Al₂O₃ is the dielectric. Its huge internal surface absorbs water; εᵣ changes → C changes. Very fast and sensitive ([Unit 2](02_Sensors.md#t-humidity)).
2. **Gas sensors:** anodized **TiO₂ nanotubes** (and porous WO₃, ZnO) give high surface area → high sensitivity (e.g., H₂, NH₃, ethanol).
3. **Templates for nanostructures:** AAO pores are filled (by electroplating!) to make **nanowires/nanorods** of metals, oxides or polymers for nano-sensors.
4. **Biosensors:** porous alumina holds enzymes/antibodies; impedance changes when molecules bind.
5. **Dielectric and insulation layers:** a thin, dense **barrier-type** oxide insulates electrodes or forms capacitor dielectrics in sensor chips.
6. **Protection and packaging:** hard, corrosion-resistant anodic coatings on aluminium sensor housings.
7. **Optical sensors:** porous oxides change colour/reflectance when they absorb vapours.

**Advantages:** cheap, simple, room-to-low temperature, no vacuum, **precisely controlled nano-porosity**, large area, good adhesion (the oxide grows *from* the metal).
**Disadvantages:** only for "valve metals" (Al, Ti, Ta, Nb, Zr…), acid handling, brittle oxide, pore order needs careful control.

### ✍️ Exam-ready answer (B-5, 5 marks)

> **Answer:** *Anodization is the electrochemical oxidation of a metal (Al, Ti, Ta) used as the **anode** in an acid electrolyte. A DC voltage drives the reaction 2Al + 3H₂O → Al₂O₃ + 6H⁺ + 6e⁻ at the anode, while hydrogen is released at the cathode. The oxide grows as a thin barrier layer plus a porous layer of self-ordered hexagonal nano-pores whose size is fixed by voltage, acid and temperature (about 2.5 nm of pore spacing per volt).*
>
> *In smart-sensor fabrication it is used for: (1) **porous Al₂O₃ dielectric** in capacitive humidity sensors; (2) **TiO₂ nanotube** and other porous oxide films for gas sensors, giving very high surface area; (3) **AAO templates** to grow nanowires for nano-sensors; (4) enzyme/antibody support in **biosensors**; (5) thin **insulating** layers and protective coatings. It is cheap, low-temperature and gives precise nano-scale control. (Draw Fig 4.11.)*

---

<a id="t-solgel"></a>
## 4.10 Sol-gel 🔴

**PYQ hit: A-XII → sol-gel is used for (d) film deposition.**

> **Definition:** *Sol-gel is a **wet-chemical** process in which metal precursors (usually metal alkoxides) in solution undergo **hydrolysis and condensation** to form a **sol** (colloidal particles in liquid), which is coated on a substrate and turns into a **gel** (a 3-D solid network); drying and **annealing** convert it into a porous oxide film.*

**Kid version:** like making jelly: liquid mix → it thickens → it sets. Spread the liquid on the sensor before it sets, then bake it, and you get a thin ceramic coating full of tiny pores.

![Fig 4.12: Sol-gel process](assets/04_solgel.png)

*Fig 4.12: The 6 steps of sol-gel. **Draw this flow** with the two reactions written in.*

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

<a id="t-compare"></a>
## 4.11 Comparison tables 🟠

### Electrode fabrication

| | Screen printing | Photolithography | Electroplating |
|---|---|---|---|
| Type | thick-film printing | optical patterning + etch/lift-off | electrochemical deposition |
| Resolution | ~50–100 µm | µm to sub-µm | set by the resist mould |
| Thickness | 10–50 µm | thin film (deposited separately) | µm to hundreds of µm |
| Cost / equipment | low | high (clean room) | low–medium |
| Vacuum needed? | no | for the metal film, yes | no |
| Typical sensor | glucose strips, thick-film gas sensors | SAW IDTs, MEMS, CMOS sensors | thick contacts, coils, Ag/AgCl, nanowires |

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

## Unit 4: 15-mark answer skeletons (likely next time)

| Likely question | Headings | Draw |
|---|---|---|
| Architecture of a smart sensor + features [15] | definition → block diagram → each block's job → SELF-features → IEEE 1451 / TEDS → example (BME280 or smartphone IMU) | **Fig 4.2**, Fig 4.3 |
| Electrode fabrication: screen printing, photolithography, electroplating [15] | for each: definition → steps → diagram → pros/cons → sensor use; end with comparison table | **Fig 4.5, 4.6, 4.8** |
| Sensing-film deposition: PVD, CVD, anodization, sol-gel [15] | same pattern for each + comparison table | **Fig 4.9–4.12** |

Full B-5 answer: [PYQ 2024-25, Q5](PYQ_Solutions/PYQ_2024-25.md#q5).

---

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

## PYQs from this unit

| Question | Marks | Solution |
|---|---|---|
| Sol-gel process is used for… (A-XII) | 1 | [Solved](PYQ_Solutions/PYQ_2024-25.md#q1) |
| How is anodization used in smart sensor fabrication? (B-5) | 5 | [Solved](PYQ_Solutions/PYQ_2024-25.md#q5) |

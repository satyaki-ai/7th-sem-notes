# Extra Unit 7 · IoT Basics (OUTSIDE the syllabus)

[⬅ Unit 6](06_Recent_Trends.md) · [README](README.md) · [Next: Last-minute revision ➡](99_Last_Minute_Revision.md)

> ⚠️ **Why this unit exists:** the official OEC-AIML 701A syllabus is about **smart sensors** (Units 1–6). It has no unit on IoT architecture, protocols or communication models. But the 2024-25 paper asked **A-VII "What does IoT-A stand for?"**, which is general IoT knowledge. This short unit covers the general IoT basics most likely to appear as **1-mark MCQs**. Read it **last**, after Units 1–6.
>
> **Outside-syllabus questions in the 2024-25 paper: only A-VII (1 mark).** Everything else maps to Units 1–6.

**PYQ hit: A-VII (1 mark).**

| Topic | Tier | PYQ hits |
|---|---|---|
| [7.1 What is IoT?](#t-def) | 🟢 | |
| [7.2 Layered IoT architectures](#t-layers) | 🟢 | |
| [7.3 IoT-A and the Architectural Reference Model](#t-iota) | 🟠 | A-VII |
| [7.4 Physical and logical design, communication models](#t-design) | 🟢 | |
| [7.5 IoT protocols and wireless technologies](#t-protocols) | 🟢 | |
| [7.6 IoT levels, M2M vs IoT, SDN/NFV](#t-levels) | 🟢 | |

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

<a id="t-def"></a>
## 7.1 What is IoT? 🟢

> **Definition:** *The Internet of Things (IoT) is a network of physical objects ("things") with **sensors, actuators, processing and communication** that collect and exchange data over the internet, so that the data can be analysed and used to take **actions** with little or no human help.*

- The term "Internet of Things" is usually credited to **Kevin Ashton (1999)**, from his RFID supply-chain work at Procter & Gamble / MIT Auto-ID Center.
- **Characteristics (mnemonic "DISH-CC"):** **D**ynamic and self-adapting, **I**nteroperable protocols, **S**elf-configuring, **H**eterogeneous, **C**onnectivity with unique **identity** (IP address / ID), **C**ontext-aware and huge scale.
- **Building blocks:** things (sensors/actuators) → connectivity → gateway → cloud/data processing → user interface/application.

**Kid version:** IoT is like giving every object eyes (sensors), a mouth (network) and sometimes hands (actuators), and connecting them all to one big brain (the cloud) that helps them work together.

---

<a id="t-layers"></a>
## 7.2 Layered IoT architectures 🟢

![Fig 7.2: 3-layer and 5-layer architectures](assets/07_layers.png)

*Fig 7.2: 3-layer and 5-layer IoT architectures. **Draw the 3-layer stack** for any "IoT architecture" question.*

| 3-layer | 5-layer |
|---|---|
| **Perception**: sensors, actuators, RFID | **Perception**: same |
| **Network**: moves data (Wi-Fi, BLE, LoRa, cellular, gateways) | **Transport**: moves data · **Processing (middleware)**: stores and analyses (cloud, databases, edge) |
| **Application**: delivers services (smart home, health) | **Application**: services · **Business**: manages the whole system, business models, privacy |

> 📝 **Link to our syllabus:** the **perception layer** is where all the smart sensors of Units 2–6 live; the **edge–fog–cloud** model ([Unit 6.4](06_Recent_Trends.md#t-arch)) shows where the processing happens.

---

<a id="t-iota"></a>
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

<a id="t-design"></a>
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

<a id="t-protocols"></a>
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

<a id="t-levels"></a>
## 7.6 IoT levels, M2M vs IoT, SDN and NFV 🟢

![Fig 7.8: IoT levels](assets/07_levels.png)

*Fig 7.8: IoT deployment levels 1–6 (Bahga & Madisetti).*

### M2M vs IoT

| | M2M (machine-to-machine) | IoT |
|---|---|---|
| Communication | point-to-point, often proprietary, non-IP (e.g., SMS, serial) | IP-based, internet scale |
| Focus | hardware, single application | software, data analytics, many applications |
| Data | stored on-premise | cloud |
| Example | vending machine reports stock by SMS | smart home with many devices and apps |

### SDN and NFV (one line each)
- **SDN (Software-Defined Networking):** separates the **control plane** (decisions, in a central controller) from the **data plane** (forwarding, in switches), so the network is programmable.
- **NFV (Network Function Virtualisation):** runs network functions (firewall, router, load balancer) as **software on ordinary servers** instead of special boxes.

---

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

## PYQs from this unit

| Question | Marks | Solution |
|---|---|---|
| What does IoT-A stand for? (A-VII) | 1 | [Solved](PYQ_Solutions/PYQ_2024-25.md#q1) |

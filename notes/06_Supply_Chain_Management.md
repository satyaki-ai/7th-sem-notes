# Unit 6 · Supply Chain Management (SCM)

[⬅ Unit 5](05_Four_Cs.md) · [README](README.md) · [Next: Unit 7 ➡](07_E-Payment.md)

**Syllabus (3 L):** E-logistics, supply chain portal, supply chain planning tools (SCP tools), supply chain execution (SCE), SCE framework, Internet's effect on supply chain power.

**PYQ hits: 2 questions, 6 marks (2024-25): A-VI (what is SCM), B-3 (challenges in SCM).**

| Topic | Tier | PYQ hits |
|---|---|---|
| [6.1 What is SCM (three flows)](#t-scm) | 🔴 | A-VI (2024-25) |
| [6.2 Challenges in SCM](#t-challenges) | 🔴 | B-3 (2024-25) |
| [6.3 E-logistics](#t-elogistics) | 🟢 | – |
| [6.4 Supply chain portal](#t-portal) | 🟢 | – |
| [6.5 SCP tools vs SCE, SCE framework](#t-scp) | 🟢 | – |
| [6.6 Internet's effect on supply chain power](#t-internet-power) | 🟢 | – |

<!-- fig 06_mindmap | Fig 6.1: Unit 6 mind map -->
![Fig 6.1: Unit 6 mind map](assets/06_mindmap.png)

*Fig 6.1: Unit 6 mind map*

<details><summary>Mermaid source (06_mindmap)</summary>

```mermaid
mindmap
  root((Unit 6 SCM))
    Basics
      Definition
      Material info money flows
    Challenges
      Demand uncertainty
      Bullwhip
      Visibility
      Returns
    E-logistics
      WMS TMS
      Tracking
      3PL
    SC portal
      Suppliers
      Dealers
    SCP vs SCE
      Planning tools
      Execution framework
    Internet power shift
      Buyers gain
      Disintermediation
```

</details>
<!-- /fig -->

---

<a id="t-scm"></a>
## 6.1 What is supply chain management? 🔴

> **A-VI answer (exam definition):** *Supply chain management (SCM) is the planning, coordination and control of all activities that move a product from raw-material suppliers through manufacturers, distributors and retailers to the final customer, managing the flow of **materials, information and money** to deliver the right product, at the right place and time, at the lowest cost.*

**Kid version:** your T-shirt's journey: cotton farmer → mill → factory → warehouse → Myntra → your door. SCM is the "team captain" making sure that journey is fast, cheap and on time.

![Fig 6.2: Supply chain flows](assets/06_supply_chain_flow.png)

*Fig 6.2: Supply chain with material, information and money flows. **Draw this** in every SCM answer.*

| Flow | Direction | Example |
|---|---|---|
| **Material / product** | Forward (supplier → customer) | Phones shipped from factory to warehouse |
| **Information** | Both ways (orders back, tracking forward) | Order details, forecasts, delivery status |
| **Financial** | Backward (customer → supplier) | Payment, credit, invoices |
| **Reverse logistics** | Backward | Returns, repairs, recycling |

**Goals of SCM:** lower cost · less inventory · faster delivery · higher customer satisfaction · better coordination.

**E-SCM (electronic SCM)** = SCM using Internet tools: EDI, portals, ERP, RFID, cloud.

---

<a id="t-challenges"></a>
## 6.2 Challenges in supply chain management 🔴

**PYQ hit: B-3 "What are the challenges in supply chain management?" (5 marks)**

| # | Challenge | Simple meaning | E-commerce example |
|---|---|---|---|
| 1 | **Demand uncertainty / forecasting** | Hard to guess how much people will buy | Sale day demand spikes 10× |
| 2 | **Bullwhip effect** | Small demand change at the shop becomes huge swings upstream | See Fig 6.3 |
| 3 | **Inventory management** | Too much stock = cost; too little = lost sales | Out-of-stock during Diwali |
| 4 | **Lack of visibility / information sharing** | Partners don't see each other's data | Seller doesn't know warehouse stock |
| 5 | **Logistics cost & last-mile delivery** | Fuel, traffic, poor addresses, rural reach | Delivering in hilly villages |
| 6 | **Returns (reverse logistics)** | Many returns, especially fashion | Size problems on Myntra |
| 7 | **Supplier reliability & risk** | Late, poor-quality or single-source suppliers | Chip shortage hit car makers |
| 8 | **Disruptions** | Pandemics, strikes, wars, disasters | COVID-19 lockdowns; Suez Canal blockage (2021) |
| 9 | **Technology integration** | Old systems can't talk to new ones | ERP not linked with couriers |
| 10 | **Coordination & trust** among partners | Each wants its own profit | Disputes on margins |
| 11 | **Regulation & compliance** | Taxes, e-way bills, cross-border rules | GST e-way bill for goods movement |
| 12 | **Customer expectations** | Same-day, free delivery, easy returns | 10-minute grocery promises |
| 13 | **Sustainability** | Pressure to cut packaging and emissions | Green packaging |
| 14 | **Cyber security** | Hacking of SC systems and data | Ransomware stopping a logistics firm |

![Fig 6.3: Bullwhip effect](assets/06_bullwhip.png)

*Fig 6.3: The bullwhip effect (illustration). The further from the customer, the bigger the swings in orders.*

**Mnemonic for challenges: "DIVERS-CRT"** → **D**emand uncertainty, **I**nventory, **V**isibility, **E**xpectations of customers, **R**eturns, **S**upplier risk, **C**ost of logistics, **R**egulation/disruption, **T**echnology integration.

**Solutions (add 2 lines for full marks):** share data through **EDI / SC portals**, **CPFR** (collaborative planning, forecasting and replenishment), ERP + SCM software, RFID/GPS tracking, multiple suppliers, safety stock, 3PL partners, demand-sensing analytics/AI.

> 📝 **Exam tip:** Write 6–8 challenges, each with a **heading + 1 line + example**, then 2 lines of solutions. Draw the supply chain flow (Fig 6.2). That is a full-mark 5-marker.

---

<a id="t-elogistics"></a>
## 6.3 E-logistics 🟢

> **Definition:** *E-logistics is the use of the Internet and information technology to plan, manage and carry out logistics activities (order fulfilment, warehousing, transport, delivery tracking and returns) for online orders.*

<!-- fig 06_elogistics | Fig 6.4: E-logistics order fulfilment flow -->
![Fig 6.4: E-logistics order fulfilment flow](assets/06_elogistics.png)

*Fig 6.4: E-logistics order fulfilment flow*

<details><summary>Mermaid source (06_elogistics)</summary>

```mermaid
flowchart LR
  O["Online order<br/>placed"] --> W["Warehouse (WMS)<br/>pick, pack, label"]
  W --> T["Transport (TMS)<br/>route, carrier, hub"]
  T --> L["Last-mile delivery<br/>agent with handheld"]
  L --> C["Customer<br/>OTP, COD or prepaid"]
  C -. "return request" .-> R["Reverse logistics<br/>pickup, refund"]
  R -.-> W
  T -. "GPS / barcode tracking<br/>SMS updates" .-> C
```

</details>
<!-- /fig -->

| Component | Role |
|---|---|
| **Order management system** | Receives and tracks orders |
| **Warehouse management system (WMS)** | Stock location, picking, packing |
| **Transportation management system (TMS)** | Routes, carriers, freight cost |
| **Tracking tech** | Barcodes, **RFID**, GPS, SMS/app updates |
| **Last-mile delivery** | The final, costliest step to the door |
| **Reverse logistics** | Returns and refunds |
| **3PL / 4PL** | Outsourced logistics providers (3PL does the work; 4PL manages the whole chain) |

**Indian examples:** Ekart (Flipkart), Amazon Transportation Services, Delhivery, Shiprocket, India Post. **Fulfilled by Amazon (FBA)**: sellers keep stock in Amazon's warehouses and Amazon delivers.

---

<a id="t-portal"></a>
## 6.4 Supply chain portal 🟢

> **Definition:** *A supply chain portal is a secure, web-based single point of access (usually an extranet) through which a company and its suppliers, distributors and logistics partners share information and carry out transactions.*

![Fig 6.5: Supply chain portal](assets/06_sc_portal.png)

*Fig 6.5: Supply chain portal connecting all partners*

- **Shared items:** purchase orders, forecasts, inventory levels, ASN (advance shipping notice), invoices, payment status, catalogues, performance scorecards.
- **Types:** **supplier portal** (buy side), **customer/dealer portal** (sell side), **logistics portal**.
- **Benefits:** real-time visibility, less paper and phone calls, faster cycle times, fewer errors, better collaboration.
- **Examples:** Walmart's **Retail Link** (suppliers see store-level sales); **SAP Ariba Network**.

---

<a id="t-scp"></a>
## 6.5 Supply chain planning (SCP) tools vs supply chain execution (SCE) 🟢

> - **SCP tools:** *software that decides **what, how much, where and when** to buy, make, store and ship, using forecasts and optimisation.*
> - **SCE:** *software and processes that **carry out the plan day to day**: process orders, run warehouses, ship goods, track them and handle returns.*

**Kid version:** SCP is writing the **timetable** for a school trip; SCE is actually **driving the bus** on that timetable.

### SCP tools (planning)

| Tool | Decides |
|---|---|
| Demand planning / forecasting | How much customers will buy |
| Supply / network planning | Which plant or warehouse supplies whom |
| Production planning & scheduling | What to make, when, on which machine |
| Distribution & inventory planning | How much stock to keep where |
| Transportation planning | Best routes and loads |
| **APS** (Advanced Planning & Scheduling) | All of the above with optimisation |

Vendors: i2 Technologies and Manugistics (both now part of **Blue Yonder**, formerly JDA), **SAP APO / SAP IBP**, Oracle Advanced Supply Chain Planning.

### SCE framework

<!-- fig 06_sce_framework | Fig 6.6: Supply chain execution (SCE) framework -->
![Fig 6.6: Supply chain execution (SCE) framework](assets/06_sce_framework.png)

*Fig 6.6: Supply chain execution (SCE) framework*

<details><summary>Mermaid source (06_sce_framework)</summary>

```mermaid
flowchart LR
  A["1. Order planning<br/>accept order, check stock<br/>and promise date (ATP)"] --> B["2. Production<br/>make or assemble<br/>as scheduled"]
  B --> C["3. Replenishment<br/>refill stock at<br/>warehouses and stores"]
  C --> D["4. Distribution management<br/>warehouse, transport,<br/>delivery, tracking"]
  D --> E["5. Reverse logistics<br/>returns, repairs,<br/>recycling, refunds"]
```

</details>
<!-- /fig -->

**Mnemonic: "Our Production Runs Daily Right"** = Order planning, Production, Replenishment, Distribution management, Reverse logistics.

### SCP vs SCE

| Point | SCP (planning) | SCE (execution) |
|---|---|---|
| Question | What should we do? | Do it now, correctly |
| Time horizon | Weeks to months (strategic/tactical) | Hours to days (operational) |
| Inputs | Forecasts, capacities, costs | Actual orders, stock, shipments |
| Tools | Demand planning, APS, optimisation | Order mgmt, WMS, TMS, tracking |
| Output | Plans, schedules | Shipped orders, deliveries, returns |
| Analogy | Timetable | Driving the bus |

---

<a id="t-internet-power"></a>
## 6.6 Internet's effect on supply chain power 🟢

> *The Internet shifted power in the supply chain **towards the customer**, because information became free, transparent and instant.*

| Change | Effect on power | Example |
|---|---|---|
| **Price transparency** | Buyers gain power (compare in seconds) | Price-comparison apps |
| **Disintermediation** (cutting middlemen) | Manufacturers sell direct; distributors lose power | Dell, D2C brands (boAt, Mamaearth) |
| **Reintermediation** (new online middlemen) | Big marketplaces gain power over small sellers | Amazon, Flipkart |
| **E-marketplaces & reverse auctions** | Buyers push supplier prices down | B2B e-procurement, GeM |
| **Push → pull** (build-to-order) | Production follows real demand | Dell's made-to-order PCs |
| **Information sharing** | Bullwhip reduced; whole chain more efficient | EDI, CPFR, Retail Link |
| **Global sourcing** | Small firms reach global suppliers | Alibaba |
| **Speed competition** | Fastest chain wins | 10-minute delivery apps |

> 📝 **Exam tip:** Link to **Porter's five forces**: the Internet **raises buyer power**, **lowers entry barriers** (more rivals) and **changes supplier power**.

---

## Likely MCQs (Unit 6)

1. In a supply chain, payment (money) normally flows: (a) forward (b) backward (c) sideways (d) nowhere
2. Increasing order swings as we move upstream is called: (a) long-tail (b) bullwhip effect (c) network effect (d) halo effect
3. WMS stands for: (a) Web Mail Server (b) Warehouse Management System (c) Wide Mobile Service (d) Work Measurement System
4. Handling product returns is: (a) e-procurement (b) reverse logistics (c) replenishment (d) APS
5. Demand forecasting is part of: (a) SCE (b) SCP (c) CRM (d) EDI
6. Walmart's Retail Link is an example of a: (a) supply chain portal (b) payment gateway (c) CMS (d) firewall
7. Cutting out middlemen is called: (a) reintermediation (b) disintermediation (c) convergence (d) syndication

<details><summary>Answers</summary>

1-b, 2-b, 3-b, 4-b, 5-b, 6-a, 7-b
</details>

## PYQs from this unit

| Question | Marks | Solution |
|---|---|---|
| What is supply chain management (A-VI) | 1 | [Solved](PYQ_Solutions/PYQ_2024-25.md#q1) |
| Challenges in supply chain management (B-3) | 5 | [Solved](PYQ_Solutions/PYQ_2024-25.md#q3) |

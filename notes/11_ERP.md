# Unit 11 · Enterprise Resource Planning (ERP)

[⬅ Unit 10](10_Risk_Security.md) · [README](README.md) · [Revision sheet ➡](99_Last_Minute_Revision.md)

**Syllabus (10 L):** Features, capabilities and overview of commercial software; re-engineering work processes for IT applications; business process redesign; knowledge engineering and data warehouse. Business modules: finance, manufacturing (production), human resources, plant maintenance, materials management, quality management, sales & distribution. ERP market: ERP market place, SAP AG, PeopleSoft, BAAN, JD Edwards, Oracle Corporation. ERP present and future: EAI, ERP and e-commerce, ERP and Internet, future directions in ERP.

**PYQ hits: 0 in 2024-25.** ⚠️ **But this is the biggest unit (10 of 39 lecture hours, 26%).** A full Group C question on ERP is quite possible next time. Tier 🟠: learn the **exam-ready core** below (definition, features, modules, BPR, vendors, EAI, ERP + e-commerce).

| Topic | Tier | PYQ hits |
|---|---|---|
| [11.1 What is ERP? Evolution, features, capabilities, benefits](#t-erp) | 🟠 | – |
| [11.2 ERP implementation lifecycle](#t-lifecycle) | 🟠 | – |
| [11.3 BPR: re-engineering work processes, BPR vs TQM](#t-bpr) | 🟠 | – |
| [11.4 Knowledge engineering & data warehouse](#t-dw) | 🟢 | – |
| [11.5 Business modules](#t-modules) | 🟠 | – |
| [11.6 ERP market: SAP, Oracle, PeopleSoft, BAAN, JD Edwards](#t-market) | 🟠 | – |
| [11.7 EAI (Enterprise Application Integration)](#t-eai) | 🟢 | – |
| [11.8 ERP & e-commerce, ERP & Internet, future of ERP](#t-future) | 🟠 | – |

<!-- fig 11_mindmap | Fig 11.1: Unit 11 mind map -->
![Fig 11.1: Unit 11 mind map](assets/11_mindmap.png)

*Fig 11.1: Unit 11 mind map*

<details><summary>Mermaid source (11_mindmap)</summary>

```mermaid
mindmap
  root((Unit 11 ERP))
    Basics
      Single database
      MRP to MRP II to ERP
      Features
    Process change
      BPR Hammer
      BPR vs TQM
      Lifecycle
    Analytics
      Knowledge engineering
      Data warehouse ETL OLAP
    Modules
      Finance
      Production
      HR
      Plant maintenance
      Materials
      Quality
      Sales distribution
    Market
      SAP
      Oracle
      PeopleSoft JDE BAAN
    Future
      EAI
      ERP and e-commerce
      Cloud AI mobile
```

</details>
<!-- /fig -->

---

<a id="t-erp"></a>
## 11.1 What is ERP? 🟠

> **Definition:** *Enterprise Resource Planning (ERP) is an **integrated software package** that uses **one central database** to connect and automate all the main business functions of an organisation (finance, HR, production, materials, sales and more), so that information flows **across departments in real time**.*

**Kid version:** in a school without ERP, the library, the fee office and the exam cell each keep their own notebook about you, and the notebooks disagree. ERP gives the whole school **one big shared notebook**: change your address once, and everyone sees it.

The term "ERP" was coined by the research firm **Gartner** around **1990**.

### Evolution

<!-- fig 11_evolution | Fig 11.3: Evolution of ERP -->
![Fig 11.3: Evolution of ERP](assets/11_evolution.png)

*Fig 11.3: Evolution of ERP*

<details><summary>Mermaid source (11_evolution)</summary>

```mermaid
flowchart LR
  A["1960s<br/>Inventory control<br/>packages"] --> B["1970s<br/>MRP<br/>Material Requirements<br/>Planning"]
  B --> C["1980s<br/>MRP II<br/>Manufacturing Resource<br/>Planning (+finance)"]
  C --> D["1990s<br/>ERP<br/>whole enterprise,<br/>one database"]
  D --> E["2000s<br/>ERP II / extended ERP<br/>web, SCM, CRM,<br/>partners"]
  E --> F["2010s-now<br/>Cloud ERP<br/>mobile, AI, analytics"]
```

</details>
<!-- /fig -->

### Features

| Feature | Meaning |
|---|---|
| **Integration** | All modules share data; no re-entry |
| **Single central database** | One version of the truth |
| **Real-time** | Updates seen instantly everywhere |
| **Modular** | Buy/implement modules one by one |
| **Best practices built in** | Standard proven processes |
| **Configurable** | Set up by parameters, not new code |
| **Scalable, multi-site** | Grows with the company; multi-currency, multi-language, multi-company |
| **Workflow & security** | Approvals, role-based access, audit trail |
| **Reporting & analytics** | Dashboards, MIS reports |

**Mnemonic: "I SeRMBC-SWR"**, easier as "**I Sing Really Merry Ballads Constantly, Slowly Without Rest**" → Integration, Single DB, Real-time, Modular, Best practices, Configurable, Scalable, Workflow/security, Reporting.

### Capabilities (what ERP lets a company do)
- Run end-to-end processes: **order-to-cash**, **procure-to-pay**, **hire-to-retire**, **plan-to-produce**.
- Plan resources (material, machine, money, manpower) together.
- Consolidate finances across branches and countries.
- Support decisions with accurate, timely data.

### Benefits vs limitations

| Benefits | Limitations |
|---|---|
| No duplicate data; fewer errors | **High cost** (licence, hardware, consultants) |
| Faster processes, lower inventory | Long, risky implementation (months–years) |
| Better decisions (real-time data) | Hard to customise; may force process change |
| Better customer service (order status) | Employee resistance; heavy training |
| Standardised processes, transparency | Vendor dependence |
| Easier compliance and audit | Failures do happen (Hershey's 1999 ERP go-live hurt its Halloween deliveries) |

---

<a id="t-lifecycle"></a>
## 11.2 ERP implementation lifecycle 🟠

<!-- fig 11_lifecycle | Fig 11.4: ERP implementation lifecycle -->
![Fig 11.4: ERP implementation lifecycle](assets/11_lifecycle.png)

*Fig 11.4: ERP implementation lifecycle*

<details><summary>Mermaid source (11_lifecycle)</summary>

```mermaid
flowchart LR
  subgraph P[PLAN]
    direction TB
    A["1. Pre-evaluation<br/>screening"] --> B["2. Package<br/>evaluation"]
    B --> C["3. Project<br/>planning"]
    C --> D["4. Gap analysis<br/>As-Is vs To-Be"]
  end
  subgraph BUILD[BUILD]
    direction TB
    E["5. Re-engineering<br/>(BPR)"] --> F["6. Configuration /<br/>customisation"]
    F --> G["7. Team<br/>training"]
    G --> H["8. Testing"]
  end
  subgraph RUN[RUN]
    direction TB
    I["9. Going live<br/>data migration"] --> J["10. End-user<br/>training"]
    J --> K["11. Post-implementation<br/>support, upgrades"]
  end
  P --> BUILD
  BUILD --> RUN
```

</details>
<!-- /fig -->

**Mnemonic: "People Prefer Planning Good Re-engineering; Careful Teams Test, Go-live, Train, Post-support."**

**Approaches:** **big bang** (all modules at once), **phased** (module by module), **parallel** (old + new together for a while), **pilot** (one site first).

**Key success factors:** top-management support, clear goals, BPR, the right package, a good consultant/partner, user training, change management, clean data.

---

<a id="t-bpr"></a>
## 11.3 Re-engineering work processes: Business Process Redesign / Re-engineering (BPR) 🟠

> **Definition (Hammer & Champy, 1993):** *BPR is "the **fundamental rethinking** and **radical redesign** of business processes to achieve **dramatic improvements** in critical, contemporary measures of performance, such as **cost, quality, service and speed**."*

**Kid version:** instead of making the old bicycle slightly faster, you ask, "Do we even need a bicycle? Maybe a bus is better," and you redesign from a clean slate.

**Origin:** Michael Hammer, *"Reengineering Work: Don't Automate, Obliterate"*, Harvard Business Review, **1990**.

**Famous example:** **Ford's accounts payable**. Instead of matching three paper documents (PO, receiving note, invoice), Ford moved to "invoiceless" processing with a shared database and cut its accounts-payable headcount by about **75%**.

### Steps of BPR (Davenport & Short's 5 steps)

<!-- fig 11_bpr_steps | Fig 11.6: BPR steps -->
![Fig 11.6: BPR steps](assets/11_bpr_steps.png)

*Fig 11.6: BPR steps*

<details><summary>Mermaid source (11_bpr_steps)</summary>

```mermaid
flowchart LR
  A["1. Develop business vision<br/>and process objectives"] --> B["2. Identify processes<br/>to be redesigned"]
  B --> C["3. Understand and measure<br/>existing (As-Is) processes"]
  C --> D["4. Identify IT levers<br/>(ERP, Internet, EDI)"]
  D --> E["5. Design and build a prototype<br/>of the new (To-Be) process"]
  E -. "measure and improve" .-> C
```

</details>
<!-- /fig -->

**Hammer's principles (pick 4):** organise around **outcomes**, not tasks · let those who use a process's output perform it · capture information **once, at the source** · treat scattered resources as if centralised (via IT) · link parallel activities · put decisions where the work is done.

**Role of IT in re-engineering:** IT is the **enabler**. Shared databases (ERP) let many people use the same data at once; networks remove distance; expert systems let generalists do specialist work; EDI/Internet links partners; tracking technology locates goods automatically.

### BPR vs TQM (likely comparison)

| Point | BPR | TQM (Total Quality Management) |
|---|---|---|
| Change type | **Radical**, breakthrough | **Incremental**, continuous (kaizen) |
| Starting point | Clean slate | Existing process |
| Direction | Top-down | Bottom-up (all employees) |
| Frequency | One-time, big project | Ongoing |
| Risk | High | Low |
| Role of IT | Central enabler | Mostly statistical tools |
| Goal | Dramatic gains (cost, speed) | Steady quality improvement |

**ERP and BPR:** either redesign processes first and then configure the ERP, or **adopt the ERP's built-in best practices** ("vanilla" implementation). Either way, ERP without process change gives small benefit.

---

<a id="t-dw"></a>
## 11.4 Knowledge engineering and data warehouse 🟢

> **Knowledge engineering:** *the process of building **knowledge-based (expert) systems**: acquiring knowledge from human experts, **representing** it (rules, frames), validating it, and putting it into software that can reason and advise.* Pioneered by Edward Feigenbaum.

Steps: knowledge **acquisition** → **representation** → **validation** → **inference/implementation** → **maintenance**. In ERP it helps capture company know-how (e.g. rules for credit approval, configuration expertise).

> **Data warehouse (Bill Inmon):** *"a **subject-oriented, integrated, time-variant and non-volatile** collection of data in support of management's decision-making process."*

![Fig 11.5: Data warehouse architecture](assets/11_dw_architecture.png)

*Fig 11.5: Data warehouse architecture: sources → ETL → warehouse → data marts → OLAP / data mining / reports*

| Term | Meaning |
|---|---|
| **ETL** | Extract from sources, Transform (clean, integrate), Load into the warehouse |
| **Data mart** | Small warehouse for one department (sales, finance) |
| **Metadata** | Data about data (source, meaning, refresh time) |
| **OLAP** | Fast multi-dimensional analysis: slice, dice, drill-down, roll-up |
| **Data mining** | Finding hidden patterns: association (market basket), classification, clustering, prediction |

**Mnemonic for Inmon's 4 properties: "SITN" = "Sit In The Net"**: Subject-oriented, Integrated, Time-variant, Non-volatile.

### OLTP (ERP) vs OLAP (data warehouse)

| Point | OLTP (ERP database) | OLAP (data warehouse) |
|---|---|---|
| Purpose | Run daily operations | Analyse and decide |
| Data | Current, detailed | Historical, summarised |
| Operations | Insert/update many small transactions | Read-mostly, complex queries |
| Users | Clerks, operators | Managers, analysts |
| Example | Post a sales order | "Sales by region for 5 years" |

---

<a id="t-modules"></a>
## 11.5 ERP business modules 🟠

![Fig 11.2: ERP module wheel](assets/11_erp_wheel.png)

*Fig 11.2: ERP modules around a central database. **Draw this** in any ERP answer.*

| Module (SAP name) | Main functions | Example task |
|---|---|---|
| **Finance (FI/CO)** | General ledger, accounts receivable/payable, asset accounting, cost & profit-centre accounting (controlling), budgeting, financial reports | Post vendor invoice, balance sheet |
| **Manufacturing / Production (PP)** | Production planning, **MRP**, bill of materials (BOM), routing, capacity planning, shop-floor control, scheduling | Plan next month's production |
| **Human Resources (HR/HCM)** | Personnel records, **payroll**, time & attendance, recruitment, training, performance appraisal | Run monthly payroll |
| **Plant Maintenance (PM)** | **Preventive**, predictive and breakdown (corrective) maintenance, work orders, equipment history, spare parts | Schedule machine servicing |
| **Materials Management (MM)** | Purchasing/procurement, inventory, **vendor evaluation**, goods receipt, invoice verification, warehouse | Create purchase order |
| **Quality Management (QM)** | Quality planning, **inspection** (incoming, in-process, final), quality certificates, notifications, ISO compliance | Inspect incoming steel |
| **Sales & Distribution (SD)** | Inquiry → quotation → **sales order** → pricing → availability check → shipping/delivery → **billing**, credit management | Book a customer order |

**Mnemonic (syllabus order): "Fat Monkeys Hate Peeling Mangoes Quite Slowly"** → Finance, Manufacturing, HR, Plant maintenance, Materials, Quality, Sales & distribution.

### How modules work together: order-to-cash

<!-- fig 11_order_to_cash | Fig 11.9: Order-to-cash across ERP modules -->
![Fig 11.9: Order-to-cash across ERP modules](assets/11_order_to_cash.png)

*Fig 11.9: Order-to-cash across ERP modules*

<details><summary>Mermaid source (11_order_to_cash)</summary>

```mermaid
flowchart LR
  A["SD: sales order<br/>from customer"] --> B["MM: check stock /<br/>buy raw material"]
  B --> C["PP: plan and<br/>produce goods"]
  C --> D["QM: final<br/>inspection"]
  D --> E["SD: deliver<br/>and bill"]
  E --> F["FI: post invoice,<br/>receive payment"]
  P["PM: keeps machines<br/>running"] -.-> C
  H["HR: staff and<br/>payroll costs"] -.-> F
```

</details>
<!-- /fig -->

---

<a id="t-market"></a>
## 11.6 ERP market: market place and vendors 🟠

**ERP market place** = the whole ecosystem: **ERP vendors** (SAP, Oracle, Microsoft, Infor…), **implementation partners/consultants** (Accenture, Deloitte, TCS, Infosys, Wipro), **hardware/cloud providers**, **training** and **support** firms. Trends: consolidation by **takeovers**, a shift to **mid-size companies**, **cloud/SaaS** and **industry-specific** solutions.

![Fig 11.8: ERP vendor timeline](assets/11_vendor_timeline.png)

*Fig 11.8: Founding, key products and takeovers of the syllabus vendors*

| Vendor | Founded | Key facts | Strength |
|---|---|---|---|
| **SAP AG** (SAP SE since 2014) | **1972**, Germany (Walldorf), by 5 ex-IBM engineers incl. Hasso Plattner & Dietmar Hopp | R/2 (mainframe, 1979) → **R/3** (client-server, 1992) → ECC → **S/4HANA** (2015, in-memory) | World leader; all industries; strong integration |
| **Oracle Corporation** | **1977**, USA, Larry Ellison, Bob Miner, Ed Oates | Leading database; Oracle Applications / **E-Business Suite**; **Fusion Cloud ERP**; bought **PeopleSoft (2005)**, **NetSuite (2016)** | Database strength, cloud ERP, finance |
| **PeopleSoft** | **1987**, USA, Dave Duffield & Ken Morris | Famous for **HR (HRMS)** software; bought JD Edwards in **2003**; taken over by **Oracle in 2005** (hostile bid) | HR, higher education |
| **JD Edwards** | **1977**, Denver, USA (Jack Thompson, Dan Gregory, Ed McVaney) | Ran on **IBM AS/400**; OneWorld/EnterpriseOne; joined PeopleSoft 2003 → Oracle | Mid-size manufacturing, distribution |
| **BAAN** | **1978**, Netherlands, Jan Baan | Strong in **manufacturing**; accounting scandal (1998); → Invensys (2000) → SSA Global (2003) → **Infor** (2006, now **Infor LN**) | Discrete manufacturing, project industries |

### SAP vs Oracle vs PeopleSoft vs BAAN vs JD Edwards (quick compare)

| Point | SAP | Oracle | PeopleSoft | BAAN | JD Edwards |
|---|---|---|---|---|---|
| Origin | Germany | USA | USA | Netherlands | USA |
| Best known for | Full integrated suite | Database + apps | HR | Manufacturing | AS/400 mid-market |
| Status today | Independent leader | Independent leader | Oracle product | Infor LN | Oracle product |

**Other ERP products to name:** Microsoft Dynamics 365, Infor, Epicor, Sage, Workday (HR/finance cloud); Indian: **Ramco Systems**, **Tally** (accounting); open-source: **Odoo**, **ERPNext**.

---

<a id="t-eai"></a>
## 11.7 Enterprise Application Integration (EAI) 🟢

> **Definition:** *EAI is the use of **middleware, standards and services** to connect an organisation's separate applications (ERP, CRM, SCM, web shop, legacy systems) so they can **share data and processes** as one system.*

**Why needed:** companies have many systems that don't talk to each other ("islands of information"). EAI joins them without rewriting each one.

![Fig 11.7: EAI topologies](assets/11_eai.png)

*Fig 11.7: Point-to-point vs hub-and-spoke vs bus integration*

| Approach | How | Pros | Cons |
|---|---|---|---|
| **Point-to-point** | Direct link between each pair | Simple for 2–3 apps | n(n−1)/2 links: "spaghetti" |
| **Hub-and-spoke** | Central **message broker** translates and routes | Fewer links (n) | Hub is a bottleneck / single point of failure |
| **Bus (ESB / SOA)** | Apps plug into a shared **enterprise service bus** using standard services/APIs | Scalable, flexible, reusable | More complex to set up |

**Levels of integration:** data level · application interface (API) level · business-process level · user-interface (portal) level.

---

<a id="t-future"></a>
## 11.8 ERP and e-commerce, ERP and the Internet, future of ERP 🟠

### ERP + e-commerce integration

<!-- fig 11_erp_ecom | Fig 11.10: ERP integrated with an e-commerce site -->
![Fig 11.10: ERP integrated with an e-commerce site](assets/11_erp_ecom.png)

*Fig 11.10: ERP integrated with an e-commerce site*

<details><summary>Mermaid source (11_erp_ecom)</summary>

```mermaid
flowchart LR
  C["Customer"] --> W["Web shop / app<br/>(front end)"]
  W -- "order" --> I{{"Integration layer<br/>API / EAI / EDI"}}
  I --> ERP[("ERP back end<br/>SD, MM, FI, PP")]
  ERP -- "live stock, price" --> I
  I -- "availability, order status" --> W
  ERP --> WH["Warehouse and<br/>logistics"]
  ERP --> SUP["Suppliers<br/>(EDI / portal)"]
  WH -- "tracking" --> C
```

</details>
<!-- /fig -->

**Why integrate (benefits):**
- **Real-time stock and price** shown on the website (no selling items that are out of stock).
- Web orders go **straight into ERP**: no re-typing; faster fulfilment.
- **Order tracking** for customers from ERP delivery data.
- Automatic invoicing and accounting (FI).
- Customer data feeds **CRM** and marketing.
- **B2B portals** let dealers order directly from ERP (extranet).

Example: **SAP Commerce Cloud** (formerly Hybris) running a brand's web shop on top of **SAP S/4HANA**.

### ERP and the Internet
- **Web-enabled ERP:** users work through a browser, from anywhere.
- **ERP II / extended ERP:** ERP extended to suppliers and customers via portals, SCM and CRM.
- **Cloud ERP (SaaS):** rent ERP online (e.g. SAP S/4HANA Cloud, Oracle Fusion Cloud ERP, NetSuite): lower upfront cost, automatic upgrades.
- **E-procurement** and **e-marketplaces** linked to MM.
- **Mobile ERP:** approvals and reports on phones.

### Future directions in ERP
| Trend | Meaning |
|---|---|
| **Cloud / SaaS** | Subscription ERP, faster deployment |
| **AI & machine learning** | Forecasting, anomaly detection, AI assistants/copilots inside ERP |
| **IoT & Industry 4.0** | Machine sensors feed maintenance (PM) and production (PP) |
| **In-memory computing & real-time analytics** | Instant reports on live data (SAP HANA) |
| **Mobile & better UX** | Simple role-based apps (e.g. SAP Fiori) |
| **Two-tier ERP** | Big ERP at head office, lighter ERP at subsidiaries |
| **Industry-specific ERP** | Ready templates for retail, pharma, auto |
| **Blockchain, low-code** | Trusted supply-chain records; easy custom apps |

**Mnemonic: "CAIM-TIB"** → Cloud, AI, IoT, Mobile, Two-tier, Industry-specific, Blockchain.

---

## Unit 11: likely 15-mark questions + skeletons

| Possible question | Headings | Draw |
|---|---|---|
| What is ERP? Features; explain modules | Definition → evolution → features table → 7 modules with 2–3 functions each | **Fig 11.2** wheel |
| What is BPR? Steps; BPR vs TQM; role of IT | Hammer definition → Ford example → 5 steps → principles → comparison table | Fig 11.6 |
| ERP market: compare SAP, Oracle, PeopleSoft, BAAN, JDE | Market place → vendor table → present trends | Fig 11.8 |
| EAI; ERP & e-commerce; future of ERP | EAI definition + 3 topologies → integration benefits → future trends | **Fig 11.7**, Fig 11.10 |
| Data warehouse & knowledge engineering | Inmon definition → architecture → OLTP vs OLAP → knowledge engineering steps | **Fig 11.5** |

---

## Likely MCQs (Unit 11)

1. SAP was founded in: (a) 1965 (b) 1972 (c) 1987 (d) 1992
2. PeopleSoft was best known for: (a) HR software (b) databases (c) firewalls (d) CAD
3. PeopleSoft was acquired by: (a) SAP (b) Oracle (c) Microsoft (d) Infor
4. BAAN originated in: (a) USA (b) Germany (c) Netherlands (d) India
5. "Fundamental rethinking and radical redesign" defines: (a) TQM (b) BPR (c) MRP (d) EDI
6. Preventive maintenance belongs to the module: (a) QM (b) PM (c) SD (d) FI
7. Vendor evaluation and purchasing belong to: (a) MM (b) HR (c) PP (d) CO
8. A data warehouse is NOT: (a) subject-oriented (b) integrated (c) volatile (d) time-variant
9. The integration style using a central message broker is: (a) point-to-point (b) hub-and-spoke (c) peer-to-peer (d) bus
10. The term "ERP" was coined by: (a) IBM (b) Gartner (c) SAP (d) Oracle

<details><summary>Answers</summary>

1-b, 2-a, 3-b, 4-c, 5-b, 6-b, 7-a, 8-c, 9-b, 10-b
</details>

## PYQs from this unit

No question from Unit 11 in the 2024-25 paper. Practise the five 15-mark questions in the table above.

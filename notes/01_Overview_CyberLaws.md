# Unit 1 · Overview of E-Commerce, Threats, Rules & Cyber Laws

[⬅ README](README.md) · [PYQ analysis](00_PYQ_Analysis.md) · [Next: Unit 2 ➡](02_Technologies_Networking_WAP.md)

**Syllabus (3 L):** Overview, definitions, advantages & disadvantages of e-commerce, threats of e-commerce, managerial perspective, rules & regulations for controlling e-commerce, cyber laws.

**PYQ hits: 6 questions, 23 marks (2024-25): A-I, A-II, A-X, B-2, C-8 (a, b, c).** This is the **second most valuable unit** in the paper.

| Topic | Tier | PYQ hits |
|---|---|---|
| [1.1 Definition of e-commerce](#t-definition) | 🔴 | A-II, C-8a (2024-25) |
| [1.2 Traditional vs e-commerce, framework](#t-framework) | 🟠 | supports C-8a |
| [1.3 Advantages & disadvantages](#t-advantages) | 🔴 | A-X, C-8b (2024-25) |
| [1.4 Threats of e-commerce](#t-threats) | 🟠 | links to C-7b |
| [1.5 Managerial perspective](#t-managerial) | 🟢 | not asked |
| [1.6 Rules & regulations for controlling e-commerce](#t-rules) | 🔴 | C-8c (2024-25) |
| [1.7 Cyber law: IT Act 2000/2008, DPDP 2023](#t-cyberlaw) | 🔴 | A-I (2024-25) |
| [1.8 Cyber crime & prevention](#t-cybercrime) | 🔴 | B-2 (2024-25) |

<!-- fig 01_mindmap | Fig 1.1: Unit 1 mind map -->
![Fig 1.1: Unit 1 mind map](assets/01_mindmap.png)

*Fig 1.1: Unit 1 mind map*

<details><summary>Mermaid source (01_mindmap)</summary>

```mermaid
mindmap
  root((Unit 1 E-Commerce Overview))
    Definition
      Kalakota 4 views
      E-commerce vs e-business
    Pros and cons
      Customer
      Business
      Society
    Threats
      Client side
      Channel
      Server side
    Managerial view
      Strategy
      ROI
      Change
    Rules and regulations
      IT Act
      Consumer E-Com Rules 2020
      FDI GST RBI
      DPDP Act 2023
    Cyber crime
      Types
      Prevention
```

</details>
<!-- /fig -->

---

<a id="t-definition"></a>
## 1.1 Definition of e-commerce 🔴

> **Exam definition:** *E-commerce (electronic commerce) is the buying and selling of goods, services and information, and the transfer of money, over computer networks, mainly the Internet.*

**Kid version:** a shop that lives inside your phone. You look, order and pay using the Internet, and the parcel comes home.

**What "E-commerce represents" (A-II answer):** it represents **doing business electronically**: buying, selling, paying, marketing and serving customers through the Internet instead of a physical shop.

### Kalakota & Whinston's four views (use for the 5-mark "Define e-commerce")

| View | E-commerce is... |
|---|---|
| **Communications** | delivery of information, products/services or payments over telephone lines, computer networks or other electronic means |
| **Business process** | use of technology to **automate business transactions and workflows** |
| **Service** | a tool to **cut service costs** while improving the quality and speed of delivery |
| **Online** | the ability to **buy and sell products and information on the Internet** and other online services |

**Memory trick: "C-B-S-O" = "Can Buy Stuff Online"** (Communications, Business process, Service, Online).

### E-commerce vs e-business

| E-commerce | E-business |
|---|---|
| Buying and selling online | **All** business work done electronically |
| Outward-facing (customers, payment) | Inward + outward (HR, SCM, ERP, CRM too) |
| Example: Flipkart checkout | Example: Flipkart's warehouses, payroll, supplier portal |

**Rule:** every e-commerce is e-business, but not every e-business is e-commerce. (IBM made the term "e-business" popular in 1997.)

### Features (good filler for 5 marks)

- **Ubiquity:** available anywhere, anytime (24×7)
- **Global reach:** crosses country borders
- **Universal standards:** one Internet standard (TCP/IP, HTTP) everywhere
- **Richness & interactivity:** video, chat, reviews, two-way talk
- **Information density:** lots of cheap, accurate information (price comparison)
- **Personalisation:** "Recommended for you"

**Real example:** IRCTC sells train tickets online; Amazon sells goods; Netflix sells digital content; UPI moves the money.

> 📝 **Exam tip:** Examiners word it as *"Define e-commerce"*, *"What does e-commerce represent?"* or *"What is e-commerce? Explain its features."* Keywords that earn marks: **buying & selling**, **electronic networks / Internet**, **goods, services, information**, **transfer of funds**, **business process automation**.

### ✍️ 5-mark answer skeleton (≈180 words): "Define e-commerce"

1. Definition (the quoted line above).
2. Kalakota's four perspectives table (communications, business process, service, online).
3. 3 or 4 features (24×7, global, interactive, personalised).
4. Types in one line: B2B, B2C, C2C, C2B, G2C ([Unit 3](03_Business_Models.md)).
5. One example (Amazon / IRCTC).

### 🧠 Quick check
1. Give the "service" view of e-commerce.
2. Is payroll processing e-commerce or e-business?

<details><summary>Answers</summary>

1. A tool to cut service costs while improving quality and speed of service. 2. E-business (internal process).
</details>

---

<a id="t-framework"></a>
## 1.2 Traditional commerce vs e-commerce, and the framework 🟠

<!-- fig 01_trad_vs_ecom | Fig 1.3: Traditional commerce vs e-commerce flow -->
![Fig 1.3: Traditional commerce vs e-commerce flow](assets/01_trad_vs_ecom.png)

*Fig 1.3: Traditional commerce vs e-commerce flow*

<details><summary>Mermaid source (01_trad_vs_ecom)</summary>

```mermaid
flowchart LR
  subgraph T[Traditional commerce]
    direction TB
    t1[Customer travels to shop] --> t2[Sees goods physically]
    t2 --> t3[Pays cash or card at counter]
    t3 --> t4[Carries goods home]
  end
  subgraph E[E-commerce]
    direction TB
    e1[Customer opens app or website] --> e2[Searches catalogue and reviews]
    e2 --> e3[Pays online via UPI card or wallet]
    e3 --> e4[Order goes to warehouse]
    e4 --> e5[Courier delivers to home]
  end
  T -. moves online .-> E
```

</details>
<!-- /fig -->

| Point | Traditional commerce | E-commerce |
|---|---|---|
| Place | Physical shop | Website / app |
| Time | Fixed hours | 24×7 |
| Reach | Local | Global |
| Cost | Rent, staff, stock in shop | Lower overheads |
| Customer contact | Face to face | Screen, chat, e-mail |
| Payment | Cash, cheque, card swipe | UPI, card, net banking, wallet |
| Touch & feel | Yes | No (needs reviews, return policy) |
| Example | Local kirana store | BigBasket, Blinkit |

### Kalakota & Whinston generic framework

![Fig 1.2: Generic framework of e-commerce](assets/01_ecom_framework.png)

*Fig 1.2: Generic framework of e-commerce (Kalakota & Whinston). **Draw this** for any 15-mark "overview / framework" question.*

**How to explain it in 4 lines:**
- The **roof** = e-commerce applications (online shopping, banking, supply chain).
- The **floors** = 4 infrastructure layers, from the network at the bottom up to common business services (payment, security) at the top.
- The **two pillars** = **public policy** (law, privacy, tax) and **technical standards** (protocols, document formats).
- If any pillar or floor is weak, the roof falls: no law means no trust, no network means no shop.

---

<a id="t-advantages"></a>
## 1.3 Advantages and disadvantages (limitations) of e-commerce 🔴

**PYQ hits: A-X "disadvantages" (1 mark), C-8b "advantages and limitations" (5 marks).**

### Advantages (organised by who benefits: earns extra marks)

| To business (organisation) | To customers | To society |
|---|---|---|
| **Global market** at low cost | Shop **24×7** from anywhere | Less travel → less pollution, traffic |
| **Lower costs**: no rent, less paper, less staff | **More choice**, easy price comparison | Rural people get city products and services (e-governance) |
| Lower inventory (just-in-time, drop-shipping) | **Lower prices**, discounts | Jobs in delivery, IT, logistics |
| Faster order processing; fewer errors | Home delivery; reviews help decide | Digital payments reduce black money |
| Better customer data → personalised marketing | Quick delivery of digital goods | Public services delivered online |
| Small firms can compete with big ones | Easy feedback and returns | |

### Disadvantages / limitations

| Technical limitations | Non-technical limitations |
|---|---|
| **Security & privacy** risks (hacking, card fraud) | **No touch and feel** of products |
| Network / bandwidth problems in rural areas | **Trust issues**: fake sellers, fake reviews |
| Software & hardware cost; integration with old systems | Delivery delays and costly **returns** |
| System crashes, server downtime | **Legal issues**: tax, jurisdiction across countries |
| Fast-changing technology | Digital divide: poor and elderly users left out |
| | Less human interaction; cultural and language barriers |

**Mnemonic for disadvantages: "STRIDE-L"**
**S**ecurity, **T**ouch-feel missing, **R**eturns & delivery, **I**nternet/infrastructure gaps, **D**igital divide, **E**xpensive setup, **L**egal issues.

**A-X one-liner (1 mark):** *Disadvantages of e-commerce are security and privacy risk, no touch-and-feel of products, and dependence on Internet connectivity and delivery.*

> 📝 **Exam tip:** Split advantages into **organisation / consumer / society** (Turban's style). Split limitations into **technical / non-technical**. This structure alone shows the examiner you know the topic.

### ✍️ 5-mark answer skeleton (C-8b)

- 1 line definition → table of 4 advantages (business + customer) → table of 4 limitations (technical + non-technical) → 1 example (Flipkart's return policy fixes "no touch and feel").

### 🧠 Quick check
1. Name one technical and one non-technical limitation.
2. How does e-commerce help society?

<details><summary>Answers</summary>

1. Technical: security risk / bandwidth; non-technical: no touch-and-feel / trust. 2. Less travel and pollution, rural access to services, jobs, digital payments.
</details>

---

<a id="t-threats"></a>
## 1.4 Threats of e-commerce 🟠

> **Definition:** *A threat is any possible danger that can harm the data, money, systems or trust in an e-commerce transaction.*

Think of the transaction as a **journey with three stops**: the customer's device → the network → the merchant's server. Threats can attack any stop.

<!-- fig 01_threats | Fig 1.4: Where e-commerce threats strike -->
![Fig 1.4: Where e-commerce threats strike](assets/01_threats.png)

*Fig 1.4: Where e-commerce threats strike*

<details><summary>Mermaid source (01_threats)</summary>

```mermaid
flowchart LR
  C["Client side<br/>(customer device)<br/>malware, keylogger,<br/>phishing, weak password"] -->|data travels| N["Channel<br/>(Internet)<br/>sniffing, man-in-the-middle,<br/>spoofing, tampering"]
  N --> S["Server side<br/>(merchant)<br/>hacking, SQL injection,<br/>DoS / DDoS, data breach"]
  S --> P["Payment & business<br/>card fraud, identity theft,<br/>fake sellers, refund fraud"]
```

</details>
<!-- /fig -->

| Threat | What it means (kid version) | Protection |
|---|---|---|
| **Phishing** | Fake e-mail/SMS that looks like your bank, steals password | Awareness, check URL, MFA |
| **Malware / virus / ransomware** | Bad software that spies, damages or locks files for ransom | Antivirus, updates, backups |
| **Hacking** | Breaking into a server without permission | Firewall, patching, IDS |
| **DoS / DDoS** | Flooding a site with fake traffic so it crashes | CDN, traffic filtering |
| **Sniffing / eavesdropping** | Reading data travelling on the network | Encryption (HTTPS/TLS) |
| **Spoofing** | Pretending to be someone else (fake site/e-mail) | Digital certificates |
| **Credit card fraud / identity theft** | Using someone's card or identity | OTP/3-D Secure, tokenisation |
| **SQL injection** | Typing evil code into a website's form to steal its database | Input validation |
| **Cybersquatting** | Registering a famous brand's domain name to sell it back | Trademark law, domain dispute (UDRP) |

**Real example:** fake "Amazon refund" calls and fake KYC SMS for bank accounts are common phishing attacks in India.

> 🔗 These threats are the base for **"risks in electronic payment"** (C-7b) in [Unit 7](07_E-Payment.md#t-threats) and for security in [Unit 10](10_Risk_Security.md).

---

<a id="t-managerial"></a>
## 1.5 Managerial perspective 🟢

> **Definition:** *The managerial perspective looks at e-commerce from a manager's point of view: how to plan, fund, organise and control an online business so it earns profit.* (This is the angle of Turban's textbook *Electronic Commerce: A Managerial Perspective*.)

What a manager must decide or watch:

| Issue | Question a manager asks |
|---|---|
| **Strategy** | Go fully online, or click-and-mortar (shop + website)? |
| **Cost & ROI** | Will the investment pay back? |
| **Channel conflict** | Will online sales hurt my dealers and shops? |
| **Organisation & people** | Do we need new skills, new departments? |
| **Security & trust** | How do we protect customer data? |
| **Legal & ethical** | Are we following the IT Act, consumer rules, tax? |
| **Partners** | Which payment gateway, courier, cloud host? |
| **Customer service** | Returns, refunds, call center ([Unit 5](05_Four_Cs.md)) |

---

<a id="t-rules"></a>
## 1.6 Rules & regulations for controlling e-commerce 🔴

**PYQ hit: C-8c (5 marks).**

> **One-liner:** *E-commerce is controlled by laws on electronic records and cyber crime (IT Act 2000), consumer protection, data protection, payments, tax, foreign investment and intellectual property.*

**Why rules are needed:** buyer and seller never meet, money moves digitally, and the seller may be in another state or country. Rules create **trust** and give a way to **punish fraud**.

| # | Law / rule (India) | What it controls in e-commerce |
|---|---|---|
| 1 | **Information Technology Act 2000** (amended 2008) | Legal recognition of electronic records (Sec 4), electronic signatures (Sec 5), e-contracts (Sec 10A); cyber crimes and penalties; certifying authorities |
| 2 | **Consumer Protection Act 2019** + **Consumer Protection (E-Commerce) Rules 2020** | Platforms must show seller details, price breakup, return/refund policy, **country of origin**; appoint a **grievance officer** (acknowledge complaint in 48 hours, resolve within 1 month); no fake reviews or unfair trade practices |
| 3 | **Digital Personal Data Protection Act 2023** | Collecting and using customers' personal data only with **consent**; penalties up to ₹250 crore per breach |
| 4 | **FDI policy** (Press Note 2, 2018) | 100% FDI allowed in the **marketplace** model; **not** allowed in the **inventory** model |
| 5 | **GST law** | E-commerce operators must register and collect **TCS** (tax collected at source, Sec 52 CGST Act) |
| 6 | **RBI rules + Payment and Settlement Systems Act 2007** | Payment gateways/aggregators, card **tokenisation**, extra factor of authentication (OTP) for online card payments |
| 7 | **Intellectual property laws** (Copyright Act 1957, Trade Marks Act 1999) | Fake/pirated products, domain-name disputes |
| 8 | **IT (Intermediary Guidelines & Digital Media Ethics Code) Rules 2021** | Duties of platforms: grievance officer, take down unlawful content |
| 9 | **Indian Contract Act 1872** + Bharatiya Sakshya Adhiniyam 2023 (evidence) | Online contracts are valid; electronic records are evidence in court |
| 10 | **International**: UNCITRAL Model Law (1996), EU GDPR | Cross-border trade and data rules |

**Mnemonic: "I-C-D-F-G-R-I-P"** → **I**T Act, **C**onsumer rules, **D**PDP, **F**DI, **G**ST, **R**BI, **I**ntermediary rules, **P**roperty (IP) laws. Say "**I See Data From Good Rules In Practice**".

**Self-regulation also helps:** privacy policy, terms of use, SSL certificate, trust seals, return policy, seller rating.

> 📝 **Exam tip:** Most students write only "IT Act". Writing **5–6 different laws with one line each** turns 2 marks into 5. Always add the **consumer protection e-commerce rules 2020**; they are written *for* e-commerce.

### ✍️ 5-mark skeleton (C-8c)
Need for rules (2 lines) → table of 5–6 laws (IT Act, Consumer E-Com Rules 2020, DPDP 2023, FDI, GST TCS, RBI) → self-regulation (1 line) → conclusion: "laws build trust".

---

<a id="t-cyberlaw"></a>
## 1.7 Cyber law: IT Act 2000, 2008 amendment, DPDP Act 2023 🔴

> **Definition:** *Cyber law is the part of law that deals with the Internet, computers and electronic data: e-commerce, e-contracts, digital signatures, cyber crime, privacy and intellectual property online.*

**Importance of cyber law (A-I, 1 mark):** *It gives **legal recognition** to electronic transactions and digital signatures, and **punishes cyber crimes**, so people can trust e-commerce.*

More importance points (for 5 marks): protects consumers' data and money · makes e-contracts valid in court · controls hacking, fraud, identity theft · protects intellectual property online · sets rules for intermediaries and certifying authorities · supports e-governance.

![Fig 1.5: Cyber-law timeline for e-commerce in India](assets/01_cyberlaw_timeline.png)

*Fig 1.5: Cyber-law timeline for e-commerce in India*

### IT Act 2000: the basics

- India's **first cyber law**; came into force on **17 October 2000**.
- Based on the **UNCITRAL Model Law on Electronic Commerce (1996)**.
- **Objectives:** legal recognition of electronic records and transactions; digital signatures; e-filing with government; punish cyber crimes; set up the **Controller of Certifying Authorities (CCA)** and certifying authorities; amend IPC, Evidence Act, RBI Act for electronic records.
- **IT (Amendment) Act 2008** (in force 27 Oct 2009): added "**electronic signature**" (technology neutral), data-protection duty (Sec 43A), new crimes (66A–66F, 67A–67B), **CERT-In** as the national nodal agency (Sec 70B), and intermediary safe harbour (Sec 79).

### Key sections (learn this table)

| Section | Offence / provision | Punishment (max) |
|---|---|---|
| **43** | Unauthorised access, downloading, virus, damage, disruption, denial of access (civil wrong) | **Compensation** to the victim |
| **43A** | Company fails to protect sensitive personal data (negligence) | Compensation *(to be replaced by the DPDP Act 2023 once fully in force)* |
| **65** | Tampering with computer **source code** | 3 years or ₹2 lakh fine or both |
| **66** | Computer-related offences: doing any act of Sec 43 **dishonestly or fraudulently** (hacking) | 3 years or ₹5 lakh or both |
| **66A** | Sending "offensive" messages | **Struck down** by the Supreme Court in *Shreya Singhal v. Union of India* (**24 March 2015**) as violating free speech |
| **66B** | Receiving a stolen computer or device | 3 years or ₹1 lakh or both |
| **66C** | **Identity theft**: using someone's password, e-signature or other unique ID | 3 years + up to ₹1 lakh fine |
| **66D** | **Cheating by personation** using a computer (e.g. phishing, fake profile) | 3 years + up to ₹1 lakh fine |
| **66E** | Violation of privacy (capturing/publishing private images) | 3 years or ₹2 lakh or both |
| **66F** | **Cyber terrorism** | Imprisonment up to **life** |
| **67** | Publishing **obscene** material electronically | 1st time: 3 years + ₹5 lakh; repeat: 5 years + ₹10 lakh |
| **67A / 67B** | Sexually explicit material / child sexual abuse material | Up to 5 years (7 years for repeat) |
| **69 / 69A** | Government power to intercept/decrypt / block websites | – |
| **72** | **Breach of confidentiality and privacy** by a person who got data under powers of the Act | 2 years or ₹1 lakh or both |
| **72A** | Disclosing personal data in breach of a lawful contract | 3 years or ₹5 lakh or both |
| **79** | Intermediaries (e.g. marketplaces) not liable for third-party content if they follow due diligence | – |

**Mnemonic for the big six numbers: "43-65-66-67-72 = Damage, Code, Crime, Content, Confidentiality"**
- 43 = **D**amage to computers (civil)
- 65 = **C**ode tampering
- 66 family = **C**rimes (C = Card/identity theft → 66C, D = Deceiving → 66D, F = Fear → terrorism)
- 67 = **C**ontent (obscene)
- 72 = **C**onfidentiality breach

### Digital Personal Data Protection (DPDP) Act 2023: short note

- Passed in **August 2023**; India's first full **data-protection law**. Its Rules were notified in **November 2025** and are being brought in step by step.
- **Data Principal** = the person whose data it is (you). **Data Fiduciary** = the company that decides how data is used (e.g. Flipkart).
- Data can be processed only for a lawful purpose with **free, specific, informed consent** (or certain "legitimate uses").
- Rights of the user: access, **correction and erasure**, grievance redressal, nominate someone.
- Duties of the company: security safeguards, report breaches, delete data when no longer needed, extra care for **children's data** (parental consent).
- Regulator: **Data Protection Board of India**. Penalty: up to **₹250 crore** per instance.

> 📝 **Exam tip:** For "importance of cyber law" or "rules & regulations", quote **2–3 section numbers with their offence**. Never write that 66A is in force: say it was struck down in 2015.

### 🧠 Quick check
1. Which section covers identity theft?
2. Which case struck down Sec 66A?
3. Who is the "data fiduciary" when you shop on Amazon?

<details><summary>Answers</summary>

1. Sec 66C. 2. Shreya Singhal v. Union of India (2015). 3. Amazon (it decides why and how your data is processed).
</details>

---

<a id="t-cybercrime"></a>
## 1.8 Cyber crime and its prevention 🔴

**PYQ hit: B-2 "What is a cyber crime? What are the different measures to prevent cyber crime?" (5 marks)**

> **Definition:** *Cyber crime is any illegal activity in which a computer, network or digital device is used as a **tool**, is the **target**, or both.*

**Kid version:** stealing, cheating or bullying, but done through a computer or phone.

### Types (classify them: examiners like it)

<!-- fig 01_cybercrime_types | Fig 1.6: Types of cyber crime -->
![Fig 1.6: Types of cyber crime](assets/01_cybercrime_types.png)

*Fig 1.6: Types of cyber crime*

<details><summary>Mermaid source (01_cybercrime_types)</summary>

```mermaid
flowchart TB
  CC((Cyber crime))
  CC --> A[Against individuals]
  CC --> B[Against property / money]
  CC --> O[Against organisations]
  CC --> S[Against society / nation]
  A --> A1[Cyber stalking, bullying]
  A --> A2[Identity theft 66C]
  A --> A3[Phishing, e-mail spoofing]
  B --> B1[Credit card fraud]
  B --> B2[Software piracy, IP theft]
  B --> B3[Online banking fraud]
  O --> O1[Hacking 66, data breach]
  O --> O2[DoS / DDoS, ransomware]
  O --> O3[Salami attack, data diddling]
  S --> S1[Cyber terrorism 66F]
  S --> S2[Obscene content 67]
  S --> S3[Fake news, online gambling]
```

</details>
<!-- /fig -->

### Measures to prevent cyber crime

| Level | Measures |
|---|---|
| **Individual** | Strong unique passwords + **multi-factor authentication (OTP)**; never share OTP/PIN; check the URL and **HTTPS padlock**; don't click unknown links; update phone and PC; install antivirus; back up data |
| **Organisation** | **Firewall**, intrusion detection, encryption of stored data, regular patches, access control (least privilege), employee training, security audits, incident-response plan, backups |
| **Government / legal** | IT Act penalties, **CERT-In** alerts, cyber police cells, **National Cyber Crime Reporting Portal (cybercrime.gov.in)** and helpline **1930**, awareness campaigns |

**Mnemonic for prevention: "PAUSE-FB"**
**P**asswords strong + MFA, **A**ntivirus, **U**pdates, **S**uspicious links avoided, **E**ncryption, **F**irewall, **B**ackups.

### ✍️ 5-mark answer (model, ≈220 words): B-2

**Cyber crime** is any criminal act that uses a computer, smartphone or network as a tool, a target, or both, such as stealing money or data, cheating people or damaging systems.

**Common types:** hacking (IT Act Sec 66), identity theft (66C), phishing and cheating by personation (66D), credit card fraud, ransomware and other malware, denial-of-service attacks, cyber stalking, and cyber terrorism (66F).

**Measures to prevent cyber crime:**
1. **Strong passwords and two-factor authentication** (password + OTP).
2. **Antivirus and regular software updates**, which close security holes.
3. **Firewalls and intrusion-detection systems** on company networks.
4. **Encryption (HTTPS/SSL-TLS)** for data on the move and in storage.
5. **Awareness:** never share OTP/PIN; check URLs; ignore lottery or KYC messages.
6. **Regular backups**, so ransomware cannot hold data hostage.
7. **Legal action:** report to cybercrime.gov.in or call 1930; the IT Act 2000 punishes offenders.

*Diagram to draw:* the 4-branch "types of cyber crime" tree (Fig 1.6).

---

## Unit 1: 15-mark answer skeleton (matches C-8 of 2024-25)

| Part | Headings to write | Draw |
|---|---|---|
| (a) Define e-commerce [5] | Definition → Kalakota's 4 views → features → types | Fig 1.3 (traditional vs e-com) |
| (b) Advantages & limitations [5] | 3-column advantages table → technical / non-technical limitations | – |
| (c) Rules & regulations [5] | Need → IT Act (with sections) → Consumer E-Com Rules 2020 → DPDP 2023 → FDI/GST/RBI | Fig 1.5 timeline (optional) |

Full written answer: [PYQ 2024-25, Q8](PYQ_Solutions/PYQ_2024-25.md#q8).

---

## Comparison table: e-commerce vs e-business vs m-commerce

| Point | E-commerce | E-business | M-commerce |
|---|---|---|---|
| Scope | Buy/sell online | All business processes online | Buy/sell on mobile devices |
| Example | Amazon checkout | Amazon's warehouses + HR + supply chain | Paying via PhonePe/Paytm app |
| Device | Any | Any | Mobile/handheld ([Unit 2](02_Technologies_Networking_WAP.md#t-handheld)) |

---

## Likely MCQs (Unit 1)

1. The IT Act 2000 came into force on: (a) 1 Jan 2000 (b) 17 Oct 2000 (c) 27 Oct 2009 (d) 15 Aug 2000
2. Section 66A of the IT Act was struck down in: (a) 2008 (b) 2012 (c) 2015 (d) 2019
3. Identity theft is punishable under: (a) 65 (b) 66C (c) 67 (d) 72
4. The IT Act 2000 is based on: (a) GDPR (b) UNCITRAL Model Law (c) OECD guidelines (d) WTO TRIPS
5. Which is a non-technical limitation of e-commerce? (a) bandwidth (b) software cost (c) lack of touch-and-feel (d) server crash
6. The regulator under the DPDP Act 2023 is: (a) CERT-In (b) TRAI (c) Data Protection Board of India (d) CCA
7. "Tampering with computer source documents" is Section: (a) 43 (b) 65 (c) 66D (d) 72
8. Registering a famous brand's domain name to sell it back is: (a) phishing (b) spoofing (c) cybersquatting (d) sniffing

<details><summary>Answers</summary>

1-b, 2-c, 3-b, 4-b, 5-c, 6-c, 7-b, 8-c
</details>

## PYQs from this unit

| Question | Marks | Solution |
|---|---|---|
| Write one importance of cyber law (A-I) | 1 | [Solved](PYQ_Solutions/PYQ_2024-25.md#q1) |
| What does E-Commerce represent? (A-II) | 1 | [Solved](PYQ_Solutions/PYQ_2024-25.md#q1) |
| What are the disadvantages of E-Commerce? (A-X) | 1 | [Solved](PYQ_Solutions/PYQ_2024-25.md#q1) |
| What is cyber crime? Measures to prevent it (B-2) | 5 | [Solved](PYQ_Solutions/PYQ_2024-25.md#q2) |
| Define e-commerce; advantages & limitations; rules & regulations (C-8) | 15 | [Solved](PYQ_Solutions/PYQ_2024-25.md#q8) |

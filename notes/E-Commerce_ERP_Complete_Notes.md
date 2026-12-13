# E-Commerce & ERP: Complete Notes (single file)

All notes merged in one document, in this order: index, PYQ analysis, Units 1–11, last-minute revision, solved 2024-25 paper. The separate topic files are unchanged.

## Contents

- [E-Commerce & ERP: Exam Notes (MAKAUT B.Tech AIML, Sem 7)](#readme-start)
- [00 · PYQ Analysis: the 80/20 engine](#u00-start)
- [Unit 1 · Overview of E-Commerce, Threats, Rules & Cyber Laws](#u01-start)
- [Unit 2 · Technologies: Networking, Internet/Intranet/Extranet, WAP, Mobile Commerce, Infrastructure](#u02-start)
- [Unit 3 · Business Models of E-Commerce](#u03-start)
- [Unit 4 · E-Strategy](#u04-start)
- [Unit 5 · The Four C's: Convergence, Collaborative Computing, Content Management, Call Center](#u05-start)
- [Unit 6 · Supply Chain Management (SCM)](#u06-start)
- [Unit 7 · E-Payment Mechanisms](#u07-start)
- [Unit 8 · E-Marketing, Home Shopping, Tele-marketing](#u08-start)
- [Unit 9 · Electronic Data Interchange (EDI)](#u09-start)
- [Unit 10 · Risk of E-Commerce: Security, Firewall, Cryptography, Keys, Passwords, Digital Certificates & Signatures](#u10-start)
- [Unit 11 · Enterprise Resource Planning (ERP)](#u11-start)
- [99 · Last-Minute Revision (1 block per unit)](#u99-start)
- [PYQ 2024-25 · E-Commerce & ERP: fully solved](#pyq-start)


---

<a id="readme-start"></a>

<a id="readme-e-commerce--erp-exam-notes-makaut-btech-aiml-sem-7"></a>
# E-Commerce & ERP: Exam Notes (MAKAUT B.Tech AIML, Sem 7)

**Paper:** PEC-AIML 702A · 70 marks · 3 hours · Group A 10×1, Group B 3×5, Group C 3×15
**Built from:** the official syllabus (`sem720.pdf`) and the **2024-25 question paper** (the only E-Commerce & ERP paper on file).

📱 **How to read:** open this folder in VS Code and press **Ctrl + Shift + V** for preview (images show). On GitHub or any Markdown viewer, the PNGs display directly; each Mermaid diagram's source is in a collapsible "Mermaid source" box.

![Fig 0.2: marks vs hours](assets/00_unit_marks_vs_hours.png)

---

<a id="readme-start-here"></a>
## Start here

1. 📊 [**00 · PYQ Analysis**](#u00-start): every question mapped, frequency table, tiers, 1-day / 3-day / 1-week plans.
2. ✅ [**PYQ 2024-25, fully solved**](#pyq-start): all 31 answer parts, with diagrams.
3. ⚡ [**99 · Last-minute revision**](#u99-start): one block per unit + Group A rapid-fire.

<a id="readme-units-in-syllabus-order"></a>
## Units (in syllabus order)

| # | File | Tier | Marks in 2024-25 | Must-draw figures |
|---|---|---|---|---|
| 1 | [Overview, threats, rules & cyber laws](#u01-start) | 🔴 | 23 | Fig 1.2 framework, 1.6 cyber-crime types |
| 2 | [Technologies, Internet/intranet/extranet, WAP, infrastructure](#u02-start) | 🔴 | 16 | Fig 2.3 WAP architecture, 2.4 WAP stack, 2.8 infrastructure |
| 3 | [Business models (B2B, B2C, C2B, C2C, e-gov)](#u03-start) | 🟠 | 2 | Fig 3.2 party models |
| 4 | [E-strategy](#u04-start) | 🟠 | 1 | Fig 4.2 strategy cycle |
| 5 | [Four C's (convergence, collaboration, content, call center)](#u05-start) | 🔴 (call center) | 6 | Fig 5.6 call center |
| 6 | [Supply chain management](#u06-start) | 🔴 | 6 | Fig 6.2 SC flows, 6.6 SCE framework |
| 7 | [E-payment (cards, SET, e-cheque, e-cash, EFT, risks)](#u07-start) | 🔴🔴 | **26** | Fig 7.5 dual signature, 7.7 e-cash flow |
| 8 | [E-marketing, home shopping, tele-marketing](#u08-start) | 🟠 | 2 | Fig 8.2 channels |
| 9 | [EDI (model, layers, agreement, EDIFACT/X12, DES, RSA)](#u09-start) | 🔴 | 15 | Fig 9.2, 9.4 layers, 9.9 RSA |
| 10 | [Risk & security (firewall, crypto, keys, signatures, certificates)](#u10-start) | 🔴 | 15 | Fig 10.9 firewall types, 10.10 DMZ, 10.6 digital signature |
| 11 | [ERP (features, BPR, DW, modules, vendors, EAI, future)](#u11-start) | 🟠 (10 lecture hours) | 0 | Fig 11.2 ERP wheel, 11.7 EAI |

<a id="readme-tier-map"></a>
## Tier map

- 🔴 **Tier 1, the "20%" that carried ~85% of marks:** e-payment (e-cash, SET, EFT, risks) · e-commerce definition & pros/cons · cyber law & regulation · firewall · EDI · WAP/handheld/infrastructure · call center · SCM challenges.
- 🟠 **Tier 2:** business models, e-strategy, e-marketing, **ERP**, **cryptography / digital signature / certificates**.
- 🟢 **Tier 3:** Internet/intranet/extranet, mobile computing, wireless web, e-governance, convergence, collaborative computing, content management, e-logistics, SC portal, SCP/SCE, EDIFACT vs X12, key management, passwords.

<a id="readme-study-plans-details-in-00--pyq-analysis00_pyq_analysismd6-study-plans"></a>
## Study plans (details in [00 · PYQ Analysis](#u00-6-study-plans))

| Time | Plan |
|---|---|
| **1 day** | Units 7 → 10 → 9 → 1 → 2, then call center + SCM, then the revision sheet |
| **3 days** | Day 1: Units 7, 10, 9 · Day 2: Units 1, 2, 5, 6, 3 · Day 3: Unit 11 core + Units 4, 8 + 3-hour mock |
| **1 week** | Two units a day in pairs (1+3, 2+4, 7+8, 9+10, 5+6), Unit 11, then a mock exam |

<a id="readme-common-comparison-tables-where-to-find-them"></a>
## Common comparison tables (where to find them)

| Comparison | Location |
|---|---|
| Internet vs intranet vs extranet | [Unit 2](#u02-t-internet-intranet-extranet) |
| B2B vs B2C (and C2C, C2B) | [Unit 3](#u03-t-party) |
| E-cash vs e-cheque | [Unit 7](#u07-t-ecash) |
| UN/EDIFACT vs ANSI X12 | [Unit 9](#u09-t-protocols) |
| DES vs RSA | [Unit 9](#u09-t-rsa) |
| Symmetric vs asymmetric | [Unit 10](#u10-t-crypto) |
| Digital signature vs digital certificate | [Unit 10](#u10-t-dcert) |
| SCP vs SCE | [Unit 6](#u06-t-scp) |
| SAP vs Oracle vs PeopleSoft vs BAAN vs JD Edwards | [Unit 11](#u11-t-market) |
| BPR vs TQM | [Unit 11](#u11-t-bpr) |
| OLTP vs OLAP | [Unit 11](#u11-t-dw) |

<a id="readme-folder-layout"></a>
## Folder layout

```
notes/
  README.md  00_PYQ_Analysis.md  01_ ... 11_ unit files  99_Last_Minute_Revision.md
  PYQ_Solutions/PYQ_2024-25.md
  assets/              all images (PNG; matplotlib figures also as SVG)
  assets/mermaid_src/  Mermaid sources (.mmd)
  _build/              scripts that regenerate every image and check links
```

**Rebuild images:** `cd notes/_build && python figs_XX.py` (matplotlib) and `MMDC=<path to mmdc> python build.py` (Mermaid + broken-link check).


---

<a id="u00-start"></a>

<a id="u00-00--pyq-analysis-the-8020-engine"></a>
# 00 · PYQ Analysis: the 80/20 engine

**Subject:** E-Commerce & ERP · **Paper code:** PEC-AIML 702A (paper printed as *PECAIDS702A / PECAIML702A / PECICB701C*) · **Exam:** 70 marks, 3 hours

> ⚠️ **Honest limit first.** Your folder has **only one** E-Commerce & ERP paper (**2024-25**, inside `AIML 7th SEM.pdf`). So "asked 3+ times" cannot be measured yet. The tiers below use **marks in that paper + how heavy the topic is in the syllabus**. Add more years' papers to the folder and this table can be redone.

[⬅ Back to README](#readme-start) · [Full solutions of the 2024-25 paper](#pyq-start)

---

<a id="u00-1-the-paper-at-a-glance"></a>
## 1. The paper at a glance

| Group | What | Choice | Marks you write |
|---|---|---|---|
| A | 12 one-liners, 1 mark each | Answer **any 10** | 10 |
| B | 5 short questions, 5 marks each | Answer **any 3** | 15 |
| C | 5 long questions, 15 marks each (split into a/b/c) | Answer **any 3** | 45 |

**Group C = 45 of 70 marks.** You choose 3 out of 5, so you only need to be *strong* in about 4 long-answer areas (one spare).

---

<a id="u00-2-every-question-mapped-to-a-unit"></a>
## 2. Every question, mapped to a unit

Marks for Group C parts were read from the PDF's text coordinates (the marks column is misaligned in plain text).

<a id="u00-group-a-1-mark-each"></a>
### Group A (1 mark each)

| # | Exact wording | Unit | Topic |
|---|---|---|---|
| 1(I) | Write one importance of cyber law. | 1 | Cyber law |
| 1(II) | What does E-Commerce represent? | 1 | Definition |
| 1(III) | What is the Full form of C2B and C2C? | 3 | Business models |
| 1(IV) | Mention 1 strategy to improve your E-Commerce revenue. | 4 | E-strategy |
| 1(V) | What are the 4 C's in E-Commerce. | 5 | Four C's |
| 1(VI) | What is supply chain management. | 6 | SCM |
| 1(VII) | What is e-cheque? | 7 | E-payment |
| 1(VIII) | What is tele marketing. | 8 | E-marketing |
| 1(IX) | Give one example of Home-shopping. | 8 | E-marketing |
| 1(X) | What are the disadvantages of E-Commerce. | 1 | Pros & cons |
| 1(XI) | What is full form of WAP? | 2 | WAP |
| 1(XII) | State the key element of a business model used in E-Commerce. | 3 | Business models |

<a id="u00-group-b-5-marks-each"></a>
### Group B (5 marks each)

| # | Exact wording | Unit | Topic |
|---|---|---|---|
| 2 | What is a cyber crime? What are the different measures to prevent cyber crime? | 1 (+10) | Cyber crime |
| 3 | What are the challenges in supply chain management? | 6 | SCM |
| 4 | Discuss about secure Electronic transaction. | 7 (+10) | SET |
| 5 | Discuss about a call center with respect to tasks handled, mode of operation and equipment required. | 5 | Call center |
| 6 | Discuss about electronic funds transfer. | 7 | EFT |

<a id="u00-group-c-15-marks-each"></a>
### Group C (15 marks each)

| # | Part | Exact wording | Marks | Unit |
|---|---|---|---|---|
| 7 | a | What are the steps involved during transaction flow in e cash system. | 8 | 7 |
| 7 | b | Discuss about the risks involved in electronic payment system. | 7 | 7 |
| 8 | a | Define E-Commerce. | 5 | 1 |
| 8 | b | Describe some of the advantages and limitations of E-Commerce. | 5 | 1 |
| 8 | c | What are the rules and regulations for controlling E-Commerce. | 5 | 1 |
| 9 | a | Define WAP. Explain its importance in E-Commerce. | 2+3 | 2 |
| 9 | b | What are handheld devices | 5 | 2 |
| 9 | c | Discuss about infrastructure requirement for E-Commerce | 5 | 2 |
| 10 | a | Discuss about a firewall with respect to its benefits. | 5 | 10 |
| 10 | b | What are the functions of the firewall with respect to E-Commerce? | 5 | 10 |
| 10 | c | What are the different categories of a firewall? | 5 | 10 |
| 11 | a | What is EDI? | 5 | 9 |
| 11 | b | Discuss its layered structure. | 5 | 9 |
| 11 | c | Describe about EDI agreement. | 5 | 9 |

---

<a id="u00-3-frequency-table-topic--times-asked--marks"></a>
## 3. Frequency table (topic → times asked → marks)

![Fig 0.1: Marks per topic in the 2024-25 paper](assets/pyq_frequency.png)

*Fig 0.1: Marks per topic in the 2024-25 paper (red = Tier 1)*

| Topic | Times asked | Marks available | Where asked | Tier |
|---|---|---|---|---|
| E-payment: e-cash flow | 1 | 8 | C7a | 🔴 |
| E-payment: risks / threats | 1 | 7 | C7b | 🔴 |
| SET (Secure Electronic Transaction) | 1 | 5 | B4 | 🔴 |
| EFT (Electronic Funds Transfer) | 1 | 5 | B6 | 🔴 |
| E-cheque | 1 | 1 | A-VII | 🟠 |
| E-commerce definition + pros/cons | **4** | 12 | A-II, A-X, C8a, C8b | 🔴 |
| Cyber law, cyber crime, rules & regulations | **3** | 11 | A-I, B2, C8c | 🔴 |
| WAP | 2 | 6 | A-XI, C9a | 🔴 |
| Handheld devices | 1 | 5 | C9b | 🔴 |
| Infrastructure requirement for e-commerce | 1 | 5 | C9c | 🔴 |
| Firewall (benefits, functions, types) | 3 parts | 15 | C10 | 🔴 |
| EDI (meaning, layers, agreement) | 3 parts | 15 | C11 | 🔴 |
| Call center + Four C's | 2 | 6 | A-V, B5 | 🔴 |
| Supply chain management + challenges | 2 | 6 | A-VI, B3 | 🔴 |
| Business models (C2B/C2C, key elements) | 2 | 2 | A-III, A-XII | 🟠 |
| Telemarketing, home shopping | 2 | 2 | A-VIII, A-IX | 🟠 |
| E-strategy (revenue) | 1 | 1 | A-IV | 🟠 |
| **ERP (whole unit 11)** | 0 | 0 | none | 🟠 *(10 lecture hours)* |
| **Cryptography, DES/RSA, digital signature, certificates, PKI** | 0 | 0 | none | 🟠 *(classic, firewall's neighbours)* |
| Internet / intranet / extranet, mobile computing, wireless web | 0 | 0 | none | 🟢 |
| E-governance, convergence, collaborative computing, content mgmt | 0 | 0 | none | 🟢 |
| E-logistics, SC portal, SCP / SCE tools | 0 | 0 | none | 🟢 |
| UN/EDIFACT, ANSI X12 | 0 | 0 | none | 🟢 (but part of EDI, 🔴 unit) |

<a id="u00-unit-view-the-real-8020"></a>
### Unit view: the real 80/20

![Fig 0.2: Share of marks vs share of lecture hours per unit](assets/00_unit_marks_vs_hours.png)

*Fig 0.2: Units 1, 2, 7, 9 and 10 take 15 of 39 lecture hours (36%) but carried 95 of 112 available marks (85%).*

| Unit | Lecture hours | Marks available 2024-25 | Verdict |
|---|---|---|---|
| 1 Overview & cyber law | 3 | 23 | 🔴 study deeply |
| 2 Technologies / WAP | 5 | 16 | 🔴 study deeply |
| 3 Business models | 2 | 2 | 🟠 one-liners + B2B/B2C table |
| 4 E-strategy | 2 | 1 | 🟠 quick read |
| 5 Four C's | 6 | 6 | 🔴 call center; 🟢 the rest |
| 6 SCM | 3 | 6 | 🔴 definition + challenges |
| 7 E-payment | 1 | **26** | 🔴🔴 highest return per hour |
| 8 E-marketing | 1 | 2 | 🟠 quick read |
| 9 EDI | 2 | 15 | 🔴 study deeply |
| 10 Risk & security | 4 | 15 | 🔴 study deeply |
| 11 ERP | 10 | 0 | 🟠 learn the core: a whole Group C on ERP is possible |

---

<a id="u00-4-tiers"></a>
## 4. Tiers

**How tiers were set (one paper only):**
- 🔴 **Tier 1:** asked as a 5-mark or 15-mark question, or asked 3+ times in the paper.
- 🟠 **Tier 2:** asked only as a 1-mark question, **or** not asked but heavy in the syllabus (ERP, cryptography).
- 🟢 **Tier 3:** never asked and light in the syllabus. Read once.

<a id="u00--tier-1-the-20-learn-these-first"></a>
### 🔴 Tier 1: the "20%" (learn these first)

1. **E-payment** (Unit 7): e-cash flow, payment risks, SET, EFT (+ e-cheque, card payment)
2. **E-commerce definition, advantages, limitations** (Unit 1)
3. **Cyber crime, cyber law (IT Act 2000/2008), rules & regulations** (Unit 1)
4. **Firewall**: benefits, functions, categories, DMZ (Unit 10)
5. **EDI**: meaning, EDI model, layered structure, EDI agreement (Unit 9)
6. **WAP + handheld devices + e-commerce infrastructure** (Unit 2)
7. **Call center**: tasks, modes, equipment, CPE (Unit 5)
8. **Supply chain management**: definition + challenges (Unit 6)

<a id="u00--tier-2-likely-learn-the-exam-ready-short-answers"></a>
### 🟠 Tier 2: likely (learn the exam-ready short answers)

- B2B / B2C / C2B / C2C, key elements of a business model (Unit 3)
- E-strategy, revenue strategies (Unit 4)
- Telemarketing, home shopping, e-marketing (Unit 8)
- **ERP**: definition, features, modules, BPR, data warehouse, vendors, EAI (Unit 11)
- **Cryptography**: DES, RSA (numeric), digital signature, digital certificate, PKI (Units 9, 10)

<a id="u00--tier-3-syllabus-only-read-once"></a>
### 🟢 Tier 3: syllabus only (read once)

- Internet vs intranet vs extranet, mobile computing, wireless web, web security
- E-governance, convergence, collaborative computing, content management
- E-logistics, supply chain portal, SCP and SCE tools, internet's effect on supply chain power
- UN/EDIFACT vs ANSI X12, key management, password systems

---

<a id="u00-5-repeated-and-linked-questions-same-idea-different-wording"></a>
## 5. Repeated and linked questions (same idea, different wording)

With one paper, repeats show up **inside** the paper, from a 1-mark question growing into a 5- or 15-mark one. Learn the long version and you get the short one for free.

| Idea | Short form | Long form | Learn once at |
|---|---|---|---|
| What is e-commerce + its downsides | A-II, A-X | C8a, C8b | [Unit 1](#u01-start) |
| Cyber law / cyber crime / regulation | A-I | B2, C8c | [Unit 1](#u01-start) |
| WAP | A-XI (full form) | C9a (define + importance) | [Unit 2](#u02-start) |
| Four C's → call center | A-V | B5 | [Unit 5](#u05-start) |
| Supply chain management | A-VI | B3 | [Unit 6](#u06-start) |
| Electronic payment family | A-VII (e-cheque) | B4 (SET), B6 (EFT), C7 (e-cash, risks) | [Unit 7](#u07-start) |
| Business model | A-III, A-XII | none | [Unit 3](#u03-start) |

**Likely re-wordings to expect next time:**
- "Explain SET" ≈ "How does SET secure credit card payment?" ≈ "What is a dual signature?"
- "Steps in e-cash" ≈ "Explain DigiCash / blind signature" ≈ "Compare e-cash and e-cheque"
- "Categories of firewall" ≈ "Packet filter vs application gateway" ≈ "What is a DMZ / bastion host?"
- "EDI layered structure" ≈ "EDI architecture" ≈ "Explain the EDI model"
- "Risks in e-payment" ≈ "E-payment threats and protections" ≈ "Security issues in online payment"

---

<a id="u00-6-study-plans"></a>
## 6. Study plans

<a id="u00--if-i-only-have-1-day-about-8-hours"></a>
### ⏱️ If I only have 1 day (about 8 hours)

| Time | Do this |
|---|---|
| 1.5 h | [Unit 7 E-payment](#u07-start): e-cash flow (draw it twice), SET + dual signature, EFT, risks |
| 1.5 h | [Unit 10 Firewall](#u10-start) + [Unit 9 EDI](#u09-start) (layers + agreement) |
| 1.5 h | [Unit 1](#u01-start): definition, pros/cons, cyber crime, IT Act sections, regulations |
| 1 h | [Unit 2](#u02-start): WAP stack, handheld devices, infrastructure |
| 0.5 h | Call center ([Unit 5](#u05-start)) + SCM challenges ([Unit 6](#u06-start)) |
| 1 h | [Last-minute revision](#u99-start) + all Group A one-liners |
| 1 h | Write 2 long answers from [PYQ 2024-25](#pyq-start) on paper, from memory |

**Target:** 3 strong Group C answers (E-payment, Firewall, EDI or Unit 1) + 3 Group B + all of Group A ≈ 55–62/70.

<a id="u00--if-i-have-3-days"></a>
### 📅 If I have 3 days

| Day | Morning | Evening |
|---|---|---|
| 1 | Units 7 and 10 fully (incl. digital signature, DES/RSA) | Unit 9 (EDI) + RSA numeric practice |
| 2 | Units 1 and 2 | Units 5 (call center), 6 (SCM), 3 (models) |
| 3 | Unit 11 ERP core (modules, BPR, vendors) + Units 4, 8 | Full mock with the 2024-25 paper (3 h), then revision sheet |

<a id="u00--if-i-have-1-week"></a>
### 🗓️ If I have 1 week

| Day | Study | Practise |
|---|---|---|
| 1 | Units 1 + 3 | Write C8 (a, b, c) |
| 2 | Units 2 + 4 | Write C9 |
| 3 | Units 7 + 8 | Write C7, B4, B6; draw e-cash and SET flows |
| 4 | Units 9 + 10 | Write C10, C11; RSA numeric |
| 5 | Units 5 + 6 | Write B3, B5 |
| 6 | Unit 11 ERP | Write two ERP long answers (modules; ERP + e-commerce) |
| 7 | 3-hour mock (2024-25 paper) | Fix weak spots, then the [revision sheet](#u99-start) |

---

<a id="u00-7-exam-strategy-3-hours"></a>
## 7. Exam strategy (3 hours)

- **Group A (15 min):** 10 of 12. Skip the 2 you are least sure of.
- **Group B (35 min):** pick B4 (SET), B6 (EFT), B5 (call center) or B2 (cyber crime). ~250 words + 1 small diagram each.
- **Group C (115 min):** pick E-payment (Q7), Firewall (Q10) and EDI (Q11), or Q8 if Unit 1 is your strength. **Draw at least 1 diagram per sub-part.**
- **Last 15 min:** underline keywords and label every diagram.
- The paper says *"in their own words"*: restate the model answers; don't copy them word for word.


---

<a id="u01-start"></a>

<a id="u01-unit-1--overview-of-e-commerce-threats-rules--cyber-laws"></a>
# Unit 1 · Overview of E-Commerce, Threats, Rules & Cyber Laws

[⬅ README](#readme-start) · [PYQ analysis](#u00-start) · [Next: Unit 2 ➡](#u02-start)

**Syllabus (3 L):** Overview, definitions, advantages & disadvantages of e-commerce, threats of e-commerce, managerial perspective, rules & regulations for controlling e-commerce, cyber laws.

**PYQ hits: 6 questions, 23 marks (2024-25): A-I, A-II, A-X, B-2, C-8 (a, b, c).** This is the **second most valuable unit** in the paper.

| Topic | Tier | PYQ hits |
|---|---|---|
| [1.1 Definition of e-commerce](#u01-t-definition) | 🔴 | A-II, C-8a (2024-25) |
| [1.2 Traditional vs e-commerce, framework](#u01-t-framework) | 🟠 | supports C-8a |
| [1.3 Advantages & disadvantages](#u01-t-advantages) | 🔴 | A-X, C-8b (2024-25) |
| [1.4 Threats of e-commerce](#u01-t-threats) | 🟠 | links to C-7b |
| [1.5 Managerial perspective](#u01-t-managerial) | 🟢 | not asked |
| [1.6 Rules & regulations for controlling e-commerce](#u01-t-rules) | 🔴 | C-8c (2024-25) |
| [1.7 Cyber law: IT Act 2000/2008, DPDP 2023](#u01-t-cyberlaw) | 🔴 | A-I (2024-25) |
| [1.8 Cyber crime & prevention](#u01-t-cybercrime) | 🔴 | B-2 (2024-25) |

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

<a id="u01-t-definition"></a>
<a id="u01-11-definition-of-e-commerce-"></a>
## 1.1 Definition of e-commerce 🔴

> **Exam definition:** *E-commerce (electronic commerce) is the buying and selling of goods, services and information, and the transfer of money, over computer networks, mainly the Internet.*

**Kid version:** a shop that lives inside your phone. You look, order and pay using the Internet, and the parcel comes home.

**What "E-commerce represents" (A-II answer):** it represents **doing business electronically**: buying, selling, paying, marketing and serving customers through the Internet instead of a physical shop.

<a id="u01-kalakota--whinstons-four-views-use-for-the-5-mark-define-e-commerce"></a>
### Kalakota & Whinston's four views (use for the 5-mark "Define e-commerce")

| View | E-commerce is... |
|---|---|
| **Communications** | delivery of information, products/services or payments over telephone lines, computer networks or other electronic means |
| **Business process** | use of technology to **automate business transactions and workflows** |
| **Service** | a tool to **cut service costs** while improving the quality and speed of delivery |
| **Online** | the ability to **buy and sell products and information on the Internet** and other online services |

**Memory trick: "C-B-S-O" = "Can Buy Stuff Online"** (Communications, Business process, Service, Online).

<a id="u01-e-commerce-vs-e-business"></a>
### E-commerce vs e-business

| E-commerce | E-business |
|---|---|
| Buying and selling online | **All** business work done electronically |
| Outward-facing (customers, payment) | Inward + outward (HR, SCM, ERP, CRM too) |
| Example: Flipkart checkout | Example: Flipkart's warehouses, payroll, supplier portal |

**Rule:** every e-commerce is e-business, but not every e-business is e-commerce. (IBM made the term "e-business" popular in 1997.)

<a id="u01-features-good-filler-for-5-marks"></a>
### Features (good filler for 5 marks)

- **Ubiquity:** available anywhere, anytime (24×7)
- **Global reach:** crosses country borders
- **Universal standards:** one Internet standard (TCP/IP, HTTP) everywhere
- **Richness & interactivity:** video, chat, reviews, two-way talk
- **Information density:** lots of cheap, accurate information (price comparison)
- **Personalisation:** "Recommended for you"

**Real example:** IRCTC sells train tickets online; Amazon sells goods; Netflix sells digital content; UPI moves the money.

> 📝 **Exam tip:** Examiners word it as *"Define e-commerce"*, *"What does e-commerce represent?"* or *"What is e-commerce? Explain its features."* Keywords that earn marks: **buying & selling**, **electronic networks / Internet**, **goods, services, information**, **transfer of funds**, **business process automation**.

<a id="u01--5-mark-answer-skeleton-180-words-define-e-commerce"></a>
### ✍️ 5-mark answer skeleton (≈180 words): "Define e-commerce"

1. Definition (the quoted line above).
2. Kalakota's four perspectives table (communications, business process, service, online).
3. 3 or 4 features (24×7, global, interactive, personalised).
4. Types in one line: B2B, B2C, C2C, C2B, G2C ([Unit 3](#u03-start)).
5. One example (Amazon / IRCTC).

<a id="u01--quick-check"></a>
### 🧠 Quick check
1. Give the "service" view of e-commerce.
2. Is payroll processing e-commerce or e-business?

<details><summary>Answers</summary>

1. A tool to cut service costs while improving quality and speed of service. 2. E-business (internal process).
</details>

---

<a id="u01-t-framework"></a>
<a id="u01-12-traditional-commerce-vs-e-commerce-and-the-framework-"></a>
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

<a id="u01-kalakota--whinston-generic-framework"></a>
### Kalakota & Whinston generic framework

![Fig 1.2: Generic framework of e-commerce](assets/01_ecom_framework.png)

*Fig 1.2: Generic framework of e-commerce (Kalakota & Whinston). **Draw this** for any 15-mark "overview / framework" question.*

**How to explain it in 4 lines:**
- The **roof** = e-commerce applications (online shopping, banking, supply chain).
- The **floors** = 4 infrastructure layers, from the network at the bottom up to common business services (payment, security) at the top.
- The **two pillars** = **public policy** (law, privacy, tax) and **technical standards** (protocols, document formats).
- If any pillar or floor is weak, the roof falls: no law means no trust, no network means no shop.

---

<a id="u01-t-advantages"></a>
<a id="u01-13-advantages-and-disadvantages-limitations-of-e-commerce-"></a>
## 1.3 Advantages and disadvantages (limitations) of e-commerce 🔴

**PYQ hits: A-X "disadvantages" (1 mark), C-8b "advantages and limitations" (5 marks).**

<a id="u01-advantages-organised-by-who-benefits-earns-extra-marks"></a>
### Advantages (organised by who benefits: earns extra marks)

| To business (organisation) | To customers | To society |
|---|---|---|
| **Global market** at low cost | Shop **24×7** from anywhere | Less travel → less pollution, traffic |
| **Lower costs**: no rent, less paper, less staff | **More choice**, easy price comparison | Rural people get city products and services (e-governance) |
| Lower inventory (just-in-time, drop-shipping) | **Lower prices**, discounts | Jobs in delivery, IT, logistics |
| Faster order processing; fewer errors | Home delivery; reviews help decide | Digital payments reduce black money |
| Better customer data → personalised marketing | Quick delivery of digital goods | Public services delivered online |
| Small firms can compete with big ones | Easy feedback and returns | |

<a id="u01-disadvantages--limitations"></a>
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

<a id="u01--5-mark-answer-skeleton-c-8b"></a>
### ✍️ 5-mark answer skeleton (C-8b)

- 1 line definition → table of 4 advantages (business + customer) → table of 4 limitations (technical + non-technical) → 1 example (Flipkart's return policy fixes "no touch and feel").

<a id="u01--quick-check-1"></a>
### 🧠 Quick check
1. Name one technical and one non-technical limitation.
2. How does e-commerce help society?

<details><summary>Answers</summary>

1. Technical: security risk / bandwidth; non-technical: no touch-and-feel / trust. 2. Less travel and pollution, rural access to services, jobs, digital payments.
</details>

---

<a id="u01-t-threats"></a>
<a id="u01-14-threats-of-e-commerce-"></a>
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

> 🔗 These threats are the base for **"risks in electronic payment"** (C-7b) in [Unit 7](#u07-t-threats) and for security in [Unit 10](#u10-start).

---

<a id="u01-t-managerial"></a>
<a id="u01-15-managerial-perspective-"></a>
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
| **Customer service** | Returns, refunds, call center ([Unit 5](#u05-start)) |

---

<a id="u01-t-rules"></a>
<a id="u01-16-rules--regulations-for-controlling-e-commerce-"></a>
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

<a id="u01--5-mark-skeleton-c-8c"></a>
### ✍️ 5-mark skeleton (C-8c)
Need for rules (2 lines) → table of 5–6 laws (IT Act, Consumer E-Com Rules 2020, DPDP 2023, FDI, GST TCS, RBI) → self-regulation (1 line) → conclusion: "laws build trust".

---

<a id="u01-t-cyberlaw"></a>
<a id="u01-17-cyber-law-it-act-2000-2008-amendment-dpdp-act-2023-"></a>
## 1.7 Cyber law: IT Act 2000, 2008 amendment, DPDP Act 2023 🔴

> **Definition:** *Cyber law is the part of law that deals with the Internet, computers and electronic data: e-commerce, e-contracts, digital signatures, cyber crime, privacy and intellectual property online.*

**Importance of cyber law (A-I, 1 mark):** *It gives **legal recognition** to electronic transactions and digital signatures, and **punishes cyber crimes**, so people can trust e-commerce.*

More importance points (for 5 marks): protects consumers' data and money · makes e-contracts valid in court · controls hacking, fraud, identity theft · protects intellectual property online · sets rules for intermediaries and certifying authorities · supports e-governance.

![Fig 1.5: Cyber-law timeline for e-commerce in India](assets/01_cyberlaw_timeline.png)

*Fig 1.5: Cyber-law timeline for e-commerce in India*

<a id="u01-it-act-2000-the-basics"></a>
### IT Act 2000: the basics

- India's **first cyber law**; came into force on **17 October 2000**.
- Based on the **UNCITRAL Model Law on Electronic Commerce (1996)**.
- **Objectives:** legal recognition of electronic records and transactions; digital signatures; e-filing with government; punish cyber crimes; set up the **Controller of Certifying Authorities (CCA)** and certifying authorities; amend IPC, Evidence Act, RBI Act for electronic records.
- **IT (Amendment) Act 2008** (in force 27 Oct 2009): added "**electronic signature**" (technology neutral), data-protection duty (Sec 43A), new crimes (66A–66F, 67A–67B), **CERT-In** as the national nodal agency (Sec 70B), and intermediary safe harbour (Sec 79).

<a id="u01-key-sections-learn-this-table"></a>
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

<a id="u01-digital-personal-data-protection-dpdp-act-2023-short-note"></a>
### Digital Personal Data Protection (DPDP) Act 2023: short note

- Passed in **August 2023**; India's first full **data-protection law**. Its Rules were notified in **November 2025** and are being brought in step by step.
- **Data Principal** = the person whose data it is (you). **Data Fiduciary** = the company that decides how data is used (e.g. Flipkart).
- Data can be processed only for a lawful purpose with **free, specific, informed consent** (or certain "legitimate uses").
- Rights of the user: access, **correction and erasure**, grievance redressal, nominate someone.
- Duties of the company: security safeguards, report breaches, delete data when no longer needed, extra care for **children's data** (parental consent).
- Regulator: **Data Protection Board of India**. Penalty: up to **₹250 crore** per instance.

> 📝 **Exam tip:** For "importance of cyber law" or "rules & regulations", quote **2–3 section numbers with their offence**. Never write that 66A is in force: say it was struck down in 2015.

<a id="u01--quick-check-2"></a>
### 🧠 Quick check
1. Which section covers identity theft?
2. Which case struck down Sec 66A?
3. Who is the "data fiduciary" when you shop on Amazon?

<details><summary>Answers</summary>

1. Sec 66C. 2. Shreya Singhal v. Union of India (2015). 3. Amazon (it decides why and how your data is processed).
</details>

---

<a id="u01-t-cybercrime"></a>
<a id="u01-18-cyber-crime-and-its-prevention-"></a>
## 1.8 Cyber crime and its prevention 🔴

**PYQ hit: B-2 "What is a cyber crime? What are the different measures to prevent cyber crime?" (5 marks)**

> **Definition:** *Cyber crime is any illegal activity in which a computer, network or digital device is used as a **tool**, is the **target**, or both.*

**Kid version:** stealing, cheating or bullying, but done through a computer or phone.

<a id="u01-types-classify-them-examiners-like-it"></a>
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

<a id="u01-measures-to-prevent-cyber-crime"></a>
### Measures to prevent cyber crime

| Level | Measures |
|---|---|
| **Individual** | Strong unique passwords + **multi-factor authentication (OTP)**; never share OTP/PIN; check the URL and **HTTPS padlock**; don't click unknown links; update phone and PC; install antivirus; back up data |
| **Organisation** | **Firewall**, intrusion detection, encryption of stored data, regular patches, access control (least privilege), employee training, security audits, incident-response plan, backups |
| **Government / legal** | IT Act penalties, **CERT-In** alerts, cyber police cells, **National Cyber Crime Reporting Portal (cybercrime.gov.in)** and helpline **1930**, awareness campaigns |

**Mnemonic for prevention: "PAUSE-FB"**
**P**asswords strong + MFA, **A**ntivirus, **U**pdates, **S**uspicious links avoided, **E**ncryption, **F**irewall, **B**ackups.

<a id="u01--5-mark-answer-model-220-words-b-2"></a>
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

<a id="u01-unit-1-15-mark-answer-skeleton-matches-c-8-of-2024-25"></a>
## Unit 1: 15-mark answer skeleton (matches C-8 of 2024-25)

| Part | Headings to write | Draw |
|---|---|---|
| (a) Define e-commerce [5] | Definition → Kalakota's 4 views → features → types | Fig 1.3 (traditional vs e-com) |
| (b) Advantages & limitations [5] | 3-column advantages table → technical / non-technical limitations | – |
| (c) Rules & regulations [5] | Need → IT Act (with sections) → Consumer E-Com Rules 2020 → DPDP 2023 → FDI/GST/RBI | Fig 1.5 timeline (optional) |

Full written answer: [PYQ 2024-25, Q8](#pyq-q8).

---

<a id="u01-comparison-table-e-commerce-vs-e-business-vs-m-commerce"></a>
## Comparison table: e-commerce vs e-business vs m-commerce

| Point | E-commerce | E-business | M-commerce |
|---|---|---|---|
| Scope | Buy/sell online | All business processes online | Buy/sell on mobile devices |
| Example | Amazon checkout | Amazon's warehouses + HR + supply chain | Paying via PhonePe/Paytm app |
| Device | Any | Any | Mobile/handheld ([Unit 2](#u02-t-handheld)) |

---

<a id="u01-likely-mcqs-unit-1"></a>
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

<a id="u01-pyqs-from-this-unit"></a>
## PYQs from this unit

| Question | Marks | Solution |
|---|---|---|
| Write one importance of cyber law (A-I) | 1 | [Solved](#pyq-q1) |
| What does E-Commerce represent? (A-II) | 1 | [Solved](#pyq-q1) |
| What are the disadvantages of E-Commerce? (A-X) | 1 | [Solved](#pyq-q1) |
| What is cyber crime? Measures to prevent it (B-2) | 5 | [Solved](#pyq-q2) |
| Define e-commerce; advantages & limitations; rules & regulations (C-8) | 15 | [Solved](#pyq-q8) |


---

<a id="u02-start"></a>

<a id="u02-unit-2--technologies-networking-internetintranetextranet-wap-mobile-commerce-infrastructure"></a>
# Unit 2 · Technologies: Networking, Internet/Intranet/Extranet, WAP, Mobile Commerce, Infrastructure

[⬅ Unit 1](#u01-start) · [README](#readme-start) · [Next: Unit 3 ➡](#u03-start)

**Syllabus (5 L):** Relationship between e-commerce & networking, different types of networking commerce, Internet, intranet & extranet, EDI systems, Wireless Application Protocol: definition, handheld devices, mobility & commerce, mobile computing, wireless web, web security, infrastructure requirement for e-commerce.

**PYQ hits: 4 questions, 16 marks (2024-25): A-XI, C-9 (a, b, c).** One full Group C question came from this unit.

| Topic | Tier | PYQ hits |
|---|---|---|
| [2.1 E-commerce & networking, types of network commerce](#u02-t-networking) | 🟢 | – |
| [2.2 Internet, intranet, extranet](#u02-t-internet-intranet-extranet) | 🟢 | – (classic comparison) |
| [2.3 EDI systems (short)](#u02-t-edi-systems) | 🟢 | see Unit 9 (C-11) |
| [2.4 WAP: definition, architecture, stack, importance](#u02-t-wap) | 🔴 | A-XI, C-9a (2024-25) |
| [2.5 Handheld devices](#u02-t-handheld) | 🔴 | C-9b (2024-25) |
| [2.6 Mobility, mobile computing & m-commerce](#u02-t-mobile) | 🟠 | – |
| [2.7 Wireless web](#u02-t-wireless-web) | 🟢 | – |
| [2.8 Web security](#u02-t-web-security) | 🟠 | – (links to Unit 10) |
| [2.9 Infrastructure requirement for e-commerce](#u02-t-infrastructure) | 🔴 | C-9c (2024-25) |

<!-- fig 02_mindmap | Fig 2.1: Unit 2 mind map -->
![Fig 2.1: Unit 2 mind map](assets/02_mindmap.png)

*Fig 2.1: Unit 2 mind map*

<details><summary>Mermaid source (02_mindmap)</summary>

```mermaid
mindmap
  root((Unit 2 Technologies))
    Networking
      Internet
      Intranet
      Extranet
      EDI and VAN
    WAP
      WAP gateway
      Stack WAE WSP WTP WTLS WDP
      WML
    Mobile
      Handheld devices
      Mobile computing
      M-commerce
      Wireless web
    Web security
      SSL TLS HTTPS
      Firewall
    Infrastructure
      Network
      Hardware software
      Payment
      Logistics
```

</details>
<!-- /fig -->

---

<a id="u02-t-networking"></a>
<a id="u02-21-relationship-between-e-commerce-and-networking-"></a>
## 2.1 Relationship between e-commerce and networking 🟢

> **One-liner:** *E-commerce cannot exist without networking: the network is the "road" on which orders, information and money travel between buyers, sellers and banks.*

- **No network → no e-commerce.** Every click, order, payment and delivery update is data moving over a network.
- Networks give **reach** (global customers), **speed** (instant orders), **low cost** (no paper) and **connection between partners** (suppliers, banks, couriers).
- Better networks created new kinds of e-commerce: Internet → online shops; mobile networks → m-commerce; 4G/5G → video shopping, UPI.

<a id="u02-types-of-network-commerce"></a>
### Types of network commerce

| Type | Network used | Who trades | Example |
|---|---|---|---|
| **Internet commerce** | Public Internet | Anyone (B2C, C2C) | Amazon, OLX |
| **Intranet commerce** | Company's private network | Departments, employees | Employee canteen ordering, internal procurement |
| **Extranet commerce** | Intranet opened to partners | Business partners (B2B) | Maruti's supplier portal, dealer ordering |
| **EDI / VAN commerce** | Value-added network | Large trading partners | Walmart ↔ suppliers' purchase orders and invoices |
| **Mobile / wireless commerce** | Cellular / Wi-Fi / WAP | Mobile users | Paytm, PhonePe, IRCTC app |

---

<a id="u02-t-internet-intranet-extranet"></a>
<a id="u02-22-internet-intranet-and-extranet-"></a>
## 2.2 Internet, intranet and extranet 🟢

> - **Internet:** *a worldwide public network of networks that uses TCP/IP and is open to everyone.*
> - **Intranet:** *a private network inside an organisation that uses Internet technology (TCP/IP, web browsers) but is open only to its employees, protected by a firewall.*
> - **Extranet:** *a part of an organisation's intranet that is opened, securely, to selected outsiders such as suppliers, dealers and customers.*

**Kid version:** Internet = the public road. Intranet = the road inside your school campus (only students). Extranet = the school gate where parents with an ID card may enter some rooms.

![Fig 2.2: Internet vs intranet vs extranet](assets/02_internet_intranet_extranet.png)

*Fig 2.2: Internet vs intranet vs extranet. **Draw this** whenever these three are asked.*

| Point | Internet | Intranet | Extranet |
|---|---|---|---|
| Access | Public, anyone | Employees only | Employees + authorised partners |
| Ownership | No single owner | One organisation | One organisation (shared with partners) |
| Security | Lowest | High (firewall) | High (firewall + login + VPN) |
| Purpose | Information, B2C, communication | Internal sharing: HR, notices, ERP | B2B: orders, inventory, invoices |
| Size | Global | One company | Company + partners |
| E-commerce type | B2C, C2C | Intra-business (B2E) | B2B |
| Example | google.com, amazon.in | Infosys internal portal | Walmart's Retail Link for suppliers |

**Mnemonic:** **"In**ternet = **In**finite people; **Intra** = **In**side; **Extra** = **Ex**tra friends allowed."

---

<a id="u02-t-edi-systems"></a>
<a id="u02-23-edi-systems-short-full-detail-in-unit-9-"></a>
## 2.3 EDI systems (short; full detail in Unit 9) 🟢

> *EDI (Electronic Data Interchange) is the computer-to-computer exchange of business documents such as purchase orders and invoices in a standard format, without paper or human re-typing.*

- Runs over **VANs** (value-added networks) or the Internet (AS2).
- Standards: **UN/EDIFACT** (international) and **ANSI X12** (USA).
- ➡ Full notes (EDI model, layered structure, EDI agreement) in [Unit 9](#u09-start).

---

<a id="u02-t-wap"></a>
<a id="u02-24-wireless-application-protocol-wap-"></a>
## 2.4 Wireless Application Protocol (WAP) 🔴

**PYQ hits: A-XI "Full form of WAP" (1 mark), C-9a "Define WAP. Explain its importance in e-commerce" (2+3 marks).**

> **Definition (2 marks):** *WAP (**Wireless Application Protocol**) is an open, global standard set of communication protocols that lets wireless handheld devices such as mobile phones and PDAs access the Internet and use web services, even with small screens, little memory and low bandwidth.*

**Kid version:** old phones had tiny screens and very slow networks, so the normal web was too "heavy" for them. WAP is like a **translator plus diet plan**: it shrinks web pages and speaks a lighter language the phone understands.

<a id="u02-background-facts"></a>
### Background facts
- Created by the **WAP Forum**, founded in **1997** by **Ericsson, Motorola, Nokia and Unwired Planet** (later Phone.com).
- WAP 1.0 in **1998**; WAP 2.0 in **2002** (moved to standard TCP/IP, HTTP and XHTML Mobile Profile).
- The WAP Forum became part of the **Open Mobile Alliance (OMA)** in 2002.
- Pages are written in **WML (Wireless Markup Language)**, organised as a **"deck" of "cards"**; scripting uses **WMLScript**.

<a id="u02-wap-architecture-programming-model"></a>
### WAP architecture (programming model)

<!-- fig 02_wap_architecture | Fig 2.3: WAP architecture: client, gateway, origin server -->
![Fig 2.3: WAP architecture: client, gateway, origin server](assets/02_wap_architecture.png)

*Fig 2.3: WAP architecture: client, gateway, origin server*

<details><summary>Mermaid source (02_wap_architecture)</summary>

```mermaid
flowchart LR
  subgraph C[WAP client]
    MB["Mobile phone / PDA<br/>with WAP micro-browser"]
  end
  subgraph G[WAP gateway / proxy]
    EN["Encoders and decoders<br/>WML to binary WBXML"]
    PA["Protocol adapter<br/>WSP to HTTP"]
  end
  subgraph S[Origin web server]
    WS["Web server<br/>WML pages, CGI scripts,<br/>shop and bank applications"]
  end
  MB -- "1. Encoded request (WSP over wireless bearer)" --> PA
  PA -- "2. HTTP request over Internet" --> WS
  WS -- "3. WML content" --> EN
  EN -- "4. Compact binary response" --> MB
```

</details>
<!-- /fig -->

**How it works in 4 steps:**
1. The user types a URL on the phone; the **micro-browser** sends an encoded request (WSP) over the wireless network.
2. The **WAP gateway** translates it into a normal **HTTP** request and sends it to the web server.
3. The **origin server** sends back WML content.
4. The gateway **compresses/encodes** it (binary WBXML) and sends it to the phone, which displays it.

<a id="u02-wap-protocol-stack"></a>
### WAP protocol stack

![Fig 2.4: WAP stack vs TCP/IP stack](assets/02_wap_stack.png)

*Fig 2.4: WAP protocol stack next to the TCP/IP and OSI stacks. **Draw this** for any WAP 5/15-mark answer.*

| Layer | Full form | Job (one line) | Internet twin |
|---|---|---|---|
| **WAE** | Wireless Application Environment | Micro-browser, WML, WMLScript, telephony apps (WTA) | HTML, JavaScript |
| **WSP** | Wireless Session Protocol | Opens/keeps a session; HTTP-like functions in compact binary form | HTTP |
| **WTP** | Wireless Transaction Protocol | Reliable request–response transactions (lighter than TCP) | TCP |
| **WTLS** | Wireless Transport Layer Security | Encryption, integrity, authentication | SSL/TLS |
| **WDP** | Wireless Datagram Protocol | Moves data over any bearer; same interface for all networks | UDP |
| **Bearers** | GSM, CDMA, GPRS, SMS, USSD, CSD | The actual wireless network | IP + physical |

**Mnemonic:** **"Every Smart Teen Texts Wirelessly"** = **WAE, WSP, WTP, WTLS, WDP** (top to bottom).

<a id="u02-importance-of-wap-in-e-commerce-3-marks"></a>
### Importance of WAP in e-commerce (3 marks)

1. **Started m-commerce:** shopping, banking and ticket booking from a phone, anytime and anywhere.
2. **Device and network independent:** works on many phone brands and networks (GSM, CDMA).
3. **Optimised for weak devices:** small screens, low memory, low bandwidth, through compression and binary encoding.
4. **Security for transactions:** **WTLS** encrypts and authenticates mobile payments.
5. **New services:** mobile banking, stock trading, alerts, location-based offers, e-ticketing, news.
6. **Wider reach:** people with only a mobile phone (no PC) became online customers.
7. **Push services:** the server can "push" alerts such as an order shipped or a bank debit.

**Limitation (for balance):** small screens, slow GPRS speeds, and the "WAP gap" (data is decrypted for a moment at the gateway). Smartphones with full browsers and apps replaced WAP 1.x, but its ideas (gateway, light pages, mobile security) live on.

> 📝 **Exam tip:** For "Define WAP" always write the **full form + "open global standard" + "wireless handheld devices" + "small screen / low bandwidth"**. For "importance", give 5–6 numbered points and draw the WAP architecture (Fig 2.3).

<a id="u02--quick-check"></a>
### 🧠 Quick check
1. Which WAP layer is the "TLS" of the wireless world?
2. What markup language do WAP pages use?
3. What does a WAP gateway do?

<details><summary>Answers</summary>

1. WTLS. 2. WML (Wireless Markup Language). 3. Translates between WAP (WSP) and Internet (HTTP), and encodes/compresses content for the phone.
</details>

---

<a id="u02-t-handheld"></a>
<a id="u02-25-handheld-devices-"></a>
## 2.5 Handheld devices 🔴

**PYQ hit: C-9b "What are handheld devices" (5 marks).**

> **Definition:** *A handheld device is a small, portable, battery-powered computing device that can be held and used in one hand, has a small screen with touch or keypad input, and usually connects to wireless networks.*

**Kid version:** any "computer" that fits in your hand and pocket, like your phone.

<!-- fig 02_handheld | Fig 2.5: Types of handheld devices -->
![Fig 2.5: Types of handheld devices](assets/02_handheld.png)

*Fig 2.5: Types of handheld devices*

<details><summary>Mermaid source (02_handheld)</summary>

```mermaid
mindmap
  root((Handheld devices))
    Phones
      Smartphones Android iOS
      Feature phones
    PDAs
      Palm
      Pocket PC
    Tablets
      iPad
      Android tabs
    Wearables
      Smartwatch
      Fitness band
    Business devices
      Handheld POS card machine
      Barcode scanner
      Delivery agent device
    Others
      E-book reader Kindle
      Handheld GPS
```

</details>
<!-- /fig -->

<a id="u02-features-characteristics"></a>
### Features (characteristics)

| Feature | Meaning |
|---|---|
| Portability | Small and light; fits in a pocket |
| Wireless connectivity | 4G/5G, Wi-Fi, Bluetooth, NFC |
| Small display | Touch screen or small keypad |
| Battery powered | Limited battery life |
| Limited resources | Less memory and CPU power than a PC (older devices especially) |
| Mobile OS | Android, iOS (earlier: Palm OS, Symbian, Windows Mobile, BlackBerry OS) |
| Sensors | GPS, camera, fingerprint, accelerometer |

<a id="u02-uses-in-e-commerce"></a>
### Uses in e-commerce

- **M-commerce:** shopping apps (Flipkart, Myntra), food (Swiggy, Zomato), travel (IRCTC, MakeMyTrip).
- **Mobile payments:** UPI apps, wallets, **NFC tap-to-pay**, QR codes.
- **Delivery & logistics:** delivery agents use handheld devices to scan parcels, capture signatures/OTP, take card payments (handheld POS).
- **Warehouse:** handheld **barcode/RFID scanners** for stock counting.
- **Field sales:** sales staff take orders on tablets and sync with ERP.
- **Location-based services:** nearby store offers via GPS.

<a id="u02-advantages-vs-limitations"></a>
### Advantages vs limitations

| Advantages | Limitations |
|---|---|
| Anytime-anywhere access | Small screen, hard to type |
| Personal (one user) → targeted offers | Limited battery and processing |
| Built-in camera/GPS/NFC → QR pay, tracking | Easy to lose or steal → **security risk** |
| Cheap compared with PCs | Depends on network coverage |
| Push notifications | Many OS versions → app compatibility issues |

> 📝 **Exam tip:** Write the definition → a **types** list (with examples) → a **features** table → **uses in e-commerce** → one limitation line. Draw Fig 2.5 as a quick tree.

---

<a id="u02-t-mobile"></a>
<a id="u02-26-mobility-mobile-computing-and-m-commerce-"></a>
## 2.6 Mobility, mobile computing and m-commerce 🟠

> - **Mobile computing:** *using a computing device while on the move, connected to a network through wireless links.* It has 3 parts: **mobile communication** (network), **mobile hardware** (devices), **mobile software** (apps, OS).
> - **M-commerce (mobile commerce):** *buying and selling goods and services through wireless handheld devices such as mobile phones and tablets.*

<a id="u02-what-mobility-adds-to-commerce-the-5-special-values-of-m-commerce"></a>
### What mobility adds to commerce (the "5 special values" of m-commerce)

| Value | Meaning | Example |
|---|---|---|
| **Ubiquity** | Available everywhere | Order food from a bus |
| **Reachability** | Customer can be reached anytime | Push notification of a sale |
| **Localisation** | Knows where you are (GPS) | "Restaurants near me" |
| **Personalisation** | Device belongs to one person | Recommendations, saved cards |
| **Convenience / instant connectivity** | One-tap actions | UPI payment in 5 seconds |

<!-- fig 02_mcommerce_ecosystem | Fig 2.6: Mobile commerce ecosystem -->
![Fig 2.6: Mobile commerce ecosystem](assets/02_mcommerce_ecosystem.png)

*Fig 2.6: Mobile commerce ecosystem*

<details><summary>Mermaid source (02_mcommerce_ecosystem)</summary>

```mermaid
flowchart TB
  U["Mobile user<br/>smartphone / tablet"] --> N["Network operator<br/>Jio, Airtel, Vi: 4G/5G"]
  U --> OS["Platform<br/>Android / iOS, app stores"]
  N --> M["Merchant app / site<br/>Flipkart, Swiggy, IRCTC"]
  OS --> M
  M --> P["Payment providers<br/>UPI apps, wallets, banks, NPCI"]
  M --> L["Logistics<br/>couriers, delivery agents"]
  M --> C["Content and ads<br/>Google, Meta"]
  P --> R["Regulators<br/>RBI, TRAI, MeitY"]
```

</details>
<!-- /fig -->

**M-commerce applications:** mobile banking, mobile ticketing, mobile shopping, mobile wallets & UPI, location-based services, mobile advertising, mobile entertainment (music, games), mobile auctions.

**Challenges:** small screens, security of payment, battery, network gaps, many devices/OSs.

---

<a id="u02-t-wireless-web"></a>
<a id="u02-27-wireless-web-"></a>
## 2.7 Wireless web 🟢

> *The wireless web means using the World Wide Web through wireless networks and devices: phones, tablets and laptops on cellular or Wi-Fi networks.*

| Generation / technology | What it gave the wireless web |
|---|---|
| WAP 1.x over GSM/CSD, GPRS (2G–2.5G) | Text-based WML pages |
| **i-mode** (NTT DoCoMo, Japan, 1999) | Always-on mobile Internet with cHTML |
| 3G (UMTS, CDMA2000) | Real web browsing, e-mail, apps |
| WAP 2.0 / XHTML-MP | Standard web technologies on phones |
| 4G LTE, Wi-Fi | Video, mobile apps, UPI, live streaming |
| 5G | Very high speed, low latency: AR shopping, IoT |

**Wireless LAN (Wi-Fi, IEEE 802.11), Bluetooth (short range), NFC (contactless payment), cellular** are the main wireless access technologies.

---

<a id="u02-t-web-security"></a>
<a id="u02-28-web-security-"></a>
## 2.8 Web security 🟠

> *Web security is the set of methods that protect websites, web servers, browsers and the data flowing between them from unauthorised access, change or destruction.*

**Three things to protect:** the **client** (browser), the **channel** (network), the **server**.

<!-- fig 02_https | Fig 2.7: How HTTPS (SSL/TLS) secures a web session, simplified -->
![Fig 2.7: How HTTPS (SSL/TLS) secures a web session, simplified](assets/02_https.png)

*Fig 2.7: How HTTPS (SSL/TLS) secures a web session, simplified*

<details><summary>Mermaid source (02_https)</summary>

```mermaid
sequenceDiagram
  participant B as Browser (customer)
  participant S as Web server (shop)
  B->>S: 1. Hello (supported ciphers)
  S->>B: 2. Hello + digital certificate (server public key, signed by CA)
  Note over B: 3. Verify certificate with CA public key
  B->>S: 4. Key exchange (session key protected by public-key crypto)
  Note over B,S: Both now share a secret session key
  B->>S: 5. Encrypted order + card data (symmetric encryption)
  S->>B: 6. Encrypted confirmation
```

</details>
<!-- /fig -->

| Tool | Protects | How |
|---|---|---|
| **SSL/TLS (HTTPS)** | Channel | Encrypts data; padlock in browser |
| **Digital certificates** | Identity | Proves the site is genuine ([Unit 10](#u10-t-dcert)) |
| **Firewall** | Server/network | Filters traffic ([Unit 10](#u10-t-firewall)) |
| **Authentication** (passwords, OTP) | Accounts | Confirms the user |
| **Input validation, patches** | Server | Stops SQL injection, XSS |
| **SET** | Card payments | Dual signature ([Unit 7](#u07-t-set)) |

---

<a id="u02-t-infrastructure"></a>
<a id="u02-29-infrastructure-requirement-for-e-commerce-"></a>
## 2.9 Infrastructure requirement for e-commerce 🔴

**PYQ hit: C-9c "Discuss about infrastructure requirement for E-Commerce" (5 marks).**

> **One-liner:** *E-commerce infrastructure is the set of network, hardware, software, security, payment, logistics, legal and human resources that must be in place for an online business to run.*

![Fig 2.8: E-commerce infrastructure layers](assets/02_infrastructure_layers.png)

*Fig 2.8: Infrastructure requirement for e-commerce, in layers. **Draw this** in the exam.*

| # | Requirement | Details | Example |
|---|---|---|---|
| 1 | **Network & connectivity** | Reliable Internet, ISP, bandwidth, data centre, domain name + DNS, CDN | Jio fibre, Akamai CDN |
| 2 | **Hardware** | Web, application and database servers (or cloud); customers' PCs/phones | AWS, Azure |
| 3 | **System software** | OS, web server, DBMS | Linux + Nginx + MySQL |
| 4 | **E-commerce software** | Catalogue, search, shopping cart, order management, CMS, mobile app | Shopify, Magento |
| 5 | **Security** | SSL/TLS, firewalls, PKI, antivirus, backups | HTTPS padlock |
| 6 | **Payment** | Payment gateway, bank tie-ups, UPI, wallets | Razorpay, PayU |
| 7 | **Logistics** | Warehouses, couriers, tracking, returns | Ekart, Delhivery |
| 8 | **Legal / policy** | IT Act, consumer rules, GST registration | [Unit 1](#u01-t-rules) |
| 9 | **Human resources** | Developers, admins, security team, support staff | – |
| 10 | **Customer support** | Call center, chat, e-mail | [Unit 5](#u05-t-callcenter) |

**Mnemonic: "Never Have Silly Errors; Secure Payments Lead Loyal Happy Customers"** → Network, Hardware, System software, E-com software, Security, Payment, Logistics, Legal, HR, Customer support.

> 📝 **Exam tip:** Say "**front-end** (website/app the customer sees) + **back-end** (servers, database, payment, logistics)". Draw the layered diagram, then explain each layer in one line.

---

<a id="u02-unit-2-15-mark-answer-skeleton-matches-c-9-of-2024-25"></a>
## Unit 2: 15-mark answer skeleton (matches C-9 of 2024-25)

| Part | Headings | Draw |
|---|---|---|
| (a) Define WAP + importance [2+3] | Full form, definition, WAP Forum 1997 → 5 importance points | Fig 2.3 (architecture) or Fig 2.4 (stack) |
| (b) Handheld devices [5] | Definition → types → features table → e-commerce uses → limitations | Fig 2.5 |
| (c) Infrastructure [5] | 7–10 requirements with one line each | Fig 2.8 |

Full answer: [PYQ 2024-25, Q9](#pyq-q9).

---

<a id="u02-likely-mcqs-unit-2"></a>
## Likely MCQs (Unit 2)

1. WAP stands for: (a) Wireless Access Point (b) Wireless Application Protocol (c) Web Application Protocol (d) Wide Area Protocol
2. The security layer of WAP is: (a) WSP (b) WTP (c) WTLS (d) WDP
3. WAP pages are written in: (a) HTML (b) XML (c) WML (d) SGML
4. A network open only to a company's employees is: (a) Internet (b) intranet (c) extranet (d) VAN
5. A supplier logging in to check a company's stock uses the company's: (a) intranet (b) extranet (c) LAN (d) PAN
6. WDP in WAP corresponds to which Internet protocol? (a) TCP (b) HTTP (c) UDP (d) IP
7. "Localisation" in m-commerce means: (a) local language (b) knowing the user's location (c) local server (d) local tax
8. The WAP Forum was founded in: (a) 1991 (b) 1997 (c) 2002 (d) 2007

<details><summary>Answers</summary>

1-b, 2-c, 3-c, 4-b, 5-b, 6-c, 7-b, 8-b
</details>

<a id="u02-pyqs-from-this-unit"></a>
## PYQs from this unit

| Question | Marks | Solution |
|---|---|---|
| What is full form of WAP? (A-XI) | 1 | [Solved](#pyq-q1) |
| Define WAP; its importance in e-commerce (C-9a) | 2+3 | [Solved](#pyq-q9) |
| What are handheld devices (C-9b) | 5 | [Solved](#pyq-q9) |
| Infrastructure requirement for e-commerce (C-9c) | 5 | [Solved](#pyq-q9) |


---

<a id="u03-start"></a>

<a id="u03-unit-3--business-models-of-e-commerce"></a>
# Unit 3 · Business Models of E-Commerce

[⬅ Unit 2](#u02-start) · [README](#readme-start) · [Next: Unit 4 ➡](#u04-start)

**Syllabus (2 L):** Model based on transaction type, model based on transaction party: B2B, B2C, C2B, C2C, e-governance.

**PYQ hits: 2 questions, 2 marks (2024-25): A-III (full form of C2B, C2C), A-XII (key element of a business model).** Short unit: learn the one-liners and the B2B/B2C table well.

| Topic | Tier | PYQ hits |
|---|---|---|
| [3.1 What is a business model + key elements](#u03-t-key-elements) | 🟠 | A-XII (2024-25) |
| [3.2 Models based on transaction type](#u03-t-transaction-type) | 🟢 | – |
| [3.3 Models based on transaction party: B2B, B2C, C2B, C2C](#u03-t-party) | 🟠 | A-III (2024-25) |
| [3.4 E-governance (G2C, G2B, G2G, G2E)](#u03-t-egov) | 🟢 | – |

<!-- fig 03_mindmap | Fig 3.1: Unit 3 mind map -->
![Fig 3.1: Unit 3 mind map](assets/03_mindmap.png)

*Fig 3.1: Unit 3 mind map*

<details><summary>Mermaid source (03_mindmap)</summary>

```mermaid
mindmap
  root((Unit 3 Business Models))
    Key elements
      Value proposition
      Revenue model
      Market and competition
    Transaction type
      Brokerage
      Advertising
      Merchant
      Subscription
      Affiliate
    Transaction party
      B2B
      B2C
      C2C
      C2B
    E-governance
      G2C
      G2B
      G2G
      G2E
```

</details>
<!-- /fig -->

---

<a id="u03-t-key-elements"></a>
<a id="u03-31-what-is-a-business-model-key-elements-"></a>
## 3.1 What is a business model? Key elements 🟠

> **Definition:** *A business model is the method by which a company creates value for customers and **earns money (revenue)**: what it sells, to whom, and how it makes a profit.*

**Kid version:** your lemonade stand's plan: what you sell (lemonade), to whom (thirsty kids), and how you make money (₹10 a glass).

<a id="u03-the-8-key-elements-laudon--traver"></a>
### The 8 key elements (Laudon & Traver)

| # | Element | Question it answers | Flipkart example |
|---|---|---|---|
| 1 | **Value proposition** | Why should a customer buy from you? | Huge choice, low price, fast delivery, easy returns |
| 2 | **Revenue model** | How will you earn money? | Seller commission, ads, Flipkart Plus |
| 3 | **Market opportunity** | How big is the market? | Hundreds of millions of online shoppers in India |
| 4 | **Competitive environment** | Who else is selling? | Amazon, Meesho, Reliance JioMart |
| 5 | **Competitive advantage** | What makes you better? | Ekart logistics, Big Billion Days |
| 6 | **Market strategy** | How will you reach customers? | Ads, sales events, app-first |
| 7 | **Organisational development** | What structure and staff do you need? | Tech, logistics, seller teams |
| 8 | **Management team** | Who will lead? | Experienced founders/managers |

**Mnemonic: "Very Rich Men Can Create Massive Online Malls"** = Value proposition, Revenue model, Market opportunity, Competitive environment, Competitive advantage, Market strategy, Organisational development, Management team.

**A-XII answer (1 mark):** *The key element of a business model is the **value proposition** (why customers buy) together with the **revenue model** (how the firm earns money).*

<a id="u03-revenue-models-5-main-ones"></a>
### Revenue models (5 main ones)

| Revenue model | How money comes | Example |
|---|---|---|
| **Advertising** | Sell ad space | Google, YouTube |
| **Subscription** | Pay monthly/yearly to access | Netflix, Amazon Prime |
| **Transaction fee / commission** | Fee per sale | OLX premium ads, Flipkart seller commission |
| **Sales** | Sell goods/services | Nykaa, Apple Store |
| **Affiliate** | Commission for sending customers | Bloggers' Amazon affiliate links |

---

<a id="u03-t-transaction-type"></a>
<a id="u03-32-business-models-based-on-transaction-type-"></a>
## 3.2 Business models based on transaction type 🟢

These are grouped by **how the transaction earns money** (the widely used classification of **Michael Rappa**).

![Fig 3.3: Business models based on transaction type](assets/03_transaction_type.png)

*Fig 3.3: Business models based on transaction type (Rappa). Draw 4–5 of these boxes in the exam.*

**Mnemonic: "Big Ads In My Mall Attract Customers Super Ultra"** = Brokerage, Advertising, Infomediary, Merchant, Manufacturer, Affiliate, Community, Subscription, Utility.

---

<a id="u03-t-party"></a>
<a id="u03-33-models-based-on-transaction-party-b2b-b2c-c2b-c2c-"></a>
## 3.3 Models based on transaction party: B2B, B2C, C2B, C2C 🟠

**A-III answer:** **C2B = Consumer-to-Business; C2C = Consumer-to-Consumer.**

![Fig 3.2: B2B, B2C, C2C, C2B](assets/03_party_models.png)

*Fig 3.2: Business models by transaction party. **Draw this 2×2 grid** in any "types of e-commerce" answer.*

| Model | Definition | Examples | Key features |
|---|---|---|---|
| **B2B** (Business-to-Business) | One business sells to another business | IndiaMART, Alibaba, Udaan, Tata Steel ↔ Tata Motors via EDI | Bulk orders, negotiated prices, long relationships, EDI/extranet, credit terms |
| **B2C** (Business-to-Consumer) | A business sells to individual consumers | Amazon, Flipkart, Nykaa, IRCTC | Small orders, fixed price, marketing heavy, cards/UPI |
| **C2C** (Consumer-to-Consumer) | Individuals sell to other individuals through a platform | OLX, Quikr, eBay | Platform earns fee/ads; trust issues; auctions/classifieds |
| **C2B** (Consumer-to-Business) | Individuals sell products, services or price offers to businesses | Freelancers on Upwork/Fiverr, Shutterstock contributors, influencers, Priceline "name your price" | Reverse flow of value; consumer sets terms |

**Other models to mention for extra marks:** **B2G** (business sells to government: GeM portal), **G2C / G2B / G2G** (e-governance), **B2E** (business to employees), **P2P** (peer-to-peer, e.g. UPI transfers), **B2B2C** (Flipkart connects brands to consumers).

<a id="u03-b2b-vs-b2c-the-most-likely-comparison"></a>
### B2B vs B2C (the most likely comparison)

| Point | B2B | B2C |
|---|---|---|
| Buyer | Company | Individual |
| Order size | Large, bulk | Small |
| Decision | Several people, slow, rational | One person, fast, often emotional |
| Price | Negotiated, contracts | Fixed list price, discounts |
| Relationship | Long-term | Often one-time |
| Payment | Credit, invoices, EDI | Card, UPI, COD |
| Technology | EDI, extranet, e-procurement | Website, app, cart |
| Share of total e-commerce value | Much larger | Smaller (but more visible) |
| Example | IndiaMART | Amazon.in |

> 📝 **Exam tip:** For "Explain types of e-commerce", write each model with **definition + 2 Indian examples + 1 feature** and draw Fig 3.2. Mention B2G/G2C at the end for extra marks.

<a id="u03--quick-check"></a>
### 🧠 Quick check
1. You sell your old bicycle on OLX. Which model?
2. A photographer sells photos to Shutterstock. Which model?

<details><summary>Answers</summary>

1. C2C. 2. C2B.
</details>

---

<a id="u03-t-egov"></a>
<a id="u03-34-e-governance-"></a>
## 3.4 E-governance 🟢

> **Definition:** *E-governance is the use of information and communication technology (ICT) by the government to deliver services, share information and interact with citizens, businesses and other government bodies, in a simple, fast and transparent way.*

**Goal: SMART government** = **S**imple, **M**oral, **A**ccountable, **R**esponsive, **T**ransparent.

![Fig 3.4: E-governance models](assets/03_egov.png)

*Fig 3.4: E-governance models (G2C, G2B, G2G, G2E)*

| Model | Meaning | Indian examples |
|---|---|---|
| **G2C** Government-to-Citizen | Services to people | DigiLocker, UMANG app, Passport Seva, income-tax e-filing, Aadhaar, IRCTC (govt-owned) |
| **G2B** Government-to-Business | Services/procurement with firms | **GeM** (Government e-Marketplace), GST portal, MCA21, e-tendering (CPPP) |
| **G2G** Government-to-Government | Between departments/states | PFMS, e-Courts, CCTNS (police network) |
| **G2E** Government-to-Employee | Services to govt staff | e-HRMS, online salary slips, pension portals |

**Stages of e-governance (Gartner model):** 1 **Information** (website) → 2 **Interaction** (download forms, e-mail) → 3 **Transaction** (pay tax, book online) → 4 **Transformation** (fully integrated, citizen-centric services).

**Benefits:** less corruption (no middlemen), 24×7 service, lower cost, transparency, faster delivery, rural reach. **Challenges:** digital divide, literacy, privacy/security, infrastructure gaps, resistance to change.

**Indian programmes:** National e-Governance Plan (**NeGP, 2006**) and **Digital India (2015)**.

---

<a id="u03-likely-mcqs-unit-3"></a>
## Likely MCQs (Unit 3)

1. OLX is an example of: (a) B2B (b) B2C (c) C2C (d) C2B
2. GeM (Government e-Marketplace) is mainly: (a) G2C (b) G2B/B2G (c) C2C (d) G2E
3. "Why should a customer buy from us?" is the: (a) revenue model (b) value proposition (c) market strategy (d) management team
4. Netflix's revenue model is: (a) advertising (b) subscription (c) affiliate (d) brokerage
5. A freelancer bidding on a company's project is: (a) B2B (b) C2B (c) C2C (d) G2C
6. The model that brings buyers and sellers together for a fee is: (a) merchant (b) brokerage (c) utility (d) community
7. DigiLocker is an example of: (a) G2G (b) G2B (c) G2C (d) B2B

<details><summary>Answers</summary>

1-c, 2-b, 3-b, 4-b, 5-b, 6-b, 7-c
</details>

<a id="u03-pyqs-from-this-unit"></a>
## PYQs from this unit

| Question | Marks | Solution |
|---|---|---|
| Full form of C2B and C2C (A-III) | 1 | [Solved](#pyq-q1) |
| Key element of a business model (A-XII) | 1 | [Solved](#pyq-q1) |


---

<a id="u04-start"></a>

<a id="u04-unit-4--e-strategy"></a>
# Unit 4 · E-Strategy

[⬅ Unit 3](#u03-start) · [README](#readme-start) · [Next: Unit 5 ➡](#u05-start)

**Syllabus (2 L):** Overview, strategic methods for developing e-commerce.

**PYQ hits: 1 question, 1 mark (2024-25): A-IV "Mention 1 strategy to improve your E-Commerce revenue."** Light unit: a 15-minute read.

| Topic | Tier | PYQ hits |
|---|---|---|
| [4.1 What is e-strategy](#u04-t-estrategy) | 🟠 | – |
| [4.2 Strategic methods for developing e-commerce](#u04-t-methods) | 🟠 | – |
| [4.3 Strategies to improve e-commerce revenue](#u04-t-revenue) | 🟠 | A-IV (2024-25) |

<!-- fig 04_mindmap | Fig 4.1: Unit 4 mind map -->
![Fig 4.1: Unit 4 mind map](assets/04_mindmap.png)

*Fig 4.1: Unit 4 mind map*

<details><summary>Mermaid source (04_mindmap)</summary>

```mermaid
mindmap
  root((Unit 4 E-Strategy))
    Overview
      Definition
      Why needed
      Pure play vs click and mortar
    Four phases
      Initiation
      Formulation
      Implementation
      Assessment
    Methods
      SWOT
      Porter five forces
      Value chain
      Scenario planning
      Cost benefit ROI
    Revenue strategies
      SEO and ads
      Upsell cross sell
      Loyalty subscription
```

</details>
<!-- /fig -->

---

<a id="u04-t-estrategy"></a>
<a id="u04-41-what-is-e-strategy-"></a>
## 4.1 What is e-strategy? 🟠

> **Definition:** *E-strategy is a long-term plan that describes how an organisation will use the Internet and digital technologies to reach its business goals, gain competitive advantage and serve customers better.*

**Kid version:** before going on a trip you plan where to go, how to travel, and how much to spend. E-strategy is that plan for taking a business online.

**Why it is needed:**
- The Internet changes competition fast; without a plan, money is wasted.
- It decides **what to sell online**, **to whom**, **through which channel** (website, app, marketplace) and **how to beat rivals**.
- It links IT spending to business goals (profit, market share, customer service).

**Strategic choices a firm makes:**

| Choice | Options | Example |
|---|---|---|
| Presence | **Pure-play** (only online) vs **click-and-mortar** (online + shops) | Nykaa started online; Croma is click-and-mortar |
| Competitive strategy (Porter) | **Cost leadership**, **differentiation**, **focus** (niche) | DMart Ready (low cost), Apple (differentiation), Lenskart (focus) |
| Timing | **First mover** vs **fast follower** | Flipkart (early mover) vs later entrants |
| Channel | Own website, marketplace, social commerce | Brands selling on Amazon and their own site |

---

<a id="u04-t-methods"></a>
<a id="u04-42-strategic-methods-for-developing-e-commerce-"></a>
## 4.2 Strategic methods for developing e-commerce 🟠

<a id="u04-the-four-phases-of-e-commerce-strategy-turban"></a>
### The four phases of e-commerce strategy (Turban)

<!-- fig 04_estrategy_steps | Fig 4.2: E-strategy development cycle -->
![Fig 4.2: E-strategy development cycle](assets/04_estrategy_steps.png)

*Fig 4.2: E-strategy development cycle*

<details><summary>Mermaid source (04_estrategy_steps)</summary>

```mermaid
flowchart LR
  A["1. Strategy INITIATION<br/>study the company, industry,<br/>competitors; set vision"] --> B["2. Strategy FORMULATION<br/>choose opportunities, business<br/>model, cost-benefit, risk plan"]
  B --> C["3. Strategy IMPLEMENTATION<br/>build site/app, hire, partner,<br/>project plan, launch"]
  C --> D["4. Strategy ASSESSMENT<br/>measure KPIs, compare with goals,<br/>fix or change"]
  D -->|"feedback: repeat the cycle"| A
```

</details>
<!-- /fig -->

**Mnemonic: "I Fly In Air"** = **I**nitiation, **F**ormulation, **I**mplementation, **A**ssessment.

<a id="u04-strategic-methods--tools-used"></a>
### Strategic methods / tools used

| Method | What it does | Example use |
|---|---|---|
| **SWOT analysis** | Lists internal Strengths & Weaknesses, external Opportunities & Threats | Should a grocery chain go online? |
| **Porter's five forces** | Rivalry, new entrants, substitutes, buyer power, supplier power | How the Internet raises buyer power |
| **Value chain analysis** | Find which activities (logistics, marketing, service) can be improved online | Moving customer service to chatbots |
| **Competitor analysis / benchmarking** | Compare with best rivals | Delivery time vs Amazon |
| **Scenario planning** | Imagine possible futures and prepare | "What if 5G makes video shopping normal?" |
| **Core competency analysis** | Focus on what you do best, outsource the rest | Outsource delivery to 3PL |
| **Cost-benefit / ROI analysis, business case** | Is the project worth the money? | Payback period of a new app |
| **Balanced scorecard** | Measure on 4 sides: financial, customer, internal process, learning | Track KPIs after launch |
| **Portfolio / application prioritisation** | Pick the projects with the most value and least risk | Which feature to build first |

![Fig 4.3: SWOT example](assets/04_swot.png)

*Fig 4.3: SWOT analysis of an online grocery start-up (example)*

> 📝 **Exam tip:** A 5-mark "strategic methods" answer = definition of e-strategy + **4 phases** (with Fig 4.2) + **3 tools** (SWOT, Porter, value chain) with one line each.

---

<a id="u04-t-revenue"></a>
<a id="u04-43-strategies-to-improve-e-commerce-revenue-"></a>
## 4.3 Strategies to improve e-commerce revenue 🟠

**A-IV answer (1 mark):** *One strategy is **personalised recommendations and cross-selling/upselling** (e.g. "frequently bought together" on Amazon), which raises the average order value.*

Other strategies (any one earns the mark; list 5–6 for a long answer):

| Strategy | How it raises revenue |
|---|---|
| **SEO / digital marketing** | More visitors from Google and social media |
| **Upselling & cross-selling** | Bigger orders ("customers also bought") |
| **Loyalty & subscription** programmes | Repeat buying (Amazon Prime, Flipkart Plus) |
| **Reduce cart abandonment** | Reminders, easy checkout, UPI, COD |
| **Mobile-first app** | Most Indian shoppers use phones |
| **Free shipping above a threshold** | Pushes order value up ("Add ₹99 more for free delivery") |
| **Dynamic pricing & flash sales** | Big Billion Days, Great Indian Festival |
| **Omnichannel / social commerce** | Sell on Instagram, WhatsApp, offline stores too |
| **Better reviews & trust** | Higher conversion rate |
| **Analytics (A/B testing)** | Find which page design sells more |

---

<a id="u04-likely-mcqs-unit-4"></a>
## Likely MCQs (Unit 4)

1. The first phase of e-commerce strategy (Turban) is: (a) implementation (b) initiation (c) assessment (d) formulation
2. A company that sells only online is: (a) brick-and-mortar (b) click-and-mortar (c) pure-play (d) franchise
3. SWOT's "O" and "T" are: (a) internal (b) external (c) financial (d) technical
4. Amazon Prime mainly raises revenue by: (a) loyalty/subscription (b) SEO (c) affiliate (d) auction
5. Which is NOT one of Porter's five forces? (a) buyer power (b) supplier power (c) government grants (d) threat of substitutes

<details><summary>Answers</summary>

1-b, 2-c, 3-b, 4-a, 5-c
</details>

<a id="u04-pyqs-from-this-unit"></a>
## PYQs from this unit

| Question | Marks | Solution |
|---|---|---|
| Mention 1 strategy to improve your e-commerce revenue (A-IV) | 1 | [Solved](#pyq-q1) |


---

<a id="u05-start"></a>

<a id="u05-unit-5--the-four-cs-convergence-collaborative-computing-content-management-call-center"></a>
# Unit 5 · The Four C's: Convergence, Collaborative Computing, Content Management, Call Center

[⬅ Unit 4](#u04-start) · [README](#readme-start) · [Next: Unit 6 ➡](#u06-start)

**Syllabus (6 L):** Convergence: technological advances, types, implications, convergence & e-commerce. Collaborative computing: collaborative product development, contrast with CAD, simultaneous collaboration, security. Content management: definition of content, authoring tools & content management, content partnership, repositories, convergence, providers, web traffic & traffic management, content marketing. Call center: definition, need, tasks handled, mode of operation, equipment, strengths & weaknesses, Customer Premises Equipment (CPE).

**PYQ hits: 2 questions, 6 marks (2024-25): A-V (what are the 4 C's), B-5 (call center: tasks, modes, equipment).** **The call center is the 🔴 part**; the other three C's are 🟢.

| Topic | Tier | PYQ hits |
|---|---|---|
| [5.1 The Four C's overview](#u05-t-fourcs) | 🔴 | A-V (2024-25) |
| [5.2 Convergence](#u05-t-convergence) | 🟢 | – |
| [5.3 Collaborative computing & product development](#u05-t-collab) | 🟢 | – |
| [5.4 Content management](#u05-t-content) | 🟢 | – |
| [5.5 Call center (+ CPE)](#u05-t-callcenter) | 🔴 | B-5 (2024-25) |

<!-- fig 05_mindmap | Fig 5.1: Unit 5 mind map -->
![Fig 5.1: Unit 5 mind map](assets/05_mindmap.png)

*Fig 5.1: Unit 5 mind map*

<details><summary>Mermaid source (05_mindmap)</summary>

```mermaid
mindmap
  root((Four Cs))
    Convergence
      Network
      Device
      Content
      Industry
    Collaborative computing
      Product development
      CAD vs CPD
      Simultaneous
      Security
    Content management
      CMS and authoring
      Repositories
      Traffic management
      Content marketing
    Call center
      Tasks
      Inbound outbound blended
      ACD IVR CTI PBX
      CPE
```

</details>
<!-- /fig -->

---

<a id="u05-t-fourcs"></a>
<a id="u05-51-the-four-cs-overview-"></a>
## 5.1 The Four C's overview 🔴

**A-V answer (1 mark):** *The 4 C's of e-commerce are **Convergence, Collaborative computing, Content management and Call center**.*

**Mnemonic: "Cool Cats Create Calls"** = Convergence, Collaborative computing, Content management, Call center.

![Fig 5.2: The Four C's](assets/05_four_cs.png)

*Fig 5.2: The Four C's of e-commerce, as listed in your syllabus*

> ⚠️ **Don't mix up:** marketing books have a *different* "4 C's" (**Customer value, Cost, Convenience, Communication**, Lauterborn's replacement for the 4 P's). In this paper, answer with the **syllabus** four. If you have time, add one line mentioning the marketing 4 C's too.

---

<a id="u05-t-convergence"></a>
<a id="u05-52-convergence-"></a>
## 5.2 Convergence 🟢

> **Definition:** *Convergence is the coming together of telecommunications, computing and media (content) technologies, so that voice, data and video travel over the same digital network and are used on the same devices.*

**Kid version:** earlier you needed a phone to talk, a TV to watch, a radio for songs, a camera for photos and a PC for e-mail. Now **one smartphone does all of it**. That is convergence.

![Fig 5.3: Convergence of telecom, computing and media](assets/05_convergence.png)

*Fig 5.3: Digital convergence of three industries*

<a id="u05-technological-advances-that-made-convergence-happen"></a>
### Technological advances that made convergence happen
- **Digitisation**: everything (voice, music, video) becomes 0s and 1s.
- **IP networks**: one protocol for voice (VoIP), TV (IPTV) and data.
- **Broadband, fibre, 4G/5G**: enough speed for video.
- **Compression** (MP3, MPEG/H.264): makes media small enough to send.
- **Smart devices and cloud**: powerful phones; data stored online.

<a id="u05-types-of-convergence"></a>
### Types of convergence

| Type | Meaning | Example |
|---|---|---|
| **Network / technological** | Voice, data, video on one network | VoIP, IPTV, Wi-Fi calling |
| **Device (terminal)** | One device does many jobs | Smartphone, smart TV |
| **Content (media)** | Same content on many platforms | Cricket match on TV + JioHotstar app |
| **Industry / market** | Companies cross into each other's business | Jio: telecom + streaming + JioMart |
| **Service** | Bundled services | "Triple play": phone + broadband + TV |

<a id="u05-implications-of-convergence"></a>
### Implications of convergence
- ✅ New business models and services; lower costs; more choice; anytime-anywhere access.
- ⚠️ Old regulators overlap (TRAI vs MIB), privacy and security worries, cut-throat competition, need for new skills.

<a id="u05-convergence-and-e-commerce"></a>
### Convergence and e-commerce
- Shop from **any screen**: phone, smart TV, voice assistant (Alexa shopping).
- **Social + payment + shopping** in one app (WhatsApp Pay, Instagram shops).
- **Rich media catalogues**: video demos, live-stream shopping.
- Lower cost of reaching customers through one IP network.

---

<a id="u05-t-collab"></a>
<a id="u05-53-collaborative-computing-"></a>
## 5.3 Collaborative computing 🟢

> **Definition:** *Collaborative computing is the use of networked computers and shared software (groupware) so that people in different places can work together on the same task, at the same time or at different times.*

| Type | Meaning | Tools |
|---|---|---|
| **Synchronous** (same time) | Everyone works live together | Video calls (Zoom, Teams), co-editing in Google Docs, shared whiteboard |
| **Asynchronous** (different times) | Work is passed along and saved | E-mail, shared drives, wikis, project boards (Jira, Trello) |

<a id="u05-collaborative-product-development-cpd"></a>
### Collaborative product development (CPD)

> *CPD means designers, engineers, suppliers and even customers in different locations design a product **together**, sharing one digital model over a network.*

<!-- fig 05_collab_product_dev | Fig 5.4: Collaborative product development flow -->
![Fig 5.4: Collaborative product development flow](assets/05_collab_product_dev.png)

*Fig 5.4: Collaborative product development flow*

<details><summary>Mermaid source (05_collab_product_dev)</summary>

```mermaid
flowchart LR
  D["Design team<br/>(India)"] --> R[("Shared CAD model +<br/>PDM / PLM repository<br/>version control")]
  E["Engineering team<br/>(Germany)"] --> R
  S["Supplier<br/>(parts maker)"] --> R
  R --> V["Review and<br/>simulation"]
  V --> A{"Approved?"}
  A -- "No: change request" --> R
  A -- Yes --> M["Release to<br/>manufacturing"]
```

</details>
<!-- /fig -->

**Real example:** the **Boeing 777** was the first airliner designed fully on computers (with CATIA). The **787** was designed with partners in many countries, all sharing one digital model.

<a id="u05-contrast-with-traditional-cad"></a>
### Contrast with traditional CAD

| Traditional CAD | Collaborative product development |
|---|---|
| One designer, one computer | Many people, many places |
| Files e-mailed or posted | One shared model in a repository |
| Work happens one step after another | **Concurrent engineering**: steps run in parallel |
| Version confusion | Version control, check-in/check-out |
| Slow feedback | Real-time review and mark-up |

<a id="u05-simultaneous-collaboration"></a>
### Simultaneous collaboration
Several users work on the **same document or design at the same moment**. Needs: **real-time sync**, **locking** (so two people don't overwrite each other), **change tracking**, **presence** (who's online), chat/voice.

<a id="u05-security-in-collaboration"></a>
### Security in collaboration
Designs are valuable **intellectual property**, so use: **access control** (role-based rights), **encryption/VPN**, **authentication**, **audit trails**, **digital rights management**, and **NDAs** with partners.

---

<a id="u05-t-content"></a>
<a id="u05-54-content-management-"></a>
## 5.4 Content management 🟢

> **Definition of content:** *Content is any information published for users: text, images, audio, video, product descriptions, prices, reviews, blogs.*
>
> **Content management:** *the process (and software, a **CMS**) for **creating, storing, organising, publishing, updating and removing** digital content on websites and apps.*

<!-- fig 05_content_lifecycle | Fig 5.5: Content management lifecycle -->
![Fig 5.5: Content management lifecycle](assets/05_content_lifecycle.png)

*Fig 5.5: Content management lifecycle*

<details><summary>Mermaid source (05_content_lifecycle)</summary>

```mermaid
flowchart LR
  A["1. Create / author<br/>authoring tools"] --> B["2. Review and approve<br/>workflow"]
  B --> C["3. Store<br/>repository + metadata"]
  C --> D["4. Publish<br/>web, app, social"]
  D --> E["5. Update / manage<br/>versions, analytics"]
  E --> F["6. Archive or remove"]
  E -. "reuse content" .-> A
```

</details>
<!-- /fig -->

| Term | Meaning | Example |
|---|---|---|
| **Authoring tools** | Software to create content | MS Word, Adobe Dreamweaver, Photoshop, Premiere, Canva |
| **CMS** | Manages and publishes content without heavy coding | WordPress, Drupal, Joomla, Shopify admin |
| **Content partnership** | Firms share or license content to each other (**syndication**, co-branding) | News portals carrying PTI/Reuters feeds |
| **Content repository** | Central store of all content with version control and metadata (**DAM**: digital asset management) | Product image library of a retailer |
| **Content convergence** | Create once, publish everywhere (web, app, TV, print) | Same product video on site, YouTube, Instagram |
| **Content providers** | Organisations that create/supply content | Reuters, PTI, Getty Images, film studios |
| **Web traffic** | Number of visitors and data flowing to a site (visits, page views, bounce rate) | Google Analytics reports |
| **Traffic management** | Handling heavy load so the site stays fast: **load balancing, CDN, caching, auto-scaling cloud, queueing** | IRCTC Tatkal hour; Big Billion Days |
| **Content marketing** | Attract customers with useful content (blogs, videos, guides), not direct ads | Nykaa make-up tutorials, Zomato's social posts |

---

<a id="u05-t-callcenter"></a>
<a id="u05-55-call-center-"></a>
## 5.5 Call center 🔴

**PYQ hit: B-5 "Discuss about a call center with respect to tasks handled, mode of operation and equipment required." (5 marks)**

> **Definition:** *A call center is a centralised office where trained agents, supported by telephone and computer systems, handle a large volume of customer calls, both incoming (inbound) and outgoing (outbound), for support, sales and service.* When e-mail, chat and social media are also handled, it is called a **contact center**.

**Kid version:** a big room full of helpers with headsets. When you call your bank's 1800 number, a machine asks you to "press 1", then a free helper picks up, and their computer already shows your account.

<a id="u05-need-for-a-call-center-in-e-commerce"></a>
### Need for a call center in e-commerce
- Online shoppers can't meet anyone, so they need a **human voice** for problems (refunds, failed payments, late delivery).
- **24×7 support** across time zones.
- Builds **trust and loyalty** (CRM).
- **Sales**: telemarketing, upselling.
- Collects **feedback** to improve products.
- Cheaper than many local branches (economies of scale).

<a id="u05-tasks-handled"></a>
### Tasks handled

| Task | Example |
|---|---|
| Customer queries & information | "Where is my order?" |
| Complaint handling | Damaged item, refund delay |
| Order taking / bookings / reservations | Booking tickets, ordering by phone |
| Technical help desk | Internet or app not working |
| Telemarketing & sales | Offering credit cards, insurance |
| Payment collection / reminders | EMI due reminders |
| Surveys & feedback | "Rate our service" |
| Account services | Card blocking, address change |

**Mnemonic for tasks: "QC-OTT-PSA"** → Queries, Complaints, Orders, Tech help, Telemarketing, Payments, Surveys, Account services.

<a id="u05-modes-of-operation"></a>
### Modes of operation

| Mode | Who starts the call | Used for | Key equipment |
|---|---|---|---|
| **Inbound** | Customer calls in | Help-lines, support, orders | ACD, IVR, toll-free numbers |
| **Outbound** | Agent calls the customer | Telemarketing, collections, surveys | **Predictive / auto dialer** |
| **Blended** | Both, same agents | Busy-hour balancing | Smart ACD + dialer |

Other ways to describe operation: **in-house vs outsourced (BPO)**, **onshore vs offshore**, **24×7 shifts**, **cloud / virtual (work-from-home) call centers**.

<a id="u05-equipment-required"></a>
### Equipment required

![Fig 5.6: Call center architecture](assets/05_call_center.png)

*Fig 5.6: Call center architecture with CPE (EPABX/PBX), IVR, ACD, CTI and CRM. **Draw this** for B-5.*

| Equipment | Full form / job |
|---|---|
| **EPABX / PBX** | (Electronic) Private Automatic Branch Exchange: the call center's own telephone switch |
| **ACD** | **Automatic Call Distributor**: puts calls in a queue and sends each to the next free or best-skilled agent |
| **IVR** | **Interactive Voice Response**: recorded menu ("press 1 for balance"); customers serve themselves |
| **CTI** | **Computer Telephony Integration**: links phone and computer, so the customer's details "pop up" on screen |
| **Predictive / auto dialer** | Dials many numbers automatically and connects answered calls to agents (outbound) |
| **Agent workstation** | PC + **headset** + CRM software |
| **CRM software & database** | Customer history, tickets (e.g. Salesforce, Zoho) |
| **Call recorder / voice logger** | Records calls for quality and legal proof |
| **Workforce management (WFM) & supervisor dashboard** | Shift planning, live monitoring, call statistics |
| **Network links** | Leased lines, ISDN/PRI, SIP trunks, VoIP |
| **UPS / power backup** | Keeps the center running |

**Mnemonic for equipment: "PAICS"** (say "pikes") → **P**BX, **A**CD, **I**VR, **C**TI, **S**oftware (CRM) + headsets & dialers.

<a id="u05-customer-premises-equipment-cpe"></a>
### Customer Premises Equipment (CPE)

> **Definition:** *CPE is any telecom equipment that is located at the customer's (subscriber's) own premises and connected to the telecom operator's network at the demarcation point.*

- Examples: telephones, **PBX/EPABX**, key telephone systems, modems, routers, set-top boxes, fax machines.
- In a call center, the **PBX, ACD and IVR boxes installed in the center's own building** are CPE. The alternative is **hosted / cloud** call-center equipment kept at the operator's or vendor's site.
- CPE gives **more control and customisation**, but needs **capital cost and maintenance**; hosted needs less upfront money.

<a id="u05-strengths--weaknesses"></a>
### Strengths & weaknesses

| Strengths ✅ | Weaknesses ⚠️ |
|---|---|
| Centralised, consistent service | Long waits and confusing IVR menus |
| 24×7 availability | High agent stress and **attrition** |
| Economies of scale; lower cost per call | Scripted, impersonal talk |
| Customer data for CRM and sales | Costly setup (equipment, training) |
| Generates sales (telemarketing) | Data security and privacy risk |
| Creates jobs (India's BPO industry) | Unwanted outbound calls annoy people (DND rules) |
| Multilingual support | Language/accent problems in offshore centers |

> 📝 **Exam tip:** B-5 asks for exactly three things: **tasks, mode of operation, equipment**. Use those three as headings, add a one-line definition on top and the architecture diagram. That is a full 5/5.

---

<a id="u05-likely-mcqs-unit-5"></a>
## Likely MCQs (Unit 5)

1. The device that routes incoming calls to free agents is: (a) IVR (b) ACD (c) CTI (d) modem
2. "Press 1 for English" is handled by: (a) ACD (b) IVR (c) PBX (d) CRM
3. The screen pop of customer details is due to: (a) CTI (b) ACD (c) IVR (d) UPS
4. A PBX installed in the call center's own building is an example of: (a) CPE (b) VAN (c) DMZ (d) EDI
5. Telemarketing calls are an example of: (a) inbound (b) outbound (c) blended (d) IVR
6. A smartphone doing calls, TV, payments and photos shows: (a) device convergence (b) content marketing (c) EDI (d) collaboration
7. WordPress is an example of a: (a) CMS (b) CAD tool (c) ACD (d) firewall
8. Sharing a news agency's feed on a portal is: (a) content partnership/syndication (b) phishing (c) CPE (d) EAI

<details><summary>Answers</summary>

1-b, 2-b, 3-a, 4-a, 5-b, 6-a, 7-a, 8-a
</details>

<a id="u05-pyqs-from-this-unit"></a>
## PYQs from this unit

| Question | Marks | Solution |
|---|---|---|
| What are the 4 C's in e-commerce (A-V) | 1 | [Solved](#pyq-q1) |
| Call center: tasks, mode of operation, equipment (B-5) | 5 | [Solved](#pyq-q5) |


---

<a id="u06-start"></a>

<a id="u06-unit-6--supply-chain-management-scm"></a>
# Unit 6 · Supply Chain Management (SCM)

[⬅ Unit 5](#u05-start) · [README](#readme-start) · [Next: Unit 7 ➡](#u07-start)

**Syllabus (3 L):** E-logistics, supply chain portal, supply chain planning tools (SCP tools), supply chain execution (SCE), SCE framework, Internet's effect on supply chain power.

**PYQ hits: 2 questions, 6 marks (2024-25): A-VI (what is SCM), B-3 (challenges in SCM).**

| Topic | Tier | PYQ hits |
|---|---|---|
| [6.1 What is SCM (three flows)](#u06-t-scm) | 🔴 | A-VI (2024-25) |
| [6.2 Challenges in SCM](#u06-t-challenges) | 🔴 | B-3 (2024-25) |
| [6.3 E-logistics](#u06-t-elogistics) | 🟢 | – |
| [6.4 Supply chain portal](#u06-t-portal) | 🟢 | – |
| [6.5 SCP tools vs SCE, SCE framework](#u06-t-scp) | 🟢 | – |
| [6.6 Internet's effect on supply chain power](#u06-t-internet-power) | 🟢 | – |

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

<a id="u06-t-scm"></a>
<a id="u06-61-what-is-supply-chain-management-"></a>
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

<a id="u06-t-challenges"></a>
<a id="u06-62-challenges-in-supply-chain-management-"></a>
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

<a id="u06-t-elogistics"></a>
<a id="u06-63-e-logistics-"></a>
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

<a id="u06-t-portal"></a>
<a id="u06-64-supply-chain-portal-"></a>
## 6.4 Supply chain portal 🟢

> **Definition:** *A supply chain portal is a secure, web-based single point of access (usually an extranet) through which a company and its suppliers, distributors and logistics partners share information and carry out transactions.*

![Fig 6.5: Supply chain portal](assets/06_sc_portal.png)

*Fig 6.5: Supply chain portal connecting all partners*

- **Shared items:** purchase orders, forecasts, inventory levels, ASN (advance shipping notice), invoices, payment status, catalogues, performance scorecards.
- **Types:** **supplier portal** (buy side), **customer/dealer portal** (sell side), **logistics portal**.
- **Benefits:** real-time visibility, less paper and phone calls, faster cycle times, fewer errors, better collaboration.
- **Examples:** Walmart's **Retail Link** (suppliers see store-level sales); **SAP Ariba Network**.

---

<a id="u06-t-scp"></a>
<a id="u06-65-supply-chain-planning-scp-tools-vs-supply-chain-execution-sce-"></a>
## 6.5 Supply chain planning (SCP) tools vs supply chain execution (SCE) 🟢

> - **SCP tools:** *software that decides **what, how much, where and when** to buy, make, store and ship, using forecasts and optimisation.*
> - **SCE:** *software and processes that **carry out the plan day to day**: process orders, run warehouses, ship goods, track them and handle returns.*

**Kid version:** SCP is writing the **timetable** for a school trip; SCE is actually **driving the bus** on that timetable.

<a id="u06-scp-tools-planning"></a>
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

<a id="u06-sce-framework"></a>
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

<a id="u06-scp-vs-sce"></a>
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

<a id="u06-t-internet-power"></a>
<a id="u06-66-internets-effect-on-supply-chain-power-"></a>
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

<a id="u06-likely-mcqs-unit-6"></a>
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

<a id="u06-pyqs-from-this-unit"></a>
## PYQs from this unit

| Question | Marks | Solution |
|---|---|---|
| What is supply chain management (A-VI) | 1 | [Solved](#pyq-q1) |
| Challenges in supply chain management (B-3) | 5 | [Solved](#pyq-q3) |


---

<a id="u07-start"></a>

<a id="u07-unit-7--e-payment-mechanisms"></a>
# Unit 7 · E-Payment Mechanisms

[⬅ Unit 6](#u06-start) · [README](#readme-start) · [Next: Unit 8 ➡](#u08-start)

**Syllabus (1 L):** Payment through card system, e-cheque, e-cash, e-payment threats & protections.

**PYQ hits: 5 questions, 26 marks (2024-25): A-VII (e-cheque), B-4 (SET), B-6 (EFT), C-7a (e-cash flow, 8), C-7b (risks in e-payment, 7).**
🔴🔴 **Only 1 lecture hour in the syllabus, but the most marks in the paper.** Best return for your time: learn this unit first.

| Topic | Tier | PYQ hits |
|---|---|---|
| [7.1 E-payment basics & types](#u07-t-basics) | 🔴 | – (base for all) |
| [7.2 Payment through card system](#u07-t-card) | 🔴 | links to B-4 |
| [7.3 SET: Secure Electronic Transaction](#u07-t-set) | 🔴 | B-4 (2024-25) |
| [7.4 E-cheque](#u07-t-echeque) | 🟠 | A-VII (2024-25) |
| [7.5 E-cash (transaction flow)](#u07-t-ecash) | 🔴 | C-7a, 8 marks (2024-25) |
| [7.6 EFT: Electronic Funds Transfer (NEFT, RTGS, IMPS, UPI)](#u07-t-eft) | 🔴 | B-6 (2024-25) |
| [7.7 E-payment threats/risks & protections](#u07-t-threats) | 🔴 | C-7b, 7 marks (2024-25) |

<!-- fig 07_mindmap | Fig 7.1: Unit 7 mind map -->
![Fig 7.1: Unit 7 mind map](assets/07_mindmap.png)

*Fig 7.1: Unit 7 mind map*

<details><summary>Mermaid source (07_mindmap)</summary>

```mermaid
mindmap
  root((Unit 7 E-Payment))
    Cards
      Credit debit
      Smart card
      Issuer acquirer network
      SET dual signature
    E-cheque
      Digital signature
      Endorse and clear
    E-cash
      Blind signature
      Double spending check
      Anonymity
    EFT
      NEFT RTGS IMPS
      UPI
    Threats
      Fraud phishing
      Hacking MITM
      Protections
```

</details>
<!-- /fig -->

---

<a id="u07-t-basics"></a>
<a id="u07-71-e-payment-basics-"></a>
## 7.1 E-payment basics 🔴

> **Definition:** *An electronic payment system (EPS) is a way of paying for goods and services through electronic means (cards, e-cash, e-cheques, fund transfers, wallets, UPI) instead of cash or paper cheques.*

**Kid version:** instead of giving coins to the shopkeeper, your phone tells your bank "send ₹100 to the shop", and the bank does it in seconds.

<a id="u07-types-of-e-payment"></a>
### Types of e-payment

| Type | Idea | Example |
|---|---|---|
| **Card-based** | Credit, debit, prepaid, smart cards | Visa, Mastercard, RuPay |
| **E-cash / digital cash** | Digital "coins" stored in a wallet | DigiCash (1990s), e-Rupee CBDC (2022 pilot) |
| **E-cheque** | Electronic version of a paper cheque | FSTC eCheck, NI Act "cheque in electronic form" |
| **EFT** | Account-to-account transfer | NEFT, RTGS, IMPS |
| **Mobile / UPI** | Instant transfer via phone + VPA | PhonePe, Google Pay, Paytm, BHIM |
| **E-wallet** | Prepaid stored value in an app | Paytm wallet, Amazon Pay balance |
| **Net banking** | Pay from the bank's own website | SBI, HDFC net banking |
| **Micropayments** | Very small amounts | In-game purchases |

<a id="u07-properties-a-good-e-payment-system-needs"></a>
### Properties a good e-payment system needs
**Security · anonymity/privacy (where needed) · acceptability · convertibility · efficiency (low cost) · flexibility · reliability · scalability · ease of use**.
**Mnemonic: "SAFE CARE"** → Security, Anonymity, Flexibility, Efficiency, Convertibility, Acceptability, Reliability, Ease of use.

![Fig 7.10: Indian e-payment milestones](assets/07_india_epayment_timeline.png)

*Fig 7.10: Electronic payment milestones in India (useful for examples)*

---

<a id="u07-t-card"></a>
<a id="u07-72-payment-through-card-system-"></a>
## 7.2 Payment through card system 🔴

> **Definition:** *A payment card is a plastic or virtual card issued by a bank that lets its holder pay a merchant electronically. The card network moves the money from the cardholder's bank (issuer) to the merchant's bank (acquirer).*

| Card | Pay when? | Note |
|---|---|---|
| **Credit card** | Later (bank gives credit, bill monthly) | Interest if unpaid |
| **Debit card** | Now (money taken from account) | Linked to savings account |
| **Charge card** | Full bill every month, no revolving credit | Amex (traditionally) |
| **Prepaid card** | Load money first | Gift cards, travel cards |
| **Smart card** | Has a **chip** storing data/value | EMV chip cards, Mondex (old e-cash card) |

<a id="u07-parties-in-a-card-payment"></a>
### Parties in a card payment

| Party | Role |
|---|---|
| **Cardholder** | Customer who pays |
| **Merchant** | Shop that sells |
| **Issuer (issuing bank)** | Customer's bank, gives the card and approves |
| **Acquirer (acquiring bank)** | Merchant's bank, receives the money |
| **Card network / association** | Visa, Mastercard, RuPay, Amex: connects issuers and acquirers |
| **Payment gateway** | Online "card machine" that passes card details securely (Razorpay, PayU, CCAvenue) |

<!-- fig 07_card_payment | Fig 7.2: Online card payment sequence -->
![Fig 7.2: Online card payment sequence](assets/07_card_payment.png)

*Fig 7.2: Online card payment sequence*

<details><summary>Mermaid source (07_card_payment)</summary>

```mermaid
sequenceDiagram
  autonumber
  participant C as Customer (cardholder)
  participant M as Merchant website
  participant G as Payment gateway
  participant A as Acquirer (merchant's bank)
  participant N as Card network (Visa / RuPay)
  participant I as Issuer (customer's bank)
  C->>M: Checkout, enter card details
  M->>G: Send encrypted card data + amount
  G->>A: Authorisation request
  A->>N: Forward request
  N->>I: Forward to card's bank
  I->>C: OTP / 3-D Secure check
  C->>I: Enter OTP
  I-->>N: Approved (funds blocked)
  N-->>A: Approved
  A-->>G: Approved
  G-->>M: Payment success
  M-->>C: Order confirmed
  Note over A,I: Later: clearing and settlement. Issuer pays acquirer, merchant gets money minus MDR fee
```

</details>
<!-- /fig -->

**3 stages:** **Authorisation** (is the card valid? enough money?) → **Clearing** (exchange transaction details) → **Settlement** (money actually moves).

**Security measures:** CVV, **OTP / 3-D Secure** (Verified by Visa, Mastercard Identity Check), EMV chip, **tokenisation** (card number replaced by a token, mandated by RBI from Oct 2022), **PCI-DSS** standard for merchants, SSL/TLS.

---

<a id="u07-t-set"></a>
<a id="u07-73-set-secure-electronic-transaction-"></a>
## 7.3 SET: Secure Electronic Transaction 🔴

**PYQ hit: B-4 "Discuss about secure Electronic transaction." (5 marks)**

> **Definition:** *SET (Secure Electronic Transaction) is an open encryption and security specification, developed by **Visa and MasterCard in 1996** (with IBM, Microsoft, Netscape, RSA, VeriSign and others), to protect **credit-card transactions over the Internet**, using digital certificates, digital signatures and a **dual signature**.*

**Kid version:** you give the shop a **sealed envelope for the bank** (your card number) and an **open letter for the shop** (your order), stapled together with one signature. The shop can't open the bank envelope, and the bank can't read your shopping list, but both know they belong together.

<a id="u07-participants"></a>
### Participants
**Cardholder · Merchant · Issuer · Acquirer · Payment gateway · Certification Authority (CA)**.
**Mnemonic: "CMI-AGC"**: "**C**ats **M**ake **I**ce-cream **A**t **G**ood **C**afés".

<a id="u07-services--features"></a>
### Services / features
1. **Confidentiality** of payment and order information (**encryption**, DES).
2. **Integrity** of data (**RSA digital signatures + SHA-1 hashes**).
3. **Cardholder authentication** (X.509 v3 **digital certificates**).
4. **Merchant authentication** (merchant certificate).
5. **Dual signature**: merchant can't see the card number; bank can't see the order.
6. Works over any network; does not depend on SSL.

<a id="u07-set-transaction-flow"></a>
### SET transaction flow

<!-- fig 07_set_flow | Fig 7.3: SET transaction flow -->
![Fig 7.3: SET transaction flow](assets/07_set_flow.png)

*Fig 7.3: SET transaction flow*

<details><summary>Mermaid source (07_set_flow)</summary>

```mermaid
sequenceDiagram
  autonumber
  participant CA as Certificate Authority
  participant C as Cardholder (wallet)
  participant M as Merchant
  participant PG as Payment gateway
  participant B as Issuer / Acquirer banks
  CA-->>C: Cardholder certificate
  CA-->>M: Merchant certificates
  C->>M: Purchase initiate request
  M-->>C: Merchant + gateway certificates
  C->>M: OI + encrypted PI + dual signature
  Note over M: Merchant verifies DS on OI, cannot read PI
  M->>PG: Authorisation request (forwards encrypted PI)
  PG->>B: Check card and funds
  B-->>PG: Approved
  PG-->>M: Authorisation response
  M-->>C: Purchase response (order confirmed)
  M->>PG: Capture request (claim the money)
  PG-->>M: Capture response
```

</details>
<!-- /fig -->

**In words (steps to write):**
1. Customer and merchant get **digital certificates** from a CA.
2. Customer places the order; merchant sends its certificate (and the gateway's).
3. Customer sends **Order Info (OI)** for the merchant + **Payment Info (PI)** encrypted for the **payment gateway**, joined by a **dual signature**.
4. Merchant verifies the order, then asks the **payment gateway for authorisation**.
5. Gateway checks with the issuer through the card network; sends approval.
6. Merchant confirms the order and ships.
7. Merchant sends a **capture request** to get paid.

<a id="u07-dual-signature-the-star-of-set"></a>
### Dual signature (the star of SET)

![Fig 7.5: SET dual signature](assets/07_dual_signature.png)

*Fig 7.5: Creating the SET dual signature. **Draw this** for any SET question.*

**DS = E<sub>KRc</sub> [ H( H(PI) ∥ H(OI) ) ]**: hash PI, hash OI, join them, hash again, encrypt with the customer's private key.
- **Merchant** gets OI, PIMD, DS → checks the signature **without seeing card data**.
- **Bank** gets PI, OIMD, DS → checks the signature **without seeing what was bought**.

<a id="u07-why-set-failed-in-practice"></a>
### Why SET failed in practice
Complex, slow, needed special **wallet software and certificates for every customer**, costly for merchants. Replaced by **SSL/TLS + 3-D Secure** (OTP) and tokenisation, but SET's ideas (certificates, dual signature) remain textbook favourites.

> 📝 **Exam tip:** Keywords that earn marks: **Visa & MasterCard 1996**, **participants**, **confidentiality, integrity, authentication**, **digital certificates**, **dual signature (PI, OI)**, **payment gateway**.

---

<a id="u07-t-echeque"></a>
<a id="u07-74-e-cheque-"></a>
## 7.4 E-cheque 🟠

**PYQ hit: A-VII "What is e-cheque?" (1 mark)**

> **A-VII answer:** *An **e-cheque** is the electronic version of a paper cheque: a digital document containing the payer's account, payee, amount and date, **signed with the payer's digital signature**, sent online and cleared through the banking system.*

**Background:** developed by the US **FSTC** (Financial Services Technology Consortium) as eCheck; first used by the US Treasury in the late 1990s. In India the **Negotiable Instruments Act** (amended 2002) recognises a **"cheque in electronic form"**, and the **Cheque Truncation System (CTS)** clears cheques by image.

<!-- fig 07_echeque | Fig 7.6: E-cheque flow -->
![Fig 7.6: E-cheque flow](assets/07_echeque.png)

*Fig 7.6: E-cheque flow*

<details><summary>Mermaid source (07_echeque)</summary>

```mermaid
sequenceDiagram
  autonumber
  participant P as Payer (buyer)
  participant Q as Payee (seller)
  participant PB as Payee's bank
  participant CH as Clearing house (ACH)
  participant YB as Payer's bank
  Note over P: Write e-cheque, sign with private key + attach certificate
  P->>Q: Send e-cheque (e-mail / web)
  Note over Q: Verify signature, endorse with own digital signature
  Q->>PB: Deposit endorsed e-cheque
  PB->>CH: Send for clearing
  CH->>YB: Present e-cheque
  Note over YB: Verify signatures, check funds, debit payer
  YB-->>CH: Settle amount
  CH-->>PB: Funds
  PB-->>Q: Credit payee account
```

</details>
<!-- /fig -->

| Advantages | Disadvantages |
|---|---|
| Works like a familiar paper cheque; legally valid | Both parties need digital certificates |
| Secure: digital signature + encryption | Not instant (clearing takes time) |
| Cheap to process; no printing, posting | Low adoption by small users |
| Good for **large B2B payments** | Needs Internet and software |
| Audit trail of every step | Risk if private key is stolen |

---

<a id="u07-t-ecash"></a>
<a id="u07-75-e-cash-electronic-cash-"></a>
## 7.5 E-cash (electronic cash) 🔴

**PYQ hit: C-7a "What are the steps involved during transaction flow in e-cash system." (8 marks)**

> **Definition:** *E-cash is a digital form of money: a set of bank-signed digital "coins", each with a unique serial number, stored in an electronic wallet and used to pay online, while keeping the buyer **anonymous** like real cash.*

**Kid version:** you swap ₹500 from your bank account for 5 digital "₹100 coins". The bank stamps each coin with its secret seal. You give coins to a shop; the shop checks the seal and asks the bank, "Has this coin been used before?" If not, the shop gets the money.

**Inventor:** **David Chaum**, through his company **DigiCash** (1990s), using **blind signatures**. Modern relative: the RBI's **e-Rupee (CBDC)**, piloted from Dec 2022.

<a id="u07-properties-of-e-cash"></a>
### Properties of e-cash
**Monetary value · interoperability · retrievability · security**, plus **anonymity, untraceability, double-spending prevention, divisibility, transferability, portability**.

<a id="u07-transaction-flow-the-8-mark-answer"></a>
### Transaction flow (the 8-mark answer)

<!-- fig 07_ecash_flow | Fig 7.7: E-cash transaction flow (online e-cash with blind signature) -->
![Fig 7.7: E-cash transaction flow (online e-cash with blind signature)](assets/07_ecash_flow.png)

*Fig 7.7: E-cash transaction flow (online e-cash with blind signature)*

<details><summary>Mermaid source (07_ecash_flow)</summary>

```mermaid
sequenceDiagram
  autonumber
  participant C as Customer (e-wallet)
  participant B as E-cash bank (mint)
  participant M as Merchant
  C->>B: Open account, get wallet software and bank public key
  Note over C: Create coins with random serial numbers, then BLIND them
  C->>B: Withdrawal request with blinded coins
  Note over B: Sign blinded coins with private key, debit customer account
  B-->>C: Return signed blinded coins
  Note over C: UNBLIND: coins now carry a valid bank signature, store in wallet
  C->>M: Pay: send coins (encrypted) for the purchase
  Note over M: Verify bank signature with bank public key
  M->>B: Deposit coins
  Note over B: Check serial numbers in spent-coin database (double spending?)
  B-->>M: Valid: credit merchant account, mark coins spent
  M-->>C: Deliver goods / receipt
```

</details>
<!-- /fig -->

**Steps in words (write these numbered):**
1. **Account & software:** the customer opens an account with an e-cash bank and installs e-wallet software (the "cyber-wallet").
2. **Coin creation:** the wallet creates digital coins, each with a **random serial number** and value.
3. **Blinding:** the coins are "blinded" (multiplied by a secret random number) so the bank **cannot see the serial numbers**.
4. **Withdrawal & signing:** the bank **signs** the blinded coins with its **private key** (one key per denomination) and **debits** the customer's account.
5. **Unblinding & storage:** the customer removes the blinding factor; the coins now carry a valid bank signature and are stored in the wallet.
6. **Payment:** the customer sends coins to the merchant (encrypted).
7. **Verification:** the merchant checks the bank's signature using the bank's **public key**.
8. **Deposit & double-spending check:** the merchant sends the coins to the bank. The bank checks the serial numbers against its **database of spent coins**. If they are new, it **credits the merchant** and records them as spent. If already used, it rejects them.
9. **Delivery:** the merchant delivers the goods and a receipt.

**Blind signature in one line (RSA):** customer sends m′ = m·rᵉ mod n → bank signs s′ = (m′)ᵈ = mᵈ·r mod n → customer divides by r → s = mᵈ mod n, the bank's signature on m, though the bank **never saw m**. This gives **anonymity**.

<a id="u07-online-vs-offline-e-cash"></a>
### Online vs offline e-cash

| Online e-cash | Offline e-cash |
|---|---|
| Merchant checks with bank **during** the sale | Check happens **later** |
| Double spending caught immediately | Double spending caught later; the cheater's identity is revealed (cryptographic trick) |
| Example: DigiCash eCash | Example: Mondex smart card |

<a id="u07-e-cash-vs-e-cheque-likely-comparison"></a>
### E-cash vs e-cheque (likely comparison)

| Point | E-cash | E-cheque |
|---|---|---|
| Like | Paper money (coins) | Paper cheque |
| Anonymity | Yes (blind signatures) | No: payer identified |
| Payment size | Small / micro | Large, B2B |
| Speed | Instant (online check) | Needs clearing |
| Security tool | Bank's blind signature, serial-number check | Payer's digital signature, certificate |
| Main risk | Double spending, money laundering | Key theft, forged endorsement |

---

<a id="u07-t-eft"></a>
<a id="u07-76-eft-electronic-funds-transfer-"></a>
## 7.6 EFT: Electronic Funds Transfer 🔴

**PYQ hit: B-6 "Discuss about electronic funds transfer." (5 marks)**

> **Definition:** *Electronic Funds Transfer (EFT) is the movement of money from one bank account to another through computer and communication networks, without paper money or cheques.*

<a id="u07-types-of-eft"></a>
### Types of EFT

| Type | Meaning | Example |
|---|---|---|
| **Direct deposit (credit)** | Employer pays salary straight into accounts | Salary via NEFT/NACH |
| **Direct debit / auto-debit** | Bills pulled from your account on a mandate | NACH/ECS for EMI, SIP |
| **Wire transfer** | Large, fast transfers, incl. international | RTGS, SWIFT |
| **ATM / POS transfers** | Card-based | Debit card swipe |
| **Online / mobile banking** | Customer-initiated transfers | NEFT, IMPS, UPI |

<a id="u07-indian-eft-systems"></a>
### Indian EFT systems

| System | Run by | Speed | Limit (typical) | Timing |
|---|---|---|---|---|
| **NEFT** (National Electronic Funds Transfer, 2005) | RBI | Half-hourly **batches** (deferred net settlement) | No minimum, no maximum | **24×7** since Dec 2019 |
| **RTGS** (Real Time Gross Settlement, 2004) | RBI | **Real time**, one by one | Minimum **₹2 lakh** | **24×7** since Dec 2020 |
| **IMPS** (Immediate Payment Service, 2010) | NPCI | Instant | Up to ₹5 lakh | 24×7 |
| **UPI** (Unified Payments Interface, 2016) | NPCI | Instant, via **VPA** (name@bank) / QR | Generally ₹1 lakh per transaction (higher for some categories) | 24×7 |
| **NACH** | NPCI | Bulk debit/credit | – | Bulk/recurring |

<!-- fig 07_eft_flow | Fig 7.8: How an EFT (NEFT / UPI) moves money -->
![Fig 7.8: How an EFT (NEFT / UPI) moves money](assets/07_eft_flow.png)

*Fig 7.8: How an EFT (NEFT / UPI) moves money*

<details><summary>Mermaid source (07_eft_flow)</summary>

```mermaid
flowchart LR
  P["Payer<br/>gives instruction<br/>(net banking / UPI app)"] --> PB["Payer's bank<br/>checks balance,<br/>debits account"]
  PB --> SW["Central switch / clearing<br/>RBI for NEFT, RTGS<br/>NPCI for IMPS, UPI"]
  SW --> BB["Beneficiary's bank<br/>credits account"]
  BB --> R["Receiver<br/>gets SMS alert"]
  SW -. "settlement between banks<br/>in RBI accounts" .-> PB
```

</details>
<!-- /fig -->

<!-- fig 07_upi | Fig 7.9: UPI payment sequence -->
![Fig 7.9: UPI payment sequence](assets/07_upi.png)

*Fig 7.9: UPI payment sequence*

<details><summary>Mermaid source (07_upi)</summary>

```mermaid
sequenceDiagram
  autonumber
  participant U as Payer (PhonePe app)
  participant PSP as Payer PSP bank
  participant N as NPCI UPI switch
  participant RB as Payee bank
  U->>PSP: Pay 500 to shop@okaxis, enter UPI PIN
  PSP->>N: Debit-credit request
  N->>PSP: Debit payer account
  PSP-->>N: Debited
  N->>RB: Credit payee account
  RB-->>N: Credited
  N-->>U: Success, both get SMS
```

</details>
<!-- /fig -->

| Advantages of EFT | Disadvantages |
|---|---|
| Fast (instant for IMPS/UPI) | Fraud risk (phishing, fake collect requests) |
| Low cost, no cheques | Hard to reverse mistakes |
| 24×7, anywhere | Needs Internet/bank account |
| Safe record and audit trail | Technical failures (money debited, not credited) |
| Reduces cash and black money | Privacy concerns |

**Legal base:** Payment and Settlement Systems Act 2007; RBI regulates.

---

<a id="u07-t-threats"></a>
<a id="u07-77-e-payment-risks-threats-and-protections-"></a>
## 7.7 E-payment risks (threats) and protections 🔴

**PYQ hit: C-7b "Discuss about the risks involved in electronic payment system." (7 marks)**

> **One-liner:** *E-payment risks are the dangers of losing money, data or trust in electronic payments, through fraud, hacking, technical failure, privacy loss or legal problems.*

<a id="u07-risks-grouped-examiners-like-grouping"></a>
### Risks grouped (examiners like grouping)

| Group | Risk | Example |
|---|---|---|
| **A. Fraud & theft** | Card fraud, stolen credentials, **identity theft**, account takeover | Card details used abroad |
| | **Phishing / vishing / smishing** (social engineering) | "KYC expired, share OTP" |
| | **UPI collect-request & QR scams** | Scanning a QR to "receive" money actually pays |
| | **Fake merchants** / non-delivery | Fraudulent online store |
| **B. Technical attacks** | **Hacking / data breach** of stored card data | Merchant database leak |
| | **Man-in-the-middle, sniffing** | Public Wi-Fi interception |
| | **Malware**: keyloggers, banking trojans, screen-sharing apps | AnyDesk-style remote-access scams |
| | **Double spending / replay** of e-cash | Same coin spent twice |
| | **DoS on payment systems** | Gateway outage |
| **C. Operational** | System failures, failed transactions, insider fraud | Debited but not credited |
| **D. Legal / disputes** | **Repudiation** (denying a payment), chargeback fraud, unclear jurisdiction | Customer falsely claims "I didn't buy" |
| **E. Privacy** | Profiling, data misuse, tracking of purchases | Sale of payment data |
| **F. Financial crime** | **Money laundering** using anonymous e-cash/wallets | Mule accounts |

<a id="u07-protections"></a>
### Protections

| Protection | Stops |
|---|---|
| **Encryption (SSL/TLS, HTTPS)** | Sniffing, MITM |
| **Two-factor authentication (OTP), 3-D Secure, UPI PIN, biometrics** | Stolen passwords |
| **Digital signatures & certificates** (SET, e-cheque) | Forgery, repudiation |
| **Tokenisation; PCI-DSS** | Card-data breaches |
| **Firewalls, IDS, patching** | Hacking |
| **AI fraud detection, transaction limits & alerts (SMS)** | Unusual transactions |
| **Double-spending database** (e-cash) | Re-use of coins |
| **KYC / AML rules** | Money laundering |
| **User awareness**: never share OTP/PIN | Social engineering |
| **Legal remedies**: IT Act, RBI rules, report on **1930 / cybercrime.gov.in** | Recovery and punishment |

> **RBI customer-protection rule (2017):** if an unauthorised transaction happens through a third-party breach and the customer reports it within **3 working days**, the customer's liability is **zero**.

**Mnemonic for risks: "F-T-O-L-P-F" = "Five Thieves Often Lie, Police Find"** → Fraud, Technical attacks, Operational, Legal, Privacy, Financial crime.

> 📝 **Exam tip:** For 7 marks: definition → **6 groups with 1–2 examples each** → protection table → one Indian example (UPI scam / 1930 helpline). Draw a "threat → protection" two-column box.

---

<a id="u07-unit-7-15-mark-answer-skeleton-matches-c-7-of-2024-25"></a>
## Unit 7: 15-mark answer skeleton (matches C-7 of 2024-25)

| Part | Headings | Draw |
|---|---|---|
| (a) E-cash transaction flow [8] | Definition → parties → **9 numbered steps** → blind signature line → properties → online vs offline | **Fig 7.7** sequence diagram |
| (b) Risks in e-payment [7] | Definition → 6 risk groups with examples → protections → RBI zero-liability | Threat → protection table |

Full answer: [PYQ 2024-25, Q7](#pyq-q7).

---

<a id="u07-likely-mcqs-unit-7"></a>
## Likely MCQs (Unit 7)

1. SET was developed by: (a) Microsoft & IBM (b) Visa & MasterCard (c) RBI & NPCI (d) Google & Apple
2. In SET, the merchant cannot see the: (a) order information (b) payment information (c) certificate (d) total amount
3. E-cash anonymity is achieved by: (a) dual signature (b) blind signature (c) hashing (d) firewall
4. The main threat in e-cash that the bank's database prevents is: (a) phishing (b) double spending (c) DoS (d) spoofing
5. Minimum amount for RTGS is: (a) ₹1 (b) ₹10,000 (c) ₹2 lakh (d) ₹5 lakh
6. UPI is operated by: (a) RBI (b) NPCI (c) SBI (d) SEBI
7. The bank that issues a card to the customer is the: (a) acquirer (b) issuer (c) gateway (d) network
8. E-cash was pioneered by: (a) David Chaum (b) Tim Berners-Lee (c) Ron Rivest (d) Phil Zimmermann
9. An e-cheque is secured mainly by: (a) blind signature (b) payer's digital signature (c) CVV (d) IVR

<details><summary>Answers</summary>

1-b, 2-b, 3-b, 4-b, 5-c, 6-b, 7-b, 8-a, 9-b
</details>

<a id="u07-pyqs-from-this-unit"></a>
## PYQs from this unit

| Question | Marks | Solution |
|---|---|---|
| What is e-cheque? (A-VII) | 1 | [Solved](#pyq-q1) |
| Discuss Secure Electronic Transaction (B-4) | 5 | [Solved](#pyq-q4) |
| Discuss electronic funds transfer (B-6) | 5 | [Solved](#pyq-q6) |
| Steps in e-cash transaction flow (C-7a) | 8 | [Solved](#pyq-q7) |
| Risks in electronic payment systems (C-7b) | 7 | [Solved](#pyq-q7) |


---

<a id="u08-start"></a>

<a id="u08-unit-8--e-marketing-home-shopping-tele-marketing"></a>
# Unit 8 · E-Marketing, Home Shopping, Tele-marketing

[⬅ Unit 7](#u07-start) · [README](#readme-start) · [Next: Unit 9 ➡](#u09-start)

**Syllabus (1 L):** Home shopping, e-marketing, tele-marketing.

**PYQ hits: 2 questions, 2 marks (2024-25): A-VIII (what is telemarketing), A-IX (example of home shopping).** Short unit. Learn the definitions and one example each, plus the e-marketing table for a possible 5-marker.

| Topic | Tier | PYQ hits |
|---|---|---|
| [8.1 Home shopping](#u08-t-home-shopping) | 🟠 | A-IX (2024-25) |
| [8.2 E-marketing](#u08-t-emarketing) | 🟠 | – |
| [8.3 Tele-marketing](#u08-t-telemarketing) | 🟠 | A-VIII (2024-25) |

<!-- fig 08_mindmap | Fig 8.1: Unit 8 mind map -->
![Fig 8.1: Unit 8 mind map](assets/08_mindmap.png)

*Fig 8.1: Unit 8 mind map*

<details><summary>Mermaid source (08_mindmap)</summary>

```mermaid
mindmap
  root((Unit 8 E-Marketing))
    Home shopping
      TV shopping
      Catalogue mail order
      Online apps
    E-marketing
      SEO SEM
      Social media
      E-mail
      Metrics CTR ROI
    Tele-marketing
      Outbound
      Inbound
      DND rules TRAI
```

</details>
<!-- /fig -->

---

<a id="u08-t-home-shopping"></a>
<a id="u08-81-home-shopping-"></a>
## 8.1 Home shopping 🟠

> **Definition:** *Home shopping is buying goods or services from home, without visiting a shop, by ordering through TV shopping channels, catalogues, telephone or the Internet, and having them delivered to the door.*

**Kid version:** you pick toys while sitting on your sofa, and the toys come to you.

| Type | How you order | Example |
|---|---|---|
| **TV shopping (teleshopping)** | Watch a product show, call or order online | QVC (USA), Naaptol (India) |
| **Catalogue / mail order** | Choose from a printed catalogue, order by post/phone | Old mail-order catalogues |
| **Telephone ordering** | Call a number | Pizza delivery by phone |
| **Online / app shopping** | Website or app | Amazon.in, Flipkart, BigBasket, Blinkit |

**A-IX answer (1 mark):** *Example of home shopping: ordering groceries on **BigBasket** (or shopping on **Amazon.in**), delivered at home.*

**Advantages:** convenience, saves time and travel, wide choice, home delivery, easy comparison.
**Disadvantages:** no touch-and-feel, delivery delays, return hassle, fraud risk, impulse buying.

---

<a id="u08-t-emarketing"></a>
<a id="u08-82-e-marketing-"></a>
## 8.2 E-marketing 🟠

> **Definition:** *E-marketing (Internet / digital marketing) is the use of the Internet and digital technologies (websites, search engines, social media, e-mail, mobile apps) to promote products, attract customers, build relationships and sell.*

![Fig 8.2: E-marketing channels](assets/08_emarketing_channels.png)

*Fig 8.2: E-marketing channels*

<a id="u08-how-e-marketing-moves-a-customer-funnel"></a>
### How e-marketing moves a customer (funnel)

<!-- fig 08_funnel | Fig 8.3: E-marketing funnel (AIDA + loyalty) -->
![Fig 8.3: E-marketing funnel (AIDA + loyalty)](assets/08_funnel.png)

*Fig 8.3: E-marketing funnel (AIDA + loyalty)*

<details><summary>Mermaid source (08_funnel)</summary>

```mermaid
flowchart LR
  A["AWARENESS<br/>SEO, social,<br/>display ads"] --> I["INTEREST<br/>content, videos,<br/>reviews"]
  I --> D["DESIRE<br/>offers, retargeting,<br/>e-mail"]
  D --> AC["ACTION<br/>easy checkout,<br/>UPI, COD"]
  AC --> L["LOYALTY<br/>rewards,<br/>memberships"]
```

</details>
<!-- /fig -->

<a id="u08-traditional-marketing-vs-e-marketing"></a>
### Traditional marketing vs e-marketing

| Point | Traditional | E-marketing |
|---|---|---|
| Media | TV, newspaper, posters | Search, social, e-mail, apps |
| Cost | High | Lower, pay-per-click possible |
| Reach | Local/national | Global |
| Targeting | Broad | Precise (age, location, interest) |
| Measurement | Hard | Exact: clicks, conversions, ROI |
| Interaction | One-way | Two-way (comments, chat) |
| Speed of change | Slow | Change ads in minutes |

**Key metrics:** **CTR** (click-through rate), **conversion rate**, **CPC** (cost per click), **CPM** (cost per 1000 impressions), **bounce rate**, **ROI**.

**Advantages:** low cost, global reach, precise targeting, measurable, 24×7, interactive, personalised.
**Disadvantages:** spam and ad fatigue, privacy concerns (DPDP Act consent), ad blockers, heavy competition, needs technical skills, fake reviews/click fraud.

**Mnemonic for channels: "SSSEC-AMV"** → SEO, SEM, Social, E-mail, Content, Affiliate, Mobile, Video.

---

<a id="u08-t-telemarketing"></a>
<a id="u08-83-tele-marketing-"></a>
## 8.3 Tele-marketing 🟠

> **A-VIII answer (definition):** *Tele-marketing is a direct-marketing method in which sales agents use the **telephone** (calls or SMS) to sell products or services, generate leads, take orders or do surveys with prospective or existing customers.*

<!-- fig 08_telemarketing | Fig 8.4: Tele-marketing process -->
![Fig 8.4: Tele-marketing process](assets/08_telemarketing.png)

*Fig 8.4: Tele-marketing process*

<details><summary>Mermaid source (08_telemarketing)</summary>

```mermaid
flowchart LR
  L["Lead list<br/>(consented customers)"] --> DL["Auto / predictive dialer<br/>in call center"]
  DL --> AG["Agent pitch<br/>using script + CRM"]
  AG --> Q{"Interested?"}
  Q -- Yes --> OR["Take order / book<br/>demo / send link"]
  Q -- No --> UP["Update CRM,<br/>respect DND"]
  OR --> FU["Follow-up and<br/>delivery"]
```

</details>
<!-- /fig -->

| Type | Meaning | Example |
|---|---|---|
| **Outbound** | Company calls customers | Credit-card or insurance offers |
| **Inbound** | Customers call after seeing an ad | TV-shopping order lines |
| **B2B tele-marketing** | Calls to businesses | Software demo appointments |
| **Lead generation** | Find interested buyers for sales team | Real-estate leads |

| Advantages | Disadvantages |
|---|---|
| Personal, two-way talk | Seen as annoying/intrusive |
| Instant feedback and sale | Many people hang up |
| Cheaper than field sales | Fraud calls damage trust |
| Wide reach quickly | Strict rules (DND) |

**Rules in India:** TRAI's **Telecom Commercial Communications Customer Preference Regulations (TCCCPR) 2018**. Customers can block promotional calls through the **National Customer Preference Register (DND)** by SMS or calling **1909**. Registered telemarketers use special number series (e.g. **140-series**) for promotional calls.

> 🔗 Telemarketing is run from **call centers** ([Unit 5](#u05-t-callcenter), outbound mode).

---

<a id="u08-likely-mcqs-unit-8"></a>
## Likely MCQs (Unit 8)

1. Selling through phone calls is: (a) e-mailing (b) tele-marketing (c) SEO (d) affiliate marketing
2. Paying Google each time someone clicks your ad is: (a) SEO (b) PPC/SEM (c) CPM (d) spam
3. QVC and Naaptol are examples of: (a) TV home shopping (b) B2B (c) EDI (d) search engines
4. CTR means: (a) click-through rate (b) cost to retail (c) customer trust ratio (d) call transfer rate
5. In India, DND preferences are recorded in the: (a) NCPR (b) NPCI (c) CCA (d) CERT-In

<details><summary>Answers</summary>

1-b, 2-b, 3-a, 4-a, 5-a
</details>

<a id="u08-pyqs-from-this-unit"></a>
## PYQs from this unit

| Question | Marks | Solution |
|---|---|---|
| What is tele marketing (A-VIII) | 1 | [Solved](#pyq-q1) |
| One example of home shopping (A-IX) | 1 | [Solved](#pyq-q1) |


---

<a id="u09-start"></a>

<a id="u09-unit-9--electronic-data-interchange-edi"></a>
# Unit 9 · Electronic Data Interchange (EDI)

[⬅ Unit 8](#u08-start) · [README](#readme-start) · [Next: Unit 10 ➡](#u10-start)

**Syllabus (2 L):** Meaning, benefits, concepts, applications, EDI model, protocols (UN/EDIFACT / GTDI, ANSI X12), data encryption (DES / RSA).

**PYQ hits: 1 long question, 15 marks (2024-25): C-11 (a) What is EDI? (b) its layered structure (c) EDI agreement.** A complete Group C question; easy to score full marks with diagrams.

| Topic | Tier | PYQ hits |
|---|---|---|
| [9.1 Meaning of EDI, concepts](#u09-t-edi-meaning) | 🔴 | C-11a (2024-25) |
| [9.2 Benefits & applications](#u09-t-benefits) | 🔴 | supports C-11a |
| [9.3 EDI model (how a document flows), VAN](#u09-t-edi-model) | 🔴 | supports C-11 |
| [9.4 EDI layered structure](#u09-t-edi-layers) | 🔴 | C-11b (2024-25) |
| [9.5 EDI agreement (trading partner agreement)](#u09-t-edi-agreement) | 🔴 | C-11c (2024-25) |
| [9.6 Protocols: UN/EDIFACT, GTDI, ANSI X12](#u09-t-protocols) | 🟢 | – |
| [9.7 Data encryption: DES](#u09-t-des) | 🟠 | – |
| [9.8 Data encryption: RSA (with numeric)](#u09-t-rsa) | 🟠 | – |

<!-- fig 09_mindmap | Fig 9.1: Unit 9 mind map -->
![Fig 9.1: Unit 9 mind map](assets/09_mindmap.png)

*Fig 9.1: Unit 9 mind map*

<details><summary>Mermaid source (09_mindmap)</summary>

```mermaid
mindmap
  root((Unit 9 EDI))
    Meaning
      Computer to computer
      Standard format
      No re-typing
    Model
      Translator
      VAN mailbox
      Acknowledgement 997
    Layers
      Semantic
      Standard
      Transport
      Physical
    Agreement
      Standards used
      Receipt and ack
      Security liability
    Protocols
      UN EDIFACT
      ANSI X12
      GTDI
    Encryption
      DES symmetric
      RSA public key
```

</details>
<!-- /fig -->

---

<a id="u09-t-edi-meaning"></a>
<a id="u09-91-what-is-edi-"></a>
## 9.1 What is EDI? 🔴

> **Definition (C-11a):** *Electronic Data Interchange (EDI) is the **computer-to-computer exchange of structured business documents** (purchase orders, invoices, shipping notices) between trading partners in a **standard electronic format** (UN/EDIFACT or ANSI X12), **without paper and without human re-typing**.*

**Kid version:** instead of the school writing a letter, posting it and someone typing it again at the other school, the two school computers simply "talk" in a shared language and the data lands directly in the other computer.

![Fig 9.2: Traditional vs EDI](assets/09_traditional_vs_edi.png)

*Fig 9.2: Paper-based exchange vs EDI. **Draw this** for "What is EDI?"*

<a id="u09-key-concepts-edi-vocabulary"></a>
### Key concepts (EDI vocabulary)

| Term | Meaning |
|---|---|
| **Trading partners** | Companies that exchange EDI documents (buyer, supplier, bank, transporter) |
| **Transaction set / message** | One business document in EDI form (X12 **850** = purchase order, **810** = invoice, **856** = advance ship notice, **997** = functional acknowledgement; EDIFACT **ORDERS**, **INVOIC**, **DESADV**) |
| **Segments & data elements** | Lines and fields of the document |
| **EDI standard** | The common "grammar": UN/EDIFACT, ANSI X12 |
| **EDI translator (mapper)** | Software converting the company's own format ⇄ the EDI standard |
| **VAN (value-added network)** | Third-party network with **electronic mailboxes** that carries EDI messages |
| **Functional acknowledgement** | Automatic "received OK" reply (X12 997, EDIFACT CONTRL) |
| **Envelope** | Wrapper with sender/receiver IDs (ISA/GS/ST in X12) |

![Fig 9.6: EDI message structure](assets/09_x12_envelope.png)

*Fig 9.6: How an EDI message is nested: interchange → functional group → transaction set → segments*

<a id="u09-brief-history"></a>
### Brief history
1960s–70s transport industry (TDCC) → **ANSI X12** (USA, committee chartered **1979**) → **GTDI** in Europe → merged into **UN/EDIFACT** (**1987**, United Nations) → today EDI also runs over the Internet (**AS2**, 2005 RFC) and cloud B2B networks.

---

<a id="u09-t-benefits"></a>
<a id="u09-92-benefits-and-applications-of-edi-"></a>
## 9.2 Benefits and applications of EDI 🔴

<a id="u09-benefits"></a>
### Benefits

| Benefit | Why |
|---|---|
| **Speed** | Orders arrive in minutes, not days |
| **Accuracy** | No re-typing → far fewer errors |
| **Lower cost** | Less paper, printing, postage, storage, staff |
| **Lower inventory / JIT** | Faster ordering supports just-in-time |
| **Better cash flow** | Faster invoicing and payment |
| **Better partner relations** | Smooth, reliable communication |
| **Audit trail & security** | Every message tracked and acknowledged |
| **Competitive advantage** | Big retailers often demand EDI from suppliers |

**Mnemonic: "SALI-BAC"** → Speed, Accuracy, Lower cost, Inventory down, Better relations, Audit trail, Competitive edge.

**Limitations:** high setup cost (translator, VAN fees), needs standards agreement, less suited to small firms, rigid formats, security concerns over networks.

<a id="u09-applications"></a>
### Applications

| Sector | Use |
|---|---|
| **Retail** | Walmart and suppliers exchange POs, invoices, ASNs |
| **Manufacturing / automobile** | JIT parts ordering between car makers and parts suppliers |
| **Banking (financial EDI)** | Payment orders, remittance advice, EFT |
| **Customs & trade** | India's **ICEGATE** (Indian Customs EDI Gateway) for shipping bills, bills of entry |
| **Transport & logistics** | Bills of lading, shipment status |
| **Healthcare & insurance** | Claims and payments (X12 837 claim) |
| **Government** | E-procurement, tax filings |

---

<a id="u09-t-edi-model"></a>
<a id="u09-93-the-edi-model-how-a-document-travels-"></a>
## 9.3 The EDI model (how a document travels) 🔴

<!-- fig 09_edi_model | Fig 9.3: EDI model: purchase order from buyer to supplier -->
![Fig 9.3: EDI model: purchase order from buyer to supplier](assets/09_edi_model.png)

*Fig 9.3: EDI model: purchase order from buyer to supplier*

<details><summary>Mermaid source (09_edi_model)</summary>

```mermaid
flowchart LR
  subgraph BUY[Buyer side]
    A1["Business application<br/>ERP creates PO<br/>(internal format)"] --> A2["EDI translator<br/>maps to X12 850 /<br/>EDIFACT ORDERS"]
    A2 --> A3["Communication software<br/>adds envelope,<br/>encrypts, sends"]
  end
  A3 --> V[("VAN mailbox<br/>or Internet AS2")]
  subgraph SUP[Supplier side]
    B1["Communication software<br/>receives, removes<br/>envelope"] --> B2["EDI translator<br/>maps standard to<br/>internal format"]
    B2 --> B3["Business application<br/>order entered<br/>automatically"]
  end
  V --> B1
  B2 -. "997 functional<br/>acknowledgement" .-> V
  V -.-> A3
```

</details>
<!-- /fig -->

**The 3 building blocks of an EDI system:** (1) **EDI standards**, (2) **EDI software** (translator + communications), (3) **communication network** (VAN or Internet).

![Fig 9.5: Value-added network](assets/09_van.png)

*Fig 9.5: A VAN works like a post office with private mailboxes*

**VAN services:** mailboxes (store-and-forward), protocol and format translation, security and access control, audit trails, connection to other VANs, 24×7 support. **Internet-based EDI** (AS2, SFTP, web-EDI) is cheaper and has replaced many VANs.

---

<a id="u09-t-edi-layers"></a>
<a id="u09-94-edi-layered-structure-architecture-"></a>
## 9.4 EDI layered structure (architecture) 🔴

**PYQ hit: C-11b "Discuss its layered structure." (5 marks)**

> *EDI is organised in **four layers** (Kalakota & Whinston). Each layer does one job and hides its details from the layer above, like the floors of a building.*

![Fig 9.4: EDI layered architecture](assets/09_edi_layers.png)

*Fig 9.4: EDI layered architecture. **Draw this** for C-11b.*

| Layer | Job | Examples |
|---|---|---|
| **1. EDI semantic (application) layer** | The **business meaning** of the document; interfaces with the company's own applications | Purchase order, invoice, payment order; ERP / accounting software |
| **2. EDI standard (translation) layer** | Converts the document into a **standard, agreed format** so any partner can read it | UN/EDIFACT, ANSI X12 (earlier TDCC, GTDI) |
| **3. EDI transport (packing) layer** | Packs and sends the standard message using a transport method | E-mail (SMTP, **X.400**, X.435), FTP, HTTP/**AS2**, SFTP |
| **4. Physical (network) layer** | The actual communication **network/medium** | Internet, VAN, dial-up, leased lines |

**Mnemonic: "Smart Students Take Physics"** = **S**emantic, **S**tandard, **T**ransport, **P**hysical (top to bottom).

**Why layering helps:** a company can change its network (VAN → Internet) without changing its documents or standards; each layer can be upgraded independently.

> 📝 **Exam tip:** Draw the 4 stacked boxes with an example beside each (Fig 9.4). Mention that the message goes **down** the sender's layers and **up** the receiver's layers.

---

<a id="u09-t-edi-agreement"></a>
<a id="u09-95-edi-agreement-trading-partner-agreement-"></a>
## 9.5 EDI agreement (trading partner agreement) 🔴

**PYQ hit: C-11c "Describe about EDI agreement." (5 marks)**

> **Definition:** *An EDI agreement (also called a **Trading Partner Agreement, TPA**, or **interchange agreement**) is a **legal contract** between two trading partners that sets the technical, business and legal rules for exchanging documents by EDI, so that electronic messages are **legally binding** and disputes can be settled.*

**Kid version:** before two friends start passing notes in a secret code, they agree: which code, which pocket to leave the notes in, how to say "got it", and what happens if a note goes missing.

**Why it is needed:** EDI replaces signed paper, so partners must agree in advance **when a message counts as a valid, signed order**, who pays for errors, and which law applies.

<a id="u09-what-an-edi-agreement-contains"></a>
### What an EDI agreement contains

| # | Clause | What it settles |
|---|---|---|
| 1 | **Parties, scope, effective date** | Who is bound; which documents are covered |
| 2 | **Standards & versions** | e.g. ANSI X12 version 4010, EDIFACT D.96A; which transaction sets |
| 3 | **Communication method** | Which **VAN** or Internet protocol (AS2); who pays network charges |
| 4 | **Receipt & acknowledgement** | When a message is "received"; time limit for the **functional acknowledgement** (997/CONTRL) |
| 5 | **Validity & enforceability** | EDI messages are as binding as **signed paper documents**; signature codes / digital signatures accepted |
| 6 | **Security & authentication** | Passwords, encryption, digital signatures, access control |
| 7 | **Record keeping / audit** | How long messages are stored (log), as evidence |
| 8 | **Confidentiality & data protection** | Use of partner's data only for agreed purposes |
| 9 | **Liability & force majeure** | Who pays for errors, delays, network failures |
| 10 | **Dispute resolution, governing law, termination** | Arbitration, which country's law, how to end the agreement |

**Mnemonic: "PSC RAVS CLD"**, or simply "**Please Send Clear Receipts And Verify Security; Check Liability Daily**" → Parties, Standards, Communication, Receipt, Acknowledgement, Validity, Security, Confidentiality/records, Liability, Disputes.

**Model agreements (name 1–2 for extra marks):**
- **UNCID Rules** (Uniform Rules of Conduct for Interchange of Trade Data by Teletransmission), International Chamber of Commerce, **1987**.
- **ABA Model EDI Trading Partner Agreement** (American Bar Association), **1990**.
- **European Model EDI Agreement** (European Commission recommendation, **1994**).
- In India, e-contracts are valid under **IT Act 2000, Sec 10A**.

---

<a id="u09-t-protocols"></a>
<a id="u09-96-edi-protocols-unedifact-gtdi-ansi-x12-"></a>
## 9.6 EDI protocols: UN/EDIFACT, GTDI, ANSI X12 🟢

> - **UN/EDIFACT:** *United Nations rules for **E**lectronic **D**ata **I**nterchange **F**or **A**dministration, **C**ommerce and **T**ransport*: the **international** EDI standard (adopted 1987; syntax is ISO 9735).
> - **ANSI X12:** *the EDI standard developed by the American National Standards Institute's Accredited Standards Committee X12*, used mainly in **North America**.
> - **GTDI:** *Guidelines for Trade Data Interchange*: the **European** standard developed under the UN Economic Commission for Europe in the early 1980s; it was **merged with ANSI X12 ideas to create UN/EDIFACT**.

| Point | UN/EDIFACT | ANSI X12 |
|---|---|---|
| Developed by | United Nations (UN/CEFACT) | ANSI ASC X12 (USA) |
| Year | 1987 | 1979 (committee) |
| Used in | Europe, Asia, international trade | USA, Canada |
| Document name | **Message** (e.g. ORDERS, INVOIC) | **Transaction set** (e.g. 850, 810) |
| Envelope segments | UNB/UNZ, UNG/UNE, UNH/UNT | ISA/IEA, GS/GE, ST/SE |
| Naming | 6-letter names | 3-digit numbers |
| Acknowledgement | CONTRL | 997 / 999 |

---

<a id="u09-t-des"></a>
<a id="u09-97-data-encryption-in-edi-des-"></a>
## 9.7 Data encryption in EDI: DES 🟠

**Why encrypt EDI?** Orders and invoices contain prices and bank details. Encryption keeps them **confidential**; digital signatures keep them **authentic**.

> **Definition:** *DES (Data Encryption Standard) is a **symmetric-key block cipher** adopted by the US National Bureau of Standards (NBS, now NIST) in **1977**. It encrypts **64-bit blocks** with a **56-bit key** (64 bits with 8 parity bits) through **16 rounds** of a **Feistel** structure.*

![Fig 9.8: DES structure and one Feistel round](assets/09_des_feistel.png)

*Fig 9.8: DES overall structure and one round. **Draw this** if DES is asked.*

**Steps:**
1. **Initial permutation (IP)** rearranges the 64 bits.
2. Split into **left (L) and right (R)** halves of 32 bits.
3. **16 rounds**: L<sub>i</sub> = R<sub>i-1</sub>; R<sub>i</sub> = L<sub>i-1</sub> ⊕ F(R<sub>i-1</sub>, K<sub>i</sub>).
   - **F function:** Expansion (32→48 bits) → XOR with the 48-bit round key → **8 S-boxes** (each 6→4 bits, the non-linear heart) → Permutation P.
4. **32-bit swap**, then **inverse IP** → 64-bit ciphertext.
5. **Key schedule** makes 16 sub-keys of 48 bits from the 56-bit key (shifts + permutation).
6. **Decryption** uses the same algorithm with keys in **reverse order**.

**Weakness:** a 56-bit key is too short. It was broken by brute force in **1998** (EFF "Deep Crack", in about 56 hours). Fixes: **Triple DES (3DES)**, then **AES** (2001, 128/192/256-bit keys).

---

<a id="u09-t-rsa"></a>
<a id="u09-98-data-encryption-in-edi-rsa-with-worked-example-"></a>
## 9.8 Data encryption in EDI: RSA (with worked example) 🟠

> **Definition:** *RSA (Rivest–Shamir–Adleman, **1977**) is a **public-key (asymmetric)** algorithm. Anyone can encrypt with the **public key (e, n)**, but only the owner can decrypt with the **private key (d, n)**. Its security rests on the difficulty of **factoring a large n = p × q**.*

<!-- fig 09_rsa | Fig 9.9: RSA key generation, encryption and decryption -->
![Fig 9.9: RSA key generation, encryption and decryption](assets/09_rsa.png)

*Fig 9.9: RSA key generation, encryption and decryption*

<details><summary>Mermaid source (09_rsa)</summary>

```mermaid
flowchart LR
  subgraph K1[Step 1: numbers]
    direction TB
    A["Pick two primes<br/>p = 3, q = 11"] --> B["n = p x q = 33"]
    B --> C["phi(n) = (p-1)(q-1)<br/>= 2 x 10 = 20"]
  end
  subgraph K2[Step 2: keys]
    direction TB
    D["Choose e: gcd(e, 20) = 1<br/>e = 7"] --> E["Find d: e x d mod 20 = 1<br/>7 x 3 = 21, so d = 3"]
    E --> F["Public (7, 33)<br/>Private (3, 33)"]
  end
  subgraph K3[Step 3: use]
    direction TB
    G["Encrypt M = 2<br/>C = 2^7 mod 33<br/>= 128 mod 33 = 29"] --> H["Decrypt C = 29<br/>M = 29^3 mod 33<br/>= 24389 mod 33 = 2"]
  end
  K1 --> K2
  K2 --> K3
```

</details>
<!-- /fig -->

<a id="u09-worked-numeric-write-like-this-in-the-exam"></a>
### Worked numeric (write like this in the exam)

| Step | Working | Result |
|---|---|---|
| Choose primes | p = 3, q = 11 | – |
| n = p·q | 3 × 11 | **n = 33** |
| φ(n) = (p−1)(q−1) | 2 × 10 | **φ = 20** |
| Choose e, 1 < e < φ, gcd(e, φ) = 1 | gcd(7, 20) = 1 | **e = 7** |
| d = e⁻¹ mod φ | 7 × d ≡ 1 (mod 20) → 7 × 3 = 21 ≡ 1 | **d = 3** |
| Public key | (e, n) | **(7, 33)** |
| Private key | (d, n) | **(3, 33)** |
| Encrypt M = 2 | C = 2⁷ mod 33 = 128 mod 33 (128 − 3×33 = 29) | **C = 29** |
| Decrypt | M = 29³ mod 33 = 24389 mod 33 (24389 − 739×33 = 2) | **M = 2 ✓** |

**Second practice (Stallings' textbook example):** p = 17, q = 11 → n = 187, φ = 160, e = 7, d = 23 (7 × 23 = 161 ≡ 1 mod 160). M = 88 → C = 88⁷ mod 187 = **11**. Shortcut: 88² mod 187 = 77, 88⁴ mod 187 = 132, so 88⁷ = 88 × 77 × 132 = 894432, and 894432 mod 187 = 11. Decrypt: 11²³ mod 187 = **88** ✓.

<a id="u09-des-vs-rsa-likely-comparison"></a>
### DES vs RSA (likely comparison)

| Point | DES | RSA |
|---|---|---|
| Type | **Symmetric** (one shared secret key) | **Asymmetric** (public + private key pair) |
| Year | 1977 (NBS/NIST) | 1977 (Rivest, Shamir, Adleman, MIT) |
| Key size | 56 bits | 1024–4096 bits today (2048+ recommended) |
| Unit | 64-bit blocks, 16 rounds | Numbers modulo n (exponentiation) |
| Speed | Fast | Slow |
| Based on | Permutation & substitution (Feistel) | Difficulty of factoring n |
| Use in EDI / e-commerce | Encrypting bulk documents | Key exchange, **digital signatures** |
| Key distribution | Hard (secret must be shared) | Easy (public key can be published) |

**In practice: hybrid.** Encrypt the EDI document with a fast symmetric key (DES/3DES/AES), and send that key encrypted with the receiver's RSA public key. Sign with the sender's RSA private key. (Full crypto notes in [Unit 10](#u10-t-crypto).)

---

<a id="u09-unit-9-15-mark-answer-skeleton-matches-c-11-of-2024-25"></a>
## Unit 9: 15-mark answer skeleton (matches C-11 of 2024-25)

| Part | Headings | Draw |
|---|---|---|
| (a) What is EDI? [5] | Definition → concepts (standards, translator, VAN, ack) → benefits → example | **Fig 9.2** (traditional vs EDI) or **Fig 9.3** (EDI model) |
| (b) Layered structure [5] | 4 layers with job + example each → why layering helps | **Fig 9.4** |
| (c) EDI agreement [5] | Definition → need → 8–10 clauses → model agreements (UNCID, ABA) | Clause table |

Full answer: [PYQ 2024-25, Q11](#pyq-q11).

---

<a id="u09-likely-mcqs-unit-9"></a>
## Likely MCQs (Unit 9)

1. The international EDI standard is: (a) ANSI X12 (b) UN/EDIFACT (c) HTML (d) X.509
2. In ANSI X12, transaction set 850 is a: (a) invoice (b) purchase order (c) acknowledgement (d) ship notice
3. A VAN provides: (a) mailboxes for EDI messages (b) web hosting only (c) card payments (d) DNS
4. DES uses a key of: (a) 40 bits (b) 56 bits (c) 128 bits (d) 1024 bits
5. RSA's security depends on: (a) S-boxes (b) factoring large numbers (c) hashing (d) XOR
6. The EDI layer that converts documents into EDIFACT/X12 is the: (a) semantic (b) standard/translation (c) transport (d) physical
7. A Trading Partner Agreement is a: (a) network protocol (b) legal contract for EDI (c) firewall rule (d) VAN
8. In RSA with p = 3, q = 11, φ(n) is: (a) 33 (b) 20 (c) 30 (d) 10
9. GTDI was developed in: (a) USA (b) Europe (UN/ECE) (c) Japan (d) India

<details><summary>Answers</summary>

1-b, 2-b, 3-a, 4-b, 5-b, 6-b, 7-b, 8-b, 9-b
</details>

<a id="u09-pyqs-from-this-unit"></a>
## PYQs from this unit

| Question | Marks | Solution |
|---|---|---|
| (a) What is EDI? (b) Its layered structure (c) EDI agreement (C-11) | 15 | [Solved](#pyq-q11) |


---

<a id="u10-start"></a>

<a id="u10-unit-10--risk-of-e-commerce-security-firewall-cryptography-keys-passwords-digital-certificates--signatures"></a>
# Unit 10 · Risk of E-Commerce: Security, Firewall, Cryptography, Keys, Passwords, Digital Certificates & Signatures

[⬅ Unit 9](#u09-start) · [README](#readme-start) · [Next: Unit 11 ➡](#u11-start)

**Syllabus (4 L):** Overview, security for e-commerce, security standards, firewall, cryptography, key management, password systems, digital certificates, digital signatures.

**PYQ hits: 1 long question, 15 marks (2024-25): C-10 (a) firewall benefits (b) functions in e-commerce (c) categories.** Also linked: SET (B-4) and payment risks (C-7b) from Unit 7.
🟠 **Watch-list:** digital signature, digital certificate and cryptography were *not* asked in 2024-25 but are classic long-answer topics. Learn them.

| Topic | Tier | PYQ hits |
|---|---|---|
| [10.1 Overview: risks & security services (CIA + AN)](#u10-t-overview) | 🟠 | links to C-7b |
| [10.2 Security standards / protocols](#u10-t-standards) | 🟠 | links to B-4 (SET) |
| [10.3 Firewall: benefits, functions, categories, DMZ](#u10-t-firewall) | 🔴 | C-10 a, b, c (2024-25) |
| [10.4 Cryptography: symmetric vs asymmetric, hashing](#u10-t-crypto) | 🟠 | – |
| [10.5 Key management & PKI](#u10-t-keymgmt) | 🟢 | – |
| [10.6 Password systems](#u10-t-passwords) | 🟢 | – |
| [10.7 Digital signatures](#u10-t-dsig) | 🟠 | – |
| [10.8 Digital certificates (X.509)](#u10-t-dcert) | 🟠 | – |

<!-- fig 10_mindmap | Fig 10.1: Unit 10 mind map -->
![Fig 10.1: Unit 10 mind map](assets/10_mindmap.png)

*Fig 10.1: Unit 10 mind map*

<details><summary>Mermaid source (10_mindmap)</summary>

```mermaid
mindmap
  root((Unit 10 Security))
    Services
      Confidentiality
      Integrity
      Availability
      Authentication
      Non-repudiation
    Standards
      SSL TLS HTTPS
      SET 3-D Secure
      PCI DSS
    Firewall
      Packet filter
      Stateful
      Circuit gateway
      Application proxy
      DMZ
    Cryptography
      Symmetric DES AES
      Asymmetric RSA
      Hash SHA
    Keys and PKI
      CA RA
      Key lifecycle
    Signatures and certificates
      Sign private verify public
      X.509
```

</details>
<!-- /fig -->

---

<a id="u10-t-overview"></a>
<a id="u10-101-overview-risk-and-security-for-e-commerce-"></a>
## 10.1 Overview: risk and security for e-commerce 🟠

> **Definition:** *E-commerce security is the protection of e-commerce assets (data, money, systems and customers) from unauthorised access, use, change or destruction, so that online transactions can be trusted.*

**Risks** (full list in [Unit 1 threats](#u01-t-threats) and [Unit 7 payment risks](#u07-t-threats)): hacking, malware, phishing, DoS, data theft, card fraud, spoofing, insider misuse.

![Fig 10.2: Security services CIA + AN](assets/10_cia_an.png)

*Fig 10.2: The five security services every e-commerce system needs*

| Service | Question it answers | Tool |
|---|---|---|
| **Confidentiality** (privacy) | Can only the right person read it? | Encryption |
| **Integrity** | Was it changed on the way? | Hash, digital signature |
| **Availability** | Is the site up when needed? | Backups, anti-DDoS, redundancy |
| **Authentication** | Is the person really who they claim? | Passwords, OTP, certificates |
| **Non-repudiation** | Can the sender later deny it? | Digital signature |

**Mnemonic: "CIA AgeNts"** → **C**onfidentiality, **I**ntegrity, **A**vailability + **A**uthentication, **N**on-repudiation. (Some books add **authorisation/access control**.)

**Defence in depth:** use **many layers** (firewall + encryption + passwords + antivirus + monitoring + staff training), so that if one fails, others still protect.

---

<a id="u10-t-standards"></a>
<a id="u10-102-security-standards-for-e-commerce-"></a>
## 10.2 Security standards for e-commerce 🟠

| Standard | What it secures | One line |
|---|---|---|
| **SSL / TLS (HTTPS)** | Browser ↔ server channel | Encrypts web traffic; padlock icon (TLS 1.2/1.3 today; SSL is obsolete) |
| **S-HTTP** | Individual web messages | Older message-level alternative to HTTPS |
| **SET** | Card payments | Dual signature, certificates ([Unit 7](#u07-t-set)) |
| **3-D Secure** | Online card payments | OTP/extra check by issuer (Verified by Visa, Mastercard Identity Check) |
| **PCI-DSS** | Merchants storing card data | Payment-card industry security rules |
| **X.509 / PKI** | Identity | Standard format for digital certificates |
| **IPsec / VPN** | Network-level traffic | Secure tunnels for extranets |
| **S/MIME, PGP** | E-mail | Signed and encrypted mail |
| **ISO/IEC 27001** | Whole organisation | Information-security management system |
| **Kerberos** | Network login | Ticket-based authentication |

---

<a id="u10-t-firewall"></a>
<a id="u10-103-firewall-"></a>
## 10.3 Firewall 🔴

**PYQ hit: C-10 (a) "Discuss about a firewall with respect to its benefits." (b) "What are the functions of the firewall with respect to E-Commerce?" (c) "What are the different categories of a firewall?" (5 + 5 + 5)**

> **Definition:** *A firewall is a hardware device, software program or both, placed between a trusted internal network and an untrusted external network (the Internet), that **monitors and controls incoming and outgoing traffic according to a set of security rules**, allowing safe traffic and blocking the rest.*

**Kid version:** the security guard at your society gate. Visitors are checked against a list: the milkman may come in, strangers may not, and the guard writes everyone in a register.

![Fig 10.10: Firewall placement with DMZ](assets/10_dmz.png)

*Fig 10.10: Firewalls and a DMZ protecting an online shop. **Draw this** in C-10.*

<a id="u10-how-a-firewall-decides-packet-filter-logic"></a>
### How a firewall decides (packet-filter logic)

<!-- fig 10_firewall_decision | Fig 10.8: How a firewall checks each packet against its rule list -->
![Fig 10.8: How a firewall checks each packet against its rule list](assets/10_firewall_decision.png)

*Fig 10.8: How a firewall checks each packet against its rule list*

<details><summary>Mermaid source (10_firewall_decision)</summary>

```mermaid
flowchart LR
  P["Packet arrives<br/>src IP, dst IP,<br/>port, protocol"] --> R1{"Rule 1<br/>port 443 to<br/>web server?"}
  R1 -- match --> A["ALLOW<br/>forward"]
  R1 -- no --> R2{"Rule 2<br/>blocked IP<br/>or port?"}
  R2 -- match --> D["DENY<br/>drop + log"]
  R2 -- no --> R3{"More<br/>rules..."}
  R3 -- none matched --> DEF["DEFAULT DENY<br/>not allowed = blocked"]
  A --> L["Log entry"]
  D --> L
```

</details>
<!-- /fig -->

<a id="u10-a-benefits-of-a-firewall"></a>
### (a) Benefits of a firewall

| # | Benefit | Meaning |
|---|---|---|
| 1 | **Blocks unauthorised access** | Hackers can't reach internal systems |
| 2 | **Single choke point** | One place to enforce the security policy (easier to manage) |
| 3 | **Monitoring & logging** | Records traffic; helps audits and finding attacks |
| 4 | **Hides internal network** | **NAT** hides real internal IP addresses |
| 5 | **Stops some malware & attacks** | Blocks known bad ports, sites, DoS floods |
| 6 | **Controls outgoing traffic** | Prevents data leakage, blocks unsafe sites |
| 7 | **Supports VPN** | Safe remote and partner (extranet) access |
| 8 | **Regulatory compliance** | PCI-DSS requires a firewall around card data |
| 9 | **Cost-effective** | Protects many machines at once |

<a id="u10-b-functions-of-a-firewall-in-e-commerce"></a>
### (b) Functions of a firewall in e-commerce

1. **Protects web, application and database servers** that hold customer data, orders and card details.
2. **Allows only business traffic** (HTTPS 443 to the shop's web server) and blocks every other port.
3. **Separates public servers from internal systems** using a **DMZ**: the web server sits in the DMZ; the database and ERP sit behind a second firewall.
4. **Packet filtering & stateful inspection** of all incoming/outgoing traffic.
5. **Application-layer filtering (web application firewall, WAF):** blocks **SQL injection, cross-site scripting**, bad bots.
6. **Authentication and access control** for administrators and partners.
7. **Secure B2B / extranet access** through **VPN** for suppliers and dealers.
8. **Logging, auditing and alerts** for fraud and attack investigation.
9. **DDoS / rate limiting** to keep the shop **available** on sale days.
10. **Content filtering** and **NAT** to hide internal structure.

<a id="u10-c-categories-types-of-firewall"></a>
### (c) Categories (types) of firewall

![Fig 10.9: Firewall categories vs OSI layers](assets/10_firewall_types.png)

*Fig 10.9: Firewall categories and the OSI layers they inspect. **Draw this** for C-10c.*

| Category | Layer | Checks | Pros | Cons |
|---|---|---|---|---|
| **1. Packet-filtering firewall** (screening router) | Network (3) + transport (4) | Source/destination IP, port, protocol, against rules (stateless) | Fast, cheap, transparent to users | No content check; IP spoofing; rules get complex |
| **2. Stateful inspection** (dynamic packet filter) | 3–4 | Like packet filter + **remembers connection state** (state table) | Smarter: allows replies only to real requests | More memory/CPU |
| **3. Circuit-level gateway** | Session (5) | Checks the **TCP handshake**; then relays the connection (e.g. **SOCKS**) | Hides internal network; fast after setup | Does not inspect content |
| **4. Application-level gateway (proxy firewall)** | Application (7) | Separate **proxy for each service** (HTTP, FTP, SMTP); reads actual content; user authentication | Most secure; detailed logging | Slower; needs a proxy per application |
| **5. Next-generation firewall (NGFW) / WAF** | 3–7 | Deep packet inspection, intrusion prevention, app awareness, TLS inspection | All-in-one protection | Costly, complex |

**Other ways to classify:**
- **By form:** hardware firewall (appliance) · software / host-based (personal firewall, e.g. Windows Defender Firewall) · cloud firewall (firewall-as-a-service).
- **By architecture:** **bastion host** (hardened server facing the Internet) · **dual-homed host** (two network cards, no direct routing) · **screened host** (packet filter + bastion) · **screened subnet / DMZ** (two firewalls, most secure).

**Mnemonic for categories: "People Seldom Climb Apple Nets"** → **P**acket filter, **S**tateful, **C**ircuit-level, **A**pplication gateway, **N**ext-gen.

**Limitations of firewalls (add 1 line):** cannot stop **insider** attacks, attacks that bypass it (personal hotspot), **phishing/social engineering**, or all viruses hidden in allowed traffic; a wrongly configured firewall gives false safety.

> 📝 **Exam tip:** In C-10 each part is 5 marks. For (a) list 6–8 benefits, for (b) 6–8 e-commerce functions with the **DMZ diagram**, for (c) the **4 classic categories + NGFW** with the layer diagram. Keywords: **choke point, rule base, packet filtering, stateful, proxy, bastion host, DMZ, NAT, VPN**.

---

<a id="u10-t-crypto"></a>
<a id="u10-104-cryptography-"></a>
## 10.4 Cryptography 🟠

> **Definition:** *Cryptography is the science of protecting information by converting readable data (**plaintext**) into an unreadable form (**ciphertext**) using an algorithm and a **key**, so that only authorised people with the right key can convert it back (**decryption**).*

| Term | Meaning |
|---|---|
| Plaintext | Original readable message |
| Ciphertext | Scrambled message |
| Key | Secret value that controls encryption |
| Encryption / decryption | Lock / unlock |
| Cryptanalysis | Breaking codes without the key |

![Fig 10.4: Symmetric vs asymmetric encryption](assets/10_sym_vs_asym.png)

*Fig 10.4: Symmetric (one shared key) vs asymmetric (public/private key pair) encryption*

<a id="u10-symmetric-vs-asymmetric"></a>
### Symmetric vs asymmetric

| Point | Symmetric (secret-key) | Asymmetric (public-key) |
|---|---|---|
| Keys | **One** shared secret key | **Two**: public + private |
| Speed | Fast | Slow |
| Key sharing | Hard (must send secret safely) | Easy (public key published) |
| Number of keys for n users | n(n−1)/2 | 2n |
| Used for | Bulk data encryption | Key exchange, digital signatures |
| Examples | **DES**, 3DES, **AES**, Blowfish | **RSA**, ECC, Diffie–Hellman (key exchange) |
| Services | Confidentiality | Confidentiality + authentication + non-repudiation |

**Hash function:** a one-way function giving a fixed-size "fingerprint" (**message digest**) of any data. A tiny change gives a totally different hash. Examples: **SHA-256** (secure); MD5 and SHA-1 are now broken. Used in digital signatures and password storage.

**Real systems are hybrid:** TLS uses asymmetric crypto (RSA/ECDHE) to agree a key, then symmetric AES to encrypt the data. (DES and the RSA worked example are in [Unit 9](#u09-t-rsa).)

---

<a id="u10-t-keymgmt"></a>
<a id="u10-105-key-management-and-pki-"></a>
## 10.5 Key management and PKI 🟢

> **Definition:** *Key management is the set of procedures for **generating, distributing, storing, using, changing (rotating), revoking and destroying** cryptographic keys safely. Strong encryption is useless if keys are stolen.*

<!-- fig 10_key_lifecycle | Fig 10.5: Key management lifecycle -->
![Fig 10.5: Key management lifecycle](assets/10_key_lifecycle.png)

*Fig 10.5: Key management lifecycle*

<details><summary>Mermaid source (10_key_lifecycle)</summary>

```mermaid
flowchart LR
  G["1. Generate<br/>strong random key"] --> D["2. Distribute<br/>securely (PKI, KDC,<br/>Diffie-Hellman)"]
  D --> S["3. Store<br/>HSM, smart card,<br/>encrypted vault"]
  S --> U["4. Use<br/>encrypt, sign"]
  U --> R["5. Rotate / renew<br/>before expiry"]
  R --> RV["6. Revoke<br/>if lost or stolen (CRL)"]
  RV --> X["7. Destroy<br/>securely"]
```

</details>
<!-- /fig -->

**PKI (Public Key Infrastructure):** the system of **CAs, RAs, certificates, directories and revocation lists** that lets people trust that a public key really belongs to its owner.

<!-- fig 10_pki | Fig 10.3: PKI hierarchy: who certifies whom (India example) -->
![Fig 10.3: PKI hierarchy: who certifies whom (India example)](assets/10_pki.png)

*Fig 10.3: PKI hierarchy: who certifies whom (India example)*

<details><summary>Mermaid source (10_pki)</summary>

```mermaid
flowchart TB
  ROOT["Root CA<br/>Root Certifying Authority of India<br/>(run by the CCA under IT Act)"] --> CA1["Licensed CA<br/>e.g. eMudhra"]
  ROOT --> CA2["Licensed CA<br/>e.g. (n)Code Solutions"]
  CA1 --> RA["Registration Authority (RA)<br/>verifies identity: KYC, documents"]
  RA --> U1["User / company<br/>gets Digital Signature Certificate"]
  CA2 --> U2["Website / server<br/>gets SSL/TLS certificate"]
  CA1 -.-> CRL["Repository + CRL / OCSP<br/>list of revoked certificates"]
```

</details>
<!-- /fig -->

| PKI part | Job |
|---|---|
| **CA** (Certification Authority) | Issues and signs certificates |
| **RA** (Registration Authority) | Checks the applicant's identity for the CA |
| **Certificate repository / directory** | Public store of certificates |
| **CRL / OCSP** | Lists or checks **revoked** certificates |
| **Root CA** | Top of trust; in India the **Controller of Certifying Authorities (CCA)** runs the Root CA (IT Act Sec 17–18) |

---

<a id="u10-t-passwords"></a>
<a id="u10-106-password-systems-"></a>
## 10.6 Password systems 🟢

> **Definition:** *A password system authenticates a user by "something they know" (a secret password or PIN), and must protect how passwords are chosen, stored, sent and checked.*

<!-- fig 10_password_check | Fig 10.11: Safe password storage and login check (hash + salt) -->
![Fig 10.11: Safe password storage and login check (hash + salt)](assets/10_password_check.png)

*Fig 10.11: Safe password storage and login check (hash + salt)*

<details><summary>Mermaid source (10_password_check)</summary>

```mermaid
flowchart LR
  subgraph SIGNUP[Sign-up]
    P1["User password"] --> S1["Add random SALT"] --> H1["Slow hash<br/>bcrypt / Argon2"] --> DB[("Store salt + hash<br/>NEVER the password")]
  end
  subgraph LOGIN[Login]
    P2["Typed password"] --> S2["Add stored salt"] --> H2["Hash again"] --> C{"Same as<br/>stored hash?"}
  end
  DB --> C
  C -- Yes --> OK["Allow (then OTP for 2FA)"]
  C -- No --> NO["Deny; lock after<br/>5 wrong tries"]
```

</details>
<!-- /fig -->

| Good practice | Why |
|---|---|
| Long passwords / passphrases, no reuse | Resist guessing |
| **Store only salted hashes** | Leaked database doesn't reveal passwords |
| **Account lockout / CAPTCHA** | Stops brute-force and bots |
| **OTP / two-factor (2FA, MFA)** | Password alone is not enough |
| One-time passwords (OTP) | Can't be reused |
| Password managers | Unique strong password per site |
| HTTPS for login pages | Password not sniffed |

**Attacks on passwords:** brute force, dictionary, phishing, keylogging, **credential stuffing** (reusing leaked passwords), shoulder surfing.
**Authentication factors:** something you **know** (password), **have** (phone/OTP, smart card), **are** (fingerprint, face). Newer: **passkeys** (public-key login with no password).

---

<a id="u10-t-dsig"></a>
<a id="u10-107-digital-signatures-"></a>
## 10.7 Digital signatures 🟠

> **Definition:** *A digital signature is an electronic, cryptographic "signature" created by **hashing a message and encrypting the hash with the sender's private key**. Anyone can verify it with the sender's public key, which proves **who sent the message (authentication)**, that it **was not changed (integrity)**, and that the sender **cannot deny it (non-repudiation)**.*

**Kid version:** you seal a letter with your **special wax stamp** that only you own. Everyone knows what your stamp looks like (public key), so they can check it, but no one else can make it (private key).

![Fig 10.6: Digital signature creation and verification](assets/10_digital_signature.png)

*Fig 10.6: Creating (top) and verifying (bottom) a digital signature. **Draw this** whenever "digital signature" is asked.*

**Steps: signing**
1. Hash the message (SHA-256) → message digest.
2. Encrypt the digest with the **sender's private key** → digital signature.
3. Send message + signature (+ sender's certificate).

**Steps: verifying**
1. Hash the received message → digest 1.
2. Decrypt the signature with the **sender's public key** → digest 2.
3. If digest 1 = digest 2 → genuine and unchanged; otherwise reject.

**Legal status in India:** IT Act 2000 **Sec 3** (authentication of electronic records using an asymmetric crypto system and hash function), **Sec 3A** (electronic signatures), **Sec 5** (legal recognition of e-signatures). Used for income-tax e-filing, MCA21, e-tendering, GST.

| Digital signature gives | Does NOT give |
|---|---|
| Authentication, integrity, non-repudiation | Confidentiality (the message itself is not encrypted unless you also encrypt it) |

---

<a id="u10-t-dcert"></a>
<a id="u10-108-digital-certificates-"></a>
## 10.8 Digital certificates 🟠

> **Definition:** *A digital certificate is an electronic document, issued and **digitally signed by a trusted Certification Authority (CA)**, that **binds a public key to the identity of its owner** (person, company or website). It is the "digital ID card" or "digital passport" of the Internet.*

![Fig 10.7: X.509 certificate structure](assets/10_x509.png)

*Fig 10.7: Fields of an X.509 v3 digital certificate*

**How it is obtained:** generate key pair → send public key + identity proof to the **RA/CA** → CA verifies → CA signs the certificate → certificate published; revoked via **CRL/OCSP** if compromised.

**Types:** SSL/TLS (server) certificates (DV, OV, EV levels), personal/individual certificates, code-signing certificates, e-mail (S/MIME) certificates. In India, **Digital Signature Certificates (DSCs)** are issued by CAs licensed by the **CCA** (Class 3 DSCs are used for e-filing and e-tendering).

<a id="u10-digital-signature-vs-digital-certificate-likely-comparison"></a>
### Digital signature vs digital certificate (likely comparison)

| Point | Digital signature | Digital certificate |
|---|---|---|
| What | Encrypted hash of a message | Electronic ID linking a public key to its owner |
| Made by | **Sender**, with their **private key** | **CA**, with the CA's private key |
| Purpose | Prove a **message** is authentic, unchanged, undeniable | Prove a **public key** belongs to a person/site |
| Attached to | Each document/message | The owner (valid for 1–2 years) |
| Standard | RSA/DSA/ECDSA + SHA | **X.509** |
| Analogy | Your signature on a cheque | Your PAN/Aadhaar card proving who you are |

**One-line link:** *the certificate tells the receiver which public key to use to check the signature, and that the key truly belongs to the sender.*

---

<a id="u10-unit-10-15-mark-answer-skeleton-matches-c-10-of-2024-25"></a>
## Unit 10: 15-mark answer skeleton (matches C-10 of 2024-25)

| Part | Headings | Draw |
|---|---|---|
| (a) Firewall + benefits [5] | Definition → working (rule base, choke point) → 6–8 benefits | **Fig 10.10** (DMZ) |
| (b) Functions in e-commerce [5] | 8–10 functions (protect servers, DMZ, filtering, WAF, VPN, logging, DDoS) | Fig 10.8 (decision flow) |
| (c) Categories [5] | Packet filter, stateful, circuit-level, application proxy, NGFW + architectures; limitations | **Fig 10.9** |

Full answer: [PYQ 2024-25, Q10](#pyq-q10).

**Possible future 15-marker:** "(a) Digital signature, (b) digital certificate, (c) difference". Use Figs 10.6, 10.7 and the comparison table above.

---

<a id="u10-likely-mcqs-unit-10"></a>
## Likely MCQs (Unit 10)

1. A firewall that works at the application layer is a: (a) packet filter (b) proxy / application gateway (c) circuit gateway (d) router
2. The zone between two firewalls holding public servers is the: (a) VAN (b) DMZ (c) LAN (d) CRL
3. A digital signature is created with the sender's: (a) public key (b) private key (c) session key (d) password
4. X.509 is a standard for: (a) EDI (b) digital certificates (c) firewalls (d) hashing
5. Which provides non-repudiation? (a) symmetric encryption (b) digital signature (c) firewall (d) CAPTCHA
6. In India, CAs are licensed by the: (a) RBI (b) CCA (c) TRAI (d) NPCI
7. For 10 users, symmetric encryption needs how many keys (one per pair)? (a) 10 (b) 20 (c) 45 (d) 100
8. Storing passwords safely means storing: (a) plaintext (b) salted hashes (c) encrypted with DES only (d) in cookies
9. A list of cancelled certificates is called a: (a) ACL (b) CRL (c) DNS (d) PKI
10. SOCKS is associated with the: (a) packet filter (b) circuit-level gateway (c) WAF (d) VPN

<details><summary>Answers</summary>

1-b, 2-b, 3-b, 4-b, 5-b, 6-b, 7-c (10×9/2 = 45), 8-b, 9-b, 10-b
</details>

<a id="u10-pyqs-from-this-unit"></a>
## PYQs from this unit

| Question | Marks | Solution |
|---|---|---|
| Firewall: benefits; functions in e-commerce; categories (C-10) | 15 | [Solved](#pyq-q10) |
| Related: SET (B-4), payment risks (C-7b) | 5, 7 | [Q4](#pyq-q4), [Q7](#pyq-q7) |


---

<a id="u11-start"></a>

<a id="u11-unit-11--enterprise-resource-planning-erp"></a>
# Unit 11 · Enterprise Resource Planning (ERP)

[⬅ Unit 10](#u10-start) · [README](#readme-start) · [Revision sheet ➡](#u99-start)

**Syllabus (10 L):** Features, capabilities and overview of commercial software; re-engineering work processes for IT applications; business process redesign; knowledge engineering and data warehouse. Business modules: finance, manufacturing (production), human resources, plant maintenance, materials management, quality management, sales & distribution. ERP market: ERP market place, SAP AG, PeopleSoft, BAAN, JD Edwards, Oracle Corporation. ERP present and future: EAI, ERP and e-commerce, ERP and Internet, future directions in ERP.

**PYQ hits: 0 in 2024-25.** ⚠️ **But this is the biggest unit (10 of 39 lecture hours, 26%).** A full Group C question on ERP is quite possible next time. Tier 🟠: learn the **exam-ready core** below (definition, features, modules, BPR, vendors, EAI, ERP + e-commerce).

| Topic | Tier | PYQ hits |
|---|---|---|
| [11.1 What is ERP? Evolution, features, capabilities, benefits](#u11-t-erp) | 🟠 | – |
| [11.2 ERP implementation lifecycle](#u11-t-lifecycle) | 🟠 | – |
| [11.3 BPR: re-engineering work processes, BPR vs TQM](#u11-t-bpr) | 🟠 | – |
| [11.4 Knowledge engineering & data warehouse](#u11-t-dw) | 🟢 | – |
| [11.5 Business modules](#u11-t-modules) | 🟠 | – |
| [11.6 ERP market: SAP, Oracle, PeopleSoft, BAAN, JD Edwards](#u11-t-market) | 🟠 | – |
| [11.7 EAI (Enterprise Application Integration)](#u11-t-eai) | 🟢 | – |
| [11.8 ERP & e-commerce, ERP & Internet, future of ERP](#u11-t-future) | 🟠 | – |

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

<a id="u11-t-erp"></a>
<a id="u11-111-what-is-erp-"></a>
## 11.1 What is ERP? 🟠

> **Definition:** *Enterprise Resource Planning (ERP) is an **integrated software package** that uses **one central database** to connect and automate all the main business functions of an organisation (finance, HR, production, materials, sales and more), so that information flows **across departments in real time**.*

**Kid version:** in a school without ERP, the library, the fee office and the exam cell each keep their own notebook about you, and the notebooks disagree. ERP gives the whole school **one big shared notebook**: change your address once, and everyone sees it.

The term "ERP" was coined by the research firm **Gartner** around **1990**.

<a id="u11-evolution"></a>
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

<a id="u11-features"></a>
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

<a id="u11-capabilities-what-erp-lets-a-company-do"></a>
### Capabilities (what ERP lets a company do)
- Run end-to-end processes: **order-to-cash**, **procure-to-pay**, **hire-to-retire**, **plan-to-produce**.
- Plan resources (material, machine, money, manpower) together.
- Consolidate finances across branches and countries.
- Support decisions with accurate, timely data.

<a id="u11-benefits-vs-limitations"></a>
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

<a id="u11-t-lifecycle"></a>
<a id="u11-112-erp-implementation-lifecycle-"></a>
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

<a id="u11-t-bpr"></a>
<a id="u11-113-re-engineering-work-processes-business-process-redesign--re-engineering-bpr-"></a>
## 11.3 Re-engineering work processes: Business Process Redesign / Re-engineering (BPR) 🟠

> **Definition (Hammer & Champy, 1993):** *BPR is "the **fundamental rethinking** and **radical redesign** of business processes to achieve **dramatic improvements** in critical, contemporary measures of performance, such as **cost, quality, service and speed**."*

**Kid version:** instead of making the old bicycle slightly faster, you ask, "Do we even need a bicycle? Maybe a bus is better," and you redesign from a clean slate.

**Origin:** Michael Hammer, *"Reengineering Work: Don't Automate, Obliterate"*, Harvard Business Review, **1990**.

**Famous example:** **Ford's accounts payable**. Instead of matching three paper documents (PO, receiving note, invoice), Ford moved to "invoiceless" processing with a shared database and cut its accounts-payable headcount by about **75%**.

<a id="u11-steps-of-bpr-davenport--shorts-5-steps"></a>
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

<a id="u11-bpr-vs-tqm-likely-comparison"></a>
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

<a id="u11-t-dw"></a>
<a id="u11-114-knowledge-engineering-and-data-warehouse-"></a>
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

<a id="u11-oltp-erp-vs-olap-data-warehouse"></a>
### OLTP (ERP) vs OLAP (data warehouse)

| Point | OLTP (ERP database) | OLAP (data warehouse) |
|---|---|---|
| Purpose | Run daily operations | Analyse and decide |
| Data | Current, detailed | Historical, summarised |
| Operations | Insert/update many small transactions | Read-mostly, complex queries |
| Users | Clerks, operators | Managers, analysts |
| Example | Post a sales order | "Sales by region for 5 years" |

---

<a id="u11-t-modules"></a>
<a id="u11-115-erp-business-modules-"></a>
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

<a id="u11-how-modules-work-together-order-to-cash"></a>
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

<a id="u11-t-market"></a>
<a id="u11-116-erp-market-market-place-and-vendors-"></a>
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

<a id="u11-sap-vs-oracle-vs-peoplesoft-vs-baan-vs-jd-edwards-quick-compare"></a>
### SAP vs Oracle vs PeopleSoft vs BAAN vs JD Edwards (quick compare)

| Point | SAP | Oracle | PeopleSoft | BAAN | JD Edwards |
|---|---|---|---|---|---|
| Origin | Germany | USA | USA | Netherlands | USA |
| Best known for | Full integrated suite | Database + apps | HR | Manufacturing | AS/400 mid-market |
| Status today | Independent leader | Independent leader | Oracle product | Infor LN | Oracle product |

**Other ERP products to name:** Microsoft Dynamics 365, Infor, Epicor, Sage, Workday (HR/finance cloud); Indian: **Ramco Systems**, **Tally** (accounting); open-source: **Odoo**, **ERPNext**.

---

<a id="u11-t-eai"></a>
<a id="u11-117-enterprise-application-integration-eai-"></a>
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

<a id="u11-t-future"></a>
<a id="u11-118-erp-and-e-commerce-erp-and-the-internet-future-of-erp-"></a>
## 11.8 ERP and e-commerce, ERP and the Internet, future of ERP 🟠

<a id="u11-erp--e-commerce-integration"></a>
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

<a id="u11-erp-and-the-internet"></a>
### ERP and the Internet
- **Web-enabled ERP:** users work through a browser, from anywhere.
- **ERP II / extended ERP:** ERP extended to suppliers and customers via portals, SCM and CRM.
- **Cloud ERP (SaaS):** rent ERP online (e.g. SAP S/4HANA Cloud, Oracle Fusion Cloud ERP, NetSuite): lower upfront cost, automatic upgrades.
- **E-procurement** and **e-marketplaces** linked to MM.
- **Mobile ERP:** approvals and reports on phones.

<a id="u11-future-directions-in-erp"></a>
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

<a id="u11-unit-11-likely-15-mark-questions--skeletons"></a>
## Unit 11: likely 15-mark questions + skeletons

| Possible question | Headings | Draw |
|---|---|---|
| What is ERP? Features; explain modules | Definition → evolution → features table → 7 modules with 2–3 functions each | **Fig 11.2** wheel |
| What is BPR? Steps; BPR vs TQM; role of IT | Hammer definition → Ford example → 5 steps → principles → comparison table | Fig 11.6 |
| ERP market: compare SAP, Oracle, PeopleSoft, BAAN, JDE | Market place → vendor table → present trends | Fig 11.8 |
| EAI; ERP & e-commerce; future of ERP | EAI definition + 3 topologies → integration benefits → future trends | **Fig 11.7**, Fig 11.10 |
| Data warehouse & knowledge engineering | Inmon definition → architecture → OLTP vs OLAP → knowledge engineering steps | **Fig 11.5** |

---

<a id="u11-likely-mcqs-unit-11"></a>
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

<a id="u11-pyqs-from-this-unit"></a>
## PYQs from this unit

No question from Unit 11 in the 2024-25 paper. Practise the five 15-mark questions in the table above.


---

<a id="u99-start"></a>

<a id="u99-99--last-minute-revision-1-block-per-unit"></a>
# 99 · Last-Minute Revision (1 block per unit)

[⬅ README](#readme-start) · Read this the night before and on the morning of the exam. 🔴 = Tier 1.

---

<a id="u99-unit-1--overview--cyber-law--23-marks-last-time"></a>
## Unit 1 · Overview & cyber law 🔴 (23 marks last time)

<img src="assets/01_ecom_framework.png" width="360" alt="E-commerce framework thumbnail">

- **E-commerce** = buying/selling goods, services, info + money transfer over networks. Kalakota's 4 views: **C-B-S-O** (Communications, Business process, Service, Online).
- **Pros** by org / customer / society; **cons** = technical (security, bandwidth, cost) + non-technical (no touch-feel, trust, returns, legal). Mnemonic **STRIDE-L**.
- **Laws (I-C-D-F-G-R-I-P):** IT Act 2000 (in force **17 Oct 2000**; amended 2008, in force 2009) · Consumer Protection (E-Commerce) Rules **2020** · DPDP Act **2023** (consent; up to ₹250 cr) · FDI marketplace-only · GST TCS · RBI · intermediary rules 2021 · IP laws.
- **IT Act sections:** 43 damage (compensation) · 65 source code (3 y / ₹2 L) · 66 hacking (3 y / ₹5 L) · **66A struck down 2015 (Shreya Singhal)** · 66C identity theft · 66D personation · 66F terrorism (life) · 67 obscene · 72 confidentiality.
- **Cyber crime** = computer as tool/target. Prevention **PAUSE-FB**; report on **1930 / cybercrime.gov.in**.
- **Top PYQs:** C-8 (define, pros/cons, rules) · B-2 (cyber crime) · A-I/A-II/A-X.

<a id="u99-unit-2--technologies-wap--16-marks"></a>
## Unit 2 · Technologies, WAP 🔴 (16 marks)

<img src="assets/02_wap_stack.png" width="360" alt="WAP stack thumbnail">

- **Internet** (public) · **Intranet** (staff only, behind firewall) · **Extranet** (intranet + chosen partners via login/VPN).
- **WAP = Wireless Application Protocol**, WAP Forum **1997** (Ericsson, Motorola, Nokia, Unwired Planet); WML; WAP gateway (WSP ⇄ HTTP).
- Stack **"Every Smart Teen Texts Wirelessly"**: WAE, WSP, WTP, **WTLS**, WDP, bearers.
- **Handheld device** = small, portable, battery-powered, one-hand, wireless. Types: phone, PDA, tablet, POS, scanner.
- **M-commerce values:** ubiquity, reachability, localisation, personalisation, convenience.
- **Infrastructure:** network → hardware → system software → e-com platform → security → payment → logistics (+ legal, people).
- **Top PYQs:** C-9 (WAP + importance, handheld, infrastructure) · A-XI.

<a id="u99-unit-3--business-models-"></a>
## Unit 3 · Business models 🟠

<img src="assets/03_party_models.png" width="320" alt="B2B B2C C2C C2B thumbnail">

- **B2B** IndiaMART · **B2C** Amazon · **C2C** OLX · **C2B** freelancers/stock photos · B2G GeM · G2C DigiLocker.
- **8 key elements** "Very Rich Men Can Create Massive Online Malls" (value proposition first!).
- Transaction-type models (Rappa): brokerage, advertising, infomediary, merchant, manufacturer, affiliate, community, subscription, utility.
- E-gov: G2C, G2B, G2G, G2E; SMART govt; stages: information → interaction → transaction → transformation.
- **Top PYQs:** A-III (C2B/C2C), A-XII (key element).

<a id="u99-unit-4--e-strategy-"></a>
## Unit 4 · E-strategy 🟠

- E-strategy = long-term plan for using Internet to reach business goals.
- Turban's phases **"I Fly In Air"**: Initiation, Formulation, Implementation, Assessment.
- Tools: SWOT, Porter's 5 forces, value chain, scenario planning, ROI, balanced scorecard.
- Revenue strategies: cross-sell/upsell, SEO, loyalty/subscription, cart-abandonment fixes, free-shipping threshold.
- **Top PYQ:** A-IV.

<a id="u99-unit-5--four-cs--call-center"></a>
## Unit 5 · Four C's 🔴 (call center)

<img src="assets/05_call_center.png" width="360" alt="Call center thumbnail">

- **4 C's: Convergence, Collaborative computing, Content management, Call center** ("Cool Cats Create Calls").
- Convergence types: network, device, content, industry, service.
- CPD vs CAD: shared model, concurrent engineering, version control.
- Content lifecycle: create → review → store → publish → update → archive; CMS (WordPress); traffic mgmt (CDN, load balancing).
- **Call center:** tasks (queries, complaints, orders, help desk, telemarketing, collections, surveys); **inbound / outbound / blended**; equipment **PBX, ACD, IVR, CTI**, dialer, CRM, headsets, recorder. **CPE** = telecom equipment at the customer's premises.
- **Top PYQs:** B-5 · A-V.

<a id="u99-unit-6--scm-"></a>
## Unit 6 · SCM 🔴

<img src="assets/06_supply_chain_flow.png" width="360" alt="Supply chain flow thumbnail">

- SCM = plan & control flow of **materials (→), information (⇄), money (←)**.
- Challenges **DIVERS-CRT** + **bullwhip effect**; fixes: EDI, portals, CPFR, ERP, RFID.
- **SCP** = plan (forecast, APS); **SCE** = execute: "Our Production Runs Daily Right" (Order planning, Production, Replenishment, Distribution, Reverse logistics).
- Internet shifts power to **buyers**; disintermediation / reintermediation.
- **Top PYQs:** B-3 · A-VI.

<a id="u99-unit-7--e-payment--26-marks-learn-first"></a>
## Unit 7 · E-payment 🔴🔴 (26 marks: learn first!)

<img src="assets/07_ecash_flow.png" width="360" alt="E-cash flow thumbnail"> <img src="assets/07_dual_signature.png" width="360" alt="Dual signature thumbnail">

- Card parties: cardholder, merchant, **issuer**, **acquirer**, network, gateway. Authorise → clear → settle.
- **SET** (Visa + MasterCard, **1996**): certificates, **dual signature** DS = E<sub>KRc</sub>[H(H(PI)∥H(OI))]; merchant can't see card; bank can't see order.
- **E-cheque:** digital cheque signed with payer's private key → payee endorses → bank clearing.
- **E-cash (Chaum, DigiCash):** create coins → **blind** → bank signs + debits → **unblind** → pay → merchant verifies → bank checks **spent-coin DB (double spending)** → credit merchant.
- **EFT:** NEFT (batches, 2005), RTGS (real-time, ≥ ₹2 L, 2004), IMPS (2010), UPI (2016, NPCI).
- **Risks** "Five Thieves Often Lie, Police Find": Fraud, Technical, Operational, Legal, Privacy, Financial crime; protections: TLS, OTP/3-D Secure, tokenisation, PCI-DSS, digital signatures, awareness; RBI zero liability within 3 days.
- **Top PYQs:** C-7 (e-cash 8 + risks 7) · B-4 SET · B-6 EFT.

<a id="u99-unit-8--e-marketing-"></a>
## Unit 8 · E-marketing 🟠

- **Home shopping:** TV (Naaptol, QVC), catalogue, phone, online (BigBasket).
- **E-marketing channels:** SEO, SEM/PPC, social, e-mail, content, affiliate/influencer, display, mobile; metrics CTR, conversion, CPC, CPM, ROI.
- **Tele-marketing:** selling by phone; outbound/inbound; TRAI **TCCCPR 2018**, DND (1909).
- **Top PYQs:** A-VIII, A-IX.

<a id="u99-unit-9--edi--15-marks"></a>
## Unit 9 · EDI 🔴 (15 marks)

<img src="assets/09_edi_layers.png" width="360" alt="EDI layers thumbnail">

- **EDI** = computer-to-computer exchange of business documents in standard format, no re-typing.
- Parts: standards, translator, VAN/AS2, acknowledgement (997). X12 850 = PO, 810 = invoice, 856 = ASN.
- **Layers "Smart Students Take Physics":** Semantic, Standard (EDIFACT/X12), Transport (e-mail/X.400/AS2), Physical (VAN/Internet).
- **EDI agreement (TPA):** parties, standards, communication/VAN, receipt & ack, validity, security, records, confidentiality, liability, disputes. Models: UNCID 1987, ABA 1990, EU 1994.
- **EDIFACT** (UN, 1987, international) vs **X12** (ANSI, USA); **GTDI** = European precursor.
- **DES:** 64-bit block, 56-bit key, 16 Feistel rounds, 8 S-boxes. **RSA:** p=3, q=11 → n=33, φ=20, e=7, d=3; M=2 → C=29 → M=2.
- **Top PYQ:** C-11 (what is EDI, layers, agreement).

<a id="u99-unit-10--security--firewall--15-marks"></a>
## Unit 10 · Security & firewall 🔴 (15 marks)

<img src="assets/10_dmz.png" width="360" alt="DMZ thumbnail"> <img src="assets/10_digital_signature.png" width="360" alt="Digital signature thumbnail">

- Services **CIA + AN**: Confidentiality, Integrity, Availability, Authentication, Non-repudiation.
- **Firewall** = rule-based gatekeeper between trusted and untrusted networks. Benefits: choke point, blocks access, logs, NAT, VPN, compliance.
- E-com functions: protect servers, allow only 443, **DMZ**, WAF vs SQL injection, VPN for partners, logging, DDoS.
- **Categories "People Seldom Climb Apple Nets":** Packet filter (L3/4), Stateful, Circuit-level (L5, SOCKS), Application proxy (L7), Next-gen. Architectures: bastion, dual-homed, screened host, screened subnet.
- **Symmetric** (DES, AES; 1 key; fast) vs **asymmetric** (RSA; key pair; slow; signatures).
- **Digital signature:** hash → encrypt with **sender's private key**; verify with **public key** → authentication, integrity, non-repudiation.
- **Digital certificate (X.509):** CA-signed; binds public key to identity; India: CCA licenses CAs.
- **Top PYQs:** C-10 · (related B-4, C-7b).

<a id="u99-unit-11--erp--0-marks-last-time-but-10-lecture-hours"></a>
## Unit 11 · ERP 🟠 (0 marks last time, but 10 lecture hours)

<img src="assets/11_erp_wheel.png" width="300" alt="ERP wheel thumbnail">

- **ERP** = integrated package, **one central database**, real-time across departments. Term by Gartner (~1990). MRP → MRP II → ERP → ERP II → cloud.
- Modules **"Fat Monkeys Hate Peeling Mangoes Quite Slowly"**: Finance, Manufacturing (PP), HR, Plant Maintenance, Materials Mgmt, Quality Mgmt, Sales & Distribution.
- **BPR** (Hammer 1990; Hammer & Champy 1993): "fundamental rethinking and radical redesign… dramatic improvements in cost, quality, service, speed". Ford AP example. BPR (radical) vs TQM (incremental).
- **Data warehouse** (Inmon): subject-oriented, integrated, time-variant, non-volatile (**SITN**); ETL → DW → OLAP / data mining.
- Vendors: **SAP** 1972 Germany (R/3 1992, S/4HANA 2015) · **Oracle** 1977 (bought PeopleSoft 2005) · **PeopleSoft** 1987 (HR) · **JD Edwards** 1977 (AS/400) · **BAAN** 1978 Netherlands (→ Infor).
- **EAI:** point-to-point (n(n−1)/2 links) vs hub-and-spoke vs bus (ESB).
- ERP + e-commerce: live stock/price on site, auto order entry, tracking, invoicing. Future: cloud, AI, IoT, mobile, two-tier.

---

<a id="u99-group-a-rapid-fire-cover-the-answer-say-it-aloud"></a>
## Group A rapid-fire (cover the answer, say it aloud)

| Q | A |
|---|---|
| WAP full form | Wireless Application Protocol |
| C2B / C2C | Consumer-to-Business / Consumer-to-Consumer |
| 4 C's | Convergence, Collaborative computing, Content mgmt, Call center |
| EDI | Electronic Data Interchange |
| SET | Secure Electronic Transaction (Visa + MasterCard) |
| EFT | Electronic Funds Transfer |
| ACD / IVR / CTI | Automatic Call Distributor / Interactive Voice Response / Computer Telephony Integration |
| CPE | Customer Premises Equipment |
| VAN | Value-Added Network |
| UN/EDIFACT | UN rules for EDI For Administration, Commerce and Transport |
| DES key / block | 56-bit key, 64-bit block, 16 rounds |
| RSA inventors | Rivest, Shamir, Adleman (1977) |
| DMZ | Demilitarised zone between two firewalls |
| PKI / CA | Public Key Infrastructure / Certification Authority |
| ERP | Enterprise Resource Planning |
| BPR | Business Process Re-engineering |
| EAI | Enterprise Application Integration |
| SCP / SCE | Supply Chain Planning / Supply Chain Execution |
| IT Act in force | 17 October 2000 |
| UPI operator | NPCI |


---

<a id="pyq-start"></a>

<a id="pyq-pyq-2024-25--e-commerce--erp-fully-solved"></a>
# PYQ 2024-25 · E-Commerce & ERP: fully solved

**Paper code:** PECAIDS702A / PECAIML702A / PECICB701C · **Time:** 3 hours · **Full marks:** 70 · Source: `AIML 7th SEM.pdf` (last pages)

[⬅ README](#readme-start) · [PYQ analysis](#u00-start)

> ✍️ The paper asks for answers **"in their own words"**. Read these model answers, understand them, then **write them in your own sentences**. Draw every diagram marked **"Draw"**.
>
> 🔁 = the same idea appears elsewhere in this paper (no other years are on file yet).

**Jump to:** [Q1 Group A](#pyq-q1) · [Q2](#pyq-q2) · [Q3](#pyq-q3) · [Q4](#pyq-q4) · [Q5](#pyq-q5) · [Q6](#pyq-q6) · [Q7](#pyq-q7) · [Q8](#pyq-q8) · [Q9](#pyq-q9) · [Q10](#pyq-q10) · [Q11](#pyq-q11)

---

<a id="pyq-q1"></a>
<a id="pyq-q1--group-a-answer-any-ten-1--10"></a>
## Q1 · Group A (answer any ten, 1 × 10)

| # | Question | Answer (1 mark) | Notes |
|---|---|---|---|
| I | Write one importance of cyber law. | Cyber law gives **legal recognition to electronic transactions and digital signatures** and **punishes cyber crimes** (IT Act 2000), so people can trust e-commerce. | 🔁 B-2, C-8c · [Unit 1](#u01-t-cyberlaw) |
| II | What does E-Commerce represent? | It represents **buying and selling goods, services and information, and transferring money, over electronic networks (mainly the Internet)**, i.e. doing business electronically. | 🔁 C-8a · [Unit 1](#u01-t-definition) |
| III | What is the full form of C2B and C2C? | **C2B = Consumer-to-Business; C2C = Consumer-to-Consumer.** | [Unit 3](#u03-t-party) |
| IV | Mention 1 strategy to improve your E-Commerce revenue. | **Personalised recommendations with cross-selling/up-selling** ("frequently bought together"), which raises the average order value. *(Also valid: SEO/digital marketing, loyalty/subscription programmes, reducing cart abandonment.)* | [Unit 4](#u04-t-revenue) |
| V | What are the 4 C's in E-Commerce? | **Convergence, Collaborative computing, Content management and Call center.** | 🔁 B-5 · [Unit 5](#u05-t-fourcs) |
| VI | What is supply chain management? | SCM is the **planning and control of the flow of materials, information and money** from suppliers through manufacturers, distributors and retailers to the final customer, at the lowest cost. | 🔁 B-3 · [Unit 6](#u06-t-scm) |
| VII | What is e-cheque? | An **electronic version of a paper cheque**, containing payer, payee, amount and date, **signed with the payer's digital signature**, sent online and cleared through banks. | 🔁 C-7 · [Unit 7](#u07-t-echeque) |
| VIII | What is tele marketing? | **Marketing and selling products or services over the telephone** (calls/SMS) by agents, to generate leads, take orders or do surveys. | [Unit 8](#u08-t-telemarketing) |
| IX | Give one example of Home-shopping. | Ordering groceries on **BigBasket** (or shopping on **Amazon.in**, or a TV shopping channel like **Naaptol**) with home delivery. | [Unit 8](#u08-t-home-shopping) |
| X | What are the disadvantages of E-Commerce? | **Security and privacy risks** (fraud, hacking), **no touch-and-feel** of products, and **dependence on Internet and delivery** (returns, delays). | 🔁 C-8b · [Unit 1](#u01-t-advantages) |
| XI | What is the full form of WAP? | **Wireless Application Protocol.** | 🔁 C-9a · [Unit 2](#u02-t-wap) |
| XII | State the key element of a business model used in E-Commerce. | The **value proposition** (why the customer should buy from you), supported by the **revenue model** (how the firm earns money). | [Unit 3](#u03-t-key-elements) |

**Tip:** skip the two you are least sure of. IV and XII have several correct answers; write one clearly.

---

<a id="pyq-group-b-answer-any-three-5--3"></a>
## Group B (answer any three, 5 × 3)

<a id="pyq-q2"></a>
<a id="pyq-q2--what-is-a-cyber-crime-what-are-the-different-measures-to-prevent-cyber-crime-5"></a>
### Q2 · What is a cyber crime? What are the different measures to prevent cyber crime? [5]
🔁 Linked: A-I, C-8c · Notes: [Unit 1, §1.8](#u01-t-cybercrime)

**Cyber crime** is any illegal act in which a **computer, smartphone or network is used as a tool, is the target, or both**: for example stealing money or data, cheating people, or damaging computer systems. In India such acts are punished under the **Information Technology Act 2000** (amended 2008).

**Types of cyber crime:**
- **Against individuals:** phishing, identity theft (Sec 66C), cheating by personation (Sec 66D), cyber stalking and bullying.
- **Against property/money:** credit-card and online-banking fraud, software piracy.
- **Against organisations:** hacking (Sec 66), data breaches, ransomware, denial-of-service (DoS) attacks.
- **Against society:** cyber terrorism (Sec 66F), publishing obscene material (Sec 67).

**Measures to prevent cyber crime:**
1. **Strong, unique passwords and two-factor authentication** (password + OTP).
2. **Never share OTP, PIN or passwords**; ignore lottery/KYC/"refund" messages; check the website URL and the **HTTPS padlock**.
3. **Antivirus and regular updates/patches** to close security holes.
4. **Firewalls and intrusion-detection systems** on company networks.
5. **Encryption** of data in transit (SSL/TLS) and in storage.
6. **Regular backups**, so ransomware cannot hold data hostage.
7. **Access control and employee training** inside organisations.
8. **Legal reporting**: report to the **National Cyber Crime Reporting Portal (cybercrime.gov.in)** or call helpline **1930**; CERT-In issues alerts.

**Conclusion:** cyber crime is fought by **technology + awareness + law** together.

*Draw:* [Fig 1.6 types-of-cyber-crime tree](assets/01_cybercrime_types.png).

---

<a id="pyq-q3"></a>
<a id="pyq-q3--what-are-the-challenges-in-supply-chain-management-5"></a>
### Q3 · What are the challenges in supply chain management? [5]
🔁 Linked: A-VI · Notes: [Unit 6, §6.2](#u06-t-challenges)

**Supply chain management (SCM)** is the planning and control of the flow of **materials, information and money** from suppliers to manufacturers, distributors, retailers and finally customers.

![Fig 6.2: Supply chain flows](assets/06_supply_chain_flow.png)

**Challenges:**
1. **Demand uncertainty:** it is hard to forecast how much customers will buy, especially in festival sales.
2. **Bullwhip effect:** small changes in customer demand grow into large swings in orders further up the chain.
3. **Inventory management:** too much stock raises cost; too little causes stock-outs and lost sales.
4. **Lack of visibility and information sharing** between partners, so decisions are made on old data.
5. **High logistics cost and last-mile delivery** problems (traffic, poor addresses, rural areas).
6. **Returns (reverse logistics):** e-commerce, especially fashion, has many returns, which are costly.
7. **Supplier risk:** late, low-quality or single-source suppliers.
8. **Disruptions:** pandemics (COVID-19), strikes, natural disasters, blocked shipping routes.
9. **Technology integration:** old systems that can't talk to partners' systems.
10. **Rising customer expectations** (same-day delivery, free returns) and **regulation** (GST e-way bills).

**How firms tackle them:** sharing data through **EDI and supply-chain portals**, **CPFR** (collaborative planning, forecasting and replenishment), ERP/SCM software, RFID/GPS tracking, multiple suppliers and safety stock.

---

<a id="pyq-q4"></a>
<a id="pyq-q4--discuss-about-secure-electronic-transaction-5"></a>
### Q4 · Discuss about Secure Electronic Transaction. [5]
🔁 Linked: C-7b, C-10 · Notes: [Unit 7, §7.3](#u07-t-set)

**SET (Secure Electronic Transaction)** is an open security protocol developed by **Visa and MasterCard in 1996** (with IBM, Microsoft, Netscape, RSA, VeriSign and others) to protect **credit-card payments over the Internet**.

**Participants:** cardholder, merchant, issuer (cardholder's bank), acquirer (merchant's bank), **payment gateway**, **certification authority (CA)**.

**Security services:**
- **Confidentiality** of payment data (encryption).
- **Integrity** of messages (hashing + RSA digital signatures).
- **Authentication** of cardholder and merchant (X.509 digital certificates).

**Dual signature (key idea):** the customer's **Order Information (OI)** goes to the merchant, and the **Payment Information (PI)** (card number) goes, encrypted, to the bank via the payment gateway. Both are linked by one signature:
**DS = E<sub>KRc</sub>[ H( H(PI) ∥ H(OI) ) ]**. The merchant cannot see the card number, and the bank cannot see what was bought.

![Fig 7.5: SET dual signature](assets/07_dual_signature.png)

**Transaction steps:** (1) customer and merchant get certificates → (2) customer sends purchase request; merchant returns its certificate → (3) customer sends OI + encrypted PI + dual signature → (4) merchant asks the payment gateway for authorisation → (5) gateway checks with the issuer and approves → (6) merchant confirms the order and ships → (7) merchant sends a capture request to get paid.

**Note:** SET was secure but complex (every customer needed wallet software and a certificate), so in practice it was replaced by **SSL/TLS + 3-D Secure (OTP)**.

---

<a id="pyq-q5"></a>
<a id="pyq-q5--discuss-about-a-call-center-with-respect-to-tasks-handled-mode-of-operation-and-equipment-required-5"></a>
### Q5 · Discuss about a call center with respect to tasks handled, mode of operation and equipment required. [5]
🔁 Linked: A-V · Notes: [Unit 5, §5.5](#u05-t-callcenter)

A **call center** is a centralised office where trained agents, supported by telephone and computer systems, handle large volumes of customer calls, incoming and outgoing, for support, sales and service. It is one of the **4 C's** of e-commerce.

**Tasks handled:**
- Customer queries ("Where is my order?") and **complaint handling**.
- **Order taking**, bookings and reservations.
- **Technical help desk** support.
- **Tele-marketing** and sales, lead generation.
- Payment collection and reminders.
- Surveys and customer feedback.
- Account services (card blocking, address change).

**Mode of operation:**
- **Inbound:** customers call in (toll-free 1800 help-lines); uses ACD and IVR.
- **Outbound:** agents call customers (telemarketing, collections, surveys); uses **predictive/auto dialers**.
- **Blended:** the same agents handle both.
- Run **in-house or outsourced (BPO)**, often **24×7 in shifts**; today also cloud/work-from-home centers.

**Equipment required:**
| Equipment | Job |
|---|---|
| **EPABX/PBX** | Call center's own telephone switch (Customer Premises Equipment) |
| **ACD** (Automatic Call Distributor) | Queues calls, routes each to a free/skilled agent |
| **IVR** (Interactive Voice Response) | "Press 1 for…" self-service menu |
| **CTI** (Computer Telephony Integration) | Shows caller's details on the agent's screen |
| **Predictive dialer** | Automatic outbound dialling |
| Agent PC + **headset**, **CRM software** | Talk and record the customer's case |
| **Call recorder**, supervisor dashboard, workforce management | Quality and planning |

*Draw:* ![Fig 5.6: Call center architecture](assets/05_call_center.png)

---

<a id="pyq-q6"></a>
<a id="pyq-q6--discuss-about-electronic-funds-transfer-5"></a>
### Q6 · Discuss about electronic funds transfer. [5]
🔁 Linked: C-7 · Notes: [Unit 7, §7.6](#u07-t-eft)

**Electronic Funds Transfer (EFT)** is the transfer of money from one bank account to another **electronically, through computer and communication networks**, without cash or paper cheques.

**How it works:**
1. The payer gives an instruction (net banking, mobile app, ATM, standing order).
2. The payer's bank checks the balance and **debits** the account.
3. The message passes through a **central clearing/switching system** (RBI for NEFT/RTGS; NPCI for IMPS/UPI).
4. The beneficiary's bank **credits** the receiver; both get confirmations.
5. Banks **settle** among themselves through their accounts with the RBI.

![Fig 7.8: EFT flow](assets/07_eft_flow.png)

**Types:** direct deposit (salary), direct debit/auto-debit (EMI, bills via **NACH**), wire transfer, ATM/POS card transfers, online/mobile transfers.

**EFT systems in India:**
| System | Feature |
|---|---|
| **NEFT** (2005) | Half-hourly batches; no minimum; 24×7 since 2019 |
| **RTGS** (2004) | Real-time, one by one; minimum ₹2 lakh; 24×7 since 2020 |
| **IMPS** (2010, NPCI) | Instant, 24×7 |
| **UPI** (2016, NPCI) | Instant via virtual address/QR on phone |

**Advantages:** fast, cheap, safe, 24×7, automatic record, less cash and paper.
**Disadvantages:** fraud and phishing risk, hard to reverse mistakes, needs connectivity, occasional technical failures.
Regulated by the **RBI** under the **Payment and Settlement Systems Act 2007**.

---

<a id="pyq-group-c-answer-any-three-15--3"></a>
## Group C (answer any three, 15 × 3)

<a id="pyq-q7"></a>
<a id="pyq-q7--a-what-are-the-steps-involved-during-transaction-flow-in-e-cash-system-8-b-discuss-about-the-risks-involved-in-electronic-payment-system-7"></a>
### Q7 · (a) What are the steps involved during transaction flow in e-cash system? [8] (b) Discuss about the risks involved in electronic payment system. [7]
🔁 Linked: A-VII, B-4, B-6 · Notes: [Unit 7](#u07-t-ecash)

<a id="pyq-a-transaction-flow-in-an-e-cash-system-8"></a>
#### (a) Transaction flow in an e-cash system [8]

**E-cash (electronic cash)** is digital money made of **bank-signed digital "coins"**, each with a unique serial number, stored in an **electronic wallet** and spent online. Like real cash it can be **anonymous**. It was pioneered by **David Chaum (DigiCash)** using **blind signatures**.

**Parties:** customer (with e-wallet), **e-cash bank (mint)**, merchant (and the merchant's bank, often the same e-cash bank).

*Draw:*
![Fig 7.7: E-cash transaction flow](assets/07_ecash_flow.png)

**Steps:**
1. **Account opening:** the customer opens an account with an e-cash bank, deposits real money and installs **wallet software**. The wallet gets the bank's **public key**.
2. **Coin creation:** the wallet generates digital coins of chosen values, each with a **random serial number**.
3. **Blinding:** the wallet multiplies each coin by a secret random "blinding factor", so the bank **cannot see the serial numbers**.
4. **Withdrawal and signing:** the bank **signs the blinded coins with its private key** (one key per denomination) and **debits** the customer's account by the same amount.
5. **Unblinding and storing:** the wallet removes the blinding factor. The coins now carry a **valid bank signature** on serial numbers the bank never saw, and are stored on the PC/phone/smart card.
6. **Payment:** at checkout the customer sends the required coins (encrypted) to the merchant.
7. **Verification:** the merchant checks the bank's signature with the bank's **public key** (proves the coins are genuine).
8. **Deposit and double-spending check:** the merchant forwards the coins to the bank. The bank looks up the serial numbers in its **database of spent coins**:
   - if **new** → coins are valid; the bank **credits the merchant** and records the serial numbers as spent;
   - if **already spent** → the payment is **rejected** (double spending).
9. **Completion:** the merchant delivers the goods/service and a receipt.

**Blind signature in one line:** the customer sends m·rᵉ; the bank returns (m·rᵉ)ᵈ = mᵈ·r; dividing by r gives mᵈ, the bank's signature on m, which the bank never saw. This gives **anonymity**.

**Properties of e-cash:** monetary value, security, **anonymity**, **untraceability**, **double-spending prevention**, portability, divisibility, transferability.

**Online vs offline e-cash:** in online e-cash (DigiCash) the bank checks at the time of sale. In offline e-cash (e.g. Mondex smart card) the check happens later, and a double spender's identity is revealed. A modern relative is the RBI's **e-Rupee (CBDC)**, piloted from 2022.

<a id="pyq-b-risks-in-electronic-payment-systems-7"></a>
#### (b) Risks in electronic payment systems [7]

**E-payment risks** are the dangers of losing **money, data or trust** when paying electronically.

| Group | Risk | Example |
|---|---|---|
| **1. Fraud & theft** | Card fraud, stolen credentials, **identity theft**, account takeover | Card details used for foreign purchases |
| **2. Social engineering** | **Phishing, vishing, smishing**, fake UPI collect requests, QR-code scams | "KYC expired, share OTP" |
| **3. Technical attacks** | **Hacking/data breaches** of merchant databases, **man-in-the-middle / sniffing** on public Wi-Fi, **malware** (keyloggers, banking trojans, screen-sharing apps), **DoS** on gateways | Leak of stored card numbers |
| **4. E-cash specific** | **Double spending**, replay of coins, loss of wallet file | Same coin spent twice |
| **5. Operational** | System downtime, failed transactions (debited but not credited), insider fraud | Server outage on sale day |
| **6. Legal / disputes** | **Repudiation** (customer denies a payment), chargeback fraud, unclear jurisdiction | False "I didn't buy" claim |
| **7. Privacy** | Profiling and misuse of payment data | Selling purchase histories |
| **8. Financial crime** | **Money laundering** through anonymous wallets/mule accounts | Layering money via wallets |

**Protections:**
- **Encryption (SSL/TLS)** and **digital certificates** against sniffing and spoofing.
- **Two-factor authentication**: OTP, **3-D Secure**, UPI PIN, biometrics.
- **Digital signatures** (SET, e-cheque) for integrity and **non-repudiation**.
- **Tokenisation** and **PCI-DSS** for stored card data.
- **Firewalls, IDS, patching** for servers.
- **AI-based fraud monitoring**, transaction limits and SMS alerts.
- **KYC/AML** rules; e-cash spent-coin database.
- **Customer awareness:** never share OTP/PIN.
- **RBI rule (2017):** zero liability for the customer if a third-party fraud is reported within **3 working days**; report to **1930 / cybercrime.gov.in**.

**Conclusion:** e-payments are convenient, but safe use needs **technology (encryption, 2FA), regulation (RBI, IT Act) and user awareness** together.

---

<a id="pyq-q8"></a>
<a id="pyq-q8--a-define-e-commerce-5-b-describe-some-of-the-advantages-and-limitations-of-e-commerce-5-c-what-are-the-rules-and-regulations-for-controlling-e-commerce-5"></a>
### Q8 · (a) Define E-Commerce. [5] (b) Describe some of the advantages and limitations of E-Commerce. [5] (c) What are the rules and regulations for controlling E-Commerce? [5]
🔁 Linked: A-I, A-II, A-X, B-2 · Notes: [Unit 1](#u01-start)

<a id="pyq-a-define-e-commerce-5"></a>
#### (a) Define e-commerce [5]

**E-commerce (electronic commerce)** is the **buying and selling of goods, services and information, and the transfer of funds, through electronic networks, mainly the Internet**.

**Kalakota and Whinston** define it from four perspectives:
- **Communications:** delivery of information, products/services or payments over telephone lines, computer networks or other electronic means.
- **Business process:** application of technology towards the **automation of business transactions and workflows**.
- **Service:** a tool that helps firms, consumers and managers **cut service costs** while improving the quality of goods and speed of delivery.
- **Online:** the capability of **buying and selling products and information on the Internet** and other online services.

**Features:** available 24×7 (ubiquity), global reach, universal standards (TCP/IP), interactivity, information density, personalisation.

**Types:** B2B (IndiaMART), B2C (Amazon), C2C (OLX), C2B (freelancers), G2C (DigiLocker).

*Draw:* ![Fig 1.3: Traditional vs e-commerce](assets/01_trad_vs_ecom.png)

**E-commerce vs e-business:** e-commerce is the *buying and selling* part; **e-business** covers *all* business processes done electronically (HR, supply chain, ERP). So every e-commerce activity is e-business, but not the reverse.

**Framework:** Kalakota & Whinston show e-commerce applications (online shopping, banking, supply chain) resting on four infrastructure layers (network → multimedia publishing → messaging → common business services such as payment and security), held up by two pillars: **public policy** (laws, privacy) and **technical standards**.

**Example:** booking a train ticket on **IRCTC** and paying through **UPI** is e-commerce.

<a id="pyq-b-advantages-and-limitations-5"></a>
#### (b) Advantages and limitations [5]

**Advantages:**
| To organisations | To customers | To society |
|---|---|---|
| Global market at low cost | Shopping 24×7 from anywhere | Less travel and pollution |
| Lower costs (rent, paper, staff) | More choice, easy price comparison | Rural access to products and e-governance |
| Lower inventory, faster processing | Lower prices, discounts | New jobs in IT and logistics |
| Customer data for personalised marketing | Home delivery, reviews | More digital, transparent payments |

**Limitations:**
| Technical | Non-technical |
|---|---|
| Security and privacy risks (hacking, card fraud) | No touch-and-feel of products |
| Poor bandwidth in rural areas | Trust issues: fake sellers and reviews |
| Costly software and integration with old systems | Delivery delays and costly returns |
| Server downtime, fast-changing technology | Legal/tax issues across borders; digital divide |

<a id="pyq-c-rules-and-regulations-for-controlling-e-commerce-5"></a>
#### (c) Rules and regulations for controlling e-commerce [5]

Buyers and sellers never meet and money moves digitally, so laws are needed to build **trust** and **punish fraud**. In India:

1. **Information Technology Act 2000 (amended 2008):** legal recognition of **electronic records (Sec 4)**, **electronic signatures (Sec 5)** and **e-contracts (Sec 10A)**; certifying authorities under the **CCA**. It punishes cyber crimes: **Sec 43** (unauthorised access, compensation), **65** (source-code tampering), **66** (hacking), **66C** (identity theft), **66D** (cheating by personation), **67** (obscene content), **72** (breach of confidentiality). *(Sec 66A was struck down by the Supreme Court in 2015.)*
2. **Consumer Protection Act 2019 + Consumer Protection (E-Commerce) Rules 2020:** platforms must display seller details, total price, return/refund policy and country of origin, appoint a **grievance officer** (acknowledge in 48 hours, resolve within a month) and avoid fake reviews and unfair practices.
3. **Digital Personal Data Protection Act 2023:** personal data may be processed only with **consent**; users can correct or erase data; penalties up to ₹250 crore.
4. **FDI policy:** 100% FDI is allowed in the **marketplace model**, not in the **inventory model**.
5. **GST:** e-commerce operators must register and collect **TCS** (Sec 52, CGST Act).
6. **RBI regulations / Payment and Settlement Systems Act 2007:** payment gateways, card **tokenisation**, OTP for online card payments.
7. **Intellectual-property laws** (Copyright Act 1957, Trade Marks Act 1999) against piracy, fake goods and cybersquatting.
8. **IT (Intermediary Guidelines) Rules 2021:** duties of platforms.
9. **International:** UNCITRAL Model Law on E-Commerce (1996), the base of the IT Act.

**Self-regulation by businesses** adds to the law: clear privacy policy and terms of use, SSL certificates, honest seller ratings, and a fair return and refund policy.

**Conclusion:** these laws give electronic contracts and signatures legal force, protect consumers' money and data, and punish cyber criminals. Together they create the **trust** that e-commerce depends on.

*Draw (optional):* ![Fig 1.5: Cyber-law timeline](assets/01_cyberlaw_timeline.png)

---

<a id="pyq-q9"></a>
<a id="pyq-q9--a-define-wap-explain-its-importance-in-e-commerce-23-b-what-are-handheld-devices-5-c-discuss-about-infrastructure-requirement-for-e-commerce-5"></a>
### Q9 · (a) Define WAP. Explain its importance in E-Commerce. [2+3] (b) What are handheld devices? [5] (c) Discuss about infrastructure requirement for E-Commerce. [5]
🔁 Linked: A-XI · Notes: [Unit 2](#u02-start)

<a id="pyq-a-wap-definition-2-and-importance-3"></a>
#### (a) WAP: definition [2] and importance [3]

**WAP (Wireless Application Protocol)** is an **open, global standard set of protocols** that lets **wireless handheld devices** (mobile phones, PDAs) access the **Internet and web services** despite small screens, low memory, limited battery and low bandwidth. It was created by the **WAP Forum (1997)**, founded by Ericsson, Motorola, Nokia and Unwired Planet. Pages are written in **WML** and pass through a **WAP gateway** that translates between WAP and HTTP.

*Draw:*
![Fig 2.4: WAP stack](assets/02_wap_stack.png)

**WAP stack:** WAE (application) → WSP (session) → WTP (transaction) → **WTLS (security)** → WDP (datagram) → bearers (GSM, GPRS, CDMA, SMS).

**How WAP works:** (1) the phone's **micro-browser** sends an encoded request over the wireless network → (2) the **WAP gateway** converts it into an ordinary **HTTP** request → (3) the **web server** returns WML content → (4) the gateway compresses it into compact binary form and sends it to the phone.

**Importance in e-commerce:**
1. **Started m-commerce:** shopping, banking, ticketing and stock trading from mobile phones, anytime, anywhere.
2. **Device and network independence:** works across phone makers and networks.
3. **Optimised for weak devices:** compression and binary encoding suit slow networks and small screens.
4. **Secure transactions** through **WTLS** (encryption, authentication).
5. **New services:** mobile alerts, push notifications, location-based offers.
6. **Wider customer base:** people with only a phone (no PC) became online customers.

<a id="pyq-b-handheld-devices-5"></a>
#### (b) Handheld devices [5]

A **handheld device** is a **small, portable, battery-powered computing device that can be held and used in one hand**, with a small screen, touch/keypad input and usually wireless connectivity.

**Types:** smartphones and feature phones; **PDAs** (Palm, Pocket PC); tablets; wearables (smartwatches); business devices such as **handheld POS card machines**, **barcode/RFID scanners** and delivery-agent terminals; e-book readers; handheld GPS.

**Features:** portability; wireless connectivity (4G/5G, Wi-Fi, Bluetooth, NFC); small display; limited battery, memory and CPU (especially older devices); mobile OS (Android, iOS; earlier Palm OS, Symbian, Windows Mobile); sensors (GPS, camera, fingerprint).

**Uses in e-commerce:** m-commerce apps (Flipkart, Swiggy, IRCTC); **mobile payments** (UPI, wallets, NFC tap-to-pay, QR codes); **delivery & logistics** (scan parcels, capture OTP/signature, card-on-delivery); **warehouse stock counting**; **field sales** order entry; **location-based services**.

**Limitations:** small screen, limited battery, easy to lose (security risk), dependence on network coverage.

**Evolution:** PDAs such as the Palm Pilot (1996) → WAP-enabled feature phones and BlackBerry (late 1990s–2000s) → touch-screen smartphones (iPhone 2007, first Android phone 2008) → today's 5G phones, tablets and wearables. Each step made mobile shopping and payment easier. This is why most Indian online orders and UPI payments now start on a handheld device.

*Draw:* ![Fig 2.5: Handheld devices](assets/02_handheld.png)

<a id="pyq-c-infrastructure-requirement-for-e-commerce-5"></a>
#### (c) Infrastructure requirement for e-commerce [5]

E-commerce needs a **layered infrastructure**, from the network up to logistics, plus legal support and skilled people.

*Draw:*
![Fig 2.8: Infrastructure layers](assets/02_infrastructure_layers.png)

1. **Network and connectivity:** reliable Internet, ISP, broadband/4G/5G, data centre, **domain name + DNS**, **CDN**.
2. **Hardware:** web, application and database **servers** (or cloud such as AWS/Azure); customers' PCs and phones.
3. **System software:** operating system, **web server** (Apache, Nginx, IIS), **DBMS** (MySQL, Oracle).
4. **E-commerce application/platform:** catalogue, search, **shopping cart**, order management, CMS, mobile app.
5. **Security infrastructure:** **SSL/TLS (HTTPS)**, firewalls, PKI and digital certificates, antivirus, backups.
6. **Payment infrastructure:** **payment gateway**, bank tie-ups, UPI, cards, wallets.
7. **Logistics and support:** warehouses, couriers, tracking, returns, call center.
8. **Legal and policy framework:** IT Act, consumer e-commerce rules, GST registration.
9. **Human resources:** developers, network/security admins, support staff.

In short, the **front end** (website/app the customer sees) needs a **back end** (servers, database, payment gateway, warehouse) and a secure network joining them. A weak link anywhere, such as a slow server, payment failures or late delivery, loses customers. Example: during Flipkart's Big Billion Days, cloud servers scale up, a CDN serves images, and Ekart handles deliveries.

---

<a id="pyq-q10"></a>
<a id="pyq-q10--a-discuss-about-a-firewall-with-respect-to-its-benefits-5-b-what-are-the-functions-of-the-firewall-with-respect-to-e-commerce-5-c-what-are-the-different-categories-of-a-firewall-5"></a>
### Q10 · (a) Discuss about a firewall with respect to its benefits. [5] (b) What are the functions of the firewall with respect to E-Commerce? [5] (c) What are the different categories of a firewall? [5]
🔁 Linked: B-4, C-7b · Notes: [Unit 10, §10.3](#u10-t-firewall)

<a id="pyq-a-firewall-and-its-benefits-5"></a>
#### (a) Firewall and its benefits [5]

A **firewall** is a **hardware device, software program or both**, placed between a **trusted internal network** and an **untrusted external network (the Internet)**, that **monitors and controls incoming and outgoing traffic according to a set of security rules**. It allows permitted traffic and blocks everything else (default deny), like a security guard at a gate.

*Draw:*
![Fig 10.10: Firewall with DMZ](assets/10_dmz.png)

**How it works:** the firewall holds an ordered **rule base**. For each packet it reads the source and destination IP address, port and protocol (and, in advanced firewalls, the content), compares them with the rules top-down, and **allows**, **denies** or **logs** the packet. Example rule: *"Allow TCP to 203.0.113.10 port 443 (shop web server); deny everything else."*

**Benefits:**
1. **Prevents unauthorised access** to internal computers and data.
2. **Single choke point:** the security policy is enforced in one place, so it is easier to manage.
3. **Monitoring and logging** of all traffic for audit and attack detection.
4. **Hides the internal network** using **NAT** (internal IP addresses not exposed).
5. **Blocks many attacks and malware** (bad ports, known malicious sites, some DoS floods).
6. **Controls outgoing traffic**, preventing data leakage.
7. **Supports VPNs** for safe remote and partner access.
8. **Helps compliance** (e.g. PCI-DSS requires firewalls around card data).
9. **Cost-effective:** protects many machines at once.

<a id="pyq-b-functions-of-a-firewall-in-e-commerce-5"></a>
#### (b) Functions of a firewall in e-commerce [5]

1. **Protects e-commerce servers** (web, application and database) that hold customer details, orders and card data.
2. **Allows only required traffic**: e.g. only HTTPS (port 443) to the shop's web server; all other ports blocked.
3. **Creates a DMZ:** public servers (web, mail, DNS) sit in a **demilitarised zone**; databases and ERP sit behind an **inner firewall**, so a hacked web server does not expose customer data.
4. **Packet filtering and stateful inspection** of every packet entering or leaving.
5. **Application-layer protection (web application firewall)** against **SQL injection, cross-site scripting** and bad bots.
6. **Access control and authentication** for administrators and partners.
7. **Secure B2B/extranet access** for suppliers and dealers through **VPN** tunnels.
8. **Logging, auditing and alerts** for fraud investigation and compliance.
9. **Rate limiting / DDoS defence**, keeping the store **available** during sales.
10. **NAT and content filtering** to hide internal structure and block unsafe content.

<a id="pyq-c-categories-of-firewall-5"></a>
#### (c) Categories of firewall [5]

*Draw:*
![Fig 10.9: Firewall categories vs OSI layers](assets/10_firewall_types.png)

1. **Packet-filtering firewall (screening router):** works at the **network/transport layers**. Checks each packet's **source/destination IP address, port number and protocol** against a rule list. Stateless. *Pros:* fast, cheap. *Cons:* doesn't read content; vulnerable to IP spoofing.
2. **Stateful-inspection firewall:** a packet filter that **remembers the state of each connection** (state table) and allows only packets belonging to valid sessions.
3. **Circuit-level gateway:** works at the **session layer**. Checks the **TCP handshake** to confirm a session is legitimate, then relays traffic (e.g. **SOCKS**). Hides internal addresses but does not inspect content.
4. **Application-level gateway (proxy firewall):** works at the **application layer**, with a separate **proxy for each service** (HTTP, FTP, SMTP). It **reads the actual content**, can authenticate users and log in detail. *Most secure* but slower.
5. **Next-generation firewall (NGFW):** combines the above with **deep packet inspection, intrusion prevention and application awareness**. A **web application firewall (WAF)** is a specialised NGFW-style filter for websites.

| Category | OSI layer | Inspects content? | Speed | Security |
|---|---|---|---|---|
| Packet filter | 3–4 | No | Fastest | Low |
| Stateful inspection | 3–4 | No (tracks sessions) | Fast | Medium |
| Circuit-level gateway | 5 | No | Fast | Medium |
| Application proxy | 7 | **Yes** | Slow | High |
| NGFW / WAF | 3–7 | Yes (deep) | Medium | Highest |

**Other classifications:** hardware vs software (host-based/personal) vs cloud firewalls. **Architectures:** **bastion host**, **dual-homed host**, **screened host**, **screened subnet (DMZ)**, the most secure.

**Limitation:** a firewall cannot stop insider attacks, phishing, or attacks that bypass it, so it is one layer of **defence in depth**.

---

<a id="pyq-q11"></a>
<a id="pyq-q11--a-what-is-edi-5-b-discuss-its-layered-structure-5-c-describe-about-edi-agreement-5"></a>
### Q11 · (a) What is EDI? [5] (b) Discuss its layered structure. [5] (c) Describe about EDI agreement. [5]
Notes: [Unit 9](#u09-start)

<a id="pyq-a-what-is-edi-5"></a>
#### (a) What is EDI? [5]

**Electronic Data Interchange (EDI)** is the **computer-to-computer exchange of structured business documents** (purchase orders, invoices, shipping notices) between trading partners in a **standard electronic format** (UN/EDIFACT or ANSI X12), **without paper and without human re-typing**.

*Draw:*
![Fig 9.2: Traditional vs EDI](assets/09_traditional_vs_edi.png)

**Main components:**
- **EDI standards:** UN/EDIFACT (international), ANSI X12 (USA).
- **EDI translator:** converts the company's own format ⇄ standard format.
- **Communication network:** a **VAN** (value-added network with electronic mailboxes) or the Internet (AS2).
- **Functional acknowledgement** (X12 997) confirms receipt.

**How it works:** buyer's ERP creates a PO → translator converts it to X12 850 / EDIFACT ORDERS → sent through a VAN → supplier's translator converts it back → order enters the supplier's system automatically → acknowledgement returns.

**Benefits:** speed (minutes instead of days), accuracy (no re-typing), lower paper and postage cost, lower inventory (supports JIT), faster payment, audit trail, better partner relations.
**Applications:** retail (Walmart–suppliers), automobile JIT supply, banking (financial EDI), customs (India's **ICEGATE**), transport, healthcare claims.

**EDI vs e-mail:** an e-mail is free text read by a human. An EDI message is **structured data read directly by a computer** and posted into its application without re-typing.
**Limitations:** high setup cost (translator software, VAN fees), partners must agree on standards, and rigid formats make it harder for small firms. Internet-based EDI (AS2, web-EDI) is reducing these costs.

<a id="pyq-b-layered-structure-of-edi-5"></a>
#### (b) Layered structure of EDI [5]

EDI is organised in **four layers** (Kalakota & Whinston). A message moves **down** the sender's layers and **up** the receiver's.

*Draw:*
![Fig 9.4: EDI layered architecture](assets/09_edi_layers.png)

| Layer | Function | Examples |
|---|---|---|
| **1. EDI semantic (application) layer** | Describes the **business meaning** of the document and links to the company's applications | Purchase order, invoice; ERP/accounting software |
| **2. EDI standard (translation) layer** | Converts the business document into a **common standard format** that any partner can understand | **UN/EDIFACT**, **ANSI X12** (earlier TDCC, GTDI) |
| **3. EDI transport (packing) layer** | Packs and transmits the standard message using an electronic transport method | E-mail (SMTP, **X.400**), FTP, HTTP/**AS2** |
| **4. Physical (network) layer** | The actual **communication network** | Internet, **VAN**, dial-up lines, leased lines |

**Example of a message passing through the layers:** the buyer's ERP decides "order 500 bolts from Supplier X" (semantic) → the translator writes it as an X12 850 with segments like `PO1*1*500*EA*2.50~` (standard) → it is wrapped in an AS2 message (transport) → sent over the Internet or a VAN (physical). At the supplier's end the same layers are climbed in reverse, and the order appears in the supplier's system.

**Advantage of layering:** each layer can change independently. A firm can move from a VAN to the Internet without changing its documents or standards.

<a id="pyq-c-edi-agreement-5"></a>
#### (c) EDI agreement [5]

An **EDI agreement**, also called a **Trading Partner Agreement (TPA)** or interchange agreement, is a **legal contract between trading partners** that sets the technical, business and legal rules for exchanging documents by EDI, so that **electronic messages are legally binding** and disputes can be settled.

**Why needed:** EDI replaces signed paper, so partners must agree in advance when an electronic order becomes valid, who is responsible for errors, and which law applies.

**Contents of an EDI agreement:**
1. **Parties, scope and effective date:** who is bound; which documents are covered.
2. **Standards and versions:** e.g. ANSI X12 4010 or EDIFACT D.96A; which transaction sets.
3. **Communication method:** which **VAN**/Internet protocol; who pays network charges.
4. **Receipt and acknowledgement:** when a message counts as received; time limit for the **functional acknowledgement**.
5. **Validity and enforceability:** EDI messages are as binding as **signed paper**; signature codes or **digital signatures** are accepted.
6. **Security procedures:** passwords, encryption, authentication.
7. **Record keeping:** how long messages/logs are kept as **evidence**.
8. **Confidentiality** of business data.
9. **Liability and force majeure:** responsibility for errors, delays and network failures.
10. **Dispute resolution, governing law and termination.**

**Model agreements:** **UNCID Rules** (ICC, 1987), the **ABA Model EDI Trading Partner Agreement** (1990), the **European Model EDI Agreement** (1994). In India, electronic contracts are valid under **IT Act 2000, Sec 10A**.

**Conclusion:** the EDI agreement is the "rule book" of an EDI relationship. Technical standards make the computers understand each other, and the agreement makes the **law** recognise what they exchange. Without it, a partner could deny an order or refuse to pay for an EDI invoice.

---

<a id="pyq-count"></a>
## Count

- **Questions solved:** Group A 12 + Group B 5 + Group C 5 (14 sub-parts) = **22 questions / 31 answer parts**.
- **Suggested picks for a strong paper:** Group B → Q4, Q5, Q6 · Group C → Q7, Q10, Q11 (or Q8 if Unit 1 is your strength).

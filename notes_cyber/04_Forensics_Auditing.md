# Unit 4 · Cyber Forensics and Auditing

[⬅ Unit 3](03_Ethical_Hacking_Social_Engineering.md) · [README](README.md) · [Next: Unit 5 ➡](05_Ethics_Laws_IPSec.md)

**Syllabus (10 L, the biggest unit):** cyber forensics, computer equipment and storage media, investigator's role, investigation process, network-based evidence, forensic reports, audit planning, ISMS management, ISO 27001:2013.

🔴 **Expect a long question on the forensic process or on auditing / ISO 27001.**

| Topic | Tier |
|---|---|
| [4.1 Introduction to cyber forensics](#t-intro) | 🔴 |
| [4.2 Equipment and storage media](#t-media) | 🟠 |
| [4.3 Role of the investigator](#t-role) | 🟠 |
| [4.4 Investigation process](#t-process) | 🔴 |
| [4.5 Network-based evidence](#t-network) | 🔴 |
| [4.6 Writing forensic reports](#t-report) | 🟠 |
| [4.7 Auditing](#t-audit) | 🔴 |
| [4.8 ISMS and ISO 27001](#t-iso) | 🔴 |

## Memory map

![Fig 4.1: Unit 4 memory map](assets/04_mindmap.png)

*Fig 4.1: Unit 4 memory map.*

---

<a id="t-intro"></a>
## 4.1 Introduction to cyber forensics 🔴

> **Definition:** *Cyber (digital) forensics is the identification, preservation, collection, analysis and presentation of digital evidence in a way that is legally acceptable.*

**Kid version:** a detective, but the fingerprints are files and logs.

**Branches:** computer, network, mobile, memory, cloud, email, database forensics.

**Locard's exchange principle:** every contact leaves a trace.

<a id="t-media"></a>
## 4.2 Computer equipment and storage media 🟠

| Media | Note for the investigator |
|---|---|
| **HDD** (magnetic platters) | deleted files often recoverable until overwritten |
| **SSD** (flash) | **TRIM** and wear levelling can erase deleted data quickly |
| **USB, SD card** | small, easy to hide, common leak path |
| **CD/DVD** | optical |
| **RAM** | volatile: lost at power off; holds keys, processes |
| **Mobile and SIM** | keep away from networks (**Faraday bag**) |
| **Cloud and servers** | need legal request to provider |

**Places data hides:** unallocated space, **slack space** (unused end of a cluster), recycle bin, temporary files, registry, browser history, metadata.

<a id="t-role"></a>
## 4.3 Role of the forensics investigator 🟠

Secure the scene · keep chain of custody · acquire evidence without changing it · analyse · document everything · report in plain language · testify as an expert · stay neutral and within legal authority.

**Qualities:** technical skill, patience, honesty, knowledge of law.

<a id="t-process"></a>
## 4.4 Forensics investigation process 🔴

![Fig 4.2: Process](assets/04_process.png)

*Fig 4.2: **Draw these six boxes.***

| Stage | Work |
|---|---|
| Identification | what happened, which devices hold evidence |
| Preservation | isolate, photograph, prevent change |
| Collection | make a bit-by-bit **forensic image** |
| Examination | extract files, recover deleted data |
| Analysis | build the timeline; who, what, when, how |
| Reporting | write and present findings |

![Fig 4.3: Chain of custody](assets/04_custody.png)

*Fig 4.3: Chain of custody keeps evidence believable.*

> **Chain of custody:** a written record of who had the evidence, when, where and why.

> **Hash value:** a fingerprint of data (SHA-256). If one bit changes, the hash changes.

![Fig 4.4: Order of volatility](assets/04_volatility.png)

*Fig 4.4: Collect what disappears first.*

**Tools (names):** FTK Imager, EnCase, Autopsy / Sleuth Kit, Volatility (memory), Cellebrite (mobile).

**Law note:** in India, admissibility of electronic records needs a certificate: formerly Section 65B of the Evidence Act, now **Section 63 of the Bharatiya Sakshya Adhiniyam, 2023**.

<a id="t-network"></a>
## 4.5 Collecting network-based evidence 🔴

![Fig 4.5: Network evidence](assets/04_network_ev.png)

*Fig 4.5: Six sources.*

**Points to write:** synchronise clocks (**NTP**) so timelines match; capture with legal authority; protect captured data; use a **SPAN port or tap**; hash capture files; remember encrypted traffic shows only metadata.

<a id="t-report"></a>
## 4.6 Writing computer forensics reports 🟠

**Structure**
1. Title, case number, dates, investigator.
2. **Executive summary** in plain language.
3. Scope and authority.
4. Evidence list with hash values and chain of custody.
5. Tools and methods.
6. Findings (facts) with screenshots.
7. Analysis and timeline.
8. Conclusion, limitations.
9. Appendices.

**Rules:** facts separate from opinion, clear, repeatable, no jargon without explanation.

<a id="t-audit"></a>
## 4.7 Auditing: plan an audit against criteria 🔴

> **Audit:** *a systematic, independent and documented process of obtaining evidence and evaluating it against audit criteria.*

> **Audit criteria:** the standard you compare against: a policy, law, contract or ISO 27001.

![Fig 4.6: Audit process](assets/04_audit.png)

*Fig 4.6: Seven steps.*

| Type | Done by |
|---|---|
| First party (internal) | the organisation itself |
| Second party | a customer on a supplier |
| Third party | independent certification body |

**Findings:** conformity, **minor** non-conformity, **major** non-conformity, opportunity for improvement.

<a id="t-iso"></a>
## 4.8 ISMS and ISO 27001:2013 🔴

> **ISMS (Information Security Management System):** *the set of policies, processes and controls used to manage information security risk systematically.*

> **ISO/IEC 27001:** *the international standard that states the requirements for an ISMS; an organisation can be certified against it.*

![Fig 4.7: PDCA](assets/04_pdca.png)

*Fig 4.7: The improvement cycle.*

**2013 structure:** clauses 4 to 10 are the requirements: **Context, Leadership, Planning, Support, Operation, Performance evaluation, Improvement**. Mnemonic **"C-L-P-S-O-P-I"**.

**Annex A (2013):** **114 controls** in **14 domains**, including policies, organisation, HR security, asset management, access control, cryptography, physical security, operations, communications, development, suppliers, incident management, business continuity and compliance.

**Key documents:** scope, security policy, risk assessment, **Statement of Applicability (SoA)**, risk treatment plan.

📝 The current version is **ISO/IEC 27001:2022** (93 controls in 4 themes). The syllabus says 2013, so answer with 2013 and add this one line.

**Benefits:** trust, legal compliance, fewer incidents, competitive advantage.

---

## Likely MCQs

1. A device that stops writing to evidence: **write blocker**.
2. Most volatile: **CPU registers**.
3. ISO 27001 is about an **ISMS**.
4. Annex A of 2013 has **114** controls.
5. SoA means **Statement of Applicability**.

## Quick quiz

1. What is chain of custody?
2. Why work on a copy?
3. First, second and third party audit?
4. Name the PDCA steps.

<details><summary>Check your answers</summary>

1. Record of everyone who handled the evidence.
2. So the original stays unchanged.
3. Self, customer, certification body.
4. Plan, Do, Check, Act.

</details>

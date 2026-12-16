# Cyber Security: Complete Notes (single file)

All the notes of this subject in one document.

## Contents

- [Cyber Security: Exam Notes (PEC-CS702E, B.Tech CSE, Sem 7)](#readme-start)
- [00 · Exam Plan (no past paper on file)](#u00-start)
- [Unit 1 · Introduction to Cyber Security](#u01-start)
- [Unit 2 · Hackers and Cyber Crimes](#u02-start)
- [Unit 3 · Ethical Hacking and Social Engineering](#u03-start)
- [Unit 4 · Cyber Forensics and Auditing](#u04-start)
- [Unit 5 · Cyber Ethics, Cyber Laws and IPSec](#u05-start)
- [99 · Last-Minute Revision (1 block per unit)](#u99-start)
- [Practice Paper · Cyber Security (70 marks, 3 hours)](#uPr-start)

---

<a id="readme-start"></a>

# Cyber Security: Exam Notes (PEC-CS702E, B.Tech CSE, Sem 7)

**Paper:** 70 marks · Group A 10×1, Group B 3×5, Group C 3×15 (the usual MAKAUT pattern)
**Built from:** the official syllabus. ⚠️ **No past paper was available for this subject**, so importance is judged from lecture hours and from what such papers usually ask.

![Fig 0.1: lecture hours](assets/00_unit_marks_vs_hours.png)

## Start here

1. 🗺️ [00 · Exam plan](#u00-start)
2. 📝 [Practice paper with answer pointers](#uPr-start)
3. ⚡ [99 · Last-minute revision](#u99-start)

## Units

| # | Unit | Hours | Tier |
|---|---|---|---|
| 1 | [Introduction to cyber security](#u01-start) | 6 | 🔴 |
| 2 | [Hackers and cyber crimes](#u02-start) | 7 | 🔴 |
| 3 | [Ethical hacking and social engineering](#u03-start) | 8 | 🔴 |
| 4 | [Cyber forensics and auditing](#u04-start) | 10 | 🔴 |
| 5 | [Cyber ethics, laws and IPSec](#u05-start) | 5 | 🔴 |


---

<a id="u00-start"></a>

# 00 · Exam Plan (no past paper on file)

[⬅ README](#readme-start)

We do not have a previous Cyber Security paper. This plan uses **lecture hours** and the topics that naturally make 5 and 15 mark questions.

![Fig 0.1: lecture hours](assets/00_unit_marks_vs_hours.png)

| Unit | Hours | Share | Strong long-question candidates |
|---|---|---|---|
| 4 Forensics and auditing | 10 | 28 % | investigation process · network evidence · ISO 27001 audit |
| 3 Ethical hacking | 8 | 22 % | VAPT · social engineering · threat modelling · insider threats |
| 2 Hackers and crimes | 7 | 19 % | malware types · system hacking stages · sniffing |
| 1 Introduction | 6 | 17 % | CIA triad · cyber threats and warfare · critical infrastructure |
| 5 Ethics and laws | 5 | 14 % | IT Act offences · CA and Controller · IPSec |

## The 20 % to learn first

1. CIA triad.
2. Virus vs worm vs trojan vs backdoor.
3. Forensic process with chain of custody.
4. VAPT and social engineering types.
5. IT Act sections 43, 65, 66, 66C-F, 67, 70.
6. IPSec AH, ESP, modes.

## Study plans

| Time | Plan |
|---|---|
| 1 day | The six items above, then the revision sheet |
| 3 days | Day 1: Units 1, 2 · Day 2: Units 3, 5 · Day 3: Unit 4 + practice paper |
| 1 week | One unit a day, then the practice paper and revision |

**Found the real paper?** Add it to the folder; the tiers can then be redone from actual marks.


---

<a id="u01-start"></a>

# Unit 1 · Introduction to Cyber Security

[⬅ README](#readme-start) · [Next: Unit 2 ➡](#u02-start)

**Syllabus (6 L):** introduction, importance and challenges, cyberspace, cyber threats, cyberwarfare, CIA triad, cyber terrorism, security of critical infrastructure, organisational implications.

🔴 **CIA triad and the threat types are near-certain questions.**

| Topic | Tier |
|---|---|
| [1.1 Cyber security and cyberspace](#u01-t-intro) | 🔴 |
| [1.2 Importance and challenges](#u01-t-challenges) | 🔴 |
| [1.3 CIA triad](#u01-t-cia) | 🔴 |
| [1.4 Cyber threats, terrorism, warfare](#u01-t-threats) | 🔴 |
| [1.5 Critical infrastructure](#u01-t-critical) | 🟠 |
| [1.6 Organisational implications](#u01-t-org) | 🟠 |

## Memory map

![Fig 1.1: Unit 1 memory map](assets/01_mindmap.png)

*Fig 1.1: Unit 1 memory map.*

---

<a id="u01-t-intro"></a>
## 1.1 Cyber security and cyberspace 🔴

> **Cyber security:** *the practice of protecting computers, networks, programs and data from attack, damage or unauthorised access.*

> **Cyberspace:** *the virtual environment created by interconnected computers and networks, where information is stored, shared and used.* (The word was popularised by the writer William Gibson.)

**Kid version:** your house has walls, locks and a watchman. Your phone and college server need the same, but the thief can sit in another country.

**Related:** information security protects information in any form (paper too); cyber security protects the digital world.

<a id="u01-t-challenges"></a>
## 1.2 Importance and challenges 🔴

**Importance:** protects money and personal data; keeps essential services running; keeps trust in online business and government; meets legal duties; protects national security.

**Challenges (mnemonic "NEW SHIP"):**
- **N**ew attacks appear daily (including zero-day).
- **E**xpanding surface: cloud, mobile, IoT.
- **W**eak human link: phishing, weak passwords.
- **S**kill shortage.
- **H**ard attribution: attackers hide across borders.
- **I**nsiders.
- **P**atching delay and old (legacy) systems.

![Fig 1.2: Defence in depth](assets/01_layers.png)

*Fig 1.2: No single lock is enough.*

<a id="u01-t-cia"></a>
## 1.3 The CIA triad 🔴

![Fig 1.3: CIA triad](assets/01_cia.png)

*Fig 1.3: **Draw this triangle** in almost any answer.*

| Goal | Attack that breaks it | Protection |
|---|---|---|
| **Confidentiality** | sniffing, data leak | encryption, access control |
| **Integrity** | tampering | hashing, digital signature |
| **Availability** | DoS, ransomware | backup, redundancy, DDoS protection |

**Extended goals:** **authenticity** (really from who it says) and **non-repudiation** (cannot deny later).

### ✍️ Exam-ready answer (CIA triad, 5 marks)

The CIA triad is the base model of security. **Confidentiality** keeps information away from unauthorised people, for example by encrypting a password file. **Integrity** ensures data is not changed without permission, for example by comparing hash values. **Availability** ensures systems work when users need them, for example by keeping backups and a second server. A good security design balances all three, because strengthening one can weaken another. *Draw Fig 1.3.*

<a id="u01-t-threats"></a>
## 1.4 Cyber threats, terrorism and warfare 🔴

> **Threat:** anything that can cause harm. **Vulnerability:** a weakness. **Risk:** chance × impact of a threat using a weakness. **Exploit:** the method that uses a weakness. **Attack:** the actual attempt.

**Trick:** open window = vulnerability, thief = threat, chance of theft = risk, climbing in = attack.

![Fig 1.4: Crime, terrorism, warfare](assets/01_threats.png)

*Fig 1.4: Difference is mainly **who** and **why**.*

**Common threats:** malware, phishing, ransomware, DoS/DDoS, data breach, insider misuse, web attacks (SQL injection, XSS), supply-chain attacks.

**Cyber warfare forms:** espionage, sabotage of infrastructure, propaganda and disinformation, disruption of communication.

<a id="u01-t-critical"></a>
## 1.5 Security of critical infrastructure 🟠

> **Critical infrastructure:** *systems whose failure would seriously harm national security, economy, public health or safety.* The IT Act (Section 70) calls a computer resource of this kind, when notified, a **protected system**.

**Sectors:** power, banking and finance, telecom, transport, government, health, water.

**Why vulnerable:** old industrial control systems (**SCADA/ICS**), designed for isolation but now connected.

**Protection:** network segmentation, access control, patching, monitoring, incident response, backups, drills.

**Indian bodies:** **NCIIPC** (National Critical Information Infrastructure Protection Centre) and **CERT-In** (Indian Computer Emergency Response Team, the national incident agency).

<a id="u01-t-org"></a>
## 1.6 Organisational implications 🟠

- **Financial loss:** theft, downtime, recovery cost, fines.
- **Reputation and customer trust.**
- **Legal:** IT Act, DPDP Act 2023 duties; CERT-In directions require reporting many incidents **within 6 hours**.
- **Loss of intellectual property.**
- **What to do:** security policy, a **CISO**, risk assessment, awareness training, incident response plan, cyber insurance.

---

## Likely MCQs

1. "A" in CIA: **Availability**.
2. A weakness in a system: **vulnerability**.
3. India's national incident response agency: **CERT-In**.
4. Hashing mainly protects **integrity**.
5. DoS attacks **availability**.

## Quick quiz

1. Define cyberspace.
2. Give one attack against each CIA goal.
3. Threat vs vulnerability?
4. Name three critical sectors.

<details><summary>Check your answers</summary>

1. The virtual world of connected computers and networks.
2. Sniffing, tampering, DoS.
3. Threat can harm; vulnerability is the weakness.
4. Power, banking, telecom.

</details>


---

<a id="u02-start"></a>

# Unit 2 · Hackers and Cyber Crimes

[⬅ Unit 1](#u01-start) · [README](#readme-start) · [Next: Unit 3 ➡](#u03-start)

**Syllabus (7 L):** types of hackers, hackers vs crackers, attacks and vulnerabilities, malware, sniffing, gaining access, escalating privileges, executing applications, hiding files, covering tracks, worms, trojans, viruses, backdoors.

🔴 **Malware comparison and hacker types are favourite questions.** (These notes explain attacks so that you can defend against them.)

| Topic | Tier |
|---|---|
| [2.1 Hackers and crackers](#u02-t-hackers) | 🔴 |
| [2.2 Attacks and vulnerabilities](#u02-t-attacks) | 🔴 |
| [2.3 Malware: virus, worm, trojan, backdoor](#u02-t-malware) | 🔴 |
| [2.4 Sniffing](#u02-t-sniffing) | 🟠 |
| [2.5 System hacking stages](#u02-t-system) | 🔴 |

## Memory map

![Fig 2.1: Unit 2 memory map](assets/02_mindmap.png)

*Fig 2.1: Unit 2 memory map.*

---

<a id="u02-t-hackers"></a>
## 2.1 Types of hackers; hackers and crackers 🔴

> **Hacker:** a person with deep technical skill who explores how systems work and finds weaknesses.
> **Cracker:** a person who breaks into systems with harmful intent.

![Fig 2.2: Hat colours](assets/02_hats.png)

*Fig 2.2: Permission is the line between legal and illegal.*

**Others:** **script kiddie** (uses ready tools without understanding), **hacktivist** (political cause), **state-sponsored**, **suicide hacker** (does not care about being caught), **phreaker** (telephone systems).

<a id="u02-t-attacks"></a>
## 2.2 Cyber attacks and vulnerabilities 🔴

| Attack | How it works | Defence |
|---|---|---|
| **Phishing** | fake message steals credentials | awareness, MFA, mail filtering |
| **DoS / DDoS** | flood so real users cannot reach | rate limiting, DDoS protection, CDN |
| **Man in the middle** | attacker sits between two parties | TLS, certificate checking, VPN |
| **SQL injection** | input is treated as a database command | parameterised queries |
| **Cross-site scripting (XSS)** | script injected into a web page | output encoding, content security policy |
| **Password attacks** | guessing, dictionary, brute force | long passwords, lockout, MFA |
| **Zero-day** | uses a flaw with no patch yet | monitoring, defence in depth |

![Fig 2.3: DDoS](assets/02_dos.png)

*Fig 2.3: Many infected machines (a **botnet**) attack one target.*

**Sources of vulnerabilities:** design flaws, coding bugs, weak configuration, unpatched software, weak passwords, human error. Known flaws are listed as **CVE** numbers and scored with **CVSS** (0 to 10).

<a id="u02-t-malware"></a>
## 2.3 Malware threats 🔴

> **Malware:** *any software written to harm, spy on or take control of a system.*

![Fig 2.4: Malware family](assets/02_malware.png)

*Fig 2.4: Six to remember.*

### Virus vs worm vs trojan (very likely 5 marks)

| Point | Virus | Worm | Trojan |
|---|---|---|---|
| Needs a host file | yes | no | it *is* the fake program |
| Self-replicates | yes | yes | no |
| Spreads by | user running the file | network automatically | user installing it |
| Main harm | corrupts files | eats bandwidth, mass infection | backdoor, data theft |

**Virus life stages:** dormant → propagation → triggering → execution.

**Virus types:** boot sector, file infector, macro, polymorphic (changes its form), metamorphic.

**Also:** rootkit (hides deep in the OS), logic bomb (fires on a condition), adware, botnet.

**Protection:** updated anti-malware, patches, least privilege, do not open unknown attachments, offline backups.

<a id="u02-t-sniffing"></a>
## 2.4 Sniffing 🟠

> **Sniffing:** *capturing and reading network packets.* Legal for administrators troubleshooting; illegal to spy.

| Passive | Active |
|---|---|
| only listens (hub, open Wi-Fi) | injects traffic (ARP spoofing, MAC flooding, DHCP spoofing, DNS poisoning) |
| hard to detect | can be detected |

![Fig 2.5: ARP spoofing](assets/02_arp.png)

*Fig 2.5: The attacker tells each side a lie, so traffic passes through them.*

**Tools:** Wireshark, tcpdump. **Weak protocols** that send plain text: HTTP, FTP, Telnet, POP3. Use HTTPS, SFTP, SSH instead.

<a id="u02-t-system"></a>
## 2.5 System hacking: the stages 🔴

![Fig 2.6: Phases of an attack](assets/02_phases.png)

*Fig 2.6: The five classic phases.*

![Fig 2.7: System hacking steps](assets/02_system_hacking.png)

*Fig 2.7: The order used in the syllabus.*

| Stage | Meaning | Defence |
|---|---|---|
| **Gaining access** | getting in: cracked password, exploited flaw | strong authentication, patching |
| **Escalating privileges** | becoming admin. *Vertical:* up a level; *horizontal:* another user at the same level | least privilege, patching |
| **Executing applications** | running keyloggers, spyware, backdoors | application allow-listing |
| **Hiding files** | rootkits, hidden attributes, alternate data streams, steganography | integrity checkers, rootkit scanners |
| **Covering tracks** | deleting or editing logs | send logs to a separate, protected server |

---

## Likely MCQs

1. Malware that spreads without a host: **worm**.
2. Secret way to bypass login: **backdoor**.
3. Ethical hacker's hat: **white**.
4. ARP spoofing is **active** sniffing.
5. Getting admin rights from a normal account: **privilege escalation**.

## Quick quiz

1. Hacker vs cracker?
2. Two differences between virus and worm.
3. What is a botnet?
4. Why store logs on a separate server?

<details><summary>Check your answers</summary>

1. Skill to explore vs breaking in to harm.
2. Virus needs a host and user action; worm does not.
3. A network of infected machines controlled by an attacker.
4. So an attacker cannot erase the evidence.

</details>


---

<a id="u03-start"></a>

# Unit 3 · Ethical Hacking and Social Engineering

[⬅ Unit 2](#u02-start) · [README](#readme-start) · [Next: Unit 4 ➡](#u04-start)

**Syllabus (8 L):** ethical hacking concepts and scope, threats and attack vectors, information assurance, threat modelling, enterprise information security architecture, VAPT, types of social engineering, insider attacks, targets and defence.

🔴 **VAPT and social engineering are strong long-question material.**

| Topic | Tier |
|---|---|
| [3.1 Ethical hacking: concept and scope](#u03-t-ethical) | 🔴 |
| [3.2 Threats and attack vectors](#u03-t-vectors) | 🟠 |
| [3.3 Information assurance](#u03-t-ia) | 🟠 |
| [3.4 Threat modelling](#u03-t-model) | 🔴 |
| [3.5 Enterprise security architecture](#u03-t-eisa) | 🟠 |
| [3.6 VAPT](#u03-t-vapt) | 🔴 |
| [3.7 Social engineering](#u03-t-social) | 🔴 |
| [3.8 Insider threats](#u03-t-insider) | 🔴 |

## Memory map

![Fig 3.1: Unit 3 memory map](assets/03_mindmap.png)

*Fig 3.1: Unit 3 memory map.*

---

<a id="u03-t-ethical"></a>
## 3.1 Ethical hacking: concept and scope 🔴

> **Definition:** *Ethical hacking is the authorised use of attacker techniques to find weaknesses so that they can be fixed.*

**Rules:** (1) written permission, (2) defined scope and time, (3) no unnecessary damage, (4) keep data confidential, (5) report everything.

**Scope:** network, web and mobile applications, wireless, social engineering tests, physical security, cloud.

**By knowledge given:** **black box** (no information), **white box** (full information), **grey box** (partial).

<a id="u03-t-vectors"></a>
## 3.2 Threats and attack vectors 🟠

> **Attack vector:** *the path or method used to reach the target.*

Examples: email, web, removable media, wireless, cloud misconfiguration, mobile apps, supply chain, insiders, unpatched services.

**Threat categories:** natural (flood), physical (theft), human (hacker, insider), technical (failure).

**Attack surface** = the total of all vectors. Reduce it by removing unused services.

<a id="u03-t-ia"></a>
## 3.3 Information assurance 🟠

> **Definition:** *Measures that protect and defend information and systems by ensuring their availability, integrity, authentication, confidentiality and non-repudiation.*

Mnemonic **"CIA-AN"**. It is wider than security: it also covers **restoration** (protect, detect, react).

**Process:** make policy → identify assets and risks → apply controls → monitor → respond and recover.

<a id="u03-t-model"></a>
## 3.4 Threat modelling 🔴

> **Definition:** *A structured way of finding what can go wrong in a system before it does, and deciding what to do about it.*

![Fig 3.2: Threat modelling steps](assets/03_tm.png)

*Fig 3.2: Six steps.*

![Fig 3.3: STRIDE](assets/03_stride.png)

*Fig 3.3: **STRIDE**, each threat breaks one security property.*

**DREAD** rates a threat: **D**amage, **R**eproducibility, **E**xploitability, **A**ffected users, **D**iscoverability.

**Example:** for a login page: spoofing (stolen password → MFA), tampering (modified request → server-side checks), DoS (many attempts → rate limit).

<a id="u03-t-eisa"></a>
## 3.5 Enterprise Information Security Architecture (EISA) 🟠

> **Definition:** *A plan that describes how security is organised across an enterprise's business, information, applications and technology so that it supports business goals.*

![Fig 3.4: EISA layers](assets/03_eisa.png)

*Fig 3.4: Governance runs across all layers.*

**Goals:** align security with business, consistent controls, risk management, compliance. **Frameworks:** SABSA, TOGAF (with security), NIST Cybersecurity Framework (Identify, Protect, Detect, Respond, Recover; version 2.0 adds Govern).

<a id="u03-t-vapt"></a>
## 3.6 Vulnerability Assessment and Penetration Testing 🔴

![Fig 3.5: VA vs PT](assets/03_va_pt.png)

*Fig 3.5: VA finds, PT proves.*

![Fig 3.6: Pentest process](assets/03_pentest.png)

*Fig 3.6: **Draw this flow** for a VAPT question.*

**Common tools (names only):** Nmap (scanning), Nessus / OpenVAS (vulnerability scanning), Burp Suite / OWASP ZAP (web testing), Metasploit (exploitation framework), Wireshark (packets).

<a id="u03-t-social"></a>
## 3.7 Social engineering 🔴

> **Definition:** *Manipulating people into revealing information or doing something that breaks security.*

**Kid version:** why break the lock if you can politely ask someone for the key?

![Fig 3.7: Types](assets/03_se_types.png)

*Fig 3.7: Six types.*

![Fig 3.8: Attack cycle](assets/03_se_cycle.png)

*Fig 3.8: Research, hook, play, exit.*

**Human weaknesses used:** trust, fear, urgency, greed, curiosity, respect for authority, helpfulness.

**Targets:** receptionists, help desk, new staff, system administrators, finance staff, senior executives (**whaling**), customers.

**Defence:** training and mock phishing; verify identity by a second channel; never share OTP or password; MFA; visitor badges; clean-desk rule; easy reporting.

<a id="u03-t-insider"></a>
## 3.8 Insider attacks and prevention 🔴

> **Insider attack:** *harm caused by someone who already has legitimate access: employee, contractor or partner.*

**Types:** **malicious** (revenge, money), **negligent** (careless), **compromised** (account taken over).

**Warning signs:** unusual download volume, odd login hours, access outside the job, unhappy or leaving employee.

**Prevention (mnemonic "L-SEMB"):**
- **L**east privilege and need-to-know.
- **S**eparation of duties and job rotation.
- **E**xit process: remove access at once.
- **M**onitoring, logs and data loss prevention.
- **B**ackground checks, NDAs and awareness.

---

## Likely MCQs

1. In STRIDE, "T" means **tampering**.
2. Testing with full source and network details: **white box**.
3. Phishing targeted at top executives: **whaling**.
4. Following someone through a door: **tailgating**.
5. VAPT stands for **Vulnerability Assessment and Penetration Testing**.

## Quick quiz

1. What makes hacking "ethical"?
2. VA vs PT in one line each.
3. Name four social engineering types.
4. Two controls against insiders.

<details><summary>Check your answers</summary>

1. Permission, scope and responsible reporting.
2. VA lists weaknesses; PT exploits them to show impact.
3. Phishing, pretexting, baiting, tailgating.
4. Least privilege, separation of duties.

</details>


---

<a id="u04-start"></a>

# Unit 4 · Cyber Forensics and Auditing

[⬅ Unit 3](#u03-start) · [README](#readme-start) · [Next: Unit 5 ➡](#u05-start)

**Syllabus (10 L, the biggest unit):** cyber forensics, computer equipment and storage media, investigator's role, investigation process, network-based evidence, forensic reports, audit planning, ISMS management, ISO 27001:2013.

🔴 **Expect a long question on the forensic process or on auditing / ISO 27001.**

| Topic | Tier |
|---|---|
| [4.1 Introduction to cyber forensics](#u04-t-intro) | 🔴 |
| [4.2 Equipment and storage media](#u04-t-media) | 🟠 |
| [4.3 Role of the investigator](#u04-t-role) | 🟠 |
| [4.4 Investigation process](#u04-t-process) | 🔴 |
| [4.5 Network-based evidence](#u04-t-network) | 🔴 |
| [4.6 Writing forensic reports](#u04-t-report) | 🟠 |
| [4.7 Auditing](#u04-t-audit) | 🔴 |
| [4.8 ISMS and ISO 27001](#u04-t-iso) | 🔴 |

## Memory map

![Fig 4.1: Unit 4 memory map](assets/04_mindmap.png)

*Fig 4.1: Unit 4 memory map.*

---

<a id="u04-t-intro"></a>
## 4.1 Introduction to cyber forensics 🔴

> **Definition:** *Cyber (digital) forensics is the identification, preservation, collection, analysis and presentation of digital evidence in a way that is legally acceptable.*

**Kid version:** a detective, but the fingerprints are files and logs.

**Branches:** computer, network, mobile, memory, cloud, email, database forensics.

**Locard's exchange principle:** every contact leaves a trace.

<a id="u04-t-media"></a>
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

<a id="u04-t-role"></a>
## 4.3 Role of the forensics investigator 🟠

Secure the scene · keep chain of custody · acquire evidence without changing it · analyse · document everything · report in plain language · testify as an expert · stay neutral and within legal authority.

**Qualities:** technical skill, patience, honesty, knowledge of law.

<a id="u04-t-process"></a>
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

<a id="u04-t-network"></a>
## 4.5 Collecting network-based evidence 🔴

![Fig 4.5: Network evidence](assets/04_network_ev.png)

*Fig 4.5: Six sources.*

**Points to write:** synchronise clocks (**NTP**) so timelines match; capture with legal authority; protect captured data; use a **SPAN port or tap**; hash capture files; remember encrypted traffic shows only metadata.

<a id="u04-t-report"></a>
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

<a id="u04-t-audit"></a>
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

<a id="u04-t-iso"></a>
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


---

<a id="u05-start"></a>

# Unit 5 · Cyber Ethics, Cyber Laws and IPSec

[⬅ Unit 4](#u04-start) · [README](#readme-start)

**Syllabus (5 L):** cyber laws, e-commerce and e-governance, Certifying Authority and Controller, offences and penalties under the IT Act 2000, IPR in cyberspace, network layer: IPSec.

🔴 **Law sections and IPSec are easy marks if memorised.**

| Topic | Tier |
|---|---|
| [5.1 Cyber ethics and cyber law](#u05-t-law) | 🔴 |
| [5.2 E-commerce and e-governance](#u05-t-egov) | 🟠 |
| [5.3 Controller and Certifying Authority](#u05-t-ca) | 🔴 |
| [5.4 Offences and penalties](#u05-t-offences) | 🔴 |
| [5.5 IPR in cyberspace](#u05-t-ipr) | 🟠 |
| [5.6 IPSec](#u05-t-ipsec) | 🔴 |

## Memory map

![Fig 5.1: Unit 5 memory map](assets/05_mindmap.png)

*Fig 5.1: Unit 5 memory map.*

---

<a id="u05-t-law"></a>
## 5.1 Cyber ethics and cyber law 🔴

> **Cyber ethics:** good behaviour online: respect privacy, do not steal, do not harm, do not spread falsehood.

> **Cyber law:** the law dealing with computers, networks and electronic transactions. In India the main law is the **Information Technology Act, 2000**, amended in **2008**.

**Objectives of the IT Act:** legal recognition of electronic records and digital signatures; enable e-commerce and e-filing with government; define offences and penalties. It was based on the **UNCITRAL Model Law on E-Commerce (1996)**.

**Also:** the **Digital Personal Data Protection Act, 2023** for personal data.

<a id="u05-t-egov"></a>
## 5.2 E-commerce and e-governance 🟠

> **E-commerce:** buying and selling over electronic networks (B2B, B2C, C2C, C2B).
> **E-governance:** government using ICT to give services and run itself.

![Fig 5.2: E-governance](assets/05_egov.png)

*Fig 5.2: Four directions.*

**IT Act support:** Section 4 (legal recognition of electronic records), Section 5 (electronic signatures), Section 6 (use in government), Section 10A (validity of electronic contracts).

<a id="u05-t-ca"></a>
## 5.3 Certifying Authority and Controller 🔴

![Fig 5.3: The trust chain](assets/05_pki.png)

*Fig 5.3: **Draw this chain.***

> **Controller of Certifying Authorities (CCA):** appointed by the Central Government (Section 17) to license and supervise Certifying Authorities.

**Functions of the Controller (Section 18):** supervise CAs; certify their public keys; set standards and qualifications; specify certificate format and contents; resolve conflicts of interest; keep a public database of records.

> **Certifying Authority (CA):** a licensed body that issues **Digital Signature Certificates** after verifying identity.

**Duties of a CA:** verify applicants, issue, **suspend and revoke** certificates, publish them (repository and CRL), follow secure procedures, keep keys safe.

**Digital signature in two lines:** hash the message, encrypt the hash with the **private** key; anyone verifies with the **public** key. It gives authenticity, integrity and non-repudiation.

<a id="u05-t-offences"></a>
## 5.4 Offences, penalties under the IT Act 🔴

![Fig 5.4: Sections](assets/05_offences.png)

*Fig 5.4: Nine sections.*

| Section | Subject | Maximum punishment |
|---|---|---|
| **43** | unauthorised access, copying, virus, damage | compensation to the victim (civil) |
| **43A** | company fails to protect sensitive personal data | compensation |
| **65** | tampering with computer source documents | 3 years and/or ₹2 lakh |
| **66** | computer related offences (dishonest or fraudulent) | 3 years and/or ₹5 lakh |
| **66B** | receiving stolen computer resource | 3 years and/or ₹1 lakh |
| **66C** | identity theft | 3 years and ₹1 lakh |
| **66D** | cheating by personation using computer | 3 years and ₹1 lakh |
| **66E** | violation of privacy | 3 years and/or ₹2 lakh |
| **66F** | cyber terrorism | imprisonment for life |
| **67** | publishing obscene material | first time 3 years and ₹5 lakh |
| **67A** | sexually explicit material | first time 5 years and ₹10 lakh |
| **67B** | material showing children | first time 5 years and ₹10 lakh |
| **69** | government power to intercept and decrypt | refusing to help: 7 years and fine |
| **70** | unauthorised access to a protected system | 10 years and fine |
| **72 / 72A** | breach of confidentiality / disclosure in breach of contract | monetary penalty since the 2023 amendment |

📝 **Traps:** **Section 66A** was struck down by the Supreme Court in *Shreya Singhal v. Union of India* (2015). Adjudicating officers decide compensation claims; appeals go to **TDSAT**. The **Jan Vishwas Act, 2023** changed some penalties, and the DPDP Act, 2023 provides for removing Section 43A once it is in force.

<a id="u05-t-ipr"></a>
## 5.5 Intellectual property rights in cyberspace 🟠

![Fig 5.5: Kinds of IP](assets/05_ipr.png)

*Fig 5.5: Four kinds.*

**Online problems:** software piracy, illegal downloads, **cybersquatting** (registering someone's brand as a domain to sell it back), typosquatting, deep linking, framing, meta-tag misuse.

**Remedies:** Copyright Act 1957 (computer programs are protected as literary works; knowingly using a pirated program is an offence under Section 63B), trademark law, domain dispute policies (**UDRP**, and **INDRP** for .in).

**Note:** a computer programme *per se* is not patentable in India (Section 3(k), Patents Act).

<a id="u05-t-ipsec"></a>
## 5.6 Network layer security: IPSec 🔴

> **IPSec:** *a suite of protocols that secures IP packets by authenticating and encrypting them at the network layer.*

| Part | Job |
|---|---|
| **AH** (Authentication Header, protocol 51) | integrity and source authentication; **no encryption** |
| **ESP** (Encapsulating Security Payload, protocol 50) | **encryption**, plus integrity and authentication |
| **IKE** | negotiates keys and algorithms (uses Diffie-Hellman) |
| **SA** (Security Association) | the agreed settings for **one direction**; identified by **SPI**, destination address and protocol |
| **SPD / SAD** | databases of policies and of active SAs |

![Fig 5.6: Modes](assets/05_modes.png)

*Fig 5.6: Transport vs tunnel.*

![Fig 5.7: Packets](assets/05_packets.png)

*Fig 5.7: **Draw the three rows** for full marks.*

**Uses:** VPNs, branch-office links, secure remote access. **Benefit:** applications need no change. **Also provides** anti-replay protection with sequence numbers.

### ✍️ Exam-ready answer (IPSec, 5 marks)

IPSec secures communication at the IP layer. It has two protocols: **AH**, which proves that a packet is genuine and unchanged, and **ESP**, which also encrypts it. Keys and algorithms are agreed by **IKE** and stored as **Security Associations**. In **transport mode** only the payload is protected and it is used between two hosts; in **tunnel mode** the whole packet is wrapped in a new IP header and it is used between gateways to build VPNs. *Draw Fig 5.7.*

---

## Likely MCQs

1. IT Act was passed in **2000**, amended in **2008**.
2. Cyber terrorism: **66F**.
3. Section struck down in 2015: **66A**.
4. IPSec works at the **network** layer.
5. AH does **not** encrypt.

## Quick quiz

1. Who licenses Certifying Authorities?
2. Which section covers identity theft?
3. Difference between AH and ESP?
4. What is cybersquatting?

<details><summary>Check your answers</summary>

1. The Controller of Certifying Authorities.
2. 66C.
3. ESP encrypts; AH only authenticates.
4. Bad-faith registration of another's brand as a domain.

</details>


---

<a id="u99-start"></a>

# 99 · Last-Minute Revision (1 block per unit)

[⬅ README](#readme-start)

## Unit 1 · Introduction 🔴
- **CIA:** confidentiality, integrity, availability (+ authenticity, non-repudiation).
- **Threat / vulnerability / risk / attack.**
- **Crime** (money) · **terrorism** (fear, ideology) · **warfare** (nation).
- **Critical infrastructure:** power, banking, telecom; NCIIPC, CERT-In (6-hour reporting).

## Unit 2 · Hackers and crimes 🔴
- **Hats:** white, grey, black; script kiddie, hacktivist, state.
- **Virus** needs host; **worm** spreads alone; **trojan** disguised; **backdoor** secret entry.
- **Sniffing:** passive or active (ARP spoofing, MAC flooding).
- **Stages:** gain access → escalate → execute → hide → cover tracks.

## Unit 3 · Ethical hacking 🔴
- Permission + scope + report. Black, white, grey box.
- **STRIDE**, DREAD. **VA** finds, **PT** proves.
- **Social engineering:** phishing, vishing, pretexting, baiting, quid pro quo, tailgating.
- **Insider:** least privilege, separation of duties, exit process, monitoring.

## Unit 4 · Forensics and audit 🔴
- Identify → preserve → collect → examine → analyse → report.
- Chain of custody, hash, write blocker, volatility order.
- **ISMS, ISO 27001:2013:** clauses 4 to 10; Annex A 114 controls; PDCA; SoA.

## Unit 5 · Law and IPSec 🔴
- IT Act 2000/2008: 43, 65, 66, 66C, 66D, 66E, 66F, 67, 70, 72. **66A struck down.**
- **CCA** licenses **CA**; CA issues certificates.
- **IPSec:** AH (no encryption), ESP (encryption), IKE, SA; transport vs tunnel.

## Rapid one-markers

| Question | Answer |
|---|---|
| Malware demanding money | ransomware |
| Cyber terrorism section | 66F |
| ESP protocol number | 50 |
| AH protocol number | 51 |
| Evidence fingerprint | hash value |
| "Every contact leaves a trace" | Locard |


---

<a id="uPr-start"></a>

# Practice Paper · Cyber Security (70 marks, 3 hours)

[⬅ README](#readme-start)

⚠️ **Note:** this is a **practice paper made for these notes**. It is **not** a past MAKAUT paper.

## Group A (1 × 10, answer any ten)

| # | Question | Answer |
|---|---|---|
| 1 | Expand CIA. | Confidentiality, Integrity, Availability |
| 2 | What is a vulnerability? | A weakness that can be exploited |
| 3 | Malware that spreads by itself is a ___. | Worm |
| 4 | Who is a white hat hacker? | One who hacks with permission to improve security |
| 5 | Name one sniffing tool. | Wireshark |
| 6 | Expand VAPT. | Vulnerability Assessment and Penetration Testing |
| 7 | What is phishing? | Fake messages that trick people into giving secrets |
| 8 | What is a write blocker? | Device that prevents changes to evidence |
| 9 | ISO standard for ISMS? | ISO/IEC 27001 |
| 10 | Section for cyber terrorism? | 66F |
| 11 | IPSec works at which layer? | Network layer |
| 12 | Who licenses Certifying Authorities? | Controller of Certifying Authorities |

## Group B (5 × 3, answer any three)

| # | Question | Where the answer is |
|---|---|---|
| 2 | Explain the CIA triad with examples. | [Unit 1](#u01-t-cia) |
| 3 | Differentiate virus, worm and trojan. | [Unit 2](#u02-t-malware) |
| 4 | What is threat modelling? Explain STRIDE. | [Unit 3](#u03-t-model) |
| 5 | What is chain of custody and why is it important? | [Unit 4](#u04-t-process) |
| 6 | Compare AH and ESP. | [Unit 5](#u05-t-ipsec) |

## Group C (15 × 3, answer any three)

**7.** (a) What is cyber terrorism and cyber warfare? [7] (b) How can critical infrastructure be protected? [8]
*Pointers:* [1.4](#u01-t-threats), [1.5](#u01-t-critical).

**8.** (a) Explain the stages of system hacking. [9] (b) What is sniffing and how is it prevented? [6]
*Pointers:* [2.5](#u02-t-system), [2.4](#u02-t-sniffing).

**9.** (a) Explain types of social engineering and defence. [10] (b) How are insider threats prevented? [5]
*Pointers:* [3.7](#u03-t-social), [3.8](#u03-t-insider).

**10.** (a) Explain the digital forensic investigation process. [10] (b) How would you write a forensic report? [5]
*Pointers:* [4.4](#u04-t-process), [4.6](#u04-t-report).

**11.** (a) Explain offences and penalties under the IT Act 2000. [10] (b) Role of the Controller and Certifying Authority. [5]
*Pointers:* [5.4](#u05-t-offences), [5.3](#u05-t-ca).

## How to mark yourself

For a 15-mark answer: definition 2, diagram 3, points with explanation 8, example and conclusion 2.

# Unit 1 · Introduction to Cyber Security

[⬅ README](README.md) · [Next: Unit 2 ➡](02_Hackers_Cyber_Crimes.md)

**Syllabus (6 L):** introduction, importance and challenges, cyberspace, cyber threats, cyberwarfare, CIA triad, cyber terrorism, security of critical infrastructure, organisational implications.

🔴 **CIA triad and the threat types are near-certain questions.**

| Topic | Tier |
|---|---|
| [1.1 Cyber security and cyberspace](#t-intro) | 🔴 |
| [1.2 Importance and challenges](#t-challenges) | 🔴 |
| [1.3 CIA triad](#t-cia) | 🔴 |
| [1.4 Cyber threats, terrorism, warfare](#t-threats) | 🔴 |
| [1.5 Critical infrastructure](#t-critical) | 🟠 |
| [1.6 Organisational implications](#t-org) | 🟠 |

## Memory map

![Fig 1.1: Unit 1 memory map](assets/01_mindmap.png)

*Fig 1.1: Unit 1 memory map.*

---

<a id="t-intro"></a>
## 1.1 Cyber security and cyberspace 🔴

> **Cyber security:** *the practice of protecting computers, networks, programs and data from attack, damage or unauthorised access.*

> **Cyberspace:** *the virtual environment created by interconnected computers and networks, where information is stored, shared and used.* (The word was popularised by the writer William Gibson.)

**Kid version:** your house has walls, locks and a watchman. Your phone and college server need the same, but the thief can sit in another country.

**Related:** information security protects information in any form (paper too); cyber security protects the digital world.

<a id="t-challenges"></a>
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

<a id="t-cia"></a>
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

<a id="t-threats"></a>
## 1.4 Cyber threats, terrorism and warfare 🔴

> **Threat:** anything that can cause harm. **Vulnerability:** a weakness. **Risk:** chance × impact of a threat using a weakness. **Exploit:** the method that uses a weakness. **Attack:** the actual attempt.

**Trick:** open window = vulnerability, thief = threat, chance of theft = risk, climbing in = attack.

![Fig 1.4: Crime, terrorism, warfare](assets/01_threats.png)

*Fig 1.4: Difference is mainly **who** and **why**.*

**Common threats:** malware, phishing, ransomware, DoS/DDoS, data breach, insider misuse, web attacks (SQL injection, XSS), supply-chain attacks.

**Cyber warfare forms:** espionage, sabotage of infrastructure, propaganda and disinformation, disruption of communication.

<a id="t-critical"></a>
## 1.5 Security of critical infrastructure 🟠

> **Critical infrastructure:** *systems whose failure would seriously harm national security, economy, public health or safety.* The IT Act (Section 70) calls a computer resource of this kind, when notified, a **protected system**.

**Sectors:** power, banking and finance, telecom, transport, government, health, water.

**Why vulnerable:** old industrial control systems (**SCADA/ICS**), designed for isolation but now connected.

**Protection:** network segmentation, access control, patching, monitoring, incident response, backups, drills.

**Indian bodies:** **NCIIPC** (National Critical Information Infrastructure Protection Centre) and **CERT-In** (Indian Computer Emergency Response Team, the national incident agency).

<a id="t-org"></a>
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

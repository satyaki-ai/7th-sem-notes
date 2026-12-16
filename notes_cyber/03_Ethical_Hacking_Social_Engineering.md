# Unit 3 · Ethical Hacking and Social Engineering

[⬅ Unit 2](02_Hackers_Cyber_Crimes.md) · [README](README.md) · [Next: Unit 4 ➡](04_Forensics_Auditing.md)

**Syllabus (8 L):** ethical hacking concepts and scope, threats and attack vectors, information assurance, threat modelling, enterprise information security architecture, VAPT, types of social engineering, insider attacks, targets and defence.

🔴 **VAPT and social engineering are strong long-question material.**

| Topic | Tier |
|---|---|
| [3.1 Ethical hacking: concept and scope](#t-ethical) | 🔴 |
| [3.2 Threats and attack vectors](#t-vectors) | 🟠 |
| [3.3 Information assurance](#t-ia) | 🟠 |
| [3.4 Threat modelling](#t-model) | 🔴 |
| [3.5 Enterprise security architecture](#t-eisa) | 🟠 |
| [3.6 VAPT](#t-vapt) | 🔴 |
| [3.7 Social engineering](#t-social) | 🔴 |
| [3.8 Insider threats](#t-insider) | 🔴 |

## Memory map

![Fig 3.1: Unit 3 memory map](assets/03_mindmap.png)

*Fig 3.1: Unit 3 memory map.*

---

<a id="t-ethical"></a>
## 3.1 Ethical hacking: concept and scope 🔴

> **Definition:** *Ethical hacking is the authorised use of attacker techniques to find weaknesses so that they can be fixed.*

**Rules:** (1) written permission, (2) defined scope and time, (3) no unnecessary damage, (4) keep data confidential, (5) report everything.

**Scope:** network, web and mobile applications, wireless, social engineering tests, physical security, cloud.

**By knowledge given:** **black box** (no information), **white box** (full information), **grey box** (partial).

<a id="t-vectors"></a>
## 3.2 Threats and attack vectors 🟠

> **Attack vector:** *the path or method used to reach the target.*

Examples: email, web, removable media, wireless, cloud misconfiguration, mobile apps, supply chain, insiders, unpatched services.

**Threat categories:** natural (flood), physical (theft), human (hacker, insider), technical (failure).

**Attack surface** = the total of all vectors. Reduce it by removing unused services.

<a id="t-ia"></a>
## 3.3 Information assurance 🟠

> **Definition:** *Measures that protect and defend information and systems by ensuring their availability, integrity, authentication, confidentiality and non-repudiation.*

Mnemonic **"CIA-AN"**. It is wider than security: it also covers **restoration** (protect, detect, react).

**Process:** make policy → identify assets and risks → apply controls → monitor → respond and recover.

<a id="t-model"></a>
## 3.4 Threat modelling 🔴

> **Definition:** *A structured way of finding what can go wrong in a system before it does, and deciding what to do about it.*

![Fig 3.2: Threat modelling steps](assets/03_tm.png)

*Fig 3.2: Six steps.*

![Fig 3.3: STRIDE](assets/03_stride.png)

*Fig 3.3: **STRIDE**, each threat breaks one security property.*

**DREAD** rates a threat: **D**amage, **R**eproducibility, **E**xploitability, **A**ffected users, **D**iscoverability.

**Example:** for a login page: spoofing (stolen password → MFA), tampering (modified request → server-side checks), DoS (many attempts → rate limit).

<a id="t-eisa"></a>
## 3.5 Enterprise Information Security Architecture (EISA) 🟠

> **Definition:** *A plan that describes how security is organised across an enterprise's business, information, applications and technology so that it supports business goals.*

![Fig 3.4: EISA layers](assets/03_eisa.png)

*Fig 3.4: Governance runs across all layers.*

**Goals:** align security with business, consistent controls, risk management, compliance. **Frameworks:** SABSA, TOGAF (with security), NIST Cybersecurity Framework (Identify, Protect, Detect, Respond, Recover; version 2.0 adds Govern).

<a id="t-vapt"></a>
## 3.6 Vulnerability Assessment and Penetration Testing 🔴

![Fig 3.5: VA vs PT](assets/03_va_pt.png)

*Fig 3.5: VA finds, PT proves.*

![Fig 3.6: Pentest process](assets/03_pentest.png)

*Fig 3.6: **Draw this flow** for a VAPT question.*

**Common tools (names only):** Nmap (scanning), Nessus / OpenVAS (vulnerability scanning), Burp Suite / OWASP ZAP (web testing), Metasploit (exploitation framework), Wireshark (packets).

<a id="t-social"></a>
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

<a id="t-insider"></a>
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

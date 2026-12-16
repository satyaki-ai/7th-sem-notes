# Unit 2 · Hackers and Cyber Crimes

[⬅ Unit 1](01_Introduction.md) · [README](README.md) · [Next: Unit 3 ➡](03_Ethical_Hacking_Social_Engineering.md)

**Syllabus (7 L):** types of hackers, hackers vs crackers, attacks and vulnerabilities, malware, sniffing, gaining access, escalating privileges, executing applications, hiding files, covering tracks, worms, trojans, viruses, backdoors.

🔴 **Malware comparison and hacker types are favourite questions.** (These notes explain attacks so that you can defend against them.)

| Topic | Tier |
|---|---|
| [2.1 Hackers and crackers](#t-hackers) | 🔴 |
| [2.2 Attacks and vulnerabilities](#t-attacks) | 🔴 |
| [2.3 Malware: virus, worm, trojan, backdoor](#t-malware) | 🔴 |
| [2.4 Sniffing](#t-sniffing) | 🟠 |
| [2.5 System hacking stages](#t-system) | 🔴 |

## Memory map

![Fig 2.1: Unit 2 memory map](assets/02_mindmap.png)

*Fig 2.1: Unit 2 memory map.*

---

<a id="t-hackers"></a>
## 2.1 Types of hackers; hackers and crackers 🔴

> **Hacker:** a person with deep technical skill who explores how systems work and finds weaknesses.
> **Cracker:** a person who breaks into systems with harmful intent.

![Fig 2.2: Hat colours](assets/02_hats.png)

*Fig 2.2: Permission is the line between legal and illegal.*

**Others:** **script kiddie** (uses ready tools without understanding), **hacktivist** (political cause), **state-sponsored**, **suicide hacker** (does not care about being caught), **phreaker** (telephone systems).

<a id="t-attacks"></a>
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

<a id="t-malware"></a>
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

<a id="t-sniffing"></a>
## 2.4 Sniffing 🟠

> **Sniffing:** *capturing and reading network packets.* Legal for administrators troubleshooting; illegal to spy.

| Passive | Active |
|---|---|
| only listens (hub, open Wi-Fi) | injects traffic (ARP spoofing, MAC flooding, DHCP spoofing, DNS poisoning) |
| hard to detect | can be detected |

![Fig 2.5: ARP spoofing](assets/02_arp.png)

*Fig 2.5: The attacker tells each side a lie, so traffic passes through them.*

**Tools:** Wireshark, tcpdump. **Weak protocols** that send plain text: HTTP, FTP, Telnet, POP3. Use HTTPS, SFTP, SSH instead.

<a id="t-system"></a>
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

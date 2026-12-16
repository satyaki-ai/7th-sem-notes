# Unit 5 · Cyber Ethics, Cyber Laws and IPSec

[⬅ Unit 4](04_Forensics_Auditing.md) · [README](README.md)

**Syllabus (5 L):** cyber laws, e-commerce and e-governance, Certifying Authority and Controller, offences and penalties under the IT Act 2000, IPR in cyberspace, network layer: IPSec.

🔴 **Law sections and IPSec are easy marks if memorised.**

| Topic | Tier |
|---|---|
| [5.1 Cyber ethics and cyber law](#t-law) | 🔴 |
| [5.2 E-commerce and e-governance](#t-egov) | 🟠 |
| [5.3 Controller and Certifying Authority](#t-ca) | 🔴 |
| [5.4 Offences and penalties](#t-offences) | 🔴 |
| [5.5 IPR in cyberspace](#t-ipr) | 🟠 |
| [5.6 IPSec](#t-ipsec) | 🔴 |

## Memory map

![Fig 5.1: Unit 5 memory map](assets/05_mindmap.png)

*Fig 5.1: Unit 5 memory map.*

---

<a id="t-law"></a>
## 5.1 Cyber ethics and cyber law 🔴

> **Cyber ethics:** good behaviour online: respect privacy, do not steal, do not harm, do not spread falsehood.

> **Cyber law:** the law dealing with computers, networks and electronic transactions. In India the main law is the **Information Technology Act, 2000**, amended in **2008**.

**Objectives of the IT Act:** legal recognition of electronic records and digital signatures; enable e-commerce and e-filing with government; define offences and penalties. It was based on the **UNCITRAL Model Law on E-Commerce (1996)**.

**Also:** the **Digital Personal Data Protection Act, 2023** for personal data.

<a id="t-egov"></a>
## 5.2 E-commerce and e-governance 🟠

> **E-commerce:** buying and selling over electronic networks (B2B, B2C, C2C, C2B).
> **E-governance:** government using ICT to give services and run itself.

![Fig 5.2: E-governance](assets/05_egov.png)

*Fig 5.2: Four directions.*

**IT Act support:** Section 4 (legal recognition of electronic records), Section 5 (electronic signatures), Section 6 (use in government), Section 10A (validity of electronic contracts).

<a id="t-ca"></a>
## 5.3 Certifying Authority and Controller 🔴

![Fig 5.3: The trust chain](assets/05_pki.png)

*Fig 5.3: **Draw this chain.***

> **Controller of Certifying Authorities (CCA):** appointed by the Central Government (Section 17) to license and supervise Certifying Authorities.

**Functions of the Controller (Section 18):** supervise CAs; certify their public keys; set standards and qualifications; specify certificate format and contents; resolve conflicts of interest; keep a public database of records.

> **Certifying Authority (CA):** a licensed body that issues **Digital Signature Certificates** after verifying identity.

**Duties of a CA:** verify applicants, issue, **suspend and revoke** certificates, publish them (repository and CRL), follow secure procedures, keep keys safe.

**Digital signature in two lines:** hash the message, encrypt the hash with the **private** key; anyone verifies with the **public** key. It gives authenticity, integrity and non-repudiation.

<a id="t-offences"></a>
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

<a id="t-ipr"></a>
## 5.5 Intellectual property rights in cyberspace 🟠

![Fig 5.5: Kinds of IP](assets/05_ipr.png)

*Fig 5.5: Four kinds.*

**Online problems:** software piracy, illegal downloads, **cybersquatting** (registering someone's brand as a domain to sell it back), typosquatting, deep linking, framing, meta-tag misuse.

**Remedies:** Copyright Act 1957 (computer programs are protected as literary works; knowingly using a pirated program is an offence under Section 63B), trademark law, domain dispute policies (**UDRP**, and **INDRP** for .in).

**Note:** a computer programme *per se* is not patentable in India (Section 3(k), Patents Act).

<a id="t-ipsec"></a>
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

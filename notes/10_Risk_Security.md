# Unit 10 · Risk of E-Commerce: Security, Firewall, Cryptography, Keys, Passwords, Digital Certificates & Signatures

[⬅ Unit 9](09_EDI.md) · [README](README.md) · [Next: Unit 11 ➡](11_ERP.md)

**Syllabus (4 L):** Overview, security for e-commerce, security standards, firewall, cryptography, key management, password systems, digital certificates, digital signatures.

**PYQ hits: 1 long question, 15 marks (2024-25): C-10 (a) firewall benefits (b) functions in e-commerce (c) categories.** Also linked: SET (B-4) and payment risks (C-7b) from Unit 7.
🟠 **Watch-list:** digital signature, digital certificate and cryptography were *not* asked in 2024-25 but are classic long-answer topics. Learn them.

| Topic | Tier | PYQ hits |
|---|---|---|
| [10.1 Overview: risks & security services (CIA + AN)](#t-overview) | 🟠 | links to C-7b |
| [10.2 Security standards / protocols](#t-standards) | 🟠 | links to B-4 (SET) |
| [10.3 Firewall: benefits, functions, categories, DMZ](#t-firewall) | 🔴 | C-10 a, b, c (2024-25) |
| [10.4 Cryptography: symmetric vs asymmetric, hashing](#t-crypto) | 🟠 | – |
| [10.5 Key management & PKI](#t-keymgmt) | 🟢 | – |
| [10.6 Password systems](#t-passwords) | 🟢 | – |
| [10.7 Digital signatures](#t-dsig) | 🟠 | – |
| [10.8 Digital certificates (X.509)](#t-dcert) | 🟠 | – |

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

<a id="t-overview"></a>
## 10.1 Overview: risk and security for e-commerce 🟠

> **Definition:** *E-commerce security is the protection of e-commerce assets (data, money, systems and customers) from unauthorised access, use, change or destruction, so that online transactions can be trusted.*

**Risks** (full list in [Unit 1 threats](01_Overview_CyberLaws.md#t-threats) and [Unit 7 payment risks](07_E-Payment.md#t-threats)): hacking, malware, phishing, DoS, data theft, card fraud, spoofing, insider misuse.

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

<a id="t-standards"></a>
## 10.2 Security standards for e-commerce 🟠

| Standard | What it secures | One line |
|---|---|---|
| **SSL / TLS (HTTPS)** | Browser ↔ server channel | Encrypts web traffic; padlock icon (TLS 1.2/1.3 today; SSL is obsolete) |
| **S-HTTP** | Individual web messages | Older message-level alternative to HTTPS |
| **SET** | Card payments | Dual signature, certificates ([Unit 7](07_E-Payment.md#t-set)) |
| **3-D Secure** | Online card payments | OTP/extra check by issuer (Verified by Visa, Mastercard Identity Check) |
| **PCI-DSS** | Merchants storing card data | Payment-card industry security rules |
| **X.509 / PKI** | Identity | Standard format for digital certificates |
| **IPsec / VPN** | Network-level traffic | Secure tunnels for extranets |
| **S/MIME, PGP** | E-mail | Signed and encrypted mail |
| **ISO/IEC 27001** | Whole organisation | Information-security management system |
| **Kerberos** | Network login | Ticket-based authentication |

---

<a id="t-firewall"></a>
## 10.3 Firewall 🔴

**PYQ hit: C-10 (a) "Discuss about a firewall with respect to its benefits." (b) "What are the functions of the firewall with respect to E-Commerce?" (c) "What are the different categories of a firewall?" (5 + 5 + 5)**

> **Definition:** *A firewall is a hardware device, software program or both, placed between a trusted internal network and an untrusted external network (the Internet), that **monitors and controls incoming and outgoing traffic according to a set of security rules**, allowing safe traffic and blocking the rest.*

**Kid version:** the security guard at your society gate. Visitors are checked against a list: the milkman may come in, strangers may not, and the guard writes everyone in a register.

![Fig 10.10: Firewall placement with DMZ](assets/10_dmz.png)

*Fig 10.10: Firewalls and a DMZ protecting an online shop. **Draw this** in C-10.*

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

<a id="t-crypto"></a>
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

**Real systems are hybrid:** TLS uses asymmetric crypto (RSA/ECDHE) to agree a key, then symmetric AES to encrypt the data. (DES and the RSA worked example are in [Unit 9](09_EDI.md#t-rsa).)

---

<a id="t-keymgmt"></a>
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

<a id="t-passwords"></a>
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

<a id="t-dsig"></a>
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

<a id="t-dcert"></a>
## 10.8 Digital certificates 🟠

> **Definition:** *A digital certificate is an electronic document, issued and **digitally signed by a trusted Certification Authority (CA)**, that **binds a public key to the identity of its owner** (person, company or website). It is the "digital ID card" or "digital passport" of the Internet.*

![Fig 10.7: X.509 certificate structure](assets/10_x509.png)

*Fig 10.7: Fields of an X.509 v3 digital certificate*

**How it is obtained:** generate key pair → send public key + identity proof to the **RA/CA** → CA verifies → CA signs the certificate → certificate published; revoked via **CRL/OCSP** if compromised.

**Types:** SSL/TLS (server) certificates (DV, OV, EV levels), personal/individual certificates, code-signing certificates, e-mail (S/MIME) certificates. In India, **Digital Signature Certificates (DSCs)** are issued by CAs licensed by the **CCA** (Class 3 DSCs are used for e-filing and e-tendering).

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

## Unit 10: 15-mark answer skeleton (matches C-10 of 2024-25)

| Part | Headings | Draw |
|---|---|---|
| (a) Firewall + benefits [5] | Definition → working (rule base, choke point) → 6–8 benefits | **Fig 10.10** (DMZ) |
| (b) Functions in e-commerce [5] | 8–10 functions (protect servers, DMZ, filtering, WAF, VPN, logging, DDoS) | Fig 10.8 (decision flow) |
| (c) Categories [5] | Packet filter, stateful, circuit-level, application proxy, NGFW + architectures; limitations | **Fig 10.9** |

Full answer: [PYQ 2024-25, Q10](PYQ_Solutions/PYQ_2024-25.md#q10).

**Possible future 15-marker:** "(a) Digital signature, (b) digital certificate, (c) difference". Use Figs 10.6, 10.7 and the comparison table above.

---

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

## PYQs from this unit

| Question | Marks | Solution |
|---|---|---|
| Firewall: benefits; functions in e-commerce; categories (C-10) | 15 | [Solved](PYQ_Solutions/PYQ_2024-25.md#q10) |
| Related: SET (B-4), payment risks (C-7b) | 5, 7 | [Q4](PYQ_Solutions/PYQ_2024-25.md#q4), [Q7](PYQ_Solutions/PYQ_2024-25.md#q7) |

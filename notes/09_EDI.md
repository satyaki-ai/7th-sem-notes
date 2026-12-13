# Unit 9 · Electronic Data Interchange (EDI)

[⬅ Unit 8](08_E-Marketing.md) · [README](README.md) · [Next: Unit 10 ➡](10_Risk_Security.md)

**Syllabus (2 L):** Meaning, benefits, concepts, applications, EDI model, protocols (UN/EDIFACT / GTDI, ANSI X12), data encryption (DES / RSA).

**PYQ hits: 1 long question, 15 marks (2024-25): C-11 (a) What is EDI? (b) its layered structure (c) EDI agreement.** A complete Group C question; easy to score full marks with diagrams.

| Topic | Tier | PYQ hits |
|---|---|---|
| [9.1 Meaning of EDI, concepts](#t-edi-meaning) | 🔴 | C-11a (2024-25) |
| [9.2 Benefits & applications](#t-benefits) | 🔴 | supports C-11a |
| [9.3 EDI model (how a document flows), VAN](#t-edi-model) | 🔴 | supports C-11 |
| [9.4 EDI layered structure](#t-edi-layers) | 🔴 | C-11b (2024-25) |
| [9.5 EDI agreement (trading partner agreement)](#t-edi-agreement) | 🔴 | C-11c (2024-25) |
| [9.6 Protocols: UN/EDIFACT, GTDI, ANSI X12](#t-protocols) | 🟢 | – |
| [9.7 Data encryption: DES](#t-des) | 🟠 | – |
| [9.8 Data encryption: RSA (with numeric)](#t-rsa) | 🟠 | – |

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

<a id="t-edi-meaning"></a>
## 9.1 What is EDI? 🔴

> **Definition (C-11a):** *Electronic Data Interchange (EDI) is the **computer-to-computer exchange of structured business documents** (purchase orders, invoices, shipping notices) between trading partners in a **standard electronic format** (UN/EDIFACT or ANSI X12), **without paper and without human re-typing**.*

**Kid version:** instead of the school writing a letter, posting it and someone typing it again at the other school, the two school computers simply "talk" in a shared language and the data lands directly in the other computer.

![Fig 9.2: Traditional vs EDI](assets/09_traditional_vs_edi.png)

*Fig 9.2: Paper-based exchange vs EDI. **Draw this** for "What is EDI?"*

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

### Brief history
1960s–70s transport industry (TDCC) → **ANSI X12** (USA, committee chartered **1979**) → **GTDI** in Europe → merged into **UN/EDIFACT** (**1987**, United Nations) → today EDI also runs over the Internet (**AS2**, 2005 RFC) and cloud B2B networks.

---

<a id="t-benefits"></a>
## 9.2 Benefits and applications of EDI 🔴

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

<a id="t-edi-model"></a>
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

<a id="t-edi-layers"></a>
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

<a id="t-edi-agreement"></a>
## 9.5 EDI agreement (trading partner agreement) 🔴

**PYQ hit: C-11c "Describe about EDI agreement." (5 marks)**

> **Definition:** *An EDI agreement (also called a **Trading Partner Agreement, TPA**, or **interchange agreement**) is a **legal contract** between two trading partners that sets the technical, business and legal rules for exchanging documents by EDI, so that electronic messages are **legally binding** and disputes can be settled.*

**Kid version:** before two friends start passing notes in a secret code, they agree: which code, which pocket to leave the notes in, how to say "got it", and what happens if a note goes missing.

**Why it is needed:** EDI replaces signed paper, so partners must agree in advance **when a message counts as a valid, signed order**, who pays for errors, and which law applies.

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

<a id="t-protocols"></a>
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

<a id="t-des"></a>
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

<a id="t-rsa"></a>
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

**In practice: hybrid.** Encrypt the EDI document with a fast symmetric key (DES/3DES/AES), and send that key encrypted with the receiver's RSA public key. Sign with the sender's RSA private key. (Full crypto notes in [Unit 10](10_Risk_Security.md#t-crypto).)

---

## Unit 9: 15-mark answer skeleton (matches C-11 of 2024-25)

| Part | Headings | Draw |
|---|---|---|
| (a) What is EDI? [5] | Definition → concepts (standards, translator, VAN, ack) → benefits → example | **Fig 9.2** (traditional vs EDI) or **Fig 9.3** (EDI model) |
| (b) Layered structure [5] | 4 layers with job + example each → why layering helps | **Fig 9.4** |
| (c) EDI agreement [5] | Definition → need → 8–10 clauses → model agreements (UNCID, ABA) | Clause table |

Full answer: [PYQ 2024-25, Q11](PYQ_Solutions/PYQ_2024-25.md#q11).

---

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

## PYQs from this unit

| Question | Marks | Solution |
|---|---|---|
| (a) What is EDI? (b) Its layered structure (c) EDI agreement (C-11) | 15 | [Solved](PYQ_Solutions/PYQ_2024-25.md#q11) |

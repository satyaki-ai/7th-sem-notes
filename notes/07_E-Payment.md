# Unit 7 · E-Payment Mechanisms

[⬅ Unit 6](06_Supply_Chain_Management.md) · [README](README.md) · [Next: Unit 8 ➡](08_E-Marketing.md)

**Syllabus (1 L):** Payment through card system, e-cheque, e-cash, e-payment threats & protections.

**PYQ hits: 5 questions, 26 marks (2024-25): A-VII (e-cheque), B-4 (SET), B-6 (EFT), C-7a (e-cash flow, 8), C-7b (risks in e-payment, 7).**
🔴🔴 **Only 1 lecture hour in the syllabus, but the most marks in the paper.** Best return for your time: learn this unit first.

| Topic | Tier | PYQ hits |
|---|---|---|
| [7.1 E-payment basics & types](#t-basics) | 🔴 | – (base for all) |
| [7.2 Payment through card system](#t-card) | 🔴 | links to B-4 |
| [7.3 SET: Secure Electronic Transaction](#t-set) | 🔴 | B-4 (2024-25) |
| [7.4 E-cheque](#t-echeque) | 🟠 | A-VII (2024-25) |
| [7.5 E-cash (transaction flow)](#t-ecash) | 🔴 | C-7a, 8 marks (2024-25) |
| [7.6 EFT: Electronic Funds Transfer (NEFT, RTGS, IMPS, UPI)](#t-eft) | 🔴 | B-6 (2024-25) |
| [7.7 E-payment threats/risks & protections](#t-threats) | 🔴 | C-7b, 7 marks (2024-25) |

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

<a id="t-basics"></a>
## 7.1 E-payment basics 🔴

> **Definition:** *An electronic payment system (EPS) is a way of paying for goods and services through electronic means (cards, e-cash, e-cheques, fund transfers, wallets, UPI) instead of cash or paper cheques.*

**Kid version:** instead of giving coins to the shopkeeper, your phone tells your bank "send ₹100 to the shop", and the bank does it in seconds.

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

### Properties a good e-payment system needs
**Security · anonymity/privacy (where needed) · acceptability · convertibility · efficiency (low cost) · flexibility · reliability · scalability · ease of use**.
**Mnemonic: "SAFE CARE"** → Security, Anonymity, Flexibility, Efficiency, Convertibility, Acceptability, Reliability, Ease of use.

![Fig 7.10: Indian e-payment milestones](assets/07_india_epayment_timeline.png)

*Fig 7.10: Electronic payment milestones in India (useful for examples)*

---

<a id="t-card"></a>
## 7.2 Payment through card system 🔴

> **Definition:** *A payment card is a plastic or virtual card issued by a bank that lets its holder pay a merchant electronically. The card network moves the money from the cardholder's bank (issuer) to the merchant's bank (acquirer).*

| Card | Pay when? | Note |
|---|---|---|
| **Credit card** | Later (bank gives credit, bill monthly) | Interest if unpaid |
| **Debit card** | Now (money taken from account) | Linked to savings account |
| **Charge card** | Full bill every month, no revolving credit | Amex (traditionally) |
| **Prepaid card** | Load money first | Gift cards, travel cards |
| **Smart card** | Has a **chip** storing data/value | EMV chip cards, Mondex (old e-cash card) |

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

<a id="t-set"></a>
## 7.3 SET: Secure Electronic Transaction 🔴

**PYQ hit: B-4 "Discuss about secure Electronic transaction." (5 marks)**

> **Definition:** *SET (Secure Electronic Transaction) is an open encryption and security specification, developed by **Visa and MasterCard in 1996** (with IBM, Microsoft, Netscape, RSA, VeriSign and others), to protect **credit-card transactions over the Internet**, using digital certificates, digital signatures and a **dual signature**.*

**Kid version:** you give the shop a **sealed envelope for the bank** (your card number) and an **open letter for the shop** (your order), stapled together with one signature. The shop can't open the bank envelope, and the bank can't read your shopping list, but both know they belong together.

### Participants
**Cardholder · Merchant · Issuer · Acquirer · Payment gateway · Certification Authority (CA)**.
**Mnemonic: "CMI-AGC"**: "**C**ats **M**ake **I**ce-cream **A**t **G**ood **C**afés".

### Services / features
1. **Confidentiality** of payment and order information (**encryption**, DES).
2. **Integrity** of data (**RSA digital signatures + SHA-1 hashes**).
3. **Cardholder authentication** (X.509 v3 **digital certificates**).
4. **Merchant authentication** (merchant certificate).
5. **Dual signature**: merchant can't see the card number; bank can't see the order.
6. Works over any network; does not depend on SSL.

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

### Dual signature (the star of SET)

![Fig 7.5: SET dual signature](assets/07_dual_signature.png)

*Fig 7.5: Creating the SET dual signature. **Draw this** for any SET question.*

**DS = E<sub>KRc</sub> [ H( H(PI) ∥ H(OI) ) ]**: hash PI, hash OI, join them, hash again, encrypt with the customer's private key.
- **Merchant** gets OI, PIMD, DS → checks the signature **without seeing card data**.
- **Bank** gets PI, OIMD, DS → checks the signature **without seeing what was bought**.

### Why SET failed in practice
Complex, slow, needed special **wallet software and certificates for every customer**, costly for merchants. Replaced by **SSL/TLS + 3-D Secure** (OTP) and tokenisation, but SET's ideas (certificates, dual signature) remain textbook favourites.

> 📝 **Exam tip:** Keywords that earn marks: **Visa & MasterCard 1996**, **participants**, **confidentiality, integrity, authentication**, **digital certificates**, **dual signature (PI, OI)**, **payment gateway**.

---

<a id="t-echeque"></a>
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

<a id="t-ecash"></a>
## 7.5 E-cash (electronic cash) 🔴

**PYQ hit: C-7a "What are the steps involved during transaction flow in e-cash system." (8 marks)**

> **Definition:** *E-cash is a digital form of money: a set of bank-signed digital "coins", each with a unique serial number, stored in an electronic wallet and used to pay online, while keeping the buyer **anonymous** like real cash.*

**Kid version:** you swap ₹500 from your bank account for 5 digital "₹100 coins". The bank stamps each coin with its secret seal. You give coins to a shop; the shop checks the seal and asks the bank, "Has this coin been used before?" If not, the shop gets the money.

**Inventor:** **David Chaum**, through his company **DigiCash** (1990s), using **blind signatures**. Modern relative: the RBI's **e-Rupee (CBDC)**, piloted from Dec 2022.

### Properties of e-cash
**Monetary value · interoperability · retrievability · security**, plus **anonymity, untraceability, double-spending prevention, divisibility, transferability, portability**.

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

### Online vs offline e-cash

| Online e-cash | Offline e-cash |
|---|---|
| Merchant checks with bank **during** the sale | Check happens **later** |
| Double spending caught immediately | Double spending caught later; the cheater's identity is revealed (cryptographic trick) |
| Example: DigiCash eCash | Example: Mondex smart card |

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

<a id="t-eft"></a>
## 7.6 EFT: Electronic Funds Transfer 🔴

**PYQ hit: B-6 "Discuss about electronic funds transfer." (5 marks)**

> **Definition:** *Electronic Funds Transfer (EFT) is the movement of money from one bank account to another through computer and communication networks, without paper money or cheques.*

### Types of EFT

| Type | Meaning | Example |
|---|---|---|
| **Direct deposit (credit)** | Employer pays salary straight into accounts | Salary via NEFT/NACH |
| **Direct debit / auto-debit** | Bills pulled from your account on a mandate | NACH/ECS for EMI, SIP |
| **Wire transfer** | Large, fast transfers, incl. international | RTGS, SWIFT |
| **ATM / POS transfers** | Card-based | Debit card swipe |
| **Online / mobile banking** | Customer-initiated transfers | NEFT, IMPS, UPI |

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

<a id="t-threats"></a>
## 7.7 E-payment risks (threats) and protections 🔴

**PYQ hit: C-7b "Discuss about the risks involved in electronic payment system." (7 marks)**

> **One-liner:** *E-payment risks are the dangers of losing money, data or trust in electronic payments, through fraud, hacking, technical failure, privacy loss or legal problems.*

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

## Unit 7: 15-mark answer skeleton (matches C-7 of 2024-25)

| Part | Headings | Draw |
|---|---|---|
| (a) E-cash transaction flow [8] | Definition → parties → **9 numbered steps** → blind signature line → properties → online vs offline | **Fig 7.7** sequence diagram |
| (b) Risks in e-payment [7] | Definition → 6 risk groups with examples → protections → RBI zero-liability | Threat → protection table |

Full answer: [PYQ 2024-25, Q7](PYQ_Solutions/PYQ_2024-25.md#q7).

---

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

## PYQs from this unit

| Question | Marks | Solution |
|---|---|---|
| What is e-cheque? (A-VII) | 1 | [Solved](PYQ_Solutions/PYQ_2024-25.md#q1) |
| Discuss Secure Electronic Transaction (B-4) | 5 | [Solved](PYQ_Solutions/PYQ_2024-25.md#q4) |
| Discuss electronic funds transfer (B-6) | 5 | [Solved](PYQ_Solutions/PYQ_2024-25.md#q6) |
| Steps in e-cash transaction flow (C-7a) | 8 | [Solved](PYQ_Solutions/PYQ_2024-25.md#q7) |
| Risks in electronic payment systems (C-7b) | 7 | [Solved](PYQ_Solutions/PYQ_2024-25.md#q7) |

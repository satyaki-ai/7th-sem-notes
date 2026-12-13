# Unit 2 · Technologies: Networking, Internet/Intranet/Extranet, WAP, Mobile Commerce, Infrastructure

[⬅ Unit 1](01_Overview_CyberLaws.md) · [README](README.md) · [Next: Unit 3 ➡](03_Business_Models.md)

**Syllabus (5 L):** Relationship between e-commerce & networking, different types of networking commerce, Internet, intranet & extranet, EDI systems, Wireless Application Protocol: definition, handheld devices, mobility & commerce, mobile computing, wireless web, web security, infrastructure requirement for e-commerce.

**PYQ hits: 4 questions, 16 marks (2024-25): A-XI, C-9 (a, b, c).** One full Group C question came from this unit.

| Topic | Tier | PYQ hits |
|---|---|---|
| [2.1 E-commerce & networking, types of network commerce](#t-networking) | 🟢 | – |
| [2.2 Internet, intranet, extranet](#t-internet-intranet-extranet) | 🟢 | – (classic comparison) |
| [2.3 EDI systems (short)](#t-edi-systems) | 🟢 | see Unit 9 (C-11) |
| [2.4 WAP: definition, architecture, stack, importance](#t-wap) | 🔴 | A-XI, C-9a (2024-25) |
| [2.5 Handheld devices](#t-handheld) | 🔴 | C-9b (2024-25) |
| [2.6 Mobility, mobile computing & m-commerce](#t-mobile) | 🟠 | – |
| [2.7 Wireless web](#t-wireless-web) | 🟢 | – |
| [2.8 Web security](#t-web-security) | 🟠 | – (links to Unit 10) |
| [2.9 Infrastructure requirement for e-commerce](#t-infrastructure) | 🔴 | C-9c (2024-25) |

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

<a id="t-networking"></a>
## 2.1 Relationship between e-commerce and networking 🟢

> **One-liner:** *E-commerce cannot exist without networking: the network is the "road" on which orders, information and money travel between buyers, sellers and banks.*

- **No network → no e-commerce.** Every click, order, payment and delivery update is data moving over a network.
- Networks give **reach** (global customers), **speed** (instant orders), **low cost** (no paper) and **connection between partners** (suppliers, banks, couriers).
- Better networks created new kinds of e-commerce: Internet → online shops; mobile networks → m-commerce; 4G/5G → video shopping, UPI.

### Types of network commerce

| Type | Network used | Who trades | Example |
|---|---|---|---|
| **Internet commerce** | Public Internet | Anyone (B2C, C2C) | Amazon, OLX |
| **Intranet commerce** | Company's private network | Departments, employees | Employee canteen ordering, internal procurement |
| **Extranet commerce** | Intranet opened to partners | Business partners (B2B) | Maruti's supplier portal, dealer ordering |
| **EDI / VAN commerce** | Value-added network | Large trading partners | Walmart ↔ suppliers' purchase orders and invoices |
| **Mobile / wireless commerce** | Cellular / Wi-Fi / WAP | Mobile users | Paytm, PhonePe, IRCTC app |

---

<a id="t-internet-intranet-extranet"></a>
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

<a id="t-edi-systems"></a>
## 2.3 EDI systems (short; full detail in Unit 9) 🟢

> *EDI (Electronic Data Interchange) is the computer-to-computer exchange of business documents such as purchase orders and invoices in a standard format, without paper or human re-typing.*

- Runs over **VANs** (value-added networks) or the Internet (AS2).
- Standards: **UN/EDIFACT** (international) and **ANSI X12** (USA).
- ➡ Full notes (EDI model, layered structure, EDI agreement) in [Unit 9](09_EDI.md).

---

<a id="t-wap"></a>
## 2.4 Wireless Application Protocol (WAP) 🔴

**PYQ hits: A-XI "Full form of WAP" (1 mark), C-9a "Define WAP. Explain its importance in e-commerce" (2+3 marks).**

> **Definition (2 marks):** *WAP (**Wireless Application Protocol**) is an open, global standard set of communication protocols that lets wireless handheld devices such as mobile phones and PDAs access the Internet and use web services, even with small screens, little memory and low bandwidth.*

**Kid version:** old phones had tiny screens and very slow networks, so the normal web was too "heavy" for them. WAP is like a **translator plus diet plan**: it shrinks web pages and speaks a lighter language the phone understands.

### Background facts
- Created by the **WAP Forum**, founded in **1997** by **Ericsson, Motorola, Nokia and Unwired Planet** (later Phone.com).
- WAP 1.0 in **1998**; WAP 2.0 in **2002** (moved to standard TCP/IP, HTTP and XHTML Mobile Profile).
- The WAP Forum became part of the **Open Mobile Alliance (OMA)** in 2002.
- Pages are written in **WML (Wireless Markup Language)**, organised as a **"deck" of "cards"**; scripting uses **WMLScript**.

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

### 🧠 Quick check
1. Which WAP layer is the "TLS" of the wireless world?
2. What markup language do WAP pages use?
3. What does a WAP gateway do?

<details><summary>Answers</summary>

1. WTLS. 2. WML (Wireless Markup Language). 3. Translates between WAP (WSP) and Internet (HTTP), and encodes/compresses content for the phone.
</details>

---

<a id="t-handheld"></a>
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

### Uses in e-commerce

- **M-commerce:** shopping apps (Flipkart, Myntra), food (Swiggy, Zomato), travel (IRCTC, MakeMyTrip).
- **Mobile payments:** UPI apps, wallets, **NFC tap-to-pay**, QR codes.
- **Delivery & logistics:** delivery agents use handheld devices to scan parcels, capture signatures/OTP, take card payments (handheld POS).
- **Warehouse:** handheld **barcode/RFID scanners** for stock counting.
- **Field sales:** sales staff take orders on tablets and sync with ERP.
- **Location-based services:** nearby store offers via GPS.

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

<a id="t-mobile"></a>
## 2.6 Mobility, mobile computing and m-commerce 🟠

> - **Mobile computing:** *using a computing device while on the move, connected to a network through wireless links.* It has 3 parts: **mobile communication** (network), **mobile hardware** (devices), **mobile software** (apps, OS).
> - **M-commerce (mobile commerce):** *buying and selling goods and services through wireless handheld devices such as mobile phones and tablets.*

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

<a id="t-wireless-web"></a>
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

<a id="t-web-security"></a>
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
| **Digital certificates** | Identity | Proves the site is genuine ([Unit 10](10_Risk_Security.md#t-dcert)) |
| **Firewall** | Server/network | Filters traffic ([Unit 10](10_Risk_Security.md#t-firewall)) |
| **Authentication** (passwords, OTP) | Accounts | Confirms the user |
| **Input validation, patches** | Server | Stops SQL injection, XSS |
| **SET** | Card payments | Dual signature ([Unit 7](07_E-Payment.md#t-set)) |

---

<a id="t-infrastructure"></a>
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
| 8 | **Legal / policy** | IT Act, consumer rules, GST registration | [Unit 1](01_Overview_CyberLaws.md#t-rules) |
| 9 | **Human resources** | Developers, admins, security team, support staff | – |
| 10 | **Customer support** | Call center, chat, e-mail | [Unit 5](05_Four_Cs.md#t-callcenter) |

**Mnemonic: "Never Have Silly Errors; Secure Payments Lead Loyal Happy Customers"** → Network, Hardware, System software, E-com software, Security, Payment, Logistics, Legal, HR, Customer support.

> 📝 **Exam tip:** Say "**front-end** (website/app the customer sees) + **back-end** (servers, database, payment, logistics)". Draw the layered diagram, then explain each layer in one line.

---

## Unit 2: 15-mark answer skeleton (matches C-9 of 2024-25)

| Part | Headings | Draw |
|---|---|---|
| (a) Define WAP + importance [2+3] | Full form, definition, WAP Forum 1997 → 5 importance points | Fig 2.3 (architecture) or Fig 2.4 (stack) |
| (b) Handheld devices [5] | Definition → types → features table → e-commerce uses → limitations | Fig 2.5 |
| (c) Infrastructure [5] | 7–10 requirements with one line each | Fig 2.8 |

Full answer: [PYQ 2024-25, Q9](PYQ_Solutions/PYQ_2024-25.md#q9).

---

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

## PYQs from this unit

| Question | Marks | Solution |
|---|---|---|
| What is full form of WAP? (A-XI) | 1 | [Solved](PYQ_Solutions/PYQ_2024-25.md#q1) |
| Define WAP; its importance in e-commerce (C-9a) | 2+3 | [Solved](PYQ_Solutions/PYQ_2024-25.md#q9) |
| What are handheld devices (C-9b) | 5 | [Solved](PYQ_Solutions/PYQ_2024-25.md#q9) |
| Infrastructure requirement for e-commerce (C-9c) | 5 | [Solved](PYQ_Solutions/PYQ_2024-25.md#q9) |

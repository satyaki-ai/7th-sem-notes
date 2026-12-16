# Unit 4 · Services and Applications

[⬅ Unit 3](03_Cloud_Infrastructure.md) · [README](README.md)

**Syllabus (8 L):** SOA (messages, protocol stack), event-driven SOA, Enterprise Service Bus, service catalogues, cloud applications and transactions, attributes, abstraction and cloud bursting, cloud APIs, cloud storage (manned, unmanned), webmail, syndication.

🔴 **SOA is the heart of this unit.**

| Topic | Tier |
|---|---|
| [4.1 Service Oriented Architecture](#t-soa) | 🔴 |
| [4.2 Protocol stack](#t-stack) | 🔴 |
| [4.3 Event-driven SOA, ESB, service catalogue](#t-esb) | 🔴 |
| [4.4 Applications in the cloud](#t-apps) | 🟠 |
| [4.5 Abstraction, cloud bursting, APIs](#t-burst) | 🔴 |
| [4.6 Cloud storage](#t-storage) | 🟠 |
| [4.7 Webmail](#t-mail) | 🟢 |
| [4.8 Syndication](#t-syndication) | 🟠 |

## Memory map

![Fig 4.1: Unit 4 memory map](assets/04_mindmap.png)

*Fig 4.1: Unit 4 memory map.*

---

<a id="t-soa"></a>
## 4.1 Service Oriented Architecture 🔴

> **Definition:** *SOA is a design style in which an application is built from independent, reusable services that are loosely coupled and communicate through standard messages.*

**Kid version:** a food court. Each stall does one thing well and takes orders in the same simple way. You combine them into your meal.

![Fig 4.2: SOA triangle](assets/04_soa_triangle.png)

*Fig 4.2: Publish, find, bind. **Draw this.***

**Principles:** loose coupling, reusability, standard contract, abstraction, autonomy, statelessness, discoverability, composability.

**Message-based transactions:** services exchange self-describing messages (header + body). Patterns: **request-reply** (synchronous), **one-way**, **publish-subscribe** (asynchronous).

<a id="t-stack"></a>
## 4.2 Protocol stack of an SOA architecture 🔴

![Fig 4.3: SOA protocol stack](assets/04_protocol_stack.png)

*Fig 4.3: Bottom moves bytes; top runs the business.*

| | SOAP | REST |
|---|---|---|
| What | protocol | architectural style |
| Format | XML | often JSON |
| Contract | WSDL | often OpenAPI |
| Weight | heavy, strong security standards | light, fast |

<a id="t-esb"></a>
## 4.3 Event-driven SOA, ESB and service catalogues 🔴

> **Event-driven SOA:** *services react to events that are published, instead of being called directly.*

![Fig 4.4: Event flow](assets/04_eda.png)

*Fig 4.4: One event, many reactions.*

> **Enterprise Service Bus (ESB):** *middleware that connects services: it routes messages, converts formats and protocols, and applies security and logging.*

![Fig 4.5: ESB](assets/04_esb.png)

*Fig 4.5: Without an ESB every app needs a wire to every other app (n(n−1)/2 links).*

> **Service catalogue:** *a list of the services offered, with description, interface, owner, price and SLA.* Users pick from it (self-service); a **registry** is its technical, machine-readable form.

<a id="t-apps"></a>
## 4.4 Applications in the cloud 🟠

**Cloud transactions:** a transaction is a group of steps that must succeed or fail together.

![Fig 4.6: ACID](assets/04_transaction.png)

*Fig 4.6: The ACID rules.*

In distributed clouds, **CAP theorem** says that during a network partition a system must choose between **consistency** and **availability**, so many services accept **eventual consistency** (**BASE**).

**Functionality mapping:** deciding which parts of an application run where (client, cloud, on-premises) and which cloud service handles each function.

**Application attributes** (what the app needs): compute, memory, storage, latency, security, compliance, availability.

**Cloud service attributes** (what the service gives): price, scalability, availability SLA, location, security features, APIs, support.

Choose a service whose attributes match the application's attributes.

<a id="t-burst"></a>
## 4.5 System abstraction, cloud bursting and cloud APIs 🔴

**System abstraction:** the application sees logical resources (a queue, a bucket, an instance) and not the machines.

> **Cloud bursting:** *a hybrid-cloud method where an application normally runs in a private cloud and "bursts" into a public cloud when demand goes beyond capacity.*

![Fig 4.7: Cloud bursting](assets/04_bursting.png)

*Fig 4.7: Pay for extra capacity only during the peak.*

**Needs:** compatible platforms, fast network, load balancer that knows both sides, data rules.

> **Cloud API:** *the programming interface through which applications use and control cloud services.* Kinds: **infrastructure** APIs (create a VM), **service** APIs (database, queue), **application** APIs (CRM data). Mostly REST over HTTPS with keys or OAuth tokens.

<a id="t-storage"></a>
## 4.6 Cloud-based storage 🟠

> **Definition:** *storage provided over the network, where data is kept on the provider's servers and accessed on demand.*

![Fig 4.8: Manned and unmanned](assets/04_storage.png)

*Fig 4.8: Do-it-yourself vs ready-to-use.*

**Also by type:** **object** (files with metadata, e.g. S3), **block** (virtual disks), **file** (shared folders). **Good:** anywhere access, backup, pay per GB. **Bad:** needs internet, privacy, egress cost.

<a id="t-mail"></a>
## 4.7 Webmail services 🟢

> Webmail = email used through a browser, stored on the provider's servers. A classic **SaaS**.

| Service | Point to remember |
|---|---|
| **Gmail** | large storage, labels, conversation view, spam filtering, search |
| **Mail2Web** | early service to read any POP/IMAP mailbox from a browser |
| **Windows Live Hotmail** | one of the first webmails; now **Outlook.com** |
| **Yahoo Mail** | long-running free webmail with folders and filters |

**Protocols:** SMTP sends; POP3 downloads; IMAP keeps mail on the server and syncs.

<a id="t-syndication"></a>
## 4.8 Syndication services 🟠

> **Content syndication:** *publishing content in a standard feed so other sites and readers can automatically receive updates.*

![Fig 4.9: Feed flow](assets/04_syndication.png)

*Fig 4.9: Subscribe once, news comes to you.*

**Formats:** **RSS** (Really Simple Syndication) and **Atom**, both XML. **Uses:** news, blogs, podcasts.

---

## 15-mark answer skeletons

1. **Explain SOA:** define → Fig 4.2 → principles → protocol stack (Fig 4.3) → SOAP vs REST → ESB → advantages.
2. **Cloud applications and storage:** transactions (ACID) → bursting → APIs → storage types.

## Likely MCQs

1. Service description language: **WSDL**.
2. Service registry standard: **UDDI**.
3. Middleware for routing and transformation: **ESB**.
4. Overflow from private to public cloud: **bursting**.
5. RSS and Atom are used for **syndication**.

## Quick quiz

1. What is loose coupling?
2. Name the three SOA roles.
3. Expand ACID.
4. Manned vs unmanned storage?

<details><summary>Check your answers</summary>

1. Services depend on each other's contract, not internal details.
2. Provider, consumer, registry.
3. Atomicity, consistency, isolation, durability.
4. You manage raw space vs ready-made service.

</details>

# Unit 1 · Cloud Computing: Definition and Basics

[⬅ README](README.md) · [Next: Unit 2 ➡](02_Platforms_Virtualisation.md)

**Syllabus (9 L):** Defining a cloud, NIST and Cloud Cube models, deployment and service models, cloud reference model, characteristics, benefits, composability and building blocks, connecting to the cloud, IaaS, PaaS, SaaS, IDaaS, CaaS.

🔴 **The foundation unit. Definitions, NIST and the service models are the safest marks in the paper.**

| Topic | Tier |
|---|---|
| [1.1 What is cloud computing](#t-define) | 🔴 |
| [1.2 NIST model and characteristics](#t-nist) | 🔴 |
| [1.3 Deployment models](#t-deploy) | 🔴 |
| [1.4 Cloud Cube model](#t-cube) | 🟠 |
| [1.5 Cloud reference model](#t-reference) | 🟠 |
| [1.6 Paradigm shift, benefits, limits](#t-benefits) | 🔴 |
| [1.7 Composability and building blocks](#t-compose) | 🟠 |
| [1.8 IaaS](#t-iaas) | 🔴 |
| [1.9 PaaS](#t-paas) | 🔴 |
| [1.10 SaaS, Open SaaS and SOA](#t-saas) | 🔴 |
| [1.11 IDaaS and CaaS](#t-idaas) | 🟠 |

## Memory map

![Fig 1.1: Unit 1 memory map](assets/01_mindmap.png)

*Fig 1.1: Unit 1 memory map. The magic number is **5-3-4**.*

---

<a id="t-define"></a>
## 1.1 What is cloud computing? 🔴

> **Definition (NIST):** *Cloud computing is a model for enabling convenient, on-demand network access to a shared pool of configurable computing resources (networks, servers, storage, applications and services) that can be rapidly provisioned and released with minimal management effort or provider interaction.*

**Kid version:** you do not dig a well in your house. You open a tap, water comes, and you pay for what you used. Cloud = **computing from a tap**.

"Cloud" is drawn as a cloud because the user does not care what is inside it.

<a id="t-nist"></a>
## 1.2 NIST model 🔴

NIST (National Institute of Standards and Technology, USA), publication SP 800-145, says: **5 characteristics, 3 service models, 4 deployment models.**

![Fig 1.2: Five essential characteristics](assets/01_nist_char.png)

*Fig 1.2: **Draw this** whenever "characteristics of cloud" is asked.*

Other characteristics often listed: multi-tenancy, high availability, location independence, automation.

<a id="t-deploy"></a>
## 1.3 Deployment models 🔴

![Fig 1.3: Deployment models](assets/01_deployment.png)

*Fig 1.3: Who is allowed in?*

| Point | Public | Private | Community | Hybrid |
|---|---|---|---|---|
| Who uses | anyone | one organisation | a group | mix |
| Cost | pay per use, low start | high | shared | medium |
| Control | low | high | medium | medium to high |
| Security | shared | strongest control | shared rules | sensitive data kept private |

**Trick:** **P-P-C-H** = "**P**lease **P**ack **C**old **H**oney".

<a id="t-cube"></a>
## 1.4 Cloud Cube model 🟠

Proposed by the **Jericho Forum**. It classifies a cloud along four yes/no style dimensions, to help decide which "cube" suits your security needs.

![Fig 1.4: Cloud Cube model](assets/01_cube.png)

*Fig 1.4: Four dimensions, two choices each.*

| Dimension | Choice 1 | Choice 2 |
|---|---|---|
| Location of data | **Internal** (inside your boundary) | **External** |
| Ownership of technology | **Proprietary** | **Open** |
| Security boundary | **Perimeterised** (behind your firewall) | **De-perimeterised** |
| Who operates | **Insourced** | **Outsourced** |

<a id="t-reference"></a>
## 1.5 Cloud reference model 🟠

![Fig 1.5: NIST reference architecture](assets/01_reference.png)

*Fig 1.5: Five actors.*

| Actor | Job |
|---|---|
| **Consumer** | uses the service |
| **Provider** | makes the service available |
| **Auditor** | independently checks security, privacy, performance |
| **Broker** | manages, combines and negotiates services |
| **Carrier** | provides connectivity |

Mnemonic **"CPA-BC"**: Consumer, Provider, Auditor, Broker, Carrier.

The **layered view** of a cloud (also called the service or SPI model) is: hardware → virtualisation → IaaS → PaaS → SaaS → client.

<a id="t-benefits"></a>
## 1.6 A shift in paradigm, benefits and limits 🔴

**Paradigm shift** = a change in the whole way of thinking: from **buying** computers to **renting** computing.

| Old way | Cloud way |
|---|---|
| Capital expense (CapEx) | operating expense (OpEx) |
| Guess peak load, buy for it | scale when needed |
| Weeks to get a server | minutes |
| You maintain it | provider maintains it |

**Benefits:** lower start-up cost, elasticity, speed, access from anywhere, automatic updates, backup and disaster recovery, economy of scale, lets teams focus on their product.

**Limits:** needs internet, security and privacy worry, **vendor lock-in**, less control, possible downtime, running cost can grow, legal and data location issues.

### ✍️ Exam-ready answer (define cloud computing and give characteristics, 5 marks)

Cloud computing delivers computing resources over a network on demand, with payment for use. NIST lists five characteristics: (1) on-demand self-service, (2) broad network access, (3) resource pooling with multi-tenancy, (4) rapid elasticity and (5) measured service. Because of these, a user can start small without buying hardware and grow when demand rises. *Draw Fig 1.2.*

<a id="t-compose"></a>
## 1.7 Composability, building blocks and connecting 🟠

> **Composability:** *the ability to build applications by assembling ready, standard, independent parts.* A composable component should be **modular** (self-contained, reusable) and ideally **stateless** (each request is handled on its own).

| Building block | Meaning | Example |
|---|---|---|
| **Infrastructure** | virtual servers, storage, network | EC2, Azure VMs |
| **Platform** | OS + runtime + tools on top | App Engine, Force.com |
| **Virtual appliance** | ready-made VM image with OS and app configured | a pre-built web server image |
| **Communication protocols** | how parts talk | HTTP, XML, JSON, SOAP, REST, WSDL |
| **Applications** | what the user touches | webmail, CRM |

![Fig 1.6: How clients connect](assets/01_connect.png)

*Fig 1.6: Clients reach the cloud with a browser, apps or remote desktop, secured by HTTPS or VPN.*

**Clients:** **thick** (does much work locally), **thin** (screen and keyboard; work happens on the server), **mobile**.

<a id="t-iaas"></a>
## 1.8 Infrastructure as a Service (IaaS) 🔴

> **Definition:** *IaaS rents virtual machines, storage and networking; the customer installs and manages the operating system and applications.*

![Fig 1.7: Service layers](assets/01_service_models.png)

*Fig 1.7: **The most useful figure of the subject.***

![Fig 1.8: Who manages what](assets/01_responsibility.png)

*Fig 1.8: "You" shrinks as you move right.*

**Terms in the syllabus**

| Term | Meaning |
|---|---|
| **Workload** | the job the system must do (web serving, batch, database); needs a measured amount of CPU, memory, I/O |
| **Partitioning** | cutting one physical server into many **virtual private server instances** |
| **Pod** | a standard group of servers, storage and network sized for a workload; you scale by adding pods |
| **Aggregation** | grouping pods (and their load balancers, networks) into larger units |
| **Silo** | pods grouped so that they are **isolated** from each other; communication inside a silo is easy, across silos it is not |

Examples: Amazon EC2 and S3, Microsoft Azure VMs, Google Compute Engine.

<a id="t-paas"></a>
## 1.9 Platform as a Service (PaaS) 🔴

> **Definition:** *PaaS gives a ready environment (runtime, database, libraries, tools) in which developers build, test and deploy applications without managing servers.*

**Kid version:** IaaS gives you an empty kitchen; PaaS gives you a kitchen with stove, pots and spices; SaaS gives you the cooked meal.

**Tools and environment:** web-based IDE, SDKs, version control, build and deploy pipeline, database, APIs, monitoring.

**Examples:** Google App Engine, Force.com, Azure App Service, Heroku.

**Good:** faster development, automatic scaling. **Bad:** lock-in to the platform's languages and APIs.

<a id="t-saas"></a>
## 1.10 Software as a Service (SaaS), Open SaaS and SOA 🔴

> **Definition:** *SaaS delivers a complete application over the internet, usually by subscription.*

**Characteristics:** browser access, no installation, **multi-tenant** (one software instance serves many customers), central updates, subscription billing, customisable by settings, offers APIs.

**Open SaaS:** SaaS built on **open-source** software and **open standards**, so data and integrations can move more easily.

**SOA and SaaS:** **Service Oriented Architecture** builds software as independent services that talk by standard messages. SaaS applications are often built as SOA services, so other programs can call them.

![Fig 1.9: Open SaaS on SOA](assets/01_soa_saas.png)

*Fig 1.9: One app, many reusable services.*

**Examples of SaaS platforms:** Salesforce CRM, Google Workspace, Microsoft 365, Zoho, Dropbox.

<a id="t-idaas"></a>
## 1.11 IDaaS and CaaS 🟠

> **Identity as a Service (IDaaS):** *cloud service for authentication and access management.* Gives **single sign-on**, multi-factor authentication, user provisioning and directory. Examples: Okta, Microsoft Entra ID.

![Fig 1.10: Single sign-on](assets/01_idaas.png)

*Fig 1.10: Log in once, use many apps.*

> **Compliance as a Service (CaaS):** *cloud service that helps an organisation meet laws and standards.* It does logging, monitoring, reporting, data retention, encryption checks and audit support (PCI DSS, HIPAA, ISO 27001, GDPR, India's DPDP Act).

**Why hard:** data crosses countries, many tenants share hardware, and the customer stays legally responsible.

📝 "CaaS" elsewhere can also mean *Containers* or *Communications* as a Service. This syllabus means **Compliance**.

---

## 15-mark answer skeletons

1. **Explain service models with examples:** define cloud (2) → Fig 1.7 (3) → IaaS, PaaS, SaaS with features and examples (6) → responsibility table (2) → IDaaS/CaaS (2).
2. **NIST model:** definition → 5 characteristics → 3 service → 4 deployment → one diagram each → benefits.

## Likely MCQs

1. NIST lists **5** essential characteristics.
2. Gmail is an example of **SaaS**.
3. Cloud Cube model was given by the **Jericho Forum**.
4. A cloud shared by universities: **community**.
5. Single sign-on is a feature of **IDaaS**.

## Quick quiz

1. Explain elasticity in one line.
2. Who manages the OS in IaaS?
3. Name the four cube dimensions.
4. Give two limits of cloud computing.

<details><summary>Check your answers</summary>

1. Resources grow and shrink with demand.
2. The customer.
3. Internal/external, proprietary/open, perimeterised/de-perimeterised, insourced/outsourced.
4. Internet dependence, vendor lock-in.

</details>

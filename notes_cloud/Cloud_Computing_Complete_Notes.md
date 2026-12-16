# Cloud Computing: Complete Notes (single file)

All the notes of this subject in one document.

## Contents

- [Cloud Computing: Exam Notes (PEC-CS701B, B.Tech CSE, Sem 7)](#readme-start)
- [00 · Exam Plan (no past paper on file)](#u00-start)
- [Unit 1 · Cloud Computing: Definition and Basics](#u01-start)
- [Unit 2 · Use of Platforms: Virtualisation, Load Balancing and PaaS Vendors](#u02-start)
- [Unit 3 · Cloud Infrastructure: Management and Security](#u03-start)
- [Unit 4 · Services and Applications](#u04-start)
- [99 · Last-Minute Revision (1 block per unit)](#u99-start)
- [Practice Paper · Cloud Computing (70 marks, 3 hours)](#uPr-start)

---

<a id="readme-start"></a>

# Cloud Computing: Exam Notes (PEC-CS701B, B.Tech CSE, Sem 7)

**Paper:** 70 marks · Group A 10×1, Group B 3×5, Group C 3×15 (the usual MAKAUT pattern)
**Built from:** the official syllabus. ⚠️ **No past paper was available for this subject**, so importance is judged from lecture hours and from what such papers usually ask. Please do not treat it as a guess of the real paper.

![Fig 0.1: lecture hours](assets/00_unit_marks_vs_hours.png)

## Start here

1. 🗺️ [00 · Exam plan](#u00-start)
2. 📝 [Practice paper with answer pointers](#uPr-start)
3. ⚡ [99 · Last-minute revision](#u99-start)

## Units

| # | Unit | Hours | Tier |
|---|---|---|---|
| 1 | [Cloud basics and service models](#u01-start) | 9 | 🔴 |
| 2 | [Platforms and virtualisation](#u02-start) | 12 | 🔴 |
| 3 | [Cloud infrastructure and security](#u03-start) | 7 | 🔴 |
| 4 | [Services and applications](#u04-start) | 8 | 🟠 |


---

<a id="u00-start"></a>

# 00 · Exam Plan (no past paper on file)

[⬅ README](#readme-start)

We do not have a previous Cloud Computing paper. So this plan uses **lecture hours** (the university sets questions roughly in proportion) and the topics that naturally make 5 and 15 mark questions.

![Fig 0.1: lecture hours](assets/00_unit_marks_vs_hours.png)

| Unit | Hours | Share | Strong long-question candidates |
|---|---|---|---|
| 2 Platforms and virtualisation | 12 | 33 % | virtualisation and hypervisors · load balancing · App Engine / Azure |
| 1 Basics and service models | 9 | 25 % | NIST model · IaaS, PaaS, SaaS · deployment models |
| 4 Services and applications | 8 | 22 % | SOA and protocol stack · ESB · cloud bursting and storage |
| 3 Infrastructure and security | 7 | 19 % | security boundary · data security · lifecycle · identity |

## The 20 % to learn first

1. NIST: 5 characteristics, 3 service models, 4 deployment models.
2. IaaS vs PaaS vs SaaS with the responsibility figure.
3. Virtualisation, its types and Type 1 vs Type 2 hypervisors.
4. Load balancing with ADC.
5. SOA with find-bind-invoke.
6. Security boundary and data security.

## Study plans

| Time | Plan |
|---|---|
| 1 day | The six items above, then the revision sheet |
| 3 days | Day 1: Unit 1 + virtualisation · Day 2: rest of Unit 2 + Unit 3 · Day 3: Unit 4 + practice paper |
| 1 week | One unit a day, two days for Unit 2, then the practice paper and revision |

**Found the real paper?** Add it to the folder; the tiers can then be redone from actual marks.


---

<a id="u01-start"></a>

# Unit 1 · Cloud Computing: Definition and Basics

[⬅ README](#readme-start) · [Next: Unit 2 ➡](#u02-start)

**Syllabus (9 L):** Defining a cloud, NIST and Cloud Cube models, deployment and service models, cloud reference model, characteristics, benefits, composability and building blocks, connecting to the cloud, IaaS, PaaS, SaaS, IDaaS, CaaS.

🔴 **The foundation unit. Definitions, NIST and the service models are the safest marks in the paper.**

| Topic | Tier |
|---|---|
| [1.1 What is cloud computing](#u01-t-define) | 🔴 |
| [1.2 NIST model and characteristics](#u01-t-nist) | 🔴 |
| [1.3 Deployment models](#u01-t-deploy) | 🔴 |
| [1.4 Cloud Cube model](#u01-t-cube) | 🟠 |
| [1.5 Cloud reference model](#u01-t-reference) | 🟠 |
| [1.6 Paradigm shift, benefits, limits](#u01-t-benefits) | 🔴 |
| [1.7 Composability and building blocks](#u01-t-compose) | 🟠 |
| [1.8 IaaS](#u01-t-iaas) | 🔴 |
| [1.9 PaaS](#u01-t-paas) | 🔴 |
| [1.10 SaaS, Open SaaS and SOA](#u01-t-saas) | 🔴 |
| [1.11 IDaaS and CaaS](#u01-t-idaas) | 🟠 |

## Memory map

![Fig 1.1: Unit 1 memory map](assets/01_mindmap.png)

*Fig 1.1: Unit 1 memory map. The magic number is **5-3-4**.*

---

<a id="u01-t-define"></a>
## 1.1 What is cloud computing? 🔴

> **Definition (NIST):** *Cloud computing is a model for enabling convenient, on-demand network access to a shared pool of configurable computing resources (networks, servers, storage, applications and services) that can be rapidly provisioned and released with minimal management effort or provider interaction.*

**Kid version:** you do not dig a well in your house. You open a tap, water comes, and you pay for what you used. Cloud = **computing from a tap**.

"Cloud" is drawn as a cloud because the user does not care what is inside it.

<a id="u01-t-nist"></a>
## 1.2 NIST model 🔴

NIST (National Institute of Standards and Technology, USA), publication SP 800-145, says: **5 characteristics, 3 service models, 4 deployment models.**

![Fig 1.2: Five essential characteristics](assets/01_nist_char.png)

*Fig 1.2: **Draw this** whenever "characteristics of cloud" is asked.*

Other characteristics often listed: multi-tenancy, high availability, location independence, automation.

<a id="u01-t-deploy"></a>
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

<a id="u01-t-cube"></a>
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

<a id="u01-t-reference"></a>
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

<a id="u01-t-benefits"></a>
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

<a id="u01-t-compose"></a>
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

<a id="u01-t-iaas"></a>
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

<a id="u01-t-paas"></a>
## 1.9 Platform as a Service (PaaS) 🔴

> **Definition:** *PaaS gives a ready environment (runtime, database, libraries, tools) in which developers build, test and deploy applications without managing servers.*

**Kid version:** IaaS gives you an empty kitchen; PaaS gives you a kitchen with stove, pots and spices; SaaS gives you the cooked meal.

**Tools and environment:** web-based IDE, SDKs, version control, build and deploy pipeline, database, APIs, monitoring.

**Examples:** Google App Engine, Force.com, Azure App Service, Heroku.

**Good:** faster development, automatic scaling. **Bad:** lock-in to the platform's languages and APIs.

<a id="u01-t-saas"></a>
## 1.10 Software as a Service (SaaS), Open SaaS and SOA 🔴

> **Definition:** *SaaS delivers a complete application over the internet, usually by subscription.*

**Characteristics:** browser access, no installation, **multi-tenant** (one software instance serves many customers), central updates, subscription billing, customisable by settings, offers APIs.

**Open SaaS:** SaaS built on **open-source** software and **open standards**, so data and integrations can move more easily.

**SOA and SaaS:** **Service Oriented Architecture** builds software as independent services that talk by standard messages. SaaS applications are often built as SOA services, so other programs can call them.

![Fig 1.9: Open SaaS on SOA](assets/01_soa_saas.png)

*Fig 1.9: One app, many reusable services.*

**Examples of SaaS platforms:** Salesforce CRM, Google Workspace, Microsoft 365, Zoho, Dropbox.

<a id="u01-t-idaas"></a>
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


---

<a id="u02-start"></a>

# Unit 2 · Use of Platforms: Virtualisation, Load Balancing and PaaS Vendors

[⬅ Unit 1](#u01-start) · [README](#readme-start) · [Next: Unit 3 ➡](#u03-start)

**Syllabus (12 L, the biggest unit):** abstraction and virtualisation, mobility patterns, load balancing, ADC and ADN, hypervisors and VMware vSphere, machine imaging and OVF, porting, PaaS (Salesforce.com vs Force.com), Google applications and App Engine, Windows Azure.

🔴 **A third of the lecture hours. Expect at least one long question from here.**

| Topic | Tier |
|---|---|
| [2.1 Abstraction and virtualisation](#u02-t-virt) | 🔴 |
| [2.2 Mobility patterns](#u02-t-mobility) | 🟠 |
| [2.3 Load balancing, ADC, ADN](#u02-t-lb) | 🔴 |
| [2.4 Hypervisors and vSphere](#u02-t-hyper) | 🔴 |
| [2.5 Machine imaging and OVF](#u02-t-imaging) | 🟠 |
| [2.6 Porting applications](#u02-t-porting) | 🟢 |
| [2.7 PaaS, Salesforce.com vs Force.com](#u02-t-paas) | 🔴 |
| [2.8 Google applications and App Engine](#u02-t-google) | 🔴 |
| [2.9 Windows Azure](#u02-t-azure) | 🔴 |

## Memory map

![Fig 2.1: Unit 2 memory map](assets/02_mindmap.png)

*Fig 2.1: Unit 2 memory map.*

---

<a id="u02-t-virt"></a>
## 2.1 Abstraction and virtualisation 🔴

> **Abstraction:** *hiding the physical details and showing only a simple, logical view.*
> **Virtualisation:** *creating a virtual version of a resource (machine, storage, network) so that one physical resource acts as many, or many act as one.*

**Kid version:** one big house is divided into flats. Each family thinks it has its own home, but there is one building.

![Fig 2.2: Before and after virtualisation](assets/02_virtualisation.png)

*Fig 2.2: **Draw this** for "explain virtualisation".*

The cloud uses virtualisation to **map a logical name to a physical resource** and move that mapping whenever needed.

![Fig 2.3: Types of virtualisation](assets/02_vtypes.png)

*Fig 2.3: The four types named in the syllabus.*

**Also know:** server, network and desktop virtualisation. **Full virtualisation** (guest OS unchanged), **para-virtualisation** (guest OS modified to cooperate), **hardware-assisted** (Intel VT-x, AMD-V).

**Benefits:** better utilisation, isolation, easy backup and migration, less hardware and power.

<a id="u02-t-mobility"></a>
## 2.2 Mobility patterns 🟠

> **Workload mobility:** *moving an application with its data from one environment to another.*

![Fig 2.4: Mobility patterns](assets/02_mobility.png)

*Fig 2.4: Read "2" as "to". P = physical, V = virtual, D = data centre, C = cloud.*

**Live migration** (e.g. VMware vMotion) moves a running VM with almost no downtime.

<a id="u02-t-lb"></a>
## 2.3 Load balancing and virtualisation 🔴

> **Load balancing:** *distributing incoming work across several resources so that none is overloaded, response is fast and failure of one does not stop the service.*

![Fig 2.5: Load balancer](assets/02_load_balancer.png)

*Fig 2.5: The dead server gets no traffic.*

**Network resources that can be balanced:** web/application servers, DNS, firewalls, database connections, storage, network interfaces.

| Algorithm | How it picks |
|---|---|
| Round robin | next in turn |
| Weighted round robin | stronger servers get more |
| Least connections | the least busy one |
| IP hash | same client to same server |
| Fastest response | lowest latency |

**Session persistence (stickiness):** keep one user on the same server.

### Advanced: ADC and ADN

> **Application Delivery Controller (ADC):** *a smart load balancer placed in front of servers that also does SSL offloading, caching, compression, firewalling and health checks.*

> **Application Delivery Network (ADN):** *a group of such services spread over many places to deliver an application fast and reliably to users everywhere.*

![Fig 2.6: ADC and ADN](assets/02_adc_adn.png)

*Fig 2.6: ADN brings content close; ADC protects and balances the farm.*

**Google Cloud as an example:** Google answers a request from a nearby point of presence; its global load balancer chooses a data centre and a front-end server; software then picks the back-end instance. This gives low delay and fault tolerance.

<a id="u02-t-hyper"></a>
## 2.4 Hypervisors and VMware vSphere 🔴

> **Hypervisor (Virtual Machine Monitor):** *software that creates and runs virtual machines and shares hardware among them.*

![Fig 2.7: Type 1 and Type 2](assets/02_hypervisors.png)

*Fig 2.7: Type 1 sits on the metal; Type 2 sits on an OS.*

**Virtual machine technology types:** system VM (runs a whole OS) and process VM (runs one program, e.g. the Java Virtual Machine).

**VMware vSphere:** VMware's data-centre virtualisation platform.
- **ESXi:** the Type 1 hypervisor on each host.
- **vCenter Server:** central management of many hosts.
- **vMotion:** live migration. **DRS:** automatic load balancing. **HA:** restart VMs on another host after failure.
- **VMFS:** shared file system for VM disks.

<a id="u02-t-imaging"></a>
## 2.5 Machine imaging and OVF 🟠

> **Machine image:** *a saved copy of a whole machine (OS, applications, settings) used to start new identical machines.* Example: Amazon Machine Image (AMI).

> **OVF (Open Virtualization Format):** *a DMTF open standard for packaging and distributing virtual machines, so they can move between different hypervisors.* It has an XML **descriptor**, virtual disk files and an optional manifest and certificate. **OVA** is all of these packed into one file.

![Fig 2.8: Imaging and porting with OVF](assets/02_imaging.png)

*Fig 2.8: Build once, deploy anywhere.*

<a id="u02-t-porting"></a>
## 2.6 Porting of applications 🟢

Moving an app to the cloud is hard because each provider has its own APIs.
- **Simple Cloud API:** an open-source effort (started by Zend, with other vendors) giving **one common PHP interface** to file storage, document storage and queue services, so code need not change per provider.
- **AppZero Virtual Application Appliance:** packages a server application with its dependencies, separate from the OS, so it can be moved between machines and clouds without reinstalling.

<a id="u02-t-paas"></a>
## 2.7 PaaS: definition and services; SaaS vs PaaS 🔴

**PaaS services:** development tools, runtime, database, integration, testing, deployment, hosting, scaling, monitoring, team collaboration.

![Fig 2.9: PaaS vs SaaS](assets/02_paas_saas.png)

*Fig 2.9: Salesforce.com is what you **use**; Force.com is what you **build on**.*

**Application development on PaaS:** design data model → code (on Force.com, the **Apex** language; screens with **Visualforce**) → test in a sandbox → deploy → monitor.

**PaaS application frameworks:** give ready structure for common parts (login, forms, database access, scaling), so developers write only the business logic. Types: add-on frameworks for a SaaS product, stand-alone environments, application delivery-only environments, and open platforms.

<a id="u02-t-google"></a>
## 2.8 Google applications portfolio and App Engine 🔴

| Item | What to write |
|---|---|
| **Indexed search** | crawler collects pages → index → ranking → answer |
| **Dark Web** | pages a normal search engine does not index (behind logins, forms, or on private networks). Books also call this the "deep web"; strictly, the dark web is the part that needs tools such as Tor |
| **Aggregation** | collecting content from many sources in one place (Google News) |
| **Disintermediation** | removing the middleman: the user gets content without visiting the original publisher's front page |
| **Productivity apps** | Gmail, Docs, Sheets, Calendar, Drive |
| **AdWords** (now Google Ads) | pay-per-click advertising by keyword |
| **Google Analytics** | measures website visitors and behaviour |
| **Google Translate** | machine translation between languages |

**Google Toolkit / APIs:** Google Web Toolkit (write in Java, compiled to JavaScript); APIs for Maps, search, sign-in (OAuth), Drive, Calendar, YouTube, Translate, payments, charts.

### Google App Engine

> A **PaaS** to run web applications on Google's infrastructure.

![Fig 2.10: App Engine](assets/02_appengine.png)

*Fig 2.10: You write code; Google runs and scales it.*

**Major features:** automatic scaling and load balancing; several languages (Python, Java, Go, PHP and others); sandboxed runtime; NoSQL datastore and caching; task queues and scheduled jobs; versioning and traffic splitting; monitoring and logs; free tier with quotas.

<a id="u02-t-azure"></a>
## 2.9 Windows Azure platform 🔴

**Microsoft's approach:** **software plus services**: the same tools (.NET, Visual Studio) for software on your machines and services in the cloud, so hybrid is easy.

![Fig 2.11: Azure architecture](assets/02_azure.png)

*Fig 2.11: **Draw this stack** for an Azure question.*

| Element | Role |
|---|---|
| **Web role** | front-end web application |
| **Worker role** | background processing |
| **VM role / virtual machines** | your own image |
| **Blob, Table, Queue storage** | files, simple structured data, messages |
| **Fabric controller** | the manager of the data centre |
| **AppFabric** | middleware: service bus, access control, cache |
| **CDN** | copies content to edge servers near users |
| **SQL Azure** | managed relational database (now **Azure SQL Database**) |
| **Windows Live services** | consumer services such as mail, messenger, photos |

📝 **Note:** Windows Azure was renamed **Microsoft Azure** (2014); AppFabric and the Windows Live brand have been retired. Write the syllabus names and mention the change.

---

## 15-mark answer skeletons

1. **Virtualisation:** define → Fig 2.2 → four types → hypervisors (Fig 2.7) → benefits → vSphere.
2. **Load balancing:** define → Fig 2.5 → algorithms → ADC, ADN → Google example.
3. **Compare App Engine and Azure:** both PaaS → features → architecture figures → comparison table.

## Likely MCQs

1. ESXi is a **Type 1** hypervisor.
2. OVF was standardised by **DMTF**.
3. Moving a physical server into a VM: **P2V**.
4. Force.com is **PaaS**; Salesforce CRM is **SaaS**.
5. SSL offloading is done by the **ADC**.

## Quick quiz

1. Difference between abstraction and virtualisation?
2. Name three load-balancing algorithms.
3. What is an OVA file?
4. Name Azure's three storage types.

<details><summary>Check your answers</summary>

1. Abstraction hides detail; virtualisation creates virtual copies using that idea.
2. Round robin, least connections, IP hash.
3. A single-file package of an OVF virtual machine.
4. Blobs, tables, queues.

</details>


---

<a id="u03-start"></a>

# Unit 3 · Cloud Infrastructure: Management and Security

[⬅ Unit 2](#u02-start) · [README](#readme-start) · [Next: Unit 4 ➡](#u04-start)

**Syllabus (7 L):** cloud management and network management system features, monitoring the deployment stack, service lifecycle (six stages), security concerns, security boundary, security mapping, data security, identity management.

🔴 **Security questions are easy to predict: boundary, data protection, identity.**

| Topic | Tier |
|---|---|
| [3.1 Cloud management](#u03-t-manage) | 🟠 |
| [3.2 Monitoring](#u03-t-monitor) | 🟠 |
| [3.3 Lifecycle of cloud services](#u03-t-lifecycle) | 🔴 |
| [3.4 Security concerns and boundary](#u03-t-boundary) | 🔴 |
| [3.5 Security mapping](#u03-t-mapping) | 🟠 |
| [3.6 Data security](#u03-t-data) | 🔴 |
| [3.7 Identity management](#u03-t-identity) | 🔴 |

## Memory map

![Fig 3.1: Unit 3 memory map](assets/03_mindmap.png)

*Fig 3.1: Unit 3 memory map.*

---

<a id="u03-t-manage"></a>
## 3.1 Cloud management 🟠

> **Definition:** *Cloud management is the set of tools and processes used to administer, control, monitor and optimise cloud resources and services.*

A **network management system** does five jobs (**FCAPS**):

![Fig 3.2: FCAPS](assets/03_fcaps.png)

*Fig 3.2: **F**ault, **C**onfiguration, **A**ccounting, **P**erformance, **S**ecurity.*

**Extra in the cloud:** self-service portal, automation and orchestration, elasticity, chargeback, multi-tenancy, policy and SLA management.

| Vendor | Management products |
|---|---|
| Amazon | CloudWatch, CloudFormation, Systems Manager |
| Microsoft | Azure Monitor, System Center |
| IBM | Tivoli family |
| HP | HP cloud / OpenView family |
| VMware | vCenter, vRealize (now Aria) |
| CA, BMC | enterprise management suites |

<a id="u03-t-monitor"></a>
## 3.2 Monitoring the whole deployment stack 🟠

![Fig 3.3: Monitoring stack](assets/03_monitor.png)

*Fig 3.3: Watch every layer, not only the server.*

**What to monitor:** availability, response time, throughput, errors, resource use, cost, security events. **SLA** (Service Level Agreement) is the promise you compare against, e.g. 99.9 % uptime ≈ 8.8 hours of downtime a year.

<a id="u03-t-lifecycle"></a>
## 3.3 Lifecycle management of cloud services (six stages) 🔴

![Fig 3.4: Six stages](assets/03_lifecycle.png)

*Fig 3.4: **Draw this circle**.*

| # | Stage | What happens |
|---|---|---|
| 1 | **Define** the service | create a template: resources, configuration, price |
| 2 | **Client interaction** | client picks from catalogue, agrees the SLA |
| 3 | **Deploy** | provision instances from the template |
| 4 | **Operate and manage** | monitor, back up, patch |
| 5 | **Change and optimise** | scale, update |
| 6 | **Retire** | delete instances, wipe data, stop billing |

Mnemonic **"D-C-D-O-C-R"**: "**D**ear **C**lient, **D**eploy, **O**perate, **C**hange, **R**etire".

<a id="u03-t-boundary"></a>
## 3.4 Security concerns, boundary and service boundary 🔴

**Main concerns:** data breach, account hijacking, insecure APIs, misconfiguration, insider threat, denial of service, multi-tenant leakage, data loss, loss of control, compliance.

> **Security boundary:** *the line that separates what the provider is responsible for from what the customer is responsible for.*

> **Security service boundary:** *how far up the stack the provider's security services reach for a given service model and deployment model.* The **Cloud Security Alliance (CSA)** stack shows IaaS at the bottom, PaaS above it and SaaS on top; the provider's responsibility grows as you move up.

![Fig 3.5: Who secures what](assets/03_boundary.png)

*Fig 3.5: The **shared responsibility model**.*

### ✍️ Exam-ready answer (security boundary, 5 marks)

In the cloud, security is shared. The provider always protects the buildings, hardware and virtualisation. In **IaaS** the customer protects the operating system, applications and data. In **PaaS** the provider also protects the OS and runtime. In **SaaS** the provider protects nearly everything, but the customer still controls accounts, access rights and the data put in. *Draw Fig 3.5.*

<a id="u03-t-mapping"></a>
## 3.5 Overview of security mapping 🟠

> **Security mapping:** *matching the security controls your application needs with those each cloud service model provides, to find the gaps.*

![Fig 3.6: Mapping steps](assets/03_mapping.png)

*Fig 3.6: Need minus provided = your job.*

<a id="u03-t-data"></a>
## 3.6 Security of data 🔴

### Brokered cloud storage access

Cloud storage should not be reachable directly from the public internet with full rights. Put two parts in between:

![Fig 3.7: Proxy and broker](assets/03_broker.png)

*Fig 3.7: The **proxy** faces the client; the **broker** holds the right to reach storage.*

### Storage location and tenancy

- **Location:** laws differ by country, so ask where data and backups are kept.
- **Tenancy:** many customers share the same storage (**multi-tenancy**), so separation must be strong. Sensitive data may need single tenancy or customer-held keys.

![Fig 3.8: Data protection](assets/03_data_security.png)

*Fig 3.8: Six protections.*

**Encryption:** **symmetric** (AES, fast, one key) for data; **asymmetric** (RSA, key pair) to share keys and sign. Encrypt **in transit**, **at rest**, and if possible **in use**.

**Auditing and compliance:** keep logs, check who accessed what, meet standards (ISO 27001, SOC 2, PCI DSS, HIPAA, GDPR, DPDP).

<a id="u03-t-identity"></a>
## 3.7 Identity management 🔴

> **Identity management:** *creating, storing, authenticating, authorising and removing digital identities.*

**AAA:** **A**uthentication (who are you?), **A**uthorisation (what may you do?), **A**ccounting (what did you do?).

| Protocol / standard | Use |
|---|---|
| **SAML** | XML assertions for single sign-on between organisations |
| **OAuth 2.0** | lets an app act for you without your password (authorisation) |
| **OpenID Connect** | login layer on OAuth |
| **LDAP** | directory lookup |
| **XACML** | XML language for access-control policies |
| **SPML** | XML for provisioning users |

**Good practice:** multi-factor authentication, least privilege, role-based access, remove accounts when people leave.

---

## Likely MCQs

1. FCAPS "A" stands for **Accounting**.
2. The customer manages the guest OS in **IaaS**.
3. OAuth is mainly for **authorisation**.
4. SLA means **Service Level Agreement**.
5. Keeping many customers on shared resources: **multi-tenancy**.

## Quick quiz

1. List the six lifecycle stages.
2. What is brokered access?
3. Difference between authentication and authorisation?
4. Which data states should be encrypted?

<details><summary>Check your answers</summary>

1. Define, client agreement, deploy, operate, change, retire.
2. Clients reach storage only through a proxy and broker.
3. Who you are vs what you may do.
4. In transit, at rest (and in use where possible).

</details>


---

<a id="u04-start"></a>

# Unit 4 · Services and Applications

[⬅ Unit 3](#u03-start) · [README](#readme-start)

**Syllabus (8 L):** SOA (messages, protocol stack), event-driven SOA, Enterprise Service Bus, service catalogues, cloud applications and transactions, attributes, abstraction and cloud bursting, cloud APIs, cloud storage (manned, unmanned), webmail, syndication.

🔴 **SOA is the heart of this unit.**

| Topic | Tier |
|---|---|
| [4.1 Service Oriented Architecture](#u04-t-soa) | 🔴 |
| [4.2 Protocol stack](#u04-t-stack) | 🔴 |
| [4.3 Event-driven SOA, ESB, service catalogue](#u04-t-esb) | 🔴 |
| [4.4 Applications in the cloud](#u04-t-apps) | 🟠 |
| [4.5 Abstraction, cloud bursting, APIs](#u04-t-burst) | 🔴 |
| [4.6 Cloud storage](#u04-t-storage) | 🟠 |
| [4.7 Webmail](#u04-t-mail) | 🟢 |
| [4.8 Syndication](#u04-t-syndication) | 🟠 |

## Memory map

![Fig 4.1: Unit 4 memory map](assets/04_mindmap.png)

*Fig 4.1: Unit 4 memory map.*

---

<a id="u04-t-soa"></a>
## 4.1 Service Oriented Architecture 🔴

> **Definition:** *SOA is a design style in which an application is built from independent, reusable services that are loosely coupled and communicate through standard messages.*

**Kid version:** a food court. Each stall does one thing well and takes orders in the same simple way. You combine them into your meal.

![Fig 4.2: SOA triangle](assets/04_soa_triangle.png)

*Fig 4.2: Publish, find, bind. **Draw this.***

**Principles:** loose coupling, reusability, standard contract, abstraction, autonomy, statelessness, discoverability, composability.

**Message-based transactions:** services exchange self-describing messages (header + body). Patterns: **request-reply** (synchronous), **one-way**, **publish-subscribe** (asynchronous).

<a id="u04-t-stack"></a>
## 4.2 Protocol stack of an SOA architecture 🔴

![Fig 4.3: SOA protocol stack](assets/04_protocol_stack.png)

*Fig 4.3: Bottom moves bytes; top runs the business.*

| | SOAP | REST |
|---|---|---|
| What | protocol | architectural style |
| Format | XML | often JSON |
| Contract | WSDL | often OpenAPI |
| Weight | heavy, strong security standards | light, fast |

<a id="u04-t-esb"></a>
## 4.3 Event-driven SOA, ESB and service catalogues 🔴

> **Event-driven SOA:** *services react to events that are published, instead of being called directly.*

![Fig 4.4: Event flow](assets/04_eda.png)

*Fig 4.4: One event, many reactions.*

> **Enterprise Service Bus (ESB):** *middleware that connects services: it routes messages, converts formats and protocols, and applies security and logging.*

![Fig 4.5: ESB](assets/04_esb.png)

*Fig 4.5: Without an ESB every app needs a wire to every other app (n(n−1)/2 links).*

> **Service catalogue:** *a list of the services offered, with description, interface, owner, price and SLA.* Users pick from it (self-service); a **registry** is its technical, machine-readable form.

<a id="u04-t-apps"></a>
## 4.4 Applications in the cloud 🟠

**Cloud transactions:** a transaction is a group of steps that must succeed or fail together.

![Fig 4.6: ACID](assets/04_transaction.png)

*Fig 4.6: The ACID rules.*

In distributed clouds, **CAP theorem** says that during a network partition a system must choose between **consistency** and **availability**, so many services accept **eventual consistency** (**BASE**).

**Functionality mapping:** deciding which parts of an application run where (client, cloud, on-premises) and which cloud service handles each function.

**Application attributes** (what the app needs): compute, memory, storage, latency, security, compliance, availability.

**Cloud service attributes** (what the service gives): price, scalability, availability SLA, location, security features, APIs, support.

Choose a service whose attributes match the application's attributes.

<a id="u04-t-burst"></a>
## 4.5 System abstraction, cloud bursting and cloud APIs 🔴

**System abstraction:** the application sees logical resources (a queue, a bucket, an instance) and not the machines.

> **Cloud bursting:** *a hybrid-cloud method where an application normally runs in a private cloud and "bursts" into a public cloud when demand goes beyond capacity.*

![Fig 4.7: Cloud bursting](assets/04_bursting.png)

*Fig 4.7: Pay for extra capacity only during the peak.*

**Needs:** compatible platforms, fast network, load balancer that knows both sides, data rules.

> **Cloud API:** *the programming interface through which applications use and control cloud services.* Kinds: **infrastructure** APIs (create a VM), **service** APIs (database, queue), **application** APIs (CRM data). Mostly REST over HTTPS with keys or OAuth tokens.

<a id="u04-t-storage"></a>
## 4.6 Cloud-based storage 🟠

> **Definition:** *storage provided over the network, where data is kept on the provider's servers and accessed on demand.*

![Fig 4.8: Manned and unmanned](assets/04_storage.png)

*Fig 4.8: Do-it-yourself vs ready-to-use.*

**Also by type:** **object** (files with metadata, e.g. S3), **block** (virtual disks), **file** (shared folders). **Good:** anywhere access, backup, pay per GB. **Bad:** needs internet, privacy, egress cost.

<a id="u04-t-mail"></a>
## 4.7 Webmail services 🟢

> Webmail = email used through a browser, stored on the provider's servers. A classic **SaaS**.

| Service | Point to remember |
|---|---|
| **Gmail** | large storage, labels, conversation view, spam filtering, search |
| **Mail2Web** | early service to read any POP/IMAP mailbox from a browser |
| **Windows Live Hotmail** | one of the first webmails; now **Outlook.com** |
| **Yahoo Mail** | long-running free webmail with folders and filters |

**Protocols:** SMTP sends; POP3 downloads; IMAP keeps mail on the server and syncs.

<a id="u04-t-syndication"></a>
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


---

<a id="u99-start"></a>

# 99 · Last-Minute Revision (1 block per unit)

[⬅ README](#readme-start)

## Unit 1 · Basics 🔴
- **Cloud:** on-demand network access to a shared pool, rapidly provisioned, pay per use.
- **NIST 5-3-4:** self-service, broad access, pooling, elasticity, measured · IaaS, PaaS, SaaS · public, private, community, hybrid.
- **Cube:** internal/external, proprietary/open, perimeterised or not, in/outsourced.
- **Actors:** consumer, provider, auditor, broker, carrier.
- **IaaS terms:** workload, partition, pod, aggregation, silo.
- **IDaaS** = sign-in service; **CaaS** = compliance service.

## Unit 2 · Platforms 🔴
- **Virtualisation:** access, application, CPU, storage. **Hypervisor:** Type 1 (ESXi, Xen, Hyper-V), Type 2 (VirtualBox).
- **Mobility:** P2V, V2V, V2P, P2P, D2C, C2C, C2D, D2D.
- **Load balancing:** round robin, weighted, least connections, IP hash. ADC and ADN.
- **vSphere:** ESXi, vCenter, vMotion, DRS, HA. **OVF/OVA** = portable VM.
- **Simple Cloud API, AppZero** = porting.
- **App Engine** = Google PaaS. **Azure:** web/worker roles, blob/table/queue, fabric controller, AppFabric, SQL Azure, CDN.

## Unit 3 · Infrastructure 🔴
- **FCAPS**. **Lifecycle:** define, agree, deploy, operate, change, retire.
- **Shared responsibility:** provider share grows IaaS → SaaS.
- **Data:** proxy + broker, tenancy, location, encrypt in transit and at rest, audit.
- **Identity:** SAML, OAuth (authorisation), OpenID Connect (login), MFA.

## Unit 4 · Services 🟠
- **SOA:** publish (WSDL), find (UDDI), bind (SOAP/REST).
- **ESB** routes and transforms; **event-driven** = publish/subscribe.
- **ACID**; CAP; **cloud bursting**; manned vs unmanned storage; **RSS/Atom**.

## Rapid one-markers

| Question | Answer |
|---|---|
| NIST publication for definition | SP 800-145 |
| Force.com language | Apex |
| Google ad service | AdWords (Google Ads) |
| VMware live migration | vMotion |
| Gmail is which model | SaaS |
| Open format for VMs | OVF |


---

<a id="uPr-start"></a>

# Practice Paper · Cloud Computing (70 marks, 3 hours)

[⬅ README](#readme-start)

⚠️ **Note:** this is a **practice paper made for these notes**. It is **not** a past MAKAUT paper.

## Group A (1 × 10, answer any ten)

| # | Question | Answer |
|---|---|---|
| 1 | Who published the standard definition of cloud computing? | NIST |
| 2 | Name the service model of Gmail. | SaaS |
| 3 | What is elasticity? | Ability to scale up and down quickly |
| 4 | A cloud used by one organisation is called? | Private cloud |
| 5 | Give one Type 1 hypervisor. | VMware ESXi |
| 6 | Full form of OVF. | Open Virtualization Format |
| 7 | What is P2V? | Physical to virtual migration |
| 8 | Full form of SLA. | Service Level Agreement |
| 9 | Language used to describe a web service. | WSDL |
| 10 | Full form of ESB. | Enterprise Service Bus |
| 11 | Google's PaaS is called? | Google App Engine |
| 12 | What is cloud bursting? | Overflow from private to public cloud at peak load |

## Group B (5 × 3, answer any three)

| # | Question | Where the answer is |
|---|---|---|
| 2 | Explain the five essential characteristics of cloud computing. | [Unit 1](#u01-t-nist) |
| 3 | Compare Type 1 and Type 2 hypervisors. | [Unit 2](#u02-t-hyper) |
| 4 | Explain the six stages of cloud service lifecycle. | [Unit 3](#u03-t-lifecycle) |
| 5 | What is an Enterprise Service Bus? Why is it needed? | [Unit 4](#u04-t-esb) |
| 6 | Write short notes on IDaaS and CaaS. | [Unit 1](#u01-t-idaas) |

## Group C (15 × 3, answer any three)

**7.** (a) Explain IaaS, PaaS and SaaS with examples. [10] (b) Who manages what in each? [5]
*Pointers:* [service layers](#u01-t-iaas): Fig 1.7 and 1.8, two features and two examples each.

**8.** (a) What is virtualisation? Explain its types. [8] (b) Explain load balancing and the role of an ADC. [7]
*Pointers:* [2.1](#u02-t-virt), [2.3](#u02-t-lb). Draw before/after and load balancer figures.

**9.** (a) Explain the Windows Azure architecture. [8] (b) List the major features of Google App Engine. [7]
*Pointers:* [2.9](#u02-t-azure), [2.8](#u02-t-google).

**10.** (a) Explain cloud security boundary. [7] (b) How is data secured in cloud storage? [8]
*Pointers:* [3.4](#u03-t-boundary), [3.6](#u03-t-data): shared responsibility, broker-proxy, encryption, audit.

**11.** (a) What is SOA? Draw and explain its protocol stack. [10] (b) Distinguish SOAP and REST. [5]
*Pointers:* [4.1](#u04-t-soa), [4.2](#u04-t-stack).

## How to mark yourself

For a 15-mark answer give yourself: definition 2, diagram 3, points with explanation 8, example and conclusion 2.

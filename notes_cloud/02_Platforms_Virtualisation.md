# Unit 2 · Use of Platforms: Virtualisation, Load Balancing and PaaS Vendors

[⬅ Unit 1](01_Cloud_Basics.md) · [README](README.md) · [Next: Unit 3 ➡](03_Cloud_Infrastructure.md)

**Syllabus (12 L, the biggest unit):** abstraction and virtualisation, mobility patterns, load balancing, ADC and ADN, hypervisors and VMware vSphere, machine imaging and OVF, porting, PaaS (Salesforce.com vs Force.com), Google applications and App Engine, Windows Azure.

🔴 **A third of the lecture hours. Expect at least one long question from here.**

| Topic | Tier |
|---|---|
| [2.1 Abstraction and virtualisation](#t-virt) | 🔴 |
| [2.2 Mobility patterns](#t-mobility) | 🟠 |
| [2.3 Load balancing, ADC, ADN](#t-lb) | 🔴 |
| [2.4 Hypervisors and vSphere](#t-hyper) | 🔴 |
| [2.5 Machine imaging and OVF](#t-imaging) | 🟠 |
| [2.6 Porting applications](#t-porting) | 🟢 |
| [2.7 PaaS, Salesforce.com vs Force.com](#t-paas) | 🔴 |
| [2.8 Google applications and App Engine](#t-google) | 🔴 |
| [2.9 Windows Azure](#t-azure) | 🔴 |

## Memory map

![Fig 2.1: Unit 2 memory map](assets/02_mindmap.png)

*Fig 2.1: Unit 2 memory map.*

---

<a id="t-virt"></a>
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

<a id="t-mobility"></a>
## 2.2 Mobility patterns 🟠

> **Workload mobility:** *moving an application with its data from one environment to another.*

![Fig 2.4: Mobility patterns](assets/02_mobility.png)

*Fig 2.4: Read "2" as "to". P = physical, V = virtual, D = data centre, C = cloud.*

**Live migration** (e.g. VMware vMotion) moves a running VM with almost no downtime.

<a id="t-lb"></a>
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

<a id="t-hyper"></a>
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

<a id="t-imaging"></a>
## 2.5 Machine imaging and OVF 🟠

> **Machine image:** *a saved copy of a whole machine (OS, applications, settings) used to start new identical machines.* Example: Amazon Machine Image (AMI).

> **OVF (Open Virtualization Format):** *a DMTF open standard for packaging and distributing virtual machines, so they can move between different hypervisors.* It has an XML **descriptor**, virtual disk files and an optional manifest and certificate. **OVA** is all of these packed into one file.

![Fig 2.8: Imaging and porting with OVF](assets/02_imaging.png)

*Fig 2.8: Build once, deploy anywhere.*

<a id="t-porting"></a>
## 2.6 Porting of applications 🟢

Moving an app to the cloud is hard because each provider has its own APIs.
- **Simple Cloud API:** an open-source effort (started by Zend, with other vendors) giving **one common PHP interface** to file storage, document storage and queue services, so code need not change per provider.
- **AppZero Virtual Application Appliance:** packages a server application with its dependencies, separate from the OS, so it can be moved between machines and clouds without reinstalling.

<a id="t-paas"></a>
## 2.7 PaaS: definition and services; SaaS vs PaaS 🔴

**PaaS services:** development tools, runtime, database, integration, testing, deployment, hosting, scaling, monitoring, team collaboration.

![Fig 2.9: PaaS vs SaaS](assets/02_paas_saas.png)

*Fig 2.9: Salesforce.com is what you **use**; Force.com is what you **build on**.*

**Application development on PaaS:** design data model → code (on Force.com, the **Apex** language; screens with **Visualforce**) → test in a sandbox → deploy → monitor.

**PaaS application frameworks:** give ready structure for common parts (login, forms, database access, scaling), so developers write only the business logic. Types: add-on frameworks for a SaaS product, stand-alone environments, application delivery-only environments, and open platforms.

<a id="t-google"></a>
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

<a id="t-azure"></a>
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

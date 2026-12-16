# Unit 3 · Cloud Infrastructure: Management and Security

[⬅ Unit 2](02_Platforms_Virtualisation.md) · [README](README.md) · [Next: Unit 4 ➡](04_Services_Applications.md)

**Syllabus (7 L):** cloud management and network management system features, monitoring the deployment stack, service lifecycle (six stages), security concerns, security boundary, security mapping, data security, identity management.

🔴 **Security questions are easy to predict: boundary, data protection, identity.**

| Topic | Tier |
|---|---|
| [3.1 Cloud management](#t-manage) | 🟠 |
| [3.2 Monitoring](#t-monitor) | 🟠 |
| [3.3 Lifecycle of cloud services](#t-lifecycle) | 🔴 |
| [3.4 Security concerns and boundary](#t-boundary) | 🔴 |
| [3.5 Security mapping](#t-mapping) | 🟠 |
| [3.6 Data security](#t-data) | 🔴 |
| [3.7 Identity management](#t-identity) | 🔴 |

## Memory map

![Fig 3.1: Unit 3 memory map](assets/03_mindmap.png)

*Fig 3.1: Unit 3 memory map.*

---

<a id="t-manage"></a>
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

<a id="t-monitor"></a>
## 3.2 Monitoring the whole deployment stack 🟠

![Fig 3.3: Monitoring stack](assets/03_monitor.png)

*Fig 3.3: Watch every layer, not only the server.*

**What to monitor:** availability, response time, throughput, errors, resource use, cost, security events. **SLA** (Service Level Agreement) is the promise you compare against, e.g. 99.9 % uptime ≈ 8.8 hours of downtime a year.

<a id="t-lifecycle"></a>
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

<a id="t-boundary"></a>
## 3.4 Security concerns, boundary and service boundary 🔴

**Main concerns:** data breach, account hijacking, insecure APIs, misconfiguration, insider threat, denial of service, multi-tenant leakage, data loss, loss of control, compliance.

> **Security boundary:** *the line that separates what the provider is responsible for from what the customer is responsible for.*

> **Security service boundary:** *how far up the stack the provider's security services reach for a given service model and deployment model.* The **Cloud Security Alliance (CSA)** stack shows IaaS at the bottom, PaaS above it and SaaS on top; the provider's responsibility grows as you move up.

![Fig 3.5: Who secures what](assets/03_boundary.png)

*Fig 3.5: The **shared responsibility model**.*

### ✍️ Exam-ready answer (security boundary, 5 marks)

In the cloud, security is shared. The provider always protects the buildings, hardware and virtualisation. In **IaaS** the customer protects the operating system, applications and data. In **PaaS** the provider also protects the OS and runtime. In **SaaS** the provider protects nearly everything, but the customer still controls accounts, access rights and the data put in. *Draw Fig 3.5.*

<a id="t-mapping"></a>
## 3.5 Overview of security mapping 🟠

> **Security mapping:** *matching the security controls your application needs with those each cloud service model provides, to find the gaps.*

![Fig 3.6: Mapping steps](assets/03_mapping.png)

*Fig 3.6: Need minus provided = your job.*

<a id="t-data"></a>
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

<a id="t-identity"></a>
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

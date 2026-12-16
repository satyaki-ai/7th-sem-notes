import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "tools"))
from figkit import *

setup(__file__)

share_chart("00_unit_marks_vs_hours", "Lecture hours by unit",
            ["1 Basics and\nservice models", "2 Platforms and\nvirtualisation", "3 Cloud\ninfrastructure", "4 Services and\napplications"],
            [("share of lecture hours (label = hours)", [9, 12, 7, 8], "blue")])

# ---- Unit 1
mindmap("01_mindmap", "Cloud\nbasics", [
    ("Define", ["On-demand", "Over the network", "Pay per use"]),
    ("NIST 5-3-4", ["5 characteristics", "3 service models", "4 deployment models"]),
    ("Cube model", ["Internal / external", "Proprietary / open", "Perimeterised or not", "Insourced / outsourced"]),
    ("Services", ["IaaS, PaaS, SaaS", "IDaaS, CaaS"]),
    ("IaaS terms", ["Workload", "Partition", "Pod, silo"]),
    ("Benefits", ["No capital cost", "Elastic", "Anywhere"])])
cards("01_nist_char", "NIST: 5 essential characteristics", [
    ("On-demand self-service", "Get resources yourself, no phone call."),
    ("Broad network access", "Use from phone, laptop, anywhere on the network."),
    ("Resource pooling", "Shared pool serves many tenants."),
    ("Rapid elasticity", "Grow and shrink quickly."),
    ("Measured service", "Usage is metered and billed.")], ncol=5, ch=19, fs=9.6,
    note="Mnemonic: O-B-R-R-M = Our Big Red Rubber Mat")
stack("01_service_models", "Service models: who manages what", [
    ("SaaS", "Ready application: Gmail, Salesforce CRM. You only use it."),
    ("PaaS", "Runtime, database, tools: App Engine. You bring code and data."),
    ("IaaS", "Virtual machines, storage, network: EC2. You manage OS upward."),
    ("Physical", "Data centre, servers, cables, cooling: always the provider.")], lh=8,
    note="Higher layer = less to manage, less control.")
compare("01_responsibility", "You manage (You) or provider manages (P)", [
    ("On-premises", ["You", "You", "You", "You", "You", "You"]),
    ("IaaS", ["You", "You", "You", "You", "P", "P"]),
    ("PaaS", ["You", "You", "P", "P", "P", "P"]),
    ("SaaS", ["P (you: settings)", "P (you: your content)", "P", "P", "P", "P"])],
    labels=["Application", "Data", "Runtime", "Operating system", "Virtualisation", "Servers, network"], rh=5.4)
cards("01_deployment", "Deployment models", [
    ("Public", "Open to anyone, owned by a provider.", "AWS, Azure, Google Cloud"),
    ("Private", "For one organisation only.", "Bank's own cloud"),
    ("Community", "Shared by groups with common needs.", "Government or universities"),
    ("Hybrid", "Two or more joined, so work can move.", "Private + burst to public")], ncol=4, ch=19)
tree("01_cube", "Cloud Cube model (Jericho Forum): 4 questions", "Where does your cloud sit?", [
    ("Where is data?", ["Internal", "External"]), ("Who owns tech?", ["Proprietary", "Open"]),
    ("Security boundary", ["Perimeterised", "De-perimeterised"]), ("Who runs it?", ["Insourced", "Outsourced"])],
    note="Memory: Internal/External, Proprietary/Open, Perimeter/No perimeter, In/Out sourced")
blocks("01_reference", "NIST cloud reference architecture: 5 actors", 48, {
    "c": (3, 18, 20, 12, "Cloud Consumer\nuses services", "blue"),
    "p": (33, 14, 34, 20, "Cloud Provider\nservice orchestration\n(service, resource, physical layers)\nmanagement, security, privacy", "orange"),
    "b": (77, 18, 20, 12, "Cloud Broker\nintermediates,\naggregates", "aqua"),
    "a": (38, 37, 24, 7, "Cloud Auditor: checks", "violet"),
    "k": (38, 3, 24, 7, "Cloud Carrier: network", "yellow")},
    [("c", "p", None, {"both": True}), ("p", "b", None, {"both": True}), ("a", "p"), ("k", "p", None, {"both": True})])
blocks("01_connect", "How clients connect to the cloud", 40, {
    "a": (2, 26, 18, 8, "Thick client\n(PC)", "blue"), "b": (2, 15, 18, 8, "Thin client", "blue"),
    "c": (2, 4, 18, 8, "Mobile", "blue"), "n": (36, 15, 26, 8, "Internet\nHTTPS, VPN, SSH, RDP, APIs", "grey"),
    "d": (78, 15, 20, 8, "Cloud services", "green")},
    [("a", "n"), ("b", "n"), ("c", "n"), ("n", "d", None, {"both": True})])
blocks("01_soa_saas", "Open SaaS built on SOA", 36, {
    "u": (2, 12, 18, 9, "Browser /\nmobile app", "blue"), "s": (30, 12, 18, 9, "SaaS app\n(multi-tenant)", "orange"),
    "a": (60, 23, 30, 7, "Service: login (open API)", "aqua"), "b": (60, 13, 30, 7, "Service: payments", "aqua"),
    "c": (60, 3, 30, 7, "Service: reports", "aqua")}, [("u", "s"), ("s", "a"), ("s", "b"), ("s", "c")])
flow("01_idaas", "IDaaS: single sign-on", ["User opens an app", "App sends user to identity provider",
     "User proves identity (password + OTP)", "Provider issues a signed token", "App checks token and lets user in"],
     ncol=5, bh=13, fs=10, note="Standards: SAML, OAuth 2.0 (authorisation), OpenID Connect (login)")

# ---- Unit 2
mindmap("02_mindmap", "Platforms and\nvirtualisation", [
    ("Virtualisation", ["Access, application", "CPU, storage", "Hypervisor 1 and 2"]),
    ("Mobility", ["P2V, V2V, V2P", "D2C, C2C, C2D"]),
    ("Load balancing", ["Algorithms", "ADC and ADN"]),
    ("Images", ["Machine image", "OVF / OVA"]),
    ("Porting", ["Simple Cloud API", "AppZero"]),
    ("PaaS vendors", ["Force.com", "Google App Engine", "Windows Azure"])])
blocks("02_virtualisation", "Without and with virtualisation", 50, {
    "a1": (4, 26, 34, 8, "One application", "blue"), "a2": (4, 16, 34, 8, "One operating system", "orange"),
    "a3": (4, 6, 34, 8, "Hardware (mostly idle)", "grey"),
    "v1": (52, 28, 13, 9, "VM 1\nApp + OS", "blue"), "v2": (67, 28, 13, 9, "VM 2\nApp + OS", "aqua"),
    "v3": (82, 28, 13, 9, "VM 3\nApp + OS", "violet"), "h": (52, 16, 43, 8, "Hypervisor", "orange"),
    "w": (52, 6, 43, 8, "Hardware (well used)", "grey")}, [("h", "w")],
    groups=[(1, 3, 40, 40, "Before", "grey"), (50, 3, 47, 40, "After", "green")])
compare("02_hypervisors", "Type 1 vs Type 2 hypervisor", [
    ("Type 1 (bare metal)", ["Runs directly on hardware", "Faster, more secure", "Used in data centres", "ESXi, Hyper-V, Xen"]),
    ("Type 2 (hosted)", ["Runs on a host OS", "Extra layer, slower", "Used on desktops", "VirtualBox, VMware Workstation"])],
    labels=["Position", "Speed", "Use", "Examples"])
cards("02_vtypes", "Types of virtualisation in the syllabus", [
    ("Access", "Use a remote desktop or app from any device; the work runs on a server.", "Citrix, RDP"),
    ("Application", "App runs isolated from the local OS, without normal install.", "App-V"),
    ("CPU", "One physical CPU appears as many virtual CPUs.", "vCPU on EC2"),
    ("Storage", "Many disks appear as one pool.", "SAN, NAS pool")], ncol=4, ch=22)
cards("02_mobility", "Mobility patterns (P physical, V virtual, D data centre, C cloud)", [
    ("P2V", "Physical to virtual"), ("V2V", "Virtual to virtual"), ("V2P", "Virtual to physical"), ("P2P", "Physical to physical"),
    ("D2C", "Data centre to cloud"), ("C2C", "Cloud to cloud"), ("C2D", "Cloud back to data centre"), ("D2D", "Data centre to data centre")],
    ncol=4, ch=10)
blocks("02_load_balancer", "Load balancing", 40, {
    "u": (2, 15, 18, 9, "Many users", "blue"), "l": (34, 15, 22, 9, "Load balancer\n(health checks)", "orange"),
    "a": (74, 28, 22, 7, "Server 1", "green"), "b": (74, 16, 22, 7, "Server 2", "green"), "c": (74, 4, 22, 7, "Server 3 (down)", "red")},
    [("u", "l"), ("l", "a"), ("l", "b"), ("l", "c", None, {"ls": "--", "color": "#ec4647"})])
blocks("02_adc_adn", "Application Delivery Controller and Network", 36, {
    "u": (2, 12, 16, 10, "User", "blue"), "e": (26, 12, 20, 10, "ADN edge node\nnear user", "aqua"),
    "a": (54, 12, 22, 10, "ADC: balance, SSL,\ncache, compress,\nfirewall", "orange"), "s": (84, 12, 14, 10, "Server\nfarm", "green")},
    [("u", "e"), ("e", "a"), ("a", "s")])
flow("02_imaging", "Machine imaging and OVF", ["Install OS and apps on one VM", "Clean it and snapshot into an image",
     "Package as OVF (descriptor XML + disks); OVA = single file", "Import on another platform", "Launch many identical VMs"],
     ncol=5, bh=14, fs=10)
compare("02_paas_saas", "PaaS vs SaaS", [
    ("SaaS (Salesforce.com)", ["Finished application", "End users", "Configure only", "Gmail, Salesforce CRM"]),
    ("PaaS (Force.com)", ["Platform to build apps", "Developers", "Write code and data model", "Force.com, App Engine"])],
    labels=["What you get", "For whom", "You do", "Example"])
blocks("02_appengine", "Google App Engine request path", 40, {
    "u": (2, 15, 14, 9, "User", "blue"), "f": (22, 15, 18, 9, "Front end /\nload balancer", "grey"),
    "i": (48, 15, 22, 9, "App instances\nauto scaled\n(sandbox)", "orange"),
    "d": (78, 28, 20, 7, "Datastore", "green"), "m": (78, 16, 20, 7, "Memcache", "aqua"), "t": (78, 4, 20, 7, "Task queues", "violet")},
    [("u", "f"), ("f", "i"), ("i", "d"), ("i", "m"), ("i", "t")])
stack("02_azure", "Windows Azure platform (syllabus-era layout)", [
    ("Applications", "Your web and worker apps; Windows Live services"),
    ("AppFabric", "Service bus, access control, caching"),
    ("SQL Azure", "Relational database as a service"),
    ("Azure compute", "Web role, worker role, VM role"),
    ("Azure storage", "Blobs, tables, queues; CDN delivers blobs from edges"),
    ("Fabric controller", "Manages machines, deployment and failures")], lh=6.5)

# ---- Unit 3
mindmap("03_mindmap", "Cloud\ninfrastructure", [
    ("Management", ["FCAPS", "Vendor tools"]), ("Monitoring", ["Whole stack", "Metrics, alerts"]),
    ("Lifecycle", ["6 stages", "Define to retire"]), ("Security", ["Boundary", "Shared model", "CSA mapping"]),
    ("Data", ["Brokered access", "Tenancy, location", "Encrypt, audit"]), ("Identity", ["SAML, OAuth", "OpenID, XACML"])])
cards("03_fcaps", "FCAPS: what a network management system does", [
    ("Fault", "Find, log and fix failures."), ("Configuration", "Set up and record settings."),
    ("Accounting", "Measure use and bill."), ("Performance", "Watch speed and capacity."),
    ("Security", "Control who can do what.")], ncol=5, ch=17)
stack("03_monitor", "Monitoring the whole deployment stack", [
    ("User experience", "page load time, synthetic tests"), ("Application", "errors, request rate, traces"),
    ("Platform", "database, queues, runtime"), ("Virtual", "VM CPU, memory, disk"),
    ("Network", "latency, throughput, packet loss"), ("Physical", "hardware health, power (provider side)")], lh=6,
    note="Tools: Amazon CloudWatch, Azure Monitor, Nagios, Zabbix, Prometheus")
cycle("03_lifecycle", "Lifecycle of a cloud service (6 stages)", ["Define the service (template)", "Client chooses and agrees SLA",
      "Deploy instances", "Operate and manage", "Change / optimise", "Retire and clean up"], center="Service\nlifecycle")
compare("03_boundary", "Security boundary: who secures what", [
    ("IaaS", ["You", "You", "You", "Provider"]), ("PaaS", ["You", "Shared", "Provider", "Provider"]),
    ("SaaS", ["Shared", "Provider", "Provider", "Provider"])],
    labels=["Data and users", "Application", "OS, runtime", "Hardware"], rh=6,
    note="The security service boundary moves up as you go from IaaS to SaaS. Data and identity stay your concern.")
flow("03_mapping", "Security mapping (Cloud Security Alliance idea)", ["Choose service and deployment model",
     "List controls you need (compliance)", "List controls the provider gives", "Find the gaps", "Close gaps yourself or by contract"],
     ncol=5, bh=13, fs=10)
blocks("03_broker", "Brokered cloud storage access", 34, {
    "c": (2, 12, 18, 10, "Client", "blue"), "p": (32, 12, 24, 10, "Proxy\n(only public face,\nno direct storage rights)", "orange"),
    "b": (68, 12, 20, 10, "Broker\n(holds storage\naccess)", "aqua"), "s": (92, 12, 7, 10, "Store", "green")},
    [("c", "p", None, {"both": True}), ("p", "b", None, {"both": True}), ("b", "s", None, {"both": True})],
    note="An attacker who breaks the proxy still cannot reach the data directly.")
cards("03_data_security", "Protecting data in the cloud", [
    ("Encryption in transit", "TLS / HTTPS while moving."), ("Encryption at rest", "Disks and objects stored scrambled."),
    ("Key management", "Keep keys separate from data."), ("Location", "Know the country where data sits."),
    ("Tenancy", "Your data must be isolated from other tenants."), ("Audit and compliance", "Logs, certificates, law (DPDP, GDPR).")], ch=13)

# ---- Unit 4
mindmap("04_mindmap", "Services and\napplications", [
    ("SOA", ["Loose coupling", "Messages", "WSDL, SOAP, UDDI"]), ("Event driven", ["ESB", "Service catalogue"]),
    ("Cloud apps", ["Transactions", "Functionality map", "Cloud bursting"]), ("APIs", ["REST, SOAP", "Cloud APIs"]),
    ("Storage", ["Manned", "Unmanned"]), ("Services", ["Webmail", "Syndication: RSS, Atom"])])
blocks("04_soa_triangle", "SOA: find, bind, invoke", 44, {
    "r": (38, 29, 24, 8, "Service Registry\n(UDDI / catalogue)", "violet"),
    "p": (4, 6, 24, 9, "Service Provider", "orange"), "c": (72, 6, 24, 9, "Service Consumer", "blue")},
    [("p", "r", "1 publish (WSDL)", {"off": (-4, 0)}), ("c", "r", "2 find", {"off": (4, 0)}), ("c", "p", "3 bind and invoke (SOAP / REST)")])
stack("04_protocol_stack", "Protocol stack of an SOA (web services)", [
    ("Orchestration", "BPEL: combine services into a business process"),
    ("Quality", "WS-Security, WS-ReliableMessaging, transactions"),
    ("Discovery", "UDDI registry"), ("Description", "WSDL"), ("Messaging", "SOAP (XML); REST uses JSON over HTTP"),
    ("Transport", "HTTP, SMTP, JMS")], lh=6)
blocks("04_esb", "Enterprise Service Bus", 42, {
    "a": (3, 29, 18, 8, "CRM", "blue"), "b": (29, 29, 18, 8, "Billing", "blue"), "c": (55, 29, 18, 8, "Stock", "blue"),
    "d": (81, 29, 16, 8, "Portal", "blue"), "e": (3, 16, 94, 8, "ESB: routing, transformation, protocol conversion, security, logging", "orange"),
    "f": (16, 3, 26, 8, "Legacy system", "grey"), "g": (60, 3, 26, 8, "External cloud API", "green")},
    [("a", "e"), ("b", "e"), ("c", "e"), ("d", "e"), ("f", "e"), ("g", "e")])
flow("04_eda", "Event-driven SOA", ["Something happens (order placed)", "Producer publishes an event",
     "Bus / broker carries it", "Many subscribers react (bill, pack, mail)"], bh=12, fs=10,
     note="The producer does not know who is listening: very loose coupling.")
flow("04_transaction", "A cloud transaction must be ACID", ["Atomic: all or nothing", "Consistent: rules stay true",
     "Isolated: no mixing", "Durable: saved for good"], bh=11, number=False)
blocks("04_bursting", "Cloud bursting", 38, {
    "p": (4, 8, 34, 16, "Private cloud\nnormal load", "blue"), "q": (62, 8, 34, 16, "Public cloud\nextra load only", "orange")},
    [("p", "q", "peak: overflow")], note="Like calling extra waiters only on a festival day.")
compare("04_storage", "Manned vs unmanned cloud storage", [
    ("Manned (managed)", ["Raw space like a disk", "You format and manage", "For apps and IT staff", "Amazon EBS / S3 via API"]),
    ("Unmanned", ["Ready-to-use service", "Provider sets everything", "For ordinary users", "Google Drive, Dropbox"])],
    labels=["What", "Management", "Users", "Example"])
flow("04_syndication", "Content syndication (RSS / Atom)", ["Site publishes a feed (XML)", "Reader app subscribes to the feed URL",
     "Reader checks for new items", "New headlines appear for the user"], bh=12, fs=10)
print("cloud figures done")

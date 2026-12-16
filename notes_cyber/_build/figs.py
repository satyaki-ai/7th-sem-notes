import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "tools"))
from figkit import *

setup(__file__)

share_chart("00_unit_marks_vs_hours", "Lecture hours by unit",
            ["1 Introduction", "2 Hackers and\ncyber crime", "3 Ethical hacking\nand social eng.", "4 Forensics\nand auditing", "5 Ethics\nand laws"],
            [("share of lecture hours (label = hours)", [6, 7, 8, 10, 5], "blue")])

# ---- Unit 1
mindmap("01_mindmap", "Cyber\nsecurity", [
    ("Basics", ["Protect systems", "networks, data", "Why it matters"]), ("CIA", ["Confidentiality", "Integrity", "Availability"]),
    ("Challenges", ["New attacks", "Human error", "Skill shortage"]), ("Threats", ["Cyber crime", "Cyber terrorism", "Cyber warfare"]),
    ("Critical infra", ["Power, banking", "Telecom, transport", "NCIIPC, CERT-In"]), ("Organisation", ["Money, trust", "Legal duty", "Policy, training"])])
blocks("01_cia", "The CIA triad", 46, {
    "c": (36, 30, 28, 9, "Confidentiality\nonly the right people see it", "blue"),
    "i": (4, 6, 28, 9, "Integrity\nnobody changes it secretly", "orange"),
    "a": (68, 6, 28, 9, "Availability\nit works when needed", "green"), "m": (40, 17, 20, 7, "Information", "grey")},
    [("c", "i", None, {"both": True}), ("c", "a", None, {"both": True}), ("i", "a", None, {"both": True})])
stack("01_layers", "Defence in depth: layers of protection", [
    ("Policy and people", "rules, training, awareness"), ("Physical", "locks, guards, CCTV"),
    ("Network", "firewall, IDS / IPS, VPN"), ("Host", "antivirus, patching, hardening"),
    ("Application", "secure coding, input checks"), ("Data", "encryption, access control, backup")], lh=6,
    note="An attacker must break several layers, not just one.")
cards("01_threats", "Cyber crime, cyber terrorism, cyber warfare", [
    ("Cyber crime", "Done mostly for money or personal motive.", "phishing, ransomware"),
    ("Cyber terrorism", "Politically or ideologically driven, to cause fear or serious harm.", "attack on power grid"),
    ("Cyber warfare", "One nation attacking another's systems.", "Stuxnet (widely attributed)")], ch=20)

# ---- Unit 2
mindmap("02_mindmap", "Hackers and\ncyber crime", [
    ("Hackers", ["White, black, grey", "Script kiddie", "Hacktivist, state"]), ("Malware", ["Virus, worm", "Trojan, backdoor", "Ransomware, spyware"]),
    ("Sniffing", ["Passive", "Active: ARP, MAC"]), ("System hacking", ["Gain access", "Escalate", "Execute, hide", "Cover tracks"]),
    ("Attacks", ["Phishing, DoS", "SQL injection, XSS", "Man in the middle"]), ("Defence", ["Patch, MFA", "Encrypt", "Monitor logs"])])
compare("02_hats", "Types of hackers", [
    ("White hat", ["Has permission", "Finds and reports", "Legal"]), ("Grey hat", ["No permission", "Often reports, may ask a fee", "Still illegal"]),
    ("Black hat", ["No permission", "Steals or damages", "Criminal"])], labels=["Permission", "Action", "Law"])
flow("02_phases", "Phases of an attack", ["Reconnaissance: gather information", "Scanning: find open ports, weak points",
     "Gaining access: exploit a weakness", "Maintaining access: backdoor", "Covering tracks: clean logs"],
     ncol=5, bh=13, fs=10, note="Ethical hackers follow the same phases, with written permission, and then report.")
flow("02_system_hacking", "System hacking order in the syllabus", ["Gain access (guess or crack password)",
     "Escalate privileges (user to admin)", "Execute applications (keylogger, spyware)", "Hide files", "Cover tracks (delete logs)"],
     ncol=5, bh=13, fs=10, note="Mnemonic: Good Engineers Eat Hot Chapatis")
cards("02_malware", "Malware family", [
    ("Virus", "Attaches to a file; spreads when you run it.", "needs a host and a user"),
    ("Worm", "Spreads by itself over networks.", "WannaCry spread like this"),
    ("Trojan", "Looks useful, does harm secretly.", "fake free game"),
    ("Backdoor", "Secret entry that skips login.", "remote access later"),
    ("Ransomware", "Locks your files and demands money.", "keep offline backups"),
    ("Spyware / keylogger", "Watches you and records keystrokes.", "steals passwords")], ch=16)
blocks("02_arp", "Sniffing with ARP spoofing (man in the middle)", 42, {
    "v": (3, 8, 22, 10, "Victim", "blue"), "g": (75, 8, 22, 10, "Gateway", "green"), "a": (38, 27, 24, 9, "Attacker", "red")},
    [("v", "g", "normal path", {"ls": "--", "color": "#999999"}), ("v", "a", "I am the gateway", {"off": (-5, 1)}), ("a", "g", "I am the victim", {"off": (5, 1)})],
    note="Defence: HTTPS, VPN, dynamic ARP inspection, port security.")
blocks("02_dos", "Distributed Denial of Service (DDoS)", 40, {
    "m": (3, 16, 18, 9, "Attacker", "red"), "b1": (37, 28, 20, 7, "Bot", "orange"), "b2": (37, 17, 20, 7, "Bot", "orange"),
    "b3": (37, 6, 20, 7, "Bot", "orange"), "v": (76, 16, 21, 9, "Victim server\noverloaded", "grey")},
    [("m", "b1"), ("m", "b2"), ("m", "b3"), ("b1", "v"), ("b2", "v"), ("b3", "v")])

# ---- Unit 3
mindmap("03_mindmap", "Ethical hacking\nand social eng.", [
    ("Ethical hacking", ["Permission", "Scope", "Report"]), ("Threats", ["Actors", "Attack vectors"]),
    ("Assurance", ["CIA + authenticity", "Non-repudiation"]), ("Modelling", ["STRIDE", "DREAD"]),
    ("VAPT", ["VA: find", "PT: prove"]), ("Social eng.", ["Phishing, vishing", "Pretext, bait", "Tailgating", "Insider"])])
flow("03_pentest", "Penetration testing process", ["Agreement and scope (written)", "Information gathering", "Vulnerability analysis",
     "Exploitation (safely)", "Post-exploitation: what could be reached", "Report and fix", "Re-test"], ncol=4)
compare("03_va_pt", "Vulnerability Assessment vs Penetration Testing", [
    ("Vulnerability Assessment", ["List all weaknesses", "Broad", "Mostly automated", "Frequent", "Ranked list"]),
    ("Penetration Testing", ["Show what can be exploited", "Deep", "Mostly manual", "Periodic", "Proof and impact"])],
    labels=["Goal", "Coverage", "Method", "How often", "Output"])
cards("03_stride", "STRIDE threat modelling (Microsoft)", [
    ("Spoofing", "Pretending to be someone.", "breaks authentication"), ("Tampering", "Changing data.", "breaks integrity"),
    ("Repudiation", "Denying an action.", "breaks non-repudiation"), ("Information disclosure", "Leaking data.", "breaks confidentiality"),
    ("Denial of service", "Making it unavailable.", "breaks availability"), ("Elevation of privilege", "Getting more rights.", "breaks authorisation")], ch=16)
flow("03_tm", "Threat modelling steps", ["Identify assets", "Draw the data flow", "Find threats (STRIDE)", "Rate the risk", "Plan controls", "Review again"],
     ncol=3)
stack("03_eisa", "Enterprise Information Security Architecture", [
    ("Business", "goals, risk appetite, compliance"), ("Information", "data classes, owners, flows"),
    ("Application", "secure design, access control"), ("Technology", "network zones, firewalls, IAM, monitoring")],
    side="Governance", lh=7)
cycle("03_se_cycle", "Social engineering attack cycle", ["Research the target", "Build trust (the hook)", "Manipulate and get information",
      "Exit without suspicion"], center="Humans are\nthe target")
cards("03_se_types", "Types of social engineering", [
    ("Phishing", "Fake email or site asks for secrets.", "spear phishing = targeted"), ("Vishing / smishing", "Same by voice call / SMS.", "fake KYC call"),
    ("Pretexting", "Invented story to get data.", "\"I am from IT\""), ("Baiting", "Tempting item carries malware.", "free USB drive"),
    ("Quid pro quo", "Help or gift in exchange for data.", "fake tech support"), ("Tailgating", "Follow someone through a secure door.", "hands full of boxes")], ch=16)

# ---- Unit 4
mindmap("04_mindmap", "Forensics\nand audit", [
    ("Forensics", ["Computer, network", "Mobile, memory"]), ("Media", ["HDD, SSD, USB", "RAM, cloud"]),
    ("Investigator", ["Preserve", "Analyse", "Testify"]), ("Process", ["Identify, preserve", "Collect, examine", "Analyse, report"]),
    ("Audit", ["Criteria, scope", "Evidence", "Findings"]), ("ISO 27001", ["ISMS", "PDCA", "Annex A controls"])])
flow("04_process", "Digital forensics process", ["Identification", "Preservation", "Collection / acquisition", "Examination", "Analysis", "Reporting and presentation"],
     ncol=3, note="Mnemonic: I Prefer Cold Evening Apple Juice")
flow("04_custody", "Chain of custody", ["Seize and label the device", "Hash it (SHA-256)", "Image it through a write blocker", "Verify hash of the copy", "Work on the copy only", "Log every hand-over"], ncol=3,
     note="Same hash before and after = evidence not altered.")
stack("04_volatility", "Order of volatility: collect the top first", [
    ("CPU registers, cache", "gone in nanoseconds"), ("RAM, processes, network connections", "gone at power off"),
    ("Temporary files, swap", "overwritten soon"), ("Disk", "stays after power off"), ("Logs on other servers", "kept by policy"),
    ("Backups, printed copies", "last longest")], lh=6)
cards("04_network_ev", "Sources of network-based evidence", [
    ("Packet captures", "Full content: tcpdump, Wireshark."), ("Flow records", "Who talked to whom, how much (NetFlow)."),
    ("Firewall / IDS logs", "Allowed, blocked, alerts."), ("Server and proxy logs", "Visits, logins."),
    ("DNS and DHCP logs", "Which name, which machine had the IP."), ("Router / switch tables", "ARP and MAC entries (volatile).")], ch=14)
flow("04_audit", "Planning and doing an audit", ["Define objective, scope, criteria", "Make audit plan and checklist", "Opening meeting",
     "Collect evidence: interview, observe, records", "Compare with criteria: findings", "Closing meeting and report", "Follow up corrective action"], ncol=4)
cycle("04_pdca", "ISMS follows Plan-Do-Check-Act", ["PLAN: context, risk, controls", "DO: implement, train", "CHECK: monitor, internal audit",
      "ACT: correct and improve"], center="ISMS")

# ---- Unit 5
mindmap("05_mindmap", "Cyber ethics\nand laws", [
    ("IT Act 2000", ["Amended 2008", "E-records valid", "Penalties"]), ("Offences", ["65, 66, 66B-F", "67, 67A, 67B", "69, 70, 72"]),
    ("Authorities", ["Controller (CCA)", "Certifying Authority", "Adjudicating officer"]), ("E-com, e-gov", ["Contracts online", "G2C, G2B, G2G"]),
    ("IPR", ["Copyright", "Patent, trademark", "Cybersquatting"]), ("IPSec", ["AH, ESP", "Transport, tunnel", "IKE, SA"])])
blocks("05_pki", "Controller, Certifying Authority, Subscriber", 34, {
    "c": (3, 11, 24, 11, "Controller of CAs\n(licenses and\nsupervises)", "orange"), "a": (38, 11, 24, 11, "Certifying Authority\n(issues digital\nsignature certificates)", "blue"),
    "s": (73, 11, 24, 11, "Subscriber\n(signs documents)", "green")}, [("c", "a", "licence"), ("a", "s", "certificate")])
cards("05_offences", "IT Act offences to remember", [
    ("Sec 43", "Damage, copying, virus: pay compensation (civil)."), ("Sec 65", "Tampering with source code."),
    ("Sec 66", "Sec 43 act done dishonestly: up to 3 years."), ("Sec 66C / 66D", "Identity theft / cheating by personation."),
    ("Sec 66E", "Violating privacy (images)."), ("Sec 66F", "Cyber terrorism: up to life."),
    ("Sec 67, 67A, 67B", "Obscene, sexually explicit, child content."), ("Sec 70", "Attack on a protected system."),
    ("Sec 72", "Breach of confidentiality and privacy.")], ch=14)
tree("05_egov", "E-governance interactions", "E-Governance", [
    ("G2C", ["Certificates", "Tax filing"]), ("G2B", ["Licences", "E-tender"]), ("G2G", ["Data sharing", "Department files"]), ("G2E", ["Payslips", "Leave"])])
cards("05_ipr", "Intellectual property in cyberspace", [
    ("Copyright", "Code, text, images, music.", "Copyright Act 1957"), ("Patent", "New technical invention.", "Patents Act 1970"),
    ("Trademark", "Brand name, logo.", "Trade Marks Act 1999"), ("Trade secret", "Secret know-how.", "contracts, NDA")], ncol=4, ch=18)
compare("05_modes", "IPSec: transport vs tunnel mode", [
    ("Transport mode", ["Protects the payload only", "Original IP header visible", "Host to host"]),
    ("Tunnel mode", ["Protects whole original packet", "New IP header added", "Gateway to gateway (VPN)"])],
    labels=["Protects", "Header", "Used"])
def pk(name):
    fig, ax = canvas(34)
    heading(ax, 34, "IPSec packet layouts (ESP)")
    def row(y, lab, parts):
        text(ax, 9, y + 3, lab, fs=11, bold=True)
        x = 18
        for s, w, c in parts:
            box(ax, x, y, w, 6, s, fill=c, fs=10, rad=0.2); x += w
    row(20, "Original", [("IP header", 16, "grey"), ("TCP + data", 40, "blue")])
    row(11, "Transport", [("IP header", 16, "grey"), ("ESP header", 13, "orange"), ("TCP + data", 26, "blue"), ("ESP trailer + auth", 20, "orange")])
    row(2, "Tunnel", [("New IP", 9, "green"), ("ESP header", 13, "orange"), ("Old IP", 9, "grey"), ("TCP + data", 26, "blue"), ("ESP trailer + auth", 20, "orange")])
    save(fig, name)
pk("05_packets")
print("cyber figures done")

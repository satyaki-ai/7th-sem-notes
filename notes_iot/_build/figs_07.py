"""Extra Unit 7 figures (outside syllabus): layered architectures, IoT-A ARM, communication models,
protocol stack, range vs data rate, IoT levels."""
from figlib import *
import numpy as np

# ---------- Fig 7.2 3-layer and 5-layer architecture ----------
fig, ax = canvas(13, 6.8, 116, 62)
title(ax, "IoT layered architectures", "3-layer (basic) and 5-layer (extended); the 5-layer splits 'network' and adds processing and business", W=116, H=62)
three = [("Application layer", "smart home, health, farm apps", "violet"), ("Network layer", "Wi-Fi, BLE, LoRa, 4G/5G, gateways,\nIP routing", "blue"),
         ("Perception layer", "sensors, actuators, RFID tags\n(the 'things')", "green")]
for i, (h, b, col) in enumerate(three):
    y = 34 - i * 14
    box(ax, 4, y, 44, 12, "", fill=col)
    ax.text(26, y + 8.4, h, ha="center", fontsize=10.2, fontweight="bold"); ax.text(26, y + 3.6, b, ha="center", va="center", fontsize=8.4)
ax.text(26, 49, "3-layer", ha="center", fontsize=11, fontweight="bold")
five = [("Business layer", "business models, profit, privacy policy", "grey"), ("Application layer", "user-facing services", "violet"),
        ("Processing layer", "middleware: storage, analytics, cloud", "orange"), ("Transport layer", "moves data: Wi-Fi, BLE, LoRa, 4G", "blue"),
        ("Perception layer", "sensors, actuators", "green")]
for i, (h, b, col) in enumerate(five):
    y = 39 - i * 8.6
    box(ax, 62, y, 50, 7.6, "", fill=col)
    ax.text(64, y + 3.8, h, fontsize=9.6, fontweight="bold", va="center"); ax.text(110, y + 3.8, b, fontsize=8, va="center", ha="right")
ax.text(87, 49, "5-layer", ha="center", fontsize=11, fontweight="bold")
ax.set_ylim(0, 62)
save(fig, "07_layers")

# ---------- Fig 7.3 IoT-A Architectural Reference Model ----------
fig, ax = canvas(14, 6.8, 124, 60)
title(ax, "IoT-A: the IoT Architectural Reference Model (ARM)",
      "EU FP7 project 'Internet of Things – Architecture' (2010–2013): a common language and blueprint for building IoT systems", W=124, H=60)
box(ax, 2, 6, 38, 40, "", fill="blue")
ax.text(21, 42, "Reference MODEL", ha="center", fontsize=10.5, fontweight="bold")
for i, t in enumerate(["Domain model (users, devices,\nresources, virtual entities)", "Information model", "Functional model",
                       "Communication model", "Trust, security & privacy model"]):
    box(ax, 5, 34 - i * 6.8, 32, 5.6, t, fill="yellow", fs=8.2)
arrow(ax, (40, 26), (46, 26), lw=1.6)
box(ax, 46, 6, 40, 40, "", fill="green")
ax.text(66, 42, "Reference ARCHITECTURE", ha="center", fontsize=10.5, fontweight="bold")
fgs = ["Application", "IoT Process Management", "Service Organisation", "Virtual Entity  |  IoT Service", "Communication", "Device"]
for i, t in enumerate(fgs):
    box(ax, 49, 35 - i * 5.2, 26, 4.4, t, fill="aqua", fs=8)
box(ax, 76.5, 9.4, 4.2, 30, "Mgmt", fill="orange", fs=7.4); box(ax, 81, 9.4, 4.2, 30, "Security", fill="red", fs=6.6)
ax.text(66, 7.6, "functional groups (functional view)", ha="center", fontsize=7.8, color=C["grey"])
arrow(ax, (86, 26), (92, 26), lw=1.6)
box(ax, 92, 6, 30, 40, "", fill="violet")
ax.text(107, 42, "CONCRETE\narchitectures", ha="center", fontsize=10.5, fontweight="bold", va="top")
ax.text(107, 22, "real systems built\nfrom the reference,\nusing guidelines\n(views + perspectives:\nsecurity, performance,\nevolution, availability)", ha="center", va="center", fontsize=8.6)
ax.text(62, 1.5, "model (common terms) → architecture (blueprint) → concrete design (your system)", ha="center", fontsize=9, color=C["red"])
save(fig, "07_iota_arm")

# ---------- Fig 7.4 Communication models ----------
fig, axs = plt.subplots(2, 2, figsize=(13, 6.6), dpi=110)
for a in axs.flat:
    a.set_xlim(0, 60); a.set_ylim(0, 30); a.axis("off")
def node(a, x, y, t, col, w=14):
    box(a, x, y, w, 7, t, fill=col, fs=9)
a = axs[0, 0]; a.set_title("(a) Request–Response (HTTP, CoAP)", loc="left", fontsize=11, fontweight="bold")
node(a, 4, 11, "Client", "blue"); node(a, 42, 11, "Server", "green")
arrow(a, (18, 16), (42, 16)); a.text(30, 17.6, "request", ha="center", fontsize=9)
arrow(a, (42, 12.5), (18, 12.5)); a.text(30, 9.2, "response", ha="center", fontsize=9)
a.text(30, 2.5, "stateless; client asks, server answers", ha="center", fontsize=8.8, color=C["grey"])
a = axs[0, 1]; a.set_title("(b) Publish–Subscribe (MQTT)", loc="left", fontsize=11, fontweight="bold")
node(a, 2, 11, "Publisher\n(sensor)", "green"); node(a, 23, 11, "Broker", "orange"); node(a, 44, 18, "Subscriber 1", "blue"); node(a, 44, 4, "Subscriber 2", "blue")
arrow(a, (16, 14.5), (23, 14.5)); a.text(19.5, 16.5, "topic", ha="center", fontsize=8.4)
arrow(a, (37, 15.5), (44, 21)); arrow(a, (37, 13.5), (44, 8))
a.text(30, 27.5, "publisher and subscribers don't know each other", ha="center", fontsize=8.8, color=C["grey"])
a = axs[1, 0]; a.set_title("(c) Push–Pull (queues)", loc="left", fontsize=11, fontweight="bold")
node(a, 2, 11, "Producer", "green"); node(a, 23, 11, "Queue", "yellow"); node(a, 44, 11, "Consumer", "blue")
arrow(a, (16, 14.5), (23, 14.5)); a.text(19.5, 16.8, "push", ha="center", fontsize=9)
arrow(a, (44, 14.5), (37, 14.5)); a.text(40.5, 16.8, "pull", ha="center", fontsize=9)
a.text(30, 2.5, "queue buffers data when rates differ", ha="center", fontsize=8.8, color=C["grey"])
a = axs[1, 1]; a.set_title("(d) Exclusive Pair (WebSocket)", loc="left", fontsize=11, fontweight="bold")
node(a, 4, 11, "Client", "blue"); node(a, 42, 11, "Server", "green")
arrow(a, (18, 16), (42, 16)); arrow(a, (42, 12.5), (18, 12.5))
a.text(30, 18, "one open connection, both directions", ha="center", fontsize=9)
a.text(30, 2.5, "full-duplex, stateful, low overhead", ha="center", fontsize=8.8, color=C["grey"])
fig.suptitle("IoT communication models (Bahga & Madisetti)", fontsize=13.5, fontweight="bold")
fig.tight_layout()
save(fig, "07_comm_models")

# ---------- Fig 7.5 Protocol stack ----------
fig, ax = canvas(13, 5.8, 116, 52)
title(ax, "IoT protocol stack (examples at each layer)", "compare with the TCP/IP stack: IoT adds light-weight versions for tiny, battery devices", W=116, H=52)
rows = [("Application", "MQTT · CoAP · HTTP/REST · AMQP · XMPP · DDS · WebSocket", "violet"),
        ("Transport", "TCP · UDP · (D)TLS for security", "blue"),
        ("Network", "IPv4 / IPv6 · 6LoWPAN (IPv6 over low-power radio) · RPL routing", "green"),
        ("Link + Physical", "IEEE 802.15.4 (Zigbee, Thread) · BLE · Wi-Fi 802.11 · LoRaWAN · NB-IoT / LTE-M · Sigfox · Ethernet · NFC/RFID", "orange")]
for i, (l, p, col) in enumerate(rows):
    y = 36 - i * 9.5
    box(ax, 2, y, 22, 8.2, l, fill=col, fs=10)
    box(ax, 26, y, 88, 8.2, p, fill=col, fs=9.2)
ax.set_ylim(0, 52)
save(fig, "07_protocol_stack")

# ---------- Fig 7.6 Range vs data rate ----------
techs = [("NFC", 0.1, 424e3), ("RFID (UHF)", 8, 100e3), ("BLE", 50, 1e6), ("Zigbee", 70, 250e3), ("Wi-Fi", 50, 100e6),
         ("LoRaWAN", 10e3, 5e3), ("Sigfox", 20e3, 100), ("NB-IoT", 10e3, 60e3), ("LTE-M", 8e3, 1e6), ("4G / 5G", 3e3, 100e6)]
fig, ax = plt.subplots(figsize=(11.5, 4.8), dpi=110)
for n, r, d in techs:
    lp = n in ("LoRaWAN", "Sigfox", "NB-IoT", "LTE-M")
    ax.scatter(r, d, s=90, color=C["orange"] if lp else C["blue"], zorder=3)
    ax.annotate(n, (r, d), (6, 5), textcoords="offset points", fontsize=9.6)
ax.set_xscale("log"); ax.set_yscale("log")
ax.set_xlim(0.05, 1e5); ax.set_ylim(30, 1e9)
ax.axvspan(1e3, 1e5, color=C["orange"], alpha=0.07); ax.text(1.3e3, 3e8, "LPWAN zone:\nkm range, low rate,\nyears of battery", fontsize=9, color=C["orange"])
styled_axes(ax, "Typical range (m, log scale)", "Data rate (bit/s, log scale)", "Wireless choices for IoT: range vs data rate (typical, approximate values)")
fig.tight_layout()
save(fig, "07_range_rate")

# ---------- Fig 7.7 IoT levels ----------
card_grid("07_levels", "IoT deployment levels 1–6 (Bahga & Madisetti)", "complexity grows from one local node to many nodes with cloud analytics", [
    ("Level 1", "one node senses, stores,\nanalyses and hosts the app\nlocally", "home-automation controller", "green"),
    ("Level 2", "one node; data stored in\nthe cloud; app cloud-based;\nanalysis local", "smart irrigation", "aqua"),
    ("Level 3", "one node; data AND analysis\nin the cloud (big data)", "package tracking", "blue"),
    ("Level 4", "many nodes, local analysis;\ncloud storage; observer nodes\ncan subscribe", "noise monitoring", "yellow"),
    ("Level 5", "many end nodes + one\ncoordinator node; cloud\nstorage and analysis", "forest-fire WSN", "orange"),
    ("Level 6", "many independent end nodes\nsend to cloud; centralised\ncontroller sees all", "weather monitoring", "red"),
], ncol=3, w=13.5, h=6.6)

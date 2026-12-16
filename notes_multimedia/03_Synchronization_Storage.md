# Unit 3 · Synchronization, Storage Models and Access Techniques

[⬅ Unit 2](02_Text_Audio_Image_Video.md) · [README](README.md) · [Next: Unit 4 ➡](04_Image_Video_Databases_Documents.md)

**Syllabus (8 L):** temporal relationships, synchronisation accuracy factors, quality of service, magnetic and optical media, traditional and multimedia file systems, devices (CD-ROM, DVD, scanner, CCD).

🔴 **Synchronisation and QoS are the theory favourites.**

| Topic | Tier |
|---|---|
| [3.1 Temporal relationships](#t-temporal) | 🔴 |
| [3.2 Synchronisation accuracy](#t-sync) | 🔴 |
| [3.3 Quality of service](#t-qos) | 🔴 |
| [3.4 Magnetic and optical media](#t-media) | 🟠 |
| [3.5 File systems](#t-fs) | 🔴 |
| [3.6 Devices](#t-devices) | 🟠 |

## Memory map

![Fig 3.1: Unit 3 memory map](assets/03_mindmap.png)

*Fig 3.1: Unit 3 memory map.*

---

<a id="t-temporal"></a>
## 3.1 Temporal relationships 🔴

> **Synchronisation:** *keeping the correct time relationship between media objects when they are presented.*

![Fig 3.2: Allen's relations](assets/03_allen.png)

*Fig 3.2: **Draw these seven bars**. With the six inverses there are 13.*

- **Intra-object:** timing inside one stream (25 frames per second).
- **Inter-object:** timing between streams (voice with lips).
- **Live** synchronisation (video call) vs **synthetic** (authored presentation).

![Fig 3.3: Reference model](assets/03_sync_layers.png)

*Fig 3.3: Four layers.*

**Ways to specify:** timeline, hierarchical (serial and parallel), reference points, event based, Petri nets (OCPN), scripts.

<a id="t-sync"></a>
## 3.2 Synchronisation accuracy specification factors 🔴

> **Skew:** time difference between related streams. **Jitter:** variation in delay within one stream.

Acceptable limits (Steinmetz's studies):

| Pair | Tolerable skew |
|---|---|
| Lip sync (audio and video) | about **±80 ms** |
| Pointer with speech | about −500 to +750 ms |
| Audio with animation (event correlation) | about ±80 ms |
| Tightly coupled stereo | about ±11 µs |
| Background music with image | about ±500 ms |

**Factors:** human perception, type of media pair, delay and jitter of network, processing load, buffer size, clock drift.

**Remedies:** timestamps, buffering (play-out buffer), skipping or repeating frames, interleaving audio with video.

<a id="t-qos"></a>
## 3.3 Quality of service (QoS) 🔴

> **QoS:** *the set of measurable characteristics that describe how well a system or network serves a multimedia stream.*

![Fig 3.4: QoS layers](assets/03_qos.png)

*Fig 3.4: User words become network numbers.*

| Parameter | Meaning |
|---|---|
| Throughput | bits per second delivered |
| Delay (latency) | time end to end |
| Jitter | variation of delay |
| Loss / error rate | units lost or damaged |

**Service classes:** **best effort**, **statistical (soft) guarantee**, **deterministic (hard) guarantee**.

**Steps:** specify → negotiate → **admission control** → reserve resources (RSVP) → monitor → renegotiate.

<a id="t-media"></a>
## 3.4 Magnetic and optical media 🟠

![Fig 3.5: Disk geometry](assets/03_disk.png)

*Fig 3.5: Track, sector, spindle. Same tracks on all platters = a **cylinder**.*

**Access time = seek time + rotational latency + transfer time.** Average latency = half a turn: at 7200 rpm = **4.17 ms**.

**Magnetic:** hard disk, tape. Read/write, large, cheap.
**Optical:** read by laser using **pits and lands**. **CLV** (constant linear velocity) vs **CAV** (constant angular velocity).

![Fig 3.6: CD, DVD, Blu-ray](assets/03_optical.png)

*Fig 3.6: Shorter wavelength → smaller pits → more data.*

<a id="t-fs"></a>
## 3.5 File systems: traditional vs multimedia 🔴

![Fig 3.7: Comparison](assets/03_fs.png)

*Fig 3.7: The key difference is **deadlines**.*

**Multimedia file system ideas**
- **Placement:** contiguous (fast, fragments), scattered, or constrained; **striping** across disks (RAID).
- **Disk scheduling:** **EDF** (earliest deadline first), **SCAN-EDF**, **group sweeping**.
- **Admission control:** accept a new stream only if all deadlines can still be met.
- **Buffering** and read-ahead; large block sizes.
- Traditional file systems (FAT, NTFS, ext4) aim at fairness and reliability.

<a id="t-devices"></a>
## 3.6 Multimedia devices: output, CD-ROM, DVD, scanner, CCD 🟠

**Output devices:** monitor (LCD, LED, OLED), printer, speakers, headphones, projector.

**CD-ROM:** read-only compact disc, about 700 MB. **DVD:** higher density, two layers and two sides possible.

**Scanner:** converts paper into a digital image. Types: flatbed, sheet-fed, handheld, drum. Resolution in **dpi**; then **OCR** reads the text.

> **CCD (Charge Coupled Device):** a light sensor chip used in cameras and scanners.

![Fig 3.8: CCD](assets/03_ccd.png)

*Fig 3.8: Light → charge → voltage → number.*

---

## Likely MCQs

1. Lip-sync tolerance: about **80 ms**.
2. Variation in delay: **jitter**.
3. DVD laser colour: **red**.
4. Scheduling by nearest deadline: **EDF**.
5. CCD stands for **Charge Coupled Device**.

## Quick quiz

1. Intra vs inter-object synchronisation?
2. Name four QoS parameters.
3. What is admission control?
4. Average rotational latency at 6000 rpm?

<details><summary>Check your answers</summary>

1. Inside one stream vs between streams.
2. Throughput, delay, jitter, loss.
3. Accepting a stream only when its requirements can be guaranteed.
4. Half of 10 ms = 5 ms.

</details>

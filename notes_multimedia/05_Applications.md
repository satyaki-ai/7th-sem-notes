# Unit 5 · Multimedia Applications

[⬅ Unit 4](04_Image_Video_Databases_Documents.md) · [README](README.md)

**Syllabus (4 L):** interactive television, video-on-demand, video conferencing, educational and industrial applications, multimedia archives and digital libraries, media editors.

🟠 **Easy marks: draw the VoD or conferencing block diagram.**

## Memory map

![Fig 5.1: Unit 5 memory map](assets/05_mindmap.png)

*Fig 5.1: Unit 5 memory map.*

---

<a id="t-itv"></a>
## 5.1 Interactive television 🟠

> **Interactive TV:** *television in which the viewer can send input and change what happens: choose, vote, shop, play.*

Needs a **return channel** (internet), a set-top box or smart TV, and interactive content. Examples: electronic programme guide, voting in shows, catch-up.

<a id="t-vod"></a>
## 5.2 Video on demand (VoD) 🔴

> **VoD:** *a service that lets a user watch any video at any time, with controls like a player.*

![Fig 5.2: VoD system](assets/05_vod.png)

*Fig 5.2: **Draw this**.*

| Type | Meaning |
|---|---|
| **True VoD** | own stream per user; full pause and seek |
| **Near VoD** | same movie started every few minutes; limited control |

**Issues:** server bandwidth, storage, admission control, network jitter; solved by **buffering**, **CDNs** and **adaptive bitrate streaming** (HLS, DASH). Examples: YouTube, Netflix, Hotstar.

<a id="t-conference"></a>
## 5.3 Video conferencing 🔴

> **Video conferencing:** *real-time two-way audio and video between people at different places.*

![Fig 5.3: Multipoint conference](assets/05_conference.png)

*Fig 5.3: The **MCU** (Multipoint Control Unit) joins many sites.*

**Parts:** camera, microphone, speaker, display, **codec**, network, MCU. **Point-to-point** or **multipoint**.

**Standards:** **H.320** (ISDN), **H.323** (packet networks), **SIP** (call set-up), video codecs H.261 / H.264, audio G.711.

**Need:** low delay (below about 150 ms one way), echo cancellation, lip sync.

<a id="t-edu"></a>
## 5.4 Educational and industrial applications 🟠

| Education | Industry |
|---|---|
| e-learning, recorded and live classes | employee training and safety drills |
| computer-based training with quizzes | product design and CAD visualisation |
| virtual labs and simulations | remote maintenance with AR |
| educational games | marketing kiosks and demos |

Also **medicine** (telemedicine, surgery simulation).

<a id="t-library"></a>
## 5.5 Multimedia archives and digital libraries 🟠

> **Digital library:** *an organised, searchable collection of digital objects with services to find, access and preserve them.* An **archive** focuses on long-term preservation.

**Needs:** digitisation, **metadata** (e.g. **Dublin Core**), indexing and search, access rights, preservation (format migration). Examples: National Digital Library of India, Internet Archive.

<a id="t-editors"></a>
## 5.6 Media editors 🟠

| Media | Editors |
|---|---|
| Text | word processors |
| Image | GIMP, Photoshop |
| Vector | Inkscape, Illustrator |
| Audio | Audacity, Audition |
| Video | Premiere Pro, DaVinci Resolve |
| Animation / 3D | Blender, Animate |

---

## Likely MCQs

1. Device that joins many conference sites: **MCU**.
2. VoD with staggered start times: **near VoD**.
3. Conferencing standard over packet networks: **H.323**.
4. Common metadata standard: **Dublin Core**.

## Quick quiz

1. True vs near VoD?
2. Why does conferencing need low delay?

<details><summary>Check your answers</summary>

1. Own stream with full control vs shared staggered streams.
2. So people can talk naturally without talking over each other.

</details>

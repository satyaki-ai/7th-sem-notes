# Multimedia Systems: Complete Notes (single file)

All the notes of this subject in one document.

## Contents

- [Multimedia Systems: Exam Notes (OEC-CS701B, B.Tech CSE, Sem 7)](#readme-start)
- [00 · Exam Plan (no past paper on file)](#u00-start)
- [Unit 1 · Introduction to Multimedia](#u01-start)
- [Unit 2 · Text, Audio, Image and Video](#u02-start)
- [Unit 3 · Synchronization, Storage Models and Access Techniques](#u03-start)
- [Unit 4 · Image and Video Database, Document Architecture and Content Management](#u04-start)
- [Unit 5 · Multimedia Applications](#u05-start)
- [99 · Last-Minute Revision (1 block per unit)](#u99-start)
- [Practice Paper · Multimedia Systems (70 marks, 3 hours)](#uPr-start)

---

<a id="readme-start"></a>

# Multimedia Systems: Exam Notes (OEC-CS701B, B.Tech CSE, Sem 7)

**Paper:** 70 marks · Group A 10×1, Group B 3×5, Group C 3×15 (the usual MAKAUT pattern)
**Built from:** the official syllabus. ⚠️ **No past paper was available for this subject**, so importance is judged from lecture hours and from what such papers usually ask.

![Fig 0.1: lecture hours](assets/00_unit_marks_vs_hours.png)

## Start here

1. 🗺️ [00 · Exam plan](#u00-start)
2. 📝 [Practice paper with answer pointers](#uPr-start)
3. ⚡ [99 · Last-minute revision](#u99-start)

## Units

| # | Unit | Hours | Tier |
|---|---|---|---|
| 1 | [Introduction](#u01-start) | 2 | 🟠 |
| 2 | [Text, audio, image and video](#u02-start) | 14 | 🔴 |
| 3 | [Synchronization and storage](#u03-start) | 8 | 🔴 |
| 4 | [Image and video databases, documents](#u04-start) | 17 | 🔴 |
| 5 | [Applications](#u05-start) | 4 | 🟠 |


---

<a id="u00-start"></a>

# 00 · Exam Plan (no past paper on file)

[⬅ README](#readme-start)

We do not have a previous Multimedia Systems paper. This plan uses **lecture hours** and the topics that naturally make 5 and 15 mark questions.

![Fig 0.1: lecture hours](assets/00_unit_marks_vs_hours.png)

| Unit | Hours | Share | Strong long-question candidates |
|---|---|---|---|
| 4 Databases and documents | 17 | 38 % | retrieval · k-d/R/quad trees · SGML, ODA, MHEG |
| 2 Media | 14 | 31 % | JPEG · MPEG · audio digitisation · MIDI |
| 3 Sync and storage | 8 | 18 % | synchronisation · QoS · multimedia file system |
| 5 Applications | 4 | 9 % | VoD · video conferencing |
| 1 Introduction | 2 | 4 % | components of a multimedia system |

## The 20 % to learn first

1. JPEG pipeline.
2. Sampling, quantisation and the three size numericals.
3. MPEG frames.
4. Content-based retrieval and indexing trees.
5. Synchronisation and QoS.
6. SGML, DTD, ODA, MHEG.

## Study plans

| Time | Plan |
|---|---|
| 1 day | The six items above, then the revision sheet |
| 3 days | Day 1: Unit 2 · Day 2: Unit 4 · Day 3: Units 3, 5, 1 + practice paper |
| 1 week | Two days each for Units 2 and 4, one day each for the rest, then the practice paper |

**Found the real paper?** Add it to the folder; the tiers can then be redone from actual marks.


---

<a id="u01-start"></a>

# Unit 1 · Introduction to Multimedia

[⬅ README](#readme-start) · [Next: Unit 2 ➡](#u02-start)

**Syllabus (2 L):** multimedia today, impact of multimedia, multimedia systems, components and applications.

🟠 **Small unit, but a sure source of one-markers and a possible 5-marker.**

## Memory map

![Fig 1.1: Unit 1 memory map](assets/01_mindmap.png)

*Fig 1.1: Unit 1 memory map.*

---

<a id="u01-t-what"></a>
## 1.1 Multimedia and multimedia systems 🔴

> **Multimedia:** *the computer-controlled integration of text, graphics, images, audio, video and animation, usually with user interaction.*

> **Multimedia system:** *a system that can capture, generate, store, process, communicate and present independent information, of which at least one medium is continuous and one is discrete.*

**Kid version:** a textbook has words and pictures. A multimedia lesson also talks, moves and answers when you tap it.

**Four properties:** computer controlled · integrated · information is **digital** · interface is **interactive**.

![Fig 1.2: Discrete and continuous media](assets/01_media_types.png)

*Fig 1.2: Time matters only for continuous media.*

**Linear** multimedia plays from start to end (film). **Non-linear** lets the user choose the path (game, website).

<a id="u01-t-components"></a>
## 1.2 Components 🔴

![Fig 1.3: A multimedia system](assets/01_system.png)

*Fig 1.3: **Draw this flow** for "components of a multimedia system".*

| Group | Components |
|---|---|
| Capture | camera, microphone, scanner, MIDI keyboard, capture cards |
| Processing | fast CPU, GPU, sound card, codecs |
| Storage | RAM, disk, optical discs |
| Communication | network with enough bandwidth |
| Presentation | monitor, speakers, projector, VR headset |
| Software | OS support, editing and authoring tools |

<a id="u01-t-impact"></a>
## 1.3 Multimedia today and its impact 🟠

**Today:** streaming video, video calls, online classes, social media reels, games, AR and VR.

**Impact:** better learning and memory (see + hear + do), richer business presentations and advertising, new jobs, easy global communication. **Negative:** large storage and bandwidth needs, piracy, screen addiction, deepfakes.

<a id="u01-t-apps"></a>
## 1.4 Applications 🔴

Education · entertainment · business and advertising · medicine (telemedicine, imaging) · industry (training, simulation) · public kiosks · digital libraries · video conferencing. Details in [Unit 5](#u05-start).

### ✍️ Exam-ready answer (multimedia system, 5 marks)

A multimedia system handles more than one kind of medium together, with at least one continuous medium such as video and one discrete medium such as text. Its parts are input devices to capture, a processor with codecs to digitise and compress, storage, a network and output devices. It is computer controlled, digital, integrated and interactive. It is used in education, entertainment, business and medicine. *Draw Fig 1.3.*

---

## Likely MCQs

1. Audio is a **continuous** medium.
2. Text is a **discrete** medium.
3. A film is **linear** multimedia.

## Quick quiz

1. Define multimedia.
2. Name the four properties of a multimedia system.

<details><summary>Check your answers</summary>

1. Computer-controlled integration of several media with interaction.
2. Computer controlled, integrated, digital, interactive.

</details>


---

<a id="u02-start"></a>

# Unit 2 · Text, Audio, Image and Video

[⬅ Unit 1](#u01-start) · [README](#readme-start) · [Next: Unit 3 ➡](#u03-start)

**Syllabus (14 L):** text types, design, character sets, codes, Unicode, encryption; sound, digitising, sampling, quantisation, audio formats and tools, MIDI; image formats, colour, enhancement; analog and digital video, JPEG, MPEG, H.261, transmission, capture; computer animation.

🔴🔴 **The most numerical-friendly unit. Learn the formulas and the JPEG pipeline.**

| Topic | Tier |
|---|---|
| [2.1 Text](#u02-t-text) | 🟠 |
| [2.2 Character sets, Unicode, encryption](#u02-t-code) | 🟠 |
| [2.3 Sound and digitisation](#u02-t-audio) | 🔴 |
| [2.4 Audio formats, tools, MIDI](#u02-t-midi) | 🔴 |
| [2.5 Images, colour, enhancement](#u02-t-image) | 🔴 |
| [2.6 Video basics](#u02-t-video) | 🔴 |
| [2.7 JPEG](#u02-t-jpeg) | 🔴 |
| [2.8 MPEG and H.261](#u02-t-mpeg) | 🔴 |
| [2.9 Transmission and capture](#u02-t-capture) | 🟢 |
| [2.10 Computer animation](#u02-t-animation) | 🟠 |

## Memory map

![Fig 2.1: Unit 2 memory map](assets/02_mindmap.png)

*Fig 2.1: Unit 2 memory map.*

---

<a id="u02-t-text"></a>
## 2.1 Text: types, ways to present, design 🟠

![Fig 2.2: Types of text](assets/02_text.png)

*Fig 2.2: Three types.*

**Ways to present text:** printed or static on screen, scrolling, animated (fly-in, typing), captions and subtitles, menus and buttons, hyperlinks.

![Fig 2.3: Text design words](assets/02_typography.png)

*Fig 2.3: Six words of typography.*

**Design tips:** short lines, few fonts (two), good contrast, readable size, consistent headings, white space.

<a id="u02-t-code"></a>
## 2.2 Character set, codes, Unicode, encryption 🟠

> **Character set:** the collection of characters a system knows. **Code:** the number given to each character.

| Code | Bits | Characters |
|---|---|---|
| ASCII | 7 | 128 |
| Extended ASCII | 8 | 256 |
| EBCDIC | 8 | IBM mainframes |
| **Unicode** | code points U+0000 to U+10FFFF | all world scripts, including Bangla and Hindi |

**Unicode encodings:** **UTF-8** (1 to 4 bytes, ASCII compatible), **UTF-16** (2 or 4 bytes), **UTF-32** (4 bytes).

**Encryption:** turning readable text (plain text) into unreadable text (cipher text) with a key. **Symmetric** (AES) uses one key; **asymmetric** (RSA) uses a public and private pair. In multimedia it protects content and supports **DRM**.

<a id="u02-t-audio"></a>
## 2.3 Basic sound concepts and digitisation 🔴

> **Sound:** a pressure wave. **Amplitude** → loudness (decibel); **frequency** → pitch (hertz). Human hearing is about **20 Hz to 20 kHz**.

**Types of sound:** speech, music, natural and effect sounds; periodic (tone) and non-periodic (noise).

![Fig 2.4: Sampling and quantisation](assets/02_sampling.png)

*Fig 2.4: **Draw these three panels**.*

![Fig 2.5: Digitising sound](assets/02_adc.png)

*Fig 2.5: Analog to digital.*

- **Sampling:** measuring the wave at regular times. **Sampling rate** = samples per second.
- **Nyquist theorem:** sampling rate **≥ 2 × highest frequency**, or **aliasing** happens. So CD uses 44.1 kHz.
- **Quantisation:** rounding each sample to one of 2ⁿ levels. **Sampling size** = n bits (8 bits = 256 levels, 16 bits = 65,536).
- **Quantisation error / noise:** the rounding difference. SNR ≈ **6.02n + 1.76 dB**.

| Quality | Rate | Bits | Channels |
|---|---|---|---|
| Telephone | 8 kHz | 8 | 1 |
| Radio | 22.05 kHz | 8 or 16 | 1 |
| CD | 44.1 kHz | 16 | 2 |
| DVD audio / video | 48 kHz | 16 to 24 | 2 to 6 |

### Numerical: audio file size

**Size (bytes) = sampling rate × (bits/8) × channels × seconds**

1 minute of CD audio = 44,100 × 2 × 2 × 60 = **10,584,000 bytes ≈ 10.6 MB**. Bit rate = 44,100 × 16 × 2 = **1.41 Mbps**.

<a id="u02-t-midi"></a>
## 2.4 Audio formats, tools and MIDI 🔴

![Fig 2.6: Audio formats](assets/02_audio_formats.png)

*Fig 2.6: Uncompressed, lossless, lossy, instructions.*

**Audio tools:** Audacity (free editor), Adobe Audition; used to record, cut, mix, remove noise, add effects, convert formats.

> **MIDI (Musical Instrument Digital Interface):** *a protocol that carries instructions such as "play note 60 on channel 1 with this velocity", not the sound itself.*

- **16 channels**, 31.25 kbit/s serial link, 7-bit data values (0 to 127).
- Parts: controller, **sequencer**, **synthesizer**, sound module.

| Point | MIDI | Digital audio (WAV) |
|---|---|---|
| Stores | instructions | samples of sound |
| Size | very small | large |
| Edit notes | easy | hard |
| Speech | cannot | can |
| Sound quality | depends on device | same everywhere |

<a id="u02-t-image"></a>
## 2.5 Images: formats, colour scheme, enhancement 🔴

![Fig 2.7: Bitmap vs vector](assets/02_bitmap_vector.png)

*Fig 2.7: Pixels vs shapes.*

| Format | Compression | Use |
|---|---|---|
| **BMP** | none | simple, big |
| **GIF** | lossless, 256 colours | simple animation |
| **PNG** | lossless, transparency | web graphics |
| **JPEG** | lossy | photos |
| **TIFF** | usually lossless | printing, scanning |

![Fig 2.8: Colour models](assets/02_colour.png)

*Fig 2.8: Screen uses RGB; printer uses CMYK.*

**Colour depth:** 1 bit (black and white), 8 bit grey (256), 24 bit true colour (16.7 million).

### Numerical: image size

**Size = width × height × bits per pixel / 8**. For 1024 × 768 at 24-bit: 1024 × 768 × 3 = **2,359,296 bytes (2.25 MiB)**.

**Image enhancement:** contrast stretching, **histogram equalisation**, brightness change, **smoothing** (mean, median filter removes noise), **sharpening** (Laplacian, unsharp mask).

<a id="u02-t-video"></a>
## 2.6 Video: analog and digital 🔴

> **Video:** a sequence of frames shown fast enough to look like motion.

| Standard | Lines | Frame rate |
|---|---|---|
| **NTSC** | 525 | 29.97 |
| **PAL** (India) | 625 | 25 |
| **SECAM** | 625 | 25 |
| HDTV | 720 or 1080 | 25 to 60 |

**Interlaced** scans odd lines then even lines; **progressive** scans all lines in order.

**Analog** video is a continuous signal that degrades on copying; **digital** video is numbers: exact copies, easy editing, compressible.

### Numerical: uncompressed video

720 × 576 pixels, 24 bits, 25 fps: 720 × 576 × 24 × 25 = **248.8 Mbps**. One minute ≈ **1.87 GB**. This is why compression is essential.

<a id="u02-t-jpeg"></a>
## 2.7 JPEG 🔴

> **JPEG (Joint Photographic Experts Group):** the standard for compressing still photographs.

![Fig 2.9: JPEG pipeline](assets/02_jpeg.png)

*Fig 2.9: **Draw this for any JPEG question**.*

1. **Colour transform** RGB → YCbCr (the eye is sharper for brightness than colour).
2. **Subsample** colour (4:2:0).
3. Split into **8 × 8 blocks**.
4. **DCT** turns pixels into frequencies; one **DC** (average) and 63 **AC** values.
5. **Quantise**: divide by a table and round. **The only lossy maths step** (with subsampling).
6. **Zig-zag** order groups the zeros.
7. **DPCM** for DC values, **run-length** for AC zeros.
8. **Huffman** (or arithmetic) coding.

**Modes:** sequential (baseline), progressive, lossless, hierarchical.

<a id="u02-t-mpeg"></a>
## 2.8 MPEG and H.261 🔴

> **MPEG (Moving Picture Experts Group):** standards for compressing video and audio.

Video has **spatial** redundancy (inside a frame) and **temporal** redundancy (between frames).

![Fig 2.10: Group of pictures](assets/02_gop.png)

*Fig 2.10: I, P and B frames.*

**Motion compensation:** for each **macroblock (16 × 16)** find where it moved from, then code only the **motion vector** and the small difference.

| Standard | Target |
|---|---|
| **MPEG-1** | about 1.5 Mbps, Video CD; audio Layer III = MP3 |
| **MPEG-2** | DVD, digital TV |
| **MPEG-4** | internet and mobile video, objects |
| **MPEG-7** | describing content for search (not compression) |
| **MPEG-21** | framework for delivery and rights |

### H.261

ITU-T standard for video conferencing over ISDN at **p × 64 kbps** (p = 1 to 30). Formats **CIF (352 × 288)** and **QCIF (176 × 144)**. Uses **I and P frames only** (no B frames, to keep delay low), DCT, motion compensation and Huffman coding.

| | JPEG | MPEG | H.261 |
|---|---|---|---|
| For | still image | stored/broadcast video | live conferencing |
| Uses time redundancy | no | yes | yes |
| Frame types | — | I, P, B | I, P |

<a id="u02-t-capture"></a>
## 2.9 Transmission of video signals and capture 🟢

**Signal types:** **composite** (all on one wire, lowest quality), **S-video** (brightness and colour separate), **component** (three signals, best analog), **HDMI/SDI** (digital).

![Fig 2.11: Video capture](assets/02_video_capture.png)

*Fig 2.11: Camera to file.*

<a id="u02-t-animation"></a>
## 2.10 Computer-based animation 🟠

> **Animation:** the illusion of motion made by showing slightly different pictures quickly.

![Fig 2.12: Animation pipeline](assets/02_animation.png)

*Fig 2.12: From story to finished clip.*

**Types:** 2D, 3D; **key-frame** (computer fills the in-betweens: **tweening**), **path**, **cel**, **morphing** (one shape into another), **motion capture**, **kinematics**.

---

## 15-mark answer skeletons

1. **JPEG:** need → Fig 2.9 → each step → modes → merits.
2. **Audio digitisation and MIDI:** Fig 2.4 → Nyquist → quantisation → numerical → MIDI table.
3. **MPEG:** redundancy → I, P, B → motion compensation → standards → H.261 comparison.

## Likely MCQs

1. Nyquist rate for 4 kHz speech: **8 kHz**.
2. MIDI has **16** channels.
3. JPEG block size: **8 × 8**.
4. Lossy step of JPEG: **quantisation**.
5. H.261 bit rate: **p × 64 kbps**.

## Quick quiz

1. Size of 10 s mono audio, 8 kHz, 8 bit?
2. Why convert RGB to YCbCr?
3. Difference between P and B frames?
4. What is UTF-8?

<details><summary>Check your answers</summary>

1. 8000 × 1 × 1 × 10 = 80,000 bytes.
2. Colour can be reduced more than brightness without visible loss.
3. P uses an earlier frame; B uses earlier and later frames.
4. A variable-length (1 to 4 byte) Unicode encoding.

</details>


---

<a id="u03-start"></a>

# Unit 3 · Synchronization, Storage Models and Access Techniques

[⬅ Unit 2](#u02-start) · [README](#readme-start) · [Next: Unit 4 ➡](#u04-start)

**Syllabus (8 L):** temporal relationships, synchronisation accuracy factors, quality of service, magnetic and optical media, traditional and multimedia file systems, devices (CD-ROM, DVD, scanner, CCD).

🔴 **Synchronisation and QoS are the theory favourites.**

| Topic | Tier |
|---|---|
| [3.1 Temporal relationships](#u03-t-temporal) | 🔴 |
| [3.2 Synchronisation accuracy](#u03-t-sync) | 🔴 |
| [3.3 Quality of service](#u03-t-qos) | 🔴 |
| [3.4 Magnetic and optical media](#u03-t-media) | 🟠 |
| [3.5 File systems](#u03-t-fs) | 🔴 |
| [3.6 Devices](#u03-t-devices) | 🟠 |

## Memory map

![Fig 3.1: Unit 3 memory map](assets/03_mindmap.png)

*Fig 3.1: Unit 3 memory map.*

---

<a id="u03-t-temporal"></a>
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

<a id="u03-t-sync"></a>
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

<a id="u03-t-qos"></a>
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

<a id="u03-t-media"></a>
## 3.4 Magnetic and optical media 🟠

![Fig 3.5: Disk geometry](assets/03_disk.png)

*Fig 3.5: Track, sector, spindle. Same tracks on all platters = a **cylinder**.*

**Access time = seek time + rotational latency + transfer time.** Average latency = half a turn: at 7200 rpm = **4.17 ms**.

**Magnetic:** hard disk, tape. Read/write, large, cheap.
**Optical:** read by laser using **pits and lands**. **CLV** (constant linear velocity) vs **CAV** (constant angular velocity).

![Fig 3.6: CD, DVD, Blu-ray](assets/03_optical.png)

*Fig 3.6: Shorter wavelength → smaller pits → more data.*

<a id="u03-t-fs"></a>
## 3.5 File systems: traditional vs multimedia 🔴

![Fig 3.7: Comparison](assets/03_fs.png)

*Fig 3.7: The key difference is **deadlines**.*

**Multimedia file system ideas**
- **Placement:** contiguous (fast, fragments), scattered, or constrained; **striping** across disks (RAID).
- **Disk scheduling:** **EDF** (earliest deadline first), **SCAN-EDF**, **group sweeping**.
- **Admission control:** accept a new stream only if all deadlines can still be met.
- **Buffering** and read-ahead; large block sizes.
- Traditional file systems (FAT, NTFS, ext4) aim at fairness and reliability.

<a id="u03-t-devices"></a>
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


---

<a id="u04-start"></a>

# Unit 4 · Image and Video Database, Document Architecture and Content Management

[⬅ Unit 3](#u03-start) · [README](#readme-start) · [Next: Unit 5 ➡](#u05-start)

**Syllabus (17 L, the biggest unit):** image representation and segmentation, similarity retrieval by colour, shape, texture; k-d, R and quad trees; QBIC, Virage; video content, querying, segmentation, indexing; content design; hypertext, ODA, MHEG, SGML, DTD, HTML.

🔴🔴 **Expect at least one full long question from this unit.**

| Topic | Tier |
|---|---|
| [4.1 Image representation and segmentation](#u04-t-segment) | 🔴 |
| [4.2 Similarity-based retrieval](#u04-t-retrieval) | 🔴 |
| [4.3 Indexing: k-d, R and quad trees](#u04-t-index) | 🔴 |
| [4.4 Case studies: QBIC and Virage](#u04-t-qbic) | 🟠 |
| [4.5 Video segmentation and querying](#u04-t-video) | 🔴 |
| [4.6 Content design](#u04-t-design) | 🟠 |
| [4.7 Hypertext](#u04-t-hyper) | 🟠 |
| [4.8 ODA and MHEG](#u04-t-oda) | 🔴 |
| [4.9 SGML, DTD and HTML](#u04-t-sgml) | 🔴 |

## Memory map

![Fig 4.1: Unit 4 memory map](assets/04_mindmap.png)

*Fig 4.1: Unit 4 memory map.*

---

<a id="u04-t-segment"></a>
## 4.1 Image representation and segmentation 🔴

**Representation levels:** raw **pixels** → **features** (colour, texture, shape) → **objects** and spatial relations → **semantics** (meaning), plus **metadata** (date, author, keywords). The difference between low-level features and human meaning is the **semantic gap**.

> **Segmentation:** *dividing an image into regions that are meaningful or similar.*

![Fig 4.2: Segmentation methods](assets/04_segmentation.png)

*Fig 4.2: Four families.*

<a id="u04-t-retrieval"></a>
## 4.2 Similarity-based retrieval: colour, shape, texture 🔴

> **Content-based image retrieval (CBIR):** *finding images by their visual content instead of only by typed keywords.*

![Fig 4.3: CBIR flow](assets/04_cbir.png)

*Fig 4.3: **Draw this** for retrieval questions.*

| Feature | How described | Good for |
|---|---|---|
| **Colour** | colour histogram, colour moments | sunsets, flags |
| **Texture** | co-occurrence matrix (contrast, energy), Tamura features, wavelets | cloth, grass, brick |
| **Shape** | area, perimeter, moments, chain code, Fourier descriptors | logos, objects |

**Similarity measures:** Euclidean distance d = √Σ(aᵢ − bᵢ)²; **histogram intersection** = Σ min(hᵢ, gᵢ).

**Example:** query histogram (0.5, 0.3, 0.2), image (0.4, 0.4, 0.2): intersection = 0.4 + 0.3 + 0.2 = **0.9** (90 % similar).

<a id="u04-t-index"></a>
## 4.3 Indexing methods 🔴

Searching every image is slow, so feature vectors are indexed in a tree.

![Fig 4.4: k-d tree](assets/04_kdtree.png)

*Fig 4.4: Points A(50,50), B(25,40), C(75,30), D(35,80), E(80,70) inserted in that order.*

> **k-d tree:** a binary tree that splits k-dimensional space, taking one dimension per level (x, then y, then x …).

**How insertion works:** compare x at level 0, y at level 1, x at level 2. Smaller goes left, larger goes right.

![Fig 4.5: Quad tree and R-tree](assets/04_quad_r.png)

*Fig 4.5: Quad tree cuts into four; R-tree groups into boxes.*

| Point | k-d tree | Quad tree | R-tree |
|---|---|---|---|
| Splits | one dimension at a time | 4 quadrants | minimum bounding rectangles |
| Children | 2 | 4 | many |
| Stores | points | regions or points | rectangles and regions |
| Balanced | not necessarily | no | yes (like a B-tree) |
| Disk friendly | poor | poor | good |

<a id="u04-t-qbic"></a>
## 4.4 Case studies: QBIC and Virage 🟠

| | **QBIC** | **Virage** |
|---|---|---|
| Full name / maker | Query By Image Content, IBM | Virage, Inc. |
| Query by | example image, sketch, colour percentages, texture | example image, with adjustable weights |
| Features | colour, texture, shape, layout | primitives: global colour, local colour, structure, texture |
| Special | used by the Hermitage Museum website | open framework: developers add their own primitives |

<a id="u04-t-video"></a>
## 4.5 Video content, querying, segmentation and indexing 🔴

![Fig 4.6: Video hierarchy](assets/04_video.png)

*Fig 4.6: Video → scene → shot → frame.*

> **Video segmentation (shot boundary detection):** finding where one shot ends and the next begins.

| Transition | Meaning |
|---|---|
| Cut | sudden change |
| Fade | to or from black |
| Dissolve | one blends into next |
| Wipe | new frame slides over |

**Methods:** pixel difference, **histogram difference** between frames, edge change, motion vectors. A large difference = a cut.

**Indexing:** choose **key frames**, then index their colour, texture, motion, plus speech text, captions and annotations.

**Querying:** by keyword, example frame, motion ("car moving left"), or time.

<a id="u04-t-design"></a>
## 4.6 Content design and development 🟠

![Fig 4.7: Development steps](assets/04_authoring.png)

*Fig 4.7: Design before producing.*

**General design principles:** know the audience; keep it simple; consistency; clear navigation; chunk information; balance media (do not decorate for nothing); feedback to the user; accessibility (captions, alt text).

**Authoring metaphors:** timeline (Adobe Animate), icon/flowchart (Authorware), card/page (HyperCard).

<a id="u04-t-hyper"></a>
## 4.7 Hypertext 🟠

> **Hypertext:** text organised as **nodes** connected by **links**, so it can be read non-linearly. **Hypermedia** is the same with all media.

![Fig 4.8: Nodes and links](assets/04_hypertext.png)

*Fig 4.8: The reader chooses the path.*

**History words:** Vannevar Bush's *Memex* (1945); the term "hypertext" by **Ted Nelson**. **Problem:** getting "lost in hyperspace", fixed by maps, breadcrumbs and search.

<a id="u04-t-oda"></a>
## 4.8 Open Document Architecture and MHEG 🔴

> **ODA (ISO 8613):** *a standard for exchanging compound documents while keeping both their logical structure and their layout.*

![Fig 4.9: ODA](assets/04_oda.png)

*Fig 4.9: **Draw this**: profile, logical, layout, content.*

**Content architectures:** characters, raster graphics, geometric graphics. **Exchange:** formatted form, processable form, formatted processable form.

> **MHEG (Multimedia and Hypermedia information coding Experts Group; ISO 13522):** *a standard for coding multimedia and hypermedia presentations as interchangeable objects that run in real time on different machines.*

**MHEG object classes:** content, composite, action, link, script, descriptor, container. **MHEG-5** was used for interactive digital TV (e.g. UK Freeview).

<a id="u04-t-sgml"></a>
## 4.9 SGML, DTD and HTML 🔴

> **SGML (Standard Generalized Markup Language, ISO 8879:1986):** *a meta-language for defining markup languages.*

> **DTD (Document Type Definition):** *the rule book stating which elements and attributes a type of document may have and how they nest.*

![Fig 4.10: SGML processing](assets/04_sgml.png)

*Fig 4.10: DTD checks the document.*

```
<!ELEMENT memo (to, from, body)>
<!ELEMENT to   (#PCDATA)>
<!ELEMENT from (#PCDATA)>
<!ELEMENT body (#PCDATA)>
```

**HTML** (HyperText Markup Language) is the markup language of the web; versions up to 4 were defined as SGML applications, HTML5 has its own parsing rules.

```
<html>
  <head><title>My page</title></head>
  <body><h1>Hello</h1><img src="a.jpg" alt="a picture"><a href="next.html">Next</a></body>
</html>
```

| | SGML | HTML | XML |
|---|---|---|---|
| Kind | meta-language | one fixed language | simplified SGML, meta-language |
| Tags | you define | fixed | you define |
| Purpose | large documentation | display web pages | carry data |

**Web publishing with HTML:** write content → mark up → style with CSS → add media → test → upload to a web server.

---

## 15-mark answer skeletons

1. **CBIR:** need → Fig 4.3 → colour, texture, shape → similarity → indexing → QBIC.
2. **Indexing trees:** k-d with an inserted example → quad → R → comparison table.
3. **Document standards:** ODA → MHEG → SGML/DTD → HTML, with figures.

## Likely MCQs

1. QBIC was developed by **IBM**.
2. Structure that uses bounding rectangles: **R-tree**.
3. A group of related shots: **scene**.
4. ODA is ISO **8613**.
5. DTD belongs to **SGML** (and XML).

## Quick quiz

1. What is the semantic gap?
2. Name three features used for similarity.
3. What is a key frame?
4. SGML vs HTML in one line.

<details><summary>Check your answers</summary>

1. Difference between low-level features and human meaning.
2. Colour, texture, shape.
3. A frame that represents a shot.
4. SGML defines languages; HTML is one such language.

</details>


---

<a id="u05-start"></a>

# Unit 5 · Multimedia Applications

[⬅ Unit 4](#u04-start) · [README](#readme-start)

**Syllabus (4 L):** interactive television, video-on-demand, video conferencing, educational and industrial applications, multimedia archives and digital libraries, media editors.

🟠 **Easy marks: draw the VoD or conferencing block diagram.**

## Memory map

![Fig 5.1: Unit 5 memory map](assets/05_mindmap.png)

*Fig 5.1: Unit 5 memory map.*

---

<a id="u05-t-itv"></a>
## 5.1 Interactive television 🟠

> **Interactive TV:** *television in which the viewer can send input and change what happens: choose, vote, shop, play.*

Needs a **return channel** (internet), a set-top box or smart TV, and interactive content. Examples: electronic programme guide, voting in shows, catch-up.

<a id="u05-t-vod"></a>
## 5.2 Video on demand (VoD) 🔴

> **VoD:** *a service that lets a user watch any video at any time, with controls like a player.*

![Fig 5.2: VoD system](assets/05_vod.png)

*Fig 5.2: **Draw this**.*

| Type | Meaning |
|---|---|
| **True VoD** | own stream per user; full pause and seek |
| **Near VoD** | same movie started every few minutes; limited control |

**Issues:** server bandwidth, storage, admission control, network jitter; solved by **buffering**, **CDNs** and **adaptive bitrate streaming** (HLS, DASH). Examples: YouTube, Netflix, Hotstar.

<a id="u05-t-conference"></a>
## 5.3 Video conferencing 🔴

> **Video conferencing:** *real-time two-way audio and video between people at different places.*

![Fig 5.3: Multipoint conference](assets/05_conference.png)

*Fig 5.3: The **MCU** (Multipoint Control Unit) joins many sites.*

**Parts:** camera, microphone, speaker, display, **codec**, network, MCU. **Point-to-point** or **multipoint**.

**Standards:** **H.320** (ISDN), **H.323** (packet networks), **SIP** (call set-up), video codecs H.261 / H.264, audio G.711.

**Need:** low delay (below about 150 ms one way), echo cancellation, lip sync.

<a id="u05-t-edu"></a>
## 5.4 Educational and industrial applications 🟠

| Education | Industry |
|---|---|
| e-learning, recorded and live classes | employee training and safety drills |
| computer-based training with quizzes | product design and CAD visualisation |
| virtual labs and simulations | remote maintenance with AR |
| educational games | marketing kiosks and demos |

Also **medicine** (telemedicine, surgery simulation).

<a id="u05-t-library"></a>
## 5.5 Multimedia archives and digital libraries 🟠

> **Digital library:** *an organised, searchable collection of digital objects with services to find, access and preserve them.* An **archive** focuses on long-term preservation.

**Needs:** digitisation, **metadata** (e.g. **Dublin Core**), indexing and search, access rights, preservation (format migration). Examples: National Digital Library of India, Internet Archive.

<a id="u05-t-editors"></a>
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


---

<a id="u99-start"></a>

# 99 · Last-Minute Revision (1 block per unit)

[⬅ README](#readme-start)

## Unit 1 · Introduction 🟠
- **Multimedia:** computer-controlled, integrated, digital, interactive.
- **Discrete:** text, image. **Continuous:** audio, video.

## Unit 2 · Media 🔴
- **Nyquist:** fs ≥ 2 fmax. **SNR** ≈ 6.02n + 1.76 dB.
- **Audio bytes** = rate × bits/8 × channels × seconds.
- **Image bytes** = w × h × bpp/8. **Video rate** = w × h × bpp × fps.
- **MIDI:** instructions, 16 channels, 31.25 kbps.
- **JPEG:** YCbCr → subsample → 8×8 → DCT → quantise → zig-zag → RLE/DPCM → Huffman.
- **MPEG:** I, P, B; motion compensation. **H.261:** p × 64 kbps, CIF/QCIF, I and P.

## Unit 3 · Sync and storage 🔴
- **Allen:** before, meets, overlaps, during, starts, finishes, equals.
- **Skew** (between streams), **jitter** (within). Lip sync ±80 ms.
- **QoS:** throughput, delay, jitter, loss.
- **Access time** = seek + latency + transfer. CD 700 MB, DVD 4.7 GB, BD 25 GB.
- **MM file system:** deadlines, EDF, admission control.

## Unit 4 · Databases and documents 🔴
- **CBIR:** colour histogram, texture, shape.
- **Trees:** k-d (alternate axes), quad (4 quadrants), R (bounding boxes).
- **QBIC** (IBM), **Virage**.
- **Video:** scene, shot, key frame; cut, fade, dissolve, wipe.
- **ODA** ISO 8613 · **MHEG** ISO 13522 · **SGML** ISO 8879 · **DTD** rules.

## Unit 5 · Applications 🟠
- True vs near VoD; MCU; H.320 / H.323 / SIP; Dublin Core.

## Rapid one-markers

| Question | Answer |
|---|---|
| Lossy step in JPEG | quantisation |
| PAL frame rate | 25 fps |
| Unicode encoding compatible with ASCII | UTF-8 |
| CCD | Charge Coupled Device |
| Term "hypertext" | Ted Nelson |


---

<a id="uPr-start"></a>

# Practice Paper · Multimedia Systems (70 marks, 3 hours)

[⬅ README](#readme-start)

⚠️ **Note:** this is a **practice paper made for these notes**. It is **not** a past MAKAUT paper.

## Group A (1 × 10, answer any ten)

| # | Question | Answer |
|---|---|---|
| 1 | Give one continuous medium. | Audio |
| 2 | Nyquist rate for a 10 kHz signal? | 20 kHz |
| 3 | Expand MIDI. | Musical Instrument Digital Interface |
| 4 | Block size used by JPEG? | 8 × 8 |
| 5 | Which MPEG frame uses both past and future frames? | B frame |
| 6 | What is jitter? | Variation in delay |
| 7 | Capacity of a single-layer DVD? | 4.7 GB |
| 8 | Expand QBIC. | Query By Image Content |
| 9 | Tree that splits space into four parts? | Quad tree |
| 10 | Expand DTD. | Document Type Definition |
| 11 | Device that connects many conference sites? | MCU |
| 12 | Colour model used in printing? | CMYK |

## Group B (5 × 3, answer any three)

| # | Question | Where the answer is |
|---|---|---|
| 2 | Differentiate MIDI and digital audio. | [Unit 2](#u02-t-midi) |
| 3 | Calculate the size of 2 minutes of 44.1 kHz, 16-bit stereo audio. | [Unit 2](#u02-t-audio): 44,100 × 2 × 2 × 120 = 21,168,000 bytes ≈ 21.2 MB |
| 4 | Explain QoS parameters. | [Unit 3](#u03-t-qos) |
| 5 | Compare k-d tree and R-tree. | [Unit 4](#u04-t-index) |
| 6 | Explain video on demand. | [Unit 5](#u05-t-vod) |

## Group C (15 × 3, answer any three)

**7.** (a) Explain JPEG compression with a block diagram. [10] (b) Why is it lossy? [5]
*Pointers:* [2.7](#u02-t-jpeg).

**8.** (a) Explain I, P and B frames and motion compensation. [9] (b) Compare MPEG with H.261. [6]
*Pointers:* [2.8](#u02-t-mpeg).

**9.** (a) What is synchronisation? Explain temporal relationships. [8] (b) How do multimedia file systems differ from traditional ones? [7]
*Pointers:* [3.1](#u03-t-temporal), [3.5](#u03-t-fs).

**10.** (a) Explain content-based image retrieval using colour, shape and texture. [10] (b) Write a note on QBIC. [5]
*Pointers:* [4.2](#u04-t-retrieval), [4.4](#u04-t-qbic).

**11.** (a) Explain ODA. [7] (b) Explain SGML and DTD with an example. [8]
*Pointers:* [4.8](#u04-t-oda), [4.9](#u04-t-sgml).

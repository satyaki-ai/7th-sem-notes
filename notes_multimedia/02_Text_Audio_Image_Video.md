# Unit 2 · Text, Audio, Image and Video

[⬅ Unit 1](01_Introduction.md) · [README](README.md) · [Next: Unit 3 ➡](03_Synchronization_Storage.md)

**Syllabus (14 L):** text types, design, character sets, codes, Unicode, encryption; sound, digitising, sampling, quantisation, audio formats and tools, MIDI; image formats, colour, enhancement; analog and digital video, JPEG, MPEG, H.261, transmission, capture; computer animation.

🔴🔴 **The most numerical-friendly unit. Learn the formulas and the JPEG pipeline.**

| Topic | Tier |
|---|---|
| [2.1 Text](#t-text) | 🟠 |
| [2.2 Character sets, Unicode, encryption](#t-code) | 🟠 |
| [2.3 Sound and digitisation](#t-audio) | 🔴 |
| [2.4 Audio formats, tools, MIDI](#t-midi) | 🔴 |
| [2.5 Images, colour, enhancement](#t-image) | 🔴 |
| [2.6 Video basics](#t-video) | 🔴 |
| [2.7 JPEG](#t-jpeg) | 🔴 |
| [2.8 MPEG and H.261](#t-mpeg) | 🔴 |
| [2.9 Transmission and capture](#t-capture) | 🟢 |
| [2.10 Computer animation](#t-animation) | 🟠 |

## Memory map

![Fig 2.1: Unit 2 memory map](assets/02_mindmap.png)

*Fig 2.1: Unit 2 memory map.*

---

<a id="t-text"></a>
## 2.1 Text: types, ways to present, design 🟠

![Fig 2.2: Types of text](assets/02_text.png)

*Fig 2.2: Three types.*

**Ways to present text:** printed or static on screen, scrolling, animated (fly-in, typing), captions and subtitles, menus and buttons, hyperlinks.

![Fig 2.3: Text design words](assets/02_typography.png)

*Fig 2.3: Six words of typography.*

**Design tips:** short lines, few fonts (two), good contrast, readable size, consistent headings, white space.

<a id="t-code"></a>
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

<a id="t-audio"></a>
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

<a id="t-midi"></a>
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

<a id="t-image"></a>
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

<a id="t-video"></a>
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

<a id="t-jpeg"></a>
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

<a id="t-mpeg"></a>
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

<a id="t-capture"></a>
## 2.9 Transmission of video signals and capture 🟢

**Signal types:** **composite** (all on one wire, lowest quality), **S-video** (brightness and colour separate), **component** (three signals, best analog), **HDMI/SDI** (digital).

![Fig 2.11: Video capture](assets/02_video_capture.png)

*Fig 2.11: Camera to file.*

<a id="t-animation"></a>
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

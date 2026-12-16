# Unit 4 · Image and Video Database, Document Architecture and Content Management

[⬅ Unit 3](03_Synchronization_Storage.md) · [README](README.md) · [Next: Unit 5 ➡](05_Applications.md)

**Syllabus (17 L, the biggest unit):** image representation and segmentation, similarity retrieval by colour, shape, texture; k-d, R and quad trees; QBIC, Virage; video content, querying, segmentation, indexing; content design; hypertext, ODA, MHEG, SGML, DTD, HTML.

🔴🔴 **Expect at least one full long question from this unit.**

| Topic | Tier |
|---|---|
| [4.1 Image representation and segmentation](#t-segment) | 🔴 |
| [4.2 Similarity-based retrieval](#t-retrieval) | 🔴 |
| [4.3 Indexing: k-d, R and quad trees](#t-index) | 🔴 |
| [4.4 Case studies: QBIC and Virage](#t-qbic) | 🟠 |
| [4.5 Video segmentation and querying](#t-video) | 🔴 |
| [4.6 Content design](#t-design) | 🟠 |
| [4.7 Hypertext](#t-hyper) | 🟠 |
| [4.8 ODA and MHEG](#t-oda) | 🔴 |
| [4.9 SGML, DTD and HTML](#t-sgml) | 🔴 |

## Memory map

![Fig 4.1: Unit 4 memory map](assets/04_mindmap.png)

*Fig 4.1: Unit 4 memory map.*

---

<a id="t-segment"></a>
## 4.1 Image representation and segmentation 🔴

**Representation levels:** raw **pixels** → **features** (colour, texture, shape) → **objects** and spatial relations → **semantics** (meaning), plus **metadata** (date, author, keywords). The difference between low-level features and human meaning is the **semantic gap**.

> **Segmentation:** *dividing an image into regions that are meaningful or similar.*

![Fig 4.2: Segmentation methods](assets/04_segmentation.png)

*Fig 4.2: Four families.*

<a id="t-retrieval"></a>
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

<a id="t-index"></a>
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

<a id="t-qbic"></a>
## 4.4 Case studies: QBIC and Virage 🟠

| | **QBIC** | **Virage** |
|---|---|---|
| Full name / maker | Query By Image Content, IBM | Virage, Inc. |
| Query by | example image, sketch, colour percentages, texture | example image, with adjustable weights |
| Features | colour, texture, shape, layout | primitives: global colour, local colour, structure, texture |
| Special | used by the Hermitage Museum website | open framework: developers add their own primitives |

<a id="t-video"></a>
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

<a id="t-design"></a>
## 4.6 Content design and development 🟠

![Fig 4.7: Development steps](assets/04_authoring.png)

*Fig 4.7: Design before producing.*

**General design principles:** know the audience; keep it simple; consistency; clear navigation; chunk information; balance media (do not decorate for nothing); feedback to the user; accessibility (captions, alt text).

**Authoring metaphors:** timeline (Adobe Animate), icon/flowchart (Authorware), card/page (HyperCard).

<a id="t-hyper"></a>
## 4.7 Hypertext 🟠

> **Hypertext:** text organised as **nodes** connected by **links**, so it can be read non-linearly. **Hypermedia** is the same with all media.

![Fig 4.8: Nodes and links](assets/04_hypertext.png)

*Fig 4.8: The reader chooses the path.*

**History words:** Vannevar Bush's *Memex* (1945); the term "hypertext" by **Ted Nelson**. **Problem:** getting "lost in hyperspace", fixed by maps, breadcrumbs and search.

<a id="t-oda"></a>
## 4.8 Open Document Architecture and MHEG 🔴

> **ODA (ISO 8613):** *a standard for exchanging compound documents while keeping both their logical structure and their layout.*

![Fig 4.9: ODA](assets/04_oda.png)

*Fig 4.9: **Draw this**: profile, logical, layout, content.*

**Content architectures:** characters, raster graphics, geometric graphics. **Exchange:** formatted form, processable form, formatted processable form.

> **MHEG (Multimedia and Hypermedia information coding Experts Group; ISO 13522):** *a standard for coding multimedia and hypermedia presentations as interchangeable objects that run in real time on different machines.*

**MHEG object classes:** content, composite, action, link, script, descriptor, container. **MHEG-5** was used for interactive digital TV (e.g. UK Freeview).

<a id="t-sgml"></a>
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

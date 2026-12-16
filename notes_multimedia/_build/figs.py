import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "tools"))
from figkit import *
import numpy as np

setup(__file__)

share_chart("00_unit_marks_vs_hours", "Lecture hours by unit",
            ["1 Introduction", "2 Text, audio,\nimage, video", "3 Sync, storage,\ndevices", "4 Databases and\ndocuments", "5 Applications"],
            [("share of lecture hours (label = hours)", [2, 14, 8, 17, 4], "blue")])

# ---- Unit 1
mindmap("01_mindmap", "Multimedia", [
    ("Media", ["Text, image", "Audio, video", "Animation"]), ("Properties", ["Computer controlled", "Integrated", "Digital", "Interactive"]),
    ("Components", ["Capture, storage", "Processing", "Communication", "Presentation"]), ("Applications", ["Education, business", "Entertainment", "Health, industry"])])
flow("01_system", "A multimedia system", ["Capture: camera, mic, scanner", "Digitise and compress", "Store: disk, database",
     "Deliver over network", "Present: screen, speaker", "User interacts"], ncol=3)
cards("01_media_types", "Discrete and continuous media", [
    ("Discrete (time independent)", "Text, graphics, still images. Meaning does not depend on time."),
    ("Continuous (time dependent)", "Audio, video, animation. Timing is part of the meaning.")], ncol=2, ch=15)

# ---- Unit 2
mindmap("02_mindmap", "Text, audio,\nimage, video", [
    ("Text", ["Plain, formatted, hyper", "Typography", "ASCII, Unicode"]), ("Audio", ["Sample, quantise", "WAV, MP3, AAC", "MIDI"]),
    ("Image", ["Bitmap vs vector", "RGB, CMYK, HSV", "Enhancement"]), ("Video", ["Analog: PAL, NTSC", "Digital", "Capture, transmit"]),
    ("Compression", ["JPEG", "MPEG", "H.261"]), ("Animation", ["2D, 3D", "Keyframe, tween", "Morphing"])])
tree("02_text", "Text in multimedia", "Text", [
    ("Plain", ["Only characters", ".txt"]), ("Formatted", ["Fonts, size, colour", ".docx, .rtf"]),
    ("Hypertext", ["Clickable links", "HTML"])])
cards("02_typography", "Words used in text design", [
    ("Typeface / font", "A family of shapes / one size and style of it."), ("Serif / sans serif", "With or without small end strokes."),
    ("Leading", "Space between lines."), ("Kerning", "Space between particular letter pairs."),
    ("Tracking", "Spacing over a whole run of text."), ("Contrast", "Dark on light reads best.")], ch=13)
# sampling figure
fig, ax = plt.subplots(1, 3, figsize=(12, 3.4), dpi=110)
t = np.linspace(0, 1, 500); y = np.sin(2 * np.pi * 2 * t) * 3
ax[0].plot(t, y, color=C["blue"], lw=2); ax[0].set_title("1. Analog wave", fontweight="bold")
ts = np.linspace(0, 1, 17); ys = np.sin(2 * np.pi * 2 * ts) * 3
ax[1].plot(t, y, color="#bbbbbb"); ax[1].stem(ts, ys, linefmt=C["orange"], markerfmt="o", basefmt=" ")
ax[1].set_title("2. Sampling (time steps)", fontweight="bold")
ax[2].plot(t, y, color="#bbbbbb"); ax[2].step(ts, np.round(ys), where="mid", color=C["green"], lw=2)
ax[2].set_title("3. Quantisation (level steps)", fontweight="bold")
for a in ax:
    a.set_xticks([]); a.set_yticks(range(-3, 4)); a.set_yticklabels([]); a.grid(axis="y", color="#eeeeee")
    for s in ("top", "right"): a.spines[s].set_visible(False)
fig.tight_layout()
save(fig, "02_sampling")
flow("02_adc", "Digitising sound", ["Microphone: sound to voltage", "Low-pass filter (anti-aliasing)", "Sample", "Quantise", "Encode to bits (and compress)"],
     ncol=5, bh=12, fs=10)
stack("02_audio_formats", "Audio formats", [
    ("WAV / AIFF", "uncompressed PCM, big, best for editing"), ("FLAC", "lossless compression, about half size"),
    ("MP3", "lossy, MPEG-1 Audio Layer III"), ("AAC", "lossy, better than MP3 at same rate"), ("MIDI", "not sound: instructions of notes, very tiny")], lh=6)
compare("02_bitmap_vector", "Bitmap vs vector images", [
    ("Bitmap (raster)", ["Grid of pixels", "Blurs when enlarged", "Big files", "Photos", "BMP, JPEG, PNG, GIF"]),
    ("Vector", ["Shapes and maths", "Sharp at any size", "Small files", "Logos, drawings", "SVG, AI, EPS"])],
    labels=["Made of", "Zoom", "Size", "Best for", "Formats"])
cards("02_colour", "Colour models", [
    ("RGB", "Additive: Red, Green, Blue light.", "screens"), ("CMYK", "Subtractive: Cyan, Magenta, Yellow, Black ink.", "printing"),
    ("HSV / HSI", "Hue, Saturation, Value: how people describe colour.", "editing"), ("YUV / YCbCr", "Brightness plus two colour differences.", "TV, JPEG, MPEG")], ncol=4, ch=20)
flow("02_jpeg", "JPEG compression pipeline", ["RGB to YCbCr", "Chroma subsampling (4:2:0)", "Split into 8 x 8 blocks", "DCT on each block",
     "Quantise (the lossy step)", "Zig-zag scan", "Run-length + DPCM", "Huffman coding"], ncol=4,
     note="Mnemonic: Cats Sit By Dirty Queens; Zebras Run Home")
blocks("02_gop", "MPEG group of pictures", 30, {
    "i1": (2, 8, 11, 10, "I", "red"), "b1": (16, 8, 11, 10, "B", "grey"), "b2": (30, 8, 11, 10, "B", "grey"), "p1": (44, 8, 11, 10, "P", "blue"),
    "b3": (58, 8, 11, 10, "B", "grey"), "b4": (72, 8, 11, 10, "B", "grey"), "p2": (86, 8, 11, 10, "P", "blue")},
    note="I = complete picture · P = predicted from earlier I or P · B = predicted from both sides", fs=14)
flow("02_video_capture", "Video capture", ["Camera / analog source", "Capture card: digitise", "Compress (codec)", "Store in container (MP4, AVI)", "Edit and transmit"],
     ncol=5, bh=12, fs=10)
cycle("02_animation", "Computer animation production", ["Script and storyboard", "Model and design", "Key frames", "In-between (tween)", "Render", "Composite and add sound"])

# ---- Unit 3
mindmap("03_mindmap", "Sync, storage,\ndevices", [
    ("Temporal relations", ["Before, meets", "Overlaps, during", "Starts, finishes, equals"]), ("Sync factors", ["Skew, jitter", "Lip sync 80 ms"]),
    ("QoS", ["Delay, jitter", "Loss, throughput"]), ("Media", ["Magnetic", "Optical"]),
    ("File systems", ["Traditional", "Multimedia: real time"]), ("Devices", ["CD, DVD", "Scanner, CCD"])])
def allen(name):
    fig, ax = canvas(70)
    heading(ax, 70, "Temporal relationships between two media (Allen's 7 basic relations)")
    rows = [("A before B", (20, 22), (52, 30)), ("A meets B", (20, 30), (50, 32)), ("A overlaps B", (20, 36), (44, 38)),
            ("A during B", (34, 20), (26, 40)), ("A starts B", (26, 22), (26, 44)), ("A finishes B", (46, 22), (24, 44)),
            ("A equals B", (28, 40), (28, 40))]
    y = 58
    for lab, (ax0, aw), (bx0, bw) in rows:
        text(ax, 10, y, lab, fs=11, bold=True)
        rect(ax, ax0 + 2, y + 0.3, aw, 3, fill="blue", rad=0.3); text(ax, ax0 + 2 + aw / 2, y + 1.8, "A", fs=9)
        rect(ax, bx0 + 2, y - 3.3, bw, 3, fill="orange", rad=0.3); text(ax, bx0 + 2 + bw / 2, y - 1.8, "B", fs=9)
        y -= 8.4
    arrow(ax, (22, 2), (96, 2)); text(ax, 97, 3.5, "time", fs=9)
    save(fig, name)
allen("03_allen")
stack("03_sync_layers", "Synchronisation reference model", [
    ("Specification", "author describes what plays when"), ("Object", "schedules whole objects (video, caption, image)"),
    ("Stream", "keeps streams aligned (audio with video)"), ("Media", "handles single units (LDUs) from a device")], lh=7)
stack("03_qos", "QoS at different layers", [
    ("User", "picture and sound quality as felt"), ("Application", "frame rate, resolution, sampling rate"),
    ("System", "CPU time, buffers, scheduling"), ("Network", "bandwidth, delay, jitter, packet loss")], lh=7)
fig, ax = plt.subplots(figsize=(6.4, 6.4), dpi=110)
ax.set_xlim(-11, 11); ax.set_ylim(-11, 11); ax.set_aspect("equal"); ax.axis("off")
from matplotlib.patches import Wedge
ax.add_patch(plt.Circle((0, 0), 10, fc="#eeeeee", ec="#555555"))
for r in (8.5, 6.8, 5.1, 3.4):
    ax.add_patch(plt.Circle((0, 0), r, fill=False, ec="#999999"))
ax.add_patch(Wedge((0, 0), 8.5, 30, 70, width=1.7, fc=T["orange"], ec=C["orange"]))
ax.add_patch(plt.Circle((0, 0), 1.6, fc="white", ec="#555555"))
for a in range(0, 360, 45):
    ax.plot([1.6 * np.cos(np.radians(a)), 10 * np.cos(np.radians(a))], [1.6 * np.sin(np.radians(a)), 10 * np.sin(np.radians(a))], color="#bbbbbb", lw=0.8)
ax.annotate("sector", (4.9, 5.7), (6, 10), arrowprops=dict(arrowstyle="->"), fontsize=11)
ax.annotate("track (ring)", (-6.8, 0.5), (-11, 9), arrowprops=dict(arrowstyle="->"), fontsize=11)
ax.annotate("spindle", (0, 0), (-9, -10.5), arrowprops=dict(arrowstyle="->"), fontsize=11)
ax.set_title("Magnetic disk surface", fontweight="bold")
save(fig, "03_disk")
compare("03_fs", "Traditional vs multimedia file system", [
    ("Traditional", ["Small files, mostly", "Best effort", "Fairness, throughput", "No deadlines", "FCFS, SCAN"]),
    ("Multimedia", ["Very large files", "Real-time guarantee", "Admission control", "Deadlines per block", "EDF, SCAN-EDF"])],
    labels=["Files", "Service", "Goal", "Timing", "Scheduling"])
compare("03_optical", "Optical discs", [
    ("CD", ["about 700 MB", "780 nm infrared", "150 KB/s at 1x"]), ("DVD", ["4.7 GB (8.5 dual)", "650 nm red", "1.39 MB/s at 1x"]),
    ("Blu-ray", ["25 GB (50 dual)", "405 nm blue-violet", "4.5 MB/s at 1x"])], labels=["Capacity", "Laser", "Speed"])
flow("03_ccd", "How a CCD captures an image", ["Light hits photosites", "Each collects electric charge", "Charges are shifted row by row", "Amplifier converts to voltage", "ADC gives pixel numbers"],
     ncol=5, bh=12, fs=10)

# ---- Unit 4
mindmap("04_mindmap", "Databases and\ndocuments", [
    ("Representation", ["Pixels, features", "Metadata"]), ("Segmentation", ["Threshold, edge", "Region, cluster"]),
    ("Retrieval", ["Colour, shape", "Texture", "Similarity"]), ("Indexing", ["k-d tree", "R-tree, quad tree"]),
    ("Video", ["Shot, scene", "Key frames"]), ("Documents", ["ODA, MHEG", "SGML, DTD", "HTML, hypertext"])])
flow("04_cbir", "Content-based image retrieval (CBIR)", ["User gives an example image", "Extract colour, texture, shape features",
     "Compare with stored feature vectors", "Rank by similarity", "Show best matches; user gives feedback"], ncol=5, bh=13, fs=10)
tree("04_segmentation", "Image segmentation methods", "Segmentation", [
    ("Thresholding", ["Split by grey level", "Otsu method"]), ("Edge based", ["Find boundaries", "Sobel, Canny"]),
    ("Region based", ["Region growing", "Split and merge"]), ("Clustering", ["Group similar pixels", "k-means"])])
def kdtree(name):
    fig, ax = plt.subplots(1, 2, figsize=(11, 4.6), dpi=110)
    pts = {"A": (50, 50), "B": (25, 40), "C": (75, 30), "D": (35, 80), "E": (80, 70)}
    a = ax[0]; a.set_xlim(0, 100); a.set_ylim(0, 100); a.set_title("Points and splits", fontweight="bold")
    for k, (x, y) in pts.items():
        a.plot(x, y, "o", color=C["ink"]); a.text(x + 2, y + 2, f"{k}({x},{y})", fontsize=10)
    a.plot([50, 50], [0, 100], color=C["red"], lw=2); a.plot([0, 50], [40, 40], color=C["blue"], lw=2)
    a.plot([50, 100], [30, 30], color=C["blue"], lw=2)
    b = ax[1]; b.set_xlim(0, 100); b.set_ylim(0, 100); b.axis("off"); b.set_title("k-d tree", fontweight="bold")
    pos = {"A": (50, 88), "B": (25, 58), "C": (75, 58), "D": (38, 25), "E": (88, 25)}
    for p, q in [("A", "B"), ("A", "C"), ("B", "D"), ("C", "E")]:
        b.plot([pos[p][0], pos[q][0]], [pos[p][1], pos[q][1]], color="#888888", zorder=1)
    for k, (x, y) in pos.items():
        b.text(x, y, k, ha="center", va="center", fontsize=13, bbox=dict(boxstyle="circle", fc=T["blue"], ec=C["blue"]), zorder=2)
    b.text(2, 88, "split on x", color=C["red"]); b.text(2, 58, "split on y", color=C["blue"]); b.text(2, 25, "split on x", color=C["red"])
    save(fig, name)
kdtree("04_kdtree")
def quad(name):
    fig, ax = plt.subplots(1, 2, figsize=(10, 4.6), dpi=110)
    a = ax[0]; a.set_xlim(0, 8); a.set_ylim(0, 8); a.set_aspect("equal"); a.set_xticks([]); a.set_yticks([]); a.set_title("Quad tree: split until uniform", fontweight="bold")
    for x, y, w in [(0, 4, 4), (0, 0, 4), (4, 0, 4)]:
        a.add_patch(Rectangle((x, y), w, w, fill=False))
    for x, y in [(4, 4), (6, 4), (4, 6), (6, 6)]:
        a.add_patch(Rectangle((x, y), 2, 2, fill=(x == 6 and y == 6), fc=C["orange"], ec="black"))
    b = ax[1]; b.set_xlim(0, 100); b.set_ylim(0, 100); b.set_title("R-tree: nested bounding boxes", fontweight="bold"); b.set_xticks([]); b.set_yticks([])
    for x, y, w, h, c, lab in [(5, 45, 45, 48, "blue", "R1"), (52, 6, 44, 45, "green", "R2")]:
        b.add_patch(Rectangle((x, y), w, h, fill=False, ec=C[c], lw=2.5, ls="--")); b.text(x + 2, y + h - 6, lab, color=C[c], fontweight="bold")
    for x, y, w, h in [(10, 52, 15, 14), (28, 65, 17, 20), (57, 12, 14, 18), (76, 28, 15, 14)]:
        b.add_patch(Rectangle((x, y), w, h, fc=T["grey"], ec="#555555"))
    save(fig, name)
from matplotlib.patches import Rectangle
quad("04_quad_r")
tree("04_video", "Structure of a video", "Video", [
    ("Scene 1", ["Shot 1 → key frame", "Shot 2 → key frame"]), ("Scene 2", ["Shot 3 → key frame", "Shot 4 → key frame"])],
    note="A shot is one unbroken camera take. A scene is a group of related shots.")
flow("04_authoring", "Content design and development", ["Define goal and audience", "Plan content and storyboard", "Design navigation and layout",
     "Produce media", "Integrate with authoring tool", "Test with users", "Publish and maintain"], ncol=4,
     note="Principles: simple, consistent, readable, easy navigation, feedback, accessibility")
tree("04_hypertext", "Hypertext: nodes and links", "Home page", [
    ("Node: About", ["link to Team", "link back"]), ("Node: Courses", ["link to Unit 1", "link to Unit 2"]), ("Node: Contact", ["link to Map"])])
blocks("04_oda", "Open Document Architecture (ODA)", 40, {
    "d": (38, 28, 24, 7, "ODA document", "grey"), "p": (3, 14, 24, 8, "Document profile\n(title, author)", "violet"),
    "l": (38, 14, 24, 8, "Logical structure\nchapter, section, para", "blue"), "y": (73, 14, 24, 8, "Layout structure\npage, frame, block", "orange"),
    "c": (38, 2, 24, 7, "Content portions", "green")}, [("d", "p"), ("d", "l"), ("d", "y"), ("l", "c")])
flow("04_sgml", "SGML processing", ["DTD defines allowed tags", "Author writes marked-up document", "Parser validates against DTD", "Style rules format it", "Screen or print"],
     ncol=5, bh=12, fs=10)

# ---- Unit 5
mindmap("05_mindmap", "Multimedia\napplications", [
    ("TV", ["Interactive TV", "Video on demand"]), ("Meet", ["Video conferencing", "Codec, MCU"]), ("Learn", ["CBT, e-learning", "Simulation"]),
    ("Industry", ["Training, design", "Telemedicine"]), ("Keep", ["Archives", "Digital library"]), ("Edit", ["Image, audio", "Video, authoring"])])
blocks("05_vod", "Video on demand system", 40, {
    "s": (3, 15, 20, 10, "Video server\n(storage, admission\ncontrol)", "orange"), "n": (35, 15, 22, 10, "Distribution network\nCDN, broadband", "grey"),
    "t": (70, 15, 16, 10, "Set-top box /\nplayer (buffer)", "blue"), "v": (90, 15, 9, 10, "TV", "green")},
    [("s", "n"), ("n", "t"), ("t", "v")], note="The user's play / pause / seek commands travel back to the server.")
blocks("05_conference", "Multipoint video conferencing", 44, {
    "m": (38, 18, 24, 10, "MCU\n(mixes and\nforwards streams)", "orange"),
    "a": (3, 30, 22, 8, "Site A: camera,\nmic, codec", "blue"), "b": (75, 30, 22, 8, "Site B", "blue"),
    "c": (3, 6, 22, 8, "Site C", "blue"), "d": (75, 6, 22, 8, "Site D", "blue")},
    [("a", "m", None, {"both": True}), ("b", "m", None, {"both": True}), ("c", "m", None, {"both": True}), ("d", "m", None, {"both": True})])
print("multimedia figures done")

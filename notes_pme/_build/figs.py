import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "tools"))
from figkit import *

setup(__file__)

share_chart("00_unit_marks_vs_hours", "Marks in 2024-25 vs lecture hours",
            ["1 Entre-\npreneurship", "2 Ideas &\nmotivation", "3 Support &\nfunding", "4 Project\nplanning",
             "5 Scheduling", "6 Monitoring\n& cases"],
            [("share of marks (label = marks)", [23, 32, 17, 34, 6, 0], "orange"),
             ("share of lecture hours (label = hours)", [4, 6, 10, 8, 6, 6], "blue")])

# ---- Unit 1
mindmap("01_mindmap", "Entrepreneur-\nship", [
    ("Meaning", ["Spot opportunity", "Take risk", "Organise resources", "Create value"]),
    ("Contribution", ["Jobs", "National income", "Exports", "Balanced growth"]),
    ("Risk", ["Market, finance", "Technology, legal", "Avoid / reduce", "Transfer / accept"]),
    ("Innovation", ["Product, process", "Position, paradigm", "Challenges", "5-6 steps"]),
    ("Thinking", ["Divergent: many ideas", "Convergent: best one"]),
    ("Qualities", ["Need to achieve", "Risk taking", "Self-confidence", "Leadership"])])
flow("01_process", "The entrepreneurial process", ["Spot a problem or gap", "Turn it into an idea",
     "Test if it is feasible", "Write a business plan", "Arrange money and team", "Launch the venture",
     "Manage and grow", "Harvest (exit or expand)"])
cards("01_risks", "Risk and how to mitigate it", [
    ("Market risk", "Customers may not buy.", "Fix: survey, MVP, pilot"),
    ("Financial risk", "Cash may run out.", "Fix: budget, staged funding"),
    ("Technology risk", "Product may not work or gets outdated.", "Fix: prototype, R&D"),
    ("Operational risk", "Supply or process fails.", "Fix: backup suppliers"),
    ("Legal risk", "Licence, tax or IP trouble.", "Fix: patents, compliance"),
    ("People risk", "Key member leaves.", "Fix: ESOPs, shared know-how")])
flow("01_innovation_steps", "Steps of innovation management", ["Search: scan for ideas and needs",
     "Generate and collect ideas", "Screen and select the best", "Develop and prototype",
     "Implement and launch", "Capture value and learn"], ncol=3,
     note="Mnemonic: Some Good Students Do Improve Continuously", bh=10)
cycle("01_ims", "Idea Management System (a loop)", ["Capture ideas", "Discuss and improve", "Evaluate and score",
      "Select and fund", "Implement", "Reward and feedback"], center="IMS")
blocks("01_diverge_converge", "Divergent then convergent thinking (the diamond)", 24, {
    "p": (2, 4, 16, 11, "One problem", "grey"), "d": (24, 4, 24, 11, "DIVERGE\nmany ideas, no judging\n(quantity, variety)", "blue"),
    "c": (54, 4, 24, 11, "CONVERGE\ncompare, filter, rank\n(one workable answer)", "orange"),
    "s": (84, 4, 14, 11, "One solution", "green")}, [("p", "d"), ("d", "c"), ("c", "s")])
cards("01_qualities", "Qualities of a prospective entrepreneur", [
    ("Vision", "Sees the future opportunity clearly."), ("Initiative", "Acts first without being told."),
    ("Risk taking", "Takes calculated, not blind, risks."), ("Innovation", "Finds new and better ways."),
    ("Self-confidence", "Believes in own decisions."), ("Achievement drive", "Wants to do it better each time."),
    ("Persistence", "Does not quit after failure."), ("Leadership", "Builds and motivates a team."),
    ("Decision making", "Decides in time with limited data.")], ch=13,
    note="Mnemonic: VIRIS APLD = Vision, Initiative, Risk, Innovation, Self-confidence, Achievement, Persistence, Leadership, Decision")

# ---- Unit 2
mindmap("02_mindmap", "Ideas and\nmotivation", [
    ("Advantage", ["Cost leadership", "Differentiation", "Focus", "VRIO test"]),
    ("Market", ["Segmentation", "Blue vs red ocean", "Five forces", "Size, growth"]),
    ("Demand-supply", ["Demand forecast", "Supply gap", "Price, elasticity"]),
    ("Design thinking", ["Empathise, define", "Ideate", "Prototype, test"]),
    ("TRIZ", ["Altshuller", "Contradictions", "40 principles"]),
    ("Motivation", ["McClelland", "nAch, nAff, nPow", "Harvesting"])])
compare("02_blue_red", "Red ocean vs Blue ocean", [
    ("Red ocean", ["Existing market space", "Beat the competition", "Fight for existing demand",
                   "Trade off value against cost", "Example: one more food app"]),
    ("Blue ocean", ["New, uncontested space", "Make competition irrelevant", "Create new demand",
                    "Get value AND low cost", "Example: Cirque du Soleil"])])
cards("02_errc", "Blue ocean tool: Eliminate, Reduce, Raise, Create", [
    ("Eliminate", "Which factors the industry takes for granted should go?", "Cirque: animal shows"),
    ("Reduce", "Which should be cut well below the standard?", "Cirque: star performers"),
    ("Raise", "Which should go well above the standard?", "Cirque: comfort, venue"),
    ("Create", "Which new factors should be added?", "Cirque: theme, music, art")], ncol=4, ch=20)
blocks("02_five_forces", "Porter's five forces (industry analysis)", 46, {
    "c": (37, 17, 26, 10, "Rivalry among\nexisting firms", "red"), "n": (37, 31, 26, 8, "Threat of new entrants", "blue"),
    "s": (37, 4, 26, 8, "Threat of substitutes", "violet"), "l": (3, 18, 24, 8, "Bargaining power\nof suppliers", "orange"),
    "r": (73, 18, 24, 8, "Bargaining power\nof buyers", "aqua")}, [("n", "c"), ("s", "c"), ("l", "c"), ("r", "c")])
flow("02_design_thinking", "Design thinking: 5 stages", ["Empathise: watch and listen to users",
     "Define: state the real problem", "Ideate: many ideas", "Prototype: cheap quick model",
     "Test: try with users, improve"], ncol=5, bh=13, fs=10, note="It loops: test results send you back to any earlier stage.")
flow("02_triz", "TRIZ problem solving", ["Your specific problem", "Turn it into a general problem (contradiction)",
     "Find the general solution (40 principles)", "Adapt it to your specific solution"], bh=12,
     note="TRIZ = Theory of Inventive Problem Solving (G. Altshuller, USSR, from 1946)")
tree("02_mcclelland", "McClelland's theory of needs", "Three learned needs", [
    ("nAch: Achievement", ["Set own goals", "Moderate risk", "Wants feedback", "Typical entrepreneur"]),
    ("nAff: Affiliation", ["Wants to be liked", "Likes teamwork", "Avoids conflict", "Good supporter"]),
    ("nPow: Power", ["Wants influence", "Likes to lead", "Competes, status", "Good manager"])])
cards("02_harvest", "Harvesting strategies (taking out the value you built)", [
    ("IPO", "Sell shares to the public on a stock exchange."), ("Acquisition", "A bigger company buys the business."),
    ("Merger", "Join with another firm and get shares."), ("Management buyout", "Your own managers buy it."),
    ("Succession", "Hand over to family or partner."), ("Liquidation", "Close and sell the assets (last choice).")], ch=13)

# ---- Unit 3
mindmap("03_mindmap", "Support and\nfunding", [
    ("Incentives", ["Tax holiday", "Subsidy, soft loan", "Startup India"]),
    ("Nurture", ["Incubator", "Accelerator"]),
    ("Funding", ["Bootstrapping", "Crowdfunding", "Angel, VC", "Bank, Mudra, IPO"]),
    ("Agencies", ["SISI (MSME-DI)", "KVIC, DGFT", "SIDBI", "Defence, Railways"]),
    ("Sustain", ["Moat, brand", "Innovation", "Changing role"]),
    ("Project report", ["Promoter, market", "Technical, finance", "Profit, risk"])])
stack("03_funding_ladder", "Funding ladder: from idea to stock market", [
    ("IPO", "Public buys shares; large mature company"),
    ("Venture capital", "Series A, B, C for fast growth, for equity"),
    ("Angel investors", "Rich individuals: seed money plus mentoring"),
    ("Crowdfunding", "Many people give small amounts online"),
    ("Friends and family", "Trust money, small cheques"),
    ("Bootstrapping", "Own savings and sales revenue; no outsider")], note="Read bottom to top. Higher rungs = more money, more control given away.")
compare("03_incubator", "Incubator vs Accelerator", [
    ("Incubator", ["Very early idea", "1 to 3 years, flexible", "Space, labs, mentoring", "Usually small or no equity", "Often in colleges (TBI)"]),
    ("Accelerator", ["Working product exists", "3 to 6 months, fixed batch", "Intensive mentoring + demo day", "Seed money for equity", "Example: Y Combinator"])],
    labels=["Stage", "Time", "Gives", "Equity", "Where"])
cards("03_agencies", "Government of India support", [
    ("SISI", "Small Industries Service Institute: training, technical consultancy. Now called MSME-DI."),
    ("KVIC", "Khadi and Village Industries Commission: rural, village industry, PMEGP subsidy."),
    ("DGFT", "Directorate General of Foreign Trade: IEC code, export-import policy."),
    ("SIDBI", "Small Industries Development Bank of India (1990): finance and refinance for MSMEs."),
    ("Defence", "iDEX, Make-II, offsets: startups supply defence technology."),
    ("Railways", "Vendor development and Indian Railway Innovation Policy for startups.")], ch=18)
blocks("03_sustain", "Keeping competitive advantage", 40, {
    "a": (36, 16, 28, 9, "Sustained\ncompetitive advantage", "green"),
    "b": (2, 27, 26, 8, "Continuous innovation", "blue"), "c": (72, 27, 26, 8, "Brand and loyalty", "orange"),
    "d": (2, 5, 26, 8, "Patents, trade secrets", "violet"), "e": (72, 5, 26, 8, "Low cost, scale", "yellow"),
    "f": (36, 3, 28, 8, "People and culture", "aqua")},
    [("b", "a"), ("c", "a"), ("d", "a"), ("e", "a"), ("f", "a")])
flow("03_report", "Contents of a project report", ["Executive summary", "Promoter and organisation",
     "Product and market analysis", "Technical plan: location, machines", "Financial plan: cost, funds",
     "Profitability: payback, NPV", "Risk and SWOT", "Schedule and conclusion"])

# ---- Unit 4
mindmap("04_mindmap", "Project\nplanning", [
    ("Project", ["Temporary", "Unique output", "Start and end", "Time, cost, scope"]),
    ("Life cycle", ["Initiation", "Planning", "Execution", "Monitor, closure"]),
    ("Problems", ["Scope creep", "Delay, over budget", "Poor communication"]),
    ("Feasibility", ["Pre-feasibility", "Technical, market", "Financial, social", "DPR"]),
    ("Appraisal", ["Payback", "NPV, IRR", "PI, ARR", "Cost-benefit"]),
    ("Structure", ["Scope", "WBS", "OBS", "RAM / RACI"])])
blocks("04_triangle", "The triple constraint", 42, {
    "s": (38, 28, 24, 7, "SCOPE", "blue"), "t": (6, 6, 24, 7, "TIME", "orange"), "c": (70, 6, 24, 7, "COST", "green"),
    "q": (40, 16, 20, 7, "QUALITY", "yellow")},
    [("s", "t", None, {"both": True}), ("s", "c", None, {"both": True}), ("t", "c", None, {"both": True})],
    note="Change one side and at least one other side must change.")
flow("04_lifecycle", "Project life cycle (5 phases)", ["Initiation: charter, goal", "Planning: WBS, schedule, budget",
     "Execution: team does the work", "Monitoring and control: track, correct", "Closure: hand over, lessons"],
     ncol=5, bh=13, fs=10, note="Draw this chart for B-3. Monitoring runs alongside execution.")
# effort curve
fig, ax = plt.subplots(figsize=(10, 4), dpi=110)
import numpy as np
x = np.linspace(0, 4, 300); y = 100 * np.exp(-((x - 2.4) ** 2) / 0.9)
ax.plot(x, y, color=C["blue"], lw=2.5); ax.fill_between(x, y, color=T["blue"])
for i, lab in enumerate(["Initiation", "Planning", "Execution", "Closure"]):
    ax.axvline(i, color="#cccccc", lw=1); ax.text(i + 0.5, 104, lab, ha="center", fontweight="bold")
ax.set_ylim(0, 115); ax.set_xticks([]); ax.set_yticks([]); ax.set_ylabel("cost and manpower"); ax.set_xlabel("time")
for s in ("top", "right"): ax.spines[s].set_visible(False)
save(fig, "04_effort_curve")
flow("04_feasibility", "From idea to project", ["Project idea", "Pre-feasibility study (quick, rough)",
     "Feasibility study (detailed)", "Detailed Project Report (DPR)", "Appraisal by bank / board", "Accept or reject"], ncol=3)
tree("04_wbs", "Work Breakdown Structure (example)", "College event app", [
    ("1. Planning", ["1.1 Requirements", "1.2 Budget"]), ("2. Design", ["2.1 Screens", "2.2 Database"]),
    ("3. Build", ["3.1 Frontend", "3.2 Backend"]), ("4. Test", ["4.1 Unit test", "4.2 User test"]),
    ("5. Launch", ["5.1 Deploy", "5.2 Handover"])], note="The lowest boxes are work packages: each gets a cost, time and owner.")
tree("04_obs", "Organisation Breakdown Structure (example)", "Project manager", [
    ("Design team", ["UI designer", "DB designer"]), ("Dev team", ["Frontend dev", "Backend dev"]),
    ("QA team", ["Tester"]), ("Support", ["Finance", "Purchase"])], note="WBS says WHAT work. OBS says WHO. Crossing them gives the responsibility matrix.")

# ---- Unit 5
mindmap("05_mindmap", "Scheduling\nand costing", [
    ("Gantt", ["Bars on a calendar", "Easy to read", "Weak on links"]),
    ("CPM", ["Fixed durations", "ES EF LS LF", "Critical path"]),
    ("PERT", ["3 time estimates", "te = (a+4m+b)/6", "Probability"]),
    ("Float", ["Total float", "Free float", "Event slack"]),
    ("Crashing", ["Cost slope", "Crash critical", "Time-cost curve"]),
    ("Cost cutting", ["Value engineering", "Resource levelling", "Waste reduction"])])
fig, ax = plt.subplots(figsize=(10, 4.2), dpi=110)
acts = [("A Requirements", 0, 3, 1), ("B Design", 3, 4, 1), ("C Buy hardware", 3, 2, 0), ("D Coding", 7, 5, 1), ("E Testing", 12, 2, 1)]
for i, (n, s, d, crit) in enumerate(acts):
    ax.barh(i, d, left=s, color=C["red"] if crit else C["blue"], height=0.55)
    ax.text(s + d / 2, i, f"{d} days", ha="center", va="center", color="white", fontsize=9, fontweight="bold")
ax.set_yticks(range(len(acts))); ax.set_yticklabels([a[0] for a in acts]); ax.invert_yaxis()
ax.set_xticks(range(0, 15, 1)); ax.set_xlabel("day"); ax.grid(axis="x", color="#eeeeee"); ax.set_axisbelow(True)
ax.set_title("Gantt chart (red = critical)", loc="left", fontweight="bold")
for s in ("top", "right"): ax.spines[s].set_visible(False)
save(fig, "05_gantt")
def net(name, title, note):
    n = {"A": (3, 18, 13, 9, "A (3)\n0 | 3", "red"), "B": (24, 30, 13, 9, "B (4)\n3 | 7", "red"),
         "C": (24, 6, 13, 9, "C (2)\n3 | 5", "blue"), "D": (46, 30, 13, 9, "D (5)\n7 | 12", "red"),
         "E": (46, 6, 13, 9, "E (3)\n5 | 8", "blue"), "F": (68, 18, 13, 9, "F (2)\n12 | 14", "red"),
         "G": (87, 18, 11, 9, "End\n14", "grey")}
    blocks(name, title, 50, n, [("A", "B"), ("A", "C"), ("B", "D"), ("C", "E"), ("D", "F"), ("E", "F"), ("F", "G")], note=note)
net("05_network", "CPM network (box: activity (days), ES | EF)", "Critical path A-B-D-F = 14 days (red). C and E have 4 days float.")
flow("05_cpm_steps", "How to solve a CPM sum", ["List activities and what comes before each", "Draw the network",
     "Forward pass: ES, EF (take the MAX)", "Backward pass: LF, LS (take the MIN)", "Float = LS - ES",
     "Float 0 = critical path"], ncol=3)
fig, ax = plt.subplots(figsize=(9, 4.6), dpi=110)
d = np.linspace(8, 14, 100)
direct = 40 + 2.2 * (14 - d) ** 2; indirect = 6 * d
ax.plot(d, direct, label="direct cost", color=C["orange"], lw=2.2)
ax.plot(d, indirect, label="indirect cost", color=C["blue"], lw=2.2)
ax.plot(d, direct + indirect, label="total cost", color=C["red"], lw=2.8)
i = int(np.argmin(direct + indirect)); ax.plot(d[i], (direct + indirect)[i], "o", color=C["ink"], ms=8)
ax.annotate("optimum duration", (d[i], (direct + indirect)[i]), (d[i] + 0.5, (direct + indirect)[i] + 22), arrowprops=dict(arrowstyle="->"))
ax.set_xlabel("project duration"); ax.set_ylabel("cost"); ax.set_yticks([]); ax.legend(frameon=False)
ax.set_title("Time-cost trade-off", loc="left", fontweight="bold")
for s in ("top", "right"): ax.spines[s].set_visible(False)
save(fig, "05_time_cost")

# ---- Unit 6
mindmap("06_mindmap", "Monitor and\ncontrol", [
    ("Manager", ["Plan, lead", "Communicate", "Manage risk", "Deliver"]),
    ("Control", ["Plan vs actual", "Variance", "Corrective action"]),
    ("Earned value", ["PV, EV, AC", "CV, SV", "CPI, SPI"]),
    ("MIS", ["Collect data", "Reports", "Dashboard"]),
    ("Audit", ["Pre, in, post", "Findings", "Lessons learnt"]),
    ("MS Project", ["Tasks, links", "Resources", "Gantt, baseline"])])
cycle("06_control_loop", "Project control loop", ["Set baseline plan", "Measure actual work", "Compare: find variance",
      "Analyse the cause", "Take corrective action", "Update the plan"], center="Control")
blocks("06_mis", "MIS in project monitoring", 34, {
    "a": (2, 12, 20, 10, "Site data:\nhours, cost,\nprogress", "blue"), "b": (28, 12, 20, 10, "Database", "violet"),
    "c": (54, 12, 20, 10, "Processing:\nvariance, EVA", "orange"), "d": (80, 12, 18, 10, "Reports and\ndashboard", "green")},
    [("a", "b"), ("b", "c"), ("c", "d")], note="Right information, to the right person, at the right time.")
flow("06_msproject", "Planning a project in MS Project", ["Set project start date", "Enter tasks and durations",
     "Indent to make the WBS", "Link predecessors", "Add resources and costs", "View critical path on Gantt",
     "Save baseline", "Track % complete"])
print("pme figures done")

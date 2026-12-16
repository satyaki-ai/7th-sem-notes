# Unit 5 · Project Scheduling and Costing

[⬅ Unit 4](04_Project_Planning.md) · [README](README.md) · [Next: Unit 6 ➡](06_Monitoring_Control.md)

**Syllabus (6 L):** Gantt chart, CPM and PERT, critical path and its significance, floats and slacks, crashing, time-cost trade-off, cost reduction.

**2024-25 paper:** 6 marks: A-VII, B-6 (5). 🔴 Low last time, but CPM/PERT sums are classic 15-mark questions: **practise them**.

| Topic | Tier | Asked |
|---|---|---|
| [5.1 Gantt chart](#t-gantt) | 🟠 | – |
| [5.2 CPM with worked sum](#t-cpm) | 🔴 | A-VII |
| [5.3 PERT with worked sum](#t-pert) | 🔴 | – |
| [5.4 PERT vs CPM](#t-diff) | 🔴 | B-6 |
| [5.5 Crashing and time-cost trade-off](#t-crash) | 🟠 | – |
| [5.6 Cost reduction](#t-cost) | 🟢 | – |

## Memory map

![Fig 5.1: Unit 5 memory map](assets/05_mindmap.png)

*Fig 5.1: Unit 5 memory map.*

---

<a id="t-gantt"></a>
## 5.1 Gantt chart 🟠

A bar chart with activities on the left and time across the top (Henry Gantt, around 1910).

![Fig 5.2: Gantt chart](assets/05_gantt.png)

*Fig 5.2: Each bar starts when the activity starts and its length is the duration.*

**Good:** simple, shows progress at a glance. **Bad:** dependencies and the effect of a delay are not clear.

<a id="t-cpm"></a>
## 5.2 Critical Path Method (CPM) 🔴

> **CPM (A-VII):** *Critical Path Method, a network technique that finds the longest path through the activities; its length is the shortest possible project duration.*

![Fig 5.3: Steps of a CPM sum](assets/05_cpm_steps.png)

*Fig 5.3: Six steps.*

| Term | Meaning | Rule |
|---|---|---|
| ES | earliest start | largest EF of predecessors |
| EF | earliest finish | ES + duration |
| LF | latest finish | smallest LS of successors |
| LS | latest start | LF − duration |
| Total float | delay allowed without delaying project | LS − ES |
| Free float | delay allowed without delaying the next activity | ES of successor − EF |
| Slack | the same idea for **events** (nodes) | L − E |

### Worked sum

| Activity | A | B | C | D | E | F |
|---|---|---|---|---|---|---|
| Predecessor | – | A | A | B | C | D, E |
| Days | 3 | 4 | 2 | 5 | 3 | 2 |

![Fig 5.4: CPM network](assets/05_network.png)

*Fig 5.4: Network with ES and EF.*

| Act | ES | EF | LS | LF | Float |
|---|---|---|---|---|---|
| A | 0 | 3 | 0 | 3 | **0** |
| B | 3 | 7 | 3 | 7 | **0** |
| C | 3 | 5 | 7 | 9 | 4 |
| D | 7 | 12 | 7 | 12 | **0** |
| E | 5 | 8 | 9 | 12 | 4 |
| F | 12 | 14 | 12 | 14 | **0** |

**Critical path: A → B → D → F = 14 days.**

**Significance:** any delay on it delays the whole project; give it the best people and watch it closely; to shorten the project you must shorten this path.

<a id="t-pert"></a>
## 5.3 PERT 🔴

> **PERT:** *Programme Evaluation and Review Technique, used when durations are uncertain; it uses three time estimates.*

- **a** optimistic, **m** most likely, **b** pessimistic.
- **Expected time tₑ = (a + 4m + b) / 6**
- **Variance σ² = ((b − a) / 6)²**
- Project σ = √(sum of variances on the critical path).
- **Z = (T_required − T_expected) / σ**, then read the probability from the normal table.

### Worked sum

Critical path has three activities:

| Act | a | m | b | tₑ | σ² |
|---|---|---|---|---|---|
| P | 2 | 4 | 6 | 4 | 0.444 |
| Q | 3 | 5 | 13 | 6 | 2.778 |
| R | 4 | 5 | 6 | 5 | 0.111 |

Expected duration = 4 + 6 + 5 = **15 days**. Variance = 3.333, σ = **1.83**.

Chance of finishing within 17 days: Z = (17 − 15)/1.83 = 1.09 → **about 86 %**.

Within 15 days: Z = 0 → **50 %**.

<a id="t-diff"></a>
## 5.4 PERT vs CPM 🔴

| Point | PERT | CPM |
|---|---|---|
| Nature | probabilistic | deterministic |
| Time estimates | three (a, m, b) | one |
| Orientation | event-oriented | activity-oriented |
| Used for | new, research projects | repetitive, construction |
| Main concern | time | time **and** cost |
| Crashing | not usually | yes |
| Origin | US Navy, Polaris, 1958 | DuPont and Remington Rand, late 1950s |

**Both:** network diagrams, critical path, planning and control.

<a id="t-crash"></a>
## 5.5 Crashing and time-cost trade-off 🟠

> **Crashing:** *shortening the project by spending more on critical activities.*

**Cost slope = (crash cost − normal cost) / (normal time − crash time)**

**Method:** find the critical path → crash the critical activity with the **lowest slope** by one unit → recheck paths (a new one may become critical) → repeat until the target, or until it stops paying.

![Fig 5.5: Time-cost trade-off](assets/05_time_cost.png)

*Fig 5.5: Direct cost rises as you rush; indirect cost rises as you drag. The bottom of the total curve is best.*

### Worked sum

| Activity (all in series) | Normal days, cost | Crash days, cost | Slope per day |
|---|---|---|---|
| X | 6, ₹600 | 4, ₹800 | 100 |
| Y | 5, ₹500 | 3, ₹900 | 200 |

Indirect cost ₹150 per day. Normal: 11 days, direct 1100 + indirect 1650 = **₹2,750**.
Crash X by 2 (slope 100 < 150): 9 days, 1300 + 1350 = **₹2,650** ✔
Crash Y by 2 (slope 200 > 150): 7 days, 1700 + 1050 = ₹2,750 ✘
**Optimum: 9 days, ₹2,650.**

<a id="t-cost"></a>
## 5.6 Project cost reduction methods 🟢

Value engineering (same function, cheaper way), resource levelling (avoid idle peaks), better procurement, reuse, reducing rework through quality, controlling scope, fast-tracking (overlap activities, but raises risk).

---

## Likely MCQs

1. PERT expected time = **(a + 4m + b)/6**.
2. Activities on the critical path have float **0**.
3. CPM is **deterministic**.
4. Cost slope is used in **crashing**.
5. Gantt chart is a **bar** chart.

## Quick quiz

1. Define critical path.
2. a = 4, m = 7, b = 16: find tₑ and σ².
3. Total float formula?
4. Two differences between PERT and CPM.

<details><summary>Check your answers</summary>

1. The longest path; it fixes project duration.
2. tₑ = 8, σ² = 4.
3. LS − ES (or LF − EF).
4. Three estimates vs one; probabilistic vs deterministic.

</details>

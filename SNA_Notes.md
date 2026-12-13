# Social Network Analysis: Exam Notes

**Subject code:** PECAIML701A | **Exam:** 70 marks, 3 hours | **90% means 63 out of 70**

Open this file in VS Code and press **Ctrl + Shift + V** to see the diagrams.

![Roadmap](sna_diagrams/01_roadmap.png)

## Contents

- [Part 0: Start here](#part-0-start-here)
- [Part 1: Graph basics](#part-1-graph-basics)
- [Part 2: Network measures](#part-2-network-measures)
- [Part 3: Ties, spreading and new links](#part-3-ties-spreading-and-new-links)
- [Part 4: Communities](#part-4-communities)
- [Part 5: Social influence](#part-5-social-influence)
- [Part 6: 2025-26 paper, fully solved](#part-6-2025-26-paper-fully-solved)
- [Part 7: Last-day revision](#part-7-last-day-revision)

---

# Part 0: Start here

## The paper

| Group | What you answer | Marks | Suggested time |
|---|---|---|---|
| A | 10 short questions, 1 mark each | 10 | 15 min |
| B | 3 questions, 5 marks each | 15 | 35 min |
| C | 3 questions, 15 marks each | 45 | 115 min |
| Check | Re-check sums and labels | – | 15 min |

**Group C is 45 of the 70 marks.** Most of your practice should go there.

## What to study first (80/20)

🔴 = must do, 🟡 = should do, 🟢 = quick read

| Topic | Marks in the 2025-26 paper | Priority | Where |
|---|---|---|---|
| Types of edges | 15 | 🔴 | [1.2](#12-types-of-edges) |
| Distance measures | 15 | 🔴 | [1.5](#15-distance-measures) |
| Centralization (with degree and closeness) | 15 + 5 | 🔴 | [2.1](#21-degree-centrality) to [2.4](#24-centralization) |
| Group-centric communities | 15 | 🔴 | [4.3](#43-group-centric-methods) |
| Modularity | 9 | 🔴 | [4.2](#42-quality-functions-and-modularity) |
| Jaccard and cosine similarity | 6 | 🔴 | [3.4](#34-link-prediction) |
| Clustering coefficient | 5 | 🔴 | [2.5](#25-clustering-coefficient) |
| Clique percolation (CPM) | 5 | 🔴 | [4.4](#44-clique-percolation-method-cpm) |
| Spectral clustering | 5 | 🔴 | [4.7](#47-spectral-clustering) |
| E–I index and homophily | 5 | 🔴 | [5.2](#52-homophily-and-the-e-i-index) |
| Influence maximization, Kernighan–Lin, tie strength, spreading | 0 | 🟡 | Parts 3, 4, 5 |
| Layouts, entity resolution, multi-level, Markov clustering | 0 | 🟢 | Parts 1, 3, 4 |

> **Be careful:** only one past SNA paper is available. This table is a guide, not a prediction. The 🟡 topics are in your syllabus but were not asked last time, so they could come this time. For 90%, do 🔴 and 🟡 both.

## 7-day plan

| Day | Study | Practise on paper |
|---|---|---|
| 1 | Part 1 | Make one distance table without looking |
| 2 | Part 2 | Degree, closeness, then centralization |
| 3 | Part 3 | Jaccard and cosine |
| 4 | Part 4, sections 4.1 to 4.4 | Modularity and CPM |
| 5 | Rest of Part 4 | One Kernighan–Lin swap |
| 6 | Part 5 | E–I index, one long answer on influence |
| 7 | Part 6 as a 3-hour mock test, then Part 7 | Redo only what went wrong |

**For numericals:** learn one idea, do its tiny example with a pen, then move on. Do not do all of them in one sitting.

---

# Part 1: Graph basics

## 1.1 Social web, nodes and edges

**Priority:** 🔴

**Simple idea:** a social network is just **people joined by lines**.

- **Node** (also called vertex or actor) = a person, page or company
- **Edge** (also called link or tie) = the connection between two nodes
- **Social web** = websites where people create content and connect, such as Facebook, Instagram, YouTube and LinkedIn
- **Social Network Analysis (SNA)** = studying these connections using graphs and numbers

**Example:** in your class, each student is a node. If two students are friends, draw a line between them.

**Why is SNA useful?** Friend suggestions, finding influencers, stopping rumours, tracking disease, catching fraud and marketing.

**Describing nodes and edges:** both can carry extra details, called **attributes**.

| | Example attributes |
|---|---|
| Node | name, age, city, gender |
| Edge | type of relation, strength, date it started |

### ✍️ Write this in the exam (1 to 2 marks)
> The basic components of a network are nodes and edges. A node represents an actor such as a person, and an edge represents the relationship between two actors.

### 🧠 Quiz
1. In a WhatsApp group drawn as a network, what are the nodes?
2. What is another name for an edge?

<details><summary>Answers</summary>

1. The people. 2. Link or tie.
</details>

## 1.2 Types of edges

**Priority:** 🔴

**This was a full 15-mark question.**

![Edge types](sna_diagrams/02_edge_types.png)

You can sort edges in **two ways**.

### A. By how the edge is drawn

| Type | Meaning | Example |
|---|---|---|
| Undirected | Works both ways | Facebook friends |
| Directed | One-way arrow | Instagram follow, email |
| Unweighted | Only yes or no | Friend or not |
| Weighted | Has a number for strength | Number of calls |
| Signed | Positive or negative | Trust or distrust |
| Multiplex | Many relations between the same two people | Colleague and friend |
| Two-mode (affiliation) | Joins a person to a group or event | Student and club |
| Self-loop | A node joined to itself | Emailing yourself |

### B. By what the relation means

| Type | Meaning | Example |
|---|---|---|
| Similarity | They share something | Same college, same club |
| Social relation | A lasting relation | Brother, boss, friend, "I know them" |
| Interaction | Something they did together | Talked, emailed, commented |
| Flow | Something moved between them | Money, news, disease |

**Memory trick for B:** **S**ome **S**tudents **I**gnore **F**acts → **S**imilarity, **S**ocial relation, **I**nteraction, **F**low.

The full 15-mark answer is in [Part 6, Q7](#q7-types-of-relations-or-edges-15-marks).

### 🧠 Quiz
1. Is Twitter/X "follow" directed or undirected?
2. "Rina sent ₹500 to Tina." Similarity, interaction or flow?

<details><summary>Answers</summary>

1. Directed. You can follow someone who does not follow you. 2. Flow, because money moved.
</details>

## 1.3 Adjacency matrix

**Priority:** 🔴

**Simple idea:** a computer cannot see a drawing, so we turn it into a table of 0s and 1s.

- Write all names on the top and on the left side.
- Put **1** if the row person connects to the column person.
- Put **0** if not.

![Adjacency matrix](sna_diagrams/03_adjacency.png)

**Two facts that are often asked:**

- **Undirected network → the matrix is symmetric** (the top-right is a mirror of the bottom-left).
- **Directed network → usually not symmetric**, because A → B does not mean B → A.

**Quick check:** in an undirected network with no self-loops, all the 1s added together = 2 × number of edges.

### 🧠 Quiz
1. An undirected network has 5 edges. How many 1s are in its matrix?
2. When could a directed network have a symmetric matrix?

<details><summary>Answers</summary>

1. 10. 2. When every arrow is returned, so every A → B also has B → A.
</details>

## 1.4 Density

**Priority:** 🔴

**Simple idea:** density tells you **how full of connections** a network is. 0 means no connections. 1 means everybody knows everybody.

![Density](sna_diagrams/04_density.png)

```
Density (undirected) = 2 × edges ÷ ( n × (n − 1) )
Density (directed)   =     edges ÷ ( n × (n − 1) )

n = number of nodes
```

**Example:** 5 nodes and 7 edges, undirected.

```
Density = (2 × 7) ÷ (5 × 4) = 14 ÷ 20 = 0.7
```

So 70% of all possible friendships exist.

### 🧠 Quiz
An undirected network has 4 nodes and 3 edges. Find its density.

<details><summary>Answer</summary>

(2 × 3) ÷ (4 × 3) = 6 ÷ 12 = **0.5**
</details>

## 1.5 Distance measures

**Priority:** 🔴

**This was a full 15-mark question.**

**Simple idea:** distance = the **fewest steps** needed to go from one person to another.

![Distance](sna_diagrams/05_distance.png)

Learn these in order. Each one uses the one before it.

| Step | Measure | Plain meaning | In the picture |
|---|---|---|---|
| 1 | Distance | Fewest steps between two nodes | A to D = 2 |
| 2 | Eccentricity | A node's distance to its **farthest** node | A = 2, C = 1 |
| 3 | Radius | The **smallest** eccentricity | 1 |
| 4 | Diameter | The **biggest** eccentricity | 2 |
| 5 | Centre | Nodes whose eccentricity = radius | C |
| 6 | Periphery | Nodes whose eccentricity = diameter | A, B, D, E |
| 7 | Average path length | Average distance over all pairs | 1.3 |

**How to get 1.3:** there are 10 pairs. Seven pairs are 1 step apart and three pairs are 2 steps apart.

```
Total   = (7 × 1) + (3 × 2) = 13
Average = 13 ÷ 10 = 1.3
```

**Two extra measures for extra marks:**

- **Wiener index** = total of all pair distances = **13**
- **Global efficiency** = average of (1 ÷ distance) = (7 × 1 + 3 × 0.5) ÷ 10 = **0.85**. Higher means news travels more easily.

**Small-world idea:** in many social networks the average distance is tiny even with millions of people. This is the "six degrees of separation" idea.

**Common mistake:** the diameter is **not** the longest path you can draw. It is the longest **shortest** path.

### 🧠 Quiz
Four people stand in a line: A–B–C–D. Find (1) the eccentricity of A, (2) the radius, (3) the diameter.

<details><summary>Answers</summary>

1. 3 (A to D). 2. Eccentricities are 3, 2, 2, 3, so radius = 2. 3. Diameter = 3.
</details>

## 1.6 Describing a whole network

**Priority:** 🟡

| Word | Plain meaning |
|---|---|
| Degree distribution | How many people have 1 friend, 2 friends, 3 friends and so on |
| Component | A part where everyone can reach everyone else |
| Giant component | The biggest such part |
| Connectivity | The fewest nodes you must remove to break the network |
| Reciprocity | In a directed network, the share of arrows that are returned |
| Hub | A node with very many edges |

**Example:** most people on Instagram have few followers and a few celebrities have millions. This is called a **power-law** (long-tail) degree distribution.

### 🧠 Quiz
There are 10 arrows in a network and 6 of them belong to two-way pairs. What is the reciprocity?

<details><summary>Answer</summary>

6 ÷ 10 = **0.6**
</details>

## 1.7 Layouts and visualising features

**Priority:** 🟢

**Simple idea:** a layout is **where you place the nodes on the page**. The network stays the same, only the picture changes.

![Layouts](sna_diagrams/06_layouts.png)

**How to show extra information in the picture:**

| Show this | Using this |
|---|---|
| Importance (for example, degree) | Node **size** |
| Group or type | Node **colour** or **shape** |
| Strength of a tie | Edge **thickness** |
| Direction | **Arrow** |

**If the picture is too crowded:** hide weak edges, hide low-degree nodes, show only one community, or label only the important nodes.

### ✍️ Write this in the exam (5 marks)
> A layout is an arrangement of nodes and edges on the screen. In a random layout, nodes are placed anywhere. In a circular layout, nodes are placed on a circle. In a force-directed layout, connected nodes pull together and unconnected nodes push apart, so communities become visible. In a hierarchical layout, nodes are placed in levels like a family tree. Node size, colour, edge thickness and arrows are used to show features such as importance, group, strength and direction.

### 🧠 Quiz
Which layout is best for seeing groups?

<details><summary>Answer</summary>

Force-directed.
</details>

---

# Part 2: Network measures

**Centrality** = how **important** a node is. But "important" can mean different things.

![Centralities](sna_diagrams/07_centralities.png)

**Memory trick:** **D**egree = **D**irect friends. **C**loseness = **C**lose to all. **B**etweenness = **B**ridge.

## 2.1 Degree centrality

**Priority:** 🔴

**Simple idea:** count the friends.

```
Degree centrality = number of friends ÷ (n − 1)
```

We divide by (n − 1) because that is the most friends anyone could have.

**Example:** there are 5 people and C has 4 friends → 4 ÷ 4 = **1**. A has 2 friends → 2 ÷ 4 = **0.5**.

**In a directed network:** in-degree = arrows coming in (followers). Out-degree = arrows going out (following).

### 🧠 Quiz
There are 6 people and Ravi has 3 friends. Find Ravi's degree centrality.

<details><summary>Answer</summary>

3 ÷ 5 = **0.6**
</details>

## 2.2 Closeness centrality

**Priority:** 🔴

**Simple idea:** who can reach everybody in the **fewest steps**? That person spreads news fastest.

![Closeness](sna_diagrams/08_closeness.png)

**Do it in 3 steps:**

1. Write the distance from the node to every other node.
2. Add them.
3. Divide (n − 1) by that total.

```
Closeness = (n − 1) ÷ total distance
```

| Node | Distances to the others | Total | Closeness |
|---|---|---|---|
| A | 1, 1, 2, 2 | 6 | 4 ÷ 6 = 0.67 |
| B | 1, 1, 1, 2 | 5 | 4 ÷ 5 = 0.80 |
| **C** | 1, 1, 1, 1 | 4 | 4 ÷ 4 = **1.00** |
| D | 2, 1, 1, 1 | 5 | 4 ÷ 5 = 0.80 |
| E | 2, 2, 1, 1 | 6 | 4 ÷ 6 = 0.67 |

**Why divide "upside down"?** A small total means the person is close to everyone, so the score should be big.

### 🧠 Quiz
Four people stand in a line: A–B–C–D. Find the closeness of B.

<details><summary>Answer</summary>

Distances: A = 1, C = 1, D = 2. Total = 4. Closeness = 3 ÷ 4 = **0.75**
</details>

## 2.3 Betweenness centrality

**Priority:** 🟡

**Simple idea:** who sits **in the middle** when others want to talk? Think of a bridge on the only road between two villages.

![Bow-tie](sna_diagrams/30_bowtie.png)

**Example:** find the betweenness of C in this bow-tie.

1. List pairs that do **not** include C: A–B, A–D, A–E, B–D, B–E, D–E. That is 6 pairs.
2. Which pairs must pass through C? A–D, A–E, B–D, B–E. That is **4**.
3. Betweenness of C = 4. Normalized = 4 ÷ 6 = **0.67**.

```
Normalized betweenness = passes through the node ÷ ( (n − 1)(n − 2) ÷ 2 )
```

**If a pair has two equally short paths** and only one goes through the node, count it as ½.

### 🧠 Quiz
What is the betweenness of A in the bow-tie?

<details><summary>Answer</summary>

**0**. Nobody needs to pass through A.
</details>

## 2.4 Centralization

**Priority:** 🔴

**This was a full 15-mark question (8 + 7).**

**Simple idea:** centrality is about **one person**. Centralization is about the **whole network**: is it controlled by one person?

![Centralization](sna_diagrams/09_centralization.png)

- **1** = one boss controls everything (star)
- **0** = everyone is equal (complete network)

**The method is always the same:**

1. Find every node's score.
2. Find the biggest score.
3. Subtract each score from the biggest. These are the **gaps**.
4. Add the gaps.
5. Divide by the biggest total that is possible.

```
Degree:     divide by  (n − 1)(n − 2)              use plain degrees (friend counts)
Closeness:  divide by  (n − 1)(n − 2) ÷ (2n − 3)   use normalized closeness scores
```

**Tiny example (degree), four people in a line A–B–C–D:**

| Node | Friends | Gap from the biggest (2) |
|---|---|---|
| A | 1 | 1 |
| B | 2 | 0 |
| C | 2 | 0 |
| D | 1 | 1 |

```
Total gap      = 2
Divide by      = (4 − 1)(4 − 2) = 6
Centralization = 2 ÷ 6 = 0.33
```

The exam version (star against complete network) is solved in [Part 6, Q11](#q11-which-network-is-more-centralized-15-marks).

### 🧠 Quiz
For the same line A–B–C–D, closeness scores are 0.5, 0.75, 0.75, 0.5. Find the closeness centralization.

<details><summary>Answer</summary>

Gaps: 0.25 + 0 + 0 + 0.25 = 0.5. Divide by (3 × 2) ÷ 5 = 1.2. Answer = 0.5 ÷ 1.2 = **0.42**
</details>

## 2.5 Clustering coefficient

**Priority:** 🔴

**Simple idea:** are **my friends also friends with each other**?

![Clustering](sna_diagrams/10_clustering.png)

**Do it in 3 steps:**

1. List the node's friends. Say there are k.
2. Possible pairs of friends = k × (k − 1) ÷ 2.
3. Count the pairs that really are joined, and divide.

```
Clustering = joined pairs of friends ÷ possible pairs of friends
```

**Example (the bow-tie in 2.3):** C has 4 friends, so there are 4 × 3 ÷ 2 = 6 possible pairs. Only A–B and D–E are joined. So 2 ÷ 6 = **0.33**.

**Average clustering of the network** = add every node's value and divide by n.
For the bow-tie: (1 + 1 + 0.33 + 1 + 1) ÷ 5 = **0.87**.

**Special case:** a node with 0 or 1 friend has no pairs. Its clustering is taken as 0.

### 🧠 Quiz
Mina has 3 friends. Two of them know each other and nobody else does. Find Mina's clustering coefficient.

<details><summary>Answer</summary>

1 ÷ 3 = **0.33**
</details>

## 2.6 Eigenvector centrality and PageRank

**Priority:** 🟡

**Simple idea:** it is not only how many friends you have, but **how important your friends are**.

- **Eigenvector centrality:** your score is high if your friends' scores are high.
- **PageRank:** the same idea for web pages. Google used it to **rank web pages**. A link is a vote, and a vote from an important page counts more.

![PageRank](sna_diagrams/31_pagerank.png)

```
PR(page) = (1 − d) ÷ N  +  d × sum of ( PR of each page linking here ÷ its number of outgoing links )

d = 0.85 (damping factor),  N = number of pages
```

**One round, by hand.** Start with every page = 1/3 = 0.333. Here (1 − 0.85) ÷ 3 = 0.05.

| Page | Who links to it | Calculation | New score |
|---|---|---|---|
| A | C (1 outgoing link) | 0.05 + 0.85 × 0.333 | 0.333 |
| B | A (2 outgoing links) | 0.05 + 0.85 × 0.167 | 0.192 |
| C | A (2 links), B (1 link) | 0.05 + 0.85 × (0.167 + 0.333) | 0.475 |

Repeat until the numbers stop changing. Final: **C = 0.40, A = 0.39, B = 0.21**.

### 🧠 Quiz
Why does A score much higher than B, when each receives only one link?

<details><summary>Answer</summary>

A gets the whole vote of C, which is the top page. B gets only half of A's vote.
</details>

---

# Part 3: Ties, spreading and new links

## 3.1 Tie strength

**Priority:** 🟡

**Simple idea:** some friendships are strong (best friend) and some are weak (someone you met once).

![Tie strength](sna_diagrams/11_tie_strength.png)

| | Strong tie | Weak tie |
|---|---|---|
| Who | Family, best friends | Acquaintances |
| Contact | Often | Rarely |
| Gives you | Help, trust, emotional support | **New** information, job leads |
| Where | Inside a group | Often **between** groups |

**Strength of weak ties (Granovetter, 1973):** many people found jobs through acquaintances, not close friends. Close friends already know what you know. A weak tie brings news from another group.

### How do we measure tie strength?

**Granovetter's four signs (TIIR):** **T**ime spent, emotional **I**ntensity, **I**ntimacy (sharing secrets), **R**eciprocal help.

**From online data:** number of messages, comments and likes, days since last contact, number of common friends, photos together.

**From the shape of the network:**

- **Embeddedness** of an edge = number of **common friends** of its two ends.
- **Neighbourhood overlap** = common friends ÷ all friends of either person (not counting the two people themselves).
- **Bridge** = an edge which, if removed, separates the network into two parts. It has embeddedness 0.

![Triadic closure](sna_diagrams/12_triadic.png)

**Triadic closure:** if A–B and B–C are friends, A and C are likely to become friends too.

### ✍️ Write this in the exam (5 marks)
> Tie strength shows how close the relationship between two people is. Granovetter described it using time spent together, emotional intensity, intimacy and reciprocal help. Strong ties exist inside close groups and give trust and support. Weak ties often connect different groups and bring new information, such as job openings. Tie strength can be measured by frequency of contact, recent contact and number of common friends. *(Draw diagram 11 here.)*

### 🧠 Quiz
1. What does embeddedness depend on?
2. Why are weak ties useful for finding a job?

<details><summary>Answers</summary>

1. The number of common neighbours of the two connected nodes. 2. They bring new information from other groups.
</details>

## 3.2 Network propagation

**Priority:** 🟡

**Simple idea:** how does a rumour, video, product or disease **move from person to person**?

![Propagation](sna_diagrams/13_propagation.png)

### Model 1: Independent Cascade (IC)
Each newly active person gets **one chance** to activate each friend.

**Example (left picture), starting from A:**

```
Chance B becomes active = 0.5
Chance C becomes active = 1 − (A fails) × (B route fails)
                        = 1 − (1 − 0.2) × (1 − 0.5 × 0.5)
                        = 1 − 0.8 × 0.75 = 0.4
Expected people reached = 1 + 0.5 + 0.4 = 1.9
```

### Model 2: Linear Threshold (LT)
A person joins when **enough** friends have joined.

**Example (right picture):** 0.3 alone is less than 0.5, so D does nothing. With two friends, 0.6 ≥ 0.5, so D joins.

### Model 3: SIR (disease model)

![SIR](sna_diagrams/14_sir.png)

| Model | Spreads because of | Best for |
|---|---|---|
| IC | Each friend's single chance | Viral videos, word of mouth |
| LT | Pressure from many friends | Fashion, new apps |
| SIR | Contact, then recovery | Disease, rumours |

**How to stop spreading:** vaccinate or remove the nodes with high degree or high betweenness first.

### 🧠 Quiz
A friend starts using a new app only after most of their friends do. Which model is this?

<details><summary>Answer</summary>

Linear Threshold.
</details>

## 3.3 Entity resolution

**Priority:** 🟢

**Simple idea:** "Rahul Sen" and "R. Sen" may be **the same person**. Entity resolution finds such duplicates and joins them.

![Entity resolution](sna_diagrams/16_entity.png)

**Steps:**

1. **Clean** the data (small letters, remove extra spaces).
2. **Block:** compare only records that could match, for example the same city. This saves time.
3. **Compare** names, email, location and **common friends**.
4. **Score** and decide. A high score means merge.

**Example score:** names are 0.9 alike (weight 0.4) and friends are 0.75 alike (weight 0.6).

```
Score = 0.4 × 0.9 + 0.6 × 0.75 = 0.36 + 0.45 = 0.81
If the limit is 0.8, merge them.
```

**Why it matters:** duplicates make the number of nodes, degree and centrality wrong.

### 🧠 Quiz
How is entity resolution different from link prediction?

<details><summary>Answer</summary>

Entity resolution asks "are these two nodes the **same** person?" Link prediction asks "will these two **different** people connect?"
</details>

## 3.4 Link prediction

**Priority:** 🔴

**Simple idea:** guess **who will become friends next**. This is the "People you may know" feature.

![Similarity](sna_diagrams/15_similarity.png)

**First step, always:** write the friend list of both people. Then use a formula.

| Method | Formula | Plain meaning |
|---|---|---|
| Common neighbours | shared friends | Just count |
| **Jaccard** | shared ÷ all different friends | What part is shared? |
| **Cosine** | shared ÷ √(friends of x × friends of y) | Fair when one person has many more friends |
| Adamic–Adar | add 1 ÷ ln(friends of each shared friend) | A shared friend with few friends counts more |
| Preferential attachment | friends of x × friends of y | Popular people get more friends |

**Example: v2 and v5**

```
Friends of v2 = {v1, v3, v4}   → 3
Friends of v5 = {v3, v6}       → 2
Shared        = {v3}           → 1
All different = {v1, v3, v4, v6} → 4

Jaccard     = 1 ÷ 4 = 0.25
Cosine      = 1 ÷ √(3 × 2) = 1 ÷ 2.449 = 0.41
Adamic–Adar = 1 ÷ ln 3 = 0.91      (v3 has 3 friends)
Preferential attachment = 3 × 2 = 6
```

**Which new link is most likely?** v1–v4, v1–v5 and v4–v5 all have Jaccard 1/3. Adamic–Adar breaks the tie: the shared friend of v4 and v5 is v6, who has only 2 friends, so the score is 1 ÷ ln 2 = **1.44**, the highest.

### Case study: friend recommendation
1. Take a user, say v4.
2. List people who are **not** yet friends but share a friend.
3. Score each with Jaccard or Adamic–Adar.
4. Show the highest scores as "People you may know".
5. Check later: how many suggestions were accepted?

### 🧠 Quiz
X's friends are {a, b, c}. Y's friends are {b, c, d}. Find Jaccard and cosine.

<details><summary>Answer</summary>

Shared = 2. All different = 4. Jaccard = 2 ÷ 4 = **0.5**. Cosine = 2 ÷ √(3 × 3) = 2 ÷ 3 = **0.67**
</details>

---

# Part 4: Communities

## 4.1 What is a community?

**Priority:** 🔴

**Simple idea:** a community is a group with **many edges inside and few edges outside**. Think of friend circles in your college.

![Community](sna_diagrams/17_community.png)

**Communities in context (where they are used):**

- Social media: suggest friends and groups
- Marketing: send the right advert to the right group
- Biology: find proteins that work together
- Security: find fraud or criminal groups
- Research: find scientists who work on the same topic

**Two big families of methods:**

| Family | Asks | Example |
|---|---|---|
| Member-based (node-centric) | Does each **person** fit the rule? | Clique, CPM |
| Group-based (group-centric) | Is the **whole group** good? | Modularity, balanced cut |

### 🧠 Quiz
Can one person belong to two communities?

<details><summary>Answer</summary>

Yes. These are called overlapping communities. For example, you belong to your family and to your college group.
</details>

## 4.2 Quality functions and modularity

**Priority:** 🔴

**Simple idea:** after making groups, we need a **score** to tell if the grouping is good. That score is a quality function.

### Modularity (9 marks last time)

**Modularity (Q) asks:** are there **more edges inside the groups than we would expect by luck?**

![Modularity](sna_diagrams/18_modularity.png)

```
For each community:   L ÷ m  −  ( d ÷ 2m )²
Then add the results of all communities.

m = all edges in the network
L = edges inside the community
d = add up the degrees of its members
```

**Always make this table. Example: the two triangles in 4.1.** The network has m = 7 edges, so 2m = 14.

| Community | L (inside edges) | d (degrees added) | L ÷ m | (d ÷ 2m)² | Result |
|---|---|---|---|---|---|
| {A, B, C} | 3 | 2 + 2 + 3 = 7 | 3/7 = 0.429 | (7/14)² = 0.25 | 0.179 |
| {D, E, F} | 3 | 3 + 2 + 2 = 7 | 3/7 = 0.429 | (7/14)² = 0.25 | 0.179 |

**Q = 0.179 + 0.179 ≈ 0.357**

**Reading Q:** above 0 = better than luck. About 0.3 or more usually means clear communities. Negative = bad grouping.

**Safety check:** all the d values must add up to 2m. Here 7 + 7 = 14 ✔

### Other quality functions

| Name | Formula | Good value |
|---|---|---|
| Cut | Edges between the groups | Small |
| Normalized cut | cut ÷ d₁ + cut ÷ d₂ | Small |
| Conductance | cut ÷ smaller of d₁ and d₂ | Small |

For the two triangles: cut = 1, normalized cut = 1/7 + 1/7 = **0.29**, conductance = 1/7 = **0.14**.

**Why not use only "cut"?** The smallest cut often removes just one lonely node. Normalized cut stops this by also looking at group size.

### 🧠 Quiz
If you put the whole network into one community, what is Q?

<details><summary>Answer</summary>

L = m and d = 2m, so Q = 1 − 1 = **0**.
</details>

## 4.3 Group-centric methods

**Priority:** 🔴

**This was a full 15-mark question.**

**Simple idea:** do not check each person. Check if **the group as a whole** follows a rule.

![Group-centric](sna_diagrams/25_group_centric.png)

| Type | Rule | Method |
|---|---|---|
| **D**ense | Almost everyone is connected | Quasi-clique |
| **B**alanced | Few cut edges and fair sizes | Ratio cut, normalized cut |
| **R**obust | Does not break easily | k-connected |
| **M**odular | More inside edges than by luck | Modularity |
| **H**ierarchical | Groups inside groups | Dendrogram, Girvan–Newman |

**Quasi-clique example (the most important part):** a clique needs 100% of its edges. A quasi-clique needs only a fixed part, called γ (gamma).

```
5 people → possible edges = 5 × 4 ÷ 2 = 10
They have 9 edges → density = 9 ÷ 10 = 0.9
If γ = 0.8, then 0.9 ≥ 0.8, so it IS a community.
```

> **Why five types?** Textbooks use the name differently. Some mean only the **dense** (quasi-clique) method, others include all five. So explain the quasi-clique first and in most detail, then add the other four. That covers both.

The full answer is in [Part 6, Q10](#q10-group-centric-community-detection-15-marks).

### 🧠 Quiz
A group of 4 people has 5 edges. Is it a quasi-clique for γ = 0.8?

<details><summary>Answer</summary>

Possible edges = 6. Density = 5 ÷ 6 = 0.83 ≥ 0.8, so **yes**.
</details>

## 4.4 Clique Percolation Method (CPM)

**Priority:** 🔴

**Simple idea:** a **clique** is a group where everyone knows everyone. With k = 3, a clique is a **triangle**. Roll the triangle over the network. Everywhere it can roll is one community.

![CPM](sna_diagrams/24_cpm.png)

**Steps:**

1. Find all cliques of size k.
2. Join two cliques if they share **k − 1** nodes. For k = 3, they must share **2** nodes.
3. Each joined set is a community.

**Best thing about CPM:** it finds **overlapping** communities.

**Common mistake:** sharing only 1 node is **not** enough when k = 3.

### 🧠 Quiz
For k = 4, how many nodes must two cliques share?

<details><summary>Answer</summary>

k − 1 = **3**
</details>

## 4.5 Kernighan–Lin (KL) algorithm

**Priority:** 🟡

**Simple idea:** split the network into **two equal teams**. Then keep **swapping** two people until very few friendships cross between the teams.

![Kernighan-Lin](sna_diagrams/19_kernighan_lin.png)

**Two small formulas:**

```
D = friends in the other team − friends in my own team
Gain of swapping x and y = D(x) + D(y) − 2 × (1 if x and y are friends, otherwise 0)
```

**Example:** Team 1 = {A, B, D}. Team 2 = {C, E, F}. Right now 5 edges cross.

| Node | Friends in other team | Friends in own team | D |
|---|---|---|---|
| A | 1 (C) | 1 (B) | 0 |
| B | 1 (C) | 1 (A) | 0 |
| D | 3 (C, E, F) | 0 | **3** |
| C | 3 (A, B, D) | 0 | **3** |
| E | 1 (D) | 1 (F) | 0 |
| F | 1 (D) | 1 (E) | 0 |

```
Swap D and C: gain = 3 + 3 − 2 = 4   (the best swap)
New crossing edges = 5 − 4 = 1
```

**Full steps to write:**

1. Start with two equal groups.
2. Find D for every node.
3. Pick the pair with the biggest gain. Swap them for now and **lock** them.
4. Update D and repeat until all nodes are locked.
5. Keep the swaps up to the point where the **total gain was the biggest**.
6. Repeat the whole thing until there is no more gain.

**Good:** simple, gives a good split. **Bad:** you must know the group sizes first, it is slow for huge networks, and the result depends on the starting split.

### 🧠 Quiz
D(x) = 2, D(y) = 1, and x and y are friends. What is the gain?

<details><summary>Answer</summary>

2 + 1 − 2 = **1**
</details>

## 4.6 Agglomerative and divisive algorithms

**Priority:** 🟡

**Simple idea:**

- **Agglomerative = join.** Start with everyone alone. Keep joining the closest two.
- **Divisive = divide.** Start with everyone together. Keep splitting.

![Dendrogram](sna_diagrams/20_dendrogram.png)

**Agglomerative example.** Distances between four people (smaller = closer):

| | P1 | P2 | P3 | P4 |
|---|---|---|---|---|
| P1 | 0 | 1 | 5 | 6 |
| P2 | 1 | 0 | 4 | 5 |
| P3 | 5 | 4 | 0 | 2 |
| P4 | 6 | 5 | 2 | 0 |

1. Smallest is 1 → join P1 and P2.
2. Next is 2 → join P3 and P4.
3. The closest members of the two groups are P2 and P3, at 4 → join everything.

Using the closest members is called **single linkage**. Farthest members = **complete linkage**. Average = **average linkage**.

**Divisive example: Girvan–Newman**

1. Find the edge with the highest **edge betweenness** (the busiest bridge).
2. Remove it.
3. Calculate again and repeat.

In the two-triangles network (4.1), the edge C–D is used by all 3 × 3 = **9** pairs, the highest. Remove it and the two communities appear.

### 🧠 Quiz
Which one uses edge betweenness?

<details><summary>Answer</summary>

Girvan–Newman, which is divisive.
</details>

## 4.7 Spectral clustering

**Priority:** 🔴

**Simple idea:** turn the network into a table, let maths give **one number to each person**, and put people with similar numbers together.

![Spectral](sna_diagrams/21_spectral.png)

**Memory trick: PDG** → **P**re-processing, **D**ecomposition, **G**rouping.

1. **Pre-processing:** make the Laplacian matrix, **L = D − A**. Here D = table with degrees on the diagonal, and A = adjacency matrix. So the diagonal has the degree, and connected pairs get −1.
2. **Decomposition:** find the eigenvalues and eigenvectors of L. Take the vector of the **second smallest** eigenvalue. It is called the **Fiedler vector**.
3. **Grouping:** split the numbers. Plus numbers = group 1, minus numbers = group 2. For more than two groups, use several eigenvectors with k-means.

**Why not the smallest eigenvalue?** It is always 0 and, in a connected network, gives everyone the same number. So it cannot separate anyone.

**Quick check for L:** every row must add up to 0.

### 🧠 Quiz
In the Laplacian, what is written for two connected nodes?

<details><summary>Answer</summary>

−1
</details>

## 4.8 Multi-level graph partitioning

**Priority:** 🟢

**Simple idea:** a huge network is hard to split. So **shrink it, split the small one, then grow it back**.

![Multi-level](sna_diagrams/22_multilevel.png)

1. **Coarsening:** join connected nodes into super-nodes, again and again.
2. **Initial partitioning:** split the tiny graph.
3. **Uncoarsening:** open it up step by step, and fix the borders at each step using Kernighan–Lin style moves.

**Famous tool:** METIS. **Good:** fast for very large networks.

### 🧠 Quiz
Why do we refine during uncoarsening?

<details><summary>Answer</summary>

Because a split that was good for the small graph may be slightly wrong at the borders of the bigger graph.
</details>

## 4.9 Markov clustering (MCL)

**Priority:** 🟢

**Simple idea:** a person walks randomly from friend to friend. They usually **stay inside their own group**, because few roads go outside.

![MCL](sna_diagrams/23_mcl.png)

1. Make a matrix of walking chances. Add self-loops and make each column add up to 1.
2. **Expand:** multiply the matrix by itself (walk further).
3. **Inflate:** square every number, then make each column add up to 1 again.
4. Repeat steps 2 and 3 until nothing changes. The groups can now be seen.

**What inflation does (one column):**

```
Before:   0.42   0.42   0.17
Squared:  0.17   0.17   0.03
Rescaled: 0.46   0.46   0.07     strong grew, weak shrank
```

**Good:** you do not need to say how many communities there are. A bigger inflation value gives more, smaller communities.

### 🧠 Quiz
Which step makes weak links weaker?

<details><summary>Answer</summary>

Inflation.
</details>

## 4.10 Other approaches

**Priority:** 🟢

| Approach | One-line idea |
|---|---|
| Louvain | Move nodes to raise modularity, then shrink, then repeat |
| Label propagation | Everyone copies the most common label among their friends |
| Local clustering | Start from one person and grow a group around them |
| Dynamic communities | Track how groups are born, grow, merge and die over time |

### Compare the main methods (useful for long answers)

| Method | Main idea | Need number of groups first? | Overlap? |
|---|---|---|---|
| Kernighan–Lin | Swap pairs | Yes (2 equal groups) | No |
| Agglomerative | Join the closest | No, cut the tree later | No |
| Girvan–Newman | Remove bridges | No, cut the tree later | No |
| Spectral | Eigenvectors | Yes | No |
| Multi-level | Shrink, split, grow | Yes | No |
| MCL | Random walk | No | Rarely |
| CPM | Roll cliques | No, but choose k | **Yes** |

### 🧠 Quiz
You must find overlapping communities. Which method do you choose?

<details><summary>Answer</summary>

Clique Percolation Method.
</details>

---

# Part 5: Social influence

## 5.1 What is social influence?

**Priority:** 🟡

**Simple idea:** your behaviour **changes because of other people**. Your friend buys a phone, you like it, and you buy it too.

**Influence-related statistics** = numbers that help us see who may be influential.

| For | Measures | Meaning |
|---|---|---|
| Nodes | Degree, closeness, betweenness, PageRank | Who is important? |
| Edges | Tie strength, edge betweenness | Which link carries influence? |

Influence is usually **directed**: a teacher may influence you more than you influence the teacher.

### 🧠 Quiz
Is a person with 1 million followers always influential?

<details><summary>Answer</summary>

No. Followers may ignore the person. Influence means people actually **change** their actions.
</details>

## 5.2 Homophily and the E-I index

**Priority:** 🔴

**Homophily:** people like to connect with people who are **similar** to them. "Birds of a feather flock together."

**Two kinds:**

- **Status homophily:** same age, gender, religion, class or job
- **Value homophily:** same beliefs, attitudes or interests

**The E–I index measures it.** E = edges going to **other** groups (external). I = edges inside the **same** group (internal).

![EI index](sna_diagrams/27_ei_index.png)

**Example:** hostel students have 6 friendships among themselves and 2 with day scholars.

```
E–I = (2 − 6) ÷ (2 + 6) = −4 ÷ 8 = −0.5   → they prefer their own group
```

**Common mistake:** thinking that minus is bad. **Minus simply means homophily.**

### 🧠 Quiz
External = 9 and Internal = 3. Find E–I and its meaning.

<details><summary>Answer</summary>

(9 − 3) ÷ 12 = **+0.5**. They mostly connect with other groups (heterophily).
</details>

## 5.3 Social similarity and influence

**Priority:** 🟡

Friends often behave alike. There are **three** possible reasons.

![Three reasons](sna_diagrams/26_homophily_influence.png)

| | Homophily | Influence | Confounding |
|---|---|---|---|
| What came first? | Similarity | Friendship | An outside cause |
| Then | They become friends | They become similar | Both act alike |
| What should a company do? | Advertise to similar people | Give a free product to a key person | Look for the outside cause |

**They also work together:** similar people become friends, and then friends become even more similar.

### 🧠 Quiz
Two friends both carry umbrellas because it is raining. Which reason is it?

<details><summary>Answer</summary>

Confounding. The rain is the outside cause.
</details>

## 5.4 Existential test for social influence

**Priority:** 🟡

**Simple idea:** "existential" means **does it exist?** The test checks if influence is really there, or if it only looks like it.

![Shuffle test](sna_diagrams/29_shuffle_test.png)

**Test 1: Shuffle test**

1. Measure how strongly people act after their friends act.
2. Keep the same people, but **mix up the times** of their actions.
3. Measure again.
4. If the value becomes clearly smaller, the order mattered, so influence is likely. If it stays the same, it is probably homophily or confounding.

**Test 2: Edge-reversal test**

1. Turn all the arrows around.
2. Measure again.
3. If the value drops, influence is likely, because influence has a direction. If it stays the same, it is probably not influence.

### ✍️ Write this in the exam (5 marks)
> An existential test checks whether social influence really exists in a network. Friends may act alike because of influence, homophily or an outside cause. In the shuffle test, the times of users' actions are mixed randomly. If the social correlation falls after shuffling, the order of actions mattered and influence is likely. In the edge-reversal test, edge directions are reversed. If the correlation falls, influence is likely, because influence has a direction.

### 🧠 Quiz
After shuffling, the value does not change. What does it mean?

<details><summary>Answer</summary>

There is no proof of influence. The similarity probably comes from homophily or confounding.
</details>

## 5.5 Influence and actions, influence and interactions

**Priority:** 🟡

| | Influence and **actions** | Influence and **interactions** |
|---|---|---|
| Question | Will you **do** it because friends did? | How much do two people affect each other, judging by how they **talk**? |
| Data | Buying, joining, sharing, liking | Messages, comments, tags, replies |
| Example | 3 friends joined a gym, so you join | You reply to one friend daily, so their influence is strong |

**Action depends on three things:** your friends' actions, your own interests, and time (recent actions matter more).

**Simple way to learn influence from actions:**

```
Influence of A on B = actions B copied from A ÷ actions A did

A shared 10 videos and B shared 4 of them afterwards → 4 ÷ 10 = 0.4
```

This 0.4 can be used as the edge chance in the Independent Cascade model.

**More interaction usually means a stronger tie, and a stronger tie usually means more influence.**

### 🧠 Quiz
A did 20 actions and B copied 5. What is the influence of A on B?

<details><summary>Answer</summary>

5 ÷ 20 = **0.25**
</details>

## 5.6 Influence maximization in viral marketing

**Priority:** 🟡

**Simple idea:** a company has only **k free phones**. Who should get them so that the **most people** finally buy?

- **Viral marketing:** people spread the advert themselves, like a virus.
- **Seed set:** the first k people chosen.
- **Spread:** the expected number of people reached at the end.

![Influence maximization](sna_diagrams/28_influence_max.png)

**Why not just choose the k most popular people?** They may all share the **same** followers. You want people who add **new** followers.

**Greedy algorithm:**

1. Start with an empty seed set.
2. For each person, find how many **new** people they would add.
3. Choose the person who adds the most.
4. Repeat until you have k people.

**Facts that earn marks:**

- Finding the perfect answer is **NP-hard** (too slow for big networks).
- The spread has **diminishing returns** (submodular): each new seed adds less than it would have added earlier.
- Because of this, greedy reaches at least **63%** (1 − 1/e) of the best possible spread, under the IC and LT models.
- **CELF** is a faster version of greedy that skips useless re-checking.

### ✍️ Write this in the exam (15 marks: follow this order)

| Part | What to write | Suggested marks |
|---|---|---|
| 1 | Define viral marketing, seed set and spread | 2 |
| 2 | State the problem: choose k seeds for the biggest spread | 2 |
| 3 | IC and LT models, with diagram 13 | 4 |
| 4 | Greedy steps and the A, E example, with diagram 28 | 4 |
| 5 | NP-hard, diminishing returns, 63%, CELF | 2 |
| 6 | Uses: product launch, health campaign, stopping rumours | 1 |

### 🧠 Quiz
Person X reaches 100 people, all already reached. Person Y reaches 10 new people. Whom do you choose?

<details><summary>Answer</summary>

Y. Only **new** people count.
</details>

---

# Part 6: 2025-26 paper, fully solved

**How to use this:** try each question first, then look.

## Group A (1 mark each, any 10 of 12)

| No. | Question in short | Answer |
|---|---|---|
| i | Is the adjacency matrix of a directed network symmetric? | No, usually not, because A → B does not mean B → A. |
| ii | Undirected vs directed network | Undirected edges work both ways. Directed edges have a direction. |
| iii | Matrix type for an undirected network | Symmetric matrix |
| iv | What is centrality? | A measure of how important a node is in the network |
| v | Is an email network directed? | Yes. Email goes from sender to receiver. |
| vi | Basic components of networks | Nodes and edges |
| vii | What is density? | Actual edges ÷ maximum possible edges |
| viii | What is clustering? | Grouping closely connected nodes together |
| ix | What is eccentricity? | The distance from a node to its farthest node |
| x | What is PageRank used for? | Ranking web pages (nodes) by importance |
| xi | Which centrality shows faster spreading of information? | Closeness centrality |
| xii | What does embeddedness depend on? | The number of common neighbours of the two connected nodes |

## Group B (5 marks each, any 3 of 5)

### Q2. Three stages of spectral clustering (5 marks)

> Spectral clustering groups nodes using the eigenvalues and eigenvectors of a matrix made from the network. It has three stages.
>
> **1. Pre-processing:** The network is written as an adjacency matrix A. A degree matrix D is also made. Then the Laplacian matrix L = D − A is found.
>
> **2. Decomposition:** The eigenvalues and eigenvectors of L are calculated. The eigenvector of the second smallest eigenvalue is chosen. It gives one number to each node.
>
> **3. Grouping:** Nodes with similar numbers are put in the same cluster. For two clusters, positive values form one group and negative values form the other.
>
> *Example:* for the path A–B–C–D the values are 0.65, 0.27, −0.27, −0.65, so the clusters are {A, B} and {C, D}.

Draw diagram [21](sna_diagrams/21_spectral.png) as three boxes with arrows.

### Q3. E–I index for homophily (5 marks)

> Homophily is the tendency of people to connect with similar people. The E–I index measures it by comparing external and internal ties.
>
> **E–I index = (E − I) ÷ (E + I)**
>
> E = number of ties with other groups. I = number of ties within the same group. The value is between −1 and +1.
>
> - −1: all ties are inside the group (complete homophily)
> - 0: equal internal and external ties
> - +1: all ties are outside the group (complete heterophily)
>
> *Example:* if E = 2 and I = 6, then E–I = (2 − 6) ÷ 8 = −0.5. The group prefers its own members, so homophily is present.

### Q4. Clustering coefficient of A and C (5 marks)

![Q4](sna_diagrams/30_bowtie.png)

```
Formula: C(v) = 2e ÷ ( k(k − 1) )
k = number of neighbours,  e = edges between those neighbours

Node A: neighbours = B, C       k = 2
        edge between them: B–C  e = 1
        C(A) = (2 × 1) ÷ (2 × 1) = 1

Node C: neighbours = A, B, D, E      k = 4
        edges between them: A–B, D–E  e = 2
        C(C) = (2 × 2) ÷ (4 × 3) = 4 ÷ 12 = 0.33
```

**Answer: A = 1, C = 0.33**

### Q5. Closeness centrality of all nodes (5 marks)

Edges: A–B, A–C, B–C, B–D, C–D, C–E, D–E. So n = 5 and n − 1 = 4. The graph is drawn in [1.5](#15-distance-measures).

| From | A | B | C | D | E | Total | Closeness = 4 ÷ total |
|---|---|---|---|---|---|---|---|
| A | 0 | 1 | 1 | 2 | 2 | 6 | **0.67** |
| B | 1 | 0 | 1 | 1 | 2 | 5 | **0.80** |
| C | 1 | 1 | 0 | 1 | 1 | 4 | **1.00** |
| D | 2 | 1 | 1 | 0 | 1 | 5 | **0.80** |
| E | 2 | 2 | 1 | 1 | 0 | 6 | **0.67** |

**Answer:** C has the highest closeness, so C can reach everyone fastest.

### Q6. Communities using CPM, clique size 3 (5 marks)

![Q6](sna_diagrams/24_cpm.png)

**Step 1. All triangles:** ABC, CDE, DEF, DEG, DFG, EFG

**Step 2. Join triangles that share 2 nodes:**

- CDE and DEF share D, E → join
- DEF and DEG share D, E → join
- DEF and DFG share D, F → join
- DEF and EFG share E, F → join
- ABC and CDE share only C → **do not join**

**Answer: Community 1 = {A, B, C}. Community 2 = {C, D, E, F, G}.** Node C is in both.

## Group C (15 marks each, any 3 of 5)

### Q7. Types of relations or edges (15 marks)

> **Introduction.** A social network is made of nodes and edges. Nodes represent actors such as people or organisations. An edge represents a relation between two actors. Edges can be classified by their structure and by their meaning.
>
> **A. Types based on structure**
>
> 1. **Undirected edge:** The relation is mutual and has no arrow. *Example:* Facebook friendship.
> 2. **Directed edge:** The relation goes from one node to another and is shown by an arrow. It may not be returned. *Example:* following someone on Instagram.
> 3. **Unweighted edge:** It shows only whether a relation exists. *Example:* friend or not friend.
> 4. **Weighted edge:** It has a number that shows strength or frequency. *Example:* number of calls between two people.
> 5. **Signed edge:** It is positive or negative. *Example:* trust (+) and distrust (−).
> 6. **Multiplex edge:** Two nodes have more than one kind of relation. *Example:* two people who are colleagues and also friends.
> 7. **Affiliation (two-mode) edge:** It connects a person with a group or event. *Example:* a student and a club.
>
> **B. Types based on meaning**
>
> 1. **Similarity:** Two actors share a place, group or quality. *Example:* studying in the same college.
> 2. **Social relation:** A lasting relation such as kinship (brother), role (boss), feeling (likes) or knowledge (knows).
> 3. **Interaction:** Something done together or to each other. *Example:* talking, emailing or commenting.
> 4. **Flow:** Something moves from one actor to another. *Example:* money, information or disease.
>
> **C. Types based on strength**
>
> **Strong ties** join close friends and family and give support. **Weak ties** join acquaintances and often bring new information from other groups.
>
> **Conclusion.** Choosing the correct edge type is important because it changes the results. For example, a directed network has in-degree and out-degree, but an undirected network has only degree.

Draw the six small pictures from diagram [02](sna_diagrams/02_edge_types.png).

### Q8. Distance-based measures of a whole network (15 marks)

> **Introduction.** Distance-based measures show how far apart the nodes of a network are. The distance d(u, v) is the number of edges in the shortest path between u and v. I explain each measure using a network with edges A–B, A–C, B–C, B–D, C–D, C–E and D–E.

Draw the graph and this table:

| | A | B | C | D | E | Eccentricity |
|---|---|---|---|---|---|---|
| A | 0 | 1 | 1 | 2 | 2 | 2 |
| B | 1 | 0 | 1 | 1 | 2 | 2 |
| C | 1 | 1 | 0 | 1 | 1 | 1 |
| D | 2 | 1 | 1 | 0 | 1 | 2 |
| E | 2 | 2 | 1 | 1 | 0 | 2 |

> 1. **Eccentricity:** The greatest distance from a node to any other node. It belongs to one node, but it is needed for the next measures. Here it is 1 for C and 2 for the others.
> 2. **Diameter:** The largest eccentricity. It is the distance between the two farthest nodes. Diameter = 2. A small diameter means information can reach everyone quickly.
> 3. **Radius:** The smallest eccentricity. Radius = 1.
> 4. **Centre:** The nodes whose eccentricity equals the radius. Centre = {C}. These are good places to start spreading news.
> 5. **Periphery:** The nodes whose eccentricity equals the diameter. Periphery = {A, B, D, E}.
> 6. **Average path length:** The average distance over all pairs. Total distance = 13 and number of pairs = 10, so the average = 1.3.
> 7. **Wiener index:** The sum of the distances of all pairs. Here it is 13.
> 8. **Global efficiency:** The average of 1 ÷ distance over all pairs. (7 × 1 + 3 × 0.5) ÷ 10 = 0.85. A higher value means easier communication.
>
> **Note:** If a network is disconnected, some distances are infinite. Then the measures are usually found for the largest connected part. Global efficiency can still be used, because 1 ÷ infinity is taken as 0.
>
> **Conclusion.** Social networks usually have a small average path length even when they are very large. This is called the small-world property.

### Q9. Similarity and modularity (15 marks)

**(a) Formulas (2 marks).** N(x) means the set of neighbours of x.

```
Jaccard(x, y) = |N(x) ∩ N(y)| ÷ |N(x) ∪ N(y)|
Cosine(x, y)  = |N(x) ∩ N(y)| ÷ √( |N(x)| × |N(y)| )
```

**(b) Calculation (4 marks)**

![Q9](sna_diagrams/15_similarity.png)

```
Jaccard (v4, v3):
  N(v4) = {v2, v6}        N(v3) = {v1, v2, v5}
  Common = {v2} → 1       All = {v1, v2, v5, v6} → 4
  Jaccard = 1 ÷ 4 = 0.25

Cosine (v2, v5):
  N(v2) = {v1, v3, v4} → 3     N(v5) = {v3, v6} → 2
  Common = {v3} → 1
  Cosine = 1 ÷ √(3 × 2) = 1 ÷ √6 = 0.41
```

**(c) Modularity (9 marks)**

> **Note about the question:** it says "with the given communities", but the scanned paper does not show which nodes are in which community. The scan is black and white, so colours may have been lost. I have taken **{A, B} and {C, D}**. If your paper marks other groups, use the same table with those groups.

The network is A–B, B–C, C–D. So m = 3 and 2m = 6. Degrees: A = 1, B = 2, C = 2, D = 1.

| Community | L | d | L ÷ m | (d ÷ 2m)² | Result |
|---|---|---|---|---|---|
| {A, B} | 1 | 1 + 2 = 3 | 1/3 | (3/6)² = 1/4 | 1/3 − 1/4 = 1/12 |
| {C, D} | 1 | 2 + 1 = 3 | 1/3 | (3/6)² = 1/4 | 1/3 − 1/4 = 1/12 |

```
Q = 1/12 + 1/12 = 2/12 = 1/6 = 0.167
```

**Answer: Q = 0.167.** It is positive, so this grouping is better than luck.

**For 9 marks, also write:** the formula Q = Σ [ L/m − (d/2m)² ], the meaning of each letter, and the final one-line meaning.

### Q10. Group-centric community detection (15 marks)

> **Introduction.** A community is a group of nodes with many connections inside and few outside. In node-centric methods, every member must satisfy a condition. In group-centric methods, the **whole group** must satisfy a condition, so a few members may have fewer connections.
>
> **1. Dense communities (quasi-clique).** A clique needs every possible edge, which is too strict for real networks. A quasi-clique needs only a fraction γ of them. A group with V nodes and E edges is a γ-dense quasi-clique if
>
> **E ÷ ( V(V − 1) ÷ 2 ) ≥ γ**
>
> *Example:* 5 nodes have 10 possible edges. If 9 exist, the density is 0.9. For γ = 0.8 it is a community.
>
> *Finding it:* (i) Take a part of the network and find a dense group by local search. (ii) Remove nodes whose degree is too low to be in a bigger dense group. (iii) Repeat until the network is small enough to search fully.
>
> **2. Balanced communities.** Cutting the fewest edges may separate only one node. Ratio cut divides the cut by the number of nodes in the group. Normalized cut divides it by the total degree of the group. Spectral clustering is used to solve these.
>
> **3. Robust communities.** The group should stay connected even if some nodes leave. A k-connected group stays connected when any fewer than k nodes are removed.
>
> **4. Modular communities.** The group should have more inside edges than expected by chance. This is measured by modularity, Q = Σ [ L/m − (d/2m)² ]. We choose the grouping with the highest Q.
>
> **5. Hierarchical communities.** Small groups exist inside bigger groups. The Girvan–Newman method removes the edge with the highest betweenness again and again. The result is shown as a dendrogram.
>
> **Conclusion.** Group-centric methods are more flexible than cliques and suit real networks, where not everyone knows everyone.

Draw diagram [25](sna_diagrams/25_group_centric.png), and one 5-node group with one edge missing.

### Q11. Which network is more centralized? (15 marks)

Network 1 is a star with A in the middle. Network 2 is complete, so everyone is joined to everyone. In both, n = 4.

**(a) Using closeness (8 marks).** Closeness = (n − 1) ÷ total distance = 3 ÷ total.

| Node | Network 1 total | Closeness | Gap from 1 | Network 2 total | Closeness | Gap from 1 |
|---|---|---|---|---|---|---|
| A | 1+1+1 = 3 | 1 | 0 | 3 | 1 | 0 |
| B | 1+2+2 = 5 | 0.6 | 0.4 | 3 | 1 | 0 |
| C | 1+2+2 = 5 | 0.6 | 0.4 | 3 | 1 | 0 |
| D | 1+2+2 = 5 | 0.6 | 0.4 | 3 | 1 | 0 |
| **Sum of gaps** | | | **1.2** | | | **0** |

```
Biggest possible sum = (n − 1)(n − 2) ÷ (2n − 3) = (3 × 2) ÷ 5 = 1.2

Network 1 = 1.2 ÷ 1.2 = 1
Network 2 = 0 ÷ 1.2   = 0
```

**(b) Using degree (7 marks)**

| Node | Network 1 degree | Gap from 3 | Network 2 degree | Gap from 3 |
|---|---|---|---|---|
| A | 3 | 0 | 3 | 0 |
| B | 1 | 2 | 3 | 0 |
| C | 1 | 2 | 3 | 0 |
| D | 1 | 2 | 3 | 0 |
| **Sum of gaps** | | **6** | | **0** |

```
Biggest possible sum = (n − 1)(n − 2) = 3 × 2 = 6

Network 1 = 6 ÷ 6 = 1
Network 2 = 0 ÷ 6 = 0
```

**Answer for both parts: Network 1 is more centralized,** because all communication depends on A. In Network 2 everyone is equal.

---

# Part 7: Last-day revision

## All formulas on one page

| Measure | Formula |
|---|---|
| Density (undirected) | 2 × edges ÷ (n(n − 1)) |
| Density (directed) | edges ÷ (n(n − 1)) |
| Degree centrality | friends ÷ (n − 1) |
| Closeness centrality | (n − 1) ÷ total distance |
| Degree centralization | sum of gaps ÷ ((n − 1)(n − 2)) |
| Closeness centralization | sum of gaps ÷ ((n − 1)(n − 2) ÷ (2n − 3)) |
| Clustering coefficient | 2e ÷ (k(k − 1)) |
| Jaccard | shared ÷ all different friends |
| Cosine | shared ÷ √(friends of x × friends of y) |
| Modularity | add up [ L/m − (d/2m)² ] |
| E–I index | (E − I) ÷ (E + I) |
| Laplacian | L = D − A |
| KL gain | D(x) + D(y) − 2 (if they are friends) |
| CPM joining rule | share k − 1 nodes |

## Do not mix these up

| This | Is not this |
|---|---|
| Centrality = one node | Centralization = whole network |
| Closeness = reaches everyone fast | Betweenness = stands between others |
| Radius = smallest eccentricity | Diameter = biggest eccentricity |
| Homophily = similar, then friends | Influence = friends, then similar |
| Agglomerative = join | Divisive = split |
| IC = one chance per friend | LT = enough friends |
| Jaccard = divide by all different friends | Cosine = divide by a square root |
| Link prediction = will they connect? | Entity resolution = are they the same? |

## More one-mark questions

| Question | Answer |
|---|---|
| What is a clique? | A group where every node is connected to every other node |
| What is a bridge? | An edge whose removal disconnects the network |
| What is in-degree? | The number of incoming edges |
| What is a hub? | A node with very many connections |
| What is the diameter? | The longest shortest path |
| Density of a complete network? | 1 |
| Clustering coefficient of the centre of a star? | 0 |
| What is homophily? | Similar people tend to connect |
| What is triadic closure? | Two people with a common friend tend to become friends |
| Who gave "the strength of weak ties"? | Mark Granovetter |
| Which method finds overlapping communities? | Clique Percolation Method |
| What does Girvan–Newman remove? | The edge with the highest betweenness |
| Name the two main steps of MCL. | Expansion and inflation |
| Name the three phases of multi-level partitioning. | Coarsening, initial partitioning, uncoarsening |
| What is a Fiedler vector? | The eigenvector of the second smallest eigenvalue of the Laplacian |
| What is a seed set? | The first people chosen to spread a message |
| What is viral marketing? | Marketing in which people spread the message themselves |

## Build any 15-mark answer

1. **Definition** (2 lines)
2. **Diagram** with labels
3. **Points with headings**, each with one real-life example
4. **Formula and a small calculation**, if there is one
5. **Uses, or good and bad points**
6. **Conclusion** (1 line)

| If this long question comes | Use these sections |
|---|---|
| Explain centrality measures | 2.1, 2.2, 2.3, 2.6 |
| Explain tie strength and its role | 3.1 |
| Explain network propagation | 3.2 |
| Explain link prediction methods | 3.4 |
| Explain community detection algorithms | 4.5 to 4.9, and the table in 4.10 |
| Homophily versus influence, and how to test | 5.2, 5.3, 5.4 |
| Influence maximization | 5.6 |

## In the exam hall

- Numericals can earn **full marks**, so choose them if you have practised.
- Always write the **formula first**, then the numbers, then the answer.
- Draw the graph again and **label it**.
- If something in a question is unclear, write "I assume that…" and continue.
- Attempt all the required questions. A half answer gets some marks, a blank gets none.


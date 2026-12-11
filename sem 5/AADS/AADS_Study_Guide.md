# AADS (DSC-13): Class Test Crash Course: Bellman-Ford (KT 6.8) + Network Flows (KT 7.1)

**Test syllabus (from WhatsApp):** Bellman-Ford **6.8**, Network flows **7.1**, *"From Reference 3 (Kleinberg and Tardos) as mentioned in the guidelines"*.

Sources: `guidelines.pdf` (DU tentative guidelines: Unit 5 → **6.8 [3]**, Unit 7 → **7.1 [3]**), `DU_Official_Syllabus_DSC13_AADS.pdf`, Kleinberg & Tardos *Algorithm Design* (1st ed.) §6.8 and §7.1, Kevin Wayne's official KT slides in `books/KT_official_slides/`. Past papers: `PYQs/AADS_PYQs_Transcribed.md`. **The only past AADS paper (2025) asks exactly these: Bellman-Ford numerical + negative cycles (Q2(b), 8 marks), the bottleneck/augment proof (Q1(d), 5 marks), and a Ford-Fulkerson numerical (Q6(b), 8 marks). All three are solved below (⭐).**

> **How to use this:** read Part A, then do the A-questions in `AADS_Class_Test_Sprint.md`. Then Part B and the B-questions. The **🧠 intuition** boxes make it stick; the **✍️ worked examples** are what tests ask. Every number in this file was checked by running the algorithm in code.

## ⏱️ Your plan (≈ 4 hours of work, then sleep)

| Time | What | Why |
|---|---|---|
| 0:00 – 0:25 | A1–A3: the problem, why Dijkstra fails, negative cycles | Easy theory marks; sets up the DP |
| 0:25 – 1:05 | A4–A6: OPT(i, v), the recurrence, the algorithm, O(mn) | **The core of 6.8.** Memorise the recurrence |
| 1:05 – 1:45 | A7–A9: the table numerical (KT Fig 6.23) + source version + negative-cycle check | **Numericals = most marks** |
| 1:45 – 2:00 | Break | |
| 2:00 – 2:30 | B1–B3: flow network, flow, value, why greedy fails | Definitions are free marks |
| 2:30 – 3:10 | B4–B6: residual graph, augment, Ford-Fulkerson | **The core of 7.1** |
| 3:10 – 3:45 | B7–B8: full FF numerical with backward edge; termination and O(mC) | Numericals + the "prove it terminates" question |
| 3:45 – 4:00 | Formula sheet at the end | Re-read before sleeping and once on waking |

---

# PART A: Bellman-Ford / Shortest Paths in a Graph (KT §6.8)

## A1. The problem

Directed graph **G = (V, E)**, n = |V| nodes, m = |E| edges. Every edge (v, w) has a cost **c_vw**, which **may be negative**.

KT states it as **single-destination**: given a target node **t**, find the minimum-cost path from **s** (and in fact from every node v) **to t**. The cost of a path P is the sum of its edge costs, c(P) = Σ_{(v,w)∈P} c_vw.

KT considers two problems:
1. **Shortest path:** if G has **no negative cycles**, find a minimum-cost s → t path.
2. **Negative cycle detection:** decide whether G has a negative cycle. KT does this in §6.10, which isn't on your test, but it's a one-line add-on (see A8).

**Why negative costs?** KT's motivation: nodes are agents in a financial setting. c_vw is the **cost** of a transaction where we buy from v and sell to w, and a **negative cost = a profit**. The cheapest path is the most profitable sequence of transactions. Other examples: currency arbitrage, and a chemical process where some steps release energy.

**Negative cycle** = a directed cycle C with Σ_{(v,w)∈C} c_vw < 0.

🧠 **Intuition:** with a negative cycle on the way to t, you can loop around it forever and make the cost → −∞. So "shortest path" stops being meaningful. That's why problem 1 assumes there isn't one.

## A2. Why the "obvious" fixes fail (a favourite 2–3 mark question)

### Fix 1: Just run Dijkstra.
Dijkstra is **greedy**: once it pulls a node out of the queue, that node's distance is final. That's only safe when every edge is ≥ 0, because then a longer detour can never come back cheaper.

✍️ **Counterexample (KT Fig 6.21a style):** edges **s→t = 2**, **s→u = 3**, **u→t = −2**.
- Dijkstra from s: neighbours t (2) and u (3). It picks **t = 2** and declares it final.
- But **s→u→t = 3 + (−2) = 1 < 2**. Dijkstra is wrong.

### Fix 2: Add a big constant M to every edge so that all costs are ≥ 0.
Doesn't work. A path with k edges gets **+kM**, so paths with **more edges are penalised more**, and the shortest path can change.

✍️ Same graph, add M = 2: s→t = 4, s→u = 5, u→t = 0. Now the best path is s→t (4), not s→u→t (5). The answer changed, so the transformation is invalid.

🧠 **Exam line:** "Adding a constant changes path costs by (constant × number of edges), so it favours paths with fewer edges and doesn't preserve shortest paths."

## A3. The key structural fact: (6.22)

> **(6.22)** If G has no negative cycles, then there is a shortest path from s to t that is **simple** (it doesn't repeat nodes), and hence has **at most n − 1 edges**.

**Proof (memorise, 3 marks):**
- Take a shortest s–t path P that uses the fewest edges among all shortest paths.
- Suppose P repeats a node v. Then P contains a cycle C (from v back to v).
- Since there are no negative cycles, c(C) ≥ 0.
- Delete C from P. The new path is still an s–t path, its cost is c(P) − c(C) ≤ c(P), and it has fewer edges.
- If c(C) > 0 this contradicts P being shortest. If c(C) = 0 it contradicts P having the fewest edges. So P is simple.
- A simple path visits ≤ n nodes, so it has ≤ **n − 1 edges**. ∎

🧠 **Why it matters:** we only ever need to look at paths with **up to n − 1 edges**. That gives the DP a natural index i = number of edges allowed, running from 0 to n − 1.

## A4. The DP: subproblems and recurrence (the heart of 6.8)

**Subproblem:**
> **OPT(i, v)** = the minimum cost of a **v–t path that uses at most i edges**.

**Goal:** **OPT(n − 1, s)**, by (6.22). In fact OPT(n − 1, v) for every v gives all the shortest distances to t at once.

**Base case (i = 0):** with 0 edges, you can only "be at" t.
- OPT(0, t) = 0
- OPT(0, v) = ∞ for every v ≠ t

**Recurrence: think about the optimal path P for OPT(i, v):**
- **Case 1:** P uses **at most i − 1** edges. Then OPT(i, v) = OPT(i − 1, v).
- **Case 2:** P uses **exactly i** edges. Let its **first edge be (v, w)**. The rest of P is a w–t path with ≤ i − 1 edges, and it must be the best one. So OPT(i, v) = c_vw + OPT(i − 1, w).

> **(6.23)** If i > 0 then
> **OPT(i, v) = min( OPT(i − 1, v),  min_{w ∈ V} [ OPT(i − 1, w) + c_vw ] )**

(The inner min runs over every w with an edge (v, w).)

🧠 **Intuition:** "The cheapest way from v to t in ≤ i hops is either the best way in ≤ i − 1 hops, or take one first hop to a neighbour w and then the best way from w in ≤ i − 1 hops." That's the **Bellman equation**.

⚠️ **Common mistake:** writing "exactly i edges". The subproblem is **at most** i edges. That's why Case 1 exists, and why OPT(i, v) never increases as i grows.

## A5. The algorithm (KT's Shortest-Path)

```
Shortest-Path(G, s, t)
  n = number of nodes in G
  Array M[0 .. n−1, V]
  M[0, t] = 0  and  M[0, v] = ∞  for all other v ∈ V
  For i = 1, ..., n − 1
     For v ∈ V in any order
        M[i, v] = min( M[i−1, v],  min_{w ∈ V} ( M[i−1, w] + c_vw ) )
     Endfor
  Endfor
  Return M[n − 1, s]
```

> **(6.24)** The Shortest-Path method correctly computes the minimum cost of an s–t path in any graph that has **no negative cycles**, and runs in **O(n³)** time.

**Why O(n³):** the table has n × n = n² entries, and each entry takes a min over up to n nodes w, so O(n) time each.

### A5.1 Improving the time to O(mn): (6.25)
Computing M[i, v] only needs the edges **leaving v**. Let n_v = the number of edges out of v. Then entry (i, v) costs O(n_v), and one whole round over all v costs Σ_v n_v = **O(m)**. With n − 1 rounds the total is:

> **(6.25)** The Shortest-Path method can be implemented in **O(mn)** time.

(Note m ≤ n², so O(mn) is never worse than O(n³), and is much better on sparse graphs.)

### A5.2 Improving memory to O(n): a single array
Keep one value **M[v]** per node instead of an n × n table:
```
M[v] = min( M[v],  min_{w ∈ V} ( c_vw + M[w] ) )
```
Each round just updates M in place. Space drops from O(n²) to **O(n)** (plus the input).

> **(6.26)** Throughout the algorithm, M[v] is the length of **some** path from v to t, and after i rounds of updates the value M[v] is **no larger** than the length of the shortest path from v to t using at most i edges.

🧠 **Why "no larger" and not "equal":** with in-place updates, round i may already use values updated earlier in the *same* round, so it can find even better (longer) paths sooner. That's never wrong, because M[v] is always the cost of a real path. It just converges faster.

### A5.3 Recovering the actual path: the pointer graph
Keep **first[v]** = the first node after v on the current best path (the w that achieved the min). The edges (v, first[v]) form the **pointer graph P**.

> **(6.27)** If the pointer graph P contains a cycle C, then this cycle **must have negative cost**.
>
> **(6.28)** Suppose G has no negative cycles, and consider the pointer graph P at the termination of the algorithm. For each node v, the path in P from v to t is a shortest v–t path in G.

So, with no negative cycles: follow first[v] → first[first[v]] → … → t.

### A5.4 Early termination
If a whole round (iteration i) changes **no** M[v] value, nothing will ever change again, so you can **stop early**. In the worst case you still need n − 1 rounds.

**Complexity summary:**

| Version | Time | Space |
|---|---|---|
| Table M[i, v], naive inner min | O(n³) | O(n²) |
| Table, scanning only out-edges | **O(mn)** | O(n²) |
| Single array M[v] + first[v] | **O(mn)** | **O(m + n)** (O(n) extra) |

## A6. KT's version vs. the "source" version you coded in lab

| | **KT §6.8 (your test)** | CLRS / lab program |
|---|---|---|
| Fixed node | the **destination t** | the **source s** |
| Computes | cost of the best path **v → t** for every v | cost of the best path **s → v** for every v |
| Update | OPT(i, v) uses edges **leaving** v: min_w (c_vw + OPT(i−1, w)) | "relax" edges **entering** v: d[v] = min(d[v], d[u] + w(u, v)) |
| Base | M[0, t] = 0, others ∞ | d[s] = 0, others ∞ |
| Rounds | n − 1 | n − 1 |

They're mirror images: the same DP run on the reversed graph. **If the question says "from source s", use the source version. If it says "to t", or uses OPT(i, v) notation, use KT.** Both run in O(mn).

## A7. ✍️ Worked example 1: KT Figure 6.23 (destination t)

Edges (cost): **a→b −4, a→t −3, b→d −1, b→e −2, c→b 8, c→t 3, d→a 6, d→t 4, e→c −3, e→t 2**. Here n = 6, so we fill columns i = 0..5.

**How to fill a cell M[i, v]:** look only at the **previous column**. M[i, v] = min( M[i−1, v], over every edge v→w of c_vw + M[i−1, w] ).

| node | i=0 | i=1 | i=2 | i=3 | i=4 | i=5 |
|---|---|---|---|---|---|---|
| **t** | 0 | 0 | 0 | 0 | 0 | 0 |
| **a** | ∞ | −3 | −3 | −4 | −6 | −6 |
| **b** | ∞ | ∞ | 0 | −2 | −2 | −2 |
| **c** | ∞ | 3 | 3 | 3 | 3 | 3 |
| **d** | ∞ | 4 | 3 | 3 | 2 | 0 |
| **e** | ∞ | 2 | 0 | 0 | 0 | 0 |

A few cells worked out (write lines like these in the test):
- M[1, a] = min(∞, a→b: −4 + ∞, a→t: −3 + 0) = **−3**
- M[2, b] = min(∞, b→d: −1 + 4, b→e: −2 + 2) = min(3, 0) = **0**
- M[3, a] = min(−3, a→b: −4 + M[2, b] = −4 + 0, a→t: −3 + 0) = **−4**
- M[4, a] = min(−4, −4 + M[3, b] = −4 + (−2)) = **−6**
- M[4, d] = min(3, d→a: 6 + M[3, a] = 6 − 4, d→t: 4) = **2**
- M[5, d] = min(2, 6 + M[4, a] = 6 − 6) = **0**

**Shortest paths (follow the edge that achieved each min):**
- d → a → b → e → c → t: 6 − 4 − 2 − 3 + 3 = **0** ✓ (uses 5 edges = n − 1, which is why we needed column 5)
- a → b → e → c → t: −4 − 2 − 3 + 3 = **−6** ✓
- b → e → c → t: −2 − 3 + 3 = **−2** ✓

🧠 **Sanity check:** every row is **non-increasing** left to right (because of the "at most i" definition). If a number goes **up**, you made an error.

## A8. ✍️ Worked example 2: source version (CLRS Fig. 24.4, a common test graph)

Vertices s, t, x, y, z. Edges: s→t 6, s→y 7, t→x 5, t→y 8, t→z −4, x→t −2, y→x −3, y→z 9, z→x 7, z→s 2. Source **s**.

**Table method (each column uses only the previous column, so the answer doesn't depend on edge order):** d_i[v] = min( d_{i−1}[v], min over edges u→v of d_{i−1}[u] + w(u, v) ).

| v | i=0 | i=1 | i=2 | i=3 | i=4 |
|---|---|---|---|---|---|
| s | 0 | 0 | 0 | 0 | 0 |
| t | ∞ | 6 | 6 | **2** | 2 |
| x | ∞ | ∞ | 4 | 4 | 4 |
| y | ∞ | 7 | 7 | 7 | 7 |
| z | ∞ | ∞ | 2 | 2 | **−2** |

- i = 2: x = y + (−3) = 7 − 3 = 4; z = t + (−4) = 6 − 4 = 2
- i = 3: t = x + (−2) = 4 − 2 = 2
- i = 4: z = t + (−4) = 2 − 4 = −2

**Final:** d(s) = 0, d(t) = 2, d(x) = 4, d(y) = 7, d(z) = −2. Predecessors: t ← x, x ← y, y ← s, z ← t. Shortest-path tree: **s → y → x → t → z**.

(If you relax edges **in place** in the fixed order (t,x),(t,y),(t,z),(x,t),(y,x),(y,z),(z,x),(z,s),(s,t),(s,y), you reach the same final answer; the intermediate rows differ. Always **state which method you use**.)

## A8½. ⭐ The actual 2025 DU exam question (Q2(b), 5 + 3 marks)

> *Consider the weighted directed graph with nodes A, B, C, D and edges A→B (3), A→C (−2), B→D (2), C→B (−1), D→A (1). Use the Bellman-Ford algorithm to find the shortest path from vertex A to D. Can we find the shortest path in a graph if it contains a negative cycle? Support your answer with proper arguments.*

**Part 1 (5 marks).** n = 4, so we need n − 1 = **3** rounds. Source A.

| v | i=0 | i=1 | i=2 | i=3 |
|---|---|---|---|---|
| A | 0 | 0 | 0 | 0 |
| B | ∞ | 3 | **−3** | −3 |
| C | ∞ | −2 | −2 | −2 |
| D | ∞ | ∞ | 5 | **−1** |

- i = 1: B = A + 3 = 3; C = A − 2 = −2
- i = 2: B = min(3, C + (−1) = −2 − 1) = −3; D = B + 2 = 3 + 2 = 5 (using the *previous* column's B = 3)
- i = 3: D = min(5, B + 2 = −3 + 2) = −1. Nothing changes afterwards.

**Shortest path A → C → B → D, cost −2 − 1 + 2 = −1.** (Check for negative cycles: the only cycles are A→B→D→A = 3 + 2 + 1 = 6 and A→C→B→D→A = −2 − 1 + 2 + 1 = 0. Neither is negative, so the answer is valid. A 4th round changes nothing.)

*KT form (destination t = D):* OPT(3, A) = −1, the same answer.

**Part 2 (3 marks): negative cycle ⇒ no.** If a negative cycle C (c(C) < 0) lies on some path from s to t, then we can go round C k times: the cost is c(P) + k·c(C) → −∞ as k → ∞. No path has a minimum cost, so the "shortest path" is **undefined**. (Only *simple* shortest paths exist then, and finding those is NP-hard.) Bellman-Ford **detects** this: an n-th round in which some value still decreases means a negative cycle. Without a negative cycle, (6.22) says the shortest path is simple, with ≤ n − 1 edges, so n − 1 rounds suffice.

## A9. Detecting a negative cycle (one extra pass)

After n − 1 rounds, do **one more** round (round n). **If any value still decreases, G has a negative cycle** reachable from s (or one that can reach t, in KT's version). Reason: without negative cycles, (6.22) says n − 1 edges are enough, so values must have stabilised.

KT's equivalent statement (6.10): **OPT(n, v) = OPT(n − 1, v) for all v ⟺ no negative cycle** (with an edge from every node to t added). Also by (6.27), a cycle in the pointer graph means a negative cycle.

✍️ **Example:** s→a 3, a→b 2, b→c −4, c→a 1, c→t 2. Cycle a→b→c→a = 2 − 4 + 1 = **−1 < 0**.
In-place passes (edges relaxed in the order listed), with n = 5 so n − 1 = 4 passes:

| after pass | a | b | c | t |
|---|---|---|---|---|
| 1 | 2 | 5 | 1 | 3 |
| 2 | 1 | 4 | 0 | 2 |
| 3 | 0 | 3 | −1 | 1 |
| 4 | −1 | 2 | −2 | 0 |

**Extra pass 5:** edge a→b gives d(a) + 2 = −1 + 2 = 1 < 2 = d(b), so **a value still decreases → negative cycle**. The values drop by 1 every lap around the cycle, forever, and no shortest paths exist.

## A10. Bellman-Ford vs Dijkstra (comparison table)

| | Dijkstra | Bellman-Ford |
|---|---|---|
| Design paradigm | Greedy | **Dynamic programming** |
| Negative edges | ❌ may give wrong answer | ✅ allowed |
| Negative cycles | ❌ | ✅ can **detect** them (no shortest path exists) |
| Time | O(m log n) with a heap | **O(mn)** |
| Idea | Finalise the closest unsettled node | Allow 1, 2, …, n − 1 edges and improve all estimates |
| Use | Road maps, non-negative weights | Finance/arbitrage, distance-vector routing (RIP) |

**Why it's dynamic programming:** (i) **subproblems** OPT(i, v), polynomially many (n²); (ii) **optimal substructure**: the rest of an optimal path after the first edge is an optimal w–t path with ≤ i − 1 edges; (iii) **overlapping subproblems**: OPT(i − 1, w) is reused by every node with an edge into w; (iv) a natural order (increasing i) in which to fill the table.

---

# PART B: Network Flows: Max-Flow and Ford-Fulkerson (KT §7.1)

## B1. Flow networks

A **flow network** is a directed graph G = (V, E) with:
- a **capacity c_e ≥ 0** on every edge e,
- a single **source s ∈ V** (where flow is generated),
- a single **sink t ∈ V** (where flow is absorbed),
- every other node is an **internal node**.

**KT's simplifying assumptions (state them, they're easy marks):**
1. **No edge enters s**, and **no edge leaves t**.
2. There is **at least one edge incident to each node**.
3. **All capacities are integers.**

🧠 **Intuition:** a network of pipes. Capacity = pipe width. Water is pumped in at s and drained at t. How much water per second can you push through?

## B2. Flow: definition

An **s–t flow** is a function **f : E → ℝ⁺** (f(e) = the amount of flow on edge e) satisfying:

**(i) Capacity condition:** for each e ∈ E, **0 ≤ f(e) ≤ c_e**.

**(ii) Conservation condition:** for each node v **other than s and t**,
  **Σ_{e into v} f(e) = Σ_{e out of v} f(e)**,
i.e. **f^in(v) = f^out(v)** (flow in = flow out).

Notation: f^in(v) = Σ_{e into v} f(e), and f^out(v) = Σ_{e out of v} f(e).

**Value of a flow:** **v(f) = f^out(s) = Σ_{e out of s} f(e)**. (By conservation this also equals f^in(t).)

**Maximum-Flow Problem:** given a flow network, find a flow of **maximum possible value**.

## B3. Why greedy fails (KT Figures 7.2 – 7.4): **memorise this example**

Network: **s→u 20, s→v 10, u→v 30, u→t 10, v→t 20**.

**Greedy idea:** find an s–t path where every edge has f(e) < c_e, push as much as possible, and repeat.
- Push 20 along **s → u → v → t** (bottleneck = min(20, 30, 20) = 20).
- Now s→u is full (20/20) and v→t is full (20/20). Look for another path with spare room: s→v is free (0/10), but v→t is full, and **u→t can only be reached from u, which we can't enter (s→u full)**. Greedy is **stuck at 20**.

**But the maximum is 30:** send 10 on s→u→t, 10 on s→u→v→t, and 10 on s→v→t.

🧠 **The fix:** we need to be able to **undo** flow. Push 10 units **backward** along u→v (i.e. cancel 10 of the 20 on u→v). This "reroutes" flow: the 10 units arriving at v from s→v go on to t, and the 10 units at u that were going to v now go u→t instead. The **residual graph** formalises "push forward on spare capacity, or push back on existing flow".

## B4. The residual graph G_f

Given a flow network G and a flow f, the **residual graph G_f** has:
- **the same node set** as G;
- for each edge e = (u, v) of G with **f(e) < c_e**: a **forward edge (u, v)** with **residual capacity c_e − f(e)** (how much more we can push);
- for each edge e = (u, v) of G with **f(e) > 0**: a **backward edge (v, u)** with **residual capacity f(e)** (how much we can undo).

G_f has **at most 2m edges** (each edge of G gives ≤ 1 forward + ≤ 1 backward edge).

✍️ **Residual graph of the KT example after pushing 20 on s→u→v→t:**

| Edge of G | f / c | Forward edge in G_f | Backward edge in G_f |
|---|---|---|---|
| s→u | 20/20 | none (full) | **u→s : 20** |
| s→v | 0/10 | **s→v : 10** | none (f = 0) |
| u→v | 20/30 | **u→v : 10** | **v→u : 20** |
| u→t | 0/10 | **u→t : 10** | none |
| v→t | 20/20 | none (full) | **t→v : 20** |

**Augmenting path in G_f:** **s → v → u → t** (it uses the **backward** edge v→u). Bottleneck = min(10, 20, 10) = **10**. After augmenting: s→u 20, s→v 10, u→v **10** (= 20 − 10), u→t 10, v→t 20. **Value = 30** ✓, and now t is unreachable from s in G_f, so it's optimal.

## B5. Augmenting along a path

An **augmenting path** is a **simple s–t path P in G_f**.
**bottleneck(P, f)** = the **minimum residual capacity** of any edge on P.

```
augment(f, P)
  Let b = bottleneck(P, f)
  For each edge (u, v) ∈ P
     If e = (u, v) is a forward edge then
        increase f(e) in G by b
     Else ((u, v) is a backward edge, and let e = (v, u))
        decrease f(e) in G by b
     Endif
  Endfor
  Return(f)
```

⭐ **Why is bottleneck(P, f) always > 0? (2025 Q1(d), 2 marks)** By construction, G_f contains a forward edge only when c_e − f(e) > 0, and a backward edge only when f(e) > 0. So **every** edge of G_f has residual capacity > 0, and the minimum over the (finitely many, ≥ 1) edges of P is > 0. With integer capacities it's ≥ 1.

> **(7.1)** f′ (the result of augment) is a flow in G.

**Proof sketch (5 marks; know both conditions):**
- **Capacity:** for a forward edge, 0 ≤ f(e) ≤ f′(e) = f(e) + b ≤ f(e) + (c_e − f(e)) = c_e, since b ≤ the residual capacity c_e − f(e). For a backward edge, c_e ≥ f(e) ≥ f′(e) = f(e) − b ≥ f(e) − f(e) = 0, since b ≤ f(e).
- **Conservation:** take any internal node v on P. P enters v on one edge and leaves on another. Four cases (forward/forward, forward/backward, backward/forward, backward/backward). In each one the **net change in f^in(v) − f^out(v) is 0**. For example, forward-in/forward-out: f^in and f^out both rise by b. Forward-in/backward-out: the backward edge leaving v in G_f is an edge **into** v in G whose flow drops by b, so f^in(v) gains b on one edge and loses b on another. Nodes not on P are untouched. ∎

## B6. The Ford-Fulkerson algorithm

```
Max-Flow
  Initially f(e) = 0 for all e in G
  While there is an s–t path in the residual graph G_f
     Let P be a simple s–t path in G_f
     f′ = augment(f, P)
     Update f to be f′
     Update the residual graph G_f to be G_f′
  Endwhile
  Return f
```

🧠 **In one line:** start with zero flow, and keep finding a path from s to t in the residual graph and pushing its bottleneck along it, until no path exists.

### Termination and running time (the "analysis" question)

> **(7.2)** At every intermediate stage of the Ford-Fulkerson Algorithm, the flow values {f(e)} and the residual capacities in G_f are **integers**.

*Proof:* induction. Initially everything is 0 or c_e (integers). The bottleneck is a min of integers, so it's an integer, and adding or subtracting it keeps everything integral. ∎

> **(7.3)** Let f be a flow in G, and let P be a simple s–t path in G_f. Then **v(f′) = v(f) + bottleneck(P, f)**, and since bottleneck(P, f) > 0, **v(f′) > v(f)**.

*Proof:* the first edge of P leaves s. Since G has **no edges entering s**, this edge must be a **forward** edge, so its flow increases by b. P is simple, so it doesn't return to s, and no other edge out of s changes. So f^out(s) increases by exactly b. ∎

Let **C = Σ_{e out of s} c_e** (the total capacity leaving s). Clearly **v(f) ≤ C** for every flow.

> **(7.4)** Suppose, as above, that all capacities in the flow network G are integers. Then the Ford-Fulkerson Algorithm **terminates in at most C iterations** of the While loop.

*Proof:* by (7.2) and (7.3), each iteration raises the value by at least 1 (it's a positive integer). The value starts at 0 and can never exceed C. ∎

> **(7.5)** Suppose, as above, that all capacities in the flow network G are integers. Then the Ford-Fulkerson Algorithm can be implemented to run in **O(mC)** time.

*Proof:* there are ≤ C iterations. Per iteration: G_f has ≤ 2m edges, so finding an s–t path with BFS or DFS takes **O(m + n) = O(m)** (we assume m ≥ n/2, since every node has an incident edge). Augmenting takes O(n), and rebuilding G_f takes O(m). So it's O(m) per iteration and O(mC) total. ∎

⚠️ **O(mC) is pseudo-polynomial:** it depends on the *numeric value* of the capacities, not just on the input size. **Bad example:** s→u 100, s→v 100, u→v 1, u→t 100, v→t 100. If FF keeps alternating between s→u→v→t and s→v→u→t (through the backward edge), each augmentation adds only **1**, so it takes **200 iterations** instead of 2. (Choosing good paths, KT §7.3 or Edmonds-Karp's shortest path, fixes this. That's beyond 7.1, but a nice one-liner.)

## B7. ✍️ Worked example 3: full Ford-Fulkerson with a backward edge

Network (CLRS "Lucky Puck", the most common test graph): **s→1 16, s→2 13, 2→1 4, 1→3 12, 3→2 9, 2→4 14, 4→3 7, 3→t 20, 4→t 4**.

| # | Augmenting path in G_f | Residual capacities on the path | Bottleneck | v(f) |
|---|---|---|---|---|
| 1 | s → 1 → 3 → 2 → 4 → t | 16, 12, 9, 14, 4 | **4** | 4 |
| 2 | s → 2 → 4 → 3 → t | 13, 10, 7, 16 | **7** | 11 |
| 3 | s → 1 → 3 → t | 12, 8, 9 | **8** | 19 |
| 4 | s → 2 → **3** → t (**backward** edge 2→3 cancels 4 units on 3→2) | 6, 4, 5 | **4** | **23** |

After step 4, the residual graph has **no s–t path**. The nodes reachable from s are **{s, 1, 2, 4}**.

**Final flow:** s→1 12/16, s→2 11/13, 2→1 0/4, 1→3 12/12, 3→2 **0/9** (was 4, cancelled), 2→4 11/14, 4→3 7/7, 3→t 19/20, 4→t 4/4.
**Check conservation at node 3:** in = 1→3 (12) + 4→3 (7) = 19; out = 3→t (19) + 3→2 (0) = 19 ✓.
**Max flow = 23.**

*Bonus check (min cut, KT §7.2, not on the test but handy):* the cut A = {s, 1, 2, 4}, B = {3, t} has capacity = 1→3 (12) + 4→3 (7) + 4→t (4) = **23** = v(f). That proves the flow is maximum.

🧠 **Exam presentation tip:** for every iteration, (1) draw or list G_f, (2) highlight the path, (3) write "bottleneck = min(…) = b", (4) update f. Finish by stating "no s–t path in G_f, hence max flow = …".

## B8. ⭐ Worked example 4: **the actual 2025 DU exam question (Q6(b), 8 marks)**

> *Nodes A, B, C, D, S, T: S→A 10, S→C 10, A→B 4, A→C 2, A→D 8, B→T 10, C→D 9, D→B 6, D→T 10. Apply the Ford-Fulkerson algorithm to find the maximum flow from S to T. How does the Ford-Fulkerson algorithm ensure that the flow is maximized?*

(Below, lower-case s, a, b, c, d, t = S, A, B, C, D, T.)

s→a 10, s→c 10, a→b 4, a→c 2, a→d 8, c→d 9, d→b 6, b→t 10, d→t 10.

| # | Path | Bottleneck | Value |
|---|---|---|---|
| 1 | s→a→b→t | min(10, 4, 10) = 4 | 4 |
| 2 | s→a→d→t | min(6, 8, 10) = 6 | 10 |
| 3 | s→c→d→t | min(10, 9, 4) = 4 | 14 |
| 4 | s→c→d→b→t | min(6, 5, 6, 6) = 5 | **19** |

Now c→d is full (9/9) and s→a is full (10/10), so from s you can reach only {s, c}. **Max flow = 19.** (Min cut {s, c} | rest: s→a 10 + c→d 9 = 19 ✓.)

**Final flow:** s→a 10/10, s→c 9/10, a→b 4/4, a→c 0/2, a→d 6/8, c→d 9/9, d→b 5/6, b→t 9/10, d→t 10/10. Conservation at d: in = 6 + 9 = 15, out = 5 + 10 = 15 ✓.

**"How does FF ensure the flow is maximized?"** (i) Every augmentation keeps f a valid flow (7.1) and **strictly increases** v(f) by the bottleneck > 0 (7.3). (ii) With integer capacities, v(f) rises by ≥ 1 each time and is bounded by C, so it **terminates** in ≤ C iterations (7.4). (iii) It stops only when G_f has **no s–t path**. Let A = the nodes reachable from s in G_f. Every edge from A to B is saturated and every edge from B to A carries 0 flow, so v(f) = c(A, B). No flow can exceed any cut's capacity, so f is **maximum** (Max-Flow Min-Cut, KT 7.2). The **backward edges** are what let FF undo bad early choices, which is what makes this possible where greedy fails.

---

# PART C: Where your test topics sit in the full DSC-13 syllabus (for later)

From the new `Guidelines_Algo_AdvancedDS.pdf` ([1] Goodrich, [2] CLRS 4e, [3] Kleinberg-Tardos, [4] Drozdek). It replaces the 7-unit tentative `guidelines.pdf`: lists/vectors/sequences and hashing are gone, and amortized analysis and intractability (P, NP, reductions) are new.

| Unit | Topics | Guideline sections | Hours |
|---|---|---|---|
| 1 | Amortized analysis (aggregate, accounting); intractability: reductions, NP, NP-complete up to (8.12) | Ch 16: 16.1, 16.2 [2]; Ch 8: 8.1, 8.3, 8.4 up to theorem 8.12 [3] | 10 |
| 2 | Brute force, KMP; standard/compressed/suffix tries, search engines; **Ford-Fulkerson for max flow** | 12.3.1, 12.3.3, 12.5 [1]; **7.1 [3]** | 13 |
| 3 | B-trees, 2-4 trees (up to the height vs number of nodes relation; no insertion or deletion); **Bellman-Ford**, union-find → Kruskal | 7.1.1, 7.1.8 [4]; **6.8 [3]**, 4.6 [3] | 16 |
| 4 | Randomized quicksort, randomized select, skip lists | 7.3, 9.2 [2]; 9.4 (intro, 9.4.1) [1] | 6 |

---

# 📋 FORMULA SHEET (read before sleeping and on waking)

**Bellman-Ford (KT 6.8)**
- OPT(i, v) = min cost of a **v → t path using ≤ i edges**
- OPT(0, t) = 0; OPT(0, v) = ∞ for v ≠ t
- **OPT(i, v) = min( OPT(i−1, v), min_w [ c_vw + OPT(i−1, w) ] )**
- Answer = OPT(n − 1, s). Why n − 1: (6.22), no negative cycle ⇒ a simple shortest path exists ⇒ ≤ n − 1 edges
- Time: O(n³) naive → **O(mn)**. Space: O(n²) table → **O(n)** single array M[v]
- (6.26) M[v] is always the cost of some real path, and after round i it's ≤ the best ≤ i-edge path
- Pointer graph first[v]: (6.27) a cycle in it ⇒ negative cost; (6.28) with no negative cycles, it gives the shortest paths
- Stop early if a round changes nothing. Round n still changing ⇒ **negative cycle**
- Dijkstra fails with negative edges (greedy finalisation). Adding a constant fails (penalises paths with more edges)

**Network flow (KT 7.1)**
- Assumptions: no edge into s, none out of t, every node has an incident edge, integer capacities
- Flow: **0 ≤ f(e) ≤ c_e** (capacity), **f^in(v) = f^out(v)** for v ≠ s, t (conservation)
- **v(f) = f^out(s)**
- G_f: forward (u, v) with **c_e − f(e)** if f(e) < c_e; backward (v, u) with **f(e)** if f(e) > 0. At most 2m edges
- bottleneck(P, f) = min residual capacity on P. Forward edge: f += b. Backward edge: f −= b
- (7.1) augment gives a valid flow. (7.2) everything stays an integer. (7.3) v(f′) = v(f) + b > v(f)
- C = Σ capacities out of s. (7.4) ≤ C iterations. (7.5) **O(mC)** time (pseudo-polynomial)
- Stop when G_f has no s–t path. Then (from 7.2) the reachable set A gives a min cut with c(A, B) = v(f)

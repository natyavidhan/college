# AADS · PYQ solutions at a glance

**Algorithms and Advanced Data Structures** (DSC-13, B.Sc. (H) CS, Sem V) · every part of both papers: **2025** (Sr. 5707, Nov-Dec 2025) and **2024** (Sr. 1057, Dec 2024) · 38 parts · topics follow the new guidelines

**How to read:** 🧠 = the picture of the topic · 💡 = the trick for that question · bullets = the working · ✍️ = the order to write it in the exam. Skim the 💡 lines first, then open the working where you need it.

**Short on time?** Do the ⭐ rows first: they were asked in both papers. B-trees (32 marks offered), Ford-Fulkerson (26), amortized analysis (18), Bellman-Ford and Union-Find (16 each) carry the most.

| Unit | Topic | 2025 | 2024 |
|---|---|---|---|
| 1 | Amortized analysis (aggregate, accounting) | Q1(c), Q6(a) | Q7(a) |
| 1 | Reductions: Independent Set ≤p Vertex Cover | Q2(a) | - |
| 1 | NP and certificates (Subset-Sum) | Q1(d) | - |
| 2 | ⭐ KMP (and brute force) | Q3(b) | Q2(a) |
| 2 | ⭐ Standard and compressed tries | Q4(a) | Q4(a) |
| 2 | Suffix tries | Q3(a) | - |
| 2 | ⭐ Search engines, inverted index | Q1(a) | Q1(g) |
| 2 | ⭐ Ford-Fulkerson | Q1(f), Q6(b) | Q1(d), Q6(b) |
| 3 | ⭐ B-trees | Q4(b), Q7(b) | Q3(b), Q7(b) |
| 3 | ⭐ vh-trees (2-4 trees) | Q1(b) | Q1(f) |
| 3 | ⭐ Bellman-Ford | Q2(b) | Q2(b) |
| 3 | ⭐ Union-Find | Q5(b) | Q4(b) |
| 3 | ⭐ Kruskal | Q1(g) | Q1(b) |
| 4 | ⭐ Randomized quicksort | Q1(e) | Q1(c) |
| 4 | ⭐ Randomized select | Q5(a) | Q6(a) |
| 4 | ⭐ Skip lists | Q7(a) | Q5(b) |
| - | Outside the syllabus now (skip) | - | Q1(a), Q5(a), Q1(e), Q3(a) |

Questions: [AADS_PYQs_Transcribed.md](AADS_PYQs_Transcribed.md) · by topic: [AADS_PYQ_Question_Bank.md](AADS_PYQ_Question_Bank.md)

## ⚡ Answer key: one line per question

**Unit 1**
- **2025 Q1(c)** 4-bit counter: charge 2 per 0→1 set, the spare 1 sits on that bit and pays its reset → **amortized 2 = O(1)**
- **2025 Q6(a)** two stacks: ENQUEUE 3 = its push + 2 saved for its one move; DEQUEUE 1 = final pop; credit = 2·|Stack1| ≥ 0 → **O(1) each**
- **2024 Q7(a)** grow by ⌈N/4⌉: copy costs are a geometric series → **T(n) < 6n = O(n)**; grow by a constant k → **Θ(n²), so no**
- **2025 Q2(a)** **S independent ⇔ V − S is a vertex cover**, so map (G, k) → (G, n − k) → Independent Set ≤p Vertex Cover
- **2025 Q1(d)** Subset-Sum brute force tries 2ⁿ subsets → **O(n·2ⁿ)**; in NP because a given subset (certificate) is **checked in O(n)**

**Unit 2**
- **2025 Q3(b)** KMP: f = **0 0 1 1 2 3 0**; first match at **index 10** (0-based) · brute force O(nm) vs KMP **O(n + m)**
- **2024 Q2(a)** KMP: f = **0 0 1 2 0 1 2 3 4**; first match at **index 10** (0-based)
- **2025 Q4(a)** standard trie **64 nodes → compressed 23** (root counted): 41 saved, about 64%
- **2024 Q4(a)** mark word ends (at/ate, bat/batman, …); standard **35 nodes → compressed 13**; compressed = O(s) nodes
- **2025 Q3(a)** substring = prefix of a suffix → walk P down from the root, **O(m)**; NAN found (index 2); genomes: Θ(n²) nodes, too much memory
- **2025 Q1(a)** crawling **collects pages** by following links; indexing **builds the inverted index** (word → pages)
- **2024 Q1(g)** inverted index = **word → occurrence list of pages**, words stored in a compressed trie
- **2025 Q1(f)** residual graph: forward c − f (room left), **backward f (undo)**; example: greedy stuck at 20, backward edge → **30**
- **2025 Q6(b)** Ford-Fulkerson: **max flow 15**; min cut {S} = 10 + 5
- **2024 Q1(d)** G_f holds only positive residuals → **bottleneck > 0** → v(f') = v(f) + b > v(f); f' stays between 0 and c_e
- **2024 Q6(b)** Ford-Fulkerson: **max flow 19**; min cut {S, C} = S→A 10 + C→D 9

**Unit 3**
- **2025 Q4(b)** min keys: root 1, every other node **⌈m/2⌉ − 1**; order-3 final tree **[20] / [15] [25 30]**
- **2025 Q7(b)** delete 3, then 6 (predecessor rule): final **[9] / [5 8] [11 15]**
- **2024 Q3(b)** a split adds height **only when the root splits**; final **[12 22] / [5 7 10 11] [15 18 20] [25 27 30]**, height 2
- **2024 Q7(b)** delete 30, then 50: final **[20 60] / [10] [40] [70]**
- **2025 Q1(b)** vh-tree: at most **1** horizontal link in a row
- **2024 Q1(f)** **longest ≤ 2·shortest + 1**; n_min = 3·2^((h−1)/2) − 2 (odd h), 2^(h/2+1) − 2 (even h)
- **2025 Q2(b)** Bellman-Ford from a: **a 0, b 0, c −1, d 2, e −4**; it fails only with a **negative cycle**
- **2024 Q2(b)** A→D = **−1 via A→C→B→D**; a negative cycle → no shortest path (cost → −∞)
- **2025 Q5(b)** **rank(x) < rank(parent(x))**; rank k needs ≥ 2^k nodes → **rank ≤ ⌊log₂ n⌋**; without union by rank: a chain, Find Θ(n)
- **2024 Q4(b)** array Union-Find: Find **O(1)**, MakeUnionFind **O(n)**, k Unions **O(k log k)** (relabel only when the set doubles)
- **2025 Q1(g)** Kruskal: d–e 1, a–c 2, a–b 4, c–d 5 → **MST weight 12**
- **2024 Q1(b)** Kruskal: take the cheapest edge joining two components; **Find(u) ≠ Find(v)** means no cycle

**Unit 4**
- **2025 Q1(e)** sorted [1..7] with last-element pivot → **21 comparisons, Θ(n²)**; random pivots 4; 2, 6 → 10; expected O(n lg n)
- **2024 Q1(c)** A is sorted → last-element pivot gives **45 comparisons, Θ(n²)**; randomized: expected **O(n lg n)**
- **2025 Q5(a)** helpful = recurse into ≤ 3n/4 elements, **P ≥ 1/2**; 6th smallest = **19**
- **2024 Q6(a)** 7th smallest = **26** (pivots 39, then 26)
- **2025 Q7(a)** **P(height = k) = 1/2^(k+1)**; expected **n/2^h** keys at level h; search 42: −∞ → 15 → 25 → 42
- **2024 Q5(b)** the cap h = max{10, 2⌈log n⌉} keeps height **O(log n)**; it grows only when n is a **power of 2** → at most **+1 level**

**Outside the syllabus (skip):** 2024 Q1(a) list ends O(1) · Q5(a) circular array, all O(1) · Q1(e) non-prime TSize → no guarantee (use a prime 4j+3) · Q3(a) table [22, –, 10, 50, 60, 90, 14, 30]

---

# Unit 1 · Amortized analysis and intractability

## Amortized analysis (aggregate and accounting methods)

🧠 **Picture:** cheap operations overpay a little and save the extra; the savings pay for the rare expensive operation.

📌 **Aggregate (CLRS §16.1):** bound the total cost T(n) of n operations; amortized cost per operation = T(n)/n.

📌 **Accounting (CLRS §16.2):** give each operation an amortized cost ĉ; extra over the actual cost c is stored as **credit** on specific objects.

📌 **Rule:** credit never goes negative, so Σ actual cost ≤ Σ amortized cost, at every moment.

### 2025 Q1(c) · 4-bit binary counter, accounting method · 4 marks

> **Q:** 4-bit counter starting at 0, only INCREMENT; using the accounting method find the amortized cost per INCREMENT; assign credit per bit flip and show how it pays for expensive steps.

💡 **Idea:** pay 2 when a bit goes 0→1; the spare 1 sits on that bit and later pays for its reset (1→0).
- **Actual cost:** number of bits flipped. INCREMENT resets the trailing 1s to 0, then sets one 0 to 1.
- **Charges:** set (0→1) = 2 (1 for the flip + 1 credit left on that bit). Reset (1→0) = 0, paid by the bit's stored credit.
- Every 1 bit holds 1 credit, so credit in the bank = number of 1s ≥ 0. It is never negative.
- Each INCREMENT sets **at most one** bit, so its amortized cost ≤ 2 = O(1). n INCREMENTs cost ≤ 2n in total.

| # | counter after | actual flips | amortized | credit (= no. of 1s) |
|---|---|---|---|---|
| 1 | 0001 | 1 | 2 | 1 |
| 2 | 0010 | 2 | 2 | 1 |
| 3 | 0011 | 1 | 2 | 2 |
| 4 | 0100 | 3 | 2 | 1 |
| 5 | 0101 | 1 | 2 | 2 |
| 6 | 0110 | 2 | 2 | 2 |
| 7 | 0111 | 1 | 2 | 3 |
| 8 | 1000 | 4 | 2 | 1 |
| 16 | 1111 → 0000 | 4 | 0 | 0 |

- **Wrap (16th INCREMENT):** 1111 → 0000 resets 4 bits and sets none. All 4 resets are prepaid by the 4 stored credits.
- Check: 16 increments have actual total 30 and amortized total 30, so the bank never goes below 0.

**Answer:** amortized cost per INCREMENT = 2 = O(1).

⚠️ The expensive steps (#4 costs 3, #8 costs 4) are paid by credits saved on earlier bits, not by that INCREMENT's own charge.

✍️ **Write:** actual cost = flips → charge 2 per set, 0 per reset → credit = number of 1s ≥ 0 → table → at most one set per INCREMENT ⇒ ≤ 2 = O(1).

### 2025 Q6(a) · Queue from two stacks, accounting method · 7 marks

> **Q:** Queue made from Stack1 and Stack2. ENQUEUE pushes onto Stack1. DEQUEUE pops Stack2 if it is non-empty; otherwise it first pops everything from Stack1 and pushes it onto Stack2. Use amortized cost 3 for ENQUEUE and 1 for DEQUEUE. Show the credits pay for everything; explain why each operation is O(1) amortized even though one DEQUEUE can cost O(n).

💡 **Idea:** each element prepays, when it enters, for the one move it will ever make (pop from Stack1 + push onto Stack2).
- **Cost model:** each push or pop costs 1. ENQUEUE costs 1. DEQUEUE costs 1 if Stack2 is non-empty, otherwise 2m + 1 (m = size of Stack1).
- **ENQUEUE = 3:** 1 pays its push onto Stack1; 2 is stored as credit **on that element**.
- **Transfer:** each element moved uses its own 2 credits (1 pop from Stack1 + 1 push onto Stack2). **DEQUEUE = 1** pays the final pop from Stack2.
- **Invariant:** credit = 2 × |Stack1| ≥ 0 always. So Σ actual ≤ Σ amortized ≤ 3·(no. of ENQUEUEs) + (no. of DEQUEUEs) ≤ 3n.
- **Why O(1):** an element moves Stack1→Stack2 **only once**. A costly DEQUEUE (2m + 1) spends the 2m credit saved by m earlier ENQUEUEs, so n operations cost ≤ 3n ⇒ O(1) each.

| op | Stack1 (bottom→top) | Stack2 (bottom→top) | actual | amortized | credit |
|---|---|---|---|---|---|
| ENQ a | a | – | 1 | 3 | 2 |
| ENQ b | a b | – | 1 | 3 | 4 |
| ENQ c | a b c | – | 1 | 3 | 6 |
| DEQ → a | – | c b | 3·2 + 1 = 7 | 1 | 0 |
| ENQ d | d | c b | 1 | 3 | 2 |
| DEQ → b | d | c | 1 | 1 | 2 |
| DEQ → c | d | – | 1 | 1 | 2 |
| DEQ → d | – | – | 2 + 1 = 3 | 1 | 0 |

**Answer:** totals are actual 16 = amortized 16, and credit never < 0. So 3 per ENQUEUE and 1 per DEQUEUE suffice, and each operation is O(1) amortized.

⚠️ The credit must sit on the elements in Stack1. Saying "the DEQUEUE costs O(n), so the average is O(n)" ignores the stored credit.

✍️ **Write:** cost model → ENQUEUE 3 = 1 push + 2 stored → transfer paid by stored 2 per element → DEQUEUE 1 = final pop → invariant credit = 2|Stack1| ≥ 0 → sample table → each element moves once ⇒ total ≤ 3n ⇒ O(1).

### 2024 Q7(a) · Extendable array growing by ⌈N/4⌉ · 7 marks (4+3)

> **Q:** Vector V on an extendable array A, extended by [N/4] cells: capacity N → N + [N/4]. Start empty with N = 1. Show n pushes take O(n) total time. If instead N → N + k (k a constant), can the "N" (read: n) pushes still be done in O(n)?

💡 **Idea:** capacity grows by a constant factor (≥ 5/4), so the copying costs form a geometric series. Growing by a constant k gives an arithmetic series, which is Θ(n²).
- **Cost model (GTM):** a push costs 1. When A is full with N elements, growing copies N elements and costs N.
- **Convention:** the printed "[N/4]" is read as ceiling ⌈N/4⌉ (as in GTM). Capacities: 1, 2, 3, 4, 5, 7, 9, 12, 15, 19, 24, 30, …
- **Aggregate:** T(n) = n + Σ Nᵢ, where every Nᵢ < n is a full capacity. Since Nᵢ₊₁ ≥ (5/4)Nᵢ, Σ Nᵢ ≤ N_last(1 + 4/5 + (4/5)² + …) = 5·N_last < 5n. So **T(n) < 6n = O(n)**.
- **Accounting (same constant):** charge 6 per push: 1 pays the push, 5 is saved. Growing N → M = N + c (c = ⌈N/4⌉) is followed by c new pushes that save 5c. 4c ≥ N gives 5c ≥ N + c = M, which pays the next copy of M elements. Bank ≥ 0.
- **Part 2 (N + k):** a copy happens every k pushes, with costs 1, 1+k, 1+2k, … < n. Their sum ≈ n²/(2k) = Θ(n²). **Not O(n)**: amortized cost per push is Θ(n/k) = Θ(n).

| n (pushes) | 10 | 20 | 1000 (k = 1) | 10000 (k = 2) |
|---|---|---|---|---|
| T(n) | 41 (⌈N/4⌉ growth) | 97 (⌈N/4⌉ growth) | 500500 | 25010000 |

**Answer:** ⌈N/4⌉ growth gives T(n) < 6n = O(n), i.e. 6 per push amortized (5 per push is not enough: the bank goes negative at push 25). Constant growth N + k gives Θ(n²/k) = Θ(n²), so no.

⚠️ With floor, ⌊1/4⌋ = 0, so the array would never grow from N = 1. Use the ceiling.

✍️ **Write:** cost model → capacity sequence → geometric sum Σ Nᵢ ≤ 5n ⇒ T(n) < 6n (or the charge-6 accounting argument) → for N + k: arithmetic sum ≈ n²/2k ⇒ Θ(n²), not O(n).

## Reductions: Independent Set and Vertex Cover

🧠 **Picture:** taking an independent set out of the graph leaves a set that touches every edge, so one problem answers the other.

📌 **Independent set:** S ⊆ V with no two nodes of S joined by an edge. **Vertex cover:** S ⊆ V such that every edge has at least one end in S.

📌 **Y ≤ₚ X:** any instance of Y can be solved with polynomially many steps plus polynomially many calls to a black box that solves X.

📌 **Key fact (KT §8.1):** S is independent ⇔ V − S is a vertex cover.

### 2025 Q2(a) · Independent Set ≤ₚ Vertex Cover · 7 marks

> **Q:** Explain the Independent Set and Vertex Cover problems. Prove Independent Set ≤ₚ Vertex Cover.

💡 **Idea:** the complement of an independent set is a vertex cover, so ask the Vertex Cover box with n − k.
- **Explain:** Independent Set (decision): given G and k, does G have an independent set of size **≥ k**? Vertex Cover (decision): given G and k, does G have a vertex cover of size **≤ k**? (n = |V|.)
- **Claim:** S is independent ⇔ V − S is a vertex cover.
- **(⇒)** Let S be independent and take any edge e = (u, v). u and v are not both in S, so at least one end is in V − S. So V − S covers e.
- **(⇐)** Let V − S be a vertex cover and take u, v ∈ S. If (u, v) were an edge, neither end would be in V − S, a contradiction. So S is independent.
- **Reduction:** map (G, k) to (G, n − k). By the claim, G has an independent set of size ≥ k ⇔ G has a vertex cover of size ≤ n − k. One black-box call; computing n − k takes polynomial time.

**Answer:** Independent Set ≤ₚ Vertex Cover (and by the same claim, Vertex Cover ≤ₚ Independent Set). Example: on the path a–b, b–c, c–d, {a, c} is independent ⇔ {b, d} is a vertex cover (n − k = 4 − 2 = 2).

⚠️ Prove both directions of the claim. The sizes flip: "≥ k" for Independent Set becomes "≤ n − k" for Vertex Cover.

✍️ **Write:** define both problems (optimization and decision) → define ≤ₚ → claim → proof ⇒ → proof ⇐ → reduction (G, k) ↦ (G, n − k), polynomial → small example.

## NP and efficient certification

🧠 **Picture:** NP = problems where a proposed answer (a certificate) can be **checked** quickly, even if finding it seems slow.

📌 **Efficient certifier B(s, t) (KT §8.3):** a polynomial-time algorithm with a polynomial p such that s ∈ X ⇔ some t with |t| ≤ p(|s|) has B(s, t) = yes.

📌 **NP** = all problems that have an efficient certifier. P ⊆ NP.

📌 Trying every possible certificate t solves any NP problem in exponential time: brute force.

### 2025 Q1(d) · Subset-Sum brute force and NP · 5 marks

> **Q:** Subset-Sum: given a set of integers and a target T, is there a subset summing to T? Describe a brute-force algorithm, give its time complexity, and say why it falls in NP.

💡 **Idea:** brute force tries all 2ⁿ subsets; NP only needs one proposed subset to be checkable in polynomial time.
- **Algorithm:** for each of the 2ⁿ subsets of the n numbers (each an n-bit mask), add its elements; if a sum = T, return yes. If none matches, return no.
- **Time:** 2ⁿ subsets × O(n) to add = **O(n·2ⁿ)**, which is exponential.
- **Why NP (certifier):** the certificate t is a subset (n bits, polynomial size). B(s, t) checks that t ⊆ the set and that Σ t = T, in O(n) additions ⇒ polynomial. So Subset-Sum ∈ NP.
- **Note:** the **problem** is in NP, not the algorithm. Brute force is exactly "try every certificate t with B". Being exponential, it does not show the problem is in P.
- **Example:** {3, 34, 4, 12, 5, 2}, T = 9. Brute force checks 2⁶ = 64 subsets. Certificate {4, 5}: 4 + 5 = 9 ⇒ yes (also {3, 4, 2}).

**Answer:** brute force takes O(n·2ⁿ). Subset-Sum ∈ NP because a given subset is verified in polynomial time.

⚠️ NP does not mean "non-polynomial". It means a polynomial-time **verifiable** certificate exists.

✍️ **Write:** brute-force pseudocode → O(n·2ⁿ) → define efficient certifier and NP → certificate = subset, B checks the sum in O(n) → ∴ ∈ NP → brute force = try all certificates.

---

# Unit 2 · String matching, tries, network flows

## Pattern matching: brute force and KMP

🧠 **Picture:** when a match fails, KMP already knows the last few text characters (they equal part of P), so it slides P to the next place where its start fits them, and never moves back in the text.

📌
- **Failure function (GTM §12.3.3, 0-based):** f(j) = length of the longest prefix of P that is also a suffix of P[1..j], i.e. the longest proper prefix of P[0..j] that is also its suffix. f(0) = 0.
- **KMP rule:** compare T[i] with P[j]. Match → i++, j++ (found when j reaches m). Mismatch with j > 0 → j ← f(j−1), i stays. Mismatch with j = 0 → i++. i never moves back.
- **Time:** brute force O(nm) worst case; KMP O(n + m) = failure function O(m) + search O(n).

### 2025 Q3(b) · KMP failure function + trace + brute force vs KMP · 8 marks

> **Q:** KMP: build the failure function for P = "ABAABAC", find the first occurrence of P in T = "ABABACABABABAABACABAC" (show all shifts and comparisons); compare brute force and KMP time complexity.

💡 **Idea:** f tells how far to fall back after j matched characters; trace one row per alignment (shift s = i − j).

- Convention: 0-based indices as in GTM. n = |T| = 21, m = |P| = 7.
- **Failure function:**

| j | 0 | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|---|
| P[j] | A | B | A | A | B | A | C |
| f(j) | 0 | 0 | 1 | 1 | 2 | 3 | 0 |
| prefix = suffix | – | – | A | A | AB | ABA | – |

- **Trace** (cmp = character comparisons in that row):

| # | shift s | compared | result | next |  cmp |
|---|---|---|---|---|---|
| 1 | 0 | T[0..3] vs P[0..3] | ABA match, T[3]=B ≠ P[3]=A | j ← f(2) = 1 | 4 |
| 2 | 2 | T[3..5] vs P[1..3] | BA match, T[5]=C ≠ P[3]=A | j ← f(2) = 1 | 3 |
| 3 | 4 | T[5] vs P[1] | C ≠ B | j ← f(0) = 0 | 1 |
| 4 | 5 | T[5] vs P[0] | C ≠ A, j = 0 | i++ (i = 6) | 1 |
| 5 | 6 | T[6..9] vs P[0..3] | ABA match, T[9]=B ≠ P[3]=A | j ← f(2) = 1 | 4 |
| 6 | 8 | T[9..11] vs P[1..3] | BA match, T[11]=B ≠ P[3]=A | j ← f(2) = 1 | 3 |
| 7 | 10 | T[11..16] vs P[1..6] | all match (j reaches 7) | report match | 6 |

- Check: T[10..16] = ABAABAC = P. KMP used 22 comparisons; brute force needs 30 for the same answer.
- **Answer: first occurrence at index 10 (0-based) [position 11, 1-based].**
- **Compare:** brute force tries every shift and restarts P each time: O(nm) worst case (T = aaa…a, P = aa…ab). KMP: O(m) for f + O(n) search = **O(n + m)**; each comparison either advances i or shifts P right, so ≤ 2n comparisons.

⚠️ After a mismatch at P[j], use f(j−1), not f(j), and do not move i back.

✍️ **Write:** define f(j) → f table → trace table of shifts → match index 10 → O(nm) vs O(n+m) with reason.

### 2024 Q2(a) · KMP trace + brute force vs KMP · 7 marks

> **Q:** KMP: find the first occurrence of P = "ABABCABAB" in T = "ABABDABACDABABCABAB", showing steps and the failure table; compare brute force and KMP time complexity.

💡 **Idea:** same method: f table first, then one row per shift, jumping j ← f(j−1) on a mismatch.

- Convention: 0-based indices as in GTM. n = |T| = 19, m = |P| = 9.
- **Failure function:**

| j | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|---|---|
| P[j] | A | B | A | B | C | A | B | A | B |
| f(j) | 0 | 0 | 1 | 2 | 0 | 1 | 2 | 3 | 4 |
| prefix = suffix | – | – | A | AB | – | A | AB | ABA | ABAB |

- **Trace** (cmp = character comparisons in that row):

| # | shift s | compared | result | next | cmp |
|---|---|---|---|---|---|
| 1 | 0 | T[0..4] vs P[0..4] | ABAB match, T[4]=D ≠ P[4]=C | j ← f(3) = 2 | 5 |
| 2 | 2 | T[4] vs P[2] | D ≠ A | j ← f(1) = 0 | 1 |
| 3 | 4 | T[4] vs P[0] | D ≠ A, j = 0 | i++ (i = 5) | 1 |
| 4 | 5 | T[5..8] vs P[0..3] | ABA match, T[8]=C ≠ P[3]=B | j ← f(2) = 1 | 4 |
| 5 | 7 | T[8] vs P[1] | C ≠ B | j ← f(0) = 0 | 1 |
| 6 | 8 | T[8] vs P[0] | C ≠ A, j = 0 | i++ (i = 9) | 1 |
| 7 | 9 | T[9] vs P[0] | D ≠ A, j = 0 | i++ (i = 10) | 1 |
| 8 | 10 | T[10..18] vs P[0..8] | all match (j reaches 9) | report match | 9 |

- Check: T[10..18] = ABABCABAB = P. KMP used 23 comparisons; brute force needs 29.
- **Answer: first occurrence at index 10 (0-based) [position 11, 1-based].**
- **Compare:** brute force O(nm) worst case (T = aaa…a, P = aa…ab: about m comparisons at each of n − m + 1 shifts). KMP **O(n + m)**: f in O(m), search O(n), since each step advances i or shifts P right (≤ 2n comparisons).

✍️ **Write:** define f(j) → f table → trace table → match at index 10 → brute force O(nm) vs KMP O(n+m) with the reason.

## Standard and compressed tries

🧠 **Picture:** a trie is a tree of shared prefixes: spell a word by walking down one letter per edge; a compressed trie squashes every no-branch chain into one edge.

📌 **Standard trie (GTM §12.5.1):** each edge = 1 character, children in alphabetical order; s words of total length n → O(n) nodes; search a word of length m in O(dm) (d = alphabet size).

📌 **Compressed trie (GTM §12.5.2):** merge chains of single-child nodes, so each edge holds a string and every internal node has ≥ 2 children → O(s) nodes; labels stored as index triples (i, j, k) = S[i][j..k], so O(1) space per node, O(s) total.

📌 **Convention here:** root is counted; a word end is marked on its node with `*` (needed when one word is a prefix of another, e.g. at/ate).

### 2025 Q4(a) · Standard trie → compressed trie, space saved · 7 marks

> **Q:** Build a standard trie for {programmer, programming, progress, project, python, slack, stack, stream, string, structure, algorithm, algebra, alpha}; convert it to a compressed trie and show how much space is saved.

💡 **Idea:** draw one node per letter, then merge every non-branching chain into one edge; compare node counts.
- 13 words, total length n = 94; no word is a prefix of another, so every word ends at a leaf (13 leaves).
- **Standard trie:** each letter = one node; `a-l` = parent-child chain; `*` = word ends. **64 nodes** (63 + root).

```
(root)
  a-l
      g
          e-b-r-a*            (algebra)
          o-r-i-t-h-m*        (algorithm)
      p-h-a*                  (alpha)
  p
      r-o
          g-r
              a-m-m
                  e-r*        (programmer)
                  i-n-g*      (programming)
              e-s-s*          (progress)
          j-e-c-t*            (project)
      y-t-h-o-n*              (python)
  s
      l-a-c-k*                (slack)
      t
          a-c-k*              (stack)
          r
              e-a-m*          (stream)
              i-n-g*          (string)
              u-c-t-u-r-e*    (structure)
```

- **Compressed trie:** each line = one node, text = its edge label. **23 nodes** (22 + root); every internal node has ≥ 2 children.

```
(root)
  al
    g
      ebra*
      orithm*
    pha*
  p
    ro
      gr
        amm
          er*
          ing*
        ess*
      ject*
    ython*
  s
    lack*
    t
      ack*
      r
        eam*
        ing*
        ucture*
```

- Label storage: e.g. "ebra" = (11, 3, 6) = S[11][3..6], with S[0..12] in the given order, 0-based (S[11] = algebra).

| | Standard | Compressed |
|---|---|---|
| Nodes (incl. root) | 64 | 23 |
| Bound | O(n), n = 94 chars | O(s), s = 13 words |

**Answer:** 64 → 23 nodes: **41 nodes saved ≈ 64.1%** (without the root: 63 → 22, still 41 saved ≈ 65.1%).

⚠️ Saying "space saved" only works with index-triple labels; storing the label strings themselves saves no characters.

✍️ **Write:** define standard trie → draw it (64 nodes) → rule for compression (merge single-child chains) → draw compressed trie (23 nodes) → table 64 vs 23, 41 saved (64%) → O(n) vs O(s), triples (i, j, k).

### 2024 Q4(a) · Standard + compressed trie, advantage · 7 marks

> **Q:** Build a standard trie for ["cat", "bat", "rat", "at", "batman", "sat", "saturday", "rattle", "cattle", "ate", "battle", "satin"] (3 marks); show its compressed trie and give the advantage of a compressed trie (4 marks).

💡 **Idea:** same as above, but some words are prefixes of others, so mark the nodes where words end.
- **Prefix words:** at ⊂ ate, bat ⊂ batman/battle, cat ⊂ cattle, rat ⊂ rattle, sat ⊂ saturday/satin → mark those end nodes with `*` (GTM's alternative: append `$` to each word).
- **Standard trie:** each letter = one node, `*` = word ends here. **35 nodes** (34 + root).

```
(root)
  a-t*                   (at)
      e*                 (ate)
  b-a-t*                 (bat)
      m-a-n*             (batman)
      t-l-e*             (battle)
  c-a-t*                 (cat)
      t-l-e*             (cattle)
  r-a-t*                 (rat)
      t-l-e*             (rattle)
  s-a-t*                 (sat)
      i-n*               (satin)
      u-r-d-a-y*         (saturday)
```

- **Compressed trie:** merge single-child chains, but never past a `*` node (a word ends there). **13 nodes** (12 + root).

```
(root)
  at*
    e*
  bat*
    man*
    tle*
  cat*
    tle*
  rat*
    tle*
  sat*
    in*
    urday*
```

- **Advantage:** 35 → 13 nodes (22 saved ≈ 62.9%; without root 34 → 12); O(s) nodes instead of O(n); with (i, j, k) labels each node is O(1) space; search is still O(dm), with fewer node hops.

**Answer:** standard trie 35 nodes, compressed trie 13 nodes (root counted).

⚠️ "cat", "cattle" share "cat": the `*` on "cat*" is why that node stays even though it has one child.

✍️ **Write:** note the prefix words + end-marker rule → draw the standard trie → draw the compressed trie → advantage: O(s) vs O(n) nodes, 35 → 13, O(1) space per node via (i, j, k), same search time.

## Suffix tries

🧠 **Picture:** every substring of X is the start of some suffix, so put all suffixes in one compressed trie and any substring query is just a walk down from the root.

📌 **Suffix trie (GTM §12.5.3):** the compressed trie of all n suffixes of X; compact form stores edge labels as index pairs (i, j) = X[i..j] → **O(n) space**; uncompressed it has Θ(n²) nodes in the worst case.

📌 **Substring test:** P (length m) is a substring of X ⇔ P is a prefix of some suffix ⇔ P can be matched walking down from the root → O(dm) = **O(m)** for a constant-size alphabet.

### 2025 Q3(a) · Suffix trie: O(m) substring test, "NAN" on BANANAS, genomes · 7 marks

> **Q:** How does the suffix trie of S (length n) check if P (length m) is a substring in O(m)? Illustrate with P = "NAN" on the suffix trie of "BANANAS". Why is a suffix trie not preferred for large genomic sequences?

💡 **Idea:** substring = prefix of a suffix, so match P character by character along root-downward edges; each step is O(1).
- **Explain:** start at root; for P[i] pick the child edge starting with P[i] (O(1), constant alphabet); compare along the edge; mismatch or no child → not found; P used up → found. ≤ m comparisons → O(m), independent of n.
- **Suffixes** of BANANAS (0-based start): 0 BANANAS, 1 ANANAS, 2 NANAS, 3 ANAS, 4 NAS, 5 AS, 6 S. Last letter S occurs once, so no suffix is a prefix of another → **no `$` needed**.
- **Compressed suffix trie** (edge label, then index pair X[i..j], 0-based; leaf = start of its suffix): 11 nodes incl. root (uncompressed: 23).

```
(root)
  A        [1..1]
    NA     [2..3]
      NAS  [4..6]   leaf 1  (ANANAS)
      S    [6..6]   leaf 3  (ANAS)
    S      [6..6]   leaf 5  (AS)
  BANANAS  [0..6]   leaf 0  (BANANAS)
  NA       [2..3]
    NAS    [4..6]   leaf 2  (NANAS)
    S      [6..6]   leaf 4  (NAS)
  S        [6..6]   leaf 6  (S)
```

- **Apply (walk "NAN"):**

| Step | At | Edge taken | Compare | Result |
|---|---|---|---|---|
| 1 | root | NA | N = P[0] | ok |
| 2 | inside "NA" | NA | A = P[1] | ok, reach node "NA" |
| 3 | node "NA" | NAS | N = P[2] | ok, P used up |

- **Answer:** "NAN" found in 3 comparisons (= m); it ends inside edge "NAS" → leaf 2, so NAN occurs at index 2 (BA**NAN**AS).
- **Why not for genomes:** uncompressed Θ(n²) nodes (n = 3×10⁹ → ~4.5×10¹⁸); compressed O(n) still costs ~20 bytes/char → ~60 GB vs 0.75 GB for the genome (2 bits/base); pointer-heavy → poor cache locality. Practice: suffix arrays / compressed indexes (beyond syllabus).

⚠️ Don't build the trie on prefixes of X: a suffix trie stores suffixes; substrings come out as their prefixes.

✍️ **Write:** define suffix trie → key fact "substring = prefix of a suffix" → walk algorithm + O(m) reason → list 7 suffixes → draw compressed trie with index pairs → NAN trace table → found at index 2 → genome: Θ(n²) / huge constant for O(n), memory + cache.

## Search engines and inverted files

🧠 **Picture:** a search engine reads the web in advance and builds a "word → pages" book-index, so a query is a lookup, not a scan of the web.

📌
- **Crawling:** a web crawler (spider) visits pages by following links and collects them.
- **Inverted index (inverted file):** a dictionary of index terms (words), each with an occurrence list of the pages containing it; stored as a compressed trie whose leaves point to the occurrence lists.
- **Query:** one word → trie lookup gives its occurrence list; several words → intersect their lists; then rank the results.

### 2025 Q1(a) · Crawling vs indexing · 3 marks

> **Q:** Differentiate between the crawling and indexing phases of a search engine's workflow.

💡 **Idea:** crawling *collects* pages; indexing *organises* them into the inverted index for fast lookup.

| | Crawling | Indexing |
|---|---|---|
| Job | Web crawler visits pages by following links and downloads them | Extracts index terms (words) from the collected pages |
| Output | A collection of web pages | Inverted index: word → occurrence list of pages |
| Structure | Pages (and links still to visit) | Compressed trie of words, leaves point to occurrence lists |
| Order | Comes first | Uses the crawler's output; makes queries fast |

✍️ **Write:** one line on each phase → 3-4 row comparison table → "crawling feeds indexing; queries use the index".

### 2024 Q1(g) · Inverted index · 2 marks

> **Q:** What is inverted index (or inverted file) with respect to search engines?

💡 **Idea:** a book-style index for the web: each word maps to the list of pages containing it.

- **Define:** a dictionary of pairs (w, L): w is an index term (word), L is its occurrence list, the pages that contain w.
- **Store:** the words go in a compressed trie; each leaf (one word) points to that word's occurrence list.
- **Use:** one-word query = trie lookup; multi-word query = intersection of the words' occurrence lists, then ranking.

✍️ **Write:** definition (w, L) → compressed trie + occurrence lists → how a query uses it.

## Network flows: Ford-Fulkerson

🧠 **Picture:** keep pushing water along any s→t route that still has room (or that lets you cancel a bad earlier choice), until no route is left.

📌 **Flow f:** capacity 0 ≤ f(e) ≤ c_e; conservation (in = out) at every node except s, t; value v(f) = flow out of s.

📌 **Residual graph G_f:** for e = (u, v): forward (u, v) with c_e − f(e) if > 0; backward (v, u) with f(e) if > 0 (undo flow).

📌 **FF:** while G_f has a simple s-t path P (augmenting path): add bottleneck(P, f) on forward edges, subtract it on backward edges. Integer capacities: ≤ C augmentations (C = total capacity out of s), O(mC) time.

### 2025 Q1(f) · Residual graph and backward edges · 5 marks

> **Q:** What is the residual graph G_f of network G with flow f, and why do backward edges matter? Explain with an example.

💡 **Idea:** backward edges let a later path cancel flow that an early greedy path sent the wrong way.
- **Define:** G_f has the same nodes as G; forward edge (u, v) with residual capacity c_e − f(e) (room left), only if > 0.
- **Backward edge:** (v, u) with capacity f(e), only if f(e) > 0; pushing on it reduces f(e), i.e. reroutes flow already sent.
- **Example (KT):** s→u 20, s→v 10, u→v 30, u→t 10, v→t 20.

| Step | Path in G_f | Bottleneck | Residual after (fwd ; bwd) | v(f) |
|---|---|---|---|---|
| 1 | s→u→v→t (all forward) | min(20, 30, 20) = 20 | s→u 0 ; u→s 20 · u→v 10 ; v→u 20 · v→t 0 ; t→v 20 | 20 |
| 2 | s→v→u→t (v→u is **backward**) | min(10, 20, 10) = 10 | s→v 0 ; v→s 10 · u→v 20 ; v→u 10 · u→t 0 ; t→u 10 | 30 |

- **Why needed:** after step 1, no s-t path of forward edges is left (greedy stuck at 20); only backward v→u gives step 2.
- Step 2 cuts u→v from 20 to 10: u's spare 10 goes to t directly, v's freed 10 of v→t carries s→v's flow.
- **Answer: max flow = 30** (final f: s→u 20, s→v 10, u→v 10, u→t 10, v→t 20); cut {s}: 20 + 10 = 30.

✍️ **Write:** define G_f (forward c_e − f(e), backward f(e)) → greedy path 20 gets stuck → backward edge path s-v-u-t adds 10 → final flow 30.

### 2025 Q6(b) · Ford-Fulkerson numerical · 8 marks

> **Q:** Apply FF from S to T on S→A 10, S→B 5, A→B 5, A→C 8, A→D 3, B→C 4, B→D 7, C→T 12, D→T 6; show G_f after every augmentation; how does FF ensure the flow is maximum?

💡 **Idea:** out of S there is only 10 + 5 = 15, and four forward paths fill exactly that.
- **Convention:** paths picked by hand in this order (any order gives the same value). Start f = 0, so G_f = G.
- Table: residual (fwd ; bwd) of the edges that changed; fwd 0 means the edge is gone from G_f. Unlisted edges keep their last value (c_e if never used).

| # | Augmenting path | Bottleneck | Changed residual edges (fwd ; bwd) | v(f) |
|---|---|---|---|---|
| 1 | S→A→C→T | min(10, 8, 12) = 8 | S→A 2 ; A→S 8 · A→C 0 ; C→A 8 · C→T 4 ; T→C 8 | 8 |
| 2 | S→A→D→T | min(2, 3, 6) = 2 | S→A 0 ; A→S 10 · A→D 1 ; D→A 2 · D→T 4 ; T→D 2 | 10 |
| 3 | S→B→C→T | min(5, 4, 4) = 4 | S→B 1 ; B→S 4 · B→C 0 ; C→B 4 · C→T 0 ; T→C 12 | 14 |
| 4 | S→B→D→T | min(1, 7, 4) = 1 | S→B 0 ; B→S 5 · B→D 6 ; D→B 1 · D→T 3 ; T→D 3 | 15 |

- **Final G_f forward edges:** A→B 5, A→D 1, B→D 6, D→T 3 (plus backward ones). S→A and S→B are full, so S reaches nothing: stop.
- **Final flow:** S→A 10, S→B 5, A→B 0, A→C 8, A→D 2, B→C 4, B→D 1, C→T 12, D→T 3.
- **Answer: max flow = 15**; min cut A = {S}, B = rest: S→A 10 + S→B 5 = 15.
- **Why maximum (max-flow min-cut, KT 7.2):** A = nodes reachable from S in final G_f; T ∉ A. Every edge out of A is full, every edge into A carries 0, so v(f) = capacity of cut (A, B).
- Any flow ≤ capacity of any cut, so no flow beats 15.

✍️ **Write:** define G_f + FF loop → table of 4 paths with bottlenecks → G_f after each → final flow per edge → value 15 → cut {S} = 15 proves max.

### 2024 Q1(d) · Bottleneck > 0 and augment gives a bigger flow · 5 marks

> **Q:** For augmenting path P in G_f, bottleneck(P, f) = minimum residual capacity on P. (i) Argue bottleneck(P, f) > 0. (ii) Given v(f') = v(f) + bottleneck(P, f), prove v(f') > v(f) and that f' obeys the capacity condition.

💡 **Idea:** G_f only ever holds edges with positive residual capacity, and augment never pushes more than an edge's residual capacity.
- **(i) bottleneck > 0:** forward edges are in G_f only if c_e − f(e) > 0; backward only if f(e) > 0. P has ≥ 1 edge, so min of positive numbers > 0.
- **(ii) v(f') > v(f):** b = bottleneck > 0, so v(f') = v(f) + b > v(f). (Why +b: P's first edge leaves s, is forward since no edge enters s, and P never revisits s.)
- **Capacity, forward edge e:** f'(e) = f(e) + b ≥ 0, and b ≤ c_e − f(e) gives f'(e) ≤ f(e) + (c_e − f(e)) = c_e.
- **Capacity, e = (u, v) used backward (P takes (v, u)):** f'(e) = f(e) − b ≤ f(e) ≤ c_e, and b ≤ f(e) gives f'(e) ≥ 0.
- Edges not on P keep f(e), so 0 ≤ f'(e) ≤ c_e everywhere: capacity holds (this is part of KT (7.1)).

✍️ **Write:** define G_f edges (positive residuals only) → bottleneck > 0 → v(f') = v(f) + b > v(f) → capacity check for forward edge, then backward edge.

### 2024 Q6(b) · Ford-Fulkerson numerical · 8 marks

> **Q:** Apply FF from S to T on S→A 10, S→C 10, A→B 4, A→C 2, A→D 8, B→T 10, C→D 9, D→B 6, D→T 10; how does FF ensure the flow is maximum?

💡 **Idea:** C can only send out 9 (C→D), so S gets at most 10 + 9 = 19 through.
- **Convention:** paths picked by hand in this order (any order gives the same value). Start f = 0, so G_f = G.
- Table: residual (fwd ; bwd) of the edges that changed; fwd 0 means the edge is gone from G_f. Unlisted edges keep their last value (c_e if never used).

| # | Augmenting path | Bottleneck | Changed residual edges (fwd ; bwd) | v(f) |
|---|---|---|---|---|
| 1 | S→A→B→T | min(10, 4, 10) = 4 | S→A 6 ; A→S 4 · A→B 0 ; B→A 4 · B→T 6 ; T→B 4 | 4 |
| 2 | S→A→D→T | min(6, 8, 10) = 6 | S→A 0 ; A→S 10 · A→D 2 ; D→A 6 · D→T 4 ; T→D 6 | 10 |
| 3 | S→C→D→T | min(10, 9, 4) = 4 | S→C 6 ; C→S 4 · C→D 5 ; D→C 4 · D→T 0 ; T→D 10 | 14 |
| 4 | S→C→D→B→T | min(6, 5, 6, 6) = 5 | S→C 1 ; C→S 9 · C→D 0 ; D→C 9 · D→B 1 ; B→D 5 · B→T 1 ; T→B 9 | 19 |

- **Final G_f:** from S only S→C 1; from C only C→S (C→D full, A→C has 0 flow so no C→A). T unreachable: stop.
- **Final flow:** S→A 10, S→C 9, A→B 4, A→C 0, A→D 6, B→T 9, C→D 9, D→B 5, D→T 10.
- **Answer: max flow = 19**; min cut A = {S, C}: S→A 10 + C→D 9 = 19 (edge A→C into A carries 0).
- **Why maximum (max-flow min-cut, KT 7.2):** A = nodes reachable from S in final G_f; every edge out of A is full, every edge into A carries 0, so v(f) = cap(A, B) = 19.
- Any flow ≤ capacity of any cut, so no flow beats 19.

⚠️ Not 20: S→C has capacity 10 but C's only exit C→D holds 9.

✍️ **Write:** define G_f + FF loop → table of 4 paths with bottlenecks → G_f after each → final flow per edge → value 19 → cut {S, C} = 19 proves max.

---

# Unit 3 · B-trees, 2-4 trees, Bellman-Ford, Union-Find and Kruskal

## B-trees

🧠 **Picture:** a short, wide search tree. Each node holds many sorted keys and all leaves sit on one level, so a search reads only a few nodes (disk blocks).

📌 **Must know**
- **Order m (Drozdek):** at most m children and m − 1 keys per node. Every non-root node has at least ⌈m/2⌉ − 1 keys. The root has at least 1 key. All leaves are on the same level.
- **Insert:** put the key in the right leaf. If the leaf now has m keys (overflow), split it and send the middle key up. Only a split of the root adds a level.
- **Delete:** a key in an internal node is replaced by its immediate predecessor, which is always in a leaf. On underflow, redistribute with a sibling that has a spare key; if neither sibling has one, merge with a sibling and the separator key.

### 2025 Q4(b) · Minimum keys + build an order-3 B-tree · 8 marks

> **Q:** What is the minimum number of keys in the root, in a non-root internal node and in a leaf of a B-tree of order m? Then, for a B-tree of order 3, show the tree after each of: insert 10, insert 20, insert 5, delete 10, insert 15, insert 25, delete 5, insert 30.

💡 **Idea:** order 3 means at most 2 keys and at least 1 key per node, so a 3rd key in a node forces a split and an empty node forces a fix.
- **Minimum keys:** root 1 (a non-leaf root has at least 2 children). Non-root internal node ⌈m/2⌉ − 1 (it has at least ⌈m/2⌉ children). Leaf ⌈m/2⌉ − 1.
- **For m = 3:** each node holds 1 or 2 keys.
- **Conventions:** split → the middle key goes up. Delete from an internal node → use the predecessor. Underflow → try the left sibling, then the right; merge if neither has a spare key.

```
insert 10
[10]

insert 20
[10 20]

insert 5    → [5 10 20] overflows → split, 10 goes up (new root)
[10]
[5] [20]

delete 10   → 10 is internal → replace it with predecessor 5 → leaf [5] is now empty
              no left sibling; right sibling [20] has no spare key → merge [] + 5 + [20]
              the root is now empty → remove it (height − 1)
[5 20]

insert 15   → [5 15 20] overflows → split, 15 goes up (new root)
[15]
[5] [20]

insert 25
[15]
[5] [20 25]

delete 5    → leaf is now empty; right sibling [20 25] has a spare key → 15 comes down, 20 goes up
[20]
[15] [25]

insert 30
[20]
[15] [25 30]
```

**Answer:** the final tree is root [20] with leaves [15] and [25 30].

⚠️ Delete 10 gives [5 20] even with the successor (20), so the convention does not change this answer.

✍️ **Write:** B-tree of order m definition → minimum keys for root, internal node and leaf → m = 3: 1 to 2 keys → one tree per operation, naming each split, borrow or merge → final tree.

### 2025 Q7(b) · B-tree deletion: delete 3 and 6 (order 4) · 8 marks

> **Q:** Explain how a key is deleted from a B-tree. Starting from the order-4 B-tree with root [5 9] and leaves [3], [6 8], [11 15], delete 3 and then 6, showing every step.

💡 **Idea:** reduce every delete to a delete from a leaf, then fix any underflow by borrowing through the parent or by merging.
- **Explain (1):** find the key. If it is in an internal node, replace it with its **immediate predecessor** (the largest key in its left subtree, always in a leaf), then delete that key from the leaf.
- **Explain (2):** if the leaf still has at least ⌈m/2⌉ − 1 keys, stop.
- **Explain (3):** on **underflow** (too few keys), if a sibling has more than the minimum, **redistribute**: the separator key comes down and a sibling key goes up.
- **Explain (4):** otherwise **merge** the node, the separator and a sibling. The parent may now underflow, so repeat upward. An empty root is removed and the tree gets one level shorter.
- **Apply:** order 4 → at most 3 keys, at least ⌈4/2⌉ − 1 = 1 key per non-root node. Try the left sibling first, then the right.

```
start
[5 9]
[3] [6 8] [11 15]

delete 3    → 3 is in a leaf → leaf is now empty (underflow, minimum is 1)
              no left sibling; right sibling [6 8] has a spare key → 5 comes down, 6 goes up
[6 9]
[5] [8] [11 15]

delete 6    → 6 is internal → replace it with predecessor 5 (from leaf [5]) → that leaf is now empty
              no left sibling; right sibling [8] has no spare key → merge [] + 5 + [8] = [5 8]
              the root [9] still has 1 key → done
[9]
[5 8] [11 15]
```

**Answer:** the final tree is root [9] with leaves [5 8] and [11 15].

⚠️ With the successor (8) instead, delete 6 gives a different tree: [8 11] over [5] [9] [15]. Say which one you use.

✍️ **Write:** the deletion cases (leaf / internal → predecessor; underflow → redistribute or merge; root shrinks) → order 4 limits → delete 3 tree → delete 6 tree, naming each case.

### 2024 Q3(b) · Does a split always add height? + order-5 build · 8 marks

> **Q:** Does splitting a node during insertion always increase the height of a B-tree? Then insert 7, 15, 11, 25, 12, 10, 22, 30, 20, 5, 27, 30, 18 into an empty B-tree of order 5, showing the tree after each insertion. What is the height of the final tree?

💡 **Idea:** a split pushes one key into the parent. The tree gets taller only when the root itself splits.
- **Explain:** **No.** A split sends the middle key into the parent. If the parent has room, the height does not change. Only a split that reaches the root makes a new root, so a B-tree grows at the top, not at the leaves.
- **Example from this build:** inserting 20 splits a leaf, but 22 fits into the root, so the height stays 2. Only inserting 12 (a root split) added a level.
- **Apply:** order 5 → at most 4 keys, at least 2 keys per non-root node. A 5th key in a node causes a split and the 3rd key goes up.
- **Second 30:** the key is already in the tree, so it is ignored (B-tree keys are distinct).

```
insert 7
[7]
insert 15
[7 15]
insert 11
[7 11 15]
insert 25
[7 11 15 25]
insert 12   → [7 11 12 15 25] overflows → split, 12 goes up (new root, height 2)
[12]
[7 11] [15 25]
insert 10
[12]
[7 10 11] [15 25]
insert 22
[12]
[7 10 11] [15 22 25]
insert 30
[12]
[7 10 11] [15 22 25 30]
insert 20   → [15 20 22 25 30] overflows → split, 22 goes up into the root (height unchanged)
[12 22]
[7 10 11] [15 20] [25 30]
insert 5
[12 22]
[5 7 10 11] [15 20] [25 30]
insert 27
[12 22]
[5 7 10 11] [15 20] [25 27 30]
insert 30   → already present → ignored
[12 22]
[5 7 10 11] [15 20] [25 27 30]
insert 18
[12 22]
[5 7 10 11] [15 18 20] [25 27 30]
```

**Answer:** height = **2** levels (Drozdek counts levels; it is 1 if you count edges). The final tree is root [12 22] with leaves [5 7 10 11], [15 18 20] and [25 27 30].

⚠️ If you insert the second 30 anyway, the last leaf becomes [25 27 30 30]. There is still no overflow and the height is still 2.

✍️ **Write:** "No" + reason (only a root split adds a level) → order 5 limits (2 to 4 keys, middle key up) → a tree per insert, marking the 2 splits → note on the duplicate 30 → height 2.

### 2024 Q7(b) · B-tree deletion: delete 30 and 50 (order 4) · 8 marks

> **Q:** Explain deletion in B-trees. Starting from the order-4 B-tree (at most 3 keys per node) with root [20 40] and leaves [10], [30], [50 60 70], delete 30 and then 50, showing every step.

💡 **Idea:** both deletes leave an empty leaf, and both times the right sibling has a spare key, so the separator comes down and a key goes up (no merge).
- **Explain:** if the key is in a leaf, remove it. If it is internal, replace it with its **immediate predecessor** (largest key in its left subtree, always in a leaf) and delete that key from the leaf.
- **Explain:** on **underflow** (fewer than ⌈m/2⌉ − 1 keys), if a sibling has a spare key, **redistribute** through the parent. Otherwise **merge** with a sibling and the separator, and repeat upward. An empty root is removed.
- **Apply:** order 4 → at least 1 key per non-root node. Try the left sibling first, then the right.

```
start
[20 40]
[10] [30] [50 60 70]

delete 30   → 30 is in a leaf → leaf is now empty (underflow)
              left sibling [10] has no spare key; right sibling [50 60 70] does → 40 comes down, 50 goes up
[20 50]
[10] [40] [60 70]

delete 50   → 50 is internal → replace it with predecessor 40 (from leaf [40]) → that leaf is now empty
              left sibling [10] has no spare key; right sibling [60 70] does → 40 comes down, 60 goes up
[20 60]
[10] [40] [70]
```

**Answer:** the final tree is root [20 60] with leaves [10], [40] and [70].

⚠️ Same final tree if you use the successor (60) for delete 50, or send 60 up when redistributing at delete 30 (giving [20 60] / [10] [40 50] [70] first).

✍️ **Write:** the deletion rules (leaf / internal → predecessor; underflow → redistribute, else merge; root shrinks) → order 4 minimum = 1 → delete 30 tree → delete 50 tree, naming each step.

## 2-4 trees as vh-trees

🧠 **Picture:** a 2-4 tree (each node has 1 to 3 keys and all leaves are on one level) redrawn as a binary tree. Keys of the same node are joined sideways (horizontal links). Parent-to-child links point down (vertical links).

📌 **Must know**
- **Shapes:** a 3-node is two keys joined by one horizontal link. A 4-node is its middle key with a horizontal link to each of the other two keys.
- **Properties (Drozdek):** every path from the root to a null pointer has the same number of vertical links, and no path has two horizontal links in a row. (In red-black terms, a horizontal link is a red node.)
- **Height:** lg(n + 1) ≤ h ≤ 2 lg(n + 2) − 2, where h counts levels (nodes on the longest path).

### 2025 Q1(b) · Most consecutive horizontal links · 3 marks

> **Q:** In a vh-tree, what is the maximum number of horizontal pointers that can be followed one after another on a path from the root to a leaf? Justify it from the tree's basic property.

💡 **Idea:** horizontal links stay inside one 2-4 node, and that node has at most 3 keys with the middle key on top.
- **Answer: 1.** Two horizontal links can never be consecutive.
- A 2-4 node holds at most 3 keys. A 4-node is drawn as its middle key with one horizontal link to each side, so a downward path can take only one of them.
- After that horizontal link you are at a side key of that node, and its children are new 2-4 nodes, so the next link must be vertical.
- Two horizontal links in a row would chain 3 keys of one node, or put 4 or more keys in a node. Both break the vh-tree property "no two consecutive horizontal links".

✍️ **Write:** what a vh-tree is (horizontal vs vertical links) → 3-node and 4-node shapes → the "no two horizontal in a row" property → answer 1.

### 2024 Q1(f) · Longest vs shortest path; minimum nodes for height h · 4 marks

> **Q:** In a vh-tree, the shortest path to a leaf uses only vertical links, and the longest path to another leaf may alternate vertical and horizontal links. Derive the relation between path_longest and path_shortest. Then, for a vh-tree of height h, derive the minimum number of nodes n_min.

💡 **Idea:** every path has the same vertical links, and you can add at most one horizontal link per 2-4 node on the path.
- **Relation:** let path_shortest = k links, all vertical. Every root-to-leaf path has the same k vertical links, because all leaves of the 2-4 tree are on one level.
- Horizontal links cannot be consecutive, so the longest path has at most k + 1 of them (one at the start, one after each vertical link). This gives **path_longest ≤ 2 · path_shortest + 1** (Drozdek), with equality for H V H … V H.
- **n_min:** the thinnest tree of height h has one path that alternates H and V links; every other subtree is a full tree of 2-nodes. Raising the height by 2 adds new nodes in doubling steps:

| h | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|---|
| n_min | 1 | 2 | 4 | 6 | 10 | 14 | 22 | 30 |

- **Odd h:** n_min = 1 + (3 + 6 + 12 + …), with (h − 1)/2 terms = **3 · 2^((h−1)/2) − 2**. **Even h:** n_min = 2 + 4 + 8 + … + 2^(h/2) = **2^(h/2 + 1) − 2**.
- **So:** n ≥ 2^(h/2 + 1) − 2 for every h, which gives h ≤ 2 lg(n + 2) − 2. Together with a complete tree's n = 2^h − 1: **lg(n + 1) ≤ h ≤ 2 lg(n + 2) − 2**.

**Answer:** path_longest ≤ 2 · path_shortest + 1; n_min = 3 · 2^((h−1)/2) − 2 for odd h and 2^(h/2 + 1) − 2 for even h, so h = O(lg n).

⚠️ If you count path length in nodes instead of links, the relation becomes longest ≤ 2 × shortest. State your counting unit first.

✍️ **Write:** the 2 vh properties → shortest path = k vertical links → at most k + 1 horizontal links → longest ≤ 2·shortest + 1 → thinnest-tree table → odd and even n_min sums → h ≤ 2 lg(n + 2) − 2.

## Bellman-Ford

🧠 **Picture:** best cost with ≤ i edges = best with ≤ i−1 edges, or one more edge on top; with no negative cycle, n−1 edges are always enough.

📌 OPT(i, v) = cost of the best path using **at most** i edges. OPT(i, v) = min( OPT(i−1, v), min over edges (u, v) of OPT(i−1, u) + c_uv ).

📌 KT writes it for paths **to** a sink t; here it runs **forward from the source** (same recurrence, edges read the other way). Rows i = 0 … n−1. Time O(mn).

📌 Round n (extra round): if any value still drops ⇒ negative cycle reachable from the source; no drop ⇒ the values are final.

### 2025 Q2(b) · Bellman-Ford from a + when it fails · 8 marks

> **Q:** Directed graph, edges a→b (4), a→d (2), d→b (−2), b→c (−1), c→e (−3), e→c (4), d→e (5). Bellman-Ford from a; show all distances after each iteration. When does Bellman-Ford fail? Example.

💡 **Idea:** n = 5, so 4 rounds; each row is built only from the previous row; round 5 changes nothing ⇒ done.

- **Convention:** each row uses only the previous row (table method); start OPT(0, a) = 0, all others ∞. An in-place version can finish sooner but ends with the same values.

| i | a | b | c | d | e | what changed |
|---|---|---|---|---|---|---|
| 0 | 0 | ∞ | ∞ | ∞ | ∞ | start |
| 1 | 0 | 4 | ∞ | 2 | ∞ | b = 0+4, d = 0+2 |
| 2 | 0 | 0 | 3 | 2 | 7 | b = d−2 = 0; c = (old b) 4−1 = 3; e = d+5 = 7 |
| 3 | 0 | 0 | −1 | 2 | 0 | c = b−1 = −1; e = (old c) 3−3 = 0 |
| 4 | 0 | 0 | −1 | 2 | −4 | e = c−3 = −1−3 = −4 |
| 5 (extra) | 0 | 0 | −1 | 2 | −4 | no change ⇒ no negative cycle |

- **Paths:** b: a→d→b (0); c: a→d→b→c (−1); d: a→d (2); e: a→d→b→c→e (−4).
- **Answer: distances from a: a 0, b 0, c −1, d 2, e −4.**
- Cycle c→e→c = −3 + 4 = **+1**, not negative, so the answer is valid.
- **When it fails:** a **negative-weight cycle** reachable from the source. Each lap lowers the cost, so no shortest path exists (cost → −∞).
- **Example:** s→u (1), u→v (−2), v→u (1); cycle u→v→u = −1. Rows: i=1: u = 1; i=2: v = −1; round 3 (extra): u = −1+1 = 0 < 1, still drops ⇒ negative cycle detected, no answer.

⚠️ It does not "fail" on negative **edges**; only a negative **cycle** breaks it (that is where Dijkstra differs).

✍️ **Write:** recurrence OPT(i, v) → n−1 = 4 rounds → table rows 0–4 → extra round no change → paths + distances → negative cycle meaning → 3-node example with round-3 drop.

### 2024 Q2(b) · Bellman-Ford A to D + negative cycle · 8 marks (5+3)

> **Q:** Edges A→B (3), A→C (−2), B→D (2), C→B (−1), D→A (1). Bellman-Ford: shortest path from A to D. Can we find a shortest path if the graph has a negative cycle? Argue.

💡 **Idea:** n = 4, so 3 rounds from A; the cheap route goes through the negative edges A→C→B.

- **Convention:** forward from source A; each row uses only the previous row.

| i | A | B | C | D | what changed |
|---|---|---|---|---|---|
| 0 | 0 | ∞ | ∞ | ∞ | start |
| 1 | 0 | 3 | −2 | ∞ | B = 0+3, C = 0−2 |
| 2 | 0 | −3 | −2 | 5 | B = C−1 = −3; D = (old B) 3+2 = 5 |
| 3 | 0 | −3 | −2 | −1 | D = −3+2 = −1 |
| 4 (extra) | 0 | −3 | −2 | −1 | no change ⇒ no negative cycle |

- **Answer: shortest A→D path = A→C→B→D, cost −2 −1 +2 = −1.**
- Cycles check: A→B→D→A = 6, A→C→B→D→A = 0. Neither is negative.
- **Negative cycle:** No. If a cycle C with cost < 0 lies on an s–t route, going round it k times gives cost c(P) + k·c(C) → −∞; no minimum exists, so "shortest path" is undefined.
- **Detect:** without a negative cycle a shortest path is simple (≤ n−1 edges), so values settle by round n−1. If a value still drops in round n ⇒ negative cycle.

✍️ **Write:** n−1 = 3 rounds → table → extra round no change → path A→C→B→D = −1 → negative cycle: cost → −∞, undefined → round-n test.

## Union-Find

🧠 **Picture:** each set has one name (a root); Find asks "which set?", Union merges two sets; always hang the smaller under the bigger so trees stay short.

📌 Operations: MakeUnionFind(S) (every element its own set), Find(u) (name of u's set), Union(A, B) (merge two sets).

📌 KT §4.6 keeps the **larger set's name** (union by size); CLRS uses union by **rank**. Both give height ≤ log₂ n.

📌 Path compression: after Find(x), point every node on the path straight to the root. Ranks are not changed by it.

### 2025 Q5(b) · Union by rank + path compression proofs · 8 marks

> **Q:** Union by rank, Find with path compression. Prove: (1) rank of every node < rank of its parent, for any operation sequence; (2) max rank in a component with n nodes ≤ ⌊log₂ n⌋; (3) how does performance change without union by rank?

💡 **Idea:** a rank only grows while the node is a root; rank k needs two rank-(k−1) trees, so it needs ≥ 2^k nodes.

- **Rules (CLRS form):** MakeSet: rank 0. Link two roots: lower rank goes under higher; if equal, either goes under the other and the new root's rank +1. KT §4.6 uses size instead; same log bound.
- **Prove (1), induction on operations:** claim is for every non-root x (a root is its own parent). At start every node is a root, nothing to prove.
  - Link x under y: rank(y) ≥ rank(x); if equal, rank(y) becomes rank(x)+1. So rank(x) < rank(parent(x)).
  - After that x is never a root, so rank(x) never changes; rank(parent(x)) can only grow.
  - Path compression moves x to a higher ancestor; ranks strictly rise along the path (induction), so the new parent's rank is even larger. Claim holds after every operation.
- **Prove (2):** claim: a root of rank k has ≥ 2^k nodes. k = 0: 1 node. A root first gets rank k only by linking two roots of rank k−1, each with ≥ 2^(k−1) nodes ⇒ ≥ 2^k. Tree sizes never shrink.
  - By (1) the largest rank in a tree is at its root, so 2^k ≤ n ⇒ k ≤ log₂ n; rank is an integer ⇒ **k ≤ ⌊log₂ n⌋**.
- **Without union by rank:** linking can build a chain of height n−1 (e.g. always link the big tree under a new single node), so one Find costs Θ(n).
  - With path compression alone, a long sequence still costs amortized O(log n) per operation. Both together: amortized O(α(n)), almost constant.

✍️ **Write:** rules of link/rank → (1) induction: link case, frozen rank, path compression case → (2) size ≥ 2^k induction → max at root → ⌊log₂ n⌋ → (3) chain height n−1, Θ(n) Find vs O(log n) / α(n).

### 2024 Q4(b) · Array Union-Find proofs + larger-set name · 8 marks (4+4)

> **Q:** Array Union-Find on S, |S| = n, unions keep the larger set's name. Prove (i) Find is O(1), (ii) MakeUnionFind(S) is O(n), (iii) any k Unions take O(k log k). Explain the role of "name of the larger set" and how it reduces tree height.

💡 **Idea:** an element is relabelled only when its set at least doubles, so it is relabelled ≤ log₂(2k) times.

- **Setup (KT §4.6):** array Component[s] = name of s's set; also keep size of each set and a list of its elements.
- **Prove (i):** Find(s) = read Component[s], one array lookup ⇒ **O(1)**.
- **Prove (ii):** set Component[s] = s, size 1, list {s} for each of the n elements, O(1) each ⇒ **O(n)**.
- **Prove (iii):** Union relabels only the smaller set's elements (cost = its size) plus O(1) to update size and join lists.
  - Each Union touches at most 2 new elements ⇒ k Unions touch ≤ 2k elements, so every set has size ≤ 2k.
  - v is relabelled only when it is in the smaller set ⇒ its new set is ≥ 2× bigger. Sizes 1 → 2 → 4 … ≤ 2k ⇒ ≤ log₂(2k) relabels per element.
  - Total ≤ 2k · log₂(2k) + O(k) = **O(k log k)**.
- **Explain (role):** without it one could relabel the larger set every time; merging a growing set into a new single element costs 1 + 2 + … + k = Θ(k²). The rule caps each element's relabels at log₂(2k).
- **Explain (height):** in KT's pointer version, the smaller set's root points to the larger set's root. A node gets 1 deeper only when its set is the smaller ⇒ its set size doubles ⇒ depth ≤ log₂ n ⇒ Find O(log n). Without the rule a chain of height n−1 can form.

⚠️ A single Union can still cost O(n); the bound O(k log k) is for the whole sequence (amortized).

✍️ **Write:** array + size + lists → (i) lookup O(1) → (ii) n inits O(n) → (iii) ≤ 2k touched, doubling ⇒ log₂(2k) relabels ⇒ O(k log k) → role: avoids Θ(k²) → pointer trees: depth ≤ log₂ n.

## Kruskal's algorithm

🧠 **Picture:** take edges cheapest first; keep an edge only if it joins two different pieces (no cycle); stop when everything is one tree.

📌 Sort edges by weight. Edge (u, v): if Find(u) ≠ Find(v), take it and Union; else skip (it would close a cycle). Stop after n−1 edges.

📌 Correct by the cut property: the cheapest edge leaving a component belongs to an MST.

📌 Time **O(m log n)**: sort O(m log m) = O(m log n), plus 2m Finds and n−1 Unions with Union-Find.

### 2025 Q1(g) · Kruskal on a 5-vertex graph · 5 marks

> **Q:** Write Kruskal's algorithm and apply it to the undirected graph a–b (4), a–c (2), a–d (10), b–d (6), b–e (7), c–d (5), c–e (9), d–e (1); show every edge added.

💡 **Idea:** sorted order 1, 2, 4, 5 already joins all 5 vertices; the rest would close cycles.

- **Algorithm:** sort edges ascending; T = ∅; MakeUnionFind(V); for each edge (u, v): if Find(u) ≠ Find(v) then add to T, Union; stop at n−1 = 4 edges.
- **Apply:**

| step | edge | w | action | components after |
|---|---|---|---|---|
| 1 | d–e | 1 | take | {a} {b} {c} {d, e} |
| 2 | a–c | 2 | take | {a, c} {b} {d, e} |
| 3 | a–b | 4 | take | {a, b, c} {d, e} |
| 4 | c–d | 5 | take | {a, b, c, d, e} |
| – | b–d 6, b–e 7, c–e 9, a–d 10 | | not examined: n−1 = 4 edges taken ⇒ stop (each would close a cycle anyway) | – |

- **Answer: MST = {d–e, a–c, a–b, c–d}, total weight 1 + 2 + 4 + 5 = 12.**

✍️ **Write:** pseudocode with Find/Union → sorted edge list → table of take/skip with components → MST edges + weight 12 → O(m log n).

### 2024 Q1(b) · Kruskal + Union-Find for cycles · 5 marks (3+2)

> **Q:** Explain Kruskal's algorithm for the MST of an undirected weighted graph. Discuss how Union-Find lets Kruskal detect cycles efficiently.

💡 **Idea:** an edge makes a cycle exactly when both ends are already in the same component; Union-Find answers that with two Finds.

- **Explain:** sort edges by weight; scan cheapest first; add an edge if it does not create a cycle; stop after n−1 edges. Greedy, correct by the cut property.
- **Union-Find:** each component of the current forest is a set. For edge (u, v): Find(u) = Find(v) ⇒ same component ⇒ adding it closes a cycle ⇒ skip. Different ⇒ take edge, Union(Find(u), Find(v)).
- **Efficiency:** no graph search (BFS/DFS) per edge; with union by size, Find is O(log n) ⇒ total O(m log n), same as the sort.

✍️ **Write:** steps of Kruskal → why greedy is safe (cut property) → components as sets → Find(u) vs Find(v) test → Union → O(m log n).

---

# Unit 4 · Randomization

## Randomized quicksort

🧠 **Picture:** quicksort is fast only when the pivot splits the array near the middle; picking the pivot at random means no fixed input can force bad splits every time.

📌 **PARTITION (Lomuto, CLRS §7.1):** pivot x = A[r]; scan j = p..r−1, move every A[j] ≤ x to the left; put x at its final index q. A subarray of m elements costs m − 1 comparisons.

📌 **Worst case:** sorted (or reverse-sorted) input with the last element as pivot → every split is (n − 1) : 0 → (n−1) + (n−2) + … + 1 = n(n − 1)/2 = Θ(n²).

📌 **RANDOMIZED-PARTITION (CLRS §7.3):** swap a uniformly random A[i], p ≤ i ≤ r, into A[r], then PARTITION → expected O(n lg n) on every input.

### 2025 Q1(e) · Worst-case data, quicksort vs randomized quicksort · 5 marks

> **Q:** Give a 7-element dataset that is the worst case for quicksort; sort it with quicksort (last element as pivot) and with randomized quicksort (random pivot in each partition); compare the effect of pivot choice.

💡 **Idea:** sorted input + last-element pivot → the pivot is always the maximum → n−1 : 0 splits; a random pivot breaks this.
- **Dataset:** A = [1, 2, 3, 4, 5, 6, 7] (already sorted).
- **Quicksort (pivot = A[r]):** every call puts the pivot at the end and leaves one subarray one smaller.

| Call | Subarray | Pivot | Comparisons | Split (left : right) |
|---|---|---|---|---|
| 1 | [1..7] | 7 | 6 | 6 : 0 |
| 2 | [1..6] | 6 | 5 | 5 : 0 |
| 3 | [1..5] | 5 | 4 | 4 : 0 |
| 4 | [1..4] | 4 | 3 | 3 : 0 |
| 5 | [1..3] | 3 | 2 | 2 : 0 |
| 6 | [1..2] | 2 | 1 | 1 : 0 |
| | | | **21 = 7·6/2** | |

- **Randomized quicksort:** one run; suppose the random pivots come out as 4, then 2 and 6.

| Call | Subarray | Random pivot (swapped to end) | After PARTITION | Comparisons | Split |
|---|---|---|---|---|---|
| 1 | [1,2,3,4,5,6,7] | 4 → [1,2,3,7,5,6,4] | [1,2,3,**4**,5,6,7] | 6 | 3 : 3 |
| 2 | [1,2,3] | 2 → [1,3,2] | [1,**2**,3] | 2 | 1 : 1 |
| 3 | [5,6,7] | 6 → [5,7,6] | [5,**6**,7] | 2 | 1 : 1 |
| | | | sorted [1..7] | **10** | |

- **Compare:** fixed pivot → 21 comparisons, depth 6, Θ(n²). Random pivot → balanced splits here, 10 comparisons, depth 2; expected O(n lg n) (≈ 13.5 comparisons on average for n = 7) whatever the input.
- **Impact:** the deterministic worst case is a fixed input (sorted); for randomized quicksort the bad case is only bad luck (rare), not an input.

⚠️ The randomized run depends on the random choices; say "suppose the random pivots are …".

✍️ **Write:** worst-case dataset + why → deterministic table (21 = n(n−1)/2, Θ(n²)) → randomized run with stated pivots (10) → compare: expected O(n lg n), no bad input.

### 2024 Q1(c) · Quicksort vs randomized quicksort on sorted data · 5 marks (3+2)

> **Q:** A = [6, 12, 23, 29, 31, 36, 42, 48, 59, 60]; compare quicksort and randomized quicksort on A; explain the effect of pivot selection on partitioning and on the overall time complexity.

💡 **Idea:** A is already sorted → last-element pivot is always the maximum → worst case; a random pivot is usually near the middle.
- **Quicksort (pivot = A[r]):** pivots 60, 59, 48, …; splits 9:0, 8:0, …, 1:0 → 9 + 8 + … + 1 = **45 comparisons**, Θ(n²).
- **Randomized quicksort:** one run; suppose the random pivots are 31, then 12 and 48, then 23, 42, 59.

| Subarray | Random pivot (swapped to end, then PARTITION) | Left part | Right part | Comparisons |
|---|---|---|---|---|
| all 10 | 31 | [6,12,23,29] | [36,42,48,59,60] | 9 |
| [6,12,23,29] | 12 | [6] | [23,29] | 3 |
| [23,29] | 23 | [ ] | [29] | 1 |
| [36,42,48,59,60] | 48 | [36,42] | [59,60] | 4 |
| [36,42] | 42 | [36] | [ ] | 1 |
| [59,60] | 59 | [ ] | [60] | 1 |
| | | | | **19** |

- **Pivot impact:** fixed last pivot gives (n−1):0 splits → n levels of recursion → Θ(n²). Random pivot gives roughly balanced splits on average → about lg n levels of O(n) work → expected O(n lg n) (≈ 24.4 comparisons on average for n = 10).
- **Answer:** quicksort Θ(n²) (45 comparisons) on this A; randomized quicksort expected O(n lg n) on A and on every input; its worst case Θ(n²) is still possible but very unlikely.

✍️ **Write:** A is sorted → last pivot = max → 45 comparisons, Θ(n²) → random pivot run (19) → splits balanced on average → O(n lg n) expected.

## Randomized select

🧠 **Picture:** partition like quicksort, but recurse only into the side that holds the i-th smallest; a random pivot usually throws away a big chunk, so the work shrinks geometrically.

📌 **RANDOMIZED-SELECT(A, p, r, i):** if p = r return A[p]; q = RANDOMIZED-PARTITION(A, p, r); k = q − p + 1 (pivot's rank in A[p..r]); if i = k return A[q]; if i < k recurse on A[p..q−1] with i; else on A[q+1..r] with i − k.

📌 **Time:** expected O(n); worst case Θ(n²) (always the max or min as pivot).

📌 **Helpful partition (CLRS 4e §9.2):** the part we recurse into has at most 3/4 of the current elements. P(helpful) ≥ 1/2.

### 2025 Q5(a) · Helpful partition + 6th smallest · 7 marks

> **Q:** Define a helpful partition in Randomized-Select and prove P(helpful) ≥ 1/2. Find the 6th smallest of A = {34, 17, 28, 12, 45, 19, 7, 72, 67, 4, 93, 52, 10, 86} with Randomized-Select, taking the element at the 1/4th location of the resulting array as pivot every time.

💡 **Idea:** the pivot is helpful when its rank is in the middle half; for the numerical, track (subarray, i) and compare i with the pivot's rank k.
- **Define:** a partition of n elements is helpful if the subarray we recurse into has ≤ 3n/4 elements.
- **Prove P ≥ 1/2:** the pivot's rank r is equally likely to be any of 1..n; parts have r − 1 and n − r elements.
  - If ⌈n/4⌉ ≤ r ≤ n − ⌈n/4⌉ + 1, both parts have ≤ n − ⌈n/4⌉ ≤ 3n/4 elements → helpful whichever side we take.
  - Bad ranks: ⌈n/4⌉ − 1 at each end, so ≤ 2(⌈n/4⌉ − 1) ≤ 2((n+3)/4 − 1) = (n − 1)/2.
  - Good ranks ≥ n − (n − 1)/2 = (n + 1)/2 → P(helpful) ≥ (n + 1)/(2n) > 1/2. ∎
- **Why O(n) (use):** helpful happens with P ≥ 1/2 → expected ≤ 2 partitions per helpful one; sizes ≤ n, 3n/4, 9n/16, … → E[work] ≤ 2cn(1 + 3/4 + (3/4)² + …) = 8cn = O(n).
- **Convention:** pivot = position ⌈m/4⌉ (1-based) of the current subarray of m elements; swap it with the last element, then Lomuto PARTITION.

| Call | Subarray A[p..r] | i | Pivot (pos ⌈m/4⌉) | After PARTITION | q | k | Next |
|---|---|---|---|---|---|---|---|
| 1 | A[1..14] = [34,17,28,12,45,19,7,72,67,4,93,52,10,86] | 6 | pos 4 → 12 | [7,4,10,**12**,45,19,34,72,67,17,93,52,28,86] | 4 | 4 | 6 > 4 → right A[5..14], i = 6 − 4 = 2 |
| 2 | A[5..14] = [45,19,34,72,67,17,93,52,28,86] | 2 | pos ⌈10/4⌉ = 3 → 34 | [19,17,28,**34**,67,45,93,52,86,72] | 8 | 4 | 2 < 4 → left A[5..7], i = 2 |
| 3 | A[5..7] = [19,17,28] | 2 | pos ⌈3/4⌉ = 1 → 19 | [17,**19**,28] | 6 | 2 | i = k → stop |

- Check: sorted A = 4, 7, 10, 12, 17, **19**, 28, … → 6th smallest = 19.

**Answer: 6th smallest = 19.**

⚠️ Update i only when going right (i − k); going left keeps i.

✍️ **Write:** define helpful → rank-counting proof (P ≥ 1/2) → one line on O(n) → pivot convention → call table (p, r, i, pivot, q, k, side) → 19.

### 2024 Q6(a) · 7th smallest + helpful partition · 7 marks (4+3)

> **Q:** A = [39, 12, 57, 23, 89, 11, 4, 70, 18, 42, 35, 8, 61, 26]; find the i-th smallest, i = 7, with Randomized Select, taking the first element of the resulting array as pivot. Say when a partition is helpful and show P(helpful) ≥ 1/2.

💡 **Idea:** first element of the current subarray = pivot; compare i with its rank k and recurse into one side.
- **Convention:** pivot = first element of the current subarray; swap it with the last element, then Lomuto PARTITION.

| Call | Subarray A[p..r] | i | Pivot (first) | After PARTITION | q | k | Next |
|---|---|---|---|---|---|---|---|
| 1 | A[1..14] = [39,12,57,23,89,11,4,70,18,42,35,8,61,26] | 7 | 39 | [26,12,23,11,4,18,35,8,**39**,42,89,70,61,57] | 9 | 9 | 7 < 9 → left A[1..8], i = 7 |
| 2 | A[1..8] = [26,12,23,11,4,18,35,8] | 7 | 26 | [8,12,23,11,4,18,**26**,35] | 7 | 7 | i = k → stop |

- Check: sorted A = 4, 8, 11, 12, 18, 23, **26**, 35, … → 7th smallest = 26.

**Answer: 7th smallest = 26.**
- **Helpful:** a partition of n elements is helpful if the part we recurse into has ≤ 3n/4 elements.
- **P ≥ 1/2:** helpful whenever the pivot rank r satisfies ⌈n/4⌉ ≤ r ≤ n − ⌈n/4⌉ + 1; bad ranks ≤ 2(⌈n/4⌉ − 1) ≤ (n − 1)/2; good ranks ≥ (n + 1)/2 → P ≥ (n+1)/(2n) > 1/2. ∎

✍️ **Write:** pivot convention → call table (pivot, array after partition, q, k, side) → 26 → define helpful → rank-counting proof → (one line: expected O(n)).

## Skip lists

🧠 **Picture:** stacked sorted linked lists; each higher level keeps about half the keys of the one below, so a search skips far ahead on top and refines going down, like an express lane.

📌 **Structure (GTM §9.4):** levels S0 ⊇ S1 ⊇ … ⊇ Sh; S0 holds all n keys; every level has −∞ and +∞ sentinels.

📌 **SkipSearch(k):** p = top-left (−∞ of top level); repeat: drop down one level, then scan forward while key(next(p)) ≤ k; stop at S0. Found if key(p) = k.

📌 **Insert:** search k, add it to S0, flip a fair coin: heads → also insert it one level up and flip again; stop at the first tails. Expected search/insert/delete time O(log n).

### 2025 Q7(a) · Skip-list height, n/2^h, search for 42 · 7 marks

> **Q:** Describe how a node's height is set during insertion; P(height exactly k)? Show the expected number of nodes at level h is n/2^h. Trace the search for 42 in: S3: −∞, 75, +∞ · S2: −∞, 15, 75, +∞ · S1: −∞, 15, 25, 75, +∞ · S0: −∞, 15, 25, 42, 75, 90, +∞.

💡 **Idea:** height = number of heads before the first tails (fair coin); each extra level halves the probability.
- **Height at insertion:** insert the key in S0; flip a fair coin; heads → insert it in the next level up (add a new top level if needed), flip again; tails → stop.
- **Define:** height of a key = number of levels above S0 it reaches (it sits in S0..Sk).
- **P(height exactly k):** k heads then one tails → (1/2)^k · (1/2) = **1/2^(k+1)**. (If height counts S0 as level 1, P(height = k) = 1/2^k.)
- **n/2^h at level h:** a key reaches level h iff the first h flips are heads → P = 1/2^h. Let X_j = 1 if key j is in Sh; E[|Sh|] = Σ E[X_j] = n · 1/2^h (linearity of expectation). ∎
- **Search 42 (SkipSearch):**

| Step | Position (key, level) | Action |
|---|---|---|
| 1 | (−∞, S3) | start top-left (75 > 42, nothing to skip on S3) |
| 2 | (−∞, S2) | drop down; next 15 ≤ 42 → move |
| 3 | (15, S2) | next 75 > 42 → stop |
| 4 | (15, S1) | drop down; next 25 ≤ 42 → move |
| 5 | (25, S1) | next 75 > 42 → stop |
| 6 | (25, S0) | drop down; next 42 ≤ 42 → move |
| 7 | (42, S0) | next 75 > 42 → stop; bottom level, key = 42 |

**Answer: path −∞(S3) → −∞(S2) → 15(S2) → 15(S1) → 25(S1) → 25(S0) → 42(S0); 42 found in S0.**

✍️ **Write:** coin-flip insertion → define height → P = 1/2^(k+1) → indicator + linearity → n/2^h → search table → found.

### 2024 Q5(b) · Restricting skip-list levels · 8 marks (2+3+3)

> **Q:** Do we need to restrict the number of levels in a skip list? Justify. With the policy h = max{10, 2[log n]} (n = current number of entries; [ ] read as ⌈ ⌉, as in GTM), how does it affect the structure during insertion? How does the condition ⌈log n⌉ < ⌈log(n+1)⌉ allow an insertion to increase the height by at most one level?

💡 **Idea:** without a cap, a long run of heads can build a very tall tower; the cap h grows with log n, and it rises only when n passes a power of 2.
- **Need to restrict?** Not for correctness (GTM allows both choices), but a cap is safer: an unrestricted coin can, rarely, give a huge tower (wasted levels, space, scan time).
- **Justify:** P(some key reaches level i) ≤ n/2^i, so P(height > 3 log n) ≤ n/n³ = 1/n²; height is O(log n) with high probability. So either choice gives expected O(log n) operations; the cap just makes the bound certain.
- **Policy effect:** during insertion keep flipping only while heads AND the next level ≤ h; at level h the tower stops even on heads. So no tower is taller than h; the list has at most h + 1 levels (S0..Sh).
- **The condition:** ⌈log n⌉ < ⌈log(n+1)⌉ holds exactly when n is a power of 2 (n = 2^j → ⌈log n⌉ = j, ⌈log(n+1)⌉ = j + 1). Only then does the cap grow, so only that insertion may go above the current top level, by adding one new level.
- **Result:** each such insertion adds at most one new level, so the height never jumps; it stays ≤ h = O(log n).

✍️ **Write:** "not needed for correctness, but needed in practice" + n/2^i bound → policy: stop at level h → condition = n is a power of 2 → only then one new level → height O(log n).

---

# Outside the new syllabus (2024 paper only)

## Outside the new syllabus: lists, vectors, sequences

🧠 **Picture:** Not in the new syllabus: skip unless you have spare time. A linked list changes by relinking pointers, so its ends are cheap. An array finds any index with one calculation, so access by index is cheap.

📌
- STL `list` = doubly linked list with sentinel nodes: insert or erase at either end (or at an iterator) is O(1). No `[i]`: reaching index i takes O(n).
- STL `vector` = extendable array: `v[i]` is O(1), `push_back` is amortized O(1) (the capacity doubles when full), and inserting or erasing at the front or middle is O(n) because elements shift.
- Circular array (GTM): element at index i sits in `A[(f+i) mod N]` (f = first cell, N = capacity), so both ends work in O(1).

### 2024 Q1(a) · STL list operations, list vs vector · 5 marks

> **Q:** Analyse push_front(e), push_back(e), pop_front(), pop_back() of the C++ STL List (3); when would you prefer std::list over std::vector? (2)

💡 **Idea:** A doubly linked list with header and trailer sentinels touches only a few pointers at either end, so each operation is O(1).
- **Analyze:** push_front(e) / push_back(e): make a node, link it after the header / before the trailer (4 pointer updates) → **O(1)**.
- pop_front() / pop_back(): unlink the node after the header / before the trailer, then delete it → **O(1)**. No loop, no shifting.
- **Prefer list when:** you insert or erase often at the front or in the middle (O(1) at an iterator; a vector takes O(n) because elements shift).
- Also prefer list when elements must not move (iterators stay valid) and you never need `[i]`. Pick a vector for index access and cache speed.
- ⚠️ A list has no O(1) `[i]`; a vector has no `push_front`.

✍️ **Write:** draw header⇄nodes⇄trailer → each operation = relink pointers → O(1) table → list vs vector costs → 2 "prefer list" cases.

### 2024 Q5(a) · Sequence ADT on an array: pseudo-code · 7 marks

> **Q:** Pseudo-code for the Sequence ADT, array implementation: (i) insert from the back, (ii) remove from the end, (iii) access element at any index; give each running time.

💡 **Idea:** Use a circular array with first index f and size n. Index i lives at `A[(f+i) mod N]`, so the back is one calculation away.
- **Setup (GTM):** array A of capacity N, f = cell of index 0, n = number of elements. Each cell holds a position (index + element).
- **(i) insertBack(e):**

```
Algorithm insertBack(e):
    if n = N then                    // full: grow
        B ← new array of size 2N
        for i ← 0 to n-1 do B[i] ← A[(f+i) mod N]
        A ← B;  N ← 2N;  f ← 0
    A[(f+n) mod N] ← new position(e, index n)
    n ← n + 1
```
- **(ii) eraseBack():**

```
Algorithm eraseBack():
    if n = 0 then throw EmptyException
    n ← n - 1
    e ← A[(f+n) mod N].element
    A[(f+n) mod N] ← null
    return e
```
- **(iii) atIndex(i):**

```
Algorithm atIndex(i):
    if i < 0 or i ≥ n then throw IndexOutOfBounds
    return A[(f+i) mod N]            // position; .element gives e
```
- **Why amortized O(1):** doubling copies fewer than 2n cells over n inserts, so the cost per insert is O(1).

| Operation | Time |
|---|---|
| insertBack(e) | O(1) amortized (O(n) on a resize) |
| eraseBack() | O(1) |
| atIndex(i) | O(1) |

**Answer:** all three are O(1). Insert at an arbitrary index would be O(n) (elements shift).

✍️ **Write:** circular array picture (f, n, N, the mod formula) → 3 pseudo-codes with error checks → time table → note on doubling and amortized O(1).

## Outside the new syllabus: hash tables

🧠 **Picture:** Not in the new syllabus: skip unless you have spare time. A hash function picks a slot; if the slot is full, open addressing follows a fixed probe sequence to the next free slot.

📌
- Linear probing: try `(h(k)+j) mod N` for j = 0, 1, 2, …. It always finds a free slot if one exists, but it causes primary clustering.
- Quadratic probing: jump by squares. It avoids primary clustering but can skip free slots unless N is prime (GTM: guaranteed if N is prime and the table is less than half full).
- Drozdek's ± form `h, h+1, h−1, h+4, h−4, …` covers every slot when TSize is a prime of the form 4j+3.

### 2024 Q1(e) · Quadratic probing with non-prime TSize · 4 marks

> **Q:** Probes `p(i) = h(K) + (−1)^(i−1)·((i+1)/2)²`, i = 1 … TSize−1, i.e. h(K), h(K)+1, h(K)−1, h(K)+4, h(K)−4, …; what if TSize is not prime (2)? Can it then guarantee use of all positions (2)?

💡 **Idea:** Positions are taken mod TSize. With a composite size the ± squares repeat early, so some slots are never probed.
- Reading: `(i+1)/2` is integer division (floor), as in Drozdek. This matches the printed list h, h+1, h−1, h+4, h−4.
- **Not prime:** the sequence wraps onto slots it has already tried. Example: TSize = 8, h = 0 gives 0, 1, 7, 4, 4, 1, 7, 0, so it reaches only **4 of 8** slots.

| TSize | prime? | slots reached |
|---|---|---|
| 8 | no | 4/8 {0,1,4,7} |
| 10 | no | 6/10 |
| 12 | no | 7/12 |
| 11 (= 4·2+3) | yes | 11/11 |
| 13 (= 4·3+1) | yes | 7/13 |

- **Guarantee?** **No, not in general** (8, 9, 10, 12 all fail; a few composites like 14 = 2·7 happen to work). A key can be rejected while free slots remain.
- Fix: make TSize a prime of the form 4j+3 (e.g. 7, 11, 19, 23). Then the sequence visits all TSize slots.

✍️ **Write:** state the sequence mod TSize → TSize = 8 trace showing repeats → "no guarantee" → prime 4j+3 rule.

### 2024 Q3(a) · Linear probing insert, linear vs quadratic · 7 marks

> **Q:** Table size 8, H(k) = k mod 8; insert {14, 30, 22, 10, 50, 60, 90} with linear probing (4); advantages and disadvantages of linear vs quadratic probing (3).

💡 **Idea:** Compute k mod 8. If the slot is full, step +1 (wrapping 7 → 0) until a slot is free.
- Rule: try `(H(k) + j) mod 8` for j = 0, 1, 2, ….

| Key | k mod 8 | Slots tried | Placed at | Probes |
|---|---|---|---|---|
| 14 | 6 | 6 | 6 | 1 |
| 30 | 6 | 6✗, 7 | 7 | 2 |
| 22 | 6 | 6✗, 7✗, 0 | 0 | 3 |
| 10 | 2 | 2 | 2 | 1 |
| 50 | 2 | 2✗, 3 | 3 | 2 |
| 60 | 4 | 4 | 4 | 1 |
| 90 | 2 | 2✗, 3✗, 4✗, 5 | 5 | 4 |

**Answer:** slots 0–7 hold `[22, –, 10, 50, 60, 90, 14, 30]`; slot 1 is empty; total probes = 14.
- **Linear, pros:** simple; probes neighbouring cells (cache-friendly); always finds a free slot if one exists.
- **Linear, cons:** primary clustering: full runs merge and grow, so searches slow down (90 needed 4 probes).
- **Quadratic, pros:** jumps of 1, 4, 9, … break up primary clusters, giving shorter probe runs.
- **Quadratic, cons:** secondary clustering (keys with the same h follow the same path); can miss free slots unless N is prime and the table is less than half full; deletion still needs "available" markers.

✍️ **Write:** state h and the probe rule → per-key table → final table → 2 pros and 2 cons each for linear and quadratic.

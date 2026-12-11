# Algorithms and Advanced Data Structures · PYQ Question Bank

**B.Sc. (Hons.) Computer Science · Semester V · DSC-13 · UPC 2342013501 · University of Delhi (UGCF 2022)**

Every question of **both AADS papers** (Sr. 5707, 1057, 38 parts), sorted by the units and topics of the **new AADS guidelines**. Parts on topics the new guidelines dropped are at the end, under *No longer in the syllabus*.

Every question was read off the scanned paper (a first machine transcription, then checked line by line and mark by mark against the page images). Wording, spelling and printing slips are kept as printed.

> **How to read this file**
> - Each question starts with **year · Sr. No. · question · marks**. The italic line under it names the paper, how the question is chosen, the question type and a link to its page in the PDF.
> - *related* = not literally a guideline section, but answered with a syllabus method.
> - 🆕 = from the 2025 paper (Sr. 5707), set on the new guidelines. Lists like "2025 Q3(b)" give the year, then the question.
> - "Marks offered" counts optional questions too, so it is more than a paper's total.
> - 📝 lines are notes: marks printed for a whole group, printing mistakes, a second topic.

Paper by paper, in exam order: [AADS_PYQs_Transcribed.md](AADS_PYQs_Transcribed.md).

## Syllabus (new guidelines)

From [Guidelines_Algo_AdvancedDS.pdf](../Guidelines_Algo_AdvancedDS.pdf) (Guidelines for B.Sc. (H) Computer Science Semester V, NEP UGCF 2022). The section numbers were checked against the books.

| Unit | Topics | Read | Hours |
|---|---|---|---|
| 1 | Advanced analysis of algorithms: amortized analysis by the aggregate and accounting methods | CLRS 16.1, 16.2 | 10 |
|  | Intractability: polynomial-time reductions; efficient certification and the definition of NP; NP-complete problems up to theorem (8.12) | KT 8.1, 8.3, 8.4 (up to 8.12) |  |
| 2 | String matching: brute force, KMP | GTM 12.3.1, 12.3.3 | 13 |
|  | Tries: standard, compressed and suffix tries; search engines | GTM 12.5 |  |
|  | Network flows: the Ford-Fulkerson algorithm for max flow | KT 7.1 |  |
| 3 | More on trees: B-trees; 2-4 trees only up to the relation between height and number of nodes (no 2-4 insertion or deletion) | Drozdek 7.1.1, 7.1.8 | 16 |
|  | More on graphs: Bellman-Ford; Union-Find data structures, with Kruskal's algorithm as the application | KT 6.8, 4.6 |  |
| 4 | Randomization: randomized quicksort, randomized select; skip lists | CLRS 7.3, 9.2; GTM 9.4 (intro, 9.4.1) | 6 |

CLRS = Cormen et al., *Introduction to Algorithms* 4e. KT = Kleinberg and Tardos, *Algorithm Design*. GTM = Goodrich, Tamassia and Mount, *Data Structures and Algorithms in C++* 2e. Drozdek = *Data Structures and Algorithms in C++* 4e.

**What changed from the old (tentative) syllabus**

- **Dropped:** List and Iterator ADTs (vectors, lists, sequences) and hash tables. Questions on them (2024 Q1(a), 2024 Q1(e), 2024 Q3(a), 2024 Q5(a)) are at the end, under "No longer in the syllabus".
- **Added:** amortized analysis by the aggregate and accounting methods (not the potential method or dynamic tables), and intractability: P, NP, NP-complete, and reductions among Independent Set, Vertex Cover, Set Cover and Set Packing. SAT, 3-SAT and Circuit-SAT proofs (KT 8.2, and (8.13) onwards) are not in.
- **2-4 trees:** only the structure and the height bound now; insertion and deletion are out. Drozdek draws 2-4 trees as red-black (vh) trees, so red-black height questions count, but red-black insertion and rotations do not.
- **Moved:** network flows are now in Unit 2; trees and graphs form Unit 3; randomization is Unit 4. Min cuts (KT 7.2) and the skip-list probability analysis (GTM 9.4.2) are not in.
- 2024 Q7(a) is kept as *related*: answered with a syllabus method, but the setting is no longer a listed section.

## Exam pattern

**2025 · Algorithms and Advanced Data Structures · B.Sc. (H) CS Sem V · DSC (NEP-UGCF-2022) · UPC 2342013501 · Sr. 5707 (set K)** (the first AADS paper set on the new guidelines)

- Duration 3 Hours, maximum marks 90.
- Section A: Q1 compulsory, 7 parts (3+3+4+5+5+5+5) = 30 marks; Section B: attempt any 4 of Q2-Q7, 15 marks each (parts of 7 and 8) = 60 marks; total 90.
- Instruction: This question paper has two sections A and B.
- Instruction: Section A carries 30 marks and each question in Section B carries 15 marks.
- Instruction: Section A is compulsory.
- Instruction: Attempt any 4 questions from Section B.
- Instruction: Parts of a question must be attempted together.

## Papers in this bank

| Year | Paper (as printed) | Course · Sem | Scheme | UPC | Sr. No. · Set | Time · Marks | Parts here | PDF |
|---|---|---|---|---|---|---|---|---|
| 2025 🆕 | Algorithms and Advanced Data Structures | B.Sc. (H) CS Sem V | DSC (NEP-UGCF-2022) | 2342013501 | 5707 · K | 3 Hours · 90 | 19 | [PDF](bsc-5-sem-computer-science-algorithms-and-advanced-data-structures-5707-2025.pdf) |
| 2024 | Algorithms and Advanced Data Structures | B.Sc. (H) CS Sem V | DSC (NEP-UGCF-2022) | 2342013501 | 1057 · I | 3 Hours · 90 | 19 | [PDF](bsc-5-sem-computer-science-algorithms-and-advanced-data-structures-1057-2025.pdf) |

### Paper details

**2025 · Sr. 5707 · Algorithms and Advanced Data Structures** (B.Sc. (H) CS Sem V)

- Pattern: Section A: Q1 compulsory, 7 parts (3+3+4+5+5+5+5) = 30 marks; Section B: attempt any 4 of Q2-Q7, 15 marks each (parts of 7 and 8) = 60 marks; total 90.
- Exam: Regular written end-semester exam
- Year: The paper prints no date. It is the Nov-Dec 2025 end-semester exam: Ramanujan College library files it under its 2025-2026 papers, and its PDF was made on 30 Dec 2025.
- Note: The first AADS paper set on the new 4-unit guidelines: every part is on a syllabus topic, with no lists, vectors, sequences or hashing. English only; no Hindi text.
- Note: Not in the clghub (dudelhi.com) dataset. The scan is from Ramanujan College library's website and carries its stamp.
- Note: Each part's marks are printed at the right margin just below its last line.
- Note: Marks offered add up to 30 + 6 x 15 = 120, of which 90 are attempted.
- Note: Page 4 ends with '(1500)', the number of copies printed, not a mark.

**2024 · Sr. 1057 · Algorithms and Advanced Data Structures** (B.Sc. (H) CS Sem V)

- Pattern: Section A: Q1 compulsory, 7 parts (5+5+5+5+4+4+2) = 30 marks; Section B: attempt any 4 of Q2-Q7, 15 marks each (parts of 7 and 8) = 60 marks; total 90.
- Exam: Regular written end-semester exam
- Year: The paper prints no date. It is the Dec 2024 end-semester exam: a library copy is stamped 13/12/2024, and Ramanujan College library's copy is dated 12 Dec 2024. Its file name says 2025 because the source site filed it under 2025.
- Note: The first AADS (DSC-13, NEP-UGCF-2022) paper. It was set on the old 7-unit syllabus: under the new 4-unit syllabus its list/vector/sequence and hashing parts (1(a), 1(e), 3(a), 5(a)) are outside, and 7(a) (amortized cost of an extendable array) is only related. English only; no Hindi text.
- Note: Marks offered add up to 30 + 6 x 15 = 120, of which 90 are attempted.
- Note: Some ceiling or floor brackets of the textbook formulas are printed as plain brackets: square brackets in 5(b) and 7(a), round parentheses in 1(e); see the notes on those parts.

## Topic heat map

Which topics come up, and for how many marks, by the units of the new guidelines.

| Unit | Topic | Asked | Marks offered |
|---|---|---|---|
| 1 | Amortized analysis: aggregate and accounting methods (CLRS 16.1-16.2) | 2025 Q1(c) (4), 2025 Q6(a) (7), 2024 Q7(a) (7) | 18 |
| 1 | Polynomial-time reductions: Independent Set, Vertex Cover, Set Cover, Set Packing (KT 8.1) | 2025 Q2(a) (7) | 7 |
| 1 | P, NP and NP-completeness: efficient certification, definition of NP-complete (KT 8.3, 8.4 up to 8.12) | 2025 Q1(d) (5) | 5 |
| 2 | Brute-force string matching (GTM 12.3.1) | - | not asked yet |
| 2 | KMP algorithm and failure function (GTM 12.3.3) | 2025 Q3(b) (8), 2024 Q2(a) (7) | 15 |
| 2 | Standard and compressed tries (GTM 12.5.1-12.5.2) | 2025 Q4(a) (7), 2024 Q4(a) (7) | 14 |
| 2 | Suffix tries (GTM 12.5.3) | 2025 Q3(a) (7) | 7 |
| 2 | Search engines, inverted files (GTM 12.5.4) | 2025 Q1(a) (3), 2024 Q1(g) (2) | 5 |
| 2 | Network flows: Ford-Fulkerson, residual graphs, augmenting paths (KT 7.1) | 2025 Q1(f) (5), 2025 Q6(b) (8), 2024 Q1(d) (5), 2024 Q6(b) (8) | 26 |
| 3 | B-trees: order, search, insertion, deletion, height (Drozdek 7.1.1) | 2025 Q4(b) (8), 2025 Q7(b) (8), 2024 Q3(b) (8), 2024 Q7(b) (8) | 32 |
| 3 | 2-4 trees and their red-black / vh-tree form: properties, height vs number of nodes (Drozdek 7.1.8, no insertion or deletion) | 2025 Q1(b) (3), 2024 Q1(f) (4) | 7 |
| 3 | Bellman-Ford; shortest paths with negative edge weights (KT 6.8) | 2025 Q2(b) (8), 2024 Q2(b) (8) | 16 |
| 3 | Union-Find data structure (KT 4.6) | 2025 Q5(b) (8), 2024 Q4(b) (8) | 16 |
| 3 | Kruskal's algorithm and minimum spanning trees (KT 4.6) | 2025 Q1(g) (5), 2024 Q1(b) (5) | 10 |
| 4 | Randomized quicksort, pivot choice (CLRS 7.3) | 2025 Q1(e) (5), 2024 Q1(c) (5) | 10 |
| 4 | Randomized select: i-th smallest in expected linear time (CLRS 9.2) | 2025 Q5(a) (7), 2024 Q6(a) (7) | 14 |
| 4 | Skip lists: search, insertion, removal (GTM 9.4, 9.4.1) | 2025 Q7(a) (7), 2024 Q5(b) (8) | 15 |
| - | *No longer in the syllabus:* Lists, vectors and sequences (old Unit 1) | 2024 Q1(a), 2024 Q5(a) | 12 |
| - | *No longer in the syllabus:* Hash tables (old Unit 2) | 2024 Q1(e), 2024 Q3(a) | 11 |

## Unit 1 · Advanced Analysis of Algorithms (amortized analysis) and Intractability

### Amortized analysis: aggregate and accounting methods (CLRS 16.1-16.2)

**Asked:** 2025 Q1(c) (4 marks), 2025 Q6(a) (7 marks), 2024 Q7(a) (7 marks) · 18 marks offered

**2025 · Sr. 5707 · Q1(c) · 4 marks** 🆕  
*B.Sc. (H) CS Sem V · DSC (NEP-UGCF-2022) · UPC 2342013501 · Sr. 5707 (set K) · Section A: compulsory · explain · [PDF p. 1](bsc-5-sem-computer-science-algorithms-and-advanced-data-structures-5707-2025.pdf#page=1)*

> Consider a binary counter of 4 bits that starts from 0 and supports only an INCREMENT operation. Using the accounting method of amortized analysis, determine the amortized cost per INCREMENT operation. Assign a credit to each bit flip and explain how these credits are used to pay for expensive operations.

**2025 · Sr. 5707 · Q6(a) · 7 marks** 🆕  
*B.Sc. (H) CS Sem V · DSC (NEP-UGCF-2022) · UPC 2342013501 · Sr. 5707 (set K) · Section B: attempt any 4 of Q2-Q7 · proof · [PDF p. 3](bsc-5-sem-computer-science-algorithms-and-advanced-data-structures-5707-2025.pdf#page=3)*

> A queue is implemented using two stacks, Stack1 and Stack2. ENQUEUE pushes elements onto Stack1. DEQUEUE pops from Stack2 if it's not empty; if Stack2 is empty, all elements from Stack1 are popped and pushed onto Stack2 before the DEQUEUE. Using the accounting method, assign an amortized cost of 3 for ENQUEUE and 1 for DEQUEUE. Show that these credits suffice to pay for all operations. Explain why the amortized cost per operation is O(1) even though some DEQUEUE operations may take O(n) time.

**2024 · Sr. 1057 · Q7(a) · 7 marks**  
*B.Sc. (H) CS Sem V · DSC (NEP-UGCF-2022) · UPC 2342013501 · Sr. 1057 (set I) · Section B: attempt any 4 of Q2-Q7 · proof · related to the syllabus topic, not named in it · [PDF p. 11](bsc-5-sem-computer-science-algorithms-and-advanced-data-structures-1057-2025.pdf#page=11)*

> Let V be a vector implemented by means of an extendable array A which is extended with [N/4] additional cells. Capacity of V increases from N to N + [N/4]. Initially V is empty and A has size N = 1, Show that the total time to perform a series of n push operations in V is O(n).
>
> If we extend the array from N to N + k where k is a constant, can the sequence of N push operations in V still be done in O(n) time.

📝 Amortized cost of an extendable array: the amortized methods are on the syllabus (CLRS 16.1-16.2), the growing-array example is not. Square brackets as printed; the Goodrich-Tamassia-Mount exercise uses $\lceil N/4 \rceil$. The second part says 'N push operations' where n is meant.

### Polynomial-time reductions: Independent Set, Vertex Cover, Set Cover, Set Packing (KT 8.1)

**Asked:** 2025 Q2(a) (7 marks) · 7 marks offered

**2025 · Sr. 5707 · Q2(a) · 7 marks** 🆕  
*B.Sc. (H) CS Sem V · DSC (NEP-UGCF-2022) · UPC 2342013501 · Sr. 5707 (set K) · Section B: attempt any 4 of Q2-Q7 · proof · [PDF p. 2](bsc-5-sem-computer-science-algorithms-and-advanced-data-structures-5707-2025.pdf#page=2)*

> Explain Independent Set and Vertex-Cover problems. Prove that Independent Set ≤_P Vertex-Cover.

### P, NP and NP-completeness: efficient certification, definition of NP-complete (KT 8.3, 8.4 up to 8.12)

**Asked:** 2025 Q1(d) (5 marks) · 5 marks offered

**2025 · Sr. 5707 · Q1(d) · 5 marks** 🆕  
*B.Sc. (H) CS Sem V · DSC (NEP-UGCF-2022) · UPC 2342013501 · Sr. 5707 (set K) · Section A: compulsory · explain · [PDF p. 1](bsc-5-sem-computer-science-algorithms-and-advanced-data-structures-5707-2025.pdf#page=1)*

> The Subset-Sum problem is defined as: Given a set of integers and a target sum T, does there exist a subset whose elements add up to T? Describe a brute-force algorithm for Subset-Sum and state its time complexity. Why does this algorithm fall in NP class?

📝 Answered with efficient certification (KT 8.3): a chosen subset is a certificate that can be checked in polynomial time. Subset Sum itself is KT 8.8, which is not in the guidelines.

## Unit 2 · String Matching, Tries and Network Flows

### Brute-force string matching (GTM 12.3.1)

Not asked in any paper yet. It is still in the syllabus.

### KMP algorithm and failure function (GTM 12.3.3)

**Asked:** 2025 Q3(b) (8 marks), 2024 Q2(a) (7 marks) · 15 marks offered

**2025 · Sr. 5707 · Q3(b) · 8 marks** 🆕  
*B.Sc. (H) CS Sem V · DSC (NEP-UGCF-2022) · UPC 2342013501 · Sr. 5707 (set K) · Section B: attempt any 4 of Q2-Q7 · numerical · [PDF p. 2](bsc-5-sem-computer-science-algorithms-and-advanced-data-structures-5707-2025.pdf#page=2)*

> Using Knuth-Morris-Pratt (KMP) algorithm, construct the failure function for P = "ABAABAC" and find the first occurrence of the pattern P in the text string T = "ABABACABABABAABACABAC" clearly illustrating all shifts and comparisons. Compare the Brute Force and KMP algorithms in terms of time complexity.

📝 The last part is brute-force matching (GTM 12.3.1).

**2024 · Sr. 1057 · Q2(a) · 7 marks**  
*B.Sc. (H) CS Sem V · DSC (NEP-UGCF-2022) · UPC 2342013501 · Sr. 1057 (set I) · Section B: attempt any 4 of Q2-Q7 · numerical · [PDF p. 5](bsc-5-sem-computer-science-algorithms-and-advanced-data-structures-1057-2025.pdf#page=5)*

> Given a text string T="ABABDABACDABABCABAB" and a pattern string P="ABABCABAB", perform the Knuth-Morris-Pratt (KMP) string matching algorithm to find first occurrence of P in T. Show the steps, including the construction of the failure table.
>
> Compare the Brute Force and KMP algorithms in terms of time complexity.

📝 T is printed across a line break as "ABABDABACDABABCA / BAB", i.e. T = ABABDABACDABABCABAB (19 characters); P has 9 characters. The comparison part also covers brute-force matching (aads.u2.naive).

### Standard and compressed tries (GTM 12.5.1-12.5.2)

**Asked:** 2025 Q4(a) (7 marks), 2024 Q4(a) (7 marks) · 14 marks offered

**2025 · Sr. 5707 · Q4(a) · 7 marks** 🆕  
*B.Sc. (H) CS Sem V · DSC (NEP-UGCF-2022) · UPC 2342013501 · Sr. 5707 (set K) · Section B: attempt any 4 of Q2-Q7 · numerical · [PDF p. 2](bsc-5-sem-computer-science-algorithms-and-advanced-data-structures-5707-2025.pdf#page=2)*

> Considering the set of words: {programmer, programming, progress, project, python, slack, stack, stream, string, structure, algorithm, algebra, alpha} make a standard trie to store these words. By converting it into a compressed trie, show how much space is saved.

**2024 · Sr. 1057 · Q4(a) · 7 marks**  
*B.Sc. (H) CS Sem V · DSC (NEP-UGCF-2022) · UPC 2342013501 · Sr. 1057 (set I) · Section B: attempt any 4 of Q2-Q7 · numerical · [PDF p. 7](bsc-5-sem-computer-science-algorithms-and-advanced-data-structures-1057-2025.pdf#page=7)*

> Given the following set of words: ["cat", "bat", "rat", "at", "batman", "sat", "saturday", "rattle", "cattle", "ate", "battle", "satin"], Construct a standard trie to store these words.
>
> Also show the Compressed trie for the standard trie created above. What is the advantage of using a compressed trie?

### Suffix tries (GTM 12.5.3)

**Asked:** 2025 Q3(a) (7 marks) · 7 marks offered

**2025 · Sr. 5707 · Q3(a) · 7 marks** 🆕  
*B.Sc. (H) CS Sem V · DSC (NEP-UGCF-2022) · UPC 2342013501 · Sr. 5707 (set K) · Section B: attempt any 4 of Q2-Q7 · explain · [PDF p. 2](bsc-5-sem-computer-science-algorithms-and-advanced-data-structures-5707-2025.pdf#page=2)*

> How the suffix trie of a string S of length n can be used to check if a pattern P of length m is a substring of S in O(m) time? Illustrate with the pattern "NAN" on the suffix trie for "BANANAS". Why is a suffix trie not the preferred data structure for large genomic sequences despite its powerful substring operations?

### Search engines, inverted files (GTM 12.5.4)

**Asked:** 2025 Q1(a) (3 marks), 2024 Q1(g) (2 marks) · 5 marks offered

**2025 · Sr. 5707 · Q1(a) · 3 marks** 🆕  
*B.Sc. (H) CS Sem V · DSC (NEP-UGCF-2022) · UPC 2342013501 · Sr. 5707 (set K) · Section A: compulsory · compare / differentiate · [PDF p. 1](bsc-5-sem-computer-science-algorithms-and-advanced-data-structures-5707-2025.pdf#page=1)*

> Differentiate between the crawling and indexing phases of a search engine's workflow.

**2024 · Sr. 1057 · Q1(g) · 2 marks**  
*B.Sc. (H) CS Sem V · DSC (NEP-UGCF-2022) · UPC 2342013501 · Sr. 1057 (set I) · Section A: compulsory · definition · [PDF p. 4](bsc-5-sem-computer-science-algorithms-and-advanced-data-structures-1057-2025.pdf#page=4)*

> What is inverted index (or inverted file) with respect to search engines.

### Network flows: Ford-Fulkerson, residual graphs, augmenting paths (KT 7.1)

**Asked:** 2025 Q1(f) (5 marks), 2025 Q6(b) (8 marks), 2024 Q1(d) (5 marks), 2024 Q6(b) (8 marks) · 26 marks offered

**2025 · Sr. 5707 · Q1(f) · 5 marks** 🆕  
*B.Sc. (H) CS Sem V · DSC (NEP-UGCF-2022) · UPC 2342013501 · Sr. 5707 (set K) · Section A: compulsory · explain · [PDF p. 1](bsc-5-sem-computer-science-algorithms-and-advanced-data-structures-5707-2025.pdf#page=1)*

> What is meant by a residual graph G_f for a flow network G with a flow f and what is significance of a backward edge in this residual graph? Explain with the help of an example

**2025 · Sr. 5707 · Q6(b) · 8 marks** 🆕  
*B.Sc. (H) CS Sem V · DSC (NEP-UGCF-2022) · UPC 2342013501 · Sr. 5707 (set K) · Section B: attempt any 4 of Q2-Q7 · numerical · [PDF p. 3](bsc-5-sem-computer-science-algorithms-and-advanced-data-structures-5707-2025.pdf#page=3)*

> Apply the Ford-Fulkerson algorithm to find maximum flow from S (Source) to T (Sink) in the following graph G. Show the residual graph after every augmentation step. How does the Ford-Fulkerson algorithm ensure that the flow is maximized.
>
> **Figure (described):** Flow network, directed, vertices S, A, B, C, D, T; capacities S->A (10), S->B (5), A->B (5), A->C (8), A->D (3), B->C (4), B->D (7), C->T (12), D->T (6). Source S, sink T.

📝 The last part (why the flow is maximum) is the max-flow min-cut argument of KT 7.2, which the guidelines leave out; KT 7.1 only shows the algorithm stops when no augmenting path is left.

**2024 · Sr. 1057 · Q1(d) · 5 marks**  
*B.Sc. (H) CS Sem V · DSC (NEP-UGCF-2022) · UPC 2342013501 · Sr. 1057 (set I) · Section A: compulsory · proof · [PDF p. 3](bsc-5-sem-computer-science-algorithms-and-advanced-data-structures-1057-2025.pdf#page=3)*

> Given a residual graph, G with a flow, f and v(f) be the value of flow. The function bottleneck(p,f) for an augmenting path P is the minimum residual capacity with respect to the flow f. Argue that the bottleneck(P,f) always greater than zero.
>
> If the v(f') is equal to the v(f) + bottleneck(P,f).
>
> Prove that v(f') is greater than v(f) and the capacity condition holds for f'.

📝 Source: Kleinberg-Tardos 7.1 (augmenting along P and showing that f' is a flow).

**2024 · Sr. 1057 · Q6(b) · 8 marks**  
*B.Sc. (H) CS Sem V · DSC (NEP-UGCF-2022) · UPC 2342013501 · Sr. 1057 (set I) · Section B: attempt any 4 of Q2-Q7 · numerical · [PDF p. 10](bsc-5-sem-computer-science-algorithms-and-advanced-data-structures-1057-2025.pdf#page=10)*

> Consider the following directed graph, G with A, B, C, D, S, T as the nodes representing a flow network :
>
> S → A (capacity 10)  
> S → C (capacity 10)  
> A → B (capacity 4)  
> A → C (capacity 2)  
> A → D (capacity 8)  
> B → T (capacity 10)  
> C → D (capacity 9)  
> D → B (capacity 6)  
> D → T (capacity 10)
>
> Apply the Ford-Fulkerson algorithm to find the maximum flow from source S to sink T. How does the Ford Fulkerson algorithm ensure that the flow is maximized?
>
> **Figure (described):** No drawing; the edges are given in the text. Flow network (directed), 6 vertices S, A, B, C, D, T, 9 edges with capacities: S->A (10), S->C (10), A->B (4), A->C (2), A->D (8), B->T (10), C->D (9), D->B (6), D->T (10). Source S, sink T.

📝 The second question (why the final flow is a maximum flow) is answered with cuts, the max-flow min-cut argument of KT 7.2, outside the listed section; the trace itself is KT 7.1.

## Unit 3 · More on Trees (B-trees, 2-4 trees) and More on Graphs (Bellman-Ford, Union-Find, Kruskal)

### B-trees: order, search, insertion, deletion, height (Drozdek 7.1.1)

**Asked:** 2025 Q4(b) (8 marks), 2025 Q7(b) (8 marks), 2024 Q3(b) (8 marks), 2024 Q7(b) (8 marks) · 32 marks offered

**2025 · Sr. 5707 · Q4(b) · 8 marks** 🆕  
*B.Sc. (H) CS Sem V · DSC (NEP-UGCF-2022) · UPC 2342013501 · Sr. 5707 (set K) · Section B: attempt any 4 of Q2-Q7 · numerical · [PDF p. 3](bsc-5-sem-computer-science-algorithms-and-advanced-data-structures-5707-2025.pdf#page=3)*

> What is the minimum number of keys allowed in the root node, non-root internal node, and leaf node in a B-Tree of order m? Create a B-tree of order 3 with help of operations (insert 10), (insert 20), (insert 5), (delete 10), (insert 15), (insert 25), (delete 5), (insert 30). Show the state of tree after each operation.

**2025 · Sr. 5707 · Q7(b) · 8 marks** 🆕  
*B.Sc. (H) CS Sem V · DSC (NEP-UGCF-2022) · UPC 2342013501 · Sr. 5707 (set K) · Section B: attempt any 4 of Q2-Q7 · algorithm · [PDF p. 4](bsc-5-sem-computer-science-algorithms-and-advanced-data-structures-5707-2025.pdf#page=4)*

> Explain the process of deletion of a key in a B-Tree. Consider a B-Tree of order 4 with following initial structure: Delete 3 and 6 from the B-Tree and clearly show all the necessary steps involved in deleting these keys.
>
> **Figure (described):** B-tree of order 4, two levels. Root: [5 | 9 | empty]. Children left to right: [3 | empty | empty] (keys < 5), [6 | 8 | empty] (between 5 and 9), [11 | 15 | empty] (keys > 9).

📝 The tree is drawn on page 4, under the question.

**2024 · Sr. 1057 · Q3(b) · 8 marks**  
*B.Sc. (H) CS Sem V · DSC (NEP-UGCF-2022) · UPC 2342013501 · Sr. 1057 (set I) · Section B: attempt any 4 of Q2-Q7 · numerical · [PDF p. 7](bsc-5-sem-computer-science-algorithms-and-advanced-data-structures-1057-2025.pdf#page=7)*

> Does the splitting of a node at the time of insertion always increase the height of the tree?
>
> Construct a B-tree of order 5 which is initially empty. Insert the following keys into the B-tree: 7,15,11,25,12,10,22,30,20,5,27,30,18. After each insertion, show the structure of the B-tree. What is the height of the final tree?

📝 30 appears twice in the key list as printed.

**2024 · Sr. 1057 · Q7(b) · 8 marks**  
*B.Sc. (H) CS Sem V · DSC (NEP-UGCF-2022) · UPC 2342013501 · Sr. 1057 (set I) · Section B: attempt any 4 of Q2-Q7 · numerical · [PDF p. 11](bsc-5-sem-computer-science-algorithms-and-advanced-data-structures-1057-2025.pdf#page=11)*

> Explain the deletion process in B-trees.Consider a B-tree of order 4 (maximum 3 keys per node) with the following initial structure:
>
> [Figure]
>
> Delete the keys 30 and 50 from the B-tree. Show all the necessary steps involved in the deletion process.
>
> **Figure (described):** B-tree of order 4 with two levels; each node is drawn with 3 key slots. Root: [20 | 40 | empty]. Children, left to right: [10 | empty | empty] (keys < 20), [30 | empty | empty] (between 20 and 40), [50 | 60 | 70] (keys > 40).
>
> ![Q7(b) figure](images/bsc-5-sem-computer-science-algorithms-and-advanced-data-structures-1057-2025/q7-b-1.jpg)

📝 Figure on page 11; the instruction 'Delete the keys 30 and 50 ...' and the marks are on page 12.

### 2-4 trees and their red-black / vh-tree form: properties, height vs number of nodes (Drozdek 7.1.8, no insertion or deletion)

**Asked:** 2025 Q1(b) (3 marks), 2024 Q1(f) (4 marks) · 7 marks offered

**2025 · Sr. 5707 · Q1(b) · 3 marks** 🆕  
*B.Sc. (H) CS Sem V · DSC (NEP-UGCF-2022) · UPC 2342013501 · Sr. 5707 (set K) · Section A: compulsory · justify / comment · [PDF p. 1](bsc-5-sem-computer-science-algorithms-and-advanced-data-structures-5707-2025.pdf#page=1)*

> In the VH-tree, what is the maximum number of horizontal pointers that can be traversed consecutively on a path from the root to a leaf? Justify your answer based on the tree's fundamental property.

**2024 · Sr. 1057 · Q1(f) · 4 marks**  
*B.Sc. (H) CS Sem V · DSC (NEP-UGCF-2022) · UPC 2342013501 · Sr. 1057 (set I) · Section A: compulsory · proof · [PDF p. 4](bsc-5-sem-computer-science-algorithms-and-advanced-data-structures-1057-2025.pdf#page=4)*

> Given that in a vh-tree, the shortest path to a leaf consists only of vertical links, and the longest path to another leaf may use both vertical and horizontal links alternately, derive the relationship between the longest path, $path_{longest}$ and the shortest path, $path_{shortest}$. Given a vh-tree with height h, derive the minimum number of nodes $n_{min}$ that the tree can have.

📝 vh-trees (Drozdek) are the binary representation of 2-4 trees (the same structure as red-black trees).

### Bellman-Ford; shortest paths with negative edge weights (KT 6.8)

**Asked:** 2025 Q2(b) (8 marks), 2024 Q2(b) (8 marks) · 16 marks offered

**2025 · Sr. 5707 · Q2(b) · 8 marks** 🆕  
*B.Sc. (H) CS Sem V · DSC (NEP-UGCF-2022) · UPC 2342013501 · Sr. 5707 (set K) · Section B: attempt any 4 of Q2-Q7 · numerical · [PDF p. 2](bsc-5-sem-computer-science-algorithms-and-advanced-data-structures-5707-2025.pdf#page=2)*

> Apply Bellman-Ford algorithm to find the shortest path from a to all other vertices on the following weighted directed graph G. Show the distance progressions of all vertices after each iteration. When does Bellman-Ford algorithm fail? Justify your answer with proper example.
>
> **Figure (described):** Directed weighted graph, vertices a, b, c, d, e; edges a->b (4), a->d (2), d->b (-2), b->c (-1), c->e (-3), e->c (4), d->e (5). Source a.

**2024 · Sr. 1057 · Q2(b) · 8 marks**  
*B.Sc. (H) CS Sem V · DSC (NEP-UGCF-2022) · UPC 2342013501 · Sr. 1057 (set I) · Section B: attempt any 4 of Q2-Q7 · numerical · [PDF p. 5](bsc-5-sem-computer-science-algorithms-and-advanced-data-structures-1057-2025.pdf#page=5)*

> Consider the following weighted directed graph with 4 nodes (A, B, C, D) with the following edges and weights :
>
> A → B (weight 3)  
> A → C (weight -2)  
> B → D (weight 2)  
> C → B (weight -1)  
> D → A (weight 1)
>
> Use the Bellman-Ford algorithm to find the shortest path from vertex A to D.
>
> Can we find the shortest path in a graph, if it contains a negative cycle? Support your answer with proper arguments.
>
> **Figure (described):** No drawing; the edges are given in the text. Directed weighted graph, 4 vertices A, B, C, D, 5 edges: A->B (3), A->C (-2), B->D (2), C->B (-1), D->A (1). Source A, target D.

📝 The edge list runs from page 5 onto page 6.

### Union-Find data structure (KT 4.6)

**Asked:** 2025 Q5(b) (8 marks), 2024 Q4(b) (8 marks) · 16 marks offered

**2025 · Sr. 5707 · Q5(b) · 8 marks** 🆕  
*B.Sc. (H) CS Sem V · DSC (NEP-UGCF-2022) · UPC 2342013501 · Sr. 5707 (set K) · Section B: attempt any 4 of Q2-Q7 · proof · [PDF p. 3](bsc-5-sem-computer-science-algorithms-and-advanced-data-structures-5707-2025.pdf#page=3)*

> Consider the Union-Find data structure where Union procedure performs union by rank and Find procedure performs path compression. Prove that irrespective of the sequence of operations, the rank of any node is strictly less than its parent. Prove that the maximum rank of any node in a connected component containing n nodes is at most [log2n]. How does the performance change if Union procedure does not perform union by rank?

📝 [log2n] is printed with square brackets for the floor. Union by rank is the CLRS form; KT 4.6 uses union by size, which gives the same log n bound.

**2024 · Sr. 1057 · Q4(b) · 8 marks**  
*B.Sc. (H) CS Sem V · DSC (NEP-UGCF-2022) · UPC 2342013501 · Sr. 1057 (set I) · Section B: attempt any 4 of Q2-Q7 · proof · [PDF p. 7](bsc-5-sem-computer-science-algorithms-and-advanced-data-structures-1057-2025.pdf#page=7)*

> Consider the array implementation of the Union-Find data structure for set S of size n, where unions keep the name of the larger set. Prove the following :
>
> (i) Find operation takes O(1) time,  
> (ii) MakeUnionFind(S) takes O(n) time, and  
> (iii) Sequence of k Union operations takes at most O(k log k) time.
>
> Explain the role of the "name of the larger set" optimization in the Union-Find data structure. How does this optimization reduce the height of the tree created during the union process?

📝 Kleinberg-Tardos 4.6 (array-based Union-Find). The 'height of the tree' part fits the pointer-based version with union by size. Starts on page 7, (i)-(iii) on page 8.

### Kruskal's algorithm and minimum spanning trees (KT 4.6)

**Asked:** 2025 Q1(g) (5 marks), 2024 Q1(b) (5 marks) · 10 marks offered

**2025 · Sr. 5707 · Q1(g) · 5 marks** 🆕  
*B.Sc. (H) CS Sem V · DSC (NEP-UGCF-2022) · UPC 2342013501 · Sr. 5707 (set K) · Section A: compulsory · algorithm · [PDF p. 2](bsc-5-sem-computer-science-algorithms-and-advanced-data-structures-5707-2025.pdf#page=2)*

> Write Kruskal's algorithm for finding Minimum Spanning Tree. Apply the same on the following weighted undirected graph. Clearly show every step of addition of selected edge to generate MST.
>
> **Figure (described):** Undirected weighted graph, vertices a, b, c, d, e; 8 edges: a-b (4), a-c (2), a-d (10), b-d (6), b-e (7), c-d (5), c-e (9), d-e (1).

**2024 · Sr. 1057 · Q1(b) · 5 marks**  
*B.Sc. (H) CS Sem V · DSC (NEP-UGCF-2022) · UPC 2342013501 · Sr. 1057 (set I) · Section A: compulsory · explain · [PDF p. 2](bsc-5-sem-computer-science-algorithms-and-advanced-data-structures-1057-2025.pdf#page=2)*

> Explain Kruskal's Algorithm for finding the Minimum Spanning Tree (MST) in an undirected weighted graph.
>
> Discuss how the Union-Find data structure is used by Kruskal's algorithm to efficiently detect cycles during edge addition.

📝 Second part is Union-Find (aads.u3.unionfind).

## Unit 4 · Randomization: Randomized Quicksort, Randomized Select, Skip Lists

### Randomized quicksort, pivot choice (CLRS 7.3)

**Asked:** 2025 Q1(e) (5 marks), 2024 Q1(c) (5 marks) · 10 marks offered

**2025 · Sr. 5707 · Q1(e) · 5 marks** 🆕  
*B.Sc. (H) CS Sem V · DSC (NEP-UGCF-2022) · UPC 2342013501 · Sr. 5707 (set K) · Section A: compulsory · compare / differentiate · [PDF p. 1](bsc-5-sem-computer-science-algorithms-and-advanced-data-structures-5707-2025.pdf#page=1)*

> Give an example of a dataset consisting of 7 elements that results in the worst case for Quick Sort. Using this dataset, Sort the array using Quick Sort (with the last element as the pivot). Sort the same array using Randomized Quick Sort (selecting a random pivot in each partition). Compare the impact of pivot selection on the performance in both cases.

**2024 · Sr. 1057 · Q1(c) · 5 marks**  
*B.Sc. (H) CS Sem V · DSC (NEP-UGCF-2022) · UPC 2342013501 · Sr. 1057 (set I) · Section A: compulsory · compare / differentiate · [PDF p. 2](bsc-5-sem-computer-science-algorithms-and-advanced-data-structures-1057-2025.pdf#page=2)*

> Consider the following array:
>
> A = [6, 12, 23, 29, 31, 36, 42, 48, 59, 60]
>
> Compare the performance of Quicksort and Randomized Quicksort for sorting the given array, A. Explain the impact of pivot selection on the partitioning process for both the algorithms and how it influences the overall time complexity.

📝 Starts on page 2, continues on page 3.

### Randomized select: i-th smallest in expected linear time (CLRS 9.2)

**Asked:** 2025 Q5(a) (7 marks), 2024 Q6(a) (7 marks) · 14 marks offered

**2025 · Sr. 5707 · Q5(a) · 7 marks** 🆕  
*B.Sc. (H) CS Sem V · DSC (NEP-UGCF-2022) · UPC 2342013501 · Sr. 5707 (set K) · Section B: attempt any 4 of Q2-Q7 · numerical · [PDF p. 3](bsc-5-sem-computer-science-algorithms-and-advanced-data-structures-5707-2025.pdf#page=3)*

> What is meant by a partition being helpful in Randomized-Select and prove that probability of a partition being helpful is at least 1/2. Considering an unsorted array of integers A = {34, 17, 28, 12, 45, 19, 7, 72, 67, 4, 93, 52, 10, 86}, find 6th smallest element using Randomized-Select algorithm. Element at 1/4th location of resultant array is selected as pivot every time.

**2024 · Sr. 1057 · Q6(a) · 7 marks**  
*B.Sc. (H) CS Sem V · DSC (NEP-UGCF-2022) · UPC 2342013501 · Sr. 1057 (set I) · Section B: attempt any 4 of Q2-Q7 · numerical · [PDF p. 9](bsc-5-sem-computer-science-algorithms-and-advanced-data-structures-1057-2025.pdf#page=9)*

> Consider the following unsorted array of integers:
>
> A = [39, 12, 57, 23, 89, 11, 4, 70, 18, 42, 35, 8, 61, 26]
>
> Find the i-th smallest element where i = 7 from the array A using the Randomized Select algorithm, where the first element of the resulting array is selected as the pivot.
>
> When do we say a partition is helpful and show that the probability of helpful partition is atleast ½.

📝 14 elements. The 'helpful partition' part is the expected-time analysis of RANDOMIZED-SELECT in CLRS 4e 9.2 (a partitioning is helpful with probability at least 1/2); Kleinberg-Tardos 13.5 calls the same idea a 'central splitter'.

### Skip lists: search, insertion, removal (GTM 9.4, 9.4.1)

**Asked:** 2025 Q7(a) (7 marks), 2024 Q5(b) (8 marks) · 15 marks offered

**2025 · Sr. 5707 · Q7(a) · 7 marks** 🆕  
*B.Sc. (H) CS Sem V · DSC (NEP-UGCF-2022) · UPC 2342013501 · Sr. 5707 (set K) · Section B: attempt any 4 of Q2-Q7 · numerical · [PDF p. 3](bsc-5-sem-computer-science-algorithms-and-advanced-data-structures-5707-2025.pdf#page=3)*

> Describe how a node's height is determined during insertion in a typical skip list implementation. What is the probability that a node will reach a height of exactly k? Using this, show that the expected number of nodes at level h is n/2^h. Trace the search path for the element 42 in the following skip list.
>
> **Figure (described):** Skip list, levels 3 to 0 (left to right, -inf to +inf): Level 3: -inf, 75, +inf. Level 2: -inf, 15, 75, +inf. Level 1: -inf, 15, 25, 75, +inf. Level 0: -inf, 15, 25, 42, 75, 90, +inf. (Drawn on page 4, top.)

📝 The skip list is drawn at the top of page 4. P(height exactly k) and the n/2^h count are the skip-list analysis of GTM 9.4.2, which the guidelines leave out (they list 9.4 and 9.4.1).

**2024 · Sr. 1057 · Q5(b) · 8 marks**  
*B.Sc. (H) CS Sem V · DSC (NEP-UGCF-2022) · UPC 2342013501 · Sr. 1057 (set I) · Section B: attempt any 4 of Q2-Q7 · explain · [PDF p. 9](bsc-5-sem-computer-science-algorithms-and-advanced-data-structures-1057-2025.pdf#page=9)*

> Do we need to restrict the number of levels in a skip list? Justify your answer.
>
> Consider a skip list S with n elements and the insertion policy that restricts the top-level h to a fixed value $h=\max\{10, 2[\log n]\}$, where n is the current number of entries in the skip list.
>
> How does the given policy impact the structure of the skip list during insertion?How does the condition $[\log n] < [\log(n+1)]$ help allow an insertion to increase the height of the skip list by atmost one level?

📝 Square brackets as printed; in Goodrich-Tamassia-Mount the policy is $h = \max\{10, 2\lceil \log n \rceil\}$ and the condition is $\lceil \log n \rceil < \lceil \log(n+1) \rceil$.

## No longer in the syllabus

These parts of the 2024 paper (Sr. 1057) are on topics the new guidelines dropped. Skip them unless you have time.

### Lists, vectors and sequences (old Unit 1)

**Asked:** 2024 Q1(a) (5 marks), 2024 Q5(a) (7 marks) · 12 marks offered

**2024 · Sr. 1057 · Q1(a) · 5 marks**  
*B.Sc. (H) CS Sem V · DSC (NEP-UGCF-2022) · UPC 2342013501 · Sr. 1057 (set I) · Section A: compulsory · explain · outside the current syllabus · [PDF p. 2](bsc-5-sem-computer-science-algorithms-and-advanced-data-structures-1057-2025.pdf#page=2)*

> Analyze the performance of the following operations of the List data structure as specified by the Standard Template Library of C++: push_front(e), push_back(e), pop_front( ), and pop_back( ).
>
> Under what circumstances would you prefer a std::list over a std::vector?

**2024 · Sr. 1057 · Q5(a) · 7 marks**  
*B.Sc. (H) CS Sem V · DSC (NEP-UGCF-2022) · UPC 2342013501 · Sr. 1057 (set I) · Section B: attempt any 4 of Q2-Q7 · algorithm · outside the current syllabus · [PDF p. 8](bsc-5-sem-computer-science-algorithms-and-advanced-data-structures-1057-2025.pdf#page=8)*

> Give pseudo-code for the following operations of Sequence Abstract Data Type using an array implementation :
>
> (i) Insert from the back,  
> (ii) Remove from the end,  
> (iii) To access an element at any index
>
> What is the running time for each of these operations?

### Hash tables (old Unit 2)

**Asked:** 2024 Q1(e) (4 marks), 2024 Q3(a) (7 marks) · 11 marks offered

**2024 · Sr. 1057 · Q1(e) · 4 marks**  
*B.Sc. (H) CS Sem V · DSC (NEP-UGCF-2022) · UPC 2342013501 · Sr. 1057 (set I) · Section A: compulsory · explain · outside the current syllabus · [PDF p. 3](bsc-5-sem-computer-science-algorithms-and-advanced-data-structures-1057-2025.pdf#page=3)*

> Given the sequence of probes generated by quadratic probing for keys, K
>
> $p(i) = h(K) + (-1)^{i-1}((i + 1)/2)^2$
>
> for i = 1, 2, ...., TSize - 1 i.e. h(K), h(K)+1, h(K)-1, h(K)+4, h(K)-4,...
>
> What happens if the table size, TSize is not prime?
>
> Can quadratic probing guarantee the use of all positions in the table for a non-prime table size?

📝 Formula as printed, with no floor brackets; Drozdek's version is $h(K) + (-1)^{i-1}\lfloor (i+1)/2 \rfloor^2$. Starts on page 3, continues on page 4.

**2024 · Sr. 1057 · Q3(a) · 7 marks**  
*B.Sc. (H) CS Sem V · DSC (NEP-UGCF-2022) · UPC 2342013501 · Sr. 1057 (set I) · Section B: attempt any 4 of Q2-Q7 · numerical · outside the current syllabus · [PDF p. 6](bsc-5-sem-computer-science-algorithms-and-advanced-data-structures-1057-2025.pdf#page=6)*

> Consider a hash table of size 8, with the following hash function:
>
> $H(k) = (k \bmod 8)$.
>
> Insert the following set of keys : {14, 30, 22, 10, 50, 60, 90} using the given hash function and for collision resolution use linear probing.
>
> Discuss the advantages and disadvantages of linear probing and quadratic probing in terms of collision handling and performance.

---

Built 2026-12-04 with `sem 5/tracker/render_banks.py`. Source: the clghub PYQ dataset (dudelhi.com scans) for 2024 and Ramanujan College library's website for 2025, with every question checked against the page images. Question counts are leaf parts: 1(a), 1(b), ... each count once.

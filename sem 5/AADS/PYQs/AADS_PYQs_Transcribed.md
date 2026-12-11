# Algorithms and Advanced Data Structures: Previous Year Question Papers (Transcribed)

**B.Sc. (Hons.) Computer Science · Semester V · DSC-13 · UPC 2342013501 · University of Delhi (UGCF 2022)**

Every AADS paper, newest first, in full, as printed. Each part ends with its marks and its unit and topic under the new guidelines ([Guidelines_Algo_AdvancedDS.pdf](../Guidelines_Algo_AdvancedDS.pdf)). Parts on topics the guidelines dropped are tagged *outside syllabus*.

Sorted by topic instead: [AADS_PYQ_Question_Bank.md](AADS_PYQ_Question_Bank.md).

## 2025 · Sr. No. 5707 · Set K · Algorithms and Advanced Data Structures 🆕

| Field | Value |
|---|---|
| Course | B.Sc. (H) Computer Science |
| Semester | V |
| Scheme | DSC (NEP-UGCF-2022) |
| Unique Paper Code | 2342013501 |
| Duration · Max marks | 3 Hours · 90 |
| Exam | Regular written end-semester exam |
| Year | The paper prints no date. It is the Nov-Dec 2025 end-semester exam: Ramanujan College library files it under its 2025-2026 papers, and its PDF was made on 30 Dec 2025. |
| PDF | [bsc-5-sem-computer-science-algorithms-and-advanced-data-structures-5707-2025.pdf](bsc-5-sem-computer-science-algorithms-and-advanced-data-structures-5707-2025.pdf) |

**Instructions to candidates**

1. Write your Roll No. on the top immediately on receipt of this question paper.
2. This question paper has two sections A and B.
3. Section A carries 30 marks and each question in Section B carries 15 marks.
4. Section A is compulsory.
5. Attempt any 4 questions from Section B.
6. Parts of a question must be attempted together.

**Pattern:** Section A: Q1 compulsory, 7 parts (3+3+4+5+5+5+5) = 30 marks; Section B: attempt any 4 of Q2-Q7, 15 marks each (parts of 7 and 8) = 60 marks; total 90.

> **Notes on this paper**
> - The first AADS paper set on the new 4-unit guidelines: every part is on a syllabus topic, with no lists, vectors, sequences or hashing. English only; no Hindi text.
> - Not in the clghub (dudelhi.com) dataset. The scan is from Ramanujan College library's website and carries its stamp.
> - Each part's marks are printed at the right margin just below its last line.
> - Marks offered add up to 30 + 6 x 15 = 120, of which 90 are attempted.
> - Page 4 ends with '(1500)', the number of copies printed, not a mark.

### Section A

**1(a)** Differentiate between the crawling and indexing phases of a search engine's workflow. **[3 marks]**

*Unit 2 · Search engines, inverted files (GTM 12.5.4) · compare / differentiate*

**1(b)** In the VH-tree, what is the maximum number of horizontal pointers that can be traversed consecutively on a path from the root to a leaf? Justify your answer based on the tree's fundamental property. **[3 marks]**

*Unit 3 · 2-4 trees and their red-black / vh-tree form: properties, height vs number of nodes (Drozdek 7.1.8, no insertion or deletion) · justify / comment*

**1(c)** Consider a binary counter of 4 bits that starts from 0 and supports only an INCREMENT operation. Using the accounting method of amortized analysis, determine the amortized cost per INCREMENT operation. Assign a credit to each bit flip and explain how these credits are used to pay for expensive operations. **[4 marks]**

*Unit 1 · Amortized analysis: aggregate and accounting methods (CLRS 16.1-16.2) · explain*

**1(d)** The Subset-Sum problem is defined as: Given a set of integers and a target sum T, does there exist a subset whose elements add up to T? Describe a brute-force algorithm for Subset-Sum and state its time complexity. Why does this algorithm fall in NP class? **[5 marks]**

*Unit 1 · P, NP and NP-completeness: efficient certification, definition of NP-complete (KT 8.3, 8.4 up to 8.12) · explain*

**1(e)** Give an example of a dataset consisting of 7 elements that results in the worst case for Quick Sort. Using this dataset, Sort the array using Quick Sort (with the last element as the pivot). Sort the same array using Randomized Quick Sort (selecting a random pivot in each partition). Compare the impact of pivot selection on the performance in both cases. **[5 marks]**

*Unit 4 · Randomized quicksort, pivot choice (CLRS 7.3) · compare / differentiate*

**1(f)** What is meant by a residual graph G_f for a flow network G with a flow f and what is significance of a backward edge in this residual graph? Explain with the help of an example **[5 marks]**

*Unit 2 · Network flows: Ford-Fulkerson, residual graphs, augmenting paths (KT 7.1) · explain*

**1(g)** Write Kruskal's algorithm for finding Minimum Spanning Tree. Apply the same on the following weighted undirected graph. Clearly show every step of addition of selected edge to generate MST. **[5 marks]**

*Figure (described):* Undirected weighted graph, vertices a, b, c, d, e; 8 edges: a-b (4), a-c (2), a-d (10), b-d (6), b-e (7), c-d (5), c-e (9), d-e (1).

*Unit 3 · Kruskal's algorithm and minimum spanning trees (KT 4.6) · algorithm*

### Section B

**2(a)** Explain Independent Set and Vertex-Cover problems. Prove that Independent Set ≤_P Vertex-Cover. **[7 marks]**

*Unit 1 · Polynomial-time reductions: Independent Set, Vertex Cover, Set Cover, Set Packing (KT 8.1) · proof*

**2(b)** Apply Bellman-Ford algorithm to find the shortest path from a to all other vertices on the following weighted directed graph G. Show the distance progressions of all vertices after each iteration. When does Bellman-Ford algorithm fail? Justify your answer with proper example. **[8 marks]**

*Figure (described):* Directed weighted graph, vertices a, b, c, d, e; edges a->b (4), a->d (2), d->b (-2), b->c (-1), c->e (-3), e->c (4), d->e (5). Source a.

*Unit 3 · Bellman-Ford; shortest paths with negative edge weights (KT 6.8) · numerical*

**3(a)** How the suffix trie of a string S of length n can be used to check if a pattern P of length m is a substring of S in O(m) time? Illustrate with the pattern "NAN" on the suffix trie for "BANANAS". Why is a suffix trie not the preferred data structure for large genomic sequences despite its powerful substring operations? **[7 marks]**

*Unit 2 · Suffix tries (GTM 12.5.3) · explain*

**3(b)** Using Knuth-Morris-Pratt (KMP) algorithm, construct the failure function for P = "ABAABAC" and find the first occurrence of the pattern P in the text string T = "ABABACABABABAABACABAC" clearly illustrating all shifts and comparisons. Compare the Brute Force and KMP algorithms in terms of time complexity. **[8 marks]**

*Unit 2 · KMP algorithm and failure function (GTM 12.3.3) · numerical*

**4(a)** Considering the set of words: {programmer, programming, progress, project, python, slack, stack, stream, string, structure, algorithm, algebra, alpha} make a standard trie to store these words. By converting it into a compressed trie, show how much space is saved. **[7 marks]**

*Unit 2 · Standard and compressed tries (GTM 12.5.1-12.5.2) · numerical*

**4(b)** What is the minimum number of keys allowed in the root node, non-root internal node, and leaf node in a B-Tree of order m? Create a B-tree of order 3 with help of operations (insert 10), (insert 20), (insert 5), (delete 10), (insert 15), (insert 25), (delete 5), (insert 30). Show the state of tree after each operation. **[8 marks]**

*Unit 3 · B-trees: order, search, insertion, deletion, height (Drozdek 7.1.1) · numerical*

**5(a)** What is meant by a partition being helpful in Randomized-Select and prove that probability of a partition being helpful is at least 1/2. Considering an unsorted array of integers A = {34, 17, 28, 12, 45, 19, 7, 72, 67, 4, 93, 52, 10, 86}, find 6th smallest element using Randomized-Select algorithm. Element at 1/4th location of resultant array is selected as pivot every time. **[7 marks]**

*Unit 4 · Randomized select: i-th smallest in expected linear time (CLRS 9.2) · numerical*

**5(b)** Consider the Union-Find data structure where Union procedure performs union by rank and Find procedure performs path compression. Prove that irrespective of the sequence of operations, the rank of any node is strictly less than its parent. Prove that the maximum rank of any node in a connected component containing n nodes is at most [log2n]. How does the performance change if Union procedure does not perform union by rank? **[8 marks]**

*Unit 3 · Union-Find data structure (KT 4.6) · proof*

**6(a)** A queue is implemented using two stacks, Stack1 and Stack2. ENQUEUE pushes elements onto Stack1. DEQUEUE pops from Stack2 if it's not empty; if Stack2 is empty, all elements from Stack1 are popped and pushed onto Stack2 before the DEQUEUE. Using the accounting method, assign an amortized cost of 3 for ENQUEUE and 1 for DEQUEUE. Show that these credits suffice to pay for all operations. Explain why the amortized cost per operation is O(1) even though some DEQUEUE operations may take O(n) time. **[7 marks]**

*Unit 1 · Amortized analysis: aggregate and accounting methods (CLRS 16.1-16.2) · proof*

**6(b)** Apply the Ford-Fulkerson algorithm to find maximum flow from S (Source) to T (Sink) in the following graph G. Show the residual graph after every augmentation step. How does the Ford-Fulkerson algorithm ensure that the flow is maximized. **[8 marks]**

*Figure (described):* Flow network, directed, vertices S, A, B, C, D, T; capacities S->A (10), S->B (5), A->B (5), A->C (8), A->D (3), B->C (4), B->D (7), C->T (12), D->T (6). Source S, sink T.

*Unit 2 · Network flows: Ford-Fulkerson, residual graphs, augmenting paths (KT 7.1) · numerical*

**7(a)** Describe how a node's height is determined during insertion in a typical skip list implementation. What is the probability that a node will reach a height of exactly k? Using this, show that the expected number of nodes at level h is n/2^h. Trace the search path for the element 42 in the following skip list. **[7 marks]**

*Figure (described):* Skip list, levels 3 to 0 (left to right, -inf to +inf): Level 3: -inf, 75, +inf. Level 2: -inf, 15, 75, +inf. Level 1: -inf, 15, 25, 75, +inf. Level 0: -inf, 15, 25, 42, 75, 90, +inf. (Drawn on page 4, top.)

*Unit 4 · Skip lists: search, insertion, removal (GTM 9.4, 9.4.1) · numerical*

**7(b)** Explain the process of deletion of a key in a B-Tree. Consider a B-Tree of order 4 with following initial structure: Delete 3 and 6 from the B-Tree and clearly show all the necessary steps involved in deleting these keys. **[8 marks]**

*Figure (described):* B-tree of order 4, two levels. Root: [5 | 9 | empty]. Children left to right: [3 | empty | empty] (keys < 5), [6 | 8 | empty] (between 5 and 9), [11 | 15 | empty] (keys > 9).

*Unit 3 · B-trees: order, search, insertion, deletion, height (Drozdek 7.1.1) · algorithm*

---

## 2024 · Sr. No. 1057 · Set I · Algorithms and Advanced Data Structures

| Field | Value |
|---|---|
| Course | B.Sc. (H) Computer Science |
| Semester | V |
| Scheme | DSC (NEP-UGCF-2022) |
| Unique Paper Code | 2342013501 |
| Duration · Max marks | 3 Hours · 90 |
| Exam | Regular written end-semester exam |
| Year | The paper prints no date. It is the Dec 2024 end-semester exam: a library copy is stamped 13/12/2024, and Ramanujan College library's copy is dated 12 Dec 2024. Its file name says 2025 because the source site filed it under 2025. |
| PDF | [bsc-5-sem-computer-science-algorithms-and-advanced-data-structures-1057-2025.pdf](bsc-5-sem-computer-science-algorithms-and-advanced-data-structures-1057-2025.pdf) |

**Instructions to candidates**

1. Write your Roll No. on the top immediately on receipt of this question paper.
2. This question paper has two sections A and B.
3. Question 1 in Section A is compulsory.
4. Attempt any 4 questions from Section B.
5. Parts of a question must be attempted together.
6. Section A carries 30 marks and each question in Section B carries 15 marks.

**Pattern:** Section A: Q1 compulsory, 7 parts (5+5+5+5+4+4+2) = 30 marks; Section B: attempt any 4 of Q2-Q7, 15 marks each (parts of 7 and 8) = 60 marks; total 90.

> **Notes on this paper**
> - The first AADS (DSC-13, NEP-UGCF-2022) paper. It was set on the old 7-unit syllabus: under the new 4-unit syllabus its list/vector/sequence and hashing parts (1(a), 1(e), 3(a), 5(a)) are outside, and 7(a) (amortized cost of an extendable array) is only related. English only; no Hindi text.
> - Marks offered add up to 30 + 6 x 15 = 120, of which 90 are attempted.
> - Some ceiling or floor brackets of the textbook formulas are printed as plain brackets: square brackets in 5(b) and 7(a), round parentheses in 1(e); see the notes on those parts.

### Section A

**1(a)** Analyze the performance of the following operations of the List data structure as specified by the Standard Template Library of C++: push_front(e), push_back(e), pop_front( ), and pop_back( ).

Under what circumstances would you prefer a std::list over a std::vector?

**[3+2 marks]**

*outside syllabus · Lists, vectors and sequences (old Unit 1) · explain*

**1(b)** Explain Kruskal's Algorithm for finding the Minimum Spanning Tree (MST) in an undirected weighted graph.

Discuss how the Union-Find data structure is used by Kruskal's algorithm to efficiently detect cycles during edge addition.

**[3+2 marks]**

*Unit 3 · Kruskal's algorithm and minimum spanning trees (KT 4.6) · explain*

**1(c)** Consider the following array:

A = [6, 12, 23, 29, 31, 36, 42, 48, 59, 60]

Compare the performance of Quicksort and Randomized Quicksort for sorting the given array, A. Explain the impact of pivot selection on the partitioning process for both the algorithms and how it influences the overall time complexity.

**[3+2 marks]**

*Unit 4 · Randomized quicksort, pivot choice (CLRS 7.3) · compare / differentiate*

**1(d)** Given a residual graph, G with a flow, f and v(f) be the value of flow. The function bottleneck(p,f) for an augmenting path P is the minimum residual capacity with respect to the flow f. Argue that the bottleneck(P,f) always greater than zero.

If the v(f') is equal to the v(f) + bottleneck(P,f).

Prove that v(f') is greater than v(f) and the capacity condition holds for f'.

**[2+3 marks]**

*Unit 2 · Network flows: Ford-Fulkerson, residual graphs, augmenting paths (KT 7.1) · proof*

**1(e)** Given the sequence of probes generated by quadratic probing for keys, K

$p(i) = h(K) + (-1)^{i-1}((i + 1)/2)^2$

for i = 1, 2, ...., TSize - 1 i.e. h(K), h(K)+1, h(K)-1, h(K)+4, h(K)-4,...

What happens if the table size, TSize is not prime?

Can quadratic probing guarantee the use of all positions in the table for a non-prime table size?

**[2+2 marks]**

*outside syllabus · Hash tables (old Unit 2) · explain*

**1(f)** Given that in a vh-tree, the shortest path to a leaf consists only of vertical links, and the longest path to another leaf may use both vertical and horizontal links alternately, derive the relationship between the longest path, $path_{longest}$ and the shortest path, $path_{shortest}$. Given a vh-tree with height h, derive the minimum number of nodes $n_{min}$ that the tree can have. **[2+2 marks]**

*Unit 3 · 2-4 trees and their red-black / vh-tree form: properties, height vs number of nodes (Drozdek 7.1.8, no insertion or deletion) · proof*

**1(g)** What is inverted index (or inverted file) with respect to search engines. **[2 marks]**

*Unit 2 · Search engines, inverted files (GTM 12.5.4) · definition*

### Section B

**2(a)** Given a text string T="ABABDABACDABABCABAB" and a pattern string P="ABABCABAB", perform the Knuth-Morris-Pratt (KMP) string matching algorithm to find first occurrence of P in T. Show the steps, including the construction of the failure table.

Compare the Brute Force and KMP algorithms in terms of time complexity.

**[4+3 marks]**

*Unit 2 · KMP algorithm and failure function (GTM 12.3.3) · numerical*

**2(b)** Consider the following weighted directed graph with 4 nodes (A, B, C, D) with the following edges and weights :

A → B (weight 3)  
A → C (weight -2)  
B → D (weight 2)  
C → B (weight -1)  
D → A (weight 1)

Use the Bellman-Ford algorithm to find the shortest path from vertex A to D.

Can we find the shortest path in a graph, if it contains a negative cycle? Support your answer with proper arguments.

**[5+3 marks]**

*Figure (described):* No drawing; the edges are given in the text. Directed weighted graph, 4 vertices A, B, C, D, 5 edges: A->B (3), A->C (-2), B->D (2), C->B (-1), D->A (1). Source A, target D.

*Unit 3 · Bellman-Ford; shortest paths with negative edge weights (KT 6.8) · numerical*

**3(a)** Consider a hash table of size 8, with the following hash function:

$H(k) = (k \bmod 8)$.

Insert the following set of keys : {14, 30, 22, 10, 50, 60, 90} using the given hash function and for collision resolution use linear probing.

Discuss the advantages and disadvantages of linear probing and quadratic probing in terms of collision handling and performance.

**[4+3 marks]**

*outside syllabus · Hash tables (old Unit 2) · numerical*

**3(b)** Does the splitting of a node at the time of insertion always increase the height of the tree?

Construct a B-tree of order 5 which is initially empty. Insert the following keys into the B-tree: 7,15,11,25,12,10,22,30,20,5,27,30,18. After each insertion, show the structure of the B-tree. What is the height of the final tree?

**[2+6 marks]**

*Unit 3 · B-trees: order, search, insertion, deletion, height (Drozdek 7.1.1) · numerical*

**4(a)** Given the following set of words: ["cat", "bat", "rat", "at", "batman", "sat", "saturday", "rattle", "cattle", "ate", "battle", "satin"], Construct a standard trie to store these words.

Also show the Compressed trie for the standard trie created above. What is the advantage of using a compressed trie?

**[3+4 marks]**

*Unit 2 · Standard and compressed tries (GTM 12.5.1-12.5.2) · numerical*

**4(b)** Consider the array implementation of the Union-Find data structure for set S of size n, where unions keep the name of the larger set. Prove the following :

(i) Find operation takes O(1) time,  
(ii) MakeUnionFind(S) takes O(n) time, and  
(iii) Sequence of k Union operations takes at most O(k log k) time.

Explain the role of the "name of the larger set" optimization in the Union-Find data structure. How does this optimization reduce the height of the tree created during the union process?

**[4+4 marks]**

*Unit 3 · Union-Find data structure (KT 4.6) · proof*

**5(a)** Give pseudo-code for the following operations of Sequence Abstract Data Type using an array implementation :

(i) Insert from the back,  
(ii) Remove from the end,  
(iii) To access an element at any index

What is the running time for each of these operations?

**[7 marks]**

*outside syllabus · Lists, vectors and sequences (old Unit 1) · algorithm*

**5(b)** Do we need to restrict the number of levels in a skip list? Justify your answer.

Consider a skip list S with n elements and the insertion policy that restricts the top-level h to a fixed value $h=\max\{10, 2[\log n]\}$, where n is the current number of entries in the skip list.

How does the given policy impact the structure of the skip list during insertion?How does the condition $[\log n] < [\log(n+1)]$ help allow an insertion to increase the height of the skip list by atmost one level?

**[2+3+3 marks]**

*Unit 4 · Skip lists: search, insertion, removal (GTM 9.4, 9.4.1) · explain*

**6(a)** Consider the following unsorted array of integers:

A = [39, 12, 57, 23, 89, 11, 4, 70, 18, 42, 35, 8, 61, 26]

Find the i-th smallest element where i = 7 from the array A using the Randomized Select algorithm, where the first element of the resulting array is selected as the pivot.

When do we say a partition is helpful and show that the probability of helpful partition is atleast ½.

**[4+3 marks]**

*Unit 4 · Randomized select: i-th smallest in expected linear time (CLRS 9.2) · numerical*

**6(b)** Consider the following directed graph, G with A, B, C, D, S, T as the nodes representing a flow network :

S → A (capacity 10)  
S → C (capacity 10)  
A → B (capacity 4)  
A → C (capacity 2)  
A → D (capacity 8)  
B → T (capacity 10)  
C → D (capacity 9)  
D → B (capacity 6)  
D → T (capacity 10)

Apply the Ford-Fulkerson algorithm to find the maximum flow from source S to sink T. How does the Ford Fulkerson algorithm ensure that the flow is maximized?

**[8 marks]**

*Figure (described):* No drawing; the edges are given in the text. Flow network (directed), 6 vertices S, A, B, C, D, T, 9 edges with capacities: S->A (10), S->C (10), A->B (4), A->C (2), A->D (8), B->T (10), C->D (9), D->B (6), D->T (10). Source S, sink T.

*Unit 2 · Network flows: Ford-Fulkerson, residual graphs, augmenting paths (KT 7.1) · numerical*

**7(a)** Let V be a vector implemented by means of an extendable array A which is extended with [N/4] additional cells. Capacity of V increases from N to N + [N/4]. Initially V is empty and A has size N = 1, Show that the total time to perform a series of n push operations in V is O(n).

If we extend the array from N to N + k where k is a constant, can the sequence of N push operations in V still be done in O(n) time.

**[4+3 marks]**

*Unit 1 · Amortized analysis: aggregate and accounting methods (CLRS 16.1-16.2) (related) · proof*

**7(b)** Explain the deletion process in B-trees.Consider a B-tree of order 4 (maximum 3 keys per node) with the following initial structure:

[Figure]

Delete the keys 30 and 50 from the B-tree. Show all the necessary steps involved in the deletion process.

**[3+5 marks]**

*Figure (described):* B-tree of order 4 with two levels; each node is drawn with 3 key slots. Root: [20 | 40 | empty]. Children, left to right: [10 | empty | empty] (keys < 20), [30 | empty | empty] (between 20 and 40), [50 | 60 | 70] (keys > 40).

![7(b) figure](images/bsc-5-sem-computer-science-algorithms-and-advanced-data-structures-1057-2025/q7-b-1.jpg)

*Unit 3 · B-trees: order, search, insertion, deletion, height (Drozdek 7.1.1) · numerical*

---

Built 2026-12-04 with `sem 5/tracker/render_banks.py` from the clghub PYQ dataset (dudelhi.com scans) for 2024 and Ramanujan College library's website for 2025, checked against the scans.

# AADS Class Test Sprint: 46 questions, Bellman-Ford (KT 6.8) + Network Flows (KT 7.1)

The question list for the interactive app (`study-app/index.html`). Full step-by-step solutions: `AADS_Class_Test_Solutions.pdf` (phone) or `AADS_Crux_A4.pdf` (print). Theory: `AADS_Study_Guide.md`.

**Rules:** about 5 minutes per question (MCQs about 1 minute). ⭐ = from a real DU paper (2025 AADS, or older DAA). **MUST** = do these first if you're short on time: 2, 4, 5, 6, 7, 11, 12, 17, 20, 21, 23, 24, 28, 29, 31.

---

## Block 1: Bellman-Ford: Concepts (KT 6.8) · ⏱ 45 min

1. **The shortest-path problem with negative costs**. State the shortest-path problem that KT §6.8 solves. Why would edge costs ever be negative? Define a negative cycle.
2. ⭐ **MUST** **Why Dijkstra fails with negative edges** *(DAA 2017, 2024)*. Does Dijkstra's algorithm give shortest paths when edge weights can be negative? If not, give an example.
3. **Why not just add a constant to every edge?** To remove negative costs, someone adds a large constant M to every edge cost and then runs Dijkstra. Why doesn't this work? Give an example.
4. ⭐ **MUST** **Shortest paths with a negative cycle** *(2025 Q2(b))*. Can we find the shortest path in a graph if it contains a negative cycle? Support your answer with proper arguments. (3 marks, 2025)
5. **MUST** **Prove (6.22): ≤ n − 1 edges suffice**. Prove: if G has no negative cycles, there is a shortest s–t path that is simple, and so has at most n − 1 edges. Why does this matter for the algorithm?
6. **MUST** **Define OPT(i, v) and derive the recurrence**. Define the subproblem OPT(i, v) used in KT §6.8 and derive the recurrence (6.23). State the base case and the final answer.
7. **MUST** **The algorithm and its running time**. Write KT's Shortest-Path (Bellman-Ford) pseudocode. Show it runs in O(n³), and then explain how to get O(mn).
8. **Saving memory: the single-array version**. How can Bellman-Ford use only O(n) memory? State (6.26). When can the algorithm stop early?
9. **Recovering paths: the pointer graph**. How do we find the actual shortest path, not just its cost? What is the pointer graph, and what do (6.27) and (6.28) say?
10. **Bellman-Ford vs Dijkstra; why is it DP?** Compare Bellman-Ford with Dijkstra. Why is Bellman-Ford called a dynamic programming algorithm?

---

## Block 2: Bellman-Ford: Numericals (KT 6.8) · ⏱ 50 min

11. ⭐ **MUST** **2025 paper: shortest path A → D** *(2025 Q2(b))*. Edges: A→B (3), A→C (−2), B→D (2), C→B (−1), D→A (1). Use the Bellman-Ford algorithm to find the shortest path from vertex A to D. (5 marks)
12. **MUST** **KT Figure 6.23: fill the OPT table**. For the graph below (t is the destination), fill the table M[i, v] = OPT(i, v) for i = 0..5 and find the shortest paths to t from a, b and d. Edges: a→b −4, a→t −3, b→d −1, b→e −2, c→b 8, c→t 3, d→a 6, d→t 4, e→c −3, e→t 2.
13. **Source version on a 5-node graph (CLRS)** Run Bellman-Ford from source s. Give d[v] and the shortest-path tree. Edges: s→t 6, s→y 7, t→x 5, t→y 8, t→z −4, x→t −2, y→x −3, y→z 9, z→x 7, z→s 2.
14. **Detect a negative cycle**. Edges: s→a 3, a→b 2, b→c −4, c→a 1, c→t 2. Run Bellman-Ford from s (relaxing edges in this order) for n − 1 passes, then one more. What do you conclude?
15. ⭐ **Practice on a DAA past-paper graph (+ squaring)** *(DAA 2021 Q2, 2018 Q6(a))*. Edges (minutes): A→B 8, A→X 3, X→B 2, B→C 2, X→C 9, X→Y 4, C→Y 3, C→Z 6, Y→Z 7. Use Bellman-Ford from A. Then square every edge weight: do the routes stay the same? Is that always true?
16. **Does the order of edges matter?** On the 2025 graph (A→B 3, A→C −2, B→D 2, C→B −1, D→A 1), compare the values after iteration 1 using (a) the table method and (b) in-place relaxation in the order A→B, A→C, B→D, C→B, D→A. Do the final answers differ?

---

## Block 3: Network Flow: Concepts (KT 7.1) · ⏱ 45 min

17. **MUST** **Flow network, flow, value**. Define a flow network, an s–t flow and its value. State KT's simplifying assumptions and the Maximum-Flow Problem.
18. **Is this a valid flow?** Network: s→u 20, s→v 10, u→v 30, u→t 10, v→t 20. Check whether each of these is a valid flow and give its value: (a) f = (s→u 20, s→v 10, u→v 10, u→t 10, v→t 20); (b) the same but with u→v = 15.
19. **Why the greedy approach fails**. Using the same network (s→u 20, s→v 10, u→v 30, u→t 10, v→t 20), show that "repeatedly push flow along any s–t path with spare capacity" can get stuck below the maximum. What's the fix?
20. **MUST** **Build the residual graph**. Define the residual graph G_f. Draw G_f for the network above after pushing 20 units along s→u→v→t, and find an augmenting path in it.
21. ⭐ **MUST** **2025: bottleneck > 0, v(f′) > v(f), capacity holds** *(2025 Q1(d))*. Given a residual graph G_f with flow f, and an augmenting path P with bottleneck(P, f) = the minimum residual capacity on P. (a) Argue that bottleneck(P, f) is always greater than zero. (b) Given v(f′) = v(f) + bottleneck(P, f), prove that v(f′) > v(f) and that the capacity condition holds for f′. (2 + 3)
22. **augment() and conservation: (7.1)** Write the augment(f, P) procedure. Prove that the result f′ satisfies the conservation condition.
23. **MUST** **Ford-Fulkerson and why it terminates**. Write the Ford-Fulkerson algorithm. Prove that with integer capacities it terminates in at most C iterations, where C = Σ_{e out of s} c_e.
24. **MUST** **Running time O(mC) and the bad example**. Show that Ford-Fulkerson runs in O(mC). Why is this called pseudo-polynomial? Give a network where a bad choice of paths makes it slow.
25. ⭐ **How does FF guarantee a maximum? (cuts)** *(2025 Q6(b) part)*. "How does the Ford-Fulkerson algorithm ensure that the flow is maximized?" Answer using an s–t cut.
26. **Physical meaning of backward edges**. Explain in words what pushing flow along a backward edge means in the original network, using the KT example (s→v→u→t after the first 20 units).

---

## Block 4: Ford-Fulkerson: Numericals (KT 7.1) · ⏱ 50 min

27. **KT example: full Ford-Fulkerson run**. Run Ford-Fulkerson on s→u 20, s→v 10, u→v 30, u→t 10, v→t 20, taking s→u→v→t as the first augmenting path. Show G_f at each step.
28. ⭐ **MUST** **2025 paper: max flow S → T** *(2025 Q6(b))*. Edges: S→A 10, S→C 10, A→B 4, A→C 2, A→D 8, B→T 10, C→D 9, D→B 6, D→T 10. Apply the Ford-Fulkerson algorithm to find the maximum flow from S to T. (8 marks)
29. **MUST** **6-node network with a backward edge (CLRS)** Edges: s→1 16, s→2 13, 2→1 4, 1→3 12, 3→2 9, 2→4 14, 4→3 7, 3→t 20, 4→t 4. Run Ford-Fulkerson using these augmenting paths in order: s→1→3→2→4→t, s→2→4→3→t, s→1→3→t, then find one more path.
30. **Count iterations: bad vs good path choices**. Network: s→u 100, s→v 100, u→v 1, u→t 100, v→t 100. (a) How many FF iterations if the paths alternate s→u→v→t, s→v→u→t, …? (b) With the best choice? (c) What's C, and what bound does (7.4) give?
31. **MUST** **Find the min cut from the final residual graph**. For the 2025 network (Q28), use the final residual graph to find a minimum cut. Verify that its capacity equals the max flow. Why can't any flow do better?

---

## Block 5: Quick-fire MCQs (Both) · ⏱ 20 min

32. **MCQ: Bellman-Ford complexity**. The efficient implementation of Bellman-Ford (KT 6.8) runs in: (a) O(n²) (b) O(m log n) (c) O(mn) (d) O(n³)
33. **MCQ: number of iterations**. For a graph with n vertices and no negative cycles, Bellman-Ford needs at most how many iterations to guarantee correct distances? (a) n (b) n − 1 (c) m (d) log n
34. **MCQ: OPT(i, v)** In KT's DP, OPT(i, v) is the minimum cost of a v–t path using: (a) exactly i edges (b) at most i edges (c) at least i edges (d) i vertices
35. **MCQ: paradigm**. Bellman-Ford is an example of: (a) greedy (b) divide and conquer (c) dynamic programming (d) backtracking
36. **MCQ: the n-th iteration**. If some distance still decreases in the n-th iteration of Bellman-Ford, then: (a) the graph is disconnected (b) there is a negative cycle (c) all edges are negative (d) the algorithm needs n + 1 rounds
37. **MCQ: pointer graph cycle**. If the pointer graph (first[v] edges) contains a cycle, that cycle: (a) has zero cost (b) has positive cost (c) must have negative cost (d) is impossible
38. **MCQ: space of single-array BF**. The extra space of the single-array Bellman-Ford is: (a) O(1) (b) O(n) (c) O(n²) (d) O(mn)
39. **MCQ: which is NOT a flow condition**. Which is NOT required for an s–t flow f? (a) 0 ≤ f(e) ≤ c_e (b) f^in(v) = f^out(v) for internal v (c) f^in(s) = f^out(s) (d) f(e) ≥ 0
40. **MCQ: value of a flow**. The value v(f) of a flow is defined as: (a) Σ of all f(e) (b) f^out(s) (c) max f(e) (d) Σ c_e out of s
41. **MCQ: residual capacities**. An edge (u, v) has c = 10 and f = 7. In G_f, the forward edge (u, v) and the backward edge (v, u) have residual capacities: (a) 7 and 3 (b) 3 and 7 (c) 10 and 7 (d) 3 and 10
42. **MCQ: size of residual graph**. The residual graph G_f has at most: (a) m edges (b) 2m edges (c) n² edges (d) m + n edges
43. **MCQ: bottleneck**. An augmenting path has residual capacities 5, 3, 8, 6. Its bottleneck is: (a) 22 (b) 8 (c) 3 (d) 5.5
44. **MCQ: FF running time**. With integer capacities and C = Σ capacities out of s, Ford-Fulkerson runs in: (a) O(m + n) (b) O(mC) (c) O(m²n) (d) O(C log m)
45. **MCQ: augmenting a backward edge**. When augmenting along a path that uses a backward edge corresponding to the original edge e, the flow f(e): (a) increases by the bottleneck (b) decreases by the bottleneck (c) becomes 0 (d) becomes c_e
46. **MCQ: when FF stops**. Ford-Fulkerson terminates when: (a) every edge is saturated (b) there's no s–t path in G (c) there's no s–t path in the residual graph G_f (d) after n − 1 iterations


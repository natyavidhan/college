# AADS (DSC-13) reference books

The syllabus lists four books (see `../DU_Official_Syllabus_DSC13_AADS.pdf` and `../guidelines.pdf`):

| # | Book | Used for (per guidelines) | Free legal copy? |
|---|---|---|---|
| [1] | Goodrich, Tamassia & Mount, *Data Structures and Algorithms Analysis in C++*, 2nd ed., Wiley 2011 | Unit 1 (6.1–6.3), Unit 3 (12.3.1, 12.3.3, 12.5), skip lists (9.4, 9.4.1) | No. The guidelines note that colleges can get an e-copy from the publisher for the library, so ask Keshav's library |
| [2] | Cormen, Leiserson, Rivest & Stein, *Introduction to Algorithms*, 4th ed., 2022 | Randomized quicksort/select (7.3, 9.2) | No (MIT Press) |
| [3] | **Kleinberg & Tardos, *Algorithm Design*, 1st ed., Pearson 2013** | **Bellman-Ford (6.8), Union-Find/Kruskal (4.6), Ford-Fulkerson (7.1): your class test** | No. But the authors' **official lecture slides** are free and are in `KT_official_slides/` |
| [4] | Drozdek, *Data Structures and Algorithms in C++*, 4th ed., Cengage 2012 | Hashing (10.1–10.3), B-trees and 2-4 trees (7.1.1, 7.1.8) | No |

## What's in `KT_official_slides/` (free, from Kevin Wayne's official KT slides page at Princeton)
- `06DynamicProgrammingII.pdf`: **Section 6.8 Bellman-Ford** (slides ~36–50: OPT(i, v), the recurrence, the O(mn) version, negative cycles)
- `07NetworkFlowI.pdf`: **Section 7.1 Max-flow, residual graph, Ford-Fulkerson** (+ 7.2 cuts)
- `07NetworkFlowII.pdf`: flow applications (beyond the test)
- `04GreedyAlgorithmsII.pdf`: union-find + Kruskal (KT 4.6, the rest of Unit 5)

Source: https://www.cs.princeton.edu/~wayne/kleinberg-tardos/

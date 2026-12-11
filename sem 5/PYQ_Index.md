# Semester V · PYQ Index

B.Sc. (Hons.) Computer Science, University of Delhi · built 2026-12-01 · AADS re-done 2026-12-03 for the new guidelines · AADS 2025 paper added 2026-12-04

Every previous-year question for your Semester V papers. Each one is checked against the scanned paper and tagged with its year, paper, UPC, Sr. No., question number, section, marks, question type, syllabus unit and topic. Repeats across years are grouped. Theory of Computation (DSC-14) is left out, as you asked.

| Paper | By topic | Paper by paper | Papers used | Question parts | Years |
|---|---|---|---|---|---|
| Algorithms and Advanced Data Structures (DSC-13, UPC 2342013501) | [AADS bank](AADS/PYQs/AADS_PYQ_Question_Bank.md) | [AADS transcribed](AADS/PYQs/AADS_PYQs_Transcribed.md) | 2 (both in full) | 38 | 2024-2025 |
| Software Engineering (DSC-15, UPC 2342013503) | [SE bank](software/PYQs/SE_PYQ_Question_Bank.md) | [SE transcribed](software/PYQs/SE_PYQs_Transcribed.md) | 15 (all in full) | 344 | 2012-2025 |
| Machine Learning (UGCF syllabus) | [ML bank](ML/PYQs/ML_PYQ_Question_Bank.md) | [ML transcribed](ML/PYQs/ML_PYQs_Transcribed.md) | 6 (all in full) | 116 | 2019-2025 |
| Data Privacy (DSE, UPC 2343010010) | [DP bank](DSE/PYQs/Data_Privacy_PYQ_Question_Bank.md) | [DP transcribed](DSE/PYQs/Data_Privacy_PYQs_Transcribed.md) | 2 (all in full) | 44 | 2025 |

Every paper's PDF is next to its bank, so each question links back to its original page.

**AADS solutions:** [AADS_PYQ_Solutions.md](AADS/PYQs/AADS_PYQ_Solutions.md) solves all 38 AADS parts as short glance notes: the trick, the working, and the order to write it. A one-line answer key is at the top. Every numerical was re-solved in Python.

**SE 2025 solutions:** [SE_2025_Solutions.md](software/PYQs/SE_2025_Solutions.md) answers every part of the 2025 Sem V paper (Sr. 1114) as short bullets, with an answer key for the 3 numericals.

**Progress tracker:** run `python3 app.py` in [tracker](tracker/README.md) and open http://127.0.0.1:8040, or run `python3 app.py --lan` to open it on your phone. It has one page per subject, where you tick questions, flag the ones to revise and sort topics by marks, frequency or what's left.

## Exam pattern on the current syllabus (2025 papers)

All four are 3 hours, 90 marks: Section A is compulsory (30 marks), and you attempt any 4 questions of Section B (15 marks each).

| Paper | Section A (compulsory, 30) | Section B (any 4, 60) |
|---|---|---|
| AADS (Sr. 5707) | Q1: 7 parts (3, 3, 4, 5, 5, 5, 5) | 4 of 6, each 7 + 8 |
| SE (Sr. 1114) | Q1: 10 parts × 3 | 4 of 6, each two parts of 7.5 |
| ML (Sr. 2336, B.A. (Prog.)) | Q1: 6 parts × 5 | 4 of 6, each 5 + 10 or 5 + 5 + 5 |
| Data Privacy (Sr. 1196, 2427) | Q1: 10 parts × 3 | 4 of 5, each 7 + 8 |

## Most-asked topics

Counts are papers that asked the topic at least once.

**Software Engineering** (15 papers)
- 15/15: DFDs and data dictionary · basis path testing (flow graph, cyclomatic complexity, independent paths) · risk management (risk table, RMMM) · cohesion and coupling
- 13/15: software metrics (LOC, DRE, quality metrics) · black-box testing (equivalence partitioning, BVA) · testing levels (unit, integration, alpha/beta, system) · scheduling (timeline / Gantt charts)
- The most repeated single question: "Differentiate between alpha and beta testing", asked 8 times (2012-2025).

**Machine Learning** (6 papers)
- 6/6: Naive Bayes numericals · neural networks and back-propagation · classification metrics (confusion matrix) · logistic regression · linear regression / least squares · over-fitting and regularization
- 5/6: ML basics (supervised vs unsupervised, reinforcement learning, applications) · 4/6: decision trees, PCA, SVM, k-means, gradient descent, perceptron

**Data Privacy** (2 papers)
- Both papers: CIA triad + authenticity / accountability (the 7-mark CIA question is word for word the same in both) · hashing and digital signatures · anonymization · GDPR / DPDP · active vs passive attacks · harms of data reuse · stakeholders · surveillance
- Asked in one paper only: privacy vs anonymity / right to privacy, cryptography basics, bias and discrimination

**AADS** (2 papers: Nov-Dec 2025, Sr. 5707, and Dec 2024, Sr. 1057), by the units of the [new guidelines](AADS/Guidelines_Algo_AdvancedDS.pdf)
- The 2025 paper is the first set on the new guidelines: all 19 parts are on the syllabus. The 2024 paper was set on the old 7-unit syllabus.
- Asked in both papers:
  - U2: KMP (2025 Q3(b), 2024 Q2(a)), tries (Q4(a) both years), search engines (2025 Q1(a), 2024 Q1(g)), Ford-Fulkerson (2025 Q1(f), Q6(b); 2024 Q1(d), Q6(b))
  - U3: B-trees (2025 Q4(b), Q7(b); 2024 Q3(b), Q7(b)), 2-4 / vh-tree height (2025 Q1(b), 2024 Q1(f)), Bellman-Ford (Q2(b) both years), union-find (2025 Q5(b), 2024 Q4(b)), Kruskal (2025 Q1(g), 2024 Q1(b))
  - U4: randomized quicksort (2025 Q1(e), 2024 Q1(c)), randomized select (2025 Q5(a), 2024 Q6(a)), skip lists (2025 Q7(a), 2024 Q5(b))
- New in 2025, from the topics the new guidelines added:
  - U1: amortized analysis by the accounting method (binary counter Q1(c), two-stack queue Q6(a)), reductions (Independent Set ≤p Vertex Cover, Q2(a)), NP (Subset-Sum, Q1(d))
  - U2: suffix tries (Q3(a))
- 2024 only: amortized cost of an extendable array Q7(a) (related). No longer in the syllabus: list vs vector Q1(a), Sequence ADT Q5(a), hashing Q1(e), Q3(a).
- Never asked as a part of its own: brute-force string matching. It comes up inside 2024 Q2(a) and 2025 Q3(b).

## Where this came from

- **Papers:** the clghub dataset on DSMaster (`~/.t3/projects/clghub/pyq`), built in the thread "DU PYQ Scraper and Metadata Database". It holds every DU paper on dudelhi.com, OCR'd with PaddleOCR-VL. Every PDF already in these folders was byte-identical to clghub's copy. 12 new ones were added: 8 older algorithms papers (now in `sem 4/DAA/PYQs` with the other DAA papers), the 2025 B.A. ML paper in `ML/PYQs`, and 3 SE papers in `software/PYQs`.
- **Checking:** the OCR text was used only as a typing aid. Every question and mark was re-read from the page images, because the OCR had dropped most right-margin marks and mangled code, tables and figures. Graphs and flow graphs are written out as edge lists so they can be answered without the picture; where the scan had a clean crop, it is shown too.
- **AADS 2025 (Sr. 5707):** not in clghub. It was found on Ramanujan College library's website (its 2025-2026 papers) on 2026-12-04 and checked against the scan. The same site's copy of Sr. 1057 is dated 12 Dec 2024, and a library copy of it is stamped 13/12/2024, so Sr. 1057, which clghub files as 2025, is the Dec 2024 paper.
- **Already-transcribed papers** (ML 2019-2024 and AADS Sr. 1057) were reused from the existing `*_PYQs_Transcribed.md` files and re-checked against the scans.

**Left out on purpose**
- Theory of Computation (DSC-14): skipped, as you asked.
- Old-scheme Semester V papers that are not in your syllabus: Internet Technologies and Microprocessors (2011-2025).
- BMS / BBA "Machine Learning and Applications" (2024): a different course and syllabus.
- Design and Analysis of Algorithms (DAA) papers: a different course, so none of their questions are in the AADS bank or tracker. Their PDFs are in `sem 4/DAA/PYQs`. Both AADS papers are kept whole; the 2024 paper's list and hashing questions are marked as no longer in the syllabus.

**Known gaps in the scans** (each is also noted on its question)
- ML 2022: the scan's right edge cuts off the marks of 1(iii)-(vii) (each most likely 5) and a few numbers in 1(iii).
- SE 2019 (Sr. 2209): the paper says "attempt any five" in Section B, though four is what adds up to 75.
- Papers without per-part marks: the 2021 online open-book papers (equal marks, 18.75 per question) and a few "short notes / differentiate" groups that print one mark for the whole group.
- Most older papers print no year. Their year is the one the source site filed them under; SE Sr. 793 was filed as "20177" and is taken as 2017.
- Data Privacy 2427 Q1(b) is printed without its first word.
- AADS: only two papers could be found online (Dec 2024 and Nov-Dec 2025). DU's own question bank site (qb.exam.du.ac.in) could not be reached on 2026-12-04.

# Semester V · PYQ Index

B.Sc. (Hons.) Computer Science, University of Delhi · built 2026-12-01

Every previous-year question for your Semester V papers. Each one is checked against the scanned paper and tagged with its year, paper, UPC, Sr. No., question number, section, marks, question type, syllabus unit and topic. Repeats across years are grouped. Theory of Computation (DSC-14) is left out, as you asked.

| Paper | By topic | Paper by paper | Papers used | Question parts | Years |
|---|---|---|---|---|---|
| Algorithms and Advanced Data Structures (DSC-13, UPC 2342013501) | [AADS bank](AADS/PYQs/AADS_PYQ_Question_Bank.md) | [AADS transcribed](AADS/PYQs/AADS_PYQs_Transcribed.md) | 1 AADS paper in full + AADS-relevant parts of 16 older DAA / Algorithms papers | 110 | 2011-2025 |
| Software Engineering (DSC-15, UPC 2342013503) | [SE bank](software/PYQs/SE_PYQ_Question_Bank.md) | [SE transcribed](software/PYQs/SE_PYQs_Transcribed.md) | 15 (all in full) | 344 | 2012-2025 |
| Machine Learning (UGCF syllabus) | [ML bank](ML/PYQs/ML_PYQ_Question_Bank.md) | [ML transcribed](ML/PYQs/ML_PYQs_Transcribed.md) | 6 (all in full) | 116 | 2019-2025 |
| Data Privacy (DSE, UPC 2343010010) | [DP bank](DSE/PYQs/Data_Privacy_PYQ_Question_Bank.md) | [DP transcribed](DSE/PYQs/Data_Privacy_PYQs_Transcribed.md) | 2 (all in full) | 44 | 2025 |

Every paper's PDF is next to its bank, so each question links back to its original page.

## Exam pattern on the current syllabus (2025 papers)

All four are 3 hours, 90 marks: Section A is compulsory (30 marks), and you attempt any 4 questions of Section B (15 marks each).

| Paper | Section A (compulsory, 30) | Section B (any 4, 60) |
|---|---|---|
| AADS (Sr. 1057) | Q1: 7 parts (5, 5, 5, 5, 4, 4, 2) | 4 of 6, each 7 + 8 |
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

**AADS** (1 real paper + 16 older ones)
- The 2025 paper tests every unit:
  - U1: list vs vector Q1(a), Sequence ADT Q5(a), extendable array Q7(a)
  - U2: hashing Q1(e), Q3(a)
  - U3: KMP Q2(a), tries Q4(a), inverted index Q1(g)
  - U4: (2,4)-tree path lengths Q1(f), B-tree insert / delete Q3(b), Q7(b)
  - U5: Kruskal Q1(b), Bellman-Ford Q2(b), union-find Q4(b)
  - U6: randomized quicksort Q1(c), skip list Q5(b), randomized select Q6(a)
  - U7: Ford-Fulkerson Q1(d), Q6(b)
- Older papers mostly reinforce Kruskal / MST (14 papers), amortized analysis (13), shortest paths with negative weights (10), quicksort pivots (10), union-find (8) and order statistics (8). The 2015-2017 Semester III and B.Tech papers add KMP and (2,4)/red-black height questions.

## Where this came from

- **Papers:** the clghub dataset on DSMaster (`~/.t3/projects/clghub/pyq`), built in the thread "DU PYQ Scraper and Metadata Database". It holds every DU paper on dudelhi.com, OCR'd with PaddleOCR-VL. All 30 PDFs already in these folders are byte-identical to clghub's copies. 12 new ones were added: 8 older algorithms papers in `AADS/PYQs`, the 2025 B.A. ML paper in `ML/PYQs`, and 3 SE papers in `software/PYQs`.
- **Checking:** the OCR text was used only as a typing aid. Every question and mark was re-read from the page images, because the OCR had dropped most right-margin marks and mangled code, tables and figures. Graphs and flow graphs are written out as edge lists so they can be answered without the picture; where the scan had a clean crop, it is shown too.
- **Already-transcribed papers** (ML 2019-2024, AADS 2025 and its DAA notes) were reused from the existing `*_PYQs_Transcribed.md` files and re-checked against the scans.

**Left out on purpose**
- Theory of Computation (DSC-14): skipped, as you asked.
- Old-scheme Semester V papers that are not in your syllabus: Internet Technologies and Microprocessors (2011-2025).
- BMS / BBA "Machine Learning and Applications" (2024): a different course and syllabus.
- In the old DAA / Algorithms papers: every question outside AADS topics (DP, greedy, sorting bounds, NP and so on).

**Known gaps in the scans** (each is also noted on its question)
- ML 2022: the scan's right edge cuts off the marks of 1(iii)-(vii) (each most likely 5) and a few numbers in 1(iii).
- SE 2019 (Sr. 2209): the paper says "attempt any five" in Section B, though four is what adds up to 75.
- Papers without per-part marks: the 2021 online open-book papers (equal marks, 18.75 per question) and a few "short notes / differentiate" groups that print one mark for the whole group.
- Most older papers print no year. Their year is the one the source site filed them under; SE Sr. 793 was filed as "20177" and is taken as 2017.
- AADS 2011 (Sr. 6591) Q2(b): two edge weights are ambiguous in the scan; both readings are given.
- Data Privacy 2427 Q1(b) is printed without its first word.

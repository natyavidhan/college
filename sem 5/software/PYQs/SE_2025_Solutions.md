# SE 2025 paper · quick answers

**Software Engineering** (DSC-15, B.Sc. (H) CS, Sem V) · Sr. No. **1114**, UPC 2342013503 · 3 hrs, 90 marks · Section A: all 10 × 3 · Section B: any 4 of 6 × 15 (7.5 + 7.5)

**How to read:** 💡 = the one-line idea · bullets = what to write · ✍️ = the order to write it. Numericals were re-checked in Python.

Questions: [SE_PYQs_Transcribed.md](SE_PYQs_Transcribed.md) · by topic: [SE_PYQ_Question_Bank.md](SE_PYQ_Question_Bank.md)

## ⚡ Answer key

- **1(f)** UFP = 120 + 300 + 92 + 80 + 14 = **606** → FP = 606 × 1.25 = **757.5**
- **5(b)** **V(G) = 3** by all three methods · paths: **1-6-7, 1-2-3-5-6-7, 1-2-4-5-6-7**
- **6(b)** BVA: **4n + 1 = 13 test cases**, values 1, 2, 50, 99, 100; any side = 100 → **Not a triangle**

---

## Section A (3 marks each)

### 1(a) SRS characteristics: consistent, verifiable, unambiguous
💡 A good SRS says each thing **once, clearly, and checkably**.
- **Consistent:** no two requirements conflict with each other.
  - e.g. one says "report in table form", another says "report as text"; or the same thing has two names.
- **Verifiable:** every requirement can be **tested or checked** at a reasonable cost.
  - ❌ "system should be fast" → ✅ "response time < 2 s for 95% of queries".
- **Unambiguous:** each requirement has **only one meaning**.
  - Avoid vague words ("usually", "user-friendly"); use a **glossary** for terms.

### 1(b) Advantages of the incremental model
💡 Build the **core first**, then add features in increments. Each increment is a working product.
- **Working software early:** the customer gets the core product in the 1st increment.
- **Early feedback:** each increment is used and evaluated, and that shapes the next one.
- **Lower risk:** high-priority, risky parts are built first; a failure hits only one increment.
- **Easier testing and debugging:** each increment is small.
- **Fewer staff at the start:** add people only for later increments; this helps meet a tight business deadline.
- **Handles changing requirements** better than waterfall.

### 1(c) Conceptual vs technical design
💡 Conceptual = **WHAT** (for the customer) · technical = **HOW** (for the developers).

| Conceptual design | Technical design |
|---|---|
| Tells the **customer what** the system will do | Tells the **developers how** it will be built |
| Written in the customer's language, no technical jargon | Technical: hardware, software, modules, data structures, interfaces |
| Independent of implementation | Tied to implementation |
| e.g. "user can search courses by name" | e.g. "SearchModule queries the Course table through an index" |

### 1(d) Design strategy and its types
💡 Design strategy = the **approach used to break the system into modules** (where you start from).
- **Top-down:** start with the whole system and keep refining it into smaller sub-modules (stepwise refinement). Good when the problem is well understood.
- **Bottom-up:** build the low-level basic modules first, then combine them into bigger ones. Good when reusing existing modules.
- **Hybrid:** mix of both. Top-down for the overall structure, bottom-up for reusable parts (the most practical).
- (Also: **function-oriented** design = decompose into functions; **object-oriented** design = decompose into objects/classes.)

### 1(e) Requirement process (with diagram)
💡 The 4 steps turn a **problem statement** into a **reviewed SRS**.
```
Problem       ┌─────────────┐   ┌──────────┐   ┌───────────────┐   ┌────────┐
statement ──► │ Elicitation │──►│ Analysis │──►│ Documentation │──►│ Review │──► SRS
              └─────────────┘   └──────────┘   └───────────────┘   └────────┘
                     ▲                                                  │
                     └───────────── feedback (if problems found) ───────┘
```
- **Elicitation:** gather requirements from users and stakeholders (interviews, FAST, use cases).
- **Analysis:** study them, remove conflicts, and model them (DFD, ER diagram).
- **Documentation:** write them down as the **SRS**.
- **Review:** check that the SRS is correct, complete and consistent.
- (Pressman's tasks: inception → elicitation → elaboration → negotiation → specification → validation → management.)

### 1(f) Function Points ✅
💡 FP = UFP × CAF (multiply each count by its weight, add them up, then adjust).

| Parameter | Count | Weight (avg) | Count × weight |
|---|---|---|---|
| External inputs (I) | 30 | 4 | 120 |
| External outputs (O) | 60 | 5 | 300 |
| External inquiries (E) | 23 | 4 | 92 |
| Internal files (F) | 8 | 10 | 80 |
| External interfaces (N) | 2 | 7 | 14 |
| **UFP (count total)** | | | **606** |

- FP = UFP × CAF = 606 × 1.25 = **757.5**

### 1(g) How SE methods and project management give quality
💡 Quality comes from **building it right** (methods) and **planning it right** (management).
- **(i) SE methods:**
  - You must **understand the problem** (requirements analysis) and produce a design that fits it.
  - Analysis, design, coding and testing methods give well-structured models and code with fewer errors.
- **(ii) Project management techniques:**
  - **Realistic estimates** → deadlines can be met without rushing, and rushing kills quality.
  - **Schedule planning** with task dependencies understood.
  - **Risk planning** → problems are dealt with before they hurt quality.

### 1(h) Levels of software testing
💡 Test small → big: **unit → integration → system → acceptance**.
- **Unit testing:** test each module on its own (white-box, using stubs and drivers).
- **Integration testing:** combine modules and test their interfaces (top-down, bottom-up, regression, smoke).
- **System testing:** test the whole system, including non-functional needs (recovery, security, stress, performance).
- **Acceptance / validation testing:** the customer checks that it meets the requirements. **Alpha** = at the developer's site; **beta** = at the customer's site.

### 1(i) Coupling and its types
💡 Coupling = **how strongly modules depend on each other**. We want **LOW** coupling.
- Types, from **best (loosest) to worst (tightest)**:
  1. **Data coupling:** pass only the simple data needed (parameters).
  2. **Stamp coupling:** pass a whole data structure or record when only a part is used.
  3. **Control coupling:** pass a flag that controls the other module's logic.
  4. **External coupling:** share an external device, protocol or file format.
  5. **Common coupling:** share global data.
  6. **Content coupling:** one module directly uses or changes another's internals (worst).

### 1(j) Umbrella activities
💡 Umbrella activities **run across the whole project** (over all 5 framework activities) to manage progress, quality, change and risk.
- List: project tracking and control, risk management, SQA, technical reviews, measurement, software configuration management (SCM), reusability management, work product preparation.
- **Risk management:** find the risks that may affect the outcome or quality, and plan for them.
- **Software configuration management (SCM):** manage the effects of **change** throughout the process (versions, change control).

---

## Section B (7.5 + 7.5)

### 2(a) Process flows (with diagrams)
💡 Process flow = **the order** in which the 5 framework activities run (C = communication, P = planning, M = modelling, Cn = construction, D = deployment).
- **Linear:** each activity runs once, in sequence (waterfall).
  ```
  C → P → M → Cn → D
  ```
- **Iterative:** one or more activities repeat before moving on.
  ```
  C → P → M → Cn → D
      ↑___↩   ↑___↩        (loops back and repeats)
  ```
- **Evolutionary:** the whole cycle repeats; each round gives a more complete version (spiral).
  ```
  (C → P → M → Cn → D) → increment 1 → (C → P → M → Cn → D) → increment 2 → …
  ```
- **Parallel:** some activities run at the same time.
  ```
  C → P → M ───────► D
           └─ Cn ──┘   (modelling for one part runs alongside construction of another)
  ```
- ✍️ Define the process flow → 4 types, each with a 1-line meaning and a small diagram.

### 2(b) Rental Agency: context diagram + level-1 DFD
💡 Context = **1 bubble (whole system) + external entities**. Level 1 = **split the bubble into the main processes + data stores**.

**Context diagram (level 0)**
```
                address, phone, DL no.                        tenant details, requirements, UN,
 ┌───────┐ ─────────────────────────► ╭──────────────────╮ ◄── contract confirmation ───────── ┌────────┐
 │ OWNER │                            │ 0  RENTAL AGENCY │                                    │ TENANT │
 └───────┘ ◄───────────────────────── │      SYSTEM      │ ── UN, property details, invoice ─►└────────┘
                UN, invoice           ╰──────────────────╯
```

**Level-1 DFD**
```
OWNER ─ owner details ─► (1.0 Register Owner) ── assign UN ──► OWNER
                               │ write
                               ▼
                      ═══ D1 Owner/Property DB ═══
                                        │ available properties
TENANT ─ tenant details ─► (2.0 Register Tenant) ─ UN ─► TENANT
                               │ write
                               ▼
                      ═══ D2 Tenant DB ═══
                               │ tenant requirements
                               ▼
TENANT ─ UN ───────────► (3.0 Match Requirements) ◄── D1
                               │ selected property details
                               ▼
                             TENANT

TENANT ─ contract confirmation ─► (4.0 Confirm Contract & Generate Invoice) ── invoice ─► OWNER, TENANT
                                          │ write
                                          ▼
                                 ═══ D3 Contract DB ═══
```
- Symbols: ○ process, □ external entity, ═ data store, → data flow (label every arrow).
- **Balancing:** level-1 inputs and outputs must match the context diagram.
- ✍️ Context diagram → level-1 DFD → a line naming the data stores.

### 3(a) Coupling and 5 types
💡 Coupling = **degree of interdependence between modules**. **Low coupling + high cohesion** = good design (functional independence). Changes then don't ripple, and modules are easy to test and reuse.
- **Data coupling (best):** modules share only the simple parameters they need.
  - `calcInterest(principal, rate)`
- **Stamp coupling:** a whole record or structure is passed, but only part of it is used.
  - Pass the whole `Student` record to print only the name.
- **Control coupling:** a control flag is passed that decides what the other module does.
  - `print(data, flag)` → if flag = 1 print summary, else print detail.
- **Common coupling:** modules share **global data**.
  - An error in one module spreads to the others and is hard to trace.
- **Content coupling (worst):** one module changes another's internal data or jumps into its code.
- (Also external coupling: sharing an external device or file format.)
- ✍️ Definition → want low → 5 types, each with a 1-line example → best-to-worst order line.

### 3(b) Structure chart: purpose + login example
💡 A structure chart shows the **module hierarchy**: who calls whom, and what data or flags pass between them.
- **Purpose:**
  - Shows the program's **modules and the calling relationships** between them, top-down.
  - Shows the **data couples** (○→) and **control flags** (●→) passed between modules.
  - Comes from the DFD (transform mapping) and is used as the blueprint for coding.
```
                          ┌────────────────┐
                          │  Login System  │  (main)
                          └───────┬────────┘
                ↻ loop: repeat until password is correct
        ┌─────────────────────────┼──────────────────────────┐
        │ ○ UserID, Password ↑    │ ○ UserID, Password ↓      │ ● valid flag ↓
        │                         │ ● valid flag ↑            │
 ┌──────┴───────┐        ┌────────┴────────┐        ┌─────────┴─────────┐
 │ Get UserID & │        │ Validate User   │        │ Display Message ◇ │
 │   Password   │        │ (search, match) │        └─────────┬─────────┘
 └──────────────┘        └────────┬────────┘           ┌──────┴───────┐
                                  │             ┌──────┴──────┐ ┌─────┴─────┐
                         ┌────────┴────────┐    │ Show "Login │ │Show"Access│
                         │ Search User File│    │ Authorised" │ │  Denied"  │
                         └─────────────────┘    └─────────────┘ └───────────┘
```
- ↻ loop arrow = re-enter the password; ◇ diamond = decision (which message to show).
- Input (afferent) branch → transform (validate) → output (efferent) branch.
- ✍️ Purpose (3 points) → chart → legend (○ data, ● flag, ↻ loop, ◇ decision).

### 4(a) Timeline chart: online course registration + tracking
💡 Timeline (Gantt) chart = **tasks on the left, time across the top, bars for duration, ◆ for milestones**.
```
Task                         W1  W2  W3  W4  W5  W6  W7  W8  W9  W10 W11 W12
1. Requirements & SRS        ███ ███ ◆
2. System design (DFD/ER)            ███ ███ ◆
3. Database design                       ███ ███
4. UI design                                 ███ ███
5. Coding (login, course
   catalogue, registration,
   fee payment)                                  ███ ███ ███ ███ ◆
6. Testing (unit/integration/
   system)                                               ███ ███ ███ ◆
7. Deployment & training                                             ███ ███ ◆
```
- ◆ milestone = an end-of-phase deliverable (SRS approved, design done, code complete, release).
- Some tasks **overlap** (e.g. DB design and UI design) and run in parallel.
- **Ways to track the schedule** (any 3):
  1. **Periodic status meetings:** each member reports progress and problems.
  2. **Milestone check:** were the milestones finished by their scheduled dates?
  3. **Compare actual vs planned start dates** for each task on the timeline chart.
  4. **Earned value analysis:** a quantitative measure of progress (BCWP vs BCWS).
  5. Reviews of work products, and informal meetings with the team.

### 4(b) Differences
| | | |
|---|---|---|
| **(i) Stub vs driver** | **Stub:** a dummy *called* module that replaces a lower module not yet built (used in **top-down** integration). | **Driver:** a dummy *calling* "main" program that passes test data to the module under test (used in **bottom-up**). |
| **(ii) Verification vs validation** | **Verification:** "Are we building the product **right**?" Checks each phase against its spec: reviews, inspections, static checks. | **Validation:** "Are we building the **right** product?" Checks the final software against the customer's needs: testing, acceptance. |
| **(iii) Error vs defect** | **Error:** a problem found **before release**, by the developers (also: the human mistake). | **Defect:** a problem found **after release**, by end users (the fault shows up in use). |
| **(iv) White-box vs black-box** | **White-box (glass-box):** tests the **internal logic and code**. Basis path, loop, condition testing; the tester needs the code. | **Black-box:** tests the **functions from the outside**, inputs → outputs. Equivalence partitioning, BVA; no code knowledge needed. |

### 5(a) Risk table
💡 A risk table **lists risks, rates how likely and how bad each is, sorts them, and draws a cut-off line**. We manage the risks above the line.

| Risk | Category | Probability | Impact | RMMM |
|---|---|---|---|---|
| Customer will change requirements | PS | 80% | 2 | ref → |
| High staff turnover | ST | 70% | 2 | ref → |
| Size estimate may be too low | PS | 60% | 2 | ref → |
| Delivery deadline will be tightened | BU | 50% | 2 | ref → |
| Technology will not meet expectations | TE | 30% | 1 | ref → |
| ─── cut-off line ─── | | | | |
| Staff inexperienced with tools | DE | 20% | 3 | |

- **Risk:** what may go wrong.
- **Category:** PS = product size, BU = business impact, CU = customer, PR = process, TE = technology, DE = development environment, ST = staff size and experience.
- **Probability:** the estimated chance it happens.
- **Impact:** 1 = catastrophic, 2 = critical, 3 = marginal, 4 = negligible.
- **Sort** by probability, then impact. Above the **cut-off line** = manage these; below = ignore for now.
- **RMMM:** a pointer to that risk's mitigation, monitoring and management plan.
- ✍️ Assumptions (project = e.g. online registration) → table → explain each column → the cut-off line.

### 5(b) Cyclomatic complexity ✅
💡 V(G) = the number of **independent paths** = the minimum number of test cases for basis path testing.
- Edges E = 8 (1→2, 2→3, 2→4, 3→5, 4→5, 5→6, 6→7, 1→6); nodes N = 7.
- **Method 1:** V(G) = E − N + 2 = 8 − 7 + 2 = **3**
- **Method 2:** V(G) = P + 1 = 2 + 1 = **3** (predicate nodes 1 and 2: each has 2 outgoing edges)
- **Method 3:** V(G) = number of regions = **3** (region 2-3-5-4, region 1-2-…-6 with the edge 1→6, and the outside region)
- **Independent paths (3):**
  1. 1 → 6 → 7
  2. 1 → 2 → 3 → 5 → 6 → 7
  3. 1 → 2 → 4 → 5 → 6 → 7
- ✍️ E and N → 3 formulas → paths → "so 3 test cases are needed".

### 6(a) RMMM for "staff turnover"
💡 **Mitigate** (stop it or soften it) → **Monitor** (watch for warning signs) → **Manage** (contingency when it happens).
- Assume probability **70%**, impact **critical**.
- **Mitigation (avoid it or reduce the damage):**
  - Meet the current staff to find the **causes** of turnover (pay, working conditions, market).
  - Reduce the causes you can control before the project starts.
  - Assume turnover **will** happen: organise teams so that knowledge about each task is **widely spread**.
  - Set **documentation standards** so documents are created on time.
  - Run **peer reviews** of all work, so more than one person knows each part.
  - Name a **backup staff member** for every critical technologist.
- **Monitoring (watch the factors):**
  - The team's general attitude under project pressure.
  - How well the team works together (interpersonal relations).
  - Pay and benefit problems, and jobs available inside and outside the company.
  - Also check that the mitigation steps are actually working.
- **Management / contingency (if it happens):**
  - Backups take over; the new person catches up from the documentation.
  - The person leaving moves into "knowledge transfer mode" before going.
  - Re-adjust the schedule.
- Note: RMMM **adds cost**. Do it only when its benefit is greater than its cost.

### 6(b) Boundary value test cases: triangle ✅
💡 Errors cluster at the **edges**. Take each input at **min, min+, nominal, max−, max** while the other inputs stay nominal → **4n + 1 = 4(3) + 1 = 13 test cases**.
- Range 1 ≤ x, y, z ≤ 100 → min = 1, min+ = 2, nom = 50, max− = 99, max = 100.

| # | x | y | z | Expected output |
|---|---|---|---|---|
| 1 | 50 | 50 | 1 | Isosceles |
| 2 | 50 | 50 | 2 | Isosceles |
| 3 | 50 | 50 | 50 | Equilateral |
| 4 | 50 | 50 | 99 | Isosceles |
| 5 | 50 | 50 | 100 | Not a triangle |
| 6 | 50 | 1 | 50 | Isosceles |
| 7 | 50 | 2 | 50 | Isosceles |
| 8 | 50 | 99 | 50 | Isosceles |
| 9 | 50 | 100 | 50 | Not a triangle |
| 10 | 1 | 50 | 50 | Isosceles |
| 11 | 2 | 50 | 50 | Isosceles |
| 12 | 99 | 50 | 50 | Isosceles |
| 13 | 100 | 50 | 50 | Not a triangle |

- Why 100 gives "Not a triangle": 50 + 50 = 100 is **not > 100**, so the triangle rule (sum of any two sides > the third) fails.
- (Robustness testing would add 0 and 101 → 6n + 1 = 19 cases; not asked here.)

### 7(a) Seven elements of SQA
💡 SQA = the umbrella activity that **makes sure quality is built in** across the whole process.
1. **Standards:** make sure the adopted standards (IEEE, ISO) are followed.
2. **Reviews and audits:** technical reviews find errors early; audits check that reviews are done properly.
3. **Testing:** make sure testing is planned and done well enough to find errors.
4. **Error/defect collection and analysis:** collect error data and analyse it to find the causes and fix the process.
5. **Change management:** make sure changes are controlled (via SCM), since uncontrolled change breeds errors.
6. **Education:** train engineers and managers in good SE practices.
7. **Vendor management:** make sure software bought from outside suppliers is of good quality.
8. (Also: **security management**, **safety**, **risk management**.)

### 7(b) Short notes
**(i) Scrum** (an agile process model)
💡 Work in short **sprints**, take work from a prioritised **backlog**, and meet **daily**.
- **Backlog:** a prioritised list of features and requirements; it can change at any time.
- **Sprint:** a fixed time-box (Pressman says about 30 days; usually 2–4 weeks) to finish the chosen backlog items. No changes are allowed during a sprint.
- **Scrum meeting:** a daily 15-minute meeting with 3 questions:
  1. What did you do since the last meeting?
  2. What obstacles are you facing?
  3. What will you do by the next meeting?
- **Scrum master:** leads the meetings and removes obstacles.
- **Demo:** the increment is shown to the customer at the end of each sprint.
- Good for projects with **changing requirements** and tight deadlines.

**(ii) Use cases**
💡 A use case = **a story of how an actor uses the system to reach a goal**.
- **Actor:** anyone or anything outside the system that interacts with it (user, device, another system).
  - **Primary actor:** uses the system directly to reach a goal.
  - **Secondary actor:** supports the system.
- A use case describes: the goal, the preconditions, the main scenario (steps), exceptions or alternatives, and the postconditions.
- Used in **requirements elicitation**; they show the functional requirements from the user's view.
- **Use case diagram:** a stick-figure actor, ovals for use cases, lines for associations, and a system boundary box.
  ```
  Student ──── (Login)
          ──── (Register for course)
          ──── (Pay fee) ──── Bank
  ```

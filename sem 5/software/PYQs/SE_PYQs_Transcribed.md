# Software Engineering: Previous Year Question Papers (Transcribed)

**B.Sc. (Hons.) Computer Science · Semester V · DSC-15 · UPC 2342013503 · University of Delhi (UGCF 2022)**

Every paper in full, newest first, as printed (English text only; the Hindi in bilingual papers is left out). Each part ends with its marks and a small tag naming its syllabus unit and topic. Figures are described in words and the cropped figure is shown where the scan had one.

Sorted by topic instead: [SE_PYQ_Question_Bank.md](SE_PYQ_Question_Bank.md).

## 2025 · Sr. No. 1114 · Software Engineering (NEP) 🆕

| Field | Value |
|---|---|
| Course | B.Sc. (H) Computer Science |
| Semester | V |
| Scheme | NEP |
| Unique Paper Code | 2342013503 |
| Duration · Max marks | 3 Hours · 90 |
| Exam | Regular written end-semester exam |
| PDF | [bsc-5-sem-computer-science-software-engineering-1114-2025.pdf](bsc-5-sem-computer-science-software-engineering-1114-2025.pdf) |

**Instructions to candidates**

1. (Write your Roll No. on the top immediately on receipt of this question paper.)
2. Section A is compulsory.
3. Attempt any four questions from Section B.
4. Parts of a question should be attempted together.

**Pattern:** Section A: Q1 compulsory, 10 parts x 3 marks = 30; Section B: attempt any 4 of Q2-Q7, each 15 marks (two parts of 7.5) = 60; total 90.

> **Notes on this paper**
> - Current-syllabus paper: UGCF/NEP DSC-15 Software Engineering, B.Sc. (H) Computer Science Semester V (UPC 2342013503). Clean scan; every mark is visible.
> - Marks listed add up to 120 because Section B offers six 15-mark questions of which any four are attempted: 30 + 4 x 15 = 90.

### Section A

**1(a)** Describe the following characteristics of Software Requirement Specification (SRS) document :

(i) Consistent

(ii) Verifiable

(iii) Unambiguous.

**[3 marks]**

*Unit 2 · SRS document: characteristics and structure · explain*

**1(b)** Discuss the advantages of the Incremental process model. **[3 marks]**

*Unit 1 · Incremental model (and RAD) · explain*

**1(c)** What is the difference between conceptual and technical design ? **[3 marks]**

*Unit 3 · Design process and concepts: abstraction, modularity, information hiding, refinement · compare / differentiate*

**1(d)** What do you mean by design strategy ? Discuss the various types of design strategies in brief. **[3 marks]**

*Unit 3 · Design process and concepts: abstraction, modularity, information hiding, refinement · explain*

**1(e)** Illustrate the requirement process with the help of a suitable diagram. **[3 marks]**

*Unit 2 · Requirements engineering: process, elicitation, functional vs non-functional · diagram*

**1(f)** Consider a software project with the following information domain values :

Number of external inputs (I) = 30

Number of external outputs (O) = 60

Number of external inquiries (E) = 23

Number of files (F) = 08

Number of external interfaces (N) = 02

All these values are of average complexity with 4, 5, 4, 10 and 7 respectively. Assume the complexity adjustment value is 1.25. Compute Function Points for the system.

**[3 marks]**

*Unit 4 · Function points: computing FP · numerical*

**1(g)** Discuss how the following activities help in achieving high quality for the soflware :

(i) Software Engineering Methods

(ii) Project Management Techniques.

**[3 marks]**

*Unit 5 · Quality concepts, QC vs QA, SQA, reviews · explain*

**1(h)** Describe the various levels of software testing in brief. **[3 marks]**

*Unit 6 · Unit, integration, regression/smoke, validation (alpha/beta), system testing · explain*

**1(i)** What is coupling ? List different types of coupling. **[3 marks]**

*Unit 3 · Functional independence: cohesion and coupling · definition*

**1(j)** What are umbrella activities ? Describe any two umbrella activities. **[3 marks]**

*Unit 1 · Process framework, framework and umbrella activities · explain*

### Section B

**2(a)** Discuss the various process flows with the help of suitable diagrams. **[7.5 marks]**

*Unit 1 · Process framework, framework and umbrella activities · diagram*

**Q2.** A Rental Agency needs to develop software for the following requirements :

(i) The owner wishing to put his property for rent needs to supply his residence address, telephone number, and the driving license number.

(ii) Each owner who registers for this is assigned a unique number (UN) by the computer.

(iii) After registration, all the above details are stored in the Owner database.

(iv) A similar registration process is undertaken by the potential tenants wishing to rent the property. A tenant can present his UN to the estate agent when he decides to rent the property.

(v) The rental agency matches the potential tenant's requirements with the available properties and sends them the details of selected properties.

(vi) When a contract between an owner and tenant is completed, the tenant confirms that the contracts have been exchanged and an invoice is sent to the owner and tenant.

**2(b)** Create a Context diagram and level-1 DFD for the Rental Agency. **[7.5 marks]**

*Unit 2 · DFDs, flow-oriented modelling, data dictionary · construct / design*

**3(a)** What is coupling ? Discuss any five types of coupling. **[7.5 marks]**

*Unit 3 · Functional independence: cohesion and coupling · explain*

**3(b)** What is the purpose of using a structure chart ? Prepare a structure chart for the following problem :

A system requires a user to login by entering User ID and Password. The system searches for the User ID and the Password for a match. The system allows the user to input the correct password. If the user enters the correct password, the message “Login Authorised” is output. If the password is incorrect, a warning message “Access Denied” is output.

**[7.5 marks]**

*Unit 3 · Structure charts, transform / transaction mapping · construct / design*

**4(a)** Draw a Timeline chart for developing an online course registration system for a University. Give three ways of tracking a project schedule. **[7.5 marks]**

*Unit 4 · Project scheduling: timeline / Gantt charts, PERT/CPM, tracking, earned value · construct / design*

**4(b)** Differentiate between the following :

(i) Stub and driver

(ii) Verification and validation

(iii) Error and defect

(iv) White-box and black-box testing.

**[7.5 marks]**

*Unit 6 · Strategic approach to testing, verification vs validation, testing principles · compare / differentiate*

**5(a)** Draw the risk table with at least three entries and discuss its components in brief. Make the necessary assumptions. **[7.5 marks]**

*Unit 5 · Risk management: types, identification, projection, risk table, RMMM · construct / design*

**5(b)** Find the cyclomatic complexity of the graph given below using three different methods and find all independent paths. **[7.5 marks]**

*Figure (described):* Directed flow graph with 7 nodes numbered 1 to 7; node 1 (top) is the entry and node 7 (bottom) is the exit. Edges (8): 1→2, 2→3, 2→4, 3→5, 4→5, 5→6, 6→7, and 1→6 (a long curved edge down the left side that bypasses nodes 2-5).

![5(b) figure](images/bsc-5-sem-computer-science-software-engineering-1114-2025/q5-b-1.jpg)

*Unit 6 · White-box and basis path testing: flow graph, cyclomatic complexity, independent paths · numerical*

**6(a)** How can Risk Mitigation, Monitoring, and Management (RMMM) be applied to “staff turnover” risk ? Discuss in brief. **[7.5 marks]**

*Unit 5 · Risk management: types, identification, projection, risk table, RMMM · explain*

**6(b)** Consider a simple program to classify a triangle. Its inputs is a triple of positive integers (say $x, y, z$) and the date type for input parameters ensures that these will be integers greater than 0 and less than or equal to 100.

The program output may be one of the following words :

[Scalene; Isosceles; Equilateral; Not a Triangle]

Design the Boundary Value test cases.

**[7.5 marks]**

*Unit 6 · Black-box testing: equivalence partitioning, boundary value analysis · construct / design*

**7(a)** Discuss any seven elements of Software Quality Assurance (SQA). **[7.5 marks]**

*Unit 5 · Quality concepts, QC vs QA, SQA, reviews · explain*

**7(b)** Briefly explain the following :

(i) Scrum

(ii) Use cases.

**[7.5 marks]**

*Unit 1 · Agile, Scrum, XP · short note*

---

## 2025 · Sr. No. 4271 · Set H · Software Engineering 🆕

| Field | Value |
|---|---|
| Course | DSE/GE |
| Semester | IV |
| Scheme | DSE/GE |
| Unique Paper Code | 2343012010 |
| Duration · Max marks | 3 Hours · 90 |
| Exam | Regular written end-semester exam |
| PDF | [ug-4-sem-software-engineering-4271-2025.pdf](ug-4-sem-software-engineering-4271-2025.pdf) |

**Instructions to candidates**

1. Write your Roll No. on the top immediately on receipt of this question paper.
2. The paper has two sections.
3. All questions in ‘Section A’ are compulsory.
4. Attempt any four questions from ‘Section B’.
5. Parts of a question must be answered together.

**Pattern:** Section A: Q1 compulsory, 10 parts x 3 marks = 30; Section B: attempt any 4 of Q2-Q7, each 15 marks (8 + 7) = 60; total 90.

> **Notes on this paper**
> - The front page gives only 'Name of the Course : DSE/GE' (no programme name) and 'Semester : IV'. UPC 2343012010 is a 10-digit UGCF code in the elective (DSE) series, like the Data Privacy DSE (2343010010); this is not the B.Sc. (H) Computer Science core paper DSC-15 (UPC 2342013503).
> - English-only paper (not bilingual), printed in large type, hence 8 pages.
> - Marks listed add up to 120 because Section B offers six 15-mark questions of which any four are attempted: 30 + 4 x 15 = 90.

### Section A

**1(i)** Describe the crucial process steps of requirements engineering in brief. **[3 marks]**

*Unit 2 · Requirements engineering: process, elicitation, functional vs non-functional · explain*

**1(ii)** What is the difference between Conceptual Design and Technical Design? **[3 marks]**

*Unit 3 · Design process and concepts: abstraction, modularity, information hiding, refinement · compare / differentiate*

**1(iii)** Describe any three software characteristics. **[3 marks]**

*Unit 1 · Software engineering, layered approach, software characteristics and myths (related) · explain*

**1(iv)** What is the difference between verification and validation? **[3 marks]**

*Unit 6 · Strategic approach to testing, verification vs validation, testing principles · compare / differentiate*

**1(v)** Describe any three notations used in a Structure Chart. **[3 marks]**

*Unit 3 · Structure charts, transform / transaction mapping · explain*

**1(vi)** What is Risk? Discuss any two typical software risks. **[3 marks]**

*Unit 5 · Risk management: types, identification, projection, risk table, RMMM · explain*

**1(vii)** Discuss any three types of Module Cohesion. **[3 marks]**

*Unit 3 · Functional independence: cohesion and coupling · explain*

**1(viii)** Illustrate various phases of the Rapid Application Development (RAD) Model using a diagram. **[3 marks]**

*Unit 1 · Incremental model (and RAD) (related) · diagram*

**1(ix)** Discuss the disadvantages of counting Lines of Code(LOC) for size estimation. **[3 marks]**

*Unit 4 · Software measurement and metrics (LOC, quality metrics, DRE) · explain*

**1(x)** Differentiate between Alpha and beta testing. **[3 marks]**

*Unit 6 · Unit, integration, regression/smoke, validation (alpha/beta), system testing · compare / differentiate*

### Section B

**2(a)** Draw the Waterfall Model of software development and describe its phases. Also, discuss any three problems with Waterfall Model. **[8 marks]**

*Unit 1 · Waterfall model (and V-model) · diagram*

**2(b)** Illustrate the Scrum process flow with a suitable diagram and describe any two activities. **[7 marks]**

*Unit 1 · Agile, Scrum, XP · diagram*

**3(a)** Compute the Function Point value for a project with the following information domain characteristics :

| Measurement Parameters | count | Weighing Factors | | |
|---|---|---|---|---|
| | | Low | Average | High |
| Number of user inputs | 20 | 3 | 4 | 6 |
| Number of user outputs | 14 | 4 | 5 | 7 |
| Number of user inquirers | 8 | 3 | 4 | 6 |
| Number of internal files | 7 | 7 | 10 | 15 |
| Number of external interfaces | 5 | 5 | 7 | 10 |

Assuming all complexity values as average and the complexity adjustment value is 1.75.

**[8 marks]**

*Unit 4 · Function points: computing FP · numerical*

**Q3.** A store is in the business of selling paints and hardware items. A number of reputed companies supply items to the store.

(i) New customers register with the store after providing the necessary details.

(ii) The registration details of every new customer are stored in the company's database for future reference.

(iii) The details of ordered items, i.e., item code, quantity, and unit price, are stored in the customer's database.

(iv) From the customer's database, the ordered items are obtained, and the payment receipt is issued to the customers.

**3(b)** Draw a Context Level Data Flow Diagram(DFD) and use case diagram for the above requirements. **[7 marks]**

*Unit 2 · DFDs, flow-oriented modelling, data dictionary · construct / design*

**4(a)** What are the objectives of a Software Design? Differentiate between Top-Down and Bottom-up strategies of design. **[8 marks]**

*Unit 3 · Design process and concepts: abstraction, modularity, information hiding, refinement · compare / differentiate*

**4(b)** What do you understand by Module Coupling? Discuss any five types of coupling. **[7 marks]**

*Unit 3 · Functional independence: cohesion and coupling · explain*

**5(a)** Define Software Reliability? Discuss the three product quality factors introduced by McCall's Software Quality Model. **[8 marks]**

*Unit 5 · Quality concepts, QC vs QA, SQA, reviews (related) · explain*

**5(b)** What is a Gantt chart? How does a Gantt chart help in scheduling and monitoring the progress of a software development project. Illustrate with an example? **[7 marks]**

*Unit 4 · Project scheduling: timeline / Gantt charts, PERT/CPM, tracking, earned value · explain*

**6(a)** For the code segment given below, draw a Control Flow graph and mark the regions. Compute the Cyclomatic Complexity from the flow graph using three different methods. Also, list the independent paths.

```
{
while (first <= last)
{
    if (array [middle] < search)
        first = middle +1;
    else if (array [middle] == search)
        found = True;
    else
        last = middle - 1;
    middle = (first + last)/2;
}
if (first < last)
    notFound = True;
}
```

**[8 marks]**

*Unit 6 · White-box and basis path testing: flow graph, cyclomatic complexity, independent paths · numerical*

**6(b)** Consider a program for computing the function $f(a,b)$ where the input variables a and b are in the range

$10 \le a \le 25$

$5 \le b \le 50$

Design the Boundary Value Test cases for the program.

**[7 marks]**

*Unit 6 · Black-box testing: equivalence partitioning, boundary value analysis · construct / design*

**7(a)** Compare the Organic, Semidetached, and Embedded modes of the Basic Constructive Cost Model(COCOMO). Also, discuss the basic equation for computing the effort and development time for a software project. **[8 marks]**

*outside syllabus · COCOMO · compare / differentiate*

**7(b)** Discuss the characteristics of a good Software Requirements Specification (SRS). **[7 marks]**

*Unit 2 · SRS document: characteristics and structure · explain*

---

## 2024 · Sr. No. 2998 · Set H · Software Engineering

| Field | Value |
|---|---|
| Course | B.Sc. (Hons.) Computer Science |
| Semester | IV |
| Unique Paper Code | 32341402 |
| Duration · Max marks | 3 Hours · 75 |
| Exam | Regular written end-semester exam |
| PDF | [bsc-4-sem-software-engineering-2998-2024.pdf](bsc-4-sem-software-engineering-2998-2024.pdf) |

**Instructions to candidates**

1. Write your Roll No. on the top immediately on receipt of this question paper.
2. This paper has two sections.
3. All questions in Section A are compulsory.
4. Attempt any four questions from Section B.
5. Parts of a question must be answered together.

**Pattern:** Section A (35 marks): Q1 compulsory, 11 parts (nine of 3 marks, two of 4); Section B: attempt any 4 of Q2-Q7, 10 marks each = 40; total 75.

> **Notes on this paper**
> - The scan is two-up: each PDF page holds two printed pages (PDF page 1 = printed pages 1-2, page 2 = 3-4, page 3 = 5-6, page 4 = 7-8). The page field gives the PDF page.
> - Q4's marks (2+4+4) are printed once for the whole question, not per part, so 4(a) and 4(b) have marks null.
> - Marks listed add up to 87.5 (plus Q4's 10) because Section B offers six 10-mark questions and Q7 has five 2.5-mark parts of which any four are attempted: 35 + 4 x 10 = 75.
> - No scheme or exam year is printed; UPC 32341402 is the older (CBCS/LOCF) Software Engineering code.

### Section A

**1(i)** “Software Engineering is layered technology”. Justify the statement. **[3 marks]**

*Unit 1 · Software engineering, layered approach, software characteristics and myths · justify / comment*

**1(ii)** What do you understand by known, unknown and undreamt requirements? **[3 marks]**

*Unit 2 · Requirements engineering: process, elicitation, functional vs non-functional · explain*

**Q1.** A Company is developing a mobile application having 3 modules named A, B and C. Due to the urgency of launching the application, the customer wants the C module to be delivered and deployed first and then other modules may be required in successive versions.

**1(iii)** Which process model would be appropriate for this application and why? **[3 marks]**

*Unit 1 · Choosing / comparing process models for a scenario · case study*

**1(iv)** What types of risk are you likely to encounter as software is built? **[3 marks]**

*Unit 5 · Risk management: types, identification, projection, risk table, RMMM · explain*

**1(v)** Discuss any three Process flows for software development. **[3 marks]**

*Unit 1 · Process framework, framework and umbrella activities · explain*

**1(vi)** Differentiate between alpha and beta testing. **[3 marks]**

*Unit 6 · Unit, integration, regression/smoke, validation (alpha/beta), system testing · compare / differentiate*

**1(vii)** Explain the difference between technical and conceptual design. **[3 marks]**

*Unit 3 · Design process and concepts: abstraction, modularity, information hiding, refinement · compare / differentiate*

**1(viii)** What is coupling? Explain briefly any two types of coupling. **[3 marks]**

*Unit 3 · Functional independence: cohesion and coupling · explain*

**1(ix)** What is an Agile process? List any two agility principles. **[3 marks]**

*Unit 1 · Agile, Scrum, XP · explain*

**1(x)** Describe any four of the ISO 9126 Quality Factors. **[4 marks]**

*Unit 5 · Quality concepts, QC vs QA, SQA, reviews (related) · explain*

**1(xi)** Define Software Integrity. What will be the integrity of a software if the probability of threat is 0.30 and probability of security is 0.95? **[2+2 marks]**

*Unit 4 · Software measurement and metrics (LOC, quality metrics, DRE) · numerical*

### Section B

**2(a)** Explain the crucial steps of requirement engineering using a diagram. **[6 marks]**

*Unit 2 · Requirements engineering: process, elicitation, functional vs non-functional · diagram*

**2(b)** Briefly explain the generic process framework activities. **[4 marks]**

*Unit 1 · Process framework, framework and umbrella activities · explain*

**3(a)** What do you understand by a structure chart? Prepare a structure chart for handling email server. The email server contains following modules :

- Enter login details.  
- Verify login details from a database.  
- View mailbox module with conditional call of View messages and Compose messages submodules.  
- Compose messages module repetitively calls to Send messages submodule.

**[6 marks]**

*Unit 3 · Structure charts, transform / transaction mapping · construct / design*

**3(b)** How project scheduling facilitates the software development team? Draw Timeline Chart to illustrate project scheduling with an example. **[4 marks]**

*Unit 4 · Project scheduling: timeline / Gantt charts, PERT/CPM, tracking, earned value · diagram*

**Q4.** A restaurant provides food services to the customers and generates the receipt for payment. The functional requirements of the restaurant are listed below :

- The basic input is the ordered items and output is payment receipt.  
- The source input for the system is the customer and the sink is also a customer.  
- In this system, first the customer's order is placed using order id, stored into an Order database.  
- From the Order database, the ordered items are obtained and the payment receipt is generated for the customer.  
- The amount paid by the customer is also recorded in the Payment database.

**4(a)** Create a context level diagram and a level-1 Data Flow Diagram (DFD) for the system described above. **[2+4+4 marks]**

*Unit 2 · DFDs, flow-oriented modelling, data dictionary · construct / design · (2+4+4) = 10 marks is printed once for the whole of Q4, after the scenario; the paper does not say how the marks split between (a) and (b). Most likely: context diagram 2 + level-1 DFD 4 for (a), use case diagram 4 for (b).*

**4(b)** Draw Use Case Diagram also. **[2+4+4 marks]**

*Unit 2 · Use cases and use-case diagrams · construct / design · (2+4+4) = 10 marks is printed once for the whole of Q4, after the scenario; the paper does not say how the marks split between (a) and (b). Most likely: context diagram 2 + level-1 DFD 4 for (a), use case diagram 4 for (b).*

**5** What do you understand by Black Box testing? Briefly explain any two approaches of black box testing.

Consider a program for computing the function $f(a, b)$, where the input boundaries of a and b are given below :–

$5 \le a \le 15$

$15 \le b \le 30$

Design the boundary value testcases for the above program.

**[2+4+4 marks]**

*Unit 6 · Black-box testing: equivalence partitioning, boundary value analysis · explain · (2+4+4) is printed after the first paragraph and covers the whole question: presumably 2 (black box testing) + 4 (two approaches) + 4 (boundary value test cases).*

**6(a)** Create a flow graph to find the cyclomatic complexity of the following code using three different methods, also show the number of independent paths and regions.

```
Void sum()
    Input – Array of n integers
    Output – Count Even and Count Odd.
    Begin:
    i=1, count even = 0, count_odd = 0
    while (i <= n){
        if (a[i] % 2 == 0)
            count_even = count_even + 1
        else
            count_odd = count_odd + 1
        endif
        i = i + 1
    end while
End
```

**[3+3 marks]**

*Unit 6 · White-box and basis path testing: flow graph, cyclomatic complexity, independent paths · numerical*

**6(b)** What do you understand by Integration testing? Briefly describe various types of Integration testing. **[4 marks]**

*Unit 6 · Unit, integration, regression/smoke, validation (alpha/beta), system testing · explain*

**Q7.** Briefly explain any four of following :

**7(a)** Quality Assurance & Quality Control **[2.5×4 marks]**

*Unit 5 · Quality concepts, QC vs QA, SQA, reviews · short note · Q7 is marked (2.5×4): any four of the five parts, 2.5 marks each.*

**7(b)** Verification & Validation **[2.5×4 marks]**

*Unit 6 · Strategic approach to testing, verification vs validation, testing principles · short note · Q7 is marked (2.5×4): any four of the five parts, 2.5 marks each.*

**7(c)** Risk mitigation, monitoring and management (RMMM) **[2.5×4 marks]**

*Unit 5 · Risk management: types, identification, projection, risk table, RMMM · short note · Q7 is marked (2.5×4): any four of the five parts, 2.5 marks each.*

**7(d)** Defect Removal Efficiency **[2.5×4 marks]**

*Unit 4 · Software measurement and metrics (LOC, quality metrics, DRE) · short note · Q7 is marked (2.5×4): any four of the five parts, 2.5 marks each.*

**7(e)** Capability Maturity Model Integration (CMMI) **[2.5×4 marks]**

*Unit 5 · Process assessment and improvement: CMMI, ISO 9001 · short note · Q7 is marked (2.5×4): any four of the five parts, 2.5 marks each.*

---

## 2023 · Sr. No. 4679 · Set E · Software Engineering (DSC)

| Field | Value |
|---|---|
| Course | B.Sc. (H) Computer Science |
| Semester | IV |
| Scheme | DSC |
| Unique Paper Code | 32341402 |
| Duration · Max marks | 3 Hours · 75 |
| Exam | Regular written end-semester exam |
| PDF | [bsc-4-sem-software-engineering-dsc-4679-2023.pdf](bsc-4-sem-software-engineering-dsc-4679-2023.pdf) |

**Instructions to candidates**

1. Write your Roll No. on the top immediately on receipt of this question paper.
2. The paper has Two Sections.
3. All questions in ‘Section A’ are compulsory.
4. Attempt Any Four questions from ‘Section B’.
5. Parts of a question must be answered together.

**Pattern:** Section A: Q1 compulsory, 9 parts (eight of 4 marks, one of 3) = 35; Section B: attempt any 4 of the seven questions Q2-Q8, 10 marks each = 40; total 75.

> **Notes on this paper**
> - The scan is two-up: each PDF page holds two printed pages (PDF page 1 = printed pages 1-2, page 2 = 3-4, page 3 = 5-6). The page field gives the PDF page.
> - Section B has seven questions (Q2-Q8), of which any four are attempted; marks listed add up to 35 + 7 x 10 = 105.
> - The Q2 flow graph is printed inside a rectangle with small circles at its corners and mid-sides (image-selection handles); they are not nodes of the graph.
> - Same UPC (32341402) as the 2024 paper 2998; the scheme is printed only as '(DSC)' in the paper name.

### Section A

**1(i)** What are umbrella activities? Are they applied evenly across the software development life cycle? Justify your answer. **[4 marks]**

*Unit 1 · Process framework, framework and umbrella activities · justify / comment*

**1(ii)** What do you understand by Time-Line Chart? How is it used in project scheduling? **[4 marks]**

*Unit 4 · Project scheduling: timeline / Gantt charts, PERT/CPM, tracking, earned value · explain*

**1(iii)** What are Incremental Process Models? Explain the use of incremental process model with the help of an example. **[4 marks]**

*Unit 1 · Incremental model (and RAD) · explain*

**1(iv)** Explain any three agility principles. **[3 marks]**

*Unit 1 · Agile, Scrum, XP · explain*

**1(v)** What is the significance of functional and non-functional requirements? Explain with the help of suitable examples. **[4 marks]**

*Unit 2 · Requirements engineering: process, elicitation, functional vs non-functional · explain*

**1(vi)** “A software engineer must design the modules with the goal of high cohesion and low coupling”. Justify this statement. **[4 marks]**

*Unit 3 · Functional independence: cohesion and coupling · justify / comment*

**1(vii)** Illustrate the importance of testing. Explain why software fails after it has passed the acceptance testing? **[4 marks]**

*Unit 6 · Strategic approach to testing, verification vs validation, testing principles · explain*

**1(viii)** How do you assess Impact of the Risk? Give the formula for determining the overall Risk Exposure (RE). **[4 marks]**

*Unit 5 · Risk management: types, identification, projection, risk table, RMMM · explain*

**1(ix)** Define the five capability levels of CMMI. **[4 marks]**

*Unit 5 · Process assessment and improvement: CMMI, ISO 9001 · definition*

### Section B

**2** What is the purpose of computing cyclomatic complexity? Compute cyclomatic complexity using 3 different methods. List all the independent paths in the given graph. **[3+3+4 marks]**

*Figure (described):* Directed flow graph with 10 nodes A to J; A (top) is the entry and J (bottom) is the exit. Edges (13): A→B, B→C, C→B, B→E, C→D, E→D, E→F, D→G, F→G, G→H, H→I, H→J, I→J. B and C are joined by two edges in opposite directions (B→C and C→B). The graph is drawn inside a rectangle with small circles at its corners and mid-sides (image-selection handles printed by mistake); these are not nodes.

![2 figure](images/bsc-4-sem-software-engineering-dsc-4679-2023/qpassage1-1.jpg)

*Unit 6 · White-box and basis path testing: flow graph, cyclomatic complexity, independent paths · numerical*

**3(a)** Explain the spiral model for software development with the help of diagram. How does “project risk” factor affect this model. **[7 marks]**

*Unit 1 · Evolutionary models: prototyping, spiral · diagram*

**3(b)** Give three basic assumptionsthat an agile process is expected to handle. **[3 marks]**

*Unit 1 · Agile, Scrum, XP · explain*

**Q4.** Assume that you are asked to build a software system that :

(i) allows candidates to submit their online admission form to seek admission in a listed course and college

(ii) automatically verify the eligibility of a candidate

(iii) provides an environment to teachers and administrators to verify the records

(iv) allows an eligible candidate to submit fee online

(v) generates acknowledgement slip for candidates and

(vi) generates course-wise students' report for college authority.

**4** Draw the following :

1. Context level diagram (0 Level DFD (Data Flow Diagram))  
2. Level 1 DFD  
3. Data Dictionary for the above system

**[3+4+3 marks]**

*Unit 2 · DFDs, flow-oriented modelling, data dictionary · construct / design · (3+4+3) is printed after the opening line; presumably 3 (context diagram) + 4 (level-1 DFD) + 3 (data dictionary).*

**5(a)** Compute the Function Point value for a project with the following information domain characteristics :

Assume the measurement parameters equally divided among low, average and high complexity. Further, assume that the complexity adjustment value is 1.5.

| Measurement Parameters | count | Weighing factors | | |
|---|---|---|---|---|
| | | low | average | high |
| Number of user inputs | 12 | 3 | 4 | 6 |
| Number of user outputs | 30 | 4 | 5 | 7 |
| Number of user inquiries | 6 | 3 | 4 | 6 |
| Number of files | 9 | 7 | 10 | 15 |
| Number of external interfaces | 3 | 5 | 7 | 10 |

**[5 marks]**

*Unit 4 · Function points: computing FP · numerical*

**5(b)** At the end of a project, it has been determined that 20 errors were found during the analysis phase and 10 errors were found during the design phase that were traceable to errors that were not discovered in the analysis phase. What is the DRE for the analysis phase? **[5 marks]**

*Unit 4 · Software measurement and metrics (LOC, quality metrics, DRE) · numerical*

**6(a)** Describe any five activities of software quality assurance that focuses on the management of the software quality. **[5 marks]**

*Unit 5 · Quality concepts, QC vs QA, SQA, reviews · explain*

**6(b)** What are the characteristics of Risk? Explain different type of risks considered during the software project. **[5 marks]**

*Unit 5 · Risk management: types, identification, projection, risk table, RMMM · explain*

**7** Differentiate between the following :

(i) Coupling and Cohesion

(ii) Verification and Validation

(iii) Reactive Risk Strategy and Proactive Risk Strategy

(iv) Milestone and Deliverable

(v) Alpha Testing and Beta Testing

**[10 marks]**

*Unit 3 · Functional independence: cohesion and coupling · compare / differentiate · 10 marks for all five pairs; not split by pair.*

**8(a)** What is software requirement specification (SRS)? How is it used to bridge the communication gap between the developer and the customer? **[5 marks]**

*Unit 2 · SRS document: characteristics and structure · explain*

**8(b)** Consider a program for computing the function $f(a,b)$ where the input variables a and b are in the range

$2 \le a \le 5$

$1 \le b \le 10$

Design the boundary value test cases for the program.

**[5 marks]**

*Unit 6 · Black-box testing: equivalence partitioning, boundary value analysis · construct / design*

---

## 2022 · Sr. No. 1370 · Set A · Software Engineering (DSC)

| Field | Value |
|---|---|
| Course | B.Sc. (H) Computer Science |
| Semester | IV |
| Scheme | DSC |
| Unique Paper Code | 32341402 |
| Duration · Max marks | 3 Hours · 75 |
| Exam | Regular written end-semester exam |
| Year | Not printed on the paper; year taken from the source file name. |
| PDF | [bsc-4-sem-software-engineering-1370-2022.pdf](bsc-4-sem-software-engineering-1370-2022.pdf) |

**Instructions to candidates**

1. Write your Roll No. on the top immediately on receipt of this question paper.
2. The paper has Two Sections.
3. All questions in 'Section A' are compulsory.
4. Attempt any Four questions from 'Section B'.
5. Parts of a question must be answered together.

**Pattern:** Section A: Q1 compulsory, 9 parts = 35 marks; Section B: attempt any 4 of Q2-Q8 (7 questions), 10 marks each = 40 marks

> **Notes on this paper**
> - The scan has two printed pages side by side on each PDF page (8 printed pages on 4 PDF pages); 'page' is the PDF page.
> - 1(iii) is printed with marks '(1-3)', evidently a misprint for (1+3) = 4; with 4 marks Section A totals 35.
> - Section B has seven questions (Q2-Q8) of 10 marks each, of which any four are attempted.

### Section A

**1(i)** What is a prototyping model? When is it most appropriate to use prototyping model? **[1+2 marks]**

*Unit 1 · Evolutionary models: prototyping, spiral · explain*

**1(ii)** What is Gantt chart? How is it used for project scheduling? **[1+2 marks]**

*Unit 4 · Project scheduling: timeline / Gantt charts, PERT/CPM, tracking, earned value · explain*

**1(iii)** What is an SRS? List any 3 characteristics of SRS. **[1-3 marks]**

*Unit 2 · SRS document: characteristics and structure · explain · Printed '(1-3)', evidently a misprint for (1+3) = 4; with 4 marks Section A totals 35.*

**1(iv)** State three basic assumptions which an agile process is expected to handle. **[3 marks]**

*Unit 1 · Agile, Scrum, XP · explain*

**1(v)** What is risk exposure? How is Risk Exposure determined? **[1+2 marks]**

*Unit 5 · Risk management: types, identification, projection, risk table, RMMM · explain*

**1(vi)** What do you understand by CMMI? Explain the various levels of CMMI. **[5 marks]**

*Unit 5 · Process assessment and improvement: CMMI, ISO 9001 · explain*

**1(vii)** "Software Engineering is a layered technology".  
Justify the given statement.

**[5 marks]**

*Unit 1 · Software engineering, layered approach, software characteristics and myths · justify / comment*

**1(viii)** Explain any two development activities defined by the process patterns used in Scrum. **[4 marks]**

*Unit 1 · Agile, Scrum, XP · explain*

**1(ix)** What is Cohesion? Explain any three different types of cohesion. **[2+3 marks]**

*Unit 3 · Functional independence: cohesion and coupling · explain*

### Section B

**2** Explain the following terms :

(i) Known requirements  
(ii) Unknown requirements  
(iii) Undreamt requirements  
(iv) Functional requirements  
(v) Non-functional requirements

**[10 marks]**

*Unit 2 · Requirements engineering: process, elicitation, functional vs non-functional · definition*

**3** The given system computes the salary of the employees and generates the salary slip. Create context level and level 1 DFD (Data Flow Diagram) of the given system.

Also draw the data dictionary of the system.

- The basic input is the weekly timesheet  
- The source for the input is a worker  
- The basic output is the pay-check  
- The sink for the output is also a worker

Procedure :

- In this system, first the employee's record is retrieved, using the employee ID, which is contained in the timesheet.  
- From the employee record, the rate of payment and overtime are obtained.  
- These rates, and the regular and overtime hours are used to compute the pay.  
- After the total pay is determined, taxes are deducted.  
- To compute the tax deduction, information from the tax rate file is used.  
- The amount of tax deducted is recorded in the employee and company records.  
- Finally, the pay-check is issued for the net pay.  
- The amount paid is also recorded in the company records.

**[10 marks]**

*Unit 2 · DFDs, flow-oriented modelling, data dictionary · construct / design*

**4** Compute the **Cyclomatic Complexity** of the given flow graph using three different methods. Identify all the regions and list all the **independent paths** of the flow graph : **[10 marks]**

*Figure (described):* Flow graph with 16 numbered nodes; node 1 is the entry and node 16 the exit.
Directed edges:
- 1 → 2
- 2 → 3 and 2 → 9
- 3 → 4 and 3 → 5 (bypassing 4)
- 4 → 5
- 5 → 6 and 5 → 7
- 6 → 8 and 7 → 8
- 8 → 2 (loop back)
- 9 → 10 and 9 → 11 (bypassing 10)
- 10 → 11
- 11 → 12 and 11 → 13 (bypassing 12)
- 12 → 13
- 13 → 14 and 13 → 15 (bypassing 14)
- 14 → 15
- 15 → 16
The graph is printed at the top of PDF page 3, after the question text.

![4 figure](images/bsc-4-sem-software-engineering-1370-2022/q4-1.jpg)

*Unit 6 · White-box and basis path testing: flow graph, cyclomatic complexity, independent paths · numerical*

**5(a)** How are maintainability and integrity of the software used as a measure of software quality? **[6 marks]**

*Unit 4 · Software measurement and metrics (LOC, quality metrics, DRE) · explain*

**5(b)** Explain the following metric to determine the specification quality :-

(i) Specificity  
(ii) Completeness of the functional requirement

**[4 marks]**

*Unit 4 · Software measurement and metrics (LOC, quality metrics, DRE) (related) · explain*

**6(a)** Compute the **Function Point value** for a project with the following information domain characteristics :

Assume the measurement parameters are equally divided among low, average and high complexity. Further, assume that the **complexity adjustment value** is 1.05.

| Measurement Parameters | count | Weighing factors: Low | Weighing factors: average | Weighing factors: high |
|---|---|---|---|---|
| Number of user inputs | 12 | 3 | 4 | 6 |
| Number of user outputs | 21 | 4 | 5 | 7 |
| Number of user inquiries | 6 | 3 | 4 | 6 |
| Number of files | 6 | 7 | 10 | 15 |
| Number of external interfaces | 9 | 5 | 7 | 10 |

**[5 marks]**

*Unit 4 · Function points: computing FP · numerical*

**6(b)** At the conclusion of a project, it has been determined that 30 errors were found during the modelling activity and 12 errors were found during the construction activity that were traceable to errors that were not discovered in the modelling activity. What is the DRE for the modelling activity? **[5 marks]**

*Unit 4 · Software measurement and metrics (LOC, quality metrics, DRE) · numerical*

**7(a)** Draw a use case diagram for an online shopping portal "ESHOP". The functional requirements are as given below :

- The users will log in and the Admin will authenticate the log in details of the user.  
- After successful log in users can select the product to purchase and keep them in cart.  
- They can view and edit the cart items.  
- To place the order user has to calculate the total amount to be paid which is verified by the admin.  
- After verification the payment can be done through credit card.  
- The payment receipt is sent on mail to user.

**[6 marks]**

*Unit 2 · Use cases and use-case diagrams · construct / design*

**7(b)** Consider a program for computing the function $f(x,y)$, where the input boundaries of $x$ and $y$ are given below :

$1 \le x \le 10$

$10 \le y \le 20$.

Design the boundary value test cases for the above program.

**[4 marks]**

*Unit 6 · Black-box testing: equivalence partitioning, boundary value analysis · numerical*

**8(a)** What is top down and bottom approach for integration testing? Explain the use of Stubs and Drivers in the context of Integration Testing. Illustrate with an example. **[6 marks]**

*Unit 6 · Unit, integration, regression/smoke, validation (alpha/beta), system testing · explain*

**8(b)** Explain any FOUR key quality attributes as identified by ISO 9126 standards. **[4 marks]**

*Unit 5 · Quality concepts, QC vs QA, SQA, reviews (related) · explain*

---

## 2021 · Sr. No. - · Software Engineering

| Field | Value |
|---|---|
| Course | BSc. (H) Computer Science (CBCS) |
| Semester | IV |
| Scheme | CBCS |
| Admissions | Admissions of 2015, 2016, 2017 & 2018 |
| Unique Paper Code | 32341402_OC |
| Duration · Max marks | 3 hours · 75 |
| Exam | Online Open Book Examination (OBE) |
| Year | Not printed on the paper; year taken from the source file name. It fits the 2021 online open-book exams (typed OBE format; Q2 has COVID vaccination registration for people aged over 45, the 2021 eligibility rule). |
| PDF | [bsc-4-sem-software-engineering-32341402-2021.pdf](bsc-4-sem-software-engineering-32341402-2021.pdf) |

**Instructions to candidates**

1. Attempt any four questions.
2. All questions carry equal marks.

**Pattern:** Attempt any 4 of Q1-Q6; all questions carry equal marks (75/4 = 18.75 each); no part-wise marks printed

> **Notes on this paper**
> - Typed online open-book paper (2 pages): no Sr. No., set, sections or marks are printed.
> - The UPC is printed as '32341402_OC'; the paper is for the CBCS batches admitted in 2015-2018 (the _OC suffix presumably marks the old-course paper).
> - Q3 is printed as two unlabelled paragraphs, an SRS question and a COCOMO-II question; they are split here as 3(i) and 3(ii) so that the out-of-syllabus COCOMO half is tagged separately.
> - In Q5, line 3 of fact() is printed 'i=p×i;' (p=p*i is presumably meant).

**1** Suppose that you need to develop a Software. The members in the team have an average experience on similar projects and the technology is relatively new. The requirements may change anytime and are complex and unclear. Also, the software releases are frequent. Which SDLC model will you prefer in this case? Support your answer with appropriate reasons. Explain all phases of the model chosen with suitable diagram.

What are the factors to be considered while selecting an appropriate Process Model?

*Unit 1 · Choosing / comparing process models for a scenario · case study · Equal marks: 75/4 = 18.75 per question (all questions carry equal marks); no marks printed.*

**2** Create a data flow diagram (level 0 and level 1) of the problem statement given below:

A COVID vaccination registration process is to be created. The eligible individuals (age greater than 45) can register online for the vaccination by providing the required details (name, age, gender, region, AADHAR number as well as the preferred date). The process validates the details provided by the individual. If the date chosen is available and the stock of vaccine is not depleted, it confirms the date, time and the Centre for vaccination to the individual.

Also create and explain the data dictionary for the above problem statement.

*Unit 2 · DFDs, flow-oriented modelling, data dictionary · construct / design · Equal marks: 75/4 = 18.75 per question (all questions carry equal marks); no marks printed.*

**3(i)** Which of the following requirements in Software Requirement Specification (SRS) document are ambiguous? Justify your answer.

(a) The system shall be user friendly.  
(b) The system shall have 256KB of RAM.  
(c) The system shall be menu driven.  
(d) The system shall be manageable.  
(e) The system shall be reliable and of high quality.

*Unit 2 · SRS document: characteristics and structure · justify / comment · Q3 as a whole carries 75/4 = 18.75 marks (all questions carry equal marks); its two unlabelled halves, 3(i) and 3(ii), are not marked separately.*

**3(ii)** Explain various stages of COCOMO-II Model. Consider a database application project with the following characteristics:

(a) The application has 10 screens with 5 views each and 8 data tables for 2 servers and 8 clients.  
(b) The application may generate two reports of 6 sections each from 07 data tables for two server and 3 clients. There is 10% reuse of object points.

The developer's experience and capability in the similar environment is low. The maturity of organization in terms of capability is also low. Calculate the object point count, new object points and effort to develop such a project.

*outside syllabus · COCOMO · numerical · Q3 as a whole carries 75/4 = 18.75 marks (all questions carry equal marks); its two unlabelled halves, 3(i) and 3(ii), are not marked separately.*

**4** Investor A, Investor B and Investor C are offering different investment plans.

A is subject to a disrupting event with probability 0.01 with related loss of Rs 800.  
B is subject to a disrupting event with probability 0.02 with related loss of Rs 700.  
C is subject to a disrupting event with probability 0.03 with related loss of Rs 400.

Considering the risk involved, which one of the three investors will you prefer and why?  
What are the ways to deal with risks? Explain in detail.

*Unit 5 · Risk management: types, identification, projection, risk table, RMMM · numerical · Equal marks: 75/4 = 18.75 per question (all questions carry equal marks); no marks printed.*

**5** Consider the program given below for calculating the factorial of a number. It consists of main() program and the module fact(). Draw the control flow graph of the program. Compute the Cyclomatic Complexity for both main() and fact() independently. Also compute the Cyclomatic complexity of the complete program and find all independent paths.

```
main(){
    int n;
    int fact(int);
        1. clrscr();
        2. cout<< "Enter the number-";
        3. cin>>n;
        4. if (n<0)
        5.     cout<<"NA";
        6. else
        7.     cout<<"Factorial is -"<<fact(n);
        8. }

int fact(int n)
  {
      int i;
        1. int p=1;
        2. for(i=1;i<=n;i++)
        3.     i=p×i;
        4. return(p);
        5. }
```

*Unit 6 · White-box and basis path testing: flow graph, cyclomatic complexity, independent paths · numerical · Equal marks: 75/4 = 18.75 per question (all questions carry equal marks); no marks printed.*

**6** Why cohesion should be high and coupling should be low in a software design? Justify and explain with appropriate examples?

Identify the type of cohesion involved in each of the following cases with suitable justifications.

1. X outputs some data that becomes an input for Y.  
2. Instructions in a module accomplish different tasks yet they are combined in a module because there is a specific order in which the tasks should be completed.  
3. There is no relationship between the tasks that are put in a module yet they are all put in a single module.  
4. The instructions that are combined in a module fall in the same logical class of functions.  
5. The instructions are put in one module because they all are executed in the same time span.

*Unit 3 · Functional independence: cohesion and coupling · explain · Equal marks: 75/4 = 18.75 per question (all questions carry equal marks); no marks printed.*

---

## 2019 · Sr. No. 2209 · Set IC · Software Engineering

| Field | Value |
|---|---|
| Course | B.Sc. (H) Computer Science |
| Semester | IV |
| Unique Paper Code | 32341402 |
| Duration · Max marks | 3 Hours · 75 |
| Exam | Regular written end-semester exam |
| Year | Not printed on the paper; year taken from the source file name. The set code 'IC' fits DU's year letter for 2019 (G 2017, H 2018, I 2019 on the other SE papers). |
| PDF | [bsc-4-sem-software-engineering-2209-2019.pdf](bsc-4-sem-software-engineering-2209-2019.pdf) |

**Instructions to candidates**

1. Write your Roll No. on the top immediately on receipt of this question paper.
2. The paper has two sections. All questions in 'Section A' are compulsory.
3. Attempt any five questions from 'Section B'.
4. Parts of a question must be answered together.

**Pattern:** Section A: Q1 compulsory, 13 parts = 35 marks; Section B: Q2-Q7 (6 questions), 10 marks each; printed 'attempt any five', but only four (40 marks) fit the 75-mark total

> **Notes on this paper**
> - The scan has two printed pages side by side on each PDF page (6 printed pages on 3 PDF pages); 'page' is the PDF page.
> - Instruction 3 says 'Attempt any five questions from Section B', but Section A carries 35 marks and each Section B question 10, so five would make 85, not 75; 'four' was probably intended.
> - Q6(b) prints '3CGL components', presumably a misprint for '3GL components'.
> - Q7 (short notes, any two of three, 10 marks in all) is split here into 7(i)-(iii) by topic, with marks null.

### Section A

**1(i)** Which of the following Software Process Model is more effective? Give one reason. Incremental Model or Linear sequential Model. **[2 marks]**

*Unit 1 · Choosing / comparing process models for a scenario · compare / differentiate*

**1(ii)** Write the difference between Direct and Indirect metric. Give one example for both the metrics. **[3 marks]**

*Unit 4 · Software measurement and metrics (LOC, quality metrics, DRE) · compare / differentiate*

**1(iii)** What do you mean by Reactive and Proactive risk strategies? **[3 marks]**

*Unit 5 · Risk management: types, identification, projection, risk table, RMMM · explain*

**1(iv)** Explain the following characteristics of SRS :

(a) Verifiable  
(b) Traceable

**[3 marks]**

*Unit 2 · SRS document: characteristics and structure · explain*

**1(v)** State the significance of a Gantt Chart for scheduling and monitoring a software project. **[2 marks]**

*Unit 4 · Project scheduling: timeline / Gantt charts, PERT/CPM, tracking, earned value · explain*

**1(vi)** Explain the following two measures of Software Quality :

(a) Usability  
(b) Correctness

**[3 marks]**

*Unit 4 · Software measurement and metrics (LOC, quality metrics, DRE) · explain*

**1(vii)** Explain with the help of a diagram failure curves for software. **[3 marks]**

*Unit 1 · Software engineering, layered approach, software characteristics and myths (related) · diagram*

**1(viii)** At the conclusion of a project, it has been determined that 30 errors were found during the modeling activity and 12 errors were found during the construction activity. What is the Defect Removal Efficiency for this activity? **[2 marks]**

*Unit 4 · Software measurement and metrics (LOC, quality metrics, DRE) · numerical*

**1(ix)** Write any three ways to achieve reliable cost and effort estimates. **[3 marks]**

*Unit 4 · Project estimation: FP/LOC-based effort and cost (COCOMO is outside syllabus) · explain*

**1(x)** A system has 2 external inputs, 5 external outputs, 3 external queries, manages 5 internal logical files, and interfaces with 3 external legacy systems. All of these data are of simple complexity 3, 4, 3, 7, and 5 respectively. The overall system is relatively simple. Compute Function Point for the system. **[3 marks]**

*Unit 4 · Function points: computing FP · numerical*

**1(xi)** State the advantages & disadvantages (three each) of Spiral model. **[3 marks]**

*Unit 1 · Evolutionary models: prototyping, spiral · explain*

**1(xii)** List different types of System Testing. **[3 marks]**

*Unit 6 · Unit, integration, regression/smoke, validation (alpha/beta), system testing · explain*

**1(xiii)** What are the two approaches used for designing hierarchy of components when we are designing a software? **[2 marks]**

*Unit 3 · Design process and concepts: abstraction, modularity, information hiding, refinement (related) · explain*

### Section B

**2(a)** What is cohesion? Discuss briefly any three levels of Cohesion? **[6 marks]**

*Unit 3 · Functional independence: cohesion and coupling · explain*

**2(b)** Explain briefly the first four layers of CMMI. **[4 marks]**

*Unit 5 · Process assessment and improvement: CMMI, ISO 9001 · explain*

**3(a)** What are software reviews? Explain Defect Amplification Model when no reviews are conducted. **[5 marks]**

*Unit 5 · Quality concepts, QC vs QA, SQA, reviews (related) · explain*

**3(b)** Differentiate between white box and black box testing methods. **[5 marks]**

*Unit 6 · Black-box testing: equivalence partitioning, boundary value analysis · compare / differentiate*

**4(a)** A supermarket develops the following software to encourage regular customers. For this,

1. The customer needs to supply his/her residence address and telephone number.  
2. Each customer who registers for this scheme is assigned a unique customer number (CN) by the computer.  
3. A customer can present his CN to the check out staff when he makes any purchase. In this case, the value of his purchase is credited against his CN.  
4. At the end of each year, the supermarket intends to award surprise gifts to 10 customers who make the highest total purchase over the year.  
5. Also, it intends to award a 22 caret gold coin to every customer whose purchase exceeded Rs. 10,000. The entries against the CN are reset on the day of every year after the prize winners' lists are generated.

**Draw a Context level and level 1 Data Flow Diagram for the system given above. Also develop Data Dictionary for the same.**

**[8 marks]**

*Unit 2 · DFDs, flow-oriented modelling, data dictionary · construct / design*

**4(b)** What is Transform Mapping? **[2 marks]**

*Unit 3 · Structure charts, transform / transaction mapping · definition*

**5(a)** Use the flow graph to find Cyclomatic Complexity of the following code. Also Write the independent paths and show the regions :

```
Begin
Int x,y,power;
Float z;
Input(x,y);
If(y<0)
  Power = -y;
Else
  Power = y;
Z=1;
While(power !=0) {
Z=z*x;
Power = power-1;
}
If(y<0)
Z=1/z;
Output(z);
End
```

**[6 marks]**

*Unit 6 · White-box and basis path testing: flow graph, cyclomatic complexity, independent paths · numerical*

**5(b)** What do you understand by Risk Exposure? In a component based system 60 reusable software components were planned. From these components only 70 percent can be used, rest have to be developed from the scratch. Cost for each LOC is \$14.00. The probability of this risk occurrence is 80%. Compute Risk Exposure. **[4 marks]**

*Unit 5 · Risk management: types, identification, projection, risk table, RMMM · numerical*

**6(a)** What is boundary value testing? State the guidelines to create boundary value testing for test cases with two examples. **[5 marks]**

*Unit 6 · Black-box testing: equivalence partitioning, boundary value analysis · explain*

**6(b)** Use the COCOMO II model to estimate the effort required to build software that produces 10 screens and 8 reports, and will require approximately 80 software components. Assume average complexity Screen-2, Reports-5, 3CGL components-10 and average/developer/environment maturity as 13. Use the application composition model with object points. **[5 marks]**

*outside syllabus · COCOMO · numerical*

**Q7.** Write short notes on :- **(Any two)**

**7(i)** Unit Testing

*Unit 6 · Unit, integration, regression/smoke, validation (alpha/beta), system testing · short note · Q7 carries (10) for any two of the three notes (presumably 5 each); not marked per note.*

**7(ii)** Prototyping Model

*Unit 1 · Evolutionary models: prototyping, spiral · short note · Q7 carries (10) for any two of the three notes (presumably 5 each); not marked per note.*

**7(iii)** Software Engineering a layered technology

*Unit 1 · Software engineering, layered approach, software characteristics and myths · short note · Q7 carries (10) for any two of the three notes (presumably 5 each); not marked per note.*

---

## 2018 · Sr. No. 6513 · Set HC · Software Engineering

| Field | Value |
|---|---|
| Course | B.Sc. (Hons.) Computer Science |
| Semester | IV |
| Unique Paper Code | 32341402 |
| Duration · Max marks | 3 hours · 75 |
| Exam | Regular written end-semester exam |
| Year | Not printed on the paper; year taken from the source file name. The set code 'HC' fits DU's year letter for 2018 (G 2017, H 2018, I 2019 on the other SE papers). |
| PDF | [bsc-4-sem-software-engineering-6513-2018.pdf](bsc-4-sem-software-engineering-6513-2018.pdf) |

**Instructions to candidates**

1. Write your Roll No. on the top immediately on receipt of this question paper.
2. The paper has two Sections.
3. All questions in Section A are compulsory.
4. Attempt any four questions from Section B.
5. Parts of a question must be answered together.

**Pattern:** Section A: Q1 compulsory, 13 parts (a)-(m) = 35 marks; Section B: attempt any 4 of Q2-Q7 (6 questions), 10 marks each = 40 marks

> **Notes on this paper**
> - The scan has two printed pages side by side on each PDF page (5 printed pages on 3 PDF pages); 'page' is the PDF page.
> - Marks are printed as bare numbers at the right margin (no brackets).
> - Q6(a)'s DFD is Pressman's SafeHome level-1 DFD; the same figure is used in 2017 (Sr. No. 2797) Q3(a).
> - Q6(b) prints '3CGL components', presumably a misprint for '3GL components'.
> - Q7 (short notes, any two of three, 10 marks in all) is split here into 7(a)-(c) by topic, with marks null.

### Section A

**1(a)** Why is the Spiral Model more realistic for the development of large scale systems? **[2 marks]**

*Unit 1 · Evolutionary models: prototyping, spiral · explain*

**1(b)** State six characteristics of a good SRS. **[3 marks]**

*Unit 2 · SRS document: characteristics and structure · explain*

**1(c)** How do we assess the consequences of risk? How is overall risk exposure determined? **[3 marks]**

*Unit 5 · Risk management: types, identification, projection, risk table, RMMM · explain*

**1(d)** State the advantages and disadvantages (three each) of Waterfall model. **[3 marks]**

*Unit 1 · Waterfall model (and V-model) · explain*

**1(e)** What are the advantages of Technical Reviews? **[2 marks]**

*Unit 5 · Quality concepts, QC vs QA, SQA, reviews (related) · explain*

**1(f)** When do umbrella activities occur? List any *three* of them. **[3 marks]**

*Unit 1 · Process framework, framework and umbrella activities · explain*

**1(g)** What is the difference between an Alpha Test and a Beta Test? **[3 marks]**

*Unit 6 · Unit, integration, regression/smoke, validation (alpha/beta), system testing · compare / differentiate*

**1(h)** How does interface complexity affect coupling? **[3 marks]**

*Unit 3 · Functional independence: cohesion and coupling · explain*

**1(i)** Differentiate between top-down and bottom-up approaches in the case of software design. **[2 marks]**

*Unit 3 · Design process and concepts: abstraction, modularity, information hiding, refinement (related) · compare / differentiate*

**1(j)** A system has 5 external inputs, 8 external outputs, 3 external queries, manages 5 internal logical files, and interfaces with 3 different legacy systems (3 EIFs). All of these data are of high complexity (6, 7, 6, 15, 10) and the overall system is relatively simple. Compute Function Point for the system. **[3 marks]**

*Unit 4 · Function points: computing FP · numerical*

**1(k)** State the significance of a Gantt Chart for scheduling and monitoring a software project. **[3 marks]**

*Unit 4 · Project scheduling: timeline / Gantt charts, PERT/CPM, tracking, earned value · explain*

**1(l)** Explain with the help of a diagram failure curves for software. **[3 marks]**

*Unit 1 · Software engineering, layered approach, software characteristics and myths (related) · diagram*

**1(m)** What is Smoke testing? **[2 marks]**

*Unit 6 · Unit, integration, regression/smoke, validation (alpha/beta), system testing · definition*

### Section B

**2(a)** Explain testing strategy with the help of neat diagram. **[5 marks]**

*Unit 6 · Strategic approach to testing, verification vs validation, testing principles · diagram*

**2(b)** What is Capability Maturity Model Integration (CMMI)? Explain the various layers of CMMI in detail. **[5 marks]**

*Unit 5 · Process assessment and improvement: CMMI, ISO 9001 · explain*

**3(a)** Explain the Incremental Model of software development process with the help of a diagram. Also state its two advantages. **[5 marks]**

*Unit 1 · Incremental model (and RAD) · diagram*

**3(b)** What is Boundary Value Testing? State the guidelines to create Boundary Value Testing for test cases with two examples. **[5 marks]**

*Unit 6 · Black-box testing: equivalence partitioning, boundary value analysis · explain*

**4(a)** Draw a Context level and level 1 Data Flow Diagram for Retail Clothing Store in a mall. **[6 marks]**

*Unit 2 · DFDs, flow-oriented modelling, data dictionary · construct / design*

**4(b)** Explain four different measures of Software Quality. **[4 marks]**

*Unit 4 · Software measurement and metrics (LOC, quality metrics, DRE) · explain*

**5(a)** Use the flow graph to find Cyclomatic Complexity of the following code. Also show the no. of independent paths and regions:

```
int main()
{
int year;
printf("Enter a year:");
scanf("%d",&year);
if(year%4==0)
{
   if(year%100==0)
   {
      if(year%400==0)
         printf("%d is a leap year.", year);
      else
         printf("%d is not a leap year.", year);
   }
   else
      printf("%d is a leap year.", year);
}
else
printf("%d is not a leap year.", year);
return0;
}
```

**[6 marks]**

*Unit 6 · White-box and basis path testing: flow graph, cyclomatic complexity, independent paths · numerical*

**5(b)** What are the components of a risk table? How is it constructed? **[4 marks]**

*Unit 5 · Risk management: types, identification, projection, risk table, RMMM · explain*

**6(a)** What is Transform Mapping? Perform first level factoring for the DFD given below. **[5 marks]**

*Figure (described):* Level-1 data flow diagram (Pressman's SafeHome security function).
External entities: Control panel and Sensors (sources); Control panel display, Alarm and Telephone line (sinks).
Processes (bubbles): Interact with user; Configure system; Activate/deactivate system; Process password; Display messages and status; Monitor sensors.
Data store: Configuration information.
Data flows:
- Control panel → Interact with user: user commands and data
- Interact with user → Configure system: configure request
- Interact with user → Activate/deactivate system: start stop
- Interact with user → Process password: password
- Configure system → Configuration information (store): configuration data
- Configuration information → Display messages and status: configuration data
- Configuration information → Monitor sensors: configuration data
- Activate/deactivate system → Display messages and status: A/d msg
- Process password → Display messages and status: valid ID msg
- Monitor sensors → Display messages and status: sensor information
- Display messages and status → Control panel display: display information
- Sensors → Monitor sensors: sensor status
- Monitor sensors → Alarm: alarm type
- Monitor sensors → Telephone line: telephone number tones
Some arrowheads are faint in the scan; the directions are those of the original figure.

![6(a) figure](images/bsc-4-sem-software-engineering-6513-2018/q6-a-1.jpg)

*Unit 3 · Structure charts, transform / transaction mapping · construct / design*

**6(b)** Use the COCOMO II model to estimate the effort required to build software that produces 10 screens and 8 reports, and will require approximately 70 software components. Assume average complexity (Screen-2, Reports-5, 3CGL components-10) and average/developer/environment maturity as 13. Use the application composition model with object points. **[5 marks]**

*outside syllabus · COCOMO · numerical*

**Q7.** Write short notes on any *two*:

**7(a)** Five levels of cohesion

*Unit 3 · Functional independence: cohesion and coupling · short note · Q7 carries 10 marks for any two of the three notes (presumably 5 each); not marked per note.*

**7(b)** Five elements of software quality assurance

*Unit 5 · Quality concepts, QC vs QA, SQA, reviews · short note · Q7 carries 10 marks for any two of the three notes (presumably 5 each); not marked per note.*

**7(c)** Defect amplification model.

*Unit 5 · Quality concepts, QC vs QA, SQA, reviews (related) · short note · Q7 carries 10 marks for any two of the three notes (presumably 5 each); not marked per note.*

---

## 2017 · Sr. No. 2797 · Set GC-4 · Software Engineering

| Field | Value |
|---|---|
| Course | B.Sc. (H) Computer Science |
| Semester | IV |
| Unique Paper Code | 32341402 |
| Duration · Max marks | 3 Hours · 75 |
| Exam | Regular written end-semester exam |
| Year | Not printed on the paper; year taken from the source file name. The set code 'GC-4' fits DU's year letter for 2017 (G 2017, H 2018, I 2019 on the other SE papers). |
| PDF | [bsc-4-sem-software-engineering-2797-2017.pdf](bsc-4-sem-software-engineering-2797-2017.pdf) |

**Instructions to candidates**

1. Write your Roll No. on the top immediately on receipt of this question paper.
2. The paper has two sections. All questions in 'Section A' are compulsory.
3. Attempt any Four questions from 'Section B'. Parts of a question must be answered together.

**Pattern:** Section A: Q1 compulsory, 12 parts = 35 marks; Section B: attempt any 4 of Q2-Q7 (6 questions), 10 marks each = 40 marks

> **Notes on this paper**
> - The scan has two printed pages side by side on each PDF page (6 printed pages on 3 PDF pages); 'page' is the PDF page.
> - Q5's first part is printed without an '(a)' label (only '(b) Explain RMMM ...' is labelled); it is labelled 5(a) here.
> - Q3(a)'s DFD is Pressman's SafeHome level-1 DFD, the same figure as in 2018 (Sr. No. 6513) Q6(a).

### Section A

**1(i)** List any two characteristics of Software. **[2 marks]**

*Unit 1 · Software engineering, layered approach, software characteristics and myths (related) · explain*

**1(ii)** State three steps for risk projection in software development ? **[3 marks]**

*Unit 5 · Risk management: types, identification, projection, risk table, RMMM · explain*

**1(iii)** What is Regression Testing ? **[3 marks]**

*Unit 6 · Unit, integration, regression/smoke, validation (alpha/beta), system testing · definition*

**1(iv)** "A high quality SRS reduces the development cost". Comment. **[3 marks]**

*Unit 2 · SRS document: characteristics and structure · justify / comment*

**1(v)** State three types of process flow with the help of a neat diagram. **[3 marks]**

*Unit 1 · Process framework, framework and umbrella activities · diagram*

**1(vi)** How time-line chart helps in scheduling for software development? Show with an example. **[3 marks]**

*Unit 4 · Project scheduling: timeline / Gantt charts, PERT/CPM, tracking, earned value · explain*

**1(vii)** Differentiate between top-down and bottom-up integration testing. **[3 marks]**

*Unit 6 · Unit, integration, regression/smoke, validation (alpha/beta), system testing · compare / differentiate*

**1(viii)** Explain requirement process with the help of a diagram. **[3 marks]**

*Unit 2 · Requirements engineering: process, elicitation, functional vs non-functional · diagram*

**1(ix)** Write short note on Defect Removal Efficiency. **[3 marks]**

*Unit 4 · Software measurement and metrics (LOC, quality metrics, DRE) · short note*

**1(x)** A system has 3 external inputs, 6 external outputs, 2 external queries, 4 internal logical files, and interfaces with 2 different legacy systems (2 EIFs). All of these data are of average complexity (4, 5, 4, 10, 7) and the overall system is relatively simple. Compute Function Point for the system. **[3 marks]**

*Unit 4 · Function points: computing FP · numerical*

**1(xi)** How do we compute the "expected value" for software size ? **[3 marks]**

*Unit 4 · Project estimation: FP/LOC-based effort and cost (COCOMO is outside syllabus) · explain*

**1(xii)** Differentiate between private and public metrics. **[3 marks]**

*Unit 4 · Software measurement and metrics (LOC, quality metrics, DRE) (related) · compare / differentiate*

### Section B

**2(a)** What is Cohesion ? State any three levels of Cohesion. **[4 marks]**

*Unit 3 · Functional independence: cohesion and coupling · explain*

**2(b)** Explain the six process maturity levels in CMMI. **[6 marks]**

*Unit 5 · Process assessment and improvement: CMMI, ISO 9001 · explain*

**3(a)** What is Transform Mapping ? Perform second level factoring for the DFD given below. **[6 marks]**

*Figure (described):* Level-1 data flow diagram (Pressman's SafeHome security function).
External entities: Control panel and Sensors (sources); Control panel display, Alarm and Telephone line (sinks).
Processes (bubbles): Interact with user; Configure system; Activate/deactivate system; Process password; Display messages and status; Monitor sensors.
Data store: Configuration information.
Data flows:
- Control panel → Interact with user: user commands and data
- Interact with user → Configure system: configure request
- Interact with user → Activate/deactivate system: start stop
- Interact with user → Process password: password
- Configure system → Configuration information (store): configuration data
- Configuration information → Display messages and status: configuration data
- Configuration information → Monitor sensors: configuration data
- Activate/deactivate system → Display messages and status: A/d msg
- Process password → Display messages and status: valid ID msg
- Monitor sensors → Display messages and status: sensor information
- Display messages and status → Control panel display: display information
- Sensors → Monitor sensors: sensor status
- Monitor sensors → Alarm: alarm type
- Monitor sensors → Telephone line: telephone number tones
Some arrowheads are faint in the scan; the directions are those of the original figure.

![3(a) figure](images/bsc-4-sem-software-engineering-2797-2017/q3-a-1.jpg)

*Unit 3 · Structure charts, transform / transaction mapping · construct / design*

**3(b)** Explain with an example, how defect amplification and removal model reduces the cost for defect removal. **[4 marks]**

*Unit 5 · Quality concepts, QC vs QA, SQA, reviews (related) · explain*

**4(a)** Draw a Context level and level 1 data flow diagram for a distance education university. The enrolment process is as follows :

- Students send in an application form containing their personal details and the desired course.  
- The university checks that the course is available and that the student has necessary academic qualifications.  
- If the course is available, the student is enrolled in the course and the university confirms the enrolment by sending a confirmation letter to the student.  
- If the course is unavailable, the student is sent a rejection letter.

**[7 marks]**

*Unit 2 · DFDs, flow-oriented modelling, data dictionary · construct / design*

**4(b)** Explain the following two measures of Software Quality:

(i) Maintainability  
(ii) Integrity

**[3 marks]**

*Unit 4 · Software measurement and metrics (LOC, quality metrics, DRE) · explain*

**5(a)** Use the flow graph to find Cyclomatic Complexity of the following code. Also show the no. of independent paths and regions :

```
main( )
{
int num1, num2, num3;
printf("Enter the values of num1, num2 and num3\n");
scanf("%d %d %d", &num1, &num2, &num3);
    if (num1 > num2)
        {
            if (num1 > num3)
            {
                printf("num1 is greatest among three \n");
            }
            else
            {
                printf("num3 is greatest among three \n");
            }
        }
else if (num2 > num3)
        printf("num2 is greatest among three \n");
    else
        printf("num3 is greatest among three \n");
}
```

**[7 marks]**

*Unit 6 · White-box and basis path testing: flow graph, cyclomatic complexity, independent paths · numerical*

**5(b)** Explain RMMM with the help of an example. **[3 marks]**

*Unit 5 · Risk management: types, identification, projection, risk table, RMMM · explain*

**6(a)** Explain prototyping model ? Give one advantage and one disadvantage of using prototyping model for software development. **[5 marks]**

*Unit 1 · Evolutionary models: prototyping, spiral · explain*

**6(b)** What is equivalence class partitioning testing ? State the guidelines to create equivalence class partitioning test cases with two examples. **[5 marks]**

*Unit 6 · Black-box testing: equivalence partitioning, boundary value analysis · explain*

**7(a)** Explain Unit Testing. How stubs and drivers are used in Unit Testing ? **[5 marks]**

*Unit 6 · Unit, integration, regression/smoke, validation (alpha/beta), system testing · explain*

**7(b)** Use the COCOMO II model to estimate the effort required to build software that produces 10 screens and 8 reports, and will require approximately 70 software components. Assume that the software has average complexity (Screen-2, Reports-5, 3GL component-10) and average/developer/environment maturity as 13. This system is Component based development so the percent of reuse (%reuse) is 50%. Use the Application Composition model with object points. **[5 marks]**

*outside syllabus · COCOMO · numerical*

---

## 2017 · Sr. No. 793 · Set G · Software Engineering

| Field | Value |
|---|---|
| Course | B.Sc. (H) Computer Science |
| Semester | IV |
| Unique Paper Code | 234405 |
| Duration · Max marks | 3 Hours · 75 |
| Exam | Regular written end-semester exam |
| Year | The source site filed this paper under '20177', which is not a year, and the paper prints no year. 2017 is inferred: (1) the code 'G' printed after the Sr. No. follows DU's year-letter sequence seen on the other SE papers (B 2012, D 2014, E 2015, F 2016, GC-4 on the 2017 CBCS paper, HC 2018, IC 2019); (2) UPC 234405 is the pre-CBCS semester-scheme code (CSHT-410) also used on the 2014-2016 papers, and in 2017 the regular Semester IV paper was the CBCS one (UPC 32341402, Sr. No. 2797), which fits this paper's small print run of 200 copies (presumably for old-scheme students); (3) '20177' looks like a mistyped '2017'. |
| PDF | [bsc-4-sem-software-engineering-793-20177.pdf](bsc-4-sem-software-engineering-793-20177.pdf) |

**Instructions to candidates**

1. Write your Roll No. on the top immediately on receipt of this question paper.
2. The paper has two sections. All questions in 'Section A' are compulsory.
3. Attempt any four questions from 'Section B'.

**Pattern:** Section A: Q1 compulsory, 12 parts = 35 marks; Section B: attempt any 4 of Q2-Q7 (6 questions), 10 marks each = 40 marks

> **Notes on this paper**
> - Old-scheme paper: UPC 234405 is the pre-CBCS semester-scheme Software Engineering paper (CSHT-410), the same UPC as the 2014-2016 papers. The source site filed it under the impossible year '20177'; see year_note.
> - Q3 prints one mark, (10), for its four 'differentiate' parts (a)-(d); they are split here by topic with marks null.
> - Q4(a)'s code has printing errors: 'intcompute- gcd' (int compute_gcd is meant) and 'else y=y=x;' (presumably y=y-x).

### Section A

**1(i)** Software doesn't wear out but it does deteriorate. Justify the statement with the help of failure curve for software. **[3 marks]**

*Unit 1 · Software engineering, layered approach, software characteristics and myths (related) · justify / comment*

**1(ii)** Comment on the statement "Software is both a product and a vehicle that delivers a product." **[3 marks]**

*Unit 1 · Software engineering, layered approach, software characteristics and myths (related) · justify / comment*

**1(iii)** Give the problems that are sometimes encountered when the Waterfall Model is applied. **[3 marks]**

*Unit 1 · Waterfall model (and V-model) · explain*

**1(iv)** What are the advantages of Software Requirement Specification (SRS)? **[3 marks]**

*Unit 2 · SRS document: characteristics and structure · explain*

**1(v)** Enumerate guidelines to design test cases for Boundary Value Analysis. **[3 marks]**

*Unit 6 · Black-box testing: equivalence partitioning, boundary value analysis · explain*

**1(vi)** Explain Smoke testing? **[3 marks]**

*Unit 6 · Unit, integration, regression/smoke, validation (alpha/beta), system testing · explain*

**1(vii)** How time-line chart is used for Project Scheduling and tracking? **[3 marks]**

*Unit 4 · Project scheduling: timeline / Gantt charts, PERT/CPM, tracking, earned value · explain*

**1(viii)** Explain the use of Stubs and Drivers in the context of Unit Testing. **[3 marks]**

*Unit 6 · Unit, integration, regression/smoke, validation (alpha/beta), system testing · explain*

**1(ix)** Illustrate any three activities related to Software Quality Assurance. **[3 marks]**

*Unit 5 · Quality concepts, QC vs QA, SQA, reviews · explain*

**1(x)** What is the difference between private and public uses for software metrics? **[3 marks]**

*Unit 4 · Software measurement and metrics (LOC, quality metrics, DRE) (related) · compare / differentiate*

**1(xi)** Differentiate between a measure and a metric. **[2 marks]**

*Unit 4 · Software measurement and metrics (LOC, quality metrics, DRE) · compare / differentiate*

**1(xii)** State the factors that affect coupling between the modules. **[3 marks]**

*Unit 3 · Functional independence: cohesion and coupling · explain*

### Section B

**2(a)** Explain Spiral Model with suitable diagram suggested by Boehm. What is the significance of Anchor Point Milestones? **[5 marks]**

*Unit 1 · Evolutionary models: prototyping, spiral · diagram*

**2(b)** What does the Capability Maturity Model Integration (CMMI) determine? Explain its five capability levels. **[5 marks]**

*Unit 5 · Process assessment and improvement: CMMI, ISO 9001 · explain*

**Q3.** Differentiate the followings:

**3(a)** Verification and validation

*Unit 6 · Strategic approach to testing, verification vs validation, testing principles · compare / differentiate · Q3 carries 10 marks for all four parts together; parts not marked separately.*

**3(b)** Alpha Testing and Beta Testing

*Unit 6 · Unit, integration, regression/smoke, validation (alpha/beta), system testing · compare / differentiate · Q3 carries 10 marks for all four parts together; parts not marked separately.*

**3(c)** Direct and Indirect Software measures

*Unit 4 · Software measurement and metrics (LOC, quality metrics, DRE) · compare / differentiate · Q3 carries 10 marks for all four parts together; parts not marked separately.*

**3(d)** Cohesion and Coupling

*Unit 3 · Functional independence: cohesion and coupling · compare / differentiate · Q3 carries 10 marks for all four parts together; parts not marked separately.*

**4(a)** What are the various methods to compute McCabe's Cyclomatic Complexity. Compute Cyclomatic complexity of following code. Also show all independent paths and regions by providing Control Flow Graph.

```
intcompute- gcd(int x, int y){
while(x!=y){
        if(x>y) then
                x=x-y;
            else y=y=x;
  }
  return x;
}
```

**[7 marks]**

*Unit 6 · White-box and basis path testing: flow graph, cyclomatic complexity, independent paths · numerical*

**4(b)** How integrity of a system is defined with reference to measuring Quality? **[3 marks]**

*Unit 4 · Software measurement and metrics (LOC, quality metrics, DRE) · explain*

**5(a)** Compute the Function Point value for a project with the following information domain characteristics:

| Measurement Parameters | Count | Weighing factors: Low | Weighing factors: Average | Weighing factors: High |
|---|---|---|---|---|
| Number of user inputs | 33 | 3 | 4 | 6 |
| Number of user outputs | 60 | 4 | 5 | 7 |
| Number of user inquiries | 24 | 3 | 4 | 6 |
| Number of files | 6 | 7 | 10 | 15 |
| Number of external interfaces | 3 | 5 | 7 | 10 |

Assume the measurement parameters equally divided among low, average and high complexity. Further, assume that the complexity adjustment value is 1.05.

**[5 marks]**

*Unit 4 · Function points: computing FP · numerical*

**5(b)** Explain the use of DRE as a quality metric? At the conclusion of a project, it has been determined that 30 errors were found during the modeling activity and 12 errors were found during the construction activities that were traceable to errors that were not discovered in the modeling activity. What is the DRE for the modeling activity? **[5 marks]**

*Unit 4 · Software measurement and metrics (LOC, quality metrics, DRE) · numerical*

**6** Create a level 1 DFD (Data Flow Diagram) and its associated data dictionary of a system that generates paycheck considering the following requirements:

- The basic input is the weekly timesheet  
- The source for the input is a worker  
- The basic output is the paycheck  
- The sink for the output is also a worker  
- **Procedure:**  
    - In this system, first the employee's record is retrieved, using the employee ID, which is contained in the timesheet.  
    - From the employee record, the rate of payment and overtime are obtained.  
    - These rates, and the regular and overtime hours are used to compute the pay.  
    - After the total pay is determined, taxes are deducted.  
    - To compute the tax deduction, information from the tax rate file is used.  
    - The amount of tax deducted is recorded in the employee and company records.  
    - Finally, the paycheck is issued for the net pay.  
    - The amount paid is also recorded in the company records.

**[10 marks]**

*Unit 2 · DFDs, flow-oriented modelling, data dictionary · construct / design*

**7(a)** Enumerate the possible steps to be taken by a software team to mitigate a risk. **[5 marks]**

*Unit 5 · Risk management: types, identification, projection, risk table, RMMM · explain*

**7(b)** What is the significance of structure chart in function oriented design? Supplement your answer with an example of structure chart of the sort program. **[5 marks]**

*Unit 3 · Structure charts, transform / transaction mapping · construct / design*

---

## 2016 · Sr. No. 5720 · Set F · (CSHT-410) Software Engineering

| Field | Value |
|---|---|
| Course | B.Sc. (Hons.) Computer Science |
| Semester | IV |
| Unique Paper Code | 234405 |
| Duration · Max marks | 3 hours · 75 |
| Exam | Regular written end-semester exam |
| PDF | [bsc-4-sem-software-engineering-5720-2016.pdf](bsc-4-sem-software-engineering-5720-2016.pdf) |

**Instructions to candidates**

1. Write your Roll No. on the top immediately on receipt of this question paper.
2. The paper has two Sections.
3. All questions in Section A are compulsory.
4. Attempt any four questions from Section B.
5. Subparts of the questions should be answered together.

**Pattern:** Section A: Q1 compulsory, 12 short parts (eleven of 3 marks, one of 2) = 35 marks; Section B: attempt any 4 of Q2-Q7, 10 marks each = 40 marks; total 75.

> **Notes on this paper**
> - Marks listed add up to 97.5 because Q7 has five 2.5-mark parts of which any four are attempted; a candidate answers 35 + 4 x 10 = 75.
> - Q6(b) (COCOMO II application composition model) is outside the current syllabus.

### Section A

**1(i)** "Software is both a product and a vehicle that delivers a product". Justify the statement **[3 marks]**

*Unit 1 · Software engineering, layered approach, software characteristics and myths · justify / comment*

**1(ii)** What is Rapid Application Development (RAD) Process Model? Under what circumstances, it is recommended. **[3 marks]**

*Unit 1 · Incremental model (and RAD) · explain*

**1(iii)** Explain software sizing in context of software Project Estimation. **[3 marks]**

*Unit 4 · Project estimation: FP/LOC-based effort and cost (COCOMO is outside syllabus) · explain*

**1(iv)** List the characteristics of a good SRS (Software Requirement Specification). **[3 marks]**

*Unit 2 · SRS document: characteristics and structure · explain*

**1(v)** What is the significance of Gantt Chart in Project Scheduling? **[3 marks]**

*Unit 4 · Project scheduling: timeline / Gantt charts, PERT/CPM, tracking, earned value · explain*

**1(vi)** Explain the use of Problem Partitioning in Software Design. **[3 marks]**

*Unit 3 · Design process and concepts: abstraction, modularity, information hiding, refinement · explain*

**1(vii)** What do you understand by Smoke Testing? List the activities involved in Smoke Testing Approach. **[3 marks]**

*Unit 6 · Unit, integration, regression/smoke, validation (alpha/beta), system testing · explain*

**1(viii)** What types of risks are likely to encounter as software is built? **[3 marks]**

*Unit 5 · Risk management: types, identification, projection, risk table, RMMM · explain*

**1(ix)** Define DRE (Defect Removal Efficiency). **[3 marks]**

*Unit 4 · Software measurement and metrics (LOC, quality metrics, DRE) · definition*

**1(x)** What do you understand by Project Metrics? List any two advantages of Project Metrics. **[3 marks]**

*Unit 4 · Software measurement and metrics (LOC, quality metrics, DRE) (related) · explain*

**1(xi)** What are umbrella activities? List any two umbrella activities. **[3 marks]**

*Unit 1 · Process framework, framework and umbrella activities · explain*

**1(xii)** Explain any two measures of software quality. **[2 marks]**

*Unit 4 · Software measurement and metrics (LOC, quality metrics, DRE) · explain*

### Section B

**2(a)** “Software Engineering is a layered technology.” What are these layers and state the significance of each layer? **[1+4 marks]**

*Unit 1 · Software engineering, layered approach, software characteristics and myths · explain*

**2(b)** List the generic process framework activities. **[5 marks]**

*Unit 1 · Process framework, framework and umbrella activities · explain*

**3** Draw a context Data Flow Diagram (DFD) and Level 1 DFD for Payroll Software. Also, develop Data Dictionary for the same. **[3+4+3 marks]**

*Unit 2 · DFDs, flow-oriented modelling, data dictionary · construct / design*

**4(a)** What is the significance of Abstraction in Software Design? Describe the two common abstraction mechanisms for software system design? **[2+2 marks]**

*Unit 3 · Design process and concepts: abstraction, modularity, information hiding, refinement · explain*

**4(b)** What do you understand by Structured Design Methodology (SDM)? Illustrate the steps involved in SDM with the help of an example. **[1+5 marks]**

*Unit 3 · Structure charts, transform / transaction mapping · explain*

**5(a)** Explain two different approaches to test a software? **[4 marks]**

*Unit 6 · Black-box testing: equivalence partitioning, boundary value analysis · explain*

**5(b)** Create a flow graph to find the cyclomatic complexity of the following code. Also show the no. of independent paths and regions:

```
Void sum()
  Input: Array of n integers
  Output: Sumeven and Sumodd
  Begin
    i = 1, Sumeven = 0 , Sumodd = 0
    while (i <= n)
    Begin
      if (a(i) % 2 == 0)
        Sumeven = Sumeven + 1
      else
        Sumodd = Sumodd + 1
      Endif
      i = i + 1
    Enddo
End
```

**[4+2 marks]**

*Unit 6 · White-box and basis path testing: flow graph, cyclomatic complexity, independent paths · numerical*

**6(a)** Illustrate and explain the determinants for Software Quality and Organizational Performance. **[4 marks]**

*Unit 4 · Software measurement and metrics (LOC, quality metrics, DRE) (related) · diagram*

**6(b)** Use the COCOMO II model to estimate the effort required to build software that produces 12 screens and 10 reports, and will require approximately 80 software components. Assume average complexity (screen-2, reports-5) and average developer/environment maturity as 13. Use the application composition model with object points. **[6 marks]**

*outside syllabus · COCOMO · numerical*

**Q7.** Differentiate among the followings (Attempt any four):

**7(a)** Alpha and Beta Testing **[2.5x4 marks]**

*Unit 6 · Unit, integration, regression/smoke, validation (alpha/beta), system testing · compare / differentiate · Printed 2.5x4 for Q7: attempt any four of the five parts, 2.5 marks each.*

**7(b)** Coupling and Cohesion **[2.5x4 marks]**

*Unit 3 · Functional independence: cohesion and coupling · compare / differentiate · Printed 2.5x4 for Q7: attempt any four of the five parts, 2.5 marks each.*

**7(c)** Direct and Indirect Measures of Software **[2.5x4 marks]**

*Unit 4 · Software measurement and metrics (LOC, quality metrics, DRE) · compare / differentiate · Printed 2.5x4 for Q7: attempt any four of the five parts, 2.5 marks each.*

**7(d)** Verification and Validation **[2.5x4 marks]**

*Unit 6 · Strategic approach to testing, verification vs validation, testing principles · compare / differentiate · Printed 2.5x4 for Q7: attempt any four of the five parts, 2.5 marks each.*

**7(e)** Analysis and Design model **[2.5x4 marks]**

*Unit 3 · Requirements to design, architectural design, design quality · compare / differentiate · Printed 2.5x4 for Q7: attempt any four of the five parts, 2.5 marks each.*

---

## 2015 · Sr. No. 853 · Set E · Software Engineering

| Field | Value |
|---|---|
| Course | B.Sc. (H) Computer Science |
| Semester | IV |
| Unique Paper Code | 234405 |
| Duration · Max marks | 3 Hours · 75 |
| Exam | Regular written end-semester exam |
| PDF | [bsc-4-sem-software-engineering-853-2015.pdf](bsc-4-sem-software-engineering-853-2015.pdf) |

**Instructions to candidates**

1. Write your Roll No. on the top immediately on receipt of this question paper.
2. The paper has two sections.
3. All questions in 'Section A' are compulsory.
4. Attempt any four questions from 'Section B'.

**Pattern:** Section A: Q1 compulsory, 12 short parts (eleven of 3 marks, one of 2) = 35 marks; Section B: attempt any 4 of Q2-Q7, 10 marks each = 40 marks; total 75.

> **Notes on this paper**
> - Q7 (10 marks) asks for any four of five differences; marks per part are not printed, so those five parts have null marks (2.5 each if equal).
> - Marks listed add up to 85 without Q7; with Q7's 10 marks the paper offers 95, of which a candidate answers 35 + 4 x 10 = 75.
> - 1(vi) (COCOMO II object points) is outside the current syllabus.

### Section A

**1(i)** Define Software Engineering. Why is it called Layered Technology ? **[3 marks]**

*Unit 1 · Software engineering, layered approach, software characteristics and myths · explain*

**1(ii)** What is Prototyping Process Model ? Under what circumstances, it is recommended. **[3 marks]**

*Unit 1 · Evolutionary models: prototyping, spiral · explain*

**1(iii)** “A high quality SRS (Software Requirement Specification) is a pre-requisite to a high quality software.” – Justify the statement. **[3 marks]**

*Unit 2 · SRS document: characteristics and structure · justify / comment*

**1(iv)** What is Requirement Process ? What is its work product ? **[3 marks]**

*Unit 2 · Requirements engineering: process, elicitation, functional vs non-functional · explain*

**1(v)** What are the various metrics for Software Quality ? Explain any one. **[3 marks]**

*Unit 4 · Software measurement and metrics (LOC, quality metrics, DRE) · explain*

**1(vi)** What is an ‘object point’ in the COCOMO II Model ? **[2 marks]**

*outside syllabus · COCOMO · definition*

**1(vii)** Explain the reactive and the proactive risk strategies to deal with software development risks. **[3 marks]**

*Unit 5 · Risk management: types, identification, projection, risk table, RMMM · explain*

**1(viii)** Explain any three levels of Cohesion. **[3 marks]**

*Unit 3 · Functional independence: cohesion and coupling · explain*

**1(ix)** What is Defect Removal Efficiency (DRE) ? How it is used to access the team’s ability to find errors, as they are passed to the next framework activity ? **[3 marks]**

*Unit 4 · Software measurement and metrics (LOC, quality metrics, DRE) · explain*

**1(x)** Briefly explain any three roles of an SQA (Software Quality Assurance) group. **[3 marks]**

*Unit 5 · Quality concepts, QC vs QA, SQA, reviews · explain*

**1(xi)** What is verification and validation ? Explain with reference to Software testing. **[3 marks]**

*Unit 6 · Strategic approach to testing, verification vs validation, testing principles · explain*

**1(xii)** What is Boundary Value Analysis (BVA) ? What are the guidelines to create BVA test cases ? **[3 marks]**

*Unit 6 · Black-box testing: equivalence partitioning, boundary value analysis · explain*

### Section B

**2(a)** What does the Capability Maturity Model Integration (CMMI) determine ? Explain its five capability levels. **[5 marks]**

*Unit 5 · Process assessment and improvement: CMMI, ISO 9001 · explain*

**2(b)** What are umbrella activities ? List any four umbrella activities. **[5 marks]**

*Unit 1 · Process framework, framework and umbrella activities · explain*

**Q3.** Assume that you have to build a software system that :

(i) allows students to submit their assignments,  
(ii) provides an environment to the teachers to evaluate them and  
(iii) generates the result with minimum input.

**3** Draw a context diagram and level 1 DFD of the above requirements of the system. **[10 marks]**

*Unit 2 · DFDs, flow-oriented modelling, data dictionary · construct / design*

**4(a)** Create a flow graph to find the cyclomatic complexity of the following code. Also show the no. of independent paths and regions :

```
long int factorial (int n)
{
    long int fact = 1;
    while (n > 1)
    {
        fact = fact * n;
        n --;
    }
    return fact;
}
```

**[6 marks]**

*Unit 6 · White-box and basis path testing: flow graph, cyclomatic complexity, independent paths · numerical*

**4(b)** Explain white box and black box testing methods: **[4 marks]**

*Unit 6 · Black-box testing: equivalence partitioning, boundary value analysis · explain*

**5(a)** Compute the Function Point value for a project with the following information domain characteristics :

| Measurement Parameters | Count | Weighing factors: Low | Weighing factors: Average | Weighing factors: High |
|---|---|---|---|---|
| Number of user inputs | 36 | 3 | 4 | 6 |
| Number of user outputs | 45 | 4 | 5 | 7 |
| Number of user inquiries | 48 | 3 | 6 | 9 |
| Number of files | 9 | 7 | 10 | 15 |
| Number of external interfaces | 6 | 5 | 7 | 10 |

Assume the measurement parameters equally divided among low, average and high complexity. Further, assume that the complexity adjustment value is 1.25.

**[6 marks]**

*Unit 4 · Function points: computing FP · numerical*

**Q5.** Compute the Function Point value for a project with the following information domain characteristics :

| Measurement Parameters | Count | Weighing factors: Low | Weighing factors: Average | Weighing factors: High |
|---|---|---|---|---|
| Number of user inputs | 36 | 3 | 4 | 6 |
| Number of user outputs | 45 | 4 | 5 | 7 |
| Number of user inquiries | 48 | 3 | 6 | 9 |
| Number of files | 9 | 7 | 10 | 15 |
| Number of external interfaces | 6 | 5 | 7 | 10 |

Assume the measurement parameters equally divided among low, average and high complexity. Further, assume that the complexity adjustment value is 1.25.

**5(b)** Determine the cost and efforts required for the above (Q5 (a)) software project. Assume the average productivity for the project is 5 FP/pm and the labor rate of Rs. 40,000 per month. **[4 marks]**

*Unit 4 · Project estimation: FP/LOC-based effort and cost (COCOMO is outside syllabus) · numerical*

**6(a)** State the significance of a Gantt chart for scheduling and monitoring a software project. **[5 marks]**

*Unit 4 · Project scheduling: timeline / Gantt charts, PERT/CPM, tracking, earned value · explain*

**6(b)** How does the consequences of a risk in a software project assessed ? **[5 marks]**

*Unit 5 · Risk management: types, identification, projection, risk table, RMMM · explain*

**Q7.** Write differences between the followings (Attempt any four) :

**7(i)** Error vs Defect **[10 marks]**

*Unit 4 · Software measurement and metrics (LOC, quality metrics, DRE) (related) · compare / differentiate · Q7 carries 10 marks in total for any four of the five parts; marks per part are not printed (2.5 each if equal).*

**7(ii)** Analysis and Design model **[10 marks]**

*Unit 3 · Requirements to design, architectural design, design quality · compare / differentiate · Q7 carries 10 marks in total for any four of the five parts; marks per part are not printed (2.5 each if equal).*

**7(iii)** Direct and Indirect measures of Software **[10 marks]**

*Unit 4 · Software measurement and metrics (LOC, quality metrics, DRE) · compare / differentiate · Q7 carries 10 marks in total for any four of the five parts; marks per part are not printed (2.5 each if equal).*

**7(iv)** Alpha and Beta testing **[10 marks]**

*Unit 6 · Unit, integration, regression/smoke, validation (alpha/beta), system testing · compare / differentiate · Q7 carries 10 marks in total for any four of the five parts; marks per part are not printed (2.5 each if equal).*

**7(v)** Top-down and Bottom-up Integration Testing **[10 marks]**

*Unit 6 · Unit, integration, regression/smoke, validation (alpha/beta), system testing · compare / differentiate · Q7 carries 10 marks in total for any four of the five parts; marks per part are not printed (2.5 each if equal).*

---

## 2015 · Sr. No. 2381 · Set F-4 · Software Engineering

| Field | Value |
|---|---|
| Course | B.Tech Computer Science |
| Semester | IV |
| Unique Paper Code | 2341402 |
| Duration · Max marks | 3 Hours · 75 |
| Exam | Regular written end-semester exam |
| PDF | [btech-4-sem-cs-software-engineering-2381-2015.pdf](btech-4-sem-cs-software-engineering-2381-2015.pdf) |

**Instructions to candidates**

1. Write your Roll No. on the top immediately on receipt of this question paper.
2. The paper has two sections.
3. All questions in 'Section A' are compulsory.
4. Attempt any four questions from 'Section B'.
5. Parts of a question must be answered together.

**Pattern:** Section A: Q1 compulsory, 12 short parts (eleven of 3 marks, one of 2) = 35 marks; Section B: attempt any 4 of Q2-Q7, 10 marks each = 40 marks; total 75.

> **Notes on this paper**
> - This is the B.Tech Computer Science paper (UPC 2341402), not the B.Sc. (Hons.) one; its questions closely follow the B.Sc. (H) papers of the same years.
> - Q6 (10 marks) has four 'differentiate' parts with no marks printed per part, so those parts have null marks (2.5 each if equal).
> - Marks listed add up to 85 without Q6; with Q6's 10 marks the paper offers 95, of which a candidate answers 35 + 4 x 10 = 75.
> - 7(b) (COCOMO II) is outside the current syllabus.

### Section A

**1(i)** Comment on the statement “Software does not wear out. Justify your answer by explaining bathtub failure curve for software. **[3 marks]**

*Unit 1 · Software engineering, layered approach, software characteristics and myths · justify / comment*

**1(ii)** Explain any three umbrella activities used in Software development Process. **[3 marks]**

*Unit 1 · Process framework, framework and umbrella activities · explain*

**1(iii)** What is the significance of creating a risk table ? **[2 marks]**

*Unit 5 · Risk management: types, identification, projection, risk table, RMMM · explain*

**1(iv)** What are disadvantages of waterfall model ? **[3 marks]**

*Unit 1 · Waterfall model (and V-model) · explain*

**1(v)** Explain any three agility principles. **[3 marks]**

*Unit 1 · Agile, Scrum, XP · explain*

**1(vi)** Differentiate between functional abstraction and data abstraction. **[3 marks]**

*Unit 3 · Design process and concepts: abstraction, modularity, information hiding, refinement · compare / differentiate*

**1(vii)** What are the factors effecting coupling ? **[3 marks]**

*Unit 3 · Functional independence: cohesion and coupling · explain*

**1(viii)** Differentiate between private and public metrics. **[3 marks]**

*Unit 4 · Software measurement and metrics (LOC, quality metrics, DRE) (related) · compare / differentiate*

**1(ix)** Explain any three components of an SRS ? **[3 marks]**

*Unit 2 · SRS document: characteristics and structure · explain*

**1(x)** Explain the drawbacks of both LOC and FP (Function Point) used as an estimation variables. **[3 marks]**

*Unit 4 · Project estimation: FP/LOC-based effort and cost (COCOMO is outside syllabus) · explain*

**1(xi)** Explain regression testing. **[3 marks]**

*Unit 6 · Unit, integration, regression/smoke, validation (alpha/beta), system testing · explain*

**1(xii)** What is risk exposure ? How is Risk Exposure determined ? **[3 marks]**

*Unit 5 · Risk management: types, identification, projection, risk table, RMMM · explain*

### Section B

**2(a)** Explain spiral model with suitable diagram suggested by Boehm. What is the significance of anchor point milestones ? **[5 marks]**

*Unit 1 · Evolutionary models: prototyping, spiral · diagram*

**2(b)** What are various generic process framework activities that are applicable to vast majority of software projects ? **[5 marks]**

*Unit 1 · Process framework, framework and umbrella activities · explain*

**Q3.** - The basic input is the weekly timesheet  
- The source for the input is a worker  
- The basic output is the paycheck  
- The sink for the output is also a worker  
- Procedure:  
    - In this system, first the employee’s record is retrieved, using the employee ID, which is contained in the timesheet.  
    - From the employee record, the rate of payment and overtime are obtained.  
    - These rates, and the regular and overtime hours are used to compute the pay.  
    - After the total pay is determined, taxes are deducted.  
    - To compute the tax deduction, information from the tax rate file is used.  
    - The amount of tax deducted is recorded in the employee and company records.  
    - Finally, the paycheck is issued for the net pay.  
    - The amount paid is also recorded in the company records.

**3** Create context level and level 1 DFD (Data Flow Diagram) and its associated data dictionary of a system that generates paycheck considering the following requirements : **[3+4+3 marks]**

*Unit 2 · DFDs, flow-oriented modelling, data dictionary · construct / design*

**4(a)** Create a flow graph to find the cyclomatic complexity of the following code. Also show all the independent paths and regions :

```
1.  Begin
2.      i = 0; n=4;
3.      while ( i < n-1) do
4.          j=i + 1;
5.          while (j <n) do
6.              if A[i]<A[j] then
7.                  swap(A[i], A[j]);
8.          end do;
9.          i=i+1;
10.     end do;
11. End
```

**[6 marks]**

*Unit 6 · White-box and basis path testing: flow graph, cyclomatic complexity, independent paths · numerical*

**4(b)** Explain how maintainability and integrity of the software are used as a measure of software quality. **[4 marks]**

*Unit 4 · Software measurement and metrics (LOC, quality metrics, DRE) · explain*

**5(a)** Compute Function Point value for a project with the following information domain characteristics :

| Measurement Parameters | Count | Weighing factors: Low | Weighing factors: Average | Weighing factors: High |
|---|---|---|---|---|
| Number of user inputs | 30 | 3 | 4 | 6 |
| Number of user outputs | 51 | 4 | 5 | 7 |
| Number of user inquiries | 24 | 3 | 4 | 6 |
| Number of files | 6 | 7 | 10 | 15 |
| Number of external interfaces | 3 | 5 | 7 | 10 |

Assume the measurement parameters equally divided among low, average and high complexity. Further, assume that the complexity adjustment value is 1.05.

**[6 marks]**

*Unit 4 · Function points: computing FP · numerical*

**5(b)** Explain the cost impact of the software defects using Defect Amplification model. **[4 marks]**

*Unit 5 · Quality concepts, QC vs QA, SQA, reviews (related) · explain*

**Q6.** Differentiate between the following :

**6(a)** Alpha testing and Beta Testing **[10 marks]**

*Unit 6 · Unit, integration, regression/smoke, validation (alpha/beta), system testing · compare / differentiate · Q6 carries 10 marks in total for all four parts; marks per part are not printed (2.5 each if equal).*

**6(b)** Cohesion and Coupling **[10 marks]**

*Unit 3 · Functional independence: cohesion and coupling · compare / differentiate · Q6 carries 10 marks in total for all four parts; marks per part are not printed (2.5 each if equal).*

**6(c)** Reactive and Proactive risk strategies **[10 marks]**

*Unit 5 · Risk management: types, identification, projection, risk table, RMMM · compare / differentiate · Q6 carries 10 marks in total for all four parts; marks per part are not printed (2.5 each if equal).*

**6(d)** Analysis and Design Model **[10 marks]**

*Unit 3 · Requirements to design, architectural design, design quality · compare / differentiate · Q6 carries 10 marks in total for all four parts; marks per part are not printed (2.5 each if equal).*

**7(a)** Define Unit Testing. Explain any three considerations of unit testing. **[4 marks]**

*Unit 6 · Unit, integration, regression/smoke, validation (alpha/beta), system testing · explain*

**7(b)** Use the COCOMO II model to estimate effort required to build software that produces 12 screens and 10 reports, and will require approximately 80 software components. Assume average complexity (screen-2, reports-5) and average developer/environment maturity as 13. Use the application composition model with object points. **[6 marks]**

*outside syllabus · COCOMO · numerical*

---

## 2014 · Sr. No. 6088 · Set D · Software Engineering (CSHT-410)

| Field | Value |
|---|---|
| Course | B.Sc. (H) Computer Science |
| Semester | IV |
| Unique Paper Code | 234405 |
| Duration · Max marks | 3 Hours · 75 |
| Exam | Regular written end-semester exam |
| PDF | [bsc-4-sem-software-engineering-6088-2014.pdf](bsc-4-sem-software-engineering-6088-2014.pdf) |

**Instructions to candidates**

1. Write your Roll No. on the top immediately on receipt of this question paper.
2. The paper has two sections.
3. All questions in 'Section A' are compulsory.
4. Attempt any four questions from 'Section B'.

**Pattern:** Section A: Q1 compulsory, 12 short parts (eleven of 3 marks, one of 2) = 35 marks; Section B: attempt any 4 of Q2-Q7, 10 marks each = 40 marks; total 75.

> **Notes on this paper**
> - Q6 (10 marks) asks for four short notes with no marks printed per note, so those parts have null marks (2.5 each if equal).
> - Marks listed add up to 85 without Q6; with Q6's 10 marks the paper offers 95, of which a candidate answers 35 + 4 x 10 = 75.
> - 5(a) (COCOMO II) is outside the current syllabus.

### Section A

**1(i)** ‘Software is developed or engineered but does not wear out’. Justify this statement. **[3 marks]**

*Unit 1 · Software engineering, layered approach, software characteristics and myths · justify / comment*

**1(ii)** Explain how the spiral model combines the iterative nature of prototyping and systematic aspects of the waterfall model. **[3 marks]**

*Unit 1 · Evolutionary models: prototyping, spiral · explain*

**1(iii)** What is SRS (Software Requirement Specification) ? **[2 marks]**

*Unit 2 · SRS document: characteristics and structure · definition*

**1(iv)** How does the coupling and cohesion affect the quality of the Software ? **[3 marks]**

*Unit 3 · Functional independence: cohesion and coupling · explain*

**1(v)** What is the difference between White Box and Black Box Testing ? **[3 marks]**

*Unit 6 · Black-box testing: equivalence partitioning, boundary value analysis · compare / differentiate*

**1(vi)** Explain the various steps taken in proactive risk strategy. **[3 marks]**

*Unit 5 · Risk management: types, identification, projection, risk table, RMMM · explain*

**1(vii)** What is the difference between measure, metric and indicator in context of the Software Project ? **[3 marks]**

*Unit 4 · Software measurement and metrics (LOC, quality metrics, DRE) · compare / differentiate*

**1(viii)** State the significance of a Gantt chart for scheduling and monitoring a software project. **[3 marks]**

*Unit 4 · Project scheduling: timeline / Gantt charts, PERT/CPM, tracking, earned value · explain*

**1(ix)** What is software quality control ? **[3 marks]**

*Unit 5 · Quality concepts, QC vs QA, SQA, reviews · definition*

**1(x)** What is the overall strategy for software testing ? **[3 marks]**

*Unit 6 · Strategic approach to testing, verification vs validation, testing principles · explain*

**1(xi)** What is the fundamental difference in activities of analysis and design phases of software process ? **[3 marks]**

*Unit 3 · Requirements to design, architectural design, design quality · compare / differentiate*

**1(xii)** Differentiate between Private and Public process metrics. **[3 marks]**

*Unit 4 · Software measurement and metrics (LOC, quality metrics, DRE) (related) · compare / differentiate*

### Section B

**2(a)** Software Engineering is a layered Technology. Explain it. **[5 marks]**

*Unit 1 · Software engineering, layered approach, software characteristics and myths · explain*

**Q2.** Consider a scenario for a Software Project A as follows - requirements are well understood, project scope is constrained but the market deadline for the entire project is tight.

**2(b)** Identify the process model best suited for this scenario. Give reasons. **[5 marks]**

*Unit 1 · Choosing / comparing process models for a scenario · case study*

**Q3.** Assume that you have to build an online admission system for your college.

**3** Draw a context diagram and level 1 DFD of the system. Also develop data dictionary for the same. **[10 marks]**

*Unit 2 · DFDs, flow-oriented modelling, data dictionary · construct / design*

**4(a)** Use the flow graph to find the cyclomatic complexity of the following code. Also show the no. of independent paths and regions :

```
Void F1()
        Input: array of n integers
        Output: esum and osum
    begin
      i=1, esum=0,osum=0
      while(i<=n)
      begin
        if(a(i)% 2==0)
          esum=esum+1
        else
          osum=osum+1
        end if
        i=i+1
      end do
    end
```

**[6 marks]**

*Unit 6 · White-box and basis path testing: flow graph, cyclomatic complexity, independent paths · numerical*

**4(b)** What is Software Requirement Analysis ? Explain the various steps involved in software requirement process. **[4 marks]**

*Unit 2 · Requirements engineering: process, elicitation, functional vs non-functional · explain*

**5(a)** Using the COCOMO II Model, estimate the effort required to build the software that produce the 10 screens, 14 reports and require 45 3GL components. Assume that the complexity is difficult with weights 3,8,10 respectively and the productivity rate is high 25. The % reuse of component is zero. **[5 marks]**

*outside syllabus · COCOMO · numerical*

**5(b)** What is Risk Mitigation, Monitoring and Management plan ? Explain Pareto 80-20 rule to Software Risk. **[5 marks]**

*Unit 5 · Risk management: types, identification, projection, risk table, RMMM · explain*

**Q6.** Write a short note on :

**6(i)** Need for SRS **[10 marks]**

*Unit 2 · SRS document: characteristics and structure · short note · Q6 carries 10 marks in total for all four short notes; marks per note are not printed (2.5 each if equal).*

**6(ii)** Alpha, Beta testing **[10 marks]**

*Unit 6 · Unit, integration, regression/smoke, validation (alpha/beta), system testing · short note · Q6 carries 10 marks in total for all four short notes; marks per note are not printed (2.5 each if equal).*

**6(iii)** Timeline charts **[10 marks]**

*Unit 4 · Project scheduling: timeline / Gantt charts, PERT/CPM, tracking, earned value · short note · Q6 carries 10 marks in total for all four short notes; marks per note are not printed (2.5 each if equal).*

**6(iv)** Functional cohesion **[10 marks]**

*Unit 3 · Functional independence: cohesion and coupling · short note · Q6 carries 10 marks in total for all four short notes; marks per note are not printed (2.5 each if equal).*

**7(a)** What are the different measures of Software Quality ? **[5 marks]**

*Unit 4 · Software measurement and metrics (LOC, quality metrics, DRE) · explain*

**7(b)** What is Software Quality Assurance (SQA) ? List the activities performed by SQA group. **[5 marks]**

*Unit 5 · Quality concepts, QC vs QA, SQA, reviews · explain*

---

## 2012 · Sr. No. 6619 · Set B · Paper 402 – Software Engineering

| Field | Value |
|---|---|
| Course | B.Sc. (H) Computer Science |
| Semester | IV |
| Admissions | Admissions of 2001 to 2010 |
| Unique Paper Code | not printed |
| Duration · Max marks | 3 Hours · 75 |
| Exam | Regular written end-semester exam |
| PDF | [bsc-4-sem-software-engineering-6619-2012.pdf](bsc-4-sem-software-engineering-6619-2012.pdf) |

**Instructions to candidates**

1. Write your Roll No. on the top immediately on receipt of this question paper.
2. Section A is compulsory.
3. Attempt any four questions from Section B.

**Pattern:** Section A: Q1-Q3 all compulsory (Q1 = 15 marks in 5 parts, Q2 and Q3 = 10 marks each) = 35 marks; Section B: attempt any 4 of Q4-Q9, 10 marks each = 40 marks; total 75.

> **Notes on this paper**
> - Old-scheme paper: the front page prints only the heading 'B.Sc. (H) Computer Science / IV Sem.', 'Paper 402 – Software Engineering' and '(Admissions of 2001 to 2010)'; no Unique Paper Code and no exam year are printed.
> - Section A has three compulsory questions (Q1-Q3), not one; Section B has six questions (Q4-Q9), of which any four are attempted.
> - Marks listed add up to 95 (35 + 6 x 10), of which a candidate answers 35 + 4 x 10 = 75.
> - Several parts are outside the current syllabus: software configuration management (3(b), 6(a)), software reliability (3(c)), component-based development (4(a)), team organizational paradigms (4(b)) and COCOMO II (5(a)).
> - The Q7 binary-search program contains printing errors (see the note on 7(a)); it is transcribed as printed.

### Section A

**1(a)** List any two important characteristics of Software ? **[2 marks]**

*Unit 1 · Software engineering, layered approach, software characteristics and myths · explain*

**1(b)** Which of the Incremental/Linear sequential Software Process Model is more effective and Why ? **[2 marks]**

*Unit 1 · Choosing / comparing process models for a scenario · compare / differentiate*

**1(c)** How the Fish-Bone Diagram helps in diagnosis of defects ? **[3 marks]**

*Unit 4 · Software measurement and metrics (LOC, quality metrics, DRE) (related) · explain*

**1(d)** What does the Capability Maturity Model (CMM) determine ? Explain the five process maturity levels defined by Software Engineering Institute ? **[4 marks]**

*Unit 5 · Process assessment and improvement: CMMI, ISO 9001 · explain*

**1(e)** What is a State Transition Diagram (STD) ? Draw STD for photocopier software. **[4 marks]**

*Unit 2 · Other analysis models: ER / data modelling, class-based, behavioural (related) · construct / design*

**2(a)** What do you understand by Risk Exposure? Explain how it can be computed. **[3 marks]**

*Unit 5 · Risk management: types, identification, projection, risk table, RMMM · explain*

**2(b)** What is the significance of Timeline Charts in Project Scheduling ? Give suitable example of a Timeline chart. **[4 marks]**

*Unit 4 · Project scheduling: timeline / Gantt charts, PERT/CPM, tracking, earned value · explain*

**2(c)** How structural partitioning can help to make software more maintainable ? **[3 marks]**

*Unit 3 · Design process and concepts: abstraction, modularity, information hiding, refinement (related) · explain*

**3(a)** What is Regression Testing? How it can be used for incremental Software development ? **[4 marks]**

*Unit 6 · Unit, integration, regression/smoke, validation (alpha/beta), system testing · explain*

**3(b)** How Status Reporting in Software Configuration Management plays a vital role in the success of large Software development project ? Describe in your own words. **[3 marks]**

*outside syllabus · Configuration management · explain*

**3(c)** What do you understand by the term Software Reliability ? How it is related to Software availability ? Explain. **[3 marks]**

*outside syllabus · Software reliability · explain*

### Section B

**4(a)** Describe the Component Based Development process model in detail. **[7 marks]**

*outside syllabus · Component-based development · explain*

**4(b)** What are the different "Organizational Paradigms" for Software Engineering teams? **[3 marks]**

*outside syllabus · Software team organization · explain*

**5(a)** Using COCOMO II Model, estimate the effort required to build a software that produces 14 screens, 12 reports and will require 85 3GL components. Assume that the complexity is difficult with weights as 3,8,10 respectively and the productivity rate is 13. The software is developed using component based development process model and hence 30% of the components are reused. **[5 marks]**

*outside syllabus · COCOMO · numerical*

**5(b)** How the RMMM plan contributes as an effective strategy for Risk Analysis activities. **[5 marks]**

*Unit 5 · Risk management: types, identification, projection, risk table, RMMM · explain*

**6(a)** What are the steps involved in Change Control Process for Software Configuration Management? **[5 marks]**

*outside syllabus · Configuration management · explain*

**6(b)** Define Equivalence Class Partitioning used in Software Testing. Describe the guidelines to create Equivalence Class Partitioning test cases. **[5 marks]**

*Unit 6 · Black-box testing: equivalence partitioning, boundary value analysis · explain*

**Q7.** Consider the following code:

```
void Binary (boolean found)
{
        int top, bott, mid, x;
        int a[20];
        boolean found=false;
        bott=0;
        top=size-1;
        mid=(top+bott)/2;
        if (a[mid]==x)
                found=true;
  else
                found=false
  while(bott<=top && ! found)
  {
                mid=top+bott)/2;
                if(a[mid]=x)
                        found=true;
                else
                        if(A[mid]<x)
                                bott=mid+1;
                        else
                                top=mid-1;
        } // end of while
        return found;
}//end of binary
```

**7(a)** Draw the Flow Graph for above program. **[5 marks]**

*Unit 6 · White-box and basis path testing: flow graph, cyclomatic complexity, independent paths · construct / design*

**7(b)** Find out the Cyclomatic Complexity and identify all independent paths. **[5 marks]**

*Unit 6 · White-box and basis path testing: flow graph, cyclomatic complexity, independent paths · numerical*

**Q8.** Assume that you are asked to build a Web Based Order Processing System for a Computer Store.

**8(a)** Develop an Entity/Relationship diagram that describe the data objects/relationships and attributes. **[5×2=10 marks]**

*Unit 2 · Other analysis models: ER / data modelling, class-based, behavioural (related) · construct / design · Printed (5×2=10) for Q8: 5 marks for each part.*

**8(b)** Develop a Context Level Model for the system. **[5×2=10 marks]**

*Unit 2 · DFDs, flow-oriented modelling, data dictionary · construct / design · Printed (5×2=10) for Q8: 5 marks for each part.*

**Q9.** Differentiate among the following:

**9(a)** Verification and Validation **[4×2.5= 10 marks]**

*Unit 6 · Strategic approach to testing, verification vs validation, testing principles · compare / differentiate · Printed (4×2.5= 10) for Q9: 2.5 marks for each part.*

**9(b)** Top Down and Bottom-Up approach **[4×2.5= 10 marks]**

*Unit 6 · Unit, integration, regression/smoke, validation (alpha/beta), system testing · compare / differentiate · Printed (4×2.5= 10) for Q9: 2.5 marks for each part.*

**9(c)** Alpha and Beta testing **[4×2.5= 10 marks]**

*Unit 6 · Unit, integration, regression/smoke, validation (alpha/beta), system testing · compare / differentiate · Printed (4×2.5= 10) for Q9: 2.5 marks for each part.*

**9(d)** Cohesion and Coupling **[4×2.5= 10 marks]**

*Unit 3 · Functional independence: cohesion and coupling · compare / differentiate · Printed (4×2.5= 10) for Q9: 2.5 marks for each part.*

---

Built 2026-12-04 with `sem 5/tracker/render_banks.py` from the clghub PYQ dataset, checked against the scans.

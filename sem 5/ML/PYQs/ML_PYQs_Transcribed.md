# Machine Learning: Previous Year Question Papers (Transcribed)

> **Update (2026-12-01).** Added the **2025 B.A. (Prog.) Semester V paper** (Sr. No. 2336, UPC 2342203502) at the end, just before the topic analysis. It is the only paper so far set on the current UGCF Machine Learning syllabus. The topic analysis below does not include it. For every question sorted by syllabus unit, with year, marks, Sr. No. and repeats, see [ML_PYQ_Question_Bank.md](ML_PYQ_Question_Bank.md).

B.Sc. (Hons.) Computer Science, Semester VI, University of Delhi
Unique Paper Code: **32347607** (all years)

Transcribed from the scanned PDFs in this folder. Text is kept as close to verbatim as possible, original typos included. `[...]` marks text cut off in the source scan itself. Figures are described in square brackets.

> **Important note on the "2025" file.** `bsc-6-sem-computer-science-machine-learning-3143-2025.pdf` is the **same paper as the 2024 one**: same Sr. No. 3143 (set H), same UPC 32347607, same "Admissions of 2019, 2020 & 2021" header, and every question is word-for-word identical. It has no Hindi text. It is an old-syllabus (LOCF, DSE) paper, **not** a paper set under the current NEP/UGCF DSC-17 syllabus. It appears once below, under "2024 / 2025". In the analysis it still gets extra weight, because it is the most recent paper available and it appears in both files.

---

## 2019 (Sr. No. 2645, B.Sc. (Hons.) CS: DSE-3)

**Duration:** 3 Hours | **Maximum Marks:** 75

**Instructions:** Section A is compulsory. Attempt any 4 questions from Section B. Use of scientific calculator is allowed.
(Section A = 35 marks; Section B = 4 x 10 = 40 marks)

### Section A (Compulsory)

**1. (a)** For a classification problem to classify 250 training instances into two classes TRUE and FALSE, the prediction pattern of a classifier is shown below:
1. 120 TRUE class instances classified as TRUE
2. 85 TRUE class instances classified as FALSE
3. 25 FALSE class instances classified as TRUE
4. 20 FALSE class instances classified as FALSE

Find the accuracy of this classifier. **(4)**

**(b)** State Naive Bayes theorem. **(2)**

**(c)** List and explain *three* applications of machine learning. **(3)**

**(d)** Why can't linear regression be used for classification? Explain with the help of an example. **(3)**

**(e)** Write the expression for cost function of logistic regression and explain it. **(3)**

**(f)** What do you mean by polynomial regression? Explain it with an example. **(3)**

**(g)** How does single layer perceptron function? **(3)**

**(h)** Draw the diagram of a neural network required to handle five class problems. **(3)**

**(i)** What do you mean by reinforcement learning? Give an example. **(3)**

**(j)** Give an expression of binary sigmoidal activation function and obtain first derivative of the function. **(3)**

**(k)** The sales of a company (in million rupees) for each year are shown in the table below: **(5)**

| x (year) | y (sales) |
|---|---|
| 2005 | 12 |
| 2006 | 19 |
| 2007 | 29 |
| 2008 | 37 |
| 2009 | 45 |
| 2010 | 49 |

(a) Find the least square regression line y = ax + b.
(b) Use the least squares regression line as a model to estimate the sales of the company in 2013.

### Section B

**2.** Using Naive Bayes classification rule for the following training data, predict whether an old student having high income and excellent credit rating will buy a computer or not. **(10)**

| Id | Age | Income | Student | Credit Rating | Buys Computer |
|---|---|---|---|---|---|
| 1 | Young | High | No | Fair | No |
| 2 | Young | High | No | Excellent | No |
| 3 | Middle | High | No | Fair | Yes |
| 4 | Old | Medium | No | Fair | Yes |
| 5 | Old | Low | Yes | Fair | Yes |
| 6 | Old | Low | Yes | Excellent | No |
| 7 | Middle | Low | Yes | Excellent | Yes |
| 8 | Young | Medium | No | Fair | No |
| 9 | Young | Low | Yes | Fair | Yes |
| 10 | Old | Medium | Yes | Fair | Yes |
| 11 | Young | Medium | Yes | Excellent | Yes |
| 12 | Middle | Medium | No | Excellent | Yes |
| 13 | Middle | High | Yes | Fair | Yes |
| 14 | Old | Medium | No | Excellent | No |

**3. (a)** What is over-fitting in logistic regression? How can this problem be resolved? **(6)**

**(b)** Discuss the classification of Machine Learning algorithms. **(4)**

**4. (a)** Find the linear regression coefficients using gradient descent method for the following dataset when learning rate = 0.1. Carry out the process for 2 iterations. **(5)**

| X | Y |
|---|---|
| 0 | 2 |
| 1 | 3 |
| 2 | 5 |
| 3 | 4 |
| 4 | 6 |

**(b)** Explain how can logistic regression be used for solving more than two class problems? **(5)**

**5. (a)** What is the cost function for linear regression? Derive least square estimation of the coefficients? **(5)**

**(b)** Explain *two* methods of updating weights for a single layer perceptron. **(5)**

**6. (a)** Explain the gradient descent method for obtaining the parameters of Logistic regression. **(6)**

**(b)** Differentiate between Linear regression and Logistic regression. **(4)**

**7. (a)** Explain Back-propagation algorithm for multilayer perceptron. **(6)**

**(b)** Write the truth table of OR operation and solve it using single layer perceptron. **(4)**

---

## 2021 (Online Open-Book Exam, B.Sc. (H) CS DSE-3, Year of Admission 2015-2018)

**Duration:** 3 Hours | **Maximum Marks:** 75

**Instructions:** Attempt any **FOUR** questions. All questions carry **equal** marks. The complete answer to a question **MUST** be uploaded as a single **PDF** file.
(6 questions, attempt 4, so 18.75 marks each. No sub-part marks are printed.)

**1.**
- A classification model performs with a high accuracy on training data but generalizes poorly to new instances. Identify the problem and illustrate it with the help of a suitable figure. Enumerate three possible solutions to this problem.
- Indicate whether each scenario given below is a classification or regression problem. Justify your answer in each case.
  - A Company wants to launch a new product and wishes to know whether the product will be successful in the market. For this purpose, data of 20 similar products is collected that were previously launched. For each product marketing budget, price of other products in competition, whether that product was successful, its price, and five other variables were collected.
  - Government is interested in predicting the % change in the USD/INR. Weekly data for the whole year of 2017 was collected. For each week, the % change happened in the USD/INR, the % change in the US market, the % change in the Indian market, and two other variables were studied.
  - A data set relates to top 500 companies in the world. The dataset consists of profit, number of employees, industry and salary of the CEO. The problem is to identify and understand factors which affect the salary of the CEO of the company.
  - A music company wants to predict the number of copies of a music album to be sold depending on the popularity rating of the singer, success index of his previous albums and two other variables.
  - A model to identify animal type (mammal vs non-mammal) in images from the animal encyclopaedia.

**2.**
- Design a neural network of one variable for the boolean function NOT. Show that the function is responding correctly with appropriate weight and bias.
- Give an example of a function, say f, which cannot be implemented using a single perceptron. Suggest a suitable neural network model that can implement the function f.
- Calculate the output y of a three inputs neuron with bias. The input feature vector is (x1, x2, x3) = (0.8, 0.6, 0.4) and weight values are [w1, w2, w3, b] = [0.2, 0.1, -0.3, 0.35]. Use binary Sigmoid function as activation function.

**3.** Given below is the data of five students who took a proficiency test as well as language course.

| S. No. | Marks in proficiency test | Marks in language course |
|---|---|---|
| 1 | 95 | 85 |
| 2 | 85 | 95 |
| 3 | 80 | 70 |
| 4 | 70 | 65 |
| 5 | 60 | 70 |

- Use the least square approximation to estimate the linear equation that best predicts language course performance, based on proficiency test scores?
- Compute the sum of squared error (SSE) using the estimated model.
- If a student scored 80 on the proficiency test, what marks would we expect her to obtain in the language course?

**4.** Consider the dataset given below, which categorizes an article either as Technical (Class 1) or Non-Technical (Class 0) based on the time spent in reading (in Hours) and the number of sentences (in multiples of 1000) in that article.

| Time (Hours) | Sentences (In multiples of 1000) | Article Type |
|---|---|---|
| 2.7 | 2.5 | 0 |
| 3 | 3 | 0 |
| 5.9 | 2.2 | 1 |
| 7.7 | 3.5 | 1 |

- Using the above data, build a logistic regression model to predict the class of an article using gradient descent method. Assume *learning rate* = 0.3. Further, in the first iteration the value of the coefficients is 0, and the bias is 1. Use two iterations of the gradient descent process to learn the model parameters.
- Compute the error in prediction.
- Use the above model to predict the article type of an article which requires **6.2 hours** of reading time and contains **3100 sentences**.

**5.** What is the assumption of the Naive Bayes classifier? What are the advantages of the assumption? Consider the following table of ten conditions, with the attribute purchase home as the class label. Assume that the loan amount to be paid follows a normal distribution.

| S. No. | PhD Student | Marital status | Loan amount to be paid | Output class (purchase home) |
|---|---|---|---|---|
| 1 | Yes | Single | 125K | No |
| 2 | No | Married | 100K | No |
| 3 | No | Single | 70K | No |
| 4 | Yes | Married | 120K | No |
| 5 | No | Divorced | 95K | Yes |
| 6 | No | Married | 60K | No |
| 7 | Yes | Divorced | 220K | No |
| 8 | No | Single | 85K | Yes |
| 9 | No | Married | 75K | No |
| 10 | No | Single | 90k | yes |

- Obtain a Naive Bayes classifier using the above table. Show all the prior and the conditional probabilities required to compute the posterior probabilities.
- Use the Naive Bayes classifier obtained above to predict the class label purchase home for a given new instance: (**PhD student = No, marital status = Married, Loan to be paid = 120K**).

**6.**
- Suppose 10000 patients get tested for flu; out of them, 9000 are actually healthy and 1000 are actually sick. For the sick people, a test was positive for 620 and negative for 380. For healthy people, the same test was positive for 180 and negative for 8820. Construct a confusion matrix for the data and compute the True Positivity Rate (TPR), False Positivity Rate (FPR), Specificity, Sensitivity and Accuracy of the test.
- In each case, indicate whether the root mean squared error is a good performance measure and justify your answer:
  - binary classification problems
  - multiclass classification problems
- List out and briefly explain the representation power of feedforward networks.

---

## 2022 (Sr. No. 1262, Set A, B.Sc. (Hons.) CS (LOCF), Admission of 2019)

**Duration:** 3 Hours | **Maximum Marks:** 75

**Instructions:** Section A is compulsory. Attempt any 4 (four) questions from Section B. Use of scientific calculator is allowed.
(Section A = 35 marks; Section B = 4 x 10 = 40 marks)

> The right edge of page 2 is cut off in the source scan itself, so the marks for 1(iii)-(vii) and a few words are missing. By the 35-mark total, each is most likely (5). Text recovered from the matching 2021 question is given in *italics in brackets*.

### Section A

**1. (i)** Distinguish between supervised learning and unsupervised learning. Illustrate with an example. **(5)**

**(ii)** Define Concept Learning. How the concept learning can be viewed as the task of searching? **(5)**

**(iii)** Calculate the output y of a single layer neura[l network] with three input neuron and one output ne[uron. The] input feature vector is (x1, x2, x3) = (0.8 [...] and weight values are [w1, w2, w3] = [0.2, [...] and bias = 0.35. Use binary Sigmoid fu[nction as] activation function. **[(5)]**
*[Very likely the same numbers as 2021 Q2: (0.8, 0.6, 0.4) and [0.2, 0.1, -0.3].]*

**(iv)** Distinguish between overfitting and underfitti[ng. How] it can affect model generalization? **[(5)]**

**(v)** Using an example discuss how new featu[res can] be constructed by forming Cartesian produc[t of] existing features. What are the implications [of this] approach? **[(5)]**

**(vi)** Suppose that the probability of five events are P(first) = 0.5 and P(second) = P(third) = P(fourth) = P(fifth) = 0.125. Calculate its entropy. **[(5)]**

**(vii)** Use K-means clustering to cluster the following [data] into two groups:

{2, 4, 10, 12, 3, 20, 30, 11, 25}

Assume cluster centroid are m1=2 and m2=4. [The] distance function used is Euclidean distance. **[(5)]**

### Section B

**2. (i)** Find the least square regression line for the given dataset using the normal equation method. Show computation at each step. **(4)**

| x1 | x2 | y |
|---|---|---|
| 1 | 9 | 14 |
| 2 | 1 | 7 |
| 3 | 2 | 12 |
| 4 | 3 | 16 |
| 5 | 4 | 20 |

**(ii)** Consider the dataset given below having two input variables x1, x2 and one output variable y. Update the coefficients θ0, θ1 and θ2 using gradient descent for the logistic regression model. Assume the learning rate = 0.3 and the initial values of coefficients as θ0 = -0.5, θ1 = 1, and θ2 = -1. Perform one iteration of gradient descent. **(6)**

| x1 | 1 | 3 | 8 | 6 |
|---|---|---|---|---|
| x2 | 2 | 5 | 3 | 2 |
| y | 0 | 0 | 1 | 1 |

**3. (i)** State Bayes Theorem. **(2)**

**(ii)** Consider the training data in the following table where Play is a class attribute.

| Humidity | Sunny | Wind | Play |
|---|---|---|---|
| L | N | S | N |
| H | N | W | Y |
| H | N | W | N |
| H | Y | S | Y |
| H | N | W | Y |
| L | Y | S | N |

Build a Naive Bayes Classifier using the above data. Estimate the class label for day (Humidity=L, Sunny=N, Wind=W) using the above classifier. **(8)**

**4. (i)** Differentiate between Standard and Stochastic Gradient Descent. **(4)**

**(ii)** Identify the first splitting attribute for decision tree with the following dataset using ID3 algorithm: **(6)**

| Field | Experience | Hired |
|---|---|---|
| IT | Coding | No |
| IT | Coding | No |
| IT | Administration | Yes |
| IT | Administration | Yes |
| Business | Coding | Yes |
| Business | Coding | Yes |
| Business | Administration | No |
| Business | Administration | No |

**5.** Consider the following neural network with initial weights, biases, and training input / outputs as mentioned.

[Figure: 2-2-2 feed-forward network. Inputs i1 (value 0.05) and i2 (value 0.10); hidden nodes h1, h2; outputs o1 (target 0.01) and o2 (target 0.99).
Input to hidden weights: i1->h1 = 0.15, i1->h2 = 0.20, i2->h1 = 0.25, i2->h2 = 0.30.
Hidden to output weights: h1->o1 = 0.40, h1->o2 = 0.45, h2->o1 = 0.50, h2->o2 = 0.55.
Bias unit b1 = 0.35 feeding h1 and h2; bias unit b2 = 0.60 feeding o1 and o2.]
*(This is the standard Matt Mazur backprop example. Weights are read from the figure as labelled.)*

Given the inputs i1 = 0.05, i2 = 0.10, determine the values of output nodes o1 and o2. Also calculate the prediction error E_total if the actual output values o1 and o2 are 0.01 and 0.99 respectively. Use Sigmoid as the activation function for the hidden as well as the output layers. **(10)**

**6. (i)** What is the difference between K-means clustering and K-Nearest Neighbor classifier? **(4)**

**(ii)** Discuss steps used by Principal Component Analysis to extract important features. **(6)**

**7. (i)** Given the set of values X = (3, 9, 11, 5, 2)^T and Y = (1, 8, 11, 4, 3)^T. Evaluate the regression coefficients using ordinary least square method. **(4)**

**(ii)** Assume a total of 1,000 patients are tested for influenza; 900 are found to be healthy, while 100 are found to be sick. A test resulted in 60 being positive and 40 being negative for the sick persons. The same test was positive for 120 and negative for 780 in healthy adults. Construct a confusion matrix for the data and determine precision and recall. **(6)**

**8. (i)** What is regularization? What is the effect of the following on the model? **(4)**
- (a) The regularization parameter (λ) is zero
- (b) The regularization parameter (λ) is very large

**(ii)** State the mathematical formulation of the SVM problem. Give an outline of the method used for solving the classification problem using SVM. **(6)**

---

## 2023 (Sr. No. 4835, Set E, B.Sc. (Hons.) CS (LOCF), Admission of 2019)

**Duration:** 3 Hours | **Maximum Marks:** 75

**Instructions:** Section A is compulsory. Attempt any four questions from Section B. Use of scientific calculator is allowed.
(Section A = 35 marks; Section B = 4 x 10 = 40 marks)

### Section A (Compulsory)

**1. (a)** Explain the cost function of logistic regression. **(3)**

**(b)** Give a formula for the binary sigmoid activation function. Also obtain the first derivative of this function. **(3)**

**(c)** What is K-means clustering algorithm used for? **(3)**

**(d)** Explain two applications of machine learning. **(3)**

**(e)** Consider the following data. Find the information gain if A2 is selected as the root of the decision tree. **(6)**

| A1 | A2 | A3 | Class |
|---|---|---|---|
| True | Hot | High | No |
| True | Hot | High | No |
| False | Hot | High | Yes |
| False | Cool | Normal | Yes |
| False | Cool | Normal | Yes |
| True | Cool | High | No |
| True | Hot | High | No |
| True | Hot | Normal | Yes |
| False | Cool | Normal | Yes |
| False | Cool | High | Yes |

**(f)** Can a single layer perceptron solve the XOR problems? Justify your answer. **(3)**

**(g)** Find the line of best fit using least square regression method, given the following data: **(4)**

| x | y |
|---|---|
| 2 | 6 |
| 6 | 13 |
| 10 | 28 |
| 12 | 30 |

Predict the value of y for the test data x = 11.

**(h)** Given two situations: **(4)**
- (i) A publishing house wants to predict the number of copies of a book would be sold. They want to use the popularity rating of the author, success index of her/his previous books and one other variable.
- (ii) Based on the blood test reports, a researcher builds a model to identify the type of diabetes (type 1, type 2, gestational diabetes) that a patient has.

Identify each of these situations as a classification problem or a regression problem. Justify your answer.

**(i)** Consider the Confusion matrix given below: **(6)**

| | | Actual: True | Actual: False |
|---|---|---|---|
| **Predicted Values** | True | 10 | 11 |
| | False | 4 | 20 |

Compute: (i) Accuracy (ii) Precision (iii) Recall

### Section B

**2. (a)** Differentiate between supervised, unsupervised and reinforcement learning. **(6)**

**(b)** Using a diagram, depict the following scenarios for a machine learning model: **(4)**
- (i) High variance, low bias
- (ii) Low variance, high bias

**3. (a)** It is found that a classification model performs with a high accuracy on training data, but with new instances, it generalizes poorly. What could be the problem in this model? Explain using a suitable diagram. Give two possible solutions to this problem. **(6)**

**(b)** Define and elaborate the terms: **(4)**
- (i) Hypothesis space
- (ii) Inductive bias

**4. (a)** Apply the K-nearest neighbor algorithm on the following dataset: **(4)**

| a | b | Class |
|---|---|---|
| 7 | 7 | False |
| 7 | 4 | False |
| 3 | 4 | True |
| 1 | 4 | True |

Predict the class for X (a = 3, b = 7). Assume K = 3 (Use Euclidean distance to compute the distance)

**(b)** What is the disadvantage of the filter approach for feature selection?
List the steps for feature selection using Principal Component Analysis (PCA). **(6)**

**5. (a)** Design a neural network for the Boolean function AND (for two variables) with the help of a neat diagram. **(4)**

**(b)** Explain the back-propagation algorithm for a multilayer perceptron. **(6)**

**6. (a)** What do you understand by the following terms w.r.t. Support Vector Machine (SVM) learning algorithm? **(4)**
- (i) Support vectors
- (ii) Marginal distance

**(b)** For the following data, apply one iteration of K-means clustering to partition the data in 2 clusters. Assume points C1 = (1,2,3) and C2 = (3,4,5) as the initial cluster centers. Show the generated clusters and cluster centers after the first iteration. (Use Manhattan distance to compute the distance). **(6)**

| A | B | C |
|---|---|---|
| 1 | 2 | 2 |
| 2 | 4 | 1 |
| 2 | 3 | 1 |
| 6 | 3 | 8 |
| 5 | 2 | 9 |
| 1 | 4 | 3 |

**7. (a)** What is the basic assumption of a Naive Bayes classifier? **(2)**

**(b)** Consider the following training data set for car theft: **(8)**

| Sample No. | Color | Type | Origin | Stolen? |
|---|---|---|---|---|
| 1 | Red | Sports | Domestic | Yes |
| 2 | Red | Sports | Domestic | No |
| 3 | Red | Sports | Domestic | Yes |
| 4 | Yellow | Sports | Domestic | No |
| 5 | Yellow | Sports | Imported | Yes |
| 6 | Yellow | SUV | Imported | No |
| 7 | Yellow | SUV | Imported | Yes |
| 8 | Yellow | SUV | Domestic | No |
| 9 | Red | SUV | Imported | No |
| 10 | Red | Sports | Imported | Yes |

Use the Naive Bayes classification rule to classify a Red Domestic SUV.

**8. (a)** Consider the following linear regression problem: **(6)**

| x | 1 | 2 | 4 | 3 | 5 |
|---|---|---|---|---|---|
| y | 1 | 3 | 3 | 2 | 5 |

Given the initial values of θ1, θ2 as 0.5, 0.5 and learning rate as 0.1. Compute the next set of values for regression coefficients, using gradient descent method.

**(b)** Answer the following for 5-fold cross validation on a training data set of 45 tuples: **(4)**
- (i) How many rounds of learning will be performed?
- (ii) State the size of the training and testing set for each round of learning.
- (iii) How would the accuracy of the classifier be calculated in 5-fold cross validation?

---

## 2024 / 2025 (Sr. No. 3143, Set H, B.Sc. (H) CS, Admissions of 2019, 2020 & 2021)

> Both `...-3143-2024.pdf` and `...-3143-2025.pdf` contain this exact paper (12 printed pages, English only).

**Duration:** 3 Hours | **Maximum Marks:** 75

**Instructions:** Section A is compulsory. Attempt any 4 questions from Section B. Use of scientific calculator is allowed.
(Section A = 7 x 5 = 35 marks; Section B = 4 x 10 = 40 marks)

### Section A (Compulsory)

**1. (a)** Consider a scenario where 6000 patients are tested for Covid positive. Out of which 5000 are actually Covid negative and 1000 are actually Covid positive. For covid positive patients the test however gave positive indication for 700 only and for covid negative patients, the test gave positive indication for 200 patients. Construct a confusion matrix for above scenario and find the values of True Positive Rate (TPR), False Positive Rate (FPR), Specificity, Sensitivity metrics. **(5)**

**(b)** Answer the following: **(5)**
- (i) What is the impact of small dataset with respect to large number of features?
- (ii) For the given values theta_0=0.2, theta_1=0.1, and theta_2=0.1; predict values of dependent variable y for all instances of independent variables x1 and x2 as given in following data table using linear regression. Also predict mean squared error.

| x1 | x2 | y |
|---|---|---|
| 1 | 2 | 3 |
| 2 | 4 | 5 |
| 3 | 8 | 9 |
| 2 | 1 | 1.5 |

**(c)** Cluster the following set of data objects in two clusters by applying one iteration of k-means algorithm. Treat objects 2 and 5 as initial cluster centres. Use Euclidean distance as the distance metric. Determine updated cluster centre coordinates. **(5)**

| Object Number | X-coordinate | Y-coordinate |
|---|---|---|
| 1 | 2 | 4 |
| 2 | 4 | 6 |
| 3 | 6 | 8 |
| 4 | 10 | 4 |
| 5 | 12 | 4 |

**(d)** Differentiate between linear regression and polynomial regression. Derive the gradient descent algorithm to find the unknown parameters in multivariate linear regression. **(5)**

**(e)** How PCA (Principal Component Analysis) algorithm helps in dimension reduction in machine learning? Write the steps of PCA algorithm. **(5)**

**(f)** What is regularization? Write equations of cost function for regularized linear and regularized logistic regression. What will be the effect on model when the regularization parameter is set to zero? **(5)**

**(g)** Consider the following dataset with 8 training instances. Use k-NN algorithm (for k=3) to determine the 'Result' status for a new test instance with values CGPA = 7.6, Assessment = 60 and Project Points = 7. **(5)**

| S.No. | CGPA | Assessment | Project Points | Result |
|---|---|---|---|---|
| 1 | 9.2 | 85 | 8 | Pass |
| 2 | 8 | 80 | 7 | Pass |
| 3 | 8.5 | 81 | 8 | Pass |
| 4 | 6 | 45 | 5 | Fail |
| 5 | 6.5 | 50 | 4 | Fail |
| 6 | 8.2 | 72 | 7 | Pass |
| 7 | 5.8 | 38 | 5 | Fail |
| 8 | 8.9 | 91 | 9 | Pass |

### Section B

**2. (a)** Consider two features in a dataset and their possible values as shown below: **(4)**
- Income: values (medium, low, high, very high)
- Status: values (SO, AO, Clerk)

Answer the following questions:
- (i) Using Cartesian product on above feature set, construct a new feature and generate its possible values list.
- (ii) State one advantage and one disadvantage of above approach for feature construction.

**(b)** For the given set of points, identify clusters using complete linkage in agglomerative clustering. Use Euclidean distance to calculate the distance between two points. **(6)**

| Points | X coordinate | Y coordinate |
|---|---|---|
| P1 | 1 | 1 |
| P2 | 1.5 | 1.5 |
| P3 | 5 | 5 |
| P4 | 3 | 4 |

**3. (a)** Consider the following two dimensional space with some data points such that circle points represent positive class points and triangular points represent negative class points separated by a decision boundary as shown. **(5)**

[Figure: 2-D scatter plot, x-axis 0 to 6, y-axis 0 to 4.5.
Circles (positive class): (0.5, 4), (1.5, 3), (2, 3), (1, 2).
Triangles (negative class): (3, 2.5), (3.5, 1.5), (5, 3).
A straight decision boundary runs from about (1.65, 0) up to about (3.6, 4.5), with the circles to its left and the triangles to its right.]

Answer the following questions:
- (i) Identify support vectors, (with respect to SVM classifier applied on above data)
- (ii) Draw marginal planes, (with respect to SVM classifier applied on above data)
- (iii) Define Marginal Distance in SVM algorithm.

**(b)** Construct neural network for a two input NOR gate using truth table. Show diagram for your generated neural network model with weights. **(5)**

**4. (a)** Apply Naive Bayesian Classifier to Predict whether a car is stolen or not with features {Color:RED, Origin:Domestic, Typer:SUV} based on given dataset. **(5)**

| Color | Type | Origin | Stolen |
|---|---|---|---|
| RED | SPORTS | DOMESTIC | YES |
| RED | SPORTS | DOMESTIC | NO |
| RED | SPORTS | DOMESTIC | YES |
| YELLOW | SPORTS | DOMESTIC | NO |
| YELLOW | SPORTS | IMPORTED | YES |
| YELLOW | SUV | IMPORTED | NO |
| YELLOW | SUV | IMPORTED | YES |
| YELLOW | SUV | DOMESTIC | NO |
| RED | SUV | IMPORTED | NO |
| RED | SPORTS | IMPORTED | YES |

**(b)** Differentiate between hold out method, leave one out method and k-fold method for cross-validation. Which of the above methods has low bias and high variance. Justify. **(5)**

**5. (a)** Using the data given below, build a logistic regression model to predict whether a student is pass or fail based on exam score using gradient descent algorithm. Assume initial values for model parameters (thetas) as 0 and learning rate as 0.3. Use one iterations of gradient descent algorithm to update the model parameters. **(6)**

| Exam Score (x) | Pass/Fail (y) |
|---|---|
| 50 | 0 |
| 55 | 0 |
| 60 | 0 |
| 65 | 1 |
| 70 | 1 |
| 75 | 1 |
| 80 | 1 |
| 85 | 1 |
| 90 | 1 |
| 95 | 1 |

**(b)** Using least squares method, learn the regression coefficients for the data given below. Also predict the value of y for x=12 using your learned coefficients. **(4)**

| X | Y |
|---|---|
| 2 | 21 |
| 4 | 27 |
| 6 | 29 |
| 8 | 64 |
| 10 | 86 |

**6. (a)** [Figure: 2-2-2 feed-forward network. Inputs x1, x2; hidden h1, h2; outputs y1, y2.
Input to hidden: x1->h1 w1=0.1, x1->h2 w2=0.2, x2->h1 w3=0.3, x2->h2 w4=0.4.
Hidden to output (labels exactly as printed, reusing the names w2-w4): h1->y1 w4=0.4, h1->y2 w2=0.2, h2->y1 w3=0.3, h2->y2 w4=0.4.]

For given input values of x1 and x2 as 0.3 and 0.5 respectively, determine the values of output nodes y1 and y2. Use bias b1=0.5 and b2=0.5. Use sigmoid as the activation function for hidden as well as output layer. **(7)**

**(b)** Explain the effect of following factors in achieving model convergence with respect to gradient descent algorithm. **(3)**
- Learning rate is too small.
- Learning rate is too large.

**7. (a)** Consider following training data for 5 persons. For binary classification of a person as sick or not sick create a decision tree model. Show all the steps. **(8)**

| Person No | A1 | A2 | A3 | Class |
|---|---|---|---|---|
| 1 | Yes | Yes | Yes | Not Sick |
| 2 | Yes | No | Yes | Sick |
| 3 | No | No | Yes | Sick |
| 4 | No | Yes | Yes | Not Sick |
| 5 | No | Yes | No | Sick |

**(b)** Consider the expected and predicted outcomes of a machine learning classifier on a data set containing 7 observations. Calculate the performance of the classifier using Jaccard Index metric. **(2)**

| Y expected | 0 | 0 | 0 | 0 | 1 | 1 | 1 |
|---|---|---|---|---|---|---|---|
| **Y predicted** | 1 | 0 | 0 | 1 | 0 | 1 | 0 |

---

## 2025 · Sr. No. 2336 · Set I · Machine Learning 🆕

| Field | Value |
|---|---|
| Course | B.A. (Prog.) |
| Semester | V |
| Unique Paper Code | 2342203502 |
| Duration · Max marks | 3 Hours · 90 |
| Exam | Regular written end-semester exam |
| PDF | [ba-5-sem-machine-learning-2336-2025.pdf](ba-5-sem-machine-learning-2336-2025.pdf) |

**Instructions to candidates**

1. Write your Roll No. on the top immediately on receipt of this question paper.
2. Section A is compulsory.
3. Attempt any FOUR questions from Section B.
4. Parts of a question should be attempted together.
5. Use of Scientific calculator is allowed.

**Pattern:** Section A: Q1 compulsory, 6 parts (a)-(f) x 5 = 30 marks; Section B: any 4 of Q2-Q7, 15 marks each = 60 marks

> **Notes on this paper**
> - B.A. (Prog.) Semester V paper (UPC 2342203502), not B.Sc. (Hons.) Computer Science; no scheme or admission year is printed. It is a NEP-UGCF paper (10-digit UPC) and the only paper here set under the current Machine Learning syllabus: its questions cover all five units.
> - English only (not bilingual); 8 printed pages, one per PDF page. The scan comes from pyqonline.com, whose URL is stamped on every page and inside the text of 5(c); it is not part of the paper.
> - All marks are clearly printed and add up: Section A 6 x 5 = 30; each Section B question totals 15 (5 + 10, or 5 + 5 + 5); 30 + 4 x 15 = 90.
> - Printing slips are kept as printed: 1(e) 'Feature A=3 ad Feature B' (for 'and'); 3(a) names the ridge tuning parameter '(X)' though (i) and (ii) use lambda; 6(b)'s table has two columns both headed 'Purchase'.

### Section A

**1(a)** Explain the difference between unsupervised and supervised machine learning techniques. Additionally, provide a real-world example for each. **[5 marks]**

*Unit 1 · ML definitions, key elements, supervised vs unsupervised, reinforcement learning, applications · compare / differentiate*

**1(b)** Describe the k-fold cross-validation method with a suitable example. What are the ideal choices for the value of k? Can we say that Leave-one-out cross-validation is a special case of k-fold cross-validation? Justify your answer. **[5 marks]**

*Unit 4 · Classification metrics: confusion matrix, accuracy, precision, recall, F1, ROC/AUC · explain*

**1(c)** A medical test was conducted on 500 individuals, out of which 400 were healthy, and 100 were truly sick. Among the sick individuals, only 70 tested positive test result, while the rest received a negative result. For the healthy individuals, 25 tested positive, and 375 received a negative result. Construct a confusion matrix for the results mentioned above. Calculate the True Positive Rate (TPR), Specificity, and Accuracy of the test. **[5 marks]**

*Unit 4 · Classification metrics: confusion matrix, accuracy, precision, recall, F1, ROC/AUC · numerical*

**1(d)** Given the following Boolean functions, construct decision trees to represent each function. Clearly label the decision nodes and branches to show how each variable contributes to the output.

(i) $F(A,B) = A \wedge B$  
(ii) $G(A,B) = A \vee B$

**[5 marks]**

*Unit 4 · Decision trees: entropy, information gain, Gini · construct / design*

**1(e)** Apply the K-nearest neighbor algorithm on the following dataset with K=3 to predict the class label for a new data point X with Feature A=3 ad Feature B = 6.

(Use the Euclidean distance metric)

| Feature A | Feature B | Class |
|---|---|---|
| 5 | 8 | Negative |
| 6 | 5 | Negative |
| 2 | 3 | Positive |
| 1 | 4 | Positive |

**[5 marks]**

*Unit 4 · k-nearest neighbour classifier · numerical*

**1(f)** Describe the steps followed to cluster data using k-means algorithm. What is the main drawback of this algorithm? **[5 marks]**

*Unit 5 · K-means clustering · algorithm*

### Section B

**2(a)** Define the Naive Bayes Classifier and its mathematical formulation. Enumerate the key assumption underlying the Naive Bayes classifier. **[5 marks]**

*Unit 4 · Naive Bayes classifier · definition*

**2(b)** Consider the following table of customer transaction data, with the “Purchase” attribute representing the class label:

| Product | Price | Quantity | Day | Purchase |
|---|---|---|---|---|
| Laptop | high | 1 | Weekday | Yes |
| Headphones | low | 2 | Weekend | No |
| Mouse | low | 3 | Weekday | Yes |
| Keyboard | low | 1 | Weekend | Yes |
| Monitor | high | 1 | Weekday | No |
| Laptop | high | 1 | Weekend | Yes |
| Headphones | low | 1 | Weekday | No |
| Mouse | low | 2 | Weekend | Yes |
| Keyboard | low | 1 | Weekday | No |
| Monitor | high | 1 | Weekend | Yes |

Using this dataset, train a Naive Bayes classifier and predict the class label “Purchase” for a new instance with the following attribute values: Product = Headphones, Price = low, Quantity = 1, Day = Weekday.

**[10 marks]**

*Unit 4 · Naive Bayes classifier · numerical*

**3(a)** Explain how changing the tuning parameter (X) in ridge regression affects the model.

(i) What happens if $\lambda \to 0$?  
(ii) What happens if $\lambda \to \infty$?

**[5 marks]**

*Unit 3 · Over-fitting, bias-variance, regularization (ridge / lasso) · explain*

**3(b)** Given the following dataset of ages and test scores for a group of students, fit a linear regression model using the ordinary least squares method. Determine the residual error for the best-fit line. Create a linear regression model for this data and predict the test score for a student with an age of 21.

| Age (x) | Test Score (y) |
|---|---|
| 16 | 85 |
| 18 | 90 |
| 20 | 92 |
| 22 | 88 |
| 24 | 95 |
| 26 | 92 |

**[10 marks]**

*Unit 3 · Linear regression and least squares (one / multiple variables) · numerical*

**4(a)** What do you understand by Cross-Validation? How is it different from the Hold-out method?

Consider a dataset consisting of 50 instances. In the context of 5-fold cross-validation, answer the following :

(i) How many iterations of training will be conducted?  
(ii) What will be the size of the training and testing sets for each iteration?  
(iii) Describe how the accuracy of the classifier is calculated during 5-fold cross-validation.

**[5 marks]**

*Unit 4 · Classification metrics: confusion matrix, accuracy, precision, recall, F1, ROC/AUC · explain · (5) is printed after the first two sentences; the 5-fold sub-questions (i)-(iii) that follow have no marks of their own, and Q4 adds up to 15 only if this (5) covers all of 4(a).*

**4(b)** Consider the following dataset representing customer behaviour metrics for an online retail platform :

| Customer | Average Order Value | Purchase Frequency |
|---|---|---|
| C1 | 0.85 | 0.62 |
| C2 | 0.45 | 0.78 |
| C3 | 0.92 | 0.55 |
| C4 | 0.38 | 0.43 |
| C5 | 0.73 | 0.81 |
| C6 | 0.56 | 0.67 |

Using the Complete Linkage hierarchical clustering method calculate the distance matrix using Euclidean distance and construct a dendrogram showing the hierarchical clustering process

**[10 marks]**

*Unit 5 · Hierarchical clustering · numerical*

**5(a)** For a maximal margin classifier, which points of the training set are called as support vectors? Discuss the capability of this classifier for data which is not linearly separable. **[5 marks]**

*Unit 4 · Support Vector Machine · explain*

**5(b)** Describe the structure of a multilayer neural network with a suitable example. What are general strategies employed to prevent a neural network from overfitting? **[5 marks]**

*Unit 4 · Multilayer perceptron, neural networks, activation functions, back-propagation · explain*

**5(c)** The provided regression coefficients show a multiple logistic regression model used to predict the risk of sudden death. Using these coefficients calculate the predicted probability of death for a man with Diastolic blood pressure of 130 mmHg, Cholesterol of 280 mg/100mL, and Glucose of 120 mg/100mL.

| Risk Factor | Regression Coefficient |
|---|---|
| Constant term ($\beta_0$) | -17.2 |
| Blood Pressure (mm Hg) ($\beta_1$) | 0.112 |
| Cholesterol (mg/100 mL) ($\beta_2$) | 0.0071 |
| Glucose (mg/100 mL) ($\beta_3$) | 0.0075 |

**[5 marks]**

*Unit 4 · Logistic regression · numerical*

**6(a)** Discuss the importance of feature selection in Machine Learning. Also, describe the various strategies followed for feature selection. **[5 marks]**

*Unit 2 · Feature selection methods · explain*

**6(b)** Consider the following customer purchase dataset for an e-commerce platform:

| Customer ID | Purchase | Age Group | Income Level | Purchase |
|---|---|---|---|---|
| 1 | Yes | Young | High | Yes |
| 2 | No | Middle | Low | No |
| 3 | Yes | Senior | High | Yes |
| 4 | No | Young | Low | No |
| 5 | Yes | Middle | High | No |
| 6 | No | Senior | Low | Yes |
| 7 | Yes | Young | High | Yes |
| 8 | No | Middle | Low | No |

Using the Entropy criterion construct a decision tree.

**[10 marks]**

*Unit 4 · Decision trees: entropy, information gain, Gini · numerical*

**7(a)** What do you understand by Principal Component Analysis (PCA)? Enumerate the steps involved in performing PCA. **[5 marks]**

*Unit 2 · Dimensionality reduction, PCA · algorithm*

**7(b)** Explain how SVM can be used for multiclass classification. **[5 marks]**

*Unit 4 · Support Vector Machine · explain*

**7(c)** Calculate the output of a single-layer neural network with two input neurons and one output neuron. The input feature vector is (x1, x2) = (0.7, 0.3), the weight vector is [w1, w2] = [0.5, -0.2], and the bias is 0.1. Use the sigmoid function as the activation function. **[5 marks]**

*Unit 4 · Multilayer perceptron, neural networks, activation functions, back-propagation · numerical*

---

## Topic frequency analysis

Key: 19 = 2019, 21 = 2021, 22 = 2022, 23 = 2023, **24/25** = the 2024 paper, which is also the "2025" file. Bold = appears in the latest paper. "N" = numerical.

| Syllabus topic | Where it appeared | Count (papers) |
|---|---|---|
| Intro: supervised / unsupervised / RL, ML applications, classification vs regression | 19: 1(c), 1(i), 3(b); 21: 1 (5 classify-vs-regress scenarios); 22: 1(i), 1(ii) concept learning; 23: 1(d), 1(h), 2(a), 3(b) hypothesis space / inductive bias | 4 (not in 24/25) |
| Feature scaling | Never asked directly | 0 |
| Feature selection / construction (Cartesian product, filter approach, small data vs many features) | 22: 1(v) Cartesian product; 23: 4(b) filter-approach disadvantage; **24/25: 1(b)(i), 2(a) Cartesian product (Income x Status)** | 3 |
| PCA (steps, dimensionality reduction) | 22: 6(ii); 23: 4(b); **24/25: 1(e)** | 3 (theory only, never numerical) |
| Linear regression (simple, least squares) | 19: 1(d), 1(k) N, 5(a) derivation; 21: 3 N (+SSE, predict); 22: 7(i) N; 23: 1(g) N; **24/25: 5(b) N** | **5 of 5** |
| Multiple regression (normal equation / multivariate) | 22: 2(i) N normal equation (x1, x2); **24/25: 1(b)(ii) N predict y and MSE from given θ; 1(d) multivariate GD derivation** | 2 |
| Polynomial regression | 19: 1(f); **24/25: 1(d)** | 2 |
| Gradient descent (linear regression, standard vs stochastic, learning rate) | 19: 4(a) N (2 iterations, α=0.1); 22: 4(i) standard vs SGD; 23: 8(a) N (α=0.1); **24/25: 1(d) derivation, 6(b) learning rate too small/large** | 4 |
| Overfitting / underfitting / bias-variance / regularization | 19: 3(a); 21: 1 (overfitting + 3 fixes); 22: 1(iv), 8(i) λ=0 vs λ large; 23: 2(b) bias-variance diagrams, 3(a); **24/25: 1(f) regularized cost functions, λ=0** | **5 of 5** |
| Cross-validation (hold-out, LOOCV, k-fold) | 23: 8(b) 5-fold on 45 tuples; **24/25: 4(b)** | 2 |
| Regression metrics (SSE, MSE, RMSE) | 21: 3 SSE N, 6 (is RMSE suitable for binary/multiclass classification); **24/25: 1(b)(ii) MSE N** | 2 |
| Decision trees / ID3 / entropy / information gain | 22: 1(vi) entropy N, 4(ii) ID3 first split N; 23: 1(e) information gain N; **24/25: 7(a) full decision tree N (8 marks)** | 3 |
| Naive Bayes / Bayes theorem | 19: 1(b), 2 N (buys computer, 10 marks); 21: 5 N (with Gaussian for loan amount); 22: 3(i), 3(ii) N (play); 23: 7(a), 7(b) N (car theft); **24/25: 4(a) N (car theft, same dataset)** | **5 of 5** |
| Logistic regression (cost function, GD, multiclass, vs linear) | 19: 1(d), 1(e), 3(a), 4(b) multiclass, 6(a), 6(b); 21: 4 N (2 GD iterations, α=0.3); 22: 2(ii) N (1 GD iteration, α=0.3); 23: 1(a); **24/25: 5(a) N (1 GD iteration, α=0.3), 1(f)** | **5 of 5** |
| kNN | 22: 6(i) k-means vs kNN; 23: 4(a) N (k=3); **24/25: 1(g) N (k=3, 3 features)** | 3 |
| Perceptron / MLP / backprop / activation functions | 19: 1(g), 1(h), 1(j) sigmoid derivative, 5(b), 7(a) backprop, 7(b) OR N; 21: 2 NOT N, XOR, neuron output N, 6 representation power; 22: 1(iii) neuron output N, 5 forward pass + E_total N (10 marks); 23: 1(b) sigmoid derivative, 1(f) XOR, 5(a) AND N, 5(b) backprop; **24/25: 3(b) NOR N, 6(a) forward pass N (7 marks)** | **5 of 5** |
| SVM (support vectors, margin, formulation) | 22: 8(ii) formulation; 23: 6(a) support vectors / marginal distance; **24/25: 3(a) identify SVs and margin planes from a plot** | 3 |
| Classification metrics / confusion matrix (accuracy, precision, recall, TPR, FPR, specificity, Jaccard) | 19: 1(a) N accuracy; 21: 6 N (flu: TPR, FPR, spec, sens, acc); 22: 7(ii) N (influenza: precision, recall); 23: 1(i) N (given matrix); **24/25: 1(a) N (Covid: TPR, FPR, spec, sens), 7(b) N Jaccard** | **5 of 5** |
| Clustering approaches (partitional vs hierarchical, k-means use) | 22: 6(i); 23: 1(c) | 2 |
| Distance metrics (Euclidean, Manhattan) | Always used inside k-means / kNN / hierarchical: 22: 1(vii) Euclidean; 23: 4(a) Euclidean, 6(b) **Manhattan**; **24/25: 1(c), 1(g), 2(b) Euclidean** | 3 |
| k-means | 22: 1(vii) N (1-D, m1=2, m2=4); 23: 1(c), 6(b) N (3-D, Manhattan); **24/25: 1(c) N (2-D, 1 iteration)** | 3 |
| Hierarchical clustering | **24/25: 2(b) N (agglomerative, complete linkage, 4 points)** | 1 (new in the latest paper) |

### Recurring numerical problem types (ordered by frequency)

1. **Naive Bayes classification on a categorical table** (5/5 papers, 5-10 marks). The car-theft dataset (Red/Yellow, Sports/SUV, Domestic/Imported) appeared in both 2023 and 2024/25. 2021 added a continuous attribute (Gaussian likelihood).
2. **Confusion matrix from a medical-test word problem** (5/5). "N patients tested, X sick, test positive for..." Build the matrix, then compute TPR/sensitivity, FPR, specificity, accuracy, precision, recall. 2024/25 added the Jaccard index.
3. **Simple least squares regression line + prediction** (5/5). Compute a and b from a small x-y table, then predict y at a new x. Sometimes SSE as well.
4. **Logistic regression, 1-2 gradient descent iterations** (4/5, almost always α = 0.3). Start from given θ (0 or specified), compute sigmoid outputs, update θ.
5. **Neural network forward pass** (4/5). Single neuron with sigmoid ((0.8, 0.6, 0.4) with [0.2, 0.1, -0.3], b = 0.35, used twice). 2-2-2 network forward pass plus E_total (2022: 10 marks; 2024/25: 7 marks).
6. **Design a perceptron for a logic gate** (4/5): OR (19), NOT (21), AND (23), NOR (24/25). Plus why XOR cannot be done by a single perceptron (21, 23).
7. **Linear regression by gradient descent** (2/5, 5-6 marks). 1-2 iterations with α = 0.1.
8. **k-means, one iteration** (3/5). 1-D, 3-D with Manhattan distance, 2-D with Euclidean distance.
9. **Entropy / information gain / ID3 split / full decision tree** (3/5). 2024/25 asked for the full tree (8 marks).
10. **kNN with k = 3** (2/5 plus a theory question). Euclidean distance on 2-3 features.
11. **Multiple regression**: normal equation (22), or predict and compute MSE from given θ (24/25).
12. **Agglomerative clustering with complete linkage** (24/25 only).
13. **SVM: identify support vectors and margin planes from a plot** (24/25).
14. **k-fold CV arithmetic** (23: 45 tuples, 5 folds, so 36 train and 9 test per round).

### Notes on weighting the latest (2024 / "2025") paper

- The latest paper has a fixed shape: Section A has 7 compulsory 5-mark parts (35). Section B asks for 4 of 6 questions, each split into two parts totalling 10 (40). At least 9 of its 15 parts are numerical.
- Topics new or expanded in the latest paper: **hierarchical clustering (complete linkage)**, **SVM from a plot**, **Jaccard index**, **multivariate regression with MSE**, **cross-validation comparison**, **Cartesian-product feature construction** (also asked in 2022), and **learning rate effects in GD**.
- Topics in every paper, so treat as certain: Naive Bayes numerical, confusion-matrix metrics, least squares line, logistic or NN numerical, overfitting/regularization theory.
- Topics in the given syllabus list that have **never been asked**: feature scaling (normalisation/standardisation). Distance metrics only ever appear inside k-means/kNN problems. Since the current syllabus lists them explicitly, prepare short notes and a small min-max / z-score numerical anyway.
- The "2025" file is the 2024 paper again, so there is no actual paper yet under the current DSC-17 syllabus. Check `../DU_Official_Syllabus_DSC17_ML.pdf` for units that are new compared with the old DSE syllabus.

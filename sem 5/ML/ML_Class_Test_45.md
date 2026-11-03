# ML Class Test Sprint: 45 questions in 4 hours

These are the highest-yield questions from the full ladder (`ML_Question_Ladder.md`, which you're keeping for the final exam). They're in learning order and cover the whole syllabus, weighted toward what DU actually asks. ⭐ = asked in a past paper.

**Rules:** about 5 minutes per question. If you're stuck for more than 5 minutes, ask me, quoting the question number. Each block has a time budget; if you fall behind, skip the 🟢 theory questions and come back to them at the end. Theory is easier to cram than numericals.

---

## Block 1: Foundations (Unit 1) · ⏱ 20 min

1. State Mitchell's definition of ML. Identify T, P and E for a spam filter.
2. ⭐ Differentiate supervised, unsupervised and reinforcement learning in a table, with an example of each.
3. ⭐ Classification or regression? (i) predicting the number of copies a book will sell, (ii) identifying the type of diabetes (type 1, type 2 or gestational) from blood reports. Justify both.
4. ⭐ Define hypothesis space and inductive bias. What's the difference between a parameter and a hyperparameter?
5. Explain reinforcement learning using agent, state, action, reward and policy. What is exploration vs exploitation?

## Block 2: Regression (Unit 3) · ⏱ 50 min

6. What is a residual? Why do we minimise the sum of *squared* residuals? Write the formulas for β₁ and β₀.
7. Fit a least-squares line to x = [1, 2, 3, 4, 5], y = [2, 4, 5, 4, 5]. Predict y at x = 6. Then compute MSE, MAE and R².
8. ⭐ Learn the regression coefficients for x = [2, 4, 6, 8, 10], y = [21, 27, 29, 64, 86]. Predict y at x = 12.
9. ⭐ With θ₀ = 0.2, θ₁ = 0.1 and θ₂ = 0.1, predict y for every row and compute the MSE:

| x₁ | x₂ | y |
|---|---|---|
| 1 | 2 | 3 |
| 2 | 4 | 5 |
| 3 | 8 | 9 |
| 2 | 1 | 1.5 |

10. ⭐ Write the cost function J and the gradient descent update rule. Derive ∂J/∂θⱼ for multivariate linear regression.
11. ⭐ For x = [1, 2, 4, 3, 5], y = [1, 3, 3, 2, 5], with h = θ₁ + θ₂x, θ₁ = θ₂ = 0.5 and α = 0.1, do one iteration of gradient descent.
12. ⭐ What happens to convergence when the learning rate is too small? Too large? Sketch J against the number of iterations for both.
13. ⭐ Differentiate linear regression from polynomial regression. Why is polynomial regression still "linear"?
14. ⭐ A model scores very high on training data but poorly on new data. Name the problem, draw it, and give two fixes. Also draw high bias vs high variance.
15. ⭐ What is regularisation? Write the regularised cost function for linear and for logistic regression. What happens when λ = 0, and when λ is very large? Ridge vs Lasso: which one sets coefficients to zero?
16. ⭐ Differentiate hold-out, LOOCV and k-fold cross-validation. Which has low bias and high variance? For 5-fold CV on 45 tuples, how many rounds are there, and what are the train and test sizes in each?

## Block 3: Preprocessing + PCA (Unit 2) · ⏱ 30 min

17. Normalise [200, 300, 400, 600, 1000] with min-max scaling to [0, 1], and standardise [20, 30, 50, 100] with z-scores. Why do kNN and k-means need scaling but decision trees don't?
18. ⭐ Explain filter, wrapper and embedded feature selection. What's the disadvantage of the filter approach? Feature selection vs feature extraction?
19. ⭐ Features: Income ∈ {medium, low, high, very high} and Status ∈ {SO, AO, Clerk}. Build a new feature using the Cartesian product, list its values, and give one advantage and one disadvantage.
20. ⭐ Write the steps of PCA. How does it reduce dimensions?
21. For x₁ = (4, 8, 13, 7) and x₂ = (11, 4, 5, 14): compute the covariance matrix, its eigenvalues, the PC1 eigenvector, and the % of variance PC1 explains.

**☕ 5-minute break**

## Block 4: Classification (Unit 4, the big one) · ⏱ 95 min

**Metrics**

22. ⭐ 6000 patients are tested for Covid. 5000 are actually negative and 1000 actually positive. The test is positive for 700 of the positives and 200 of the negatives. Build the confusion matrix and find TPR, FPR, specificity and sensitivity.
23. ⭐ This confusion matrix has *predicted* values on the rows: Predicted True row = [10, 11], Predicted False row = [4, 20], with columns Actual True and Actual False. Compute accuracy, precision, recall and F1.
24. ⭐ Expected Y = [0, 0, 0, 0, 1, 1, 1] and predicted Y = [1, 0, 0, 1, 0, 1, 0]. Compute the Jaccard index.

**kNN**

25. ⭐ Training data: (7,7) False, (7,4) False, (3,4) True, (1,4) True. Classify (3, 7) with k = 3, using Euclidean distance. What happens with k = 1? With k = n?
26. ⭐ Use kNN with k = 3 to predict Result for CGPA = 7.6, Assessment = 60, Project = 7. Which feature dominates the distance?

| CGPA | Assessment | Project | Result |
|---|---|---|---|
| 9.2 | 85 | 8 | Pass |
| 8 | 80 | 7 | Pass |
| 8.5 | 81 | 8 | Pass |
| 6 | 45 | 5 | Fail |
| 6.5 | 50 | 4 | Fail |
| 8.2 | 72 | 7 | Pass |
| 5.8 | 38 | 5 | Fail |
| 8.9 | 91 | 9 | Pass |

**Decision trees**

27. Compute the entropy of [9+, 5−], [7+, 7−] and [4+, 0−]. Then: S = [5+, 5−] is split by A into [4+, 1−] and [1+, 4−]. Find Gain(S, A).
28. ⭐ Find the information gain if A2 is chosen as the root:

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

29. ⭐ Build the full decision tree for the data below, showing every step:

| Person | A1 | A2 | A3 | Class |
|---|---|---|---|---|
| 1 | Yes | Yes | Yes | Not Sick |
| 2 | Yes | No | Yes | Sick |
| 3 | No | No | Yes | Sick |
| 4 | No | Yes | Yes | Not Sick |
| 5 | No | Yes | No | Sick |

**Naive Bayes**

30. ⭐ State Bayes' theorem. What's the "naive" assumption? What's the zero-frequency problem, and how does Laplace smoothing fix it?
31. ⭐ Use Naive Bayes to classify a **Red Domestic SUV** as stolen or not:

| Color | Type | Origin | Stolen |
|---|---|---|---|
| Red | Sports | Domestic | Yes |
| Red | Sports | Domestic | No |
| Red | Sports | Domestic | Yes |
| Yellow | Sports | Domestic | No |
| Yellow | Sports | Imported | Yes |
| Yellow | SUV | Imported | No |
| Yellow | SUV | Imported | Yes |
| Yellow | SUV | Domestic | No |
| Red | SUV | Imported | No |
| Red | Sports | Imported | Yes |

**Logistic regression**

32. ⭐ Write the sigmoid function and derive σ′(z) = σ(1 − σ). Explain the logistic cost function and why we don't use MSE.
33. ⭐ Exam scores x = [50, 55, 60, 65, 70, 75, 80, 85, 90, 95] with pass/fail y = [0, 0, 0, 1, 1, 1, 1, 1, 1, 1]. Starting from θ₀ = θ₁ = 0 with learning rate 0.3, do one iteration of gradient descent.

**Perceptron, neural networks, SVM**

34. ⭐ Design perceptrons, with weights, a bias and a diagram, for the AND gate and the NOR gate. Verify each against its truth table.
35. ⭐ Can a single-layer perceptron solve XOR? Justify with a plot. Show how an MLP solves it (hidden units computing OR and NAND).
36. ⭐ A neuron has inputs (0.8, 0.6, 0.4), weights [0.2, 0.1, −0.3] and bias 0.35. Find its output using a binary sigmoid.
37. ⭐ In a 2-2-2 network, x₁ = 0.3 and x₂ = 0.5. The weights are: x₁→h₁ = 0.1, x₁→h₂ = 0.2, x₂→h₁ = 0.3, x₂→h₂ = 0.4, h₁→y₁ = 0.4, h₁→y₂ = 0.2, h₂→y₁ = 0.3, h₂→y₂ = 0.4. Both biases are 0.5 and every unit uses sigmoid. Find y₁ and y₂.
38. ⭐ Explain the backpropagation algorithm step by step, and write the δ formulas for output and hidden units.
39. ⭐ Explain support vectors and marginal distance. Show that the margin width is 2/‖w‖. For w = (1, 1) and b = −3, find the margin and check whether (2, 2) is a support vector.
40. Explain the soft margin (C), the kernel trick, and how SVM handles more than 2 classes.

## Block 5: Clustering (Unit 5) · ⏱ 35 min

41. For (0, 3, 4, 5) and (7, 6, 3, −1), compute the Euclidean, Manhattan and Chebyshev distances. Name 3 approaches to clustering.
42. ⭐ Points: O1(2, 4), O2(4, 6), O3(6, 8), O4(10, 4), O5(12, 4). Do one iteration of k-means with O2 and O5 as the initial centres and Euclidean distance. Give the updated centres.
43. ⭐ Do one iteration of k-means on (1,2,2), (2,4,1), (2,3,1), (6,3,8), (5,2,9), (1,4,3), with initial centres C1 = (1,2,3) and C2 = (3,4,5) and **Manhattan** distance.
44. ⭐ Cluster P1(1, 1), P2(1.5, 1.5), P3(5, 5), P4(3, 4) using **complete** linkage and Euclidean distance. Draw the dendrogram. How would single linkage change it?
45. What is k-means used for, and what are its limitations? How do you choose k? Compare k-means with hierarchical clustering.

---

**Total: about 4 hours** (20 + 50 + 30 + 5 + 95 + 35 = 235 minutes).

**If you're running late,** these 15 must-dos cover the most repeated past-paper patterns: **7, 11, 15, 22, 23, 25, 28, 31, 33, 34, 35, 37, 42, 44, 2.**

Then sleep. Skim the formula sheet at the end of `ML_Study_Guide.md` in the morning.

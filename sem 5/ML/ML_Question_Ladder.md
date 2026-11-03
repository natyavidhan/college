# ML Question Ladder: from zero to exam-ready

**How to use this**
- Solve the questions **strictly in order**. Each one builds on the ones before it.
- Write your answer on paper first. If you get stuck for more than ~5 minutes, ask for help and quote the question number (e.g. "stuck on Q37").
- Tags: 🟢 concept · 🔵 numerical · 🟣 derivation/proof · ⭐ asked in a real DU paper (year shown)
- Calculator allowed. Useful identity: log₂x = ln x / 0.6931
- Checkpoints ✅ after each level tell you whether you're ready to move on.

Sources: the DU DSC-17 syllabus, past papers from 2019–2024 (`PYQs/ML_PYQs_Transcribed.md`), Mitchell, ISLP, Alpaydin, Flach and Raschka.

---

## LEVEL 0: Warm-up maths you'll need (no ML yet)

1. 🔵 Find the mean of x = [2, 4, 6, 8, 10].
2. 🔵 For x = [2, 4, 6, 8, 10], compute each deviation (xᵢ − x̄) and then Σ(xᵢ − x̄)².
3. 🔵 Compute the variance (divide by n − 1) and the standard deviation of x = [20, 30, 50, 100].
4. 🔵 For x = [1, 2, 3] and y = [2, 4, 7], compute Σ(x − x̄)(y − ȳ). What does a positive value tell you about x and y?
5. 🔵 Compute log₂(1/2), log₂(1/4), log₂(3/4) and log₂(2/5).
6. 🔵 Compute e⁰, e¹ and e⁻², then evaluate 1/(1 + e⁰) and 1/(1 + e⁻²).
7. 🔵 Find the dot product of (1, 2, 3) and (4, 0, −1). Then find the length (norm) of (3, 4).
8. 🔵 A bag has 3 red and 2 blue balls. Find P(red), and P(red then red) without replacement.
9. 🔵 For f(x) = x², what is f′(3)? If you're standing at x = 3 and want to make f smaller, should you move left or right?
10. 🔵 Find the eigenvalues of the matrix [[2, 0], [0, 5]]. Then try [[2, 1], [1, 2]].

✅ **Checkpoint 0:** if Q4, Q6 and Q10 felt fine, your maths is ready.

---

## LEVEL 1: What is ML? (Unit 1)

11. 🟢 In your own words, what's the difference between traditional programming and machine learning?
12. 🟢 State Tom Mitchell's definition of machine learning.
13. 🟢 Identify the task T, performance measure P and experience E for (a) a spam filter, (b) a chess-playing program, (c) a handwriting recogniser.
14. 🟢 Define: instance, feature, label, training set, test set.
15. 🟢 Why do we keep a test set separate from the training set? What would go wrong if we tested on training data?
16. 🟢 What's the difference between a parameter and a hyperparameter? Give two examples of each.
17. 🟢 What is supervised learning? Name its two sub-types and give an example of each.
18. 🟢 What is unsupervised learning? Give two examples of tasks.
19. 🟢 Classify each as regression or classification: (a) house price, (b) whether a tumour is malignant, (c) tomorrow's temperature, (d) tomorrow's weather as "hot/mild/cold", (e) a movie's star rating from 1 to 5.
20. 🟢 ⭐(2023) Classify each situation as classification or regression, and justify: (i) a publisher predicting the number of copies a book will sell from the author's popularity rating and the success of their previous books; (ii) identifying the type of diabetes (type 1, type 2 or gestational) from blood reports.
21. 🟢 Explain reinforcement learning using these terms: agent, environment, state, action, reward, policy.
22. 🟢 What is the exploration vs exploitation dilemma in RL? Give a real-life analogy.
23. 🟢 ⭐(2019, 2023) Differentiate supervised, unsupervised and reinforcement learning in a table, with an example of each.
24. 🟢 ⭐(2023) Explain two applications of machine learning in detail.
25. 🟢 ⭐(2023) Define and explain (i) hypothesis space and (ii) inductive bias.
26. 🟢 What is generalisation? Why is it the real goal of ML rather than low training error?

✅ **Checkpoint 1:** you can now answer every Unit 1 theory question.

---

## LEVEL 2: Simple linear regression (Unit 3, part 1)

27. 🟢 What does the line ŷ = β₀ + β₁x represent? What do β₀ and β₁ mean physically?
28. 🟢 What is a residual? Why do we minimise the *sum of squared* residuals instead of the plain sum of residuals?
29. 🔵 Given ŷ = 2 + 3x, predict y for x = 4. If the actual y was 15, what's the residual?
30. 🟣 Starting from RSS = Σ(yᵢ − β₀ − β₁xᵢ)², set the partial derivatives to zero and derive the formulas for β₀ and β₁.
31. 🔵 Fit a least-squares line to x = [1, 2, 3, 4], y = [3, 5, 7, 9]. What do you notice?
32. 🔵 Fit a least-squares line to x = [1, 2, 3, 4, 5], y = [2, 4, 5, 4, 5]. Predict y at x = 6.
33. 🔵 ⭐(2023) Find the least-squares line for x = [2, 6, 10, 12], y = [6, 13, 28, 30]. Predict y for x = 11.
34. 🔵 ⭐(2024) Learn the regression coefficients for x = [2, 4, 6, 8, 10], y = [21, 27, 29, 64, 86]. Predict y for x = 12.
35. 🟢 List the assumptions of linear regression.

---

## LEVEL 3: Regression evaluation metrics (Unit 3)

36. 🟢 Define MAE, MSE, RMSE and R². Which of them is in the same units as y?
37. 🔵 Actual y = [3, −0.5, 2, 7] and predicted ŷ = [2.5, 0, 2, 8]. Compute MAE, MSE and RMSE.
38. 🔵 For your line from Q32, compute RSS, TSS and R². Interpret R² in one sentence.
39. 🟢 Why does R² never decrease when you add more features? What metric fixes this, and what's its formula?
40. 🟢 Can R² be negative on test data? What would that mean?
41. 🟢 Why does MSE punish outliers more than MAE?

---

## LEVEL 4: Gradient descent (Unit 3)

42. 🟢 Explain gradient descent using the "blindfolded on a hill" analogy. What is the learning rate?
43. 🟢 Write the cost function J(θ₀, θ₁) for linear regression and the gradient descent update rule for both θ's.
44. 🟣 Differentiate J(θ₀, θ₁) = (1/2m)Σ(θ₀ + θ₁x − y)² to get ∂J/∂θ₀ and ∂J/∂θ₁.
45. 🔵 Use x = [1, 2, 3, 4, 5], y = [2, 4, 5, 4, 5], θ₀ = θ₁ = 0 and α = 0.01. Perform one iteration of gradient descent.
46. 🔵 ⭐(2023) For x = [1, 2, 4, 3, 5], y = [1, 3, 3, 2, 5], with initial θ₁ = θ₂ = 0.5 (h = θ₁ + θ₂x) and α = 0.1, compute the next set of coefficients using gradient descent.
47. 🔵 Continue Q46 for a second iteration. Did the cost J go down?
48. 🟢 ⭐(2024) Explain the effect on convergence when the learning rate is (a) too small and (b) too large. Draw J against the number of iterations for both.
49. 🟢 Compare batch, stochastic and mini-batch gradient descent.
50. 🟢 Why does feature scaling make gradient descent converge faster? Draw the contour plots.
51. 🟢 Why is gradient descent guaranteed to find the global minimum for linear regression but not for neural networks?

---

## LEVEL 5: Multiple linear regression (Unit 3)

52. 🟢 Write the multiple linear regression model in scalar form and in matrix form.
53. 🟢 Interpret β₂ in ŷ = β₀ + β₁x₁ + β₂x₂. What does "holding the other variables constant" mean?
54. 🔵 ⭐(2024) With θ₀ = 0.2, θ₁ = 0.1 and θ₂ = 0.1, predict y for every row and compute the MSE:

| x₁ | x₂ | y |
|---|---|---|
| 1 | 2 | 3 |
| 2 | 4 | 5 |
| 3 | 8 | 9 |
| 2 | 1 | 1.5 |

55. 🟣 ⭐(2024) Derive the gradient descent update rule for multivariate linear regression.
56. 🟢 Write the normal equation. When would you prefer it over gradient descent, and when not?
57. 🟢 ⭐(2024) Differentiate linear regression from polynomial regression. Why is polynomial regression still "linear"?
58. 🟢 What is multicollinearity, and why does it cause trouble for the normal equation?

✅ **Checkpoint 2:** you can fit, evaluate and optimise a regression model. That covers most of Unit 3.

---

## LEVEL 6: Overfitting, bias-variance, regularisation (Unit 3)

59. 🟢 Define underfitting and overfitting. Draw the three classic curves (underfit, good fit, overfit) through the same scatter of points.
60. 🟢 ⭐(2023) A classifier has very high training accuracy but generalises poorly to new data. What's the problem? Explain with a diagram and give two solutions.
61. 🟢 ⭐(2023) Draw diagrams (e.g. dartboards) showing (i) high variance with low bias and (ii) low variance with high bias.
62. 🟢 State the bias-variance decomposition of expected test error. Sketch training and test error against model complexity.
63. 🟢 ⭐(2024) What is regularisation? Write the regularised cost function for (a) linear regression and (b) logistic regression. What happens when λ = 0? What happens when λ is very large?
64. 🟢 Compare Ridge (L2) and Lasso (L1) regression in a table.
65. 🟢 Why does Lasso set some coefficients exactly to zero while Ridge doesn't? Use the diamond vs circle picture.
66. 🟢 Why must you standardise features before applying Ridge or Lasso?
67. 🟢 Explain k-fold cross-validation. How is it used to choose λ?
68. 🔵 ⭐(2023) A dataset has 45 tuples and you use 5-fold cross-validation. (i) How many rounds of learning? (ii) What's the training and test set size each round? (iii) How is the final accuracy calculated?
69. 🟢 ⭐(2024) Differentiate the hold-out, leave-one-out and k-fold cross-validation methods. Which has low bias and high variance? Justify.

---

## LEVEL 7: Preprocessing: scaling and feature selection (Unit 2)

70. 🟢 Why do kNN, k-means and SVM need feature scaling while decision trees don't?
71. 🔵 Normalise [200, 300, 400, 600, 1000] using min-max scaling to (a) [0, 1] and (b) [−1, 1].
72. 🔵 Standardise [20, 30, 50, 100] using z-scores.
73. 🟢 When should you prefer z-score over min-max scaling?
74. 🟢 ⭐(2024) What's the impact of a small dataset combined with a large number of features? (Curse of dimensionality.)
75. 🟢 Differentiate feature selection from feature extraction.
76. 🟢 Explain filter, wrapper and embedded feature-selection methods, with one example of each.
77. 🟢 ⭐(2023) What's the disadvantage of the filter approach to feature selection?
78. 🟢 Explain forward stepwise selection and backward elimination. How many models does best-subset selection fit for p features?
79. 🟢 Why can't you use training RSS to choose between models with different numbers of features? Name 3 criteria you *can* use.
80. 🔵 ⭐(2024) Features: Income ∈ {medium, low, high, very high} and Status ∈ {SO, AO, Clerk}. (i) Use the Cartesian product to construct a new feature and list all its values. (ii) Give one advantage and one disadvantage of this feature construction.

---

## LEVEL 8: PCA (Unit 2)

81. 🟢 Explain the intuition of PCA in plain words. What do PC1 and PC2 represent geometrically?
82. 🟢 Is PCA supervised or unsupervised? Are the principal components correlated with each other?
83. 🟢 ⭐(2023, 2024) Write the steps of the PCA algorithm. How does it help with dimension reduction?
84. 🔵 Compute the covariance matrix for x₁ = (4, 8, 13, 7), x₂ = (11, 4, 5, 14), dividing by n − 1.
85. 🔵 Find the eigenvalues of the covariance matrix from Q84.
86. 🔵 Find the unit eigenvector for the larger eigenvalue, and project all four points onto PC1.
87. 🔵 What percentage of the variance does PC1 explain in Q84–86?
88. 🔵 The eigenvalues of a covariance matrix are 5, 3, 1.5 and 0.5. How many PCs do you need to keep at least 80% of the variance? Sketch the scree plot.
89. 🟢 Give 3 limitations of PCA.

✅ **Checkpoint 3:** Units 2 and 3 are done. Take a 5-minute break.

---

## LEVEL 9: Classification metrics (Unit 4, do this first because every classifier needs it)

90. 🟢 Draw a binary confusion matrix and label TP, TN, FP and FN. Which one is a Type I error, and which is Type II?
91. 🟢 Define accuracy, precision, recall (sensitivity), specificity, FPR and F1-score.
92. 🔵 TP = 40, FN = 10, FP = 5, TN = 45. Compute all six metrics from Q91.
93. 🔵 ⭐(2023) This confusion matrix has *predicted* values on the rows: Predicted True row = [10, 11], Predicted False row = [4, 20], with columns Actual True and Actual False. Compute accuracy, precision and recall.
94. 🔵 ⭐(2024) 6000 patients are tested for Covid. 5000 are actually negative and 1000 actually positive. The test is positive for 700 of the positives and 200 of the negatives. Build the confusion matrix and compute TPR, FPR, specificity and sensitivity.
95. 🟢 Why is accuracy misleading for a dataset that is 99% negative? Give an example.
96. 🟢 For cancer screening, would you prioritise precision or recall? What about a spam filter? Justify both.
97. 🟢 Explain the ROC curve and AUC. What does AUC = 0.5 mean?
98. 🔵 ⭐(2024) Expected Y = [0, 0, 0, 0, 1, 1, 1] and predicted Y = [1, 0, 0, 1, 0, 1, 0]. Compute the Jaccard index.

---

## LEVEL 10: k-Nearest Neighbours (Unit 4)

99. 🟢 Explain how kNN classifies a new point. Why is it called a "lazy learner"?
100. 🔵 Training data: (1,1) A, (2,1) A, (1,2) A, (4,3) B, (5,4) B. Classify (3,2) with k = 1 and with k = 3.
101. 🔵 ⭐(2023) Training data: (7,7) False, (7,4) False, (3,4) True, (1,4) True. Predict the class of (3, 7) with k = 3, using Euclidean distance.
102. 🔵 ⭐(2024) Use kNN with k = 3 to predict Result for CGPA = 7.6, Assessment = 60, Project = 7:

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

103. 🟢 In Q102, which feature dominates the distance? How would scaling change things?
104. 🟢 What happens with k = 1? With k = n? How do you choose k, and why use an odd k?
105. 🟢 What is distance-weighted kNN? Why does kNN suffer from the curse of dimensionality?

---

## LEVEL 11: Decision trees / ID3 (Unit 4)

106. 🟢 Explain what a decision tree is using a real-life example. What do internal nodes, branches and leaves represent?
107. 🔵 Compute the entropy of: [9+, 5−], [7+, 7−], [4+, 0−] and [6+, 2−].
108. 🟢 What does entropy measure? When is it 0, and when is it at its maximum for 2 classes?
109. 🔵 S = [5+, 5−]. Attribute A splits it into [4+, 1−] and [1+, 4−]. Compute Gain(S, A).
110. 🔵 ⭐(2023) For the dataset below, find the information gain if A2 is chosen as the root:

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

111. 🔵 For the Q110 data, also compute Gain(A1) and Gain(A3). Which attribute should be the root?
112. 🔵 Using Mitchell's PlayTennis dataset (14 days, in the study guide §4.1), compute Gain for Outlook, Humidity and Wind, and pick the root.
113. 🔵 Continue Q112: build the complete ID3 tree.
114. 🔵 ⭐(2024) Build a decision tree for the sick / not sick data, showing all steps:

| Person | A1 | A2 | A3 | Class |
|---|---|---|---|---|
| 1 | Yes | Yes | Yes | Not Sick |
| 2 | Yes | No | Yes | Sick |
| 3 | No | No | Yes | Sick |
| 4 | No | Yes | Yes | Not Sick |
| 5 | No | Yes | No | Sick |

115. 🔵 Compute the Gini index of [9+, 5−]. Compare Gini with entropy.
116. 🟢 Why is information gain biased toward attributes with many values (like "Date")? How does gain ratio fix this?
117. 🟢 How do decision trees overfit? Explain pre-pruning and post-pruning (reduced-error pruning).
118. 🟢 How does ID3 handle continuous attributes and missing values? What is ID3's inductive bias?

---

## LEVEL 12: Naive Bayes (Unit 4)

119. 🟢 State Bayes' theorem and label the prior, likelihood, evidence and posterior.
120. 🔵 1% of people have a disease. A test catches 90% of sick people but also gives a positive result for 5% of healthy people. If someone tests positive, what's the probability they have the disease? Why is the answer surprising?
121. 🟢 What's the difference between the MAP and ML hypotheses?
122. 🟢 ⭐(2023) What's the basic ("naive") assumption of the Naive Bayes classifier? Why does it still work in practice?
123. 🔵 Using PlayTennis, classify (Sunny, Cool, High, Strong) with Naive Bayes. Also give the normalised probability of the predicted class.
124. 🔵 ⭐(2023, 2024) Use Naive Bayes to classify a **Red Domestic SUV** as stolen or not:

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

125. 🔵 Using the Q124 data, classify a **Yellow Domestic Sports** car.
126. 🟢 What is the zero-frequency problem? Redo Q124 using Laplace (add-1) smoothing. Does the answer change?
127. 🟢 How does Gaussian Naive Bayes handle continuous features? Write the formula.
128. 🟢 What is the Bayes optimal classifier? How is it different from Naive Bayes?

---

## LEVEL 13: Logistic regression (Unit 4)

129. 🟢 Why is linear regression a bad choice for classification? Give two reasons.
130. 🔵 Write the sigmoid function. Compute σ(0), σ(2), σ(−2) and σ(10). Sketch the curve.
131. 🟣 ⭐(2023) Derive σ′(z) = σ(z)(1 − σ(z)).
132. 🟢 What are odds and log-odds? Show that logistic regression is linear in the log-odds.
133. 🔵 β₀ = −3, β₁ = 0.5 and β₂ = 1. Find P(y = 1) for x = (4, 2) and for x = (1, 1). Classify both using a 0.5 threshold.
134. 🟢 What is the decision boundary in Q133? Write its equation.
135. 🟢 ⭐(2023) Explain the cost function of logistic regression. Why don't we use MSE?
136. 🔵 ⭐(2024) Exam scores x = [50, 55, …, 95] (10 students) with pass/fail y = [0, 0, 0, 1, 1, 1, 1, 1, 1, 1]. Start with θ₀ = θ₁ = 0 and learning rate 0.3. Do one iteration of gradient descent.
137. 🟢 After Q136, is the model sensible? (Hint: what's z for x = 50 now?) Why should you scale x first?
138. 🟢 In logistic regression, if β₁ = 0.7, what happens to the odds when x increases by 1?

✅ **Checkpoint 4:** you know half of Unit 4. Break time.

---

## LEVEL 14: Perceptron (Unit 4)

139. 🟢 Draw a perceptron and label the inputs, weights, bias, summation and activation. Write its output formula.
140. 🔵 Find weights and a bias for a perceptron that implements AND. Verify all 4 rows of the truth table.
141. 🔵 Do the same for OR.
142. 🔵 ⭐(2023) Design a neural network for 2-input AND, with a neat diagram.
143. 🔵 ⭐(2024) Construct a neural network for a 2-input NOR gate from its truth table. Show the diagram with weights.
144. 🔵 ⭐(2021) Design a perceptron for the NOT gate.
145. 🔵 Train a perceptron on AND from w = (0, 0, 0) (bias first) with η = 0.5 and output 1 if net > 0. Present (0,0), (0,1), (1,0), (1,1) in order and repeat epochs until it converges. Show the weights after every update.
146. 🟢 ⭐(2019, 2023) Can a single-layer perceptron solve XOR? Justify with a plot of the four points.
147. 🟢 State the perceptron convergence theorem. How is the delta rule different from the perceptron rule?

---

## LEVEL 15: MLP, neural networks, backpropagation (Unit 4)

148. 🟢 Draw a multilayer perceptron with 2 inputs, 2 hidden units and 1 output. Why do we need non-linear activations?
149. 🔵 Build XOR from an MLP whose hidden units compute OR and NAND. Give all the weights and verify the truth table.
150. 🟢 Compare the step, sigmoid, tanh, ReLU and softmax activations (formula, range, where used).
151. 🔵 ⭐(2021, 2022) A single neuron has inputs (0.8, 0.6, 0.4), weights [0.2, 0.1, −0.3] and bias 0.35. Compute its output with (a) a binary sigmoid and (b) a bipolar sigmoid.
152. 🔵 ⭐(2024) In a 2-2-2 network, x₁ = 0.3 and x₂ = 0.5. The weights are: x₁→h₁ = 0.1, x₁→h₂ = 0.2, x₂→h₁ = 0.3, x₂→h₂ = 0.4, h₁→y₁ = 0.4, h₁→y₂ = 0.2, h₂→y₁ = 0.3, h₂→y₂ = 0.4. Both biases are 0.5 and every unit uses sigmoid. Find y₁ and y₂.
153. 🟢 ⭐(2023) Explain the backpropagation algorithm for an MLP, step by step.
154. 🟣 Write the δ formulas for output units and hidden units (sigmoid case), and the weight update rule. Use the chain rule to show where δ_output comes from.
155. 🔵 x = (0.05, 0.10), hidden weights (0.15, 0.20) and (0.25, 0.30) with b₁ = 0.35, output weights (0.40, 0.45) with b₂ = 0.60, target t = 0.01. Do the forward pass, compute the error E, and update the hidden-to-output weight w₅ (from h₁) with η = 0.5.
156. 🟢 Why do we initialise weights randomly and not to zero? What are local minima, momentum and early stopping?
157. 🟢 What is the vanishing gradient problem? Which activation reduces it?

---

## LEVEL 16: Support Vector Machines (Unit 4)

158. 🟢 Explain the "widest street" intuition behind SVM. What are support vectors?
159. 🟢 ⭐(2023) Explain (i) support vectors and (ii) marginal distance.
160. 🟣 Show that the margin width is 2/‖w‖. Write the hard-margin SVM optimisation problem.
161. 🔵 The hyperplane is x₁ + x₂ − 3 = 0, i.e. w = (1, 1) and b = −3. Find the margin width. Classify (2, 2), (0, 0) and (4, 1). Which of them lie on the margin?
162. 🔵 ⭐(2024) Positive (circle) points are (0.5, 4), (1.5, 3), (2, 3) and (1, 2). Negative (triangle) points are (3, 2.5), (3.5, 1.5) and (5, 3). A decision boundary runs from about (1.65, 0) to (3.6, 4.5). Identify the support vectors, draw the marginal planes, and define marginal distance.
163. 🟢 What is a soft margin? Explain slack variables ξ and the role of C (large C vs small C).
164. 🟢 Explain the kernel trick. Show how the 1D points −2(+), −1(−), 1(−) and 2(+) become linearly separable after the mapping x → (x, x²).
165. 🟢 Write the linear, polynomial and RBF kernels. What does a large γ in RBF do?
166. 🟢 How does SVM handle more than 2 classes? Compare one-vs-one and one-vs-all, including how many classifiers each needs for K classes.
167. 🟢 Compare SVM with logistic regression: when would you choose each?

✅ **Checkpoint 5:** Unit 4 is complete. That's the heaviest unit done.

---

## LEVEL 17: Clustering (Unit 5)

168. 🟢 What is clustering, and how is it different from classification? What makes a "good" clustering?
169. 🟢 Name and briefly explain partitioning, hierarchical, density-based and model-based clustering.
170. 🔵 For (0, 3, 4, 5) and (7, 6, 3, −1), compute the Euclidean, Manhattan, Chebyshev and Minkowski (p = 3) distances.
171. 🔵 Compute the cosine similarity of (1, 2, 0) and (2, 4, 1). Compute the Jaccard similarity of {a, b, c} and {b, c, d}. Compute the Hamming distance between 10110 and 11100.
172. 🟢 What 4 properties must a distance function satisfy to be a metric?
173. 🟢 ⭐(2023) What is the k-means algorithm used for? Write its steps and its objective function.
174. 🔵 Run k-means to convergence with k = 2 on {2, 4, 10, 12, 3, 20, 30, 11, 25}, with initial centroids 2 and 4.
175. 🔵 ⭐(2024) Points: O1(2, 4), O2(4, 6), O3(6, 8), O4(10, 4), O5(12, 4). Do one iteration of k-means with O2 and O5 as the initial centres and Euclidean distance. Give the new centres.
176. 🔵 ⭐(2023) Do one iteration of k-means on the 3-D points (1,2,2), (2,4,1), (2,3,1), (6,3,8), (5,2,9), (1,4,3), with initial centres C1 = (1,2,3) and C2 = (3,4,5) and **Manhattan** distance. How do you handle a tie?
177. 🔵 Run k-means to convergence on A(1,1), B(1.5,2), C(3,4), D(5,7), E(3.5,5), F(4.5,5), G(3.5,4.5), with k = 2 and initial centroids A and D.
178. 🟢 How do you choose k? Explain the elbow method and the silhouette score.
179. 🟢 Give 4 limitations of k-means. How do k-means++ and k-medoids help?
180. 🟢 Explain agglomerative vs divisive hierarchical clustering. What is a dendrogram, and how do you get k clusters from it?
181. 🟢 Define single, complete, average and centroid linkage. What is the chaining effect?
182. 🔵 For the 1-D points A = 1, B = 2, C = 5, D = 6, E = 12, perform agglomerative clustering with (a) single linkage and (b) complete linkage. Draw both dendrograms with their heights.
183. 🔵 ⭐(2024) Cluster P1(1, 1), P2(1.5, 1.5), P3(5, 5), P4(3, 4) using complete linkage and Euclidean distance. Draw the dendrogram.
184. 🔵 Redo Q183 with single linkage. Do the merge heights change? Does the final structure change?
185. 🟢 Compare k-means and hierarchical clustering in a table (k needed in advance, complexity, determinism, cluster shapes).

✅ **Checkpoint 6:** the whole syllabus is covered.

---

## LEVEL 18: Mixed exam-style challenges (think across units)

186. 🟢 You have 10,000 rows and 500 features, and the test error is much higher than the training error. Give a step-by-step plan covering preprocessing, model choice, regularisation and validation.
187. 🟢 Choose the best algorithm for each, and justify: (a) an interpretable loan-approval rule set, (b) spam filtering with a huge vocabulary, (c) customer segmentation without labels, (d) predicting salary from experience, (e) image classification with complex boundaries.
188. 🟢 Compare kNN, decision trees, Naive Bayes, logistic regression and SVM on training speed, prediction speed, interpretability, need for scaling, and boundary shape.
189. 🔵 A model predicts 95 of 100 emails as "not spam" and gets 95% accuracy, but all 5 real spams were missed. Build the confusion matrix and compute precision, recall and F1 for the spam class. What does this teach you?
190. 🟢 Logistic regression and the perceptron both draw linear boundaries. What's the difference between them?
191. 🟢 Show how Lasso performs feature selection and PCA performs feature extraction. Why might you prefer one over the other?
192. 🟢 Explain how gradient descent shows up in linear regression, logistic regression and neural networks. What changes between them, and what stays the same?
193. 🟢 Why do kNN and k-means both depend heavily on the distance metric and on scaling? Give a numeric example where scaling changes kNN's answer.
194. 🟢 Relate the bias-variance trade-off to (a) k in kNN, (b) the depth of a decision tree, (c) λ in Ridge, (d) C in SVM.

---

## LEVEL 19: Full mock paper (3 hours, 75 marks, time yourself)

**Section A: attempt all (7 × 5 = 35)**

195. (a) Define ML (Mitchell) and differentiate supervised from reinforcement learning. **(5)**
     (b) Normalise [10, 20, 30, 50] with min-max scaling and with z-scores. Why does kNN need this? **(5)**
     (c) Fit a least-squares line to x = [1, 3, 5, 7], y = [4, 8, 9, 15] and predict y at x = 9. Compute R². **(5)**
     (d) Write the steps of PCA. If the eigenvalues are 6, 3 and 1, what's the PVE of PC1 and PC2? **(5)**
     (e) For a confusion matrix with TP = 50, FP = 10, FN = 20, TN = 120, compute accuracy, precision, recall, specificity and F1. **(5)**
     (f) Explain overfitting and write the cost function for Ridge-regularised linear regression. **(5)**
     (g) Classify (5, 5) with kNN, k = 3, using the training points (1,1) A, (2,3) A, (6,6) B, (7,5) B, (4,4) A. **(5)**

**Section B: attempt any 4 (4 × 10 = 40)**

196. (a) Compute the information gain of every attribute in the PlayTennis data and build the full ID3 tree. **(8)** (b) Define the Gini index. **(2)**
197. (a) Use Naive Bayes to classify a Yellow Imported SUV using the car-theft data from Q124. **(6)** (b) Explain the zero-frequency problem and Laplace smoothing. **(4)**
198. (a) Design an MLP for XOR with weights and verify it. **(5)** (b) Explain backpropagation and write the update equations. **(5)**
199. (a) Explain SVM: margin, support vectors, soft margin and the kernel trick. **(6)** (b) Logistic regression on x = [1, 2, 3, 4] with y = [0, 0, 1, 1], starting from θ = 0 with α = 0.5: do one gradient descent iteration. **(4)**
200. (a) Run k-means with k = 2 on (1, 1), (2, 1), (4, 3), (5, 4), (1, 2), (6, 5), using initial centres (1, 1) and (6, 5), until convergence. **(6)** (b) Single linkage vs complete linkage, with diagrams. **(4)**
201. (a) Compare filter, wrapper and embedded feature selection. **(5)** (b) Compare hold-out, LOOCV and k-fold cross-validation. Which has the highest variance? **(5)**

🏁 **If you can do Q195–201 comfortably within 3 hours, you're exam-ready.**

---

### Progress tracker
| Level | Topic | Questions | Done? |
|---|---|---|---|
| 0 | Maths warm-up | 1–10 | ☐ |
| 1 | Intro | 11–26 | ☐ |
| 2–5 | Regression | 27–58 | ☐ |
| 6 | Overfitting / regularisation | 59–69 | ☐ |
| 7–8 | Preprocessing + PCA | 70–89 | ☐ |
| 9 | Classification metrics | 90–98 | ☐ |
| 10–13 | kNN, trees, Naive Bayes, logistic | 99–138 | ☐ |
| 14–16 | Perceptron, NN, SVM | 139–167 | ☐ |
| 17 | Clustering | 168–185 | ☐ |
| 18–19 | Mixed + mock | 186–201 | ☐ |

**⚡ Short on time?** Do only the ⭐ questions plus Q31, 37, 45, 84–87, 92, 109, 123, 140, 149, 155, 161 and 174. That's about 60 questions and covers every pattern in the past papers.

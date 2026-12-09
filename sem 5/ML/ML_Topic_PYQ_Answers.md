# ML · One PYQ per topic, with answers

One representative past-year question for each topic, answered the way it would be written in the exam. Numericals were checked with a script.

Topics covered: Perceptron, K-means, SVM, PCA, Feature selection, Hierarchical clustering, k-NN.

---

## 1. Perceptron: 2019 Q7(b), 4 marks
*Write the truth table of OR and solve it using a single layer perceptron.*

**Truth table:** OR is 0 only for (0,0).

**Perceptron rule:** output y = 1 if w₁x₁ + w₂x₂ + b > 0, else 0. Update: w ← w + η(t − y)x and b ← b + η(t − y). Start with w₁ = w₂ = b = 0 and η = 1.

| Epoch | Input (x₁,x₂) | t | y | Update | w₁, w₂, b after |
|---|---|---|---|---|---|
| 1 | (0,0) | 0 | 0 | none | 0, 0, 0 |
| | (0,1) | 1 | 0 | w₂ += 1, b += 1 | 0, 1, 1 |
| | (1,0) | 1 | 1 | none | 0, 1, 1 |
| | (1,1) | 1 | 1 | none | 0, 1, 1 |
| 2 | (0,0) | 0 | 1 | b −= 1 | 0, 1, 0 |
| | (0,1) | 1 | 1 | none | 0, 1, 0 |
| | (1,0) | 1 | 0 | w₁ += 1, b += 1 | 1, 1, 1 |
| | (1,1) | 1 | 1 | none | 1, 1, 1 |
| 3 | (0,0) | 0 | 1 | b −= 1 | 1, 1, 0 |
| | rest | | correct | none | 1, 1, 0 |
| 4 | all 4 | | correct | none | **1, 1, 0** |

**Result:** w₁ = 1, w₂ = 1, b = 0 (no errors in epoch 4, so it has converged). Check: (0,0) → 0, (0,1) → 1, (1,0) → 1, (1,1) → 2 > 0 → 1. ✓

---

## 2. K-means: 2024 Q1(c), 5 marks
*Cluster the 5 objects into 2 clusters with one iteration of k-means. Initial centres are objects 2 and 5.*

Initial centres: C₁ = (4,6) and C₂ = (12,4).

| Object | (x,y) | d to C₁ | d to C₂ | Cluster |
|---|---|---|---|---|
| 1 | (2,4) | √8 = 2.83 | 10 | C₁ |
| 2 | (4,6) | 0 | 8.25 | C₁ |
| 3 | (6,8) | √8 = 2.83 | √52 = 7.21 | C₁ |
| 4 | (10,4) | √40 = 6.32 | 2 | C₂ |
| 5 | (12,4) | 8.25 | 0 | C₂ |

**New centres (mean of each cluster)**
- C₁ = ((2+4+6)/3, (4+6+8)/3) = **(4, 6)**
- C₂ = ((10+12)/2, (4+4)/2) = **(11, 4)**

Clusters: {1, 2, 3} and {4, 5}.

---

## 3. SVM: 2025 Q5(a), 5 marks
*Which points are support vectors? Discuss the maximal margin classifier for data that is not linearly separable.*

- **Maximal margin classifier:** it picks the separating hyperplane that has the **largest margin**, the largest distance to the nearest training points.
- **Support vectors:** the training points **closest to the hyperplane**, lying exactly on the margin boundaries. They alone determine the hyperplane. If you move or delete any other point, the hyperplane does not change.
- **Non-separable data:** a maximal margin classifier (hard margin) needs a perfect separating hyperplane. If the classes overlap, no such hyperplane exists, so it fails. It is also very sensitive to outliers.
- **Remedies:**
  1. **Soft margin (support vector classifier):** allow some points to be on the wrong side or inside the margin, using slack variables ξ. The parameter C controls the trade-off between a wide margin and misclassification.
  2. **Kernel trick (SVM):** map the data to a higher-dimensional space (polynomial or RBF kernel), where it becomes linearly separable.

---

## 4. PCA: 2025 Q7(a), 5 marks
*What is PCA? Enumerate its steps.*

**PCA** is an unsupervised dimensionality-reduction technique. It transforms correlated features into a smaller set of **uncorrelated variables called principal components**. The components are ordered by the amount of variance they capture, so the most information is kept with fewer dimensions.

**Steps**
1. **Standardise** the data (subtract the mean, and scale if needed).
2. Compute the **covariance matrix** of the features.
3. Compute the **eigenvalues and eigenvectors** of the covariance matrix.
4. **Sort** the eigenvalues in descending order and choose the top k eigenvectors. These are the principal components.
5. Form the projection matrix W from the chosen eigenvectors.
6. **Project** the data: Z = X·W. This gives the new data with k dimensions.

---

## 5. Feature selection: 2025 Q6(a), 5 marks
*Discuss the importance of feature selection. Describe the strategies followed.*

**Importance**
- Reduces over-fitting, because there is less noise and redundancy.
- Improves accuracy and generalisation.
- Cuts training time and computing cost.
- Makes the model simpler and easier to interpret.
- Reduces the curse of dimensionality.

**Strategies**
1. **Filter methods:** rank features with a statistical score, independent of any model. Examples: correlation, chi-square, information gain. They are fast, but they ignore feature interactions and the model used.
2. **Wrapper methods:** search for the best feature subset by training the model on each candidate and checking its performance. Examples: forward selection, backward elimination, recursive feature elimination. They are accurate but computationally expensive.
3. **Embedded methods:** selection happens during model training. Examples: Lasso (L1), which shrinks some weights to zero, and feature importance in decision trees.

---

## 6. Hierarchical clustering: 2024 Q2(b), 6 marks
*Cluster the points with complete linkage in agglomerative clustering (Euclidean distance).*

Points: P₁(1,1), P₂(1.5,1.5), P₃(5,5), P₄(3,4).

**Distance matrix**

| | P₁ | P₂ | P₃ | P₄ |
|---|---|---|---|---|
| P₁ | 0 | 0.71 | 5.66 | 3.61 |
| P₂ | | 0 | 4.95 | 2.92 |
| P₃ | | | 0 | 2.24 |
| P₄ | | | | 0 |

Complete linkage uses **the maximum** distance between members of two clusters.

**Step 1:** the smallest distance is 0.71, so merge **{P₁, P₂}**.
- d({P₁,P₂}, P₃) = max(5.66, 4.95) = 5.66
- d({P₁,P₂}, P₄) = max(3.61, 2.92) = 3.61
- d(P₃, P₄) = 2.24

**Step 2:** the smallest is 2.24, so merge **{P₃, P₄}**.
- d({P₁,P₂}, {P₃,P₄}) = max(5.66, 3.61, 4.95, 2.92) = 5.66

**Step 3:** merge the two clusters at **5.66**.

**Dendrogram**
```
 5.66 ┤        ┌──────────────┐
      │        │              │
 2.24 ┤        │          ┌───┴───┐
 0.71 ┤    ┌───┴───┐      │       │
      │    │       │      │       │
      └────P₁──────P₂─────P₃──────P₄
```

---

## 7. k-NN: 2023 Q4(a), 4 marks
*Apply k-NN with K = 3 to predict the class of X = (a = 3, b = 7). Use Euclidean distance.*

| a | b | Class | Distance to X(3,7) |
|---|---|---|---|
| 7 | 7 | False | √(16 + 0) = **4** |
| 7 | 4 | False | √(16 + 9) = **5** |
| 3 | 4 | True | √(0 + 9) = **3** |
| 1 | 4 | True | √(4 + 9) = **3.61** |

**3 nearest neighbours:** (3,4) True at 3, (1,4) True at 3.61 and (7,7) False at 4.

**Vote:** 2 True against 1 False, so X is classified as **True**.

**Heads-up:** the 2025 version of this question (X = (3,6), K = 3) has a **tie at the third neighbour**. (6,5) Negative and (2,3) Positive are both exactly √10 = 3.16 away. If that appears, say that the third neighbour is tied and state your tie-break rule. For example, "the result is Negative if (6,5) is taken, Positive if (2,3) is taken".

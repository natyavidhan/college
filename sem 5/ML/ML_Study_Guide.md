# Machine Learning (DSC-17): 4-Hour Crash Course

Source: the official DU syllabus (`DU_Official_Syllabus_DSC17_ML.pdf`) plus the 2024-25 guidelines (`guidelines.pdf`).
Past-paper patterns: `PYQs/ML_PYQs_Transcribed.md`

> **How to use this:** read each unit top to bottom. The **🧠 intuition** boxes are what make it stick. The **✍️ worked examples** are what exams ask. At the end of each unit, try the **❓ questions** before opening the answers.

## ⏱️ Your 4-hour plan

| Time | Unit | Why |
|---|---|---|
| 0:00 – 0:20 | Unit 1: Intro | Easy theory marks (definitions, supervised vs unsupervised vs RL) |
| 0:20 – 0:55 | Unit 2: Preprocessing + PCA | Scaling numericals; PCA is a favourite long question |
| 0:55 – 1:45 | Unit 3: Regression | Least-squares numerical, gradient descent, overfitting, R²/MSE |
| 1:45 – 3:15 | Unit 4: Classification | The biggest unit: ID3, Naive Bayes, confusion matrix, kNN, perceptron, SVM |
| 3:15 – 3:45 | Unit 5: Clustering | k-means numerical, single/complete linkage dendrogram |
| 3:45 – 4:00 | Formula sheet (end of file) | Re-read once before sleeping and once on waking |

---

# UNIT 1: Introduction

## 1.1 What is Machine Learning?

**Tom Mitchell's definition (memorise it word for word):**
> A computer program is said to **learn** from experience **E** with respect to some class of tasks **T** and performance measure **P**, if its performance at tasks in T, as measured by P, improves with experience E.

Example (spam filter): **T** = classify emails as spam or not spam. **P** = % of emails classified correctly. **E** = a database of emails labelled by humans.

Example (checkers): **T** = playing checkers. **P** = % of games won. **E** = playing practice games against itself.

🧠 **Intuition:** in traditional programming, *rules + data → answers*. In ML, *data + answers → rules* (the model learns the rules).

## 1.2 Key elements / terminology

| Term | Meaning |
|---|---|
| **Instance / example / sample** | one row of data |
| **Feature / attribute / predictor (x)** | an input column, e.g. age or income |
| **Label / target / response (y)** | what we want to predict |
| **Training set** | data used to fit the model |
| **Test set** | unseen data used to estimate real-world performance |
| **Validation set** | data used to tune hyperparameters (k in kNN, λ in ridge) |
| **Model / hypothesis h(x)** | the learned function mapping x to y |
| **Hypothesis space H** | the set of all models the algorithm may choose from |
| **Parameters** | learned from the data (weights β, w) |
| **Hyperparameters** | set by you before training (learning rate α, k, λ, tree depth) |
| **Loss / cost function** | measures how wrong the model is (MSE, cross-entropy) |
| **Generalisation** | performing well on *unseen* data, which is the real goal |
| **Inductive bias** | assumptions the learner makes in order to generalise (e.g. "the relationship is linear") |

**Key components of every ML algorithm** = **Representation** (what the model looks like) + **Evaluation** (the loss/metric) + **Optimisation** (how to search for the best model, e.g. gradient descent).

**Steps in an ML project:** collect data → preprocess (clean, scale, select features) → split train/test → choose model → train → evaluate → tune → deploy.

## 1.3 Types of learning

### Supervised learning: learning *with a teacher*
- Data has labels: pairs (x, y).
- **Regression**: y is continuous (house price, temperature).
- **Classification**: y is a category (spam/ham, digit 0–9).
- Algorithms: linear/logistic regression, decision trees, Naive Bayes, kNN, SVM, neural nets.

### Unsupervised learning: *no labels*, find structure
- Only x is given.
- **Clustering** (customer segmentation: k-means, hierarchical).
- **Dimensionality reduction** (PCA).
- **Association rules** (market-basket analysis: "people who buy bread buy butter").
- **Density estimation / anomaly detection**.

### Semi-supervised learning
A few labelled examples plus many unlabelled ones (e.g. photo tagging).

### Reinforcement learning (RL): learning by *trial and error* with rewards
- An **agent** acts in an **environment**. At each step it observes **state s**, takes **action a**, and receives a **reward r** plus the next state.
- Goal: learn a **policy π(s) → a** that maximises **cumulative (discounted) reward**: R = r₀ + γr₁ + γ²r₂ + …, where 0 ≤ γ < 1.
- No correct answer is given per step, only delayed reward. This creates the **credit assignment problem** (which earlier action caused the reward?).
- **Exploration vs exploitation**: try new actions to discover better ones, or use the best known action?
- Examples: game playing (chess, Go, AlphaGo), robot walking, self-driving cars, elevator scheduling.
- Algorithms (names only): Q-learning, value iteration, policy gradient.

| | Supervised | Unsupervised | Reinforcement |
|---|---|---|---|
| Data | labelled (x, y) | unlabelled x | states, actions, rewards |
| Feedback | correct answer for each input | none | delayed scalar reward |
| Goal | predict y | find hidden structure | maximise long-term reward |
| Example | spam detection | customer segmentation | game-playing agent |

## 1.4 Applications of ML
Spam filtering, recommendation systems (Netflix, Amazon), face/speech recognition (Siri), medical diagnosis, fraud detection, self-driving cars, machine translation, stock prediction, credit scoring, OCR/handwriting recognition, search ranking, chatbots/LLMs.

## ❓ Unit 1 questions
1. Define ML using Mitchell's definition and identify T, P, E for a handwriting-recognition system.
2. Differentiate supervised, unsupervised and reinforcement learning, with one example each.
3. Is predicting tomorrow's temperature regression or classification? What about predicting "hot/mild/cold"?
4. What's the difference between a parameter and a hyperparameter?

<details><summary>Answers</summary>

1. T = recognising/classifying handwritten words in images. P = % of words correctly classified. E = a database of handwritten words with their labels.
2. See the table in 1.3.
3. Temperature value: regression (continuous). Hot/mild/cold: classification (discrete categories).
4. Parameters are learned from data (weights). Hyperparameters are set before training (α, k, λ).
</details>

---

# UNIT 2: Preprocessing

## 2.1 Feature scaling

🧠 **Why?** Features on different scales (salary ≈ 50,000, age ≈ 30) cause:
- **Distance-based algorithms** (kNN, k-means, SVM) to be dominated by the larger-scale feature.
- **Gradient descent** to zig-zag slowly (the loss surface looks like an elongated ellipse instead of a round bowl).
- PCA to be dominated by large-variance features.
- Trees do **not** need scaling, because they split on one feature at a time.

| Method | Formula | Result |
|---|---|---|
| **Min-max normalisation** | x' = (x − min) / (max − min) | range [0, 1] |
| Min-max to [a, b] | x' = a + (x − min)(b − a)/(max − min) | range [a, b] |
| **Standardisation (z-score)** | x' = (x − μ) / σ | mean 0, std 1 |
| Mean normalisation | x' = (x − μ) / (max − min) | roughly [−1, 1] |
| Robust scaling | x' = (x − median) / IQR | resistant to outliers |
| Decimal scaling | x' = x / 10ʲ (smallest j so that max\|x'\| < 1) | |

**When to use which?** Min-max is sensitive to outliers (one huge value squashes everything else). Z-score is better when there are outliers or the data is roughly Gaussian.

✍️ **Worked example.** x = [20, 30, 50, 100]
- Min-max: min = 20, max = 100, range = 80 → [0, 0.125, 0.375, 1]
- Z-score: μ = 50, σ (population) = √((900 + 400 + 0 + 2500)/4) = √950 = 30.82 → [−0.973, −0.649, 0, 1.622]

## 2.2 Feature selection

🧠 **Why?** Irrelevant or redundant features lead to the curse of dimensionality, overfitting, slower training and less interpretability. Choose a **subset** of the original features. (Contrast: feature *extraction* like PCA creates **new** features.)

### Three families
1. **Filter methods**: score each feature independently of any model, keep the top ones.
   - Correlation coefficient (with the target), chi-square test, information gain / mutual information, variance threshold (drop near-constant features), ANOVA F-test.
   - ✅ Fast, model-independent. ❌ Ignore feature interactions.
2. **Wrapper methods**: use a model's performance to evaluate *subsets*.
   - **Forward selection**: start with none, add the best feature one at a time.
   - **Backward elimination**: start with all, remove the worst one at a time.
   - **Recursive Feature Elimination (RFE)**, exhaustive best-subset search.
   - ✅ Accurate, capture interactions. ❌ Expensive (best subset needs 2ᵖ models), risk of overfitting.
3. **Embedded methods**: selection happens during training.
   - **Lasso (L1)** shrinks some coefficients exactly to 0, which removes those features.
   - Decision-tree feature importance.
   - ✅ A good balance of speed and accuracy.

ISLR (ch. 6.1) covers **subset selection**:
- **Best subset**: fit all 2ᵖ models and choose the best by Cp/AIC/BIC/adjusted R²/CV error.
- **Forward stepwise**: p(p+1)/2 + 1 models. **Backward stepwise**: needs n > p.
- Choose the final model with **adjusted R²**, **AIC**, **BIC**, **Cp**, or **cross-validation** (training RSS always decreases as features are added, so you can't use it).

## 2.3 Dimensionality reduction: PCA

🧠 **Intuition:** you have a cloud of points in many dimensions. PCA rotates the axes so that:
- **PC1** points in the direction of **maximum variance** (most spread or information).
- **PC2** is **orthogonal** to PC1 and captures the most of the *remaining* variance, and so on.
- Keep the first k PCs and drop the rest. You lose little information but gain far fewer dimensions.
- Picture a pancake-shaped cloud in 3D: PC1 and PC2 lie along the pancake, PC3 is its thin thickness, so you can drop PC3.

**PCA is unsupervised** (it ignores y). The PCs are **linear combinations** of the original features and are **uncorrelated** with each other.

### PCA algorithm (write these steps in the exam)
1. **Standardise** the data (mean-centre; also scale if the units differ).
2. Compute the **covariance matrix** C = (1/(n−1)) XᵀX (with X centred).
3. Find the **eigenvalues λ** and **eigenvectors v** of C: solve det(C − λI) = 0.
4. **Sort** eigenvectors by eigenvalue, largest first.
5. Choose the top **k** (using explained variance).
6. **Project**: Z = X_centred · V_k.

**Proportion of variance explained (PVE)** by PC j = λⱼ / Σλ. Use a **scree plot** (eigenvalue vs component number, look for the "elbow") or keep enough PCs for about 90–95% cumulative PVE.

✍️ **Worked example (a classic exam numerical).** Data: x₁ = (4, 8, 13, 7), x₂ = (11, 4, 5, 14). Find PC1.

1. Means: x̄₁ = 32/4 = **8**, x̄₂ = 34/4 = **8.5**
2. Centred data: x₁ − 8 = (−4, 0, 5, −1), x₂ − 8.5 = (2.5, −4.5, −3.5, 5.5)
3. Covariance (divide by n − 1 = 3):
   - var(x₁) = (16 + 0 + 25 + 1)/3 = **14**
   - var(x₂) = (6.25 + 20.25 + 12.25 + 30.25)/3 = **23**
   - cov(x₁, x₂) = (−10 + 0 − 17.5 − 5.5)/3 = **−11**
   - C = [[14, −11], [−11, 23]]
4. Characteristic equation: (14 − λ)(23 − λ) − 121 = 0 → λ² − 37λ + 201 = 0
   λ = (37 ± √(1369 − 804))/2 = (37 ± 23.77)/2 → **λ₁ = 30.385**, **λ₂ = 6.615**
5. Eigenvector for λ₁: (14 − 30.385)v₁ − 11v₂ = 0 → v₂ = −1.4896 v₁ → v = (1, −1.4896), normalised = **(0.5574, −0.8303)**
6. Project each centred point onto e₁ = (0.5574, −0.8303):
   - Point 1: 0.5574(−4) − 0.8303(2.5) = **−4.305**
   - Points 2–4: **3.736, 5.693, −5.124**
7. PVE of PC1 = 30.385 / 37 = **82.1%**

**PCA limitations:** linear only, sensitive to scaling, the PCs are hard to interpret, and maximum variance isn't always maximum class separation (PCA ignores labels).

## ❓ Unit 2 questions
1. Normalise [200, 300, 400, 600, 1000] using min-max to [0, 1], and also to [−1, 1].
2. Differentiate filter and wrapper feature-selection methods.
3. Why should data be standardised before PCA?
4. Feature selection vs feature extraction?
5. Eigenvalues of C are 5, 3, 1.5, 0.5. How many PCs do you need to retain 80% of the variance?

<details><summary>Answers</summary>

1. min = 200, range = 800 → [0, 0.125, 0.25, 0.5, 1]. For [−1, 1] use x' = −1 + 2(x − min)/range → [−1, −0.75, −0.5, 0, 1].
2. Filter methods: a statistical score per feature, independent of the model; fast. Wrapper methods: search subsets using model performance; accurate but expensive.
3. PCA maximises variance, so a feature with large units (e.g. salary) would dominate PC1 just because of scale.
4. Selection keeps a subset of the original features. Extraction (PCA) builds new features as combinations of the old ones.
5. Total = 10. PC1 = 50%, PC1 + PC2 = 80%, so you need **2** PCs.
</details>

---

# UNIT 3: Regression

## 3.1 Simple linear regression (one variable)

Model: **ŷ = β₀ + β₁x**, where β₀ is the intercept and β₁ is the slope (the change in y per unit of x).

🧠 Fit the line that minimises the **sum of squared vertical errors** (residuals eᵢ = yᵢ − ŷᵢ).
**RSS = Σ(yᵢ − β₀ − β₁xᵢ)²**. Set its derivatives to 0 to get the **least-squares estimates**:

> **β₁ = Σ(xᵢ − x̄)(yᵢ − ȳ) / Σ(xᵢ − x̄)²**
> **β₀ = ȳ − β₁x̄**

Equivalently, β₁ = (nΣxy − ΣxΣy) / (nΣx² − (Σx)²).

✍️ **Worked example.** x = [1, 2, 3, 4, 5], y = [2, 4, 5, 4, 5]

| x | y | x−x̄ | y−ȳ | (x−x̄)(y−ȳ) | (x−x̄)² | ŷ | e = y−ŷ | e² |
|---|---|---|---|---|---|---|---|---|
| 1 | 2 | −2 | −2 | 4 | 4 | 2.8 | −0.8 | 0.64 |
| 2 | 4 | −1 | 0 | 0 | 1 | 3.4 | 0.6 | 0.36 |
| 3 | 5 | 0 | 1 | 0 | 0 | 4.0 | 1.0 | 1.00 |
| 4 | 4 | 1 | 0 | 0 | 1 | 4.6 | −0.6 | 0.36 |
| 5 | 5 | 2 | 1 | 2 | 4 | 5.2 | −0.2 | 0.04 |
| | | | | **Σ = 6** | **Σ = 10** | | | **Σ = 2.4** |

x̄ = 3, ȳ = 4 → **β₁ = 6/10 = 0.6**, **β₀ = 4 − 0.6·3 = 2.2** → **ŷ = 2.2 + 0.6x**. Prediction at x = 6: ŷ = 5.8.

Metrics: RSS = 2.4, TSS = Σ(y − ȳ)² = 4 + 0 + 1 + 0 + 1 = 6.
- **MSE** = 2.4/5 = 0.48
- **RMSE** = 0.693
- **MAE** = (0.8 + 0.6 + 1 + 0.6 + 0.2)/5 = 0.64
- **R²** = 1 − 2.4/6 = **0.6**: the model explains 60% of the variance in y.

**Assumptions of linear regression (LINE):** **L**inearity, **I**ndependence of errors, **N**ormality of errors, **E**qual variance (homoscedasticity), plus no multicollinearity in the multiple-variable case.

ISLR extras (3.1): **standard error** of β₁, **confidence interval** β₁ ± 2·SE(β₁), the **hypothesis test** H₀: β₁ = 0 using the t-statistic t = β₁/SE(β₁) and its **p-value**, and **RSE** = √(RSS/(n−2)).

## 3.2 Multiple linear regression

**ŷ = β₀ + β₁x₁ + β₂x₂ + … + βₚxₚ**, or in matrix form **ŷ = Xβ** (X has a leading column of 1s).

**Normal equation (closed form):** **β = (XᵀX)⁻¹Xᵀy**
- ✅ No α to choose, no iterations. ❌ Inverting XᵀX costs O(p³), which is slow for many features, and fails if XᵀX is singular (multicollinearity, or p > n).

🧠 Interpretation: βⱼ = the average change in y for a one-unit increase in xⱼ, **holding all other features constant**.

- **F-statistic** tests H₀: β₁ = … = βₚ = 0, i.e. whether *any* predictor is useful.
- **Adjusted R²** = 1 − (1 − R²)(n − 1)/(n − p − 1). It penalises useless features, whereas plain R² never decreases when you add one.
- **Polynomial regression** (ŷ = β₀ + β₁x + β₂x²) is still *linear* regression, because it is linear in the β's.
- **Qualitative predictors** are handled with dummy variables (0/1). **Interaction terms** look like x₁x₂.

## 3.3 Gradient descent

🧠 **Intuition:** you're blindfolded on a hill and want to reach the valley. Feel the slope under your feet and take a step downhill. Repeat. The **learning rate α** is your step size.

Cost function: **J(θ₀, θ₁) = (1/2m) Σ(h(xᵢ) − yᵢ)²**, where h(x) = θ₀ + θ₁x.

Update rule (repeat until convergence, updating **all θ simultaneously**):
> **θⱼ := θⱼ − α · ∂J/∂θⱼ**
> ∂J/∂θ₀ = (1/m) Σ(h(xᵢ) − yᵢ)
> ∂J/∂θ₁ = (1/m) Σ(h(xᵢ) − yᵢ)·xᵢ

General multivariable form: θⱼ := θⱼ − α(1/m) Σ(h(xᵢ) − yᵢ)xᵢⱼ

**Choosing α:** if it's too small, convergence is very slow. If it's too large, you overshoot and diverge (J increases). Plot J against the number of iterations; it should decrease every iteration.

**Variants:**
| Type | Uses per update | Pros/cons |
|---|---|---|
| **Batch GD** | all m examples | stable but slow on big data |
| **Stochastic GD (SGD)** | 1 random example | fast, noisy, can escape local minima |
| **Mini-batch GD** | b examples (e.g. 32) | the best of both; standard in deep learning |

For linear regression J is **convex** (bowl-shaped), so gradient descent reaches the global minimum. Feature scaling makes it converge faster.

✍️ **Worked example: one step.** Use the data from 3.1 with θ₀ = θ₁ = 0 and α = 0.01, so h(x) = 0 for every point.
- ∂J/∂θ₀ = (1/5)Σ(0 − y) = −20/5 = −4
- ∂J/∂θ₁ = (1/5)Σ(0 − y)x = −(2 + 8 + 15 + 16 + 25)/5 = −66/5 = −13.2
- θ₀ = 0 − 0.01(−4) = **0.04**; θ₁ = 0 − 0.01(−13.2) = **0.132**

**Gradient descent vs normal equation:** GD needs α and iterations but scales to huge p. The normal equation needs neither but costs O(p³).

## 3.4 Overfitting, underfitting, bias-variance

🧠 **Intuition:**
- **Underfitting (high bias):** the model is too simple, e.g. a straight line through curved data. Error is high on train *and* test.
- **Overfitting (high variance):** the model is too complex, e.g. a degree-15 polynomial wiggling through every point. It memorises the noise. Train error is very low but test error is high.
- **Just right:** captures the pattern, not the noise.

**Bias-variance trade-off:** Expected test error = **Bias² + Variance + Irreducible error (σ²)**.
- **Bias** = error from wrong or oversimplified assumptions.
- **Variance** = how much the model would change if trained on a different dataset.
- More flexibility lowers bias but raises variance. Test error is **U-shaped** as flexibility grows, while training error keeps decreasing.

**How to fix overfitting:** get more data, reduce features (feature selection or PCA), use **regularisation**, use **cross-validation** to pick complexity, stop early, prune trees, use dropout (neural nets).
**How to fix underfitting:** add features or polynomial terms, use a more complex model, reduce λ.

**Cross-validation:**
- **k-fold CV:** split the data into k folds; train on k−1, test on the remaining one; repeat k times and average the error.
- **LOOCV:** k = n.

## 3.5 Regularisation (shrinkage, ISLR 6.2.1)

🧠 Add a **penalty for large coefficients** to the cost, so the model can't use extreme weights to chase noise.

| | **Ridge (L2)** | **Lasso (L1)** |
|---|---|---|
| Minimise | RSS + **λΣβⱼ²** | RSS + **λΣ\|βⱼ\|** |
| Effect | shrinks all β toward 0, never exactly 0 | shrinks, and sets some β **exactly to 0** |
| Feature selection? | No (keeps all features) | **Yes** (sparse model) |
| Best when | many small or medium effects, multicollinearity | only a few features matter |
| Constraint shape | circle (Σβ² ≤ s) | diamond (Σ\|β\| ≤ s), whose corners lie on the axes, giving zeros |

- **λ = 0** gives ordinary least squares. **λ → ∞** pushes all β → 0 (an intercept-only model).
- Choose λ with **cross-validation**.
- Don't penalise the intercept β₀. **Standardise the features first** (the penalty depends on scale).
- **Elastic Net** = L1 + L2.
- Increasing λ lowers variance and raises bias.

## 3.6 Regression evaluation metrics

| Metric | Formula | Notes |
|---|---|---|
| **MAE** | (1/n)Σ\|y − ŷ\| | robust to outliers, same units as y |
| **MSE** | (1/n)Σ(y − ŷ)² | punishes large errors heavily |
| **RMSE** | √MSE | same units as y |
| **R²** | 1 − RSS/TSS | proportion of variance explained; 1 is perfect, 0 is no better than predicting ȳ (can be negative on test data) |
| **Adjusted R²** | 1 − (1 − R²)(n − 1)/(n − p − 1) | penalises extra predictors |
| **RSE** | √(RSS/(n − p − 1)) | |
| MAPE | (100/n)Σ\|(y − ŷ)/y\| | percentage error |

Here RSS = Σ(y − ŷ)² and TSS = Σ(y − ȳ)².

## ❓ Unit 3 questions
1. Fit y = β₀ + β₁x to x = [1, 2, 3, 4], y = [3, 5, 7, 9]. What's R²?
2. Explain why too large a learning rate causes divergence.
3. Why does Lasso give exactly-zero coefficients but Ridge doesn't?
4. A model has 99% training accuracy and 60% test accuracy. Diagnose it and suggest 3 fixes.
5. Why is polynomial regression still called *linear* regression?
6. Actual y = [3, −0.5, 2, 7], predicted = [2.5, 0, 2, 8]. Compute MAE, MSE and RMSE.

<details><summary>Answers</summary>

1. x̄ = 2.5, ȳ = 6, Σ(x−x̄)(y−ȳ) = (−1.5)(−3) + (−0.5)(−1) + (0.5)(1) + (1.5)(3) = 10, Σ(x−x̄)² = 5 → β₁ = 2, β₀ = 1. The fit is perfect, so R² = 1.
2. Each step overshoots the minimum and lands higher up the other side of the bowl, so J grows every iteration.
3. The L1 constraint region is a diamond with corners on the axes. The RSS ellipse usually first touches it at a corner, where some βⱼ = 0. The L2 circle has no corners.
4. Overfitting (high variance). Fixes: more data, regularisation, fewer features, cross-validation, a simpler model.
5. It's linear in the parameters β. The x², x³ terms are just new features.
6. Errors = [0.5, −0.5, 0, −1]. MAE = 2/4 = 0.5. MSE = (0.25 + 0.25 + 0 + 1)/4 = 0.375. RMSE = 0.612.
</details>

---

# UNIT 4: Classification (the biggest unit, about 30–40% of marks)

## 4.1 Decision trees (Mitchell ch. 3: ID3)

🧠 **Intuition:** a flowchart of questions ("Outlook = Sunny? → Humidity high? → No"). Each internal node tests one attribute, each branch is an outcome, and each leaf is a class. Learning the tree means **choosing which question to ask first**: pick the one that makes the children *purest*.

**Entropy** (impurity) of a set S with class proportions pᵢ:
> **Entropy(S) = −Σ pᵢ log₂ pᵢ**

For 2 classes it's 0 when pure, 1 when 50/50. Remember: E(9+, 5−) = 0.940, E(3+, 3−) = 1, E(4+, 0−) = 0.

**Information gain** = the reduction in entropy from splitting on attribute A:
> **Gain(S, A) = Entropy(S) − Σᵥ (|Sᵥ|/|S|) · Entropy(Sᵥ)**

**ID3 algorithm:**
1. If all examples have the same class, return a leaf with that class.
2. If no attributes are left, return a leaf with the majority class.
3. Otherwise, choose the attribute A with the **highest information gain** as the node.
4. For each value v of A, create a branch with the subset Sᵥ and recurse (excluding A).

✍️ **Worked example: PlayTennis (Mitchell's dataset, the most repeated exam question).**

| Day | Outlook | Temp | Humidity | Wind | Play |
|---|---|---|---|---|---|
| D1 | Sunny | Hot | High | Weak | No |
| D2 | Sunny | Hot | High | Strong | No |
| D3 | Overcast | Hot | High | Weak | Yes |
| D4 | Rain | Mild | High | Weak | Yes |
| D5 | Rain | Cool | Normal | Weak | Yes |
| D6 | Rain | Cool | Normal | Strong | No |
| D7 | Overcast | Cool | Normal | Strong | Yes |
| D8 | Sunny | Mild | High | Weak | No |
| D9 | Sunny | Cool | Normal | Weak | Yes |
| D10 | Rain | Mild | Normal | Weak | Yes |
| D11 | Sunny | Mild | Normal | Strong | Yes |
| D12 | Overcast | Mild | High | Strong | Yes |
| D13 | Overcast | Hot | Normal | Weak | Yes |
| D14 | Rain | Mild | High | Strong | No |

- Entropy(S) for [9+, 5−] = −(9/14)log₂(9/14) − (5/14)log₂(5/14) = 0.410 + 0.530 = **0.940**
- **Outlook:** Sunny [2+, 3−] has E = 0.971; Overcast [4+, 0−] has E = 0; Rain [3+, 2−] has E = 0.971.
  Gain = 0.940 − (5/14)(0.971) − (4/14)(0) − (5/14)(0.971) = 0.940 − 0.694 = **0.246**
- **Humidity:** High [3+, 4−] has E = 0.985; Normal [6+, 1−] has E = 0.592.
  Gain = 0.940 − (7/14)(0.985) − (7/14)(0.592) = **0.151**
- **Wind:** Weak [6+, 2−] has E = 0.811; Strong [3+, 3−] has E = 1.
  Gain = 0.940 − (8/14)(0.811) − (6/14)(1) = **0.048**
- **Temp:** Gain = **0.029**
- → **Root = Outlook** (highest gain). Overcast becomes a pure "Yes" leaf.
- Recurse on Sunny [2+, 3−]: Humidity splits it perfectly (High → No, Normal → Yes), with Gain = 0.971.
- Recurse on Rain [3+, 2−]: Wind splits it perfectly (Weak → Yes, Strong → No).

Final tree:
```
Outlook
├── Sunny    → Humidity: High → No | Normal → Yes
├── Overcast → Yes
└── Rain     → Wind: Weak → Yes | Strong → No
```

Useful log values: log₂(1/2) = −1, log₂(1/3) = −1.585, log₂(2/3) = −0.585, log₂(1/4) = −2, log₂(3/4) = −0.415, log₂(1/5) = −2.322, log₂(2/5) = −1.322, log₂(3/5) = −0.737, log₂(4/5) = −0.322. To compute others: **log₂x = ln x / 0.693**.

**Other split measures:**
- **Gini index** = 1 − Σpᵢ² (used by CART; 0 when pure, 0.5 is the maximum for 2 classes). E.g. Gini(9+, 5−) = 1 − (0.413 + 0.128) = 0.459.
- **Gain ratio** (C4.5) = Gain / SplitInfo, where SplitInfo = −Σ(|Sᵥ|/|S|)log₂(|Sᵥ|/|S|). It corrects information gain's bias toward attributes with many values (e.g. "Date").

**Issues (Mitchell 3.7):**
- **Overfitting**: handled by pre-pruning (stop early: max depth, minimum samples) or **post-pruning** (reduced-error pruning, rule post-pruning).
- **Continuous attributes**: sort the values and try thresholds at midpoints where the class changes.
- **Missing values**: use the most common value or fractional examples.
- Other topics: attributes with different costs; **inductive bias** of ID3 (prefers shorter trees, with high-gain attributes near the root, i.e. Occam's razor); the hypothesis space is complete; ID3 does greedy hill-climbing with no backtracking, so it can reach a local optimum.

**Pros:** interpretable, no scaling needed, handles categorical data. **Cons:** overfits easily, unstable (small data changes give a different tree).

## 4.2 Naive Bayes classifier (Mitchell ch. 6)

**Bayes' theorem:**
> **P(h | D) = P(D | h) · P(h) / P(D)**

posterior = likelihood × prior / evidence.

- **MAP hypothesis:** h_MAP = argmax_h P(D|h)P(h). P(D) is dropped because it's the same for every h.
- **ML hypothesis:** h_ML = argmax_h P(D|h), used when all priors are equal.

🧠 **The "naive" assumption:** features are **conditionally independent given the class**. So P(x₁, x₂, …, xₙ | c) = Π P(xᵢ | c). That's rarely true in practice, but it works surprisingly well (spam filtering).

> **c_NB = argmax_c P(c) · Π P(xᵢ | c)**

✍️ **Worked example: PlayTennis.** Classify x = (Outlook = Sunny, Temp = Cool, Humidity = High, Wind = Strong).
- Priors: P(Yes) = 9/14 = 0.643, P(No) = 5/14 = 0.357
- Yes: P(Sunny|Y) = 2/9, P(Cool|Y) = 3/9, P(High|Y) = 3/9, P(Strong|Y) = 3/9
  → 0.643 × 0.222 × 0.333 × 0.333 × 0.333 = **0.0053**
- No: P(Sunny|N) = 3/5, P(Cool|N) = 1/5, P(High|N) = 4/5, P(Strong|N) = 3/5
  → 0.357 × 0.6 × 0.2 × 0.8 × 0.6 = **0.0206**
- **Answer: No.** Normalised: P(No | x) = 0.0206 / (0.0206 + 0.0053) = **0.795**

**Zero-frequency problem:** if some P(xᵢ|c) = 0, the whole product becomes 0. Fix it with **Laplace smoothing** (the m-estimate):
> P(xᵢ | c) = (n_c + 1) / (n + k)

where k is the number of possible values of the attribute. Mitchell's m-estimate is (n_c + m·p)/(n + m).

- **Continuous features:** Gaussian Naive Bayes uses P(x|c) = (1/√(2πσ²)) exp(−(x − μ)²/2σ²) with each class's μ and σ.
- **Text classification (Mitchell 6.10):** bag of words, P(word | class) = (n_k + 1)/(n + |Vocabulary|).
- **Bayes optimal classifier (Mitchell 6.7):** weights every hypothesis's prediction by its posterior. No other method using the same hypothesis space and prior knowledge can beat it on average.
- **Gibbs algorithm:** pick one hypothesis at random according to the posterior; its expected error is at most twice the Bayes optimal error.
- **Bayesian belief networks (6.11):** a DAG plus conditional probability tables, which relaxes the full independence assumption.

## 4.3 Logistic regression (ISLR 4.3)

🧠 Linear regression for classification produces values outside [0, 1]. So squash the linear output through the **sigmoid**:
> **p(x) = P(y = 1 | x) = σ(z) = 1/(1 + e⁻ᶻ)**, where z = β₀ + β₁x₁ + … + βₚxₚ

σ(0) = 0.5, σ(large positive) → 1, σ(large negative) → 0. Predict class 1 if p ≥ 0.5, i.e. if z ≥ 0. The **decision boundary** is z = 0, which is **linear**.

**Log-odds (logit) is linear:**
> log(p/(1 − p)) = β₀ + β₁x

The odds are p/(1 − p). A one-unit increase in x **multiplies the odds by e^β₁**.

**Fitting:** maximum likelihood, ℓ(β) = Π p(xᵢ)^yᵢ (1 − p(xᵢ))^(1−yᵢ). Equivalently, minimise the **log-loss / binary cross-entropy**:
> J = −(1/m) Σ[yᵢ log p(xᵢ) + (1 − yᵢ) log(1 − p(xᵢ))]

This is solved with gradient descent. The update has the same form as linear regression: θⱼ := θⱼ − α(1/m)Σ(p(xᵢ) − yᵢ)xᵢⱼ. Mean squared error isn't used because with the sigmoid it is non-convex.

✍️ **Example.** β₀ = −3, β₁ = 0.5, β₂ = 1, x = (4, 2).
z = −3 + 2 + 2 = 1 → p = 1/(1 + e⁻¹) = **0.731** → class 1.

**Multiple logistic regression** has several x's (4.3.4). **Multinomial (softmax)** handles more than 2 classes. **Confounding** (ISLR's student/default example): a coefficient's sign can flip when you add another correlated predictor.

## 4.4 k-Nearest Neighbours (Mitchell 8.1–8.2)

🧠 "Tell me who your neighbours are and I'll tell you who you are." There's **no training**: just store the data (a **lazy learner** / **instance-based learning**). To classify a query, find its k closest training points and take a **majority vote**. For regression, take the **mean** of the neighbours' values.

**Algorithm:**
1. Choose k and a distance metric (usually Euclidean).
2. Compute the distance from the query to every training point.
3. Take the k nearest.
4. Vote (classification) or average (regression).

✍️ **Example.** Training data: (1,1) A, (2,1) A, (1,2) A, (4,3) B, (5,4) B. Query q = (3,2), k = 3.
Distances: (2,1) → √2 = 1.414 A; (4,3) → 1.414 B; (1,2) → 2 A; (1,1) → 2.236 A; (5,4) → 2.828 B.
The 3 nearest are A, B, A → **class A**.

- **Choosing k:** a small k (k = 1) is noisy and overfits (high variance). A large k is oversmoothed and underfits (high bias). Pick k with cross-validation; use an **odd k** for binary problems to avoid ties; √n is a common starting point.
- **Distance-weighted kNN:** weight each vote by wᵢ = 1/d(xq, xᵢ)². Closer neighbours count more.
- **Must scale features.** Suffers from the **curse of dimensionality**: in high dimensions every point is roughly equidistant. Irrelevant features hurt it.
- Training is O(1) but prediction is O(n·d), which is slow. Speed it up with kd-trees.
- **Inductive bias:** the classification of a point is most similar to that of nearby points.
- Mitchell also covers **locally weighted regression** (8.3).

## 4.5 Perceptron (Mitchell 4.4 / Alpaydin ch. 11)

🧠 A single artificial neuron: weight the inputs, sum them, apply a threshold.
> **o = 1 if w₀ + w₁x₁ + … + wₙxₙ > 0, else 0 (or −1)**

The bias w₀ uses x₀ = 1. Geometrically, it is a **hyperplane** decision boundary.

**Perceptron learning rule:**
> **wᵢ ← wᵢ + η (t − o) xᵢ**

Here t is the target, o is the output and η is the learning rate. The weights only change when the perceptron is wrong.

- **Perceptron convergence theorem:** it converges in finitely many steps **if the data is linearly separable** (and η is small enough).
- It **can** represent AND, OR, NAND and NOR. It **cannot** represent **XOR**, which is not linearly separable. That limitation (Minsky & Papert, 1969) is why we need multilayer networks.

✍️ **AND gate solution:** w₁ = 1, w₂ = 1, w₀ = −1.5.
(0,0) → −1.5 → 0; (0,1) → −0.5 → 0; (1,0) → −0.5 → 0; (1,1) → 0.5 → 1 ✅. For **OR**, use w₀ = −0.5.

✍️ **One training step.** w = (w₀, w₁, w₂) = (0, 0, 0), η = 0.5, input (1,1) with t = 1.
net = 0 → o = 0 (output 1 only when net > 0). The perceptron is wrong, so:
wᵢ ← wᵢ + 0.5(1 − 0)xᵢ → w = (0.5, 0.5, 0.5), remembering x₀ = 1.

**Delta rule / gradient descent (Adaline):** uses the *unthresholded* output o = w·x and minimises E = ½Σ(t − o)². The update is Δwᵢ = ηΣ(t − o)xᵢ. It converges toward the best fit **even if the data is not separable**.

## 4.6 Multilayer perceptron (MLP), neural networks and backpropagation

🧠 Stack layers: **input layer → hidden layer(s) → output layer**. The hidden units learn intermediate features. With **non-linear activations**, an MLP can represent non-linear boundaries (XOR): one hidden layer is enough to approximate any continuous function (the **universal approximation theorem**). Without non-linearity, stacked linear layers collapse into a single linear layer.

**XOR with an MLP:** h₁ = OR(x₁, x₂), h₂ = NAND(x₁, x₂), output = AND(h₁, h₂).

**Activation functions:**
| Name | Formula | Range | Derivative |
|---|---|---|---|
| Step | 1 if z > 0, else 0 | {0, 1} | not differentiable, so it can't be used with backprop |
| **Sigmoid** | 1/(1 + e⁻ᶻ) | (0, 1) | σ(1 − σ) |
| Tanh | (eᶻ − e⁻ᶻ)/(eᶻ + e⁻ᶻ) | (−1, 1) | 1 − tanh² |
| **ReLU** | max(0, z) | [0, ∞) | 1 if z > 0, else 0 |
| Softmax | e^zᵢ / Σe^zⱼ | probabilities | used in the output layer for multi-class |

Sigmoid and tanh suffer from **vanishing gradients** in deep networks; ReLU fixes that.

**Forward pass:** each neuron computes a = f(Σwx + b), layer by layer.

**Backpropagation** (Mitchell 4.5): gradient descent on E = ½Σ(t_k − o_k)², using the **chain rule** to send the error backward. For sigmoid units:
1. **Output unit k:** δ_k = o_k(1 − o_k)(t_k − o_k)
2. **Hidden unit h:** δ_h = o_h(1 − o_h) Σ_k w_kh δ_k
3. **Weight update:** w_ji ← w_ji + η δ_j x_ji, where x_ji is the input from unit i to unit j.
4. Repeat for many **epochs** until the error is small.

✍️ **Mini numerical.** x = (0.05, 0.10). Hidden weights: (0.15, 0.20) and (0.25, 0.30) with b₁ = 0.35. Output weights (0.40, 0.45) with b₂ = 0.60. Target t = 0.01.
- h₁ = σ(0.15·0.05 + 0.20·0.10 + 0.35) = σ(0.3775) = **0.5933**; h₂ = σ(0.3925) = **0.5969**
- o = σ(0.40·0.5933 + 0.45·0.5969 + 0.60) = σ(1.1059) = **0.7514**
- E = ½(0.01 − 0.7514)² = **0.2748**
- δ_o = (o − t)·o(1 − o) = 0.7414 × 0.1868 = **0.1385**
- ∂E/∂w₅ = δ_o · h₁ = **0.0822**
- With η = 0.5: w₅ = 0.40 − 0.5(0.0822) = **0.3589**

(The sign convention differs from Mitchell's because here δ uses o − t; both are the same update.)

**Practical points:** a momentum term (Δw(n) = ηδx + αΔw(n−1)) helps escape local minima and speeds things up. Overfitting is handled by a validation set with early stopping, weight decay, or dropout. Backprop can get stuck in **local minima** because the error surface is non-convex. Initialise weights with **small random values**, never all zero (otherwise symmetry is never broken).

## 4.7 Support Vector Machine (ISLR ch. 9)

🧠 **Intuition:** many lines can separate two classes. Choose the one with the **widest street (margin)** between them. A wider margin means more confidence and better generalisation. Only the points on the edge of the street matter: these are the **support vectors**.

**9.1 Maximal margin classifier** (for separable data):
- Hyperplane: **w·x + b = 0**. Classify by sign(w·x + b).
- The margin hyperplanes are w·x + b = +1 and w·x + b = −1. **Margin width = 2/‖w‖**.
- Maximising the margin is equivalent to **minimising ½‖w‖²** subject to **yᵢ(w·xᵢ + b) ≥ 1** for all i.
- Distance from a point to the hyperplane = |w·x + b| / ‖w‖.

**9.2 Support vector classifier (soft margin):** real data overlaps or has outliers, so allow some violations with **slack variables ξᵢ**:
- minimise ½‖w‖² + **C** Σξᵢ subject to yᵢ(w·xᵢ + b) ≥ 1 − ξᵢ, ξᵢ ≥ 0
- ξ = 0 means the right side of the margin; 0 < ξ < 1 means inside the margin but correctly classified; ξ > 1 means misclassified.
- **C (sklearn convention):** a large C means few violations allowed (narrow margin, low bias, high variance). A small C gives a wide margin (more bias, less variance).
- ⚠️ ISLR defines a *budget* C the other way round: a large budget allows more violations (a wider margin).

**9.3 Non-linear SVM, the kernel trick:** map the data to a higher dimension where it becomes linearly separable, without ever computing the mapping explicitly. Just replace the dot products xᵢ·xⱼ with a kernel K(xᵢ, xⱼ).
- Linear: K = xᵢ·xⱼ
- **Polynomial**: K = (1 + xᵢ·xⱼ)^d
- **RBF / Gaussian**: K = exp(−γ‖xᵢ − xⱼ‖²). A large γ gives a wiggly boundary (overfitting).
- Sigmoid: tanh(κxᵢ·xⱼ + c)

Example: 1D points in the pattern − + + − (not separable). Mapping x → (x, x²) makes them separable by a horizontal line.

**9.4 More than 2 classes:**
- **One-vs-One (OvO):** K(K−1)/2 classifiers, then majority vote.
- **One-vs-All (OvR):** K classifiers; pick the class with the largest w·x + b.

**Pros:** effective in high dimensions, memory-efficient (only the support vectors are kept), versatile kernels. **Cons:** slow for large n, no direct probabilities, sensitive to C/γ and scaling.

✍️ **Example.** w = (1, 1), b = −3. Margin = 2/√2 = **1.414**. For the point (2, 2): w·x + b = 1 → class +1, and it lies **exactly on the margin**, so it's a support vector. Its distance to the hyperplane is 1/√2 = 0.707.

## 4.8 Classification evaluation metrics (Alpaydin 19.7)

**Confusion matrix (binary):**
| | Predicted + | Predicted − |
|---|---|---|
| **Actual +** | TP | FN (Type II error) |
| **Actual −** | FP (Type I error) | TN |

| Metric | Formula | Meaning |
|---|---|---|
| **Accuracy** | (TP + TN)/(TP + TN + FP + FN) | misleading with imbalanced classes |
| **Error rate** | (FP + FN)/total = 1 − accuracy | |
| **Precision** (PPV) | TP/(TP + FP) | of predicted positives, how many are real |
| **Recall / Sensitivity / TPR** | TP/(TP + FN) | of real positives, how many were caught |
| **Specificity / TNR** | TN/(TN + FP) | of real negatives, how many were correctly rejected |
| **FPR** | FP/(FP + TN) = 1 − specificity | |
| **F1-score** | 2PR/(P + R) | harmonic mean of precision and recall |

🧠 **Which matters when?** Cancer screening: **recall** (don't miss a sick patient, so FN is costly). Spam filter: **precision** (don't bin an important email, so FP is costly).

✍️ **Example.** 100 patients: TP = 40, FN = 10, FP = 5, TN = 45.
- Accuracy = 85/100 = **0.85**
- Precision = 40/45 = **0.889**
- Recall = 40/50 = **0.80**
- Specificity = 45/50 = **0.90**
- FPR = 0.10
- F1 = 2(0.889)(0.8)/(1.689) = **0.842**

**ROC curve:** plots TPR (y-axis) against FPR (x-axis) as the classification threshold varies.
- **AUC** = the area under it. 1.0 is perfect, 0.5 is random guessing (the diagonal).
- AUC = the probability that a random positive example is ranked above a random negative one.
- The top-left corner is ideal.

**Precision-recall curve:** better than ROC for heavily imbalanced data.

**Multi-class:** a K×K confusion matrix. Use **macro-average** (average each class's metric) or **micro-average** (pool all TP/FP/FN first).

**Validation methods (Alpaydin 19.6–19.7):** hold-out, k-fold CV, 5×2 CV, bootstrapping (sample n with replacement; about 63.2% of points are unique), stratification (keeps class proportions in each fold).

## ❓ Unit 4 questions
1. Compute the entropy of a set with 6 positive and 2 negative examples.
2. A set S has [5+, 5−]. Attribute A splits it into [4+, 1−] and [1+, 4−]. Find Gain(S, A).
3. Why is Naive Bayes called "naive"? What's the zero-frequency problem and its fix?
4. Why can't a single perceptron learn XOR? How does an MLP solve it?
5. What are support vectors? What happens if you remove a non-support vector?
6. TP = 70, FP = 30, FN = 10, TN = 90. Compute accuracy, precision, recall, specificity and F1.
7. Logistic vs linear regression for classification: why not use linear regression?
8. kNN with k = 1 vs k = n: what happens in each case?
9. Compare Gini index and entropy.
10. Write the weight update for the output and hidden units in backpropagation.

<details><summary>Answers</summary>

1. p = 0.75, 0.25 → −0.75(−0.415) − 0.25(−2) = 0.311 + 0.5 = **0.811**
2. E(S) = 1. E([4,1]) = −0.8 log₂0.8 − 0.2 log₂0.2 = 0.258 + 0.464 = 0.722, and the same for [1,4]. Gain = 1 − 0.5(0.722) − 0.5(0.722) = **0.278**
3. It assumes features are conditionally independent given the class. If a feature value never appears with a class in training, P = 0 and the whole product becomes 0. Fix: Laplace (add-1) smoothing.
4. XOR isn't linearly separable, and a perceptron only draws one line. An MLP's hidden layer computes OR and NAND, and the output ANDs them, giving two lines.
5. Support vectors are the points on or inside the margin; they alone define the hyperplane. Removing any other point **doesn't change** the hyperplane.
6. Total 200. Accuracy = 160/200 = 0.80. Precision = 70/100 = 0.70. Recall = 70/80 = 0.875. Specificity = 90/120 = 0.75. F1 = 2(0.7)(0.875)/1.575 = **0.778**
7. Linear regression outputs values outside [0, 1], is sensitive to outliers (which shift the threshold), and its outputs aren't probabilities. Logistic regression's sigmoid gives a valid probability.
8. k = 1: memorises the data, zero training error, very noisy (overfitting). k = n: always predicts the majority class (underfitting).
9. Both measure impurity, are 0 when pure, and are maximal at 50/50 (entropy 1, Gini 0.5). Gini is faster (no log) and used by CART; entropy is used by ID3/C4.5. They usually produce similar trees.
10. δ_k = o_k(1 − o_k)(t_k − o_k); δ_h = o_h(1 − o_h)Σw_kh δ_k; Δw_ji = η δ_j x_ji.
</details>

---

# UNIT 5: Clustering (ISLR 12.4)

## 5.1 Approaches to clustering

🧠 Group similar points together without labels. The goal is **high intra-cluster similarity** and **low inter-cluster similarity**.

| Approach | Idea | Example |
|---|---|---|
| **Partitioning** | split into k flat groups by optimising an objective | k-means, k-medoids (PAM) |
| **Hierarchical** | build a tree of nested clusters | agglomerative (bottom-up), divisive (top-down) |
| **Density-based** | clusters are dense regions; sparse points are noise | DBSCAN (finds arbitrary shapes, handles outliers) |
| **Grid-based** | divide space into cells | STING |
| **Model-based** | assume the data comes from a mixture of distributions | Gaussian Mixture Models with EM |

Hard clustering assigns each point to one cluster; soft/fuzzy clustering gives membership probabilities.

## 5.2 Distance metrics

For points x = (x₁, …, xₙ) and y:
| Metric | Formula |
|---|---|
| **Euclidean (L2)** | √Σ(xᵢ − yᵢ)² |
| **Manhattan / city-block (L1)** | Σ\|xᵢ − yᵢ\| |
| **Minkowski (Lp)** | (Σ\|xᵢ − yᵢ\|ᵖ)^(1/p). p = 1 gives Manhattan, p = 2 gives Euclidean |
| **Chebyshev (L∞)** | max \|xᵢ − yᵢ\| |
| **Cosine similarity** | (x·y)/(‖x‖‖y‖); distance = 1 − cos (good for text) |
| **Hamming** | number of positions that differ (binary or categorical) |
| **Jaccard** | 1 − \|A∩B\|/\|A∪B\| (sets, binary data) |
| Correlation-based | 1 − correlation (ISLR: similar *shape* of profile, e.g. shoppers' preferences) |

A **metric** must satisfy: d ≥ 0; d = 0 iff x = y; symmetry; the triangle inequality.

✍️ **Example.** For (1, 2) and (4, 6): Euclidean = √(9 + 16) = **5**, Manhattan = 3 + 4 = **7**, Chebyshev = **4**.

## 5.3 K-means clustering

🧠 Pick k centres. Assign every point to its nearest centre. Move each centre to the mean of its points. Repeat until nothing changes.

**Objective:** minimise the **within-cluster sum of squares (WCSS / inertia)** = Σₖ Σ_{x∈Cₖ} ‖x − μₖ‖².

**Algorithm:**
1. Choose k and initialise k centroids (random points).
2. **Assignment step:** assign each point to its nearest centroid.
3. **Update step:** recompute each centroid as the mean of its assigned points.
4. Repeat steps 2–3 until the assignments stop changing (convergence).

✍️ **Example (1D, a very common question).** Points {2, 4, 10, 12, 3, 20, 30, 11, 25}, k = 2, initial centroids m₁ = 2, m₂ = 4.
- Iteration 1: C₁ = {2, 3}, C₂ = {4, 10, 12, 20, 30, 11, 25} → m₁ = 2.5, m₂ = 16
- Iteration 2: C₁ = {2, 3, 4}, C₂ = {10, 11, 12, 20, 25, 30} → m₁ = 3, m₂ = 18
- Iteration 3: C₁ = {2, 3, 4, 10}, C₂ = {11, 12, 20, 25, 30} → m₁ = 4.75, m₂ = 19.6
- Iteration 4: C₁ = {2, 3, 4, 10, 11, 12}, C₂ = {20, 25, 30} → m₁ = 7, m₂ = 25
- Iteration 5: no change → **converged**: {2, 3, 4, 10, 11, 12} and {20, 25, 30}

✍️ **2D example.** Points A(1,1), B(1.5,2), C(3,4), D(5,7), E(3.5,5), F(4.5,5), G(3.5,4.5), k = 2, initial centroids A and D.
- Iteration 1: {A, B, C} and {D, E, F, G} → centroids (1.83, 2.33) and (4.125, 5.375)
- Iteration 2: C moves to cluster 2 → {A, B} with centroid (1.25, 1.5) and {C, D, E, F, G} with centroid (3.9, 5.1)
- Iteration 3: no change → converged.

**Choosing k:** the **elbow method** (plot WCSS against k and look for the bend) or the **silhouette score** (s = (b − a)/max(a, b), in [−1, 1]; higher is better).

**Properties and limitations:**
- Always converges, but only to a **local optimum** that depends on the initial centroids. Run it several times and keep the lowest WCSS, or use **k-means++** initialisation.
- You must specify k in advance.
- Assumes spherical, similar-size clusters; fails on elongated or ring shapes.
- Sensitive to outliers (the mean gets pulled). **k-medoids** uses actual points as centres and is more robust.
- Requires feature scaling.
- Complexity is O(n·k·t·d), which is fast.

## 5.4 Hierarchical clustering

🧠 Don't fix k in advance. Build a **dendrogram** (a tree) and cut it at any height to get any number of clusters.

**Agglomerative (bottom-up), the common one:**
1. Start with each point as its own cluster (n clusters).
2. Compute the distance (proximity) matrix.
3. Merge the **two closest** clusters.
4. Update the distance matrix using the linkage criterion.
5. Repeat until one cluster remains. Record the merge heights to draw the dendrogram.

**Divisive (top-down):** start with one cluster and recursively split it (e.g. with k-means using k = 2).

**Linkage: the distance between clusters A and B:**
| Linkage | Definition | Behaviour |
|---|---|---|
| **Single** (MIN) | min distance between any pair | chaining effect: long, stringy clusters; handles non-elliptical shapes |
| **Complete** (MAX) | max distance between any pair | compact, balanced clusters; sensitive to outliers |
| **Average** (UPGMA) | mean of all pairwise distances | a compromise |
| **Centroid** | distance between centroids | can cause *inversions* in the dendrogram |
| Ward's | merge that least increases total WCSS | similar to k-means |

ISLR prefers average and complete linkage.

**Reading a dendrogram:** the height of a fusion is the dissimilarity between the clusters joined. Similarity is judged by **fusion height, not horizontal distance**. A horizontal cut at height h gives the clusters.

✍️ **Example.** 1D points A = 1, B = 2, C = 5, D = 6, E = 12.

Distance matrix:
| | A | B | C | D | E |
|---|---|---|---|---|---|
| A | 0 | 1 | 4 | 5 | 11 |
| B | | 0 | 3 | 4 | 10 |
| C | | | 0 | 1 | 7 |
| D | | | | 0 | 6 |

- **Single linkage:** merge {A,B} at 1 and {C,D} at 1. Then d({A,B}, {C,D}) = min = 3, d({C,D}, E) = 6, d({A,B}, E) = 10, so merge {A,B,C,D} at **3**. Then E joins at min(10, 6) = **6**.
- **Complete linkage:** merge {A,B} at 1 and {C,D} at 1. Then d({A,B}, {C,D}) = max = 5, d({C,D}, E) = 7, d({A,B}, E) = 11, so merge {A,B,C,D} at **5**. Then E joins at max = **11**.
- Same tree shape, different heights. Draw the dendrogram with heights on the y-axis.

**k-means vs hierarchical:**
| | K-means | Hierarchical |
|---|---|---|
| k needed beforehand? | yes | no (cut the dendrogram) |
| Complexity | O(nkt), scales well | O(n²) memory, O(n³) naive time |
| Result | flat partition | nested tree |
| Deterministic? | no (random initialisation) | yes |
| Shapes | spherical | depends on the linkage |

## ❓ Unit 5 questions
1. Compute Euclidean, Manhattan and Minkowski (p = 3) distances between (0, 3, 4, 5) and (7, 6, 3, −1).
2. Run k-means with k = 2 on {1, 2, 3, 8, 9, 10, 25} with initial centroids 1 and 25.
3. Why can k-means give different answers on different runs?
4. Explain the chaining effect of single linkage.
5. Points P1(1,1), P2(2,1), P3(4,3), P4(5,4). Perform agglomerative clustering with single linkage.

<details><summary>Answers</summary>

1. Differences: (7, 3, −1, −6). Euclidean = √(49 + 9 + 1 + 36) = √95 = **9.747**. Manhattan = **17**. Minkowski p = 3: (343 + 27 + 1 + 216)^(1/3) = 587^(1/3) = **8.37**
2. Iteration 1: {1, 2, 3, 8, 9, 10}, {25} → centroids 5.5, 25. Iteration 2: same assignment → converged.
3. It converges to a local optimum that depends on the random initial centroids.
4. Two clusters merge if *any* single pair of points is close, so a chain of nearby points links distant groups into one long, straggly cluster.
5. Distances: P1–P2 = 1, P3–P4 = √2 = 1.414, P2–P3 = √8 = 2.83, P1–P3 = 3.61, P2–P4 = 4.24, P1–P4 = 5. Merge {P1,P2} at 1, then {P3,P4} at 1.414, then everything at min = 2.83.
</details>

---

# 📋 Formula sheet (last-minute revision)

**Regression**
- β₁ = Σ(x−x̄)(y−ȳ)/Σ(x−x̄)²; β₀ = ȳ − β₁x̄; normal equation β = (XᵀX)⁻¹Xᵀy
- GD: θⱼ := θⱼ − α(1/m)Σ(h(x) − y)xⱼ; J = (1/2m)Σ(h − y)²
- Ridge: RSS + λΣβ²; Lasso: RSS + λΣ|β| (sets coefficients to zero)
- MSE = (1/n)Σ(y−ŷ)²; RMSE = √MSE; MAE = (1/n)Σ|y−ŷ|; R² = 1 − RSS/TSS; Adj R² = 1 − (1−R²)(n−1)/(n−p−1)

**Classification**
- Entropy = −Σp log₂p; Gain = E(S) − Σ(|Sᵥ|/|S|)E(Sᵥ); Gini = 1 − Σp²
- Naive Bayes: argmax P(c)ΠP(xᵢ|c); Laplace (n_c + 1)/(n + k)
- Sigmoid σ(z) = 1/(1 + e⁻ᶻ); log-odds = β₀ + β₁x; log-loss = −[y log p + (1−y)log(1−p)]
- Perceptron: wᵢ ← wᵢ + η(t − o)xᵢ
- Backprop: δ_out = o(1−o)(t−o); δ_hid = o(1−o)Σwδ; Δw = ηδx
- SVM: margin = 2/‖w‖; minimise ½‖w‖² subject to yᵢ(w·xᵢ + b) ≥ 1; soft margin adds CΣξ; RBF kernel = exp(−γ‖x−x'‖²)
- Accuracy = (TP+TN)/N; Precision = TP/(TP+FP); Recall = TP/(TP+FN); Specificity = TN/(TN+FP); F1 = 2PR/(P+R); FPR = FP/(FP+TN)

**Preprocessing**
- Min-max: (x − min)/(max − min); z-score: (x − μ)/σ
- PCA: centre → covariance → eigen-decomposition → sort → project; PVE = λᵢ/Σλ

**Clustering**
- Euclidean √Σd², Manhattan Σ|d|, Minkowski (Σ|d|ᵖ)^(1/p), Chebyshev max|d|, cosine x·y/(‖x‖‖y‖)
- K-means objective: ΣΣ‖x − μₖ‖²; single = min, complete = max, average = mean linkage

**Mitchell's definition:** learning = improving at task T, as measured by P, with experience E.

---

# 🎯 Exam strategy
- **Numericals are free marks:** ID3 gain, Naive Bayes, the confusion matrix, k-means, least-squares β, PCA eigenvalues, the dendrogram. Show the formula first, then substitute, then box the answer.
- For "differentiate" questions, **draw a table** with 4–5 rows.
- Draw diagrams wherever they fit: the sigmoid curve, SVM margin with support vectors, the bias-variance U-curve, the perceptron/MLP architecture, a dendrogram, the elbow plot, the ROC curve.
- Keep a calculator ready for log₂: **log₂x = ln x / 0.6931**.

---

# 📝 PYQ Drill: what DU actually asks (solved)

**Paper format** (from all papers, see `PYQs/ML_PYQs_Transcribed.md`): **3 hours, 75 marks**.
- **Section A** is compulsory, 35 marks (7 parts of 5 marks).
- **Section B**: attempt any **4 of 6**, 10 marks each.
- About 60% of the latest paper is **numericals**.

⚠️ The "2025" file on dudelhi is actually a re-upload of the 2024 paper (same serial no. 3143). No paper has been published yet under the current DSC-17 syllabus, so expect the same style with more weight on PCA, feature selection and regularisation.

**Repeated in almost every year:** Naive Bayes on a table · confusion matrix from a word problem · least squares line + prediction · overfitting/regularisation theory · logistic regression GD iteration (α = 0.3) · NN forward pass with sigmoid · perceptron for a logic gate + XOR · k-means one iteration · ID3/info gain · kNN with k = 3.

## 2024 paper: fully solved

**1(a) Covid confusion matrix.** TP = 700, FN = 1000 − 700 = 300, FP = 200, TN = 5000 − 200 = 4800.
- TPR = Sensitivity = 700/1000 = **0.70**
- FPR = 200/5000 = **0.04**
- Specificity = 4800/5000 = **0.96**

**1(b)(ii)** ŷ = 0.2 + 0.1x₁ + 0.1x₂ gives predictions **[0.5, 0.8, 1.3, 0.5]**.
Errors: 2.5, 4.2, 7.7, 1.0 → MSE = (6.25 + 17.64 + 59.29 + 1)/4 = **21.045**.
(i) A small dataset with many features causes overfitting and the curse of dimensionality; use feature selection or regularisation.

**1(c) k-means**, initial centres O2 = (4,6) and O5 = (12,4).
- O1: d = 2.83 vs 10 → C1
- O3: 2.83 vs 7.21 → C1
- O4: 6.32 vs 2 → C2
- C1 = {1, 2, 3}, new centre **(4, 6)**; C2 = {4, 5}, new centre **(11, 4)**

**1(g) kNN**, query (7.6, 60, 7). Euclidean distances:
- S5: 10.50 (Fail)
- S6: 12.02 (Pass)
- S4: 15.22 (Fail)
- The rest are > 20
- k = 3 gives 2 Fail, 1 Pass → **Fail**. (Mention that Assessment dominates the distance unless you scale the features.)

**2(a) Cartesian product feature.** Income × Status gives 4 × 3 = **12 values**: (medium, SO), (medium, AO), (medium, Clerk), (low, SO), … (very high, Clerk).
- Advantage: captures the *interaction* between the two features.
- Disadvantage: the number of values explodes (sparse data, curse of dimensionality).

**2(b) Complete linkage.**
- Distances: P1P2 = 0.707, P1P3 = 5.657, P1P4 = 3.606, P2P3 = 4.95, P2P4 = 2.915, P3P4 = 2.236
- Merge {P1,P2} at **0.707**
- d({P1P2}, P3) = max(5.657, 4.95) = 5.657; d({P1P2}, P4) = max(3.606, 2.915) = 3.606; d(P3, P4) = 2.236 → merge {P3,P4} at **2.236**
- Finally d = max of all pairs = 5.657 → everything merges at **5.657**
- With 2 clusters: {P1, P2} and {P3, P4}. Draw the dendrogram.

**3(a) SVM figure.** The support vectors are the points **closest to the boundary**: circle **(2, 3)** and triangle **(3, 2.5)**. Possibly also (1, 2) / (3.5, 1.5) depending on how the figure is drawn.
- Marginal planes: draw lines **parallel** to the decision boundary through the support vectors.
- Marginal distance: the perpendicular distance between those two planes, = 2/‖w‖; the SVM maximises it.

**3(b) NOR gate.** Output 1 only for (0,0). Weights w₁ = w₂ = −1, bias b = +0.5, step activation (1 if net > 0):
- (0,0) → 0.5 → 1
- (0,1) → −0.5 → 0
- (1,0) → −0.5 → 0
- (1,1) → −1.5 → 0 ✅

**4(a) Naive Bayes car theft** (Red, Domestic, SUV). Yes: 5 rows, No: 5 rows.
- Yes: P = 5/10 × P(Red|Y) = 3/5 × P(SUV|Y) = 1/5 × P(Dom|Y) = 2/5 = **0.024**
- No: P = 5/10 × 2/5 × 3/5 × 3/5 = **0.072**
- **→ Not stolen (No).** The same question appeared in 2023 Q7(b).

**4(b) Cross-validation.**
- **Hold-out:** a single train/test split (e.g. 70/30). Fast, but the estimate has high variance and depends on the split.
- **LOOCV:** n rounds, each leaving one point out. **Low bias, high variance**: the n training sets are almost identical, so the n estimates are highly correlated. It is also expensive.
- **k-fold:** k rounds; a good bias-variance compromise (k = 5 or 10).

**5(a) Logistic regression, one GD step.** θ₀ = θ₁ = 0, so z = 0 and p = σ(0) = 0.5 for every student.
- ∂J/∂θ₀ = (1/m)Σ(p − y) = (10 × 0.5 − 7)/10 = **−0.2**
- ∂J/∂θ₁ = (1/m)Σ(p − y)x = [0.5(50 + 55 + 60) − 0.5(65 + … + 95)]/10 = (82.5 − 280)/10 = **−19.75**
- θ₀ = 0 − 0.3(−0.2) = **0.06**; θ₁ = 0 − 0.3(−19.75) = **5.925**
- (If your teacher drops the 1/m: θ₀ = 0.6, θ₁ = 59.25. State which convention you use.)

**5(b) Least squares.** x̄ = 6, ȳ = 45.4.
- Σ(x − x̄)(y − ȳ) = 334, Σ(x − x̄)² = 40
- **β₁ = 8.35**, **β₀ = 45.4 − 50.1 = −4.7** → ŷ = −4.7 + 8.35x
- At x = 12: **95.5**

**6(a) NN forward pass.**
- h₁ = σ(0.1·0.3 + 0.3·0.5 + 0.5) = σ(0.68) = **0.6637**
- h₂ = σ(0.2·0.3 + 0.4·0.5 + 0.5) = σ(0.76) = **0.6814**
- y₁ = σ(0.4·0.6637 + 0.3·0.6814 + 0.5) = σ(0.9699) = **0.7251**
- y₂ = σ(0.2·0.6637 + 0.4·0.6814 + 0.5) = σ(0.9053) = **0.7120**

**6(b)** If α is too small, convergence is very slow. If α is too large, GD overshoots, oscillates or diverges.

**7(a) Decision tree (5 persons).** Entropy(S) for [3 Sick, 2 Not] = **0.971**.
- Gain(A1) = 0.020; **Gain(A2) = 0.420**; Gain(A3) = 0.171 → **root = A2**
- A2 = No gives [S, S], a pure **Sick** leaf
- A2 = Yes gives [N, N, S] (E = 0.918). Gain(A3) = 0.918 vs Gain(A1) = 0.252 → split on **A3**: A3 = Yes → **Not Sick**, A3 = No → **Sick**

**7(b) Jaccard index.** TP = 1, FP = 2, FN = 2.
- J = TP/(TP + FP + FN) = 1/5 = **0.2** (the sklearn definition)
- Another common definition: J = matches/(n + n − matches) = 3/(7 + 7 − 3) = **0.273**
- Write the formula you use.

## 2023 paper: key numericals
- **1(e) Information gain of A2.** E(S) for [6Y, 4N] = 0.971. Hot [2Y, 3N] has E = 0.971; Cool [4Y, 1N] has E = 0.722. Gain = 0.971 − 0.5(0.971) − 0.5(0.722) = **0.125**
- **1(g) Least squares.** ŷ = −0.136 + 2.585x → at x = 11, **28.30**
- **1(i) Confusion matrix** (rows = predicted!): TP = 10, FP = 11, FN = 4, TN = 20.
  - Accuracy = 30/45 = **0.667**
  - Precision = 10/21 = **0.476**
  - Recall = 10/14 = **0.714**
  - ⚠️ Always check whether rows are actual or predicted.
- **4(a) kNN** for X = (3, 7), k = 3. Distances: 4 (F), 5 (F), 3 (T), 3.61 (T). The nearest 3 are T, T, F → **True**
- **6(b) k-means with Manhattan distance**, C1 = (1,2,3), C2 = (3,4,5).
  - Distances to (C1, C2): (1,7), (5,5)\*, (4,6), (11,7), (10,8), (2,4)
  - \*Point 2 is a tie; assign it to C1 and say so.
  - C1 = {1, 2, 3, 6} → **(1.5, 3.25, 1.75)**; C2 = {4, 5} → **(5.5, 2.5, 8.5)**
- **8(a) Linear regression GD**, h = θ₁ + θ₂x with θ = (0.5, 0.5), α = 0.1.
  - h = [1, 1.5, 2.5, 2, 3]
  - ∂/∂θ₁ = mean(h − y) = −0.8; ∂/∂θ₂ = mean((h − y)x) = −3.0
  - **θ₁ = 0.58, θ₂ = 0.80**
- **8(b) 5-fold CV on 45 tuples:** 5 rounds; each round trains on 36 and tests on 9; accuracy = total correct over all 5 test folds / 45 (equivalently, the average of the 5 accuracies).
- **1(b) Sigmoid derivative:** σ'(z) = σ(z)(1 − σ(z)). Derivation: d/dz (1 + e⁻ᶻ)⁻¹ = e⁻ᶻ/(1 + e⁻ᶻ)² = σ·(1 − σ).

## Theory questions that keep coming back
1. Supervised vs unsupervised vs reinforcement learning (with examples). See 1.3.
2. Overfitting: diagnose it, draw it, give 2 fixes. Bias/variance diagrams (high variance = scattered darts around the bullseye, high bias = tight cluster off-centre). See 3.4.
3. Regularised cost functions:
   - Linear: J = (1/2m)[Σ(h − y)² + λΣθⱼ²]
   - Logistic: J = −(1/m)Σ[y log h + (1 − y) log(1 − h)] + (λ/2m)Σθⱼ²
   - λ = 0 means no regularisation, which may overfit.
4. Hypothesis space and inductive bias (Mitchell). See 1.2.
5. Why a perceptron can't do XOR. Design an AND/OR/NOR/NOT network (NOT: w = −1, b = 0.5).
6. Backpropagation steps. See 4.6.
7. Support vectors and marginal distance. See 4.7.
8. PCA steps and how it reduces dimensions. The disadvantage of filter methods is that they ignore feature interactions and the model. See 2.2–2.3.
9. Linear vs polynomial regression; derive the GD update for multivariate regression.
   - Derivation: J = (1/2m)Σ(θᵀx − y)², so ∂J/∂θⱼ = (1/m)Σ(θᵀx − y)xⱼ (chain rule), giving θⱼ := θⱼ − α(1/m)Σ(h − y)xⱼ
10. Classification vs regression for a given scenario: number of copies sold is **regression**; diabetes type is **classification** (3 classes).

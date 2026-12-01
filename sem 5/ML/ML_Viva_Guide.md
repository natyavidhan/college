# ML Viva — 1-Hour Guide

Dec 1, 2026 · @Natya Vidhan Biswas

**40 minutes total.** Tick each step as you finish it.

- [ ] Read the map, the big idea and Units 1–5 · 25 min
- [ ] Say every ⭐ line out loud · 10 min
- [ ] Run one practical and explain its output in 60 seconds · 5 min

## At a glance

**Nine of your 11 practicals are supervised, two unsupervised.**

```text
Machine learning
├── Supervised — learns from labelled data
│   ├── Regression · Unit 3 — predicts a number
│   │   ├── P2  simple + multiple linear
│   │   ├── P3  polynomial
│   │   └── P4  Ridge and Lasso
│   └── Classification · Unit 4 — predicts a class
│       ├── P1  Naive Bayes
│       ├── P5  logistic regression
│       ├── P6  neural network (MLP)
│       ├── P7  k-NN
│       ├── P8  decision tree
│       └── P9  SVM
├── Unsupervised — no labels; finds structure
│   ├── Clustering · Unit 5 — finds groups
│   │   ├── P10 k-means
│   │   └── P11 hierarchical
│   └── PCA · Unit 2 — fewer features, used for the P9 plot
└── Reinforcement — learns from rewards
    └── Unit 1 only, no practical: an agent takes actions and earns rewards
```

Supervised learns from labelled examples. Unsupervised finds groups with no labels. Reinforcement learns from rewards (theory only).

## The big idea · 2 min

A model learns a rule from training data and is judged only on data it has never seen. Doing well on new data is called **generalisation**.

- ⭐ **Overfit** (high variance): it memorised the training data, so it fails on new data. P8's full tree: 100% on training, 93% in CV.
- ⭐ **Underfit** (high bias): too simple, wrong everywhere. P3's straight line on a curved trend.
- **Bias–variance trade-off:** more complexity lowers bias and raises variance, so test error is U-shaped. Aim for the bottom of the U.
- ⭐ **80/20 split** = an honest test. **10-fold CV** = test every row once and average, because one split can be lucky.
- **Stop overfitting:** more data, a simpler model, a Ridge/Lasso penalty, pruning, early stopping.

## Unit 1 · Introduction · 2 min

**What ML is**

- ⭐ **Definition (Mitchell):** a program learns from experience E at task T, measured by P, if P improves with E. Yours: T = spot cancer, P = recall, E = 455 labelled tumours.
- **Key elements:** data → model (the hypothesis) → loss (how wrong it is) → an optimiser that lowers the loss (e.g. gradient descent) → evaluation on unseen data.
- **Words:** feature = an input column; label = the answer; instance = one row.
- ⭐ **Parameter vs hyperparameter:** parameters are learnt (weights); hyperparameters are set by you before training (k, alpha, tree depth).
- **Hypothesis space** = every model the learner could pick. **Inductive bias** = its built-in assumption (linear regression assumes a straight line).

**Three types** ⭐

- **Supervised:** learns from labelled examples. **Regression** predicts a number (P2–P4); **classification** predicts a class (P1, P5–P9).
- **Unsupervised:** no labels; finds structure. Clustering (P10–P11), PCA.
- **Reinforcement:** an **agent** takes **actions** in **states** of an **environment** and gets **rewards**. By trial and error it learns a **policy** (the best action per state), balancing exploring new actions against exploiting known good ones. Example: game-playing AI.
- **Applications:** medical diagnosis (P1), spam filters, fraud detection, recommendations, face and speech recognition, self-driving cars.

## Unit 2 · Preprocessing · 3 min

**Feature scaling**

- ⭐ **Why:** models that use distances or gradients (k-NN, k-means, SVM, logistic regression, neural networks, Ridge/Lasso, PCA) let big-unit features drown out small ones. Trees and Naive Bayes don't care. P7 k-NN: 93% unscaled → 97% scaled.
- **Standardisation (z-score):** (x − mean) / std → mean 0, spread 1. **Min-max:** (x − min) / (max − min) → 0 to 1; one outlier squashes the rest.
- ⭐ **Data leakage:** fit the scaler on training data only. Your pipeline re-fits it inside every CV fold.

**Feature selection** (keep only the useful columns)

- **Filter:** score each feature alone (correlation, chi-square, information gain). Fast, but keeps redundant pairs: radius and perimeter both score high.
- **Wrapper:** try subsets with a model. **Best subset** tests all 2ᵖ subsets (30 features → a billion models). **Forward stepwise** adds the most useful feature each round; **backward** drops the least useful.
- **Embedded:** selection happens during training. Lasso zeroes coefficients (P4 dropped displacement); trees rank features (P8: worst perimeter = 72% of the gain).

**PCA (dimensionality reduction)**

- **Picture:** rotate the data to find the directions with the most spread, and keep only the top few. The new columns are uncorrelated mixes of the old ones. Unsupervised: labels are ignored.
- ⭐ **Steps:** standardise → covariance matrix → eigenvectors (directions) and eigenvalues (spread along each) → keep the top k → project the data onto them.
- **How many:** explained variance = eigenvalue ÷ sum of eigenvalues; keep about 90–95%. On your Breast Cancer data, 2 components keep 63% and 7 keep 90%.
- **Why:** faster, less overfitting, 2-D plots (P9's margin plot), and it fights the **curse of dimensionality**: with many features, data gets sparse and distances stop meaning much.

## Unit 3 · Regression · 4 min

**Linear regression**

- ⭐ **Simple:** ŷ = b₀ + b₁x, fitted by **least squares** (minimise Σ(y − ŷ)²): b₁ = Σ(x − x̄)(y − ȳ) / Σ(x − x̄)², b₀ = ȳ − b₁x̄. P2: mpg = 40.6 − 0.163 × horsepower.
- **Multiple:** ŷ = b₀ + b₁x₁ + … + bₚxₚ; each b is that feature's effect with the others held fixed. The **normal equation** b = (XᵀX)⁻¹Xᵀy solves it in one step. P2: R² 0.57 → 0.79 with 6 features.
- **Multicollinearity:** correlated features make coefficients unstable, even wrong-signed. P2: displacement came out positive (cylinders vs displacement r = 0.95).
- **Assumptions:** a linear relationship, independent errors, constant error spread, roughly normal errors.

**Gradient descent** ⭐

- **Picture:** walk downhill on the error surface. Repeat w ← w − α × ∂J/∂w, where J = (1/2m) Σ(ŷ − y)².
- **Learning rate α:** too big overshoots and can diverge; too small crawls. P2: α = 0.1 for 100 steps gave the least-squares line.
- **Batch** uses all rows per step; **stochastic (SGD)** uses one row (noisy but fast); **mini-batch** uses a few. Scale features first so it converges faster.
- **vs the normal equation:** gradient descent is iterative and needs α, but scales to huge data; the normal equation is exact but slow with many features.

**Polynomial regression**

- **Picture:** bend the line by adding x², x³ as extra columns. It is still linear regression, because it is linear in the b's.
- P3: training error kept falling up to degree 10, but CV error bottomed around degrees 2–6, then rose. You chose degree 2, the simplest good fit (R² 0.57 → 0.64).

**Ridge and Lasso (regularisation)** ⭐

- **Picture:** a fine on big coefficients. **Ridge (L2):** RSS + λΣb² shrinks every b, none to zero. **Lasso (L1):** RSS + λΣ|b| can zero some, so it also selects features.
- **λ (alpha):** 0 = plain regression; very large = every b → 0, which underfits. Choose it by CV, and scale features first.
- P4: Lasso set displacement to 0. With 83 polynomial features, plain regression overfit (test R² 0.82); Ridge raised it to 0.87.

**Metrics** ⭐

- **MSE** = mean of (y − ŷ)². **RMSE** = √MSE, in y's units (P2: 3.2 mpg). **MAE** = mean of |y − ŷ|.
- **R²** = 1 − SSres/SStot = the share of the variation explained (P2: 0.79). 0 = no better than predicting the mean. **Adjusted R²** also penalises useless features.

## Unit 4 · Classification · 5 min

**Logistic regression** ⭐

- **Picture:** a straight-line score squeezed into a 0–1 probability by the sigmoid σ(z) = 1 / (1 + e⁻ᶻ). Predict class 1 if p ≥ 0.5.
- **Log-odds** log(p / (1 − p)) is linear in x, and eᵇ is the **odds ratio**. P5: worst texture multiplies the odds of cancer by 4.2.
- **Training:** maximum likelihood, i.e. minimise **log loss** −[y log p + (1 − y) log(1 − p)] by gradient descent. Not MSE: with a sigmoid it has many local minima.
- **Threshold trade-off:** lower it to catch more positives at the cost of more false alarms. P5: 0.5 → 0.3 cut missed cancers from 3 to 1. Multi-class: one-vs-rest or softmax.

**Naive Bayes** ⭐

- **Picture:** which class best explains this evidence? P(c | x) = P(x | c) × P(c) / P(x), i.e. likelihood × prior. Pick the biggest (the **MAP** rule).
- **Naive** = features independent given the class, so P(x | c) = P(x₁ | c) × P(x₂ | c) × …
- **Worked example (Mitchell's PlayTennis):** Sunny, Cool, High, Strong → yes: 9/14 × 2/9 × 3/9 × 3/9 × 3/9 = 0.0053; no: 5/14 × 3/5 × 1/5 × 4/5 × 3/5 = 0.0206 → predict No.
- **Zero-frequency:** a value never seen with a class gives probability 0 → **Laplace smoothing**, (count + 1) / (n + k), where k = the number of values the feature can take.
- **Types:** Gaussian (continuous: a bell curve per feature per class), Multinomial (counts, like spam words), Bernoulli (yes/no). P1 used Gaussian and missed 7 small cancers, because radius and perimeter (r = 0.998) aren't independent.

**k-Nearest Neighbours**

- **Picture:** the k closest training points vote (Euclidean distance). For regression, average their values.
- **Lazy learner:** no training step; all the work happens at prediction time, so it is slow on big data.
- **Choosing k:** small k is noisy (overfits), large k is blurry (underfits). Choose by CV, odd for 2 classes (P7: k = 3). **Distance-weighted** k-NN gives closer points bigger votes. Needs scaling.

**Decision trees** ⭐

- **Picture:** 20 questions. Each node asks about one feature; each leaf gives a class.
- **ID3:** split on the feature with the highest **information gain** = entropy before − weighted entropy after. **Entropy** = −Σ p log₂ p (0 = pure, 1 = a 50/50 mix). **Gini** = 1 − Σp² (CART, scikit-learn's default).
- **Worked example:** PlayTennis entropy (9 yes, 5 no) = 0.940; Outlook has the highest gain (0.246), so it is the root. P8's root: worst perimeter ≤ 114.45, gain 0.587.
- **Overfitting:** a full tree memorises (P8: 100% train). Fix it with **pre-pruning** (max depth, min samples per leaf) or **post-pruning** (grow fully, then cut weak branches). No scaling needed; easy to explain.

**Linear vs non-linear classifiers:** logistic regression, the perceptron and a linear SVM draw straight boundaries; trees, k-NN, RBF-kernel SVMs and neural networks can draw curved ones.

## Unit 4 · Neural networks and SVM · 4 min

**Perceptron** ⭐

- **Picture:** one neuron: weighted sum + bias, then a step (output 1 if the sum > 0, else 0).
- **Learning rule:** wᵢ ← wᵢ + η(t − o)xᵢ (t = target, o = output, η = learning rate). Weights change only on mistakes. It converges only if the classes are **linearly separable**.
- **Logic gates** as (w₁, w₂, b): AND (1, 1, −1.5) · OR (1, 1, −0.5) · NAND (−1, −1, 1.5) · NOR (−1, −1, 0.5) · NOT: w = −1, b = 0.5.
- ⭐ **XOR:** no single straight line separates it, so one perceptron can't learn it. A hidden layer can: XOR = AND(OR, NAND). P6: perceptron 50%, MLP 100%.

**MLP and backpropagation** ⭐

- **Layers:** input → hidden → output; each neuron = weighted sum + activation. Without non-linear activations, the stack collapses into one linear model.
- **Activations:** sigmoid (0 to 1) · tanh (−1 to 1) · ReLU = max(0, z), the default in hidden layers · softmax for multi-class outputs.
- ⭐ **Backpropagation:** forward pass → error at the output → the chain rule sends it backwards → every weight steps downhill, w ← w − η ∂E/∂w → repeat for many **epochs** (passes over the data).
- **Sigmoid deltas (Mitchell):** output δ = o(1 − o)(t − o); hidden δ = o(1 − o) Σ w·δ of the next layer; Δw = η δ x.
- **Problems:** vanishing gradients (the sigmoid's slope is at most 0.25; ReLU fixes it) and overfitting (weight penalty, early stopping, dropout). P6: 30 → 16 → 8 → 1, 641 weights, 99.1% test.

**SVM** ⭐

- **Picture:** the widest street between the classes. Boundary w·x + b = 0; margin = 2/‖w‖, so minimise ½‖w‖² subject to yᵢ(w·xᵢ + b) ≥ 1.
- ⭐ **Support vectors:** the points on the street's edges. Only they decide the boundary (P9: 107 of 455).
- **Soft margin:** C trades street width against training errors. In scikit-learn, big C = narrow street, few errors, risk of overfitting.
- ⭐ **Kernel trick:** bend the street by working in a higher dimension, using only dot products. Kernels: linear, polynomial (x·x′ + 1)ᵈ, RBF exp(−γ‖x − x′‖²), sigmoid. P9: RBF won by CV (97.4% test).
- **Multi-class:** one-vs-one or one-vs-all.

## Scoring and validating models · 3 min

|  | Said cancer | Said benign |
| --- | --- | --- |
| **Really cancer** | TP ✅ | FN ❌ missed |
| **Really benign** | FP ⚠️ false alarm | TN ✅ |

- ⭐ **Accuracy** = (TP + TN) / all; **error** = 1 − accuracy. **Precision** = TP / (TP + FP): of my cancer calls, how many were right.
- ⭐ **Recall** (sensitivity, TPR) = TP / (TP + FN): of real cancers, how many I caught. The one that matters for cancer.
- **Specificity** (TNR) = TN / (TN + FP); **FPR** = 1 − specificity. **F1** = 2PR / (P + R). **Jaccard** = TP / (TP + FP + FN).
- **Accuracy paradox:** if 99% of patients are healthy, always saying healthy scores 99% and catches nobody. On imbalanced data, use recall, F1 or AUC.
- ⭐ **ROC curve** = TPR against FPR at every threshold. **AUC** = the chance a random positive scores higher than a random negative: 0.5 = coin flip, 1 = perfect.

**Validation**

- **Hold-out:** one 80/20 split; quick but luck-dependent. **k-fold:** k rounds, each fold tested once, then average (45 rows, 5 folds → train on 36, test on 9 per round).
- **LOOCV:** k = n, leaving one row out each time. **Stratified k-fold:** every fold keeps the class ratio (all your classifiers).
- Tune hyperparameters (k, alpha, depth, kernel) by CV on the training set; use the test set once, at the end.

**Your six classifiers:** neural network 99.1% test · SVM 97.4% · logistic regression 96.5% · k-NN, tree and Naive Bayes 93.9% each. Naive Bayes had the worst recall (0.83).

## Unit 5 · Clustering · 3 min

**Approaches**

- **Partitional:** split into k groups directly (k-means). **Hierarchical:** build a tree of merges (agglomerative, bottom-up) or splits (divisive, top-down).
- **Density-based:** clusters are dense regions of any shape, and it finds outliers (DBSCAN). **Model-based:** each cluster is a probability distribution (Gaussian mixtures, soft membership).

**Distances** ⭐

- **Euclidean** √Σ(a − b)² = straight line · **Manhattan** Σ|a − b| = grid steps · **Minkowski** (Σ|a − b|ᵖ)^(1/p): p = 1 gives Manhattan, p = 2 Euclidean.
- **Cosine** = angle only (text) · **Hamming** = number of positions that differ (categories).
- Example: (1, 2) to (4, 6) is 5 Euclidean, 7 Manhattan. P10: flowers 0 and 100 → 5.29 vs 8.30.

**K-means** ⭐

- **Steps:** pick k centroids → assign each point to the nearest → move each centroid to the mean of its points → repeat until nothing changes.
- **Minimises WCSS** (inertia: squared distances to the centroids). It can stop at a local minimum, so run several starts (`n_init=10`); k-means++ spreads the starts out.
- **Choose k:** the **elbow** (where WCSS stops dropping fast) and the **silhouette**, (b − a) / max(a, b), from −1 to 1. P10: elbow at 3; silhouette preferred 2.
- **Weak spots:** you must pick k; it is sensitive to starts, outliers and scale; it assumes round, similar-size clusters. P10: setosa found perfectly, purity 0.89.

**Hierarchical** ⭐

- **Agglomerative:** start with every point alone, merge the two closest clusters, repeat. The merges form a **dendrogram**; cut it with a horizontal line to get clusters, so no k is needed up front.
- **Linkage:** single = closest pair (makes chains) · complete = farthest pair (compact) · average = mean of all pairs · ward = the merge that adds the least variance.
- **By hand (complete linkage):** A = 0, B = 2, C = 3, D = 7 → B and C merge at 1; A joins at max(2, 3) = 3; D joins at max(7, 5, 4) = 7.
- **Cost:** all pairwise distances (n²), so it is slow on big data, and merges can't be undone. P11: ward, cut at height 10 → 3 clusters; single linkage chained 98 flowers into one.

**Judging clusters:** silhouette and WCSS need no labels. Purity and the adjusted Rand index compare against the true labels, so they are only for checking.

## Your practicals in code · 2 min

Five lines; only the model line changes. The imports are at the top of any practical file.

```python
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, stratify=y, random_state=42)
model = make_pipeline(StandardScaler(), LogisticRegression(max_iter=1000))   # swap this line
model.fit(X_train, y_train)
y_pred = model.predict(X_test)
print(confusion_matrix(y_test, y_pred), cross_val_score(model, X, y, cv=10).mean())
```

- **Swap in, with the scaler:** `KNeighborsClassifier(3)` · `SVC()` · `MLPClassifier((16, 8), max_iter=1000)`
- **Swap in, without it:** `GaussianNB()` · `DecisionTreeClassifier(criterion='entropy', max_depth=3)`
- **Regression (P2–P4):** drop `stratify=y`, use `LinearRegression()`, `Ridge()` or `Lasso()`, and print `mean_squared_error` and `r2_score`.
- **Clustering (P10–P11):** no split: `KMeans(n_clusters=3, n_init=10).fit(X)`, or `linkage(X, 'ward')` for the dendrogram.

**Datasets, all from UCI:** Breast Cancer (569 tumours, 30 features, 2 classes) for P1 and P5–P9 · Auto MPG (392 cars after dropping 6 with missing horsepower) for P2–P4 · Iris (150 flowers, 3 species) for P10–P11.

**Next · 2 min:** in your practicals folder, run `.venv/bin/python 01_naive_bayes.py` and explain its confusion matrix out loud.

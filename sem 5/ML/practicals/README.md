# ML Practicals (DSC-17): all 11, with viva answers

The practical list comes from `../guidelines.pdf`. Every practical does what the guidelines ask:
**train/test split + k-fold cross-validation**, and reports **MSE, R²** (regression) or
**Accuracy, TP, TN, FP, FN, error, recall, specificity, F1, AUC** (classification).
Saved results and plots for every practical are in `outputs/`.

## ▶️ Run

```bash
cd "sem 5/ML/practicals"
.venv/bin/python 01_naive_bayes.py        # this laptop: libraries are already in .venv
python run_all.py                         # re-make everything in outputs/ (optional)
```

On another computer, run `pip install -r requirements.txt` first, then `python 01_naive_bayes.py`.
The code was tested with scikit-learn 1.3 and 1.9.

> **Jupyter / Colab?** Every `# %%` line starts a cell. Practicals 2–4 read
> `datasets/auto_mpg.csv`. Upload it, then change `Path(__file__).parent / "datasets" / "auto_mpg.csv"`
> to `"auto_mpg.csv"` (notebooks have no `__file__`).
> The `COLOURS` lines only make the plots colour-blind safe, so skip them when writing code by hand.

## 📋 The 11 practicals

| # | File | Model | Dataset | Headline result |
|---|---|---|---|---|
| 1 | `01_naive_bayes.py` | Gaussian Naive Bayes | Breast Cancer | 93.9% test acc, but recall only 83% |
| 2 | `02_linear_regression.py` | Simple + multiple linear regression | Auto MPG | R² 0.57 (1 feature) → 0.79 (6 features) |
| 3 | `03_polynomial_regression.py` | Polynomial regression | Auto MPG | degree 2 is best: R² 0.57 → 0.64 |
| 4 | `04_lasso_ridge_regression.py` | Ridge (L2) and Lasso (L1) | Auto MPG | Lasso drops `displacement`; with 83 features test R² goes 0.82 → 0.87 |
| 5 | `05_logistic_regression.py` | Logistic regression | Breast Cancer | 96.5% test, 97.5% CV |
| 6 | `06_neural_network.py` | MLP 30→16→8→1 | Breast Cancer | 99.1% test, 97.7% CV; XOR demo |
| 7 | `07_knn.py` | k-NN (k = 3 by CV) | Breast Cancer | 96.8% CV; 93.0% without scaling |
| 8 | `08_decision_tree.py` | Decision tree (entropy, depth 3) | Breast Cancer | 93.9% test; root = worst perimeter |
| 9 | `09_svm.py` | SVM (RBF kernel by CV) | Breast Cancer | 97.4% test, 97.5% CV |
| 10 | `10_kmeans.py` | K-means (k = 3) | Iris | 89.3% purity, setosa found perfectly |
| 11 | `11_hierarchical_clustering.py` | Agglomerative (ward) | Iris | same 89.3% purity; single linkage chains |

**Datasets** (all public, from the UCI repository that the guidelines name):
- **Breast Cancer Wisconsin (Diagnostic)**: 569 tumours × 30 features, built into scikit-learn (`load_breast_cancer`).
  sklearn stores malignant as 0, so the code flips it: **1 = malignant**, the positive class we want to catch.
- **Auto MPG**: 398 cars (392 after dropping 6 with missing horsepower), predicting `mpg`. Saved as `datasets/auto_mpg.csv` from UCI's
  `auto-mpg.data`, with a header added, `?` turned into blanks and origin 1/2/3 turned into usa/europe/japan.
  It is also the ISLP textbook's `Auto` data. *No CSV at the exam? `load_diabetes()` is a built-in regression dataset.*
- **Iris**: 150 flowers × 4 features (cm), 3 species, built in (`load_iris`). The species is used only to check the clusters.

## 🧩 One skeleton for every file

```
STEP 1  Load the data
STEP 2  Split 80% train / 20% test   (stratify=y, random_state=42)
STEP 3  Build + train the model      <- the only line that really changes
STEP 4  Predict on the test set
STEP 5  Evaluate on the test set     (metrics written as formulas)
STEP 6  10-fold cross-validation     (mean ± std of the 10 folds)
STEP 7  Plots                        (+ EXTRA sections specific to the algorithm)
```

The STEP 3 line for each classifier:

| Practical | STEP 3 |
|---|---|
| 1 | `GaussianNB()` |
| 5 | `make_pipeline(StandardScaler(), LogisticRegression(max_iter=1000))` |
| 6 | `make_pipeline(StandardScaler(), MLPClassifier(hidden_layer_sizes=(16, 8), max_iter=1000))` |
| 7 | `make_pipeline(StandardScaler(), KNeighborsClassifier(n_neighbors=3))` |
| 8 | `DecisionTreeClassifier(criterion="entropy", max_depth=3)` |
| 9 | `make_pipeline(StandardScaler(), SVC(kernel="rbf"))` |

Clustering (10, 11) has no split: Load → choose k → fit → look at clusters → compare with species → plots.

## 📏 Metrics cheat sheet

Confusion matrix (sklearn layout): `[[TN, FP], [FN, TP]]` (rows = actual, columns = predicted)

| Metric | Formula | In words (1 = malignant) |
|---|---|---|
| Accuracy | (TP+TN) / all | share of tumours classified right |
| Error rate | 1 − accuracy | share classified wrong |
| Precision | TP / (TP+FP) | of tumours we called malignant, share that really are |
| **Recall** (sensitivity, TPR) | TP / (TP+FN) | of real cancers, share we caught |
| **Specificity** (TNR) | TN / (TN+FP) | of benign tumours, share we cleared |
| F1 | 2·P·R / (P+R) | balance of precision and recall |
| AUC | area under the ROC curve | 0.5 = guessing, 1 = perfect ranking |

ROC curve = TPR (recall) vs FPR (1 − specificity) over every threshold.
**FN = a missed cancer**, the costly error, so recall matters most here.

| Regression metric | Formula | In words |
|---|---|---|
| MSE | mean of (y − ŷ)² | average squared error |
| RMSE | √MSE | typical error, in mpg |
| MAE | mean of \|y − ŷ\| | average absolute error |
| R² | 1 − SS_res / SS_tot | share of the variation in y explained (1 = perfect) |

## 📊 Results side by side

**Classifiers** (Breast Cancer; test set = 114 tumours, CV = 10-fold on all 569)

| Model | Test acc | Recall | Specificity | F1 | AUC | 10-fold CV acc |
|---|---|---|---|---|---|---|
| Naive Bayes | 0.939 | 0.833 | 1.000 | 0.909 | 0.993 | 0.937 ± 0.031 |
| Logistic regression | 0.965 | 0.929 | 0.986 | 0.951 | 0.996 | 0.975 ± 0.020 |
| Neural network | 0.991 | 0.976 | 1.000 | 0.988 | 0.996 | 0.977 ± 0.026 |
| k-NN (k = 3) | 0.939 | 0.857 | 0.986 | 0.911 | 0.983 | 0.968 ± 0.017 |
| Decision tree (depth 3) | 0.939 | 0.905 | 0.958 | 0.916 | 0.988 | 0.916 ± 0.038 |
| SVM (RBF) | 0.974 | 0.929 | 1.000 | 0.963 | 0.995 | 0.975 ± 0.020 |

The neural network, SVM and logistic regression tie at about 97.5% CV, because after scaling the classes are almost linearly separable.
Naive Bayes is weakest on recall: its "independent features" assumption is broken (radius vs perimeter r = 0.998).
The depth-3 tree is the easiest to explain but the least accurate.

**Regression** (Auto MPG)

| Model | Test MSE | Test R² | 10-fold CV R² |
|---|---|---|---|
| Simple linear (horsepower) | 22.15 | 0.566 | 0.586 |
| Polynomial, degree 2 (horsepower) | 18.42 | 0.639 | 0.670 |
| Multiple linear (6 features) | 10.50 | 0.794 | 0.800 |
| Ridge (alpha = 2.51) | 10.58 | 0.793 | 0.800 |
| Lasso (alpha = 0.050) | 10.45 | 0.795 | 0.802 |

**Clustering** (Iris, 3 clusters): k-means silhouette 0.553, purity 0.893, ARI 0.730;
hierarchical (ward) silhouette 0.554, purity 0.893, ARI 0.731.

---

## 🎤 Viva quick answers

Same shape every time: 🧠 gist · 📌 what my code shows · ❓ likely questions

### Common to all practicals
- ❓ **Why split train/test?** To measure performance on data the model has never seen (generalisation).
- ❓ **What is k-fold CV?** Cut the data into k parts. Each part is the test set once, and the other k−1 train. Report mean ± std.
  It uses every row for testing and doesn't depend on one lucky split, so it's more reliable than one 114-row test set.
- ❓ **`stratify=y`?** Keeps the malignant/benign ratio the same in train and test. **`random_state=42`?** Same split every run (reproducible).
- ❓ **Why `StandardScaler`?** z = (x − mean)/std puts all features on one scale.
  It's needed for distance or gradient models (k-NN, SVM, logistic regression, neural network, Ridge/Lasso, k-means), not for Naive Bayes or trees.
- ❓ **Why a pipeline?** The scaler learns mean/std from the training data only, even inside each CV fold, so there is no data leakage from the test data.
- ❓ **Over-fitting vs under-fitting?** Over: great on train, poor on test (memorises noise, high variance).
  Under: poor on both (too simple, high bias). P3 and P8 show both.
- ❓ **Supervised or unsupervised?** P1–P9 are supervised (labels given). P10–P11 are unsupervised (no labels).

### 1 · Naive Bayes
- 🧠 Bayes' theorem P(c|x) ∝ P(c)·P(x₁|c)·P(x₂|c)… and pick the class with the larger posterior.
- 📌 GaussianNB learns a mean and variance per feature per class (the bell curves in the plot). It needs no scaling.
- ❓ *Why "naive"?* It assumes features are independent given the class. That's rarely true, but it is fast and often works.
- ❓ *Why did it miss 7 cancers?* Correlated features (radius/perimeter/area) are counted as separate evidence, so the evidence is double-counted.
- ❓ *Zero-frequency problem?* With counted (categorical) features, one zero count makes the whole product 0. Fix it with Laplace (add-one) smoothing.

### 2 · Simple & multiple linear regression
- 🧠 Fit ŷ = b₀ + b₁x (or + b₂x₂ + …) by minimising the sum of squared errors (OLS).
- 📌 mpg = 40.61 − 0.163 × horsepower. Least-squares formulas and gradient descent give the same line (Part C).
- ❓ *Formulas?* b₁ = Σ(x−x̄)(y−ȳ) / Σ(x−x̄)², b₀ = ȳ − b₁x̄.
- ❓ *Gradient descent?* Repeat w ← w − α·∂MSE/∂w. α is the learning rate (too big diverges, too small is slow). x was scaled so it converges fast.
- ❓ *R² = 0.79 means?* The model explains 79% of the variation in mpg.
- ❓ *Why is the displacement coefficient so small (0.001)?* Raw coefficients depend on units, so you can't compare them unscaled (P4 scales them).

### 3 · Polynomial regression
- 🧠 Add x², x³ … as new columns, then run ordinary linear regression. It is still *linear in the coefficients*.
- 📌 mpg vs horsepower bends. Degree 2 cuts CV error from 24.8 to 19.7. Higher degrees lower *training* error, but CV error climbs (20.8 at degree 10).
- ❓ *How did you choose the degree?* 10-fold CV on training data: degree 2 gives the biggest drop, and higher degrees add complexity for no gain.
- ❓ *Bias–variance?* Degree 1 has high bias (under-fits). Degree 10 has high variance (wiggly, over-fits).

### 4 · Lasso & Ridge
- 🧠 Ridge = SSE + α·Σb² (L2) shrinks coefficients but never to exactly 0. Lasso = SSE + α·Σ|b| (L1) can set coefficients to exactly 0, which is feature selection.
- 📌 Plain regression gives displacement a nonsense *positive* sign (multicollinearity: r = 0.95 with cylinders). Ridge fixes the sign, and Lasso sets it to 0.
  With 83 polynomial features, plain regression over-fits (train R² 0.93, test 0.82), and Ridge/Lasso raise test R² to 0.87.
- ❓ *What is alpha?* Penalty strength. α = 0 is plain regression, and a large α pushes all coefficients towards 0 (under-fit). I chose it by 10-fold CV (RidgeCV/LassoCV).
- ❓ *Why scale first?* The penalty compares coefficient sizes, which depend on units.
- ❓ *When to use which?* Ridge suits many correlated features. Lasso suits when you suspect only a few features matter.

### 5 · Logistic regression
- 🧠 z = b·x + b₀, P(malignant) = sigmoid(z) = 1/(1+e⁻ᶻ), predict 1 if P ≥ 0.5. It is a classification model despite the name.
- 📌 Top features: worst texture, radius error (odds ratio about 4.2 and 3.4 per standard deviation). Threshold 0.5 → 0.1 raises recall from 0.93 to 0.98 but FP goes 1 → 5.
- ❓ *Loss function?* Log-loss / cross-entropy (maximum likelihood), minimised by gradient descent.
- ❓ *Why not linear regression for classes?* It outputs values outside 0–1. The sigmoid squashes the output into a probability.
- ❓ *What is C?* sklearn's built-in L2 penalty, with C = 1/α (smaller C = stronger penalty).

### 6 · Neural network (MLP)
- 🧠 Layers of neurons: output = activation(w·x + b). Trained by backpropagation (forward pass, loss, gradients backwards, update weights).
- 📌 30 → 16 → 8 → 1, ReLU hidden layers, sigmoid output, 641 weights + biases, Adam optimiser, 348 epochs. XOR: the perceptron scores 0.5 and the MLP scores 1.0.
- ❓ *Perceptron vs MLP?* A perceptron is one neuron and draws one straight line, so it can't solve XOR. Hidden layers let the boundary bend.
- ❓ *Why a non-linear activation?* Without it, stacked layers collapse into one linear model.
- ❓ *Epoch? Learning rate?* An epoch is one pass over the training data. The learning rate is the size of each weight update.

### 7 · k-NN
- 🧠 Lazy learner: store the data, find the k nearest points (Euclidean distance) and take a majority vote.
- 📌 k = 3 chosen by 10-fold CV over odd k = 1…29. Without scaling, CV accuracy falls from 96.8% to 93.0%.
- ❓ *Why odd k?* With two classes, an odd number of votes can't tie.
- ❓ *Small vs large k?* k = 1 is noisy (over-fits). A very large k is too smooth (under-fits).
- ❓ *Weakness?* Prediction is slow (it compares against every training point), it needs scaling, and it suffers from the curse of dimensionality.

### 8 · Decision tree
- 🧠 Ask the yes/no question with the highest information gain, then repeat on each branch (the ID3 idea).
- 📌 Root: "worst perimeter ≤ 114.45?". Entropy 0.953 → information gain 0.587, computed by hand and matching sklearn.
  A full tree reaches 100% train accuracy but only about 93% CV, so it over-fits, and max_depth = 3 is enough.
- ❓ *Entropy?* H = −Σ pᵢ log₂ pᵢ. It is 0 for a pure node and 1 for a 50/50 mix. *Information gain* = H(parent) − weighted H(children).
- ❓ *Gini?* sklearn's default impurity, 1 − Σpᵢ², which behaves like entropy.
- ❓ *How to stop over-fitting?* Pre-pruning (max_depth, min samples per leaf) or post-pruning. A tree needs no scaling.

### 9 · SVM
- 🧠 Choose the boundary with the widest margin (width 2/‖w‖). Support vectors are the points on or inside the margin.
- 📌 The RBF kernel won by CV. 107 of 455 training points are support vectors. The 2-D PCA picture shows the boundary and both margin lines.
- ❓ *C?* The penalty for points inside the margin. Big C gives a narrow margin (risk of over-fitting); small C gives a wide margin.
- ❓ *Kernel trick?* It compares points as if they were mapped into a higher dimension, where a flat boundary works (linear, poly, RBF, sigmoid).
- ❓ *Why `decision_function` for AUC?* An SVM gives a signed distance, not a probability. AUC only needs a score that ranks the tumours.

### 10 · K-means
- 🧠 Pick k centroids, assign each point to the nearest one, move each centroid to the mean of its points, and repeat until nothing changes. This minimises WCSS.
- 📌 The elbow is at k = 3. Silhouette prefers k = 2 because versicolor and virginica overlap. Setosa is found perfectly, and purity is 89.3%.
- ❓ *How to choose k?* The elbow method (WCSS vs k) plus the silhouette score (−1 to +1) plus domain knowledge.
- ❓ *Why `n_init=10`?* The result depends on the starting centroids, so it runs 10 times and keeps the lowest WCSS.
- ❓ *Why no scaling here?* All features are in cm. Scaling made the result worse (ARI 0.73 → 0.62) because it boosts sepal width, the weakest feature.
- ❓ *Limits?* k must be chosen first, it is sensitive to outliers and scale, and it assumes round, similar-size clusters.

### 11 · Hierarchical clustering
- 🧠 Agglomerative (bottom-up): every point starts alone, and the two closest clusters merge repeatedly. The dendrogram records the merges.
- 📌 Cut the ward dendrogram at height 10 to get 3 clusters (the gaps between merges are 6.4 → 12.3 → 32.4). It gives the same purity as k-means.
- ❓ *Linkage types?* Single = closest pair (chains: [98, 50, 2]). Complete = farthest pair. Average = all pairs. Ward = least increase in variance.
- ❓ *Agglomerative vs divisive?* Bottom-up merging vs top-down splitting.
- ❓ *Vs k-means?* No need to fix k in advance, and you see the whole hierarchy. But it is slower: it needs all pairwise distances, O(n²).

---

## 📁 Files

```
practicals/
├── 01_ … 11_*.py      the practicals
├── datasets/          auto_mpg.csv (UCI Auto MPG)
├── outputs/           printed results (.txt) + plots (.png) of every practical
├── run_all.py         helper: runs all practicals and refreshes outputs/
├── requirements.txt   libraries to install on another computer
└── .venv/             ready Python environment on this laptop (not committed to git)
```

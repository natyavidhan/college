"""
PRACTICAL 7 - K-NEAREST NEIGHBOURS (K-NN) CLASSIFIER
====================================================
Aim     : Predict whether a breast tumour is malignant or benign with
          k-NN, choose k by cross-validation and evaluate the model.

Dataset : Breast Cancer Wisconsin (Diagnostic) - UCI repository
          (built into scikit-learn). 569 tumours x 30 numeric features.
          Target: 1 = malignant, 0 = benign.

Idea    : k-NN has no real training step ("lazy learner"): it just stores
          the training data. To classify a new tumour:
            1. find its distance to every training tumour
               (Euclidean distance = sqrt(sum of (xi - yi)^2))
            2. take the k nearest ones
            3. majority vote of their classes = the prediction
          Small k -> noisy, over-fits.  Large k -> too smooth, under-fits.
          Distances depend on units, so the features must be scaled.

Run     : python 07_knn.py
"""
import matplotlib.pyplot as plt
from sklearn.datasets import load_breast_cancer
from sklearn.model_selection import (train_test_split, StratifiedKFold, cross_validate,
                                     cross_val_score)
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import (confusion_matrix, roc_auc_score, roc_curve, recall_score,
                             make_scorer, ConfusionMatrixDisplay)

# colour-blind-safe colours for the plots (optional): blue, orange, aqua
COLOURS = ["#2a78d6", "#eb6834", "#1baf7a"]
plt.rcParams["axes.prop_cycle"] = plt.cycler(color=COLOURS)

# %% STEP 1 - Load the data
data = load_breast_cancer(as_frame=True)
X = data.data                          # 569 rows x 30 feature columns
y = (data.target == 0).astype(int)     # 1 = malignant (positive class), 0 = benign
print("Dataset :", X.shape[0], "tumours,", X.shape[1], "features")
print("Classes : malignant (1) =", y.sum(), "| benign (0) =", (y == 0).sum())

# %% STEP 2 - Split into a training set (80%) and a test set (20%)
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, stratify=y, random_state=42)
print("Train   :", len(X_train), "rows | Test:", len(X_test), "rows")
kfold = StratifiedKFold(n_splits=10, shuffle=True, random_state=42)

# %% STEP 3a - Choose k with 10-fold CV on the training data
# Odd k only: with two classes, an odd number of voters can never tie.
k_values = list(range(1, 31, 2))
k_scores = []
for k in k_values:
    candidate = make_pipeline(StandardScaler(), KNeighborsClassifier(n_neighbors=k))
    k_scores.append(cross_val_score(candidate, X_train, y_train, cv=kfold).mean())
best_k = k_values[k_scores.index(max(k_scores))]
print("\nk  :", " ".join(f"{k:5d}" for k in k_values))
print("acc:", " ".join(f"{s:5.3f}" for s in k_scores))
print(f"Best k = {best_k} (10-fold CV accuracy {max(k_scores):.4f})")

# %% STEP 3 - Build and "train" the model (it just stores the scaled training data)
# Default distance: Minkowski with p = 2, which is the Euclidean distance.
model = make_pipeline(StandardScaler(), KNeighborsClassifier(n_neighbors=best_k))
model.fit(X_train, y_train)

# %% STEP 4 - Predict on the unseen test set
y_pred = model.predict(X_test)                  # majority vote of the k neighbours
y_score = model.predict_proba(X_test)[:, 1]     # fraction of the k neighbours that are malignant

# %% STEP 5 - Evaluate on the test set
tn, fp, fn, tp = confusion_matrix(y_test, y_pred).ravel()

accuracy    = (tp + tn) / (tp + tn + fp + fn)
error       = 1 - accuracy
precision   = tp / (tp + fp)
recall      = tp / (tp + fn)            # sensitivity / TPR
specificity = tn / (tn + fp)            # TNR
f1          = 2 * precision * recall / (precision + recall)
auc         = roc_auc_score(y_test, y_score)

print(f"\n--- TEST SET RESULTS ({len(y_test)} tumours, k = {best_k}) ---")
print(f"TP = {tp:3d}   FN = {fn:3d}")
print(f"FP = {fp:3d}   TN = {tn:3d}")
print(f"Accuracy    = {accuracy:.4f}")
print(f"Error rate  = {error:.4f}")
print(f"Precision   = {precision:.4f}")
print(f"Recall      = {recall:.4f}")
print(f"Specificity = {specificity:.4f}")
print(f"F1-score    = {f1:.4f}")
print(f"AUC         = {auc:.4f}")

# %% STEP 6 - 10-fold cross-validation on the whole dataset
scoring = {
    "accuracy":    "accuracy",
    "precision":   "precision",
    "recall":      "recall",
    "specificity": make_scorer(recall_score, pos_label=0),   # specificity = recall of class 0
    "f1":          "f1",
    "auc":         "roc_auc",
}
cv = cross_validate(model, X, y, cv=kfold, scoring=scoring)

print("\n--- 10-FOLD CROSS-VALIDATION (mean +/- std of the 10 folds) ---")
for name in scoring:
    scores = cv["test_" + name]
    print(f"{name:<12}= {scores.mean():.4f} +/- {scores.std():.4f}")

# %% EXTRA 1 - One prediction, step by step
scaler, knn = model[0], model[-1]
distances, indices = knn.kneighbors(scaler.transform(X_test.iloc[[0]]))
print("\n--- HOW ONE TEST TUMOUR IS CLASSIFIED ---")
print(f"Distances to its {best_k} nearest training tumours:", distances[0].round(2))
print("Their classes (1 = malignant)               :", y_train.iloc[indices[0]].tolist())
print("Majority vote = predicted class:", y_pred[0], "| actual class:", y_test.iloc[0])

# %% EXTRA 2 - Why scaling matters for k-NN
raw = KNeighborsClassifier(n_neighbors=best_k)
print("\n--- SCALING ---")
print(f"Without scaling: CV accuracy = {cross_val_score(raw, X, y, cv=kfold).mean():.4f}")
print(f"With scaling   : CV accuracy = {cv['test_accuracy'].mean():.4f}")
print("Unscaled, 'mean area' (hundreds) swamps 'mean smoothness' (~0.1) in the distance.")

# %% STEP 7 - Plots
fig, (ax1, ax2, ax3) = plt.subplots(1, 3, figsize=(16, 4.8))

ConfusionMatrixDisplay.from_predictions(y_test, y_pred, display_labels=["benign", "malignant"],
                                        cmap="Blues", colorbar=False, ax=ax1)
ax1.set_title(f"Confusion matrix (test set, k = {best_k})")

fpr, tpr, thresholds = roc_curve(y_test, y_score)   # one (FPR, TPR) point per threshold
ax2.plot(fpr, tpr, lw=2, label=f"k-NN, k = {best_k} (AUC = {auc:.3f})")
ax2.plot([0, 1], [0, 1], "--", color="gray", label="random guess (AUC = 0.5)")
ax2.set_xlabel("False positive rate = 1 - specificity")
ax2.set_ylabel("True positive rate = recall")
ax2.set_title("ROC curve (test set)")
ax2.legend(loc="lower right")
ax2.grid(alpha=0.3)

ax3.plot(k_values, k_scores, "o-", lw=2)
ax3.axvline(best_k, color="gray", ls="--", label=f"best k = {best_k}")
ax3.set_xlabel("k (number of neighbours)")
ax3.set_ylabel("10-fold CV accuracy (training data)")
ax3.set_title("Choosing k")
ax3.legend()
ax3.grid(alpha=0.3)

plt.tight_layout()
plt.show()

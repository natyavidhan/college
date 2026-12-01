"""
PRACTICAL 9 - SUPPORT VECTOR MACHINE (SVM) CLASSIFIER
=====================================================
Aim     : Predict whether a breast tumour is malignant or benign with an
          SVM, choose the kernel by cross-validation and evaluate the model.

Dataset : Breast Cancer Wisconsin (Diagnostic) - UCI repository
          (built into scikit-learn). 569 tumours x 30 numeric features.
          Target: 1 = malignant, 0 = benign.

Idea    : Find the boundary (hyperplane  w . x + b = 0) with the WIDEST
          MARGIN between the two classes. The margin edges are
          w . x + b = +1 and -1, so the margin width is 2 / ||w||.
          Support vectors = training points on or inside the margin;
          only they decide where the boundary goes.
          C (soft margin): penalty for points inside the margin or on the
          wrong side. Big C -> narrow margin, few mistakes allowed (can
          over-fit). Small C -> wide margin, more mistakes allowed.
          Kernel trick: if no straight boundary works, a kernel (e.g. RBF)
          compares points as if they were mapped into a higher dimension,
          where a flat boundary can separate them.

Run     : python 09_svm.py
"""
import matplotlib.pyplot as plt
from sklearn.datasets import load_breast_cancer
from sklearn.model_selection import (train_test_split, StratifiedKFold, cross_validate,
                                     cross_val_score)
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline
from sklearn.svm import SVC
from sklearn.decomposition import PCA
from sklearn.inspection import DecisionBoundaryDisplay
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

# %% STEP 3a - Choose the kernel with 10-fold CV on the training data
print("\nkernel   | 10-fold CV accuracy")
kernel_scores = {}
for kernel in ["linear", "poly", "rbf", "sigmoid"]:
    candidate = make_pipeline(StandardScaler(), SVC(kernel=kernel))
    kernel_scores[kernel] = cross_val_score(candidate, X_train, y_train, cv=kfold).mean()
    print(f"{kernel:<8} | {kernel_scores[kernel]:.4f}")
best_kernel = max(kernel_scores, key=kernel_scores.get)
print("Best kernel =", best_kernel)

# %% STEP 3 - Build and train the model
# Scaling matters: the margin is measured with distances, so units would distort it.
model = make_pipeline(StandardScaler(), SVC(kernel=best_kernel, C=1.0))
model.fit(X_train, y_train)

# %% STEP 4 - Predict on the unseen test set
y_pred = model.predict(X_test)                  # which side of the boundary
y_score = model.decision_function(X_test)       # signed distance from the boundary
# (an SVM gives scores, not probabilities; ROC/AUC only needs a score that ranks tumours)

# %% STEP 5 - Evaluate on the test set
tn, fp, fn, tp = confusion_matrix(y_test, y_pred).ravel()

accuracy    = (tp + tn) / (tp + tn + fp + fn)
error       = 1 - accuracy
precision   = tp / (tp + fp)
recall      = tp / (tp + fn)            # sensitivity / TPR
specificity = tn / (tn + fp)            # TNR
f1          = 2 * precision * recall / (precision + recall)
auc         = roc_auc_score(y_test, y_score)

print(f"\n--- TEST SET RESULTS ({len(y_test)} tumours, kernel = {best_kernel}) ---")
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

# %% EXTRA 1 - Support vectors
svm = model[-1]                                  # the SVC inside the pipeline
print("\n--- SUPPORT VECTORS ---")
print(f"{svm.n_support_.sum()} of {len(X_train)} training tumours are support vectors "
      f"(benign: {svm.n_support_[0]}, malignant: {svm.n_support_[1]}).")
print("Only these points define the boundary; deleting any other point changes nothing.")

# %% EXTRA 2 - A picture of the margin in 2-D
# 30 features cannot be drawn, so PCA squeezes them into 2 components
# (just for this picture) and a linear SVM is trained on those 2.
X2 = make_pipeline(StandardScaler(), PCA(n_components=2)).fit_transform(X_train)
y2 = y_train.to_numpy()
svm2 = SVC(kernel="linear", C=1.0).fit(X2, y2)

# %% STEP 7 - Plots
fig, (ax1, ax2, ax3) = plt.subplots(1, 3, figsize=(17, 5))

ConfusionMatrixDisplay.from_predictions(y_test, y_pred, display_labels=["benign", "malignant"],
                                        cmap="Blues", colorbar=False, ax=ax1)
ax1.set_title(f"Confusion matrix (test set, {best_kernel} kernel)")

fpr, tpr, thresholds = roc_curve(y_test, y_score)   # one (FPR, TPR) point per threshold
ax2.plot(fpr, tpr, lw=2, label=f"SVM, {best_kernel} kernel (AUC = {auc:.3f})")
ax2.plot([0, 1], [0, 1], "--", color="gray", label="random guess (AUC = 0.5)")
ax2.set_xlabel("False positive rate = 1 - specificity")
ax2.set_ylabel("True positive rate = recall")
ax2.set_title("ROC curve (test set)")
ax2.legend(loc="lower right")
ax2.grid(alpha=0.3)

DecisionBoundaryDisplay.from_estimator(svm2, X2, response_method="decision_function",
                                       plot_method="contour", levels=[-1, 0, 1],
                                       linestyles=["--", "-", "--"], colors="black", ax=ax3)
for c, name in enumerate(["benign", "malignant"]):
    ax3.scatter(X2[y2 == c, 0], X2[y2 == c, 1], s=12, alpha=0.7, color=COLOURS[c], label=name)
sv = svm2.support_vectors_
ax3.scatter(sv[:, 0], sv[:, 1], s=70, facecolors="none", edgecolors="black", linewidths=0.8,
            label=f"support vectors ({len(sv)})")
ax3.set_xlabel("principal component 1")
ax3.set_ylabel("principal component 2")
ax3.set_title("Linear SVM in 2-D: boundary (solid) and margin (dashed)")
ax3.legend(loc="upper left")

plt.tight_layout()
plt.show()

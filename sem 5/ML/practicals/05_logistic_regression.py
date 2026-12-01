"""
PRACTICAL 5 - LOGISTIC REGRESSION
=================================
Aim     : Predict whether a breast tumour is malignant or benign with
          logistic regression and evaluate the model.

Dataset : Breast Cancer Wisconsin (Diagnostic) - UCI repository
          (built into scikit-learn). 569 tumours x 30 numeric features.
          Target: 1 = malignant, 0 = benign.

Idea    : z = b0 + b1*x1 + ... + b30*x30          (a linear score)
          P(malignant | x) = sigmoid(z) = 1 / (1 + e^(-z))   (squashed into 0..1)
          Predict malignant if P >= 0.5 (i.e. z >= 0).
          The b's are learnt by maximising the likelihood
          (= minimising the log-loss / cross-entropy) with gradient descent.
          Despite the name, it is a CLASSIFICATION model.

Run     : python 05_logistic_regression.py
"""
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.datasets import load_breast_cancer
from sklearn.model_selection import train_test_split, StratifiedKFold, cross_validate
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline
from sklearn.linear_model import LogisticRegression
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

# %% STEP 3 - Build and train the model
# StandardScaler puts every feature on the same scale (mean 0, std 1), which
# helps gradient descent converge. The pipeline learns the scaling from the
# training data only, so no information leaks from the test set.
# scikit-learn adds a small L2 penalty by default (C = 1.0, where C = 1/alpha).
model = make_pipeline(StandardScaler(), LogisticRegression(max_iter=1000))
model.fit(X_train, y_train)

# %% STEP 4 - Predict on the unseen test set
y_pred = model.predict(X_test)                  # predicted class: 0 or 1
y_score = model.predict_proba(X_test)[:, 1]     # P(malignant | x), used for ROC / AUC

# %% STEP 5 - Evaluate on the test set
tn, fp, fn, tp = confusion_matrix(y_test, y_pred).ravel()

accuracy    = (tp + tn) / (tp + tn + fp + fn)
error       = 1 - accuracy
precision   = tp / (tp + fp)
recall      = tp / (tp + fn)            # sensitivity / TPR
specificity = tn / (tn + fp)            # TNR
f1          = 2 * precision * recall / (precision + recall)
auc         = roc_auc_score(y_test, y_score)

print(f"\n--- TEST SET RESULTS ({len(y_test)} tumours) ---")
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
kfold = StratifiedKFold(n_splits=10, shuffle=True, random_state=42)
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

# %% EXTRA 1 - Which features push a tumour towards "malignant"?
logreg = model[-1]                               # the LogisticRegression inside the pipeline
coefs = pd.Series(logreg.coef_[0], index=X.columns)
top = coefs.reindex(coefs.abs().sort_values(ascending=False).index)[:5]
print("\n--- TOP 5 COEFFICIENTS (features are scaled) ---")
print("odds ratio = e^b = how the odds of malignant multiply for +1 std of the feature")
for feature, b in top.items():
    print(f"{feature:<22} b = {b:+.3f}   odds ratio = {np.exp(b):.2f}")

# %% EXTRA 2 - Moving the 0.5 threshold trades recall against specificity
print("\n--- CHANGING THE THRESHOLD ---")
print("threshold | FN | FP | recall | specificity")
for threshold in [0.1, 0.3, 0.5, 0.7, 0.9]:
    t_pred = (y_score >= threshold).astype(int)
    t_tn, t_fp, t_fn, t_tp = confusion_matrix(y_test, t_pred).ravel()
    print(f"{threshold:9.1f} | {t_fn:2d} | {t_fp:2d} | {t_tp / (t_tp + t_fn):6.3f} | "
          f"{t_tn / (t_tn + t_fp):11.3f}")
print("A lower threshold catches more cancers (fewer FN) but raises more false alarms (FP).")
print("The ROC curve shows every threshold at once; AUC summarises it in one number.")

# %% STEP 7 - Plots
fig, (ax1, ax2, ax3) = plt.subplots(1, 3, figsize=(16, 4.8))

ConfusionMatrixDisplay.from_predictions(y_test, y_pred, display_labels=["benign", "malignant"],
                                        cmap="Blues", colorbar=False, ax=ax1)
ax1.set_title("Confusion matrix (test set)")

fpr, tpr, thresholds = roc_curve(y_test, y_score)   # one (FPR, TPR) point per threshold
ax2.plot(fpr, tpr, lw=2, label=f"Logistic regression (AUC = {auc:.3f})")
ax2.plot([0, 1], [0, 1], "--", color="gray", label="random guess (AUC = 0.5)")
ax2.set_xlabel("False positive rate = 1 - specificity")
ax2.set_ylabel("True positive rate = recall")
ax2.set_title("ROC curve (test set)")
ax2.legend(loc="lower right")
ax2.grid(alpha=0.3)

# The sigmoid: every test tumour sits on the S-curve at its score z
z = model.decision_function(X_test)              # z = b0 + b . x  for each test tumour
zs = np.linspace(z.min(), z.max(), 300)
ax3.plot(zs, 1 / (1 + np.exp(-zs)), color="black", lw=2, label="sigmoid 1 / (1 + e^-z)")
for c, name in enumerate(["benign", "malignant"]):
    ax3.scatter(z[y_test == c], y_score[y_test == c], s=22, alpha=0.8, color=COLOURS[c],
                label=f"actual {name}")
ax3.axhline(0.5, color="gray", ls="--", lw=1)
ax3.set_xlabel("z = b0 + b . x")
ax3.set_ylabel("P(malignant)")
ax3.set_title("Sigmoid turns the score z into a probability")
ax3.legend()
ax3.grid(alpha=0.3)

plt.tight_layout()
plt.show()

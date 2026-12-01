"""
PRACTICAL 1 - NAIVE BAYES CLASSIFIER
====================================
Aim     : Predict whether a breast tumour is malignant (cancer) or benign
          with a Gaussian Naive Bayes classifier and evaluate the model.

Dataset : Breast Cancer Wisconsin (Diagnostic) - UCI repository.
          Built into scikit-learn, so no download is needed.
          569 tumours x 30 numeric features (radius, texture, area, ...).
          Target: 1 = malignant, 0 = benign.

Idea    : Bayes' theorem   P(class | x) = P(x | class) * P(class) / P(x)
          "Naive"    -> assume the features are independent given the class,
                        so P(x | class) = P(x1 | class) * P(x2 | class) * ...
          "Gaussian" -> each P(xi | class) is a bell curve (normal distribution)
                        whose mean and variance are learnt from training data.
          The model predicts the class with the larger P(class | x).

Run     : python 01_naive_bayes.py
"""
import numpy as np
import matplotlib.pyplot as plt
from sklearn.datasets import load_breast_cancer
from sklearn.model_selection import train_test_split, StratifiedKFold, cross_validate
from sklearn.naive_bayes import GaussianNB
from sklearn.metrics import (confusion_matrix, roc_auc_score, roc_curve, recall_score,
                             make_scorer, ConfusionMatrixDisplay)

# colour-blind-safe colours for the plots (optional): blue, orange, aqua
COLOURS = ["#2a78d6", "#eb6834", "#1baf7a"]
plt.rcParams["axes.prop_cycle"] = plt.cycler(color=COLOURS)

# %% STEP 1 - Load the data
data = load_breast_cancer(as_frame=True)
X = data.data                          # 569 rows x 30 feature columns
y = (data.target == 0).astype(int)     # scikit-learn stores malignant as 0, so flip it:
                                       # 1 = malignant (the "positive" class we want to catch)
print("Dataset :", X.shape[0], "tumours,", X.shape[1], "features")
print("Classes : malignant (1) =", y.sum(), "| benign (0) =", (y == 0).sum())

# %% STEP 2 - Split into a training set (80%) and a test set (20%)
# stratify=y keeps the malignant/benign ratio the same in both parts.
# random_state=42 gives the same split every time, so results are repeatable.
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, stratify=y, random_state=42)
print("Train   :", len(X_train), "rows | Test:", len(X_test), "rows")

# %% STEP 3 - Build and train the model
# No feature scaling needed: Gaussian NB treats every feature on its own
# (its own mean and variance), so units do not matter.
model = GaussianNB()
model.fit(X_train, y_train)

# %% STEP 4 - Predict on the unseen test set
y_pred = model.predict(X_test)                  # predicted class: 0 or 1
y_score = model.predict_proba(X_test)[:, 1]     # P(malignant | x), used for ROC / AUC

# %% STEP 5 - Evaluate on the test set
# confusion_matrix gives [[TN, FP], [FN, TP]]  (rows = actual, columns = predicted)
tn, fp, fn, tp = confusion_matrix(y_test, y_pred).ravel()

accuracy    = (tp + tn) / (tp + tn + fp + fn)
error       = 1 - accuracy                      # misclassification rate
precision   = tp / (tp + fp)                    # of predicted malignant, how many really are
recall      = tp / (tp + fn)                    # sensitivity / TPR: of real malignant, how many we caught
specificity = tn / (tn + fp)                    # TNR: of real benign, how many we called benign
f1          = 2 * precision * recall / (precision + recall)
auc         = roc_auc_score(y_test, y_score)    # area under the ROC curve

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
# The data is cut into 10 equal parts (folds). Each fold is the test set once
# while the other 9 train the model, which gives 10 scores per metric.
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

# %% EXTRA - What did the model learn?
print("\n--- WHAT THE MODEL LEARNT ---")
print(f"Prior P(benign) = {model.class_prior_[0]:.3f} | P(malignant) = {model.class_prior_[1]:.3f}")
print("Mean of 'mean radius'   : benign =", round(model.theta_[0, 0], 2),
      "| malignant =", round(model.theta_[1, 0], 2))
# The "naive" assumption is broken here: radius and perimeter are almost the same measurement.
r = X["mean radius"].corr(X["mean perimeter"])
print(f"Correlation of mean radius vs mean perimeter = {r:.3f}  (features are NOT independent)")

# %% STEP 7 - Plots
fig, (ax1, ax2, ax3) = plt.subplots(1, 3, figsize=(16, 4.8))

ConfusionMatrixDisplay.from_predictions(y_test, y_pred, display_labels=["benign", "malignant"],
                                        cmap="Blues", colorbar=False, ax=ax1)
ax1.set_title("Confusion matrix (test set)")

fpr, tpr, thresholds = roc_curve(y_test, y_score)   # one (FPR, TPR) point per threshold
ax2.plot(fpr, tpr, lw=2, label=f"Naive Bayes (AUC = {auc:.3f})")
ax2.plot([0, 1], [0, 1], "--", color="gray", label="random guess (AUC = 0.5)")
ax2.set_xlabel("False positive rate = 1 - specificity")
ax2.set_ylabel("True positive rate = recall")
ax2.set_title("ROC curve (test set)")
ax2.legend(loc="lower right")
ax2.grid(alpha=0.3)

# The two bell curves Gaussian NB learnt for one feature ('mean radius')
xs = np.linspace(X["mean radius"].min(), X["mean radius"].max(), 300)
for c, name in enumerate(["benign", "malignant"]):
    mu, var = model.theta_[c, 0], model.var_[c, 0]
    ax3.hist(X_train["mean radius"][y_train == c], bins=25, density=True, alpha=0.35,
             color=COLOURS[c])
    ax3.plot(xs, np.exp(-(xs - mu) ** 2 / (2 * var)) / np.sqrt(2 * np.pi * var), lw=2,
             color=COLOURS[c], label=f"{name}: mean {mu:.1f}, var {var:.1f}")
ax3.set_xlabel("mean radius")
ax3.set_ylabel("density")
ax3.set_title("P(mean radius | class) learnt by the model")
ax3.legend()

plt.tight_layout()
plt.show()

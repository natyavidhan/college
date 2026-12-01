"""
PRACTICAL 8 - DECISION TREE CLASSIFIER
======================================
Aim     : Predict whether a breast tumour is malignant or benign with a
          decision tree and evaluate the model.

Dataset : Breast Cancer Wisconsin (Diagnostic) - UCI repository
          (built into scikit-learn). 569 tumours x 30 numeric features.
          Target: 1 = malignant, 0 = benign.

Idea    : A tree of yes/no questions such as "worst radius <= 16.8?".
          Built top-down (the ID3 idea): at each node, pick the question
          that best separates the classes, measured with entropy:
              Entropy H(S) = - sum( p_i * log2(p_i) )
                             (0 = pure node, 1 = a 50/50 mix of two classes)
              Information gain = H(parent) - weighted average H(children)
          Choose the question with the highest information gain, then
          repeat on each branch. A leaf predicts its majority class.
          A fully grown tree memorises the training data (over-fitting),
          so we limit its depth (pre-pruning).

Run     : python 08_decision_tree.py
"""
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.datasets import load_breast_cancer
from sklearn.model_selection import (train_test_split, StratifiedKFold, cross_validate,
                                     cross_val_score)
from sklearn.tree import DecisionTreeClassifier, plot_tree, export_text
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

# %% STEP 3a - How deep should the tree be? (10-fold CV on the training data)
full_depth = DecisionTreeClassifier(criterion="entropy", random_state=42).fit(X_train, y_train).get_depth()
depths = list(range(1, full_depth + 1))
train_acc, cv_acc = [], []
print(f"\ndepth | train accuracy | 10-fold CV accuracy   ({full_depth} = fully grown tree)")
for depth in depths:
    tree = DecisionTreeClassifier(criterion="entropy", max_depth=depth, random_state=42)
    train_acc.append(tree.fit(X_train, y_train).score(X_train, y_train))
    cv_acc.append(cross_val_score(tree, X_train, y_train, cv=kfold).mean())
    print(f"{depth:5d} | {train_acc[-1]:14.4f} | {cv_acc[-1]:19.4f}")
print("Training accuracy climbs to 100% (the tree memorises the data), but CV accuracy")
print("is about the same (~93%) for every depth from 3 up. So we keep the simple depth-3 tree.")

# %% STEP 3 - Build and train the model
# No feature scaling needed: a tree only compares one feature with a threshold.
model = DecisionTreeClassifier(criterion="entropy",   # split by information gain
                               max_depth=3,           # pre-pruning: at most 3 questions deep
                               random_state=42)
model.fit(X_train, y_train)

# %% STEP 4 - Predict on the unseen test set
y_pred = model.predict(X_test)                  # class of the leaf each tumour lands in
y_score = model.predict_proba(X_test)[:, 1]     # fraction of malignant tumours in that leaf

# %% STEP 5 - Evaluate on the test set
tn, fp, fn, tp = confusion_matrix(y_test, y_pred).ravel()

accuracy    = (tp + tn) / (tp + tn + fp + fn)
error       = 1 - accuracy
precision   = tp / (tp + fp)
recall      = tp / (tp + fn)            # sensitivity / TPR
specificity = tn / (tn + fp)            # TNR
f1          = 2 * precision * recall / (precision + recall)
auc         = roc_auc_score(y_test, y_score)

print(f"\n--- TEST SET RESULTS ({len(y_test)} tumours, max_depth = 3) ---")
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

# %% EXTRA 1 - Entropy and information gain of the root question, by hand
def entropy(labels):
    p = np.bincount(labels, minlength=2) / len(labels)   # class proportions
    p = p[p > 0]                                          # 0 * log(0) counts as 0
    return -np.sum(p * np.log2(p))

root_feature = X.columns[model.tree_.feature[0]]
root_threshold = model.tree_.threshold[0]
goes_left = X_train[root_feature] <= root_threshold
h_parent = entropy(y_train)
h_left, h_right = entropy(y_train[goes_left]), entropy(y_train[~goes_left])
gain = h_parent - (goes_left.mean() * h_left + (~goes_left).mean() * h_right)
print("\n--- THE ROOT QUESTION, BY HAND ---")
print(f"Question         : is '{root_feature}' <= {root_threshold:.3f}?")
print(f"Entropy before   : {h_parent:.4f}  ({len(y_train)} tumours; scikit-learn stores "
      f"{model.tree_.impurity[0]:.4f})")
print(f"Entropy if yes   : {h_left:.4f}  ({goes_left.sum()} tumours)")
print(f"Entropy if no    : {h_right:.4f}  ({(~goes_left).sum()} tumours)")
print(f"Information gain : {gain:.4f}  <- the highest of all possible questions")

# %% EXTRA 2 - The learnt rules and the most useful features
print("\n--- THE TREE AS RULES (weights = [benign, malignant] training tumours in the leaf) ---")
print(export_text(model, feature_names=list(X.columns), show_weights=True))
importance = pd.Series(model.feature_importances_, index=X.columns).sort_values(ascending=False)
print("Feature importance (share of the total information gain):")
print(importance[importance > 0].round(3).to_string())

# %% STEP 7 - Plots
fig, (ax1, ax2, ax3) = plt.subplots(1, 3, figsize=(16, 4.8))

ConfusionMatrixDisplay.from_predictions(y_test, y_pred, display_labels=["benign", "malignant"],
                                        cmap="Blues", colorbar=False, ax=ax1)
ax1.set_title("Confusion matrix (test set)")

fpr, tpr, thresholds = roc_curve(y_test, y_score)   # one (FPR, TPR) point per threshold
ax2.plot(fpr, tpr, lw=2, label=f"Decision tree (AUC = {auc:.3f})")
ax2.plot([0, 1], [0, 1], "--", color="gray", label="random guess (AUC = 0.5)")
ax2.set_xlabel("False positive rate = 1 - specificity")
ax2.set_ylabel("True positive rate = recall")
ax2.set_title("ROC curve (test set)")
ax2.legend(loc="lower right")
ax2.grid(alpha=0.3)

ax3.plot(depths, train_acc, "o-", lw=2, label="training accuracy")
ax3.plot(depths, cv_acc, "s-", lw=2, label="10-fold CV accuracy")
ax3.axvline(3, color="gray", ls="--", label="chosen max_depth = 3")
ax3.set_xlabel("max_depth")
ax3.set_ylabel("accuracy")
ax3.set_title("Deeper trees over-fit")
ax3.legend()
ax3.grid(alpha=0.3)
plt.tight_layout()

# Second window: the tree itself
plt.figure(figsize=(18, 7))
plot_tree(model, feature_names=list(X.columns), class_names=["benign", "malignant"],
          filled=True, rounded=True, fontsize=9)
plt.title("Decision tree (criterion = entropy, max_depth = 3)")
plt.show()

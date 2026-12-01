"""
PRACTICAL 6 - ARTIFICIAL NEURAL NETWORK (MULTILAYER PERCEPTRON)
===============================================================
Aim     : Predict whether a breast tumour is malignant or benign with a
          neural network and evaluate the model.

Dataset : Breast Cancer Wisconsin (Diagnostic) - UCI repository
          (built into scikit-learn). 569 tumours x 30 numeric features.
          Target: 1 = malignant, 0 = benign.

Idea    : One neuron:  output = activation(w . x + b)
          A perceptron is one neuron with a step activation: it can only
          draw ONE straight line (hyperplane) between the classes.
          A multilayer perceptron (MLP) stacks layers of neurons:
              30 inputs -> 16 hidden (ReLU) -> 8 hidden (ReLU) -> 1 output (sigmoid)
          Training = backpropagation: forward pass -> loss (log-loss) ->
          send the error backwards to get each weight's gradient -> update
          the weights by gradient descent (here the Adam optimiser).
          One pass over the training data = one epoch.

Run     : python 06_neural_network.py
"""
import numpy as np
import matplotlib.pyplot as plt
from sklearn.datasets import load_breast_cancer
from sklearn.model_selection import train_test_split, StratifiedKFold, cross_validate
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline
from sklearn.neural_network import MLPClassifier
from sklearn.linear_model import Perceptron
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
# Scaling matters for neural networks: big raw values (area is ~1000, smoothness
# is ~0.1) would make gradient descent slow and unstable.
model = make_pipeline(
    StandardScaler(),
    MLPClassifier(hidden_layer_sizes=(16, 8),   # two hidden layers: 16 and 8 neurons
                  activation="relu",            # ReLU(z) = max(0, z) in the hidden layers
                  solver="adam",                # gradient-descent optimiser
                  max_iter=1000,                # at most 1000 epochs
                  random_state=42))             # same starting weights every run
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

# %% EXTRA 1 - What does the trained network look like?
mlp = model[-1]                                  # the MLPClassifier inside the pipeline
layers = [X.shape[1]] + list(mlp.hidden_layer_sizes) + [mlp.n_outputs_]
n_params = sum(w.size for w in mlp.coefs_) + sum(b.size for b in mlp.intercepts_)
print("\n--- THE NETWORK ---")
print("Layers            :", " -> ".join(str(n) for n in layers))
print("Weight matrices   :", [w.shape for w in mlp.coefs_])
print("Weights + biases  :", n_params, "(all learnt by backpropagation)")
print("Output activation :", mlp.out_activation_, "(= sigmoid, gives P(malignant))")
print("Epochs trained    :", mlp.n_iter_)
print(f"Final training loss: {mlp.loss_:.4f}")

# %% EXTRA 2 - Why do we need hidden layers? The XOR problem
X_xor = np.array([[0, 0], [0, 1], [1, 0], [1, 1]])
y_xor = np.array([0, 1, 1, 0])                   # 1 when exactly one input is 1
perceptron = Perceptron(random_state=0).fit(X_xor, y_xor)
mlp_xor = MLPClassifier(hidden_layer_sizes=(4,), activation="tanh", solver="lbfgs",
                        max_iter=1000, random_state=0).fit(X_xor, y_xor)
print("\n--- XOR: true answers", y_xor, "---")
print("Perceptron (no hidden layer)  predicts", perceptron.predict(X_xor),
      "-> accuracy", perceptron.score(X_xor, y_xor))
print("MLP (1 hidden layer of 4)     predicts", mlp_xor.predict(X_xor),
      "-> accuracy", mlp_xor.score(X_xor, y_xor))
print("No single straight line separates XOR, so the perceptron fails;")
print("a hidden layer lets the network bend the boundary.")

# %% STEP 7 - Plots
fig, (ax1, ax2, ax3) = plt.subplots(1, 3, figsize=(16, 4.8))

ConfusionMatrixDisplay.from_predictions(y_test, y_pred, display_labels=["benign", "malignant"],
                                        cmap="Blues", colorbar=False, ax=ax1)
ax1.set_title("Confusion matrix (test set)")

fpr, tpr, thresholds = roc_curve(y_test, y_score)   # one (FPR, TPR) point per threshold
ax2.plot(fpr, tpr, lw=2, label=f"Neural network (AUC = {auc:.3f})")
ax2.plot([0, 1], [0, 1], "--", color="gray", label="random guess (AUC = 0.5)")
ax2.set_xlabel("False positive rate = 1 - specificity")
ax2.set_ylabel("True positive rate = recall")
ax2.set_title("ROC curve (test set)")
ax2.legend(loc="lower right")
ax2.grid(alpha=0.3)

ax3.plot(mlp.loss_curve_, lw=2, color=COLOURS[1])
ax3.set_xlabel("epoch")
ax3.set_ylabel("training loss (log-loss)")
ax3.set_title("Backpropagation lowers the loss each epoch")
ax3.grid(alpha=0.3)

plt.tight_layout()
plt.show()

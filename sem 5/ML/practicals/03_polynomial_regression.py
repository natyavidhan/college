"""
PRACTICAL 3 - POLYNOMIAL REGRESSION
===================================
Aim     : The mpg-vs-horsepower points bend (see practical 2), so fit a
          curve instead of a straight line, and choose the right degree.

Dataset : Auto MPG - UCI repository (same as practical 2), 392 cars.
          File: datasets/auto_mpg.csv

Idea    : mpg = b0 + b1*hp + b2*hp^2 + ... + bd*hp^d
          It is still LINEAR regression (linear in the b's): we only add
          new columns hp^2, hp^3, ... with PolynomialFeatures.
          Degree too low  -> under-fitting (high bias: misses the bend)
          Degree too high -> over-fitting  (high variance: chases noise)
          Cross-validation tells us which degree generalises best.

Run     : python 03_polynomial_regression.py
"""
from pathlib import Path

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split, KFold, cross_val_score, cross_validate
from sklearn.preprocessing import PolynomialFeatures, StandardScaler
from sklearn.linear_model import LinearRegression
from sklearn.pipeline import make_pipeline

# colour-blind-safe colours for the plots (optional): blue, orange, aqua
COLOURS = ["#2a78d6", "#eb6834", "#1baf7a"]
plt.rcParams["axes.prop_cycle"] = plt.cycler(color=COLOURS)

# %% STEP 1 - Load the data
df = pd.read_csv(Path(__file__).parent / "datasets" / "auto_mpg.csv").dropna()
X = df[["horsepower"]]
y = df["mpg"]
print("Dataset :", len(df), "cars | feature: horsepower | target: mpg")

# %% STEP 2 - Split 80% train / 20% test
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
kfold = KFold(n_splits=10, shuffle=True, random_state=42)

# %% STEP 3 - Choose the degree with 10-fold CV on the TRAINING data only
# (the test set stays unseen until the end)
# StandardScaler first: hp^10 would be about 10^23, too big to compute accurately.
print("\ndegree | train MSE | 10-fold CV MSE")
train_mse, cv_mse, curves = {}, {}, {}
for degree in range(1, 11):
    model = make_pipeline(StandardScaler(), PolynomialFeatures(degree), LinearRegression())
    model.fit(X_train, y_train)
    train_mse[degree] = np.mean((y_train - model.predict(X_train)) ** 2)
    cv_mse[degree] = -cross_val_score(model, X_train, y_train, cv=kfold,
                                      scoring="neg_mean_squared_error").mean()
    curves[degree] = model                       # kept for the plot
    print(f"{degree:6d} | {train_mse[degree]:9.2f} | {cv_mse[degree]:14.2f}")

best = min(cv_mse, key=cv_mse.get)
print(f"\nDegree 1 -> 2 cuts the CV error from {cv_mse[1]:.2f} to {cv_mse[2]:.2f}.")
print(f"The lowest CV error is at degree {best} ({cv_mse[best]:.2f}), only "
      f"{(cv_mse[2] - cv_mse[best]) / cv_mse[2]:.1%} better than degree 2.")
print("Training error keeps falling with degree, CV error does not -> extra degrees "
      "fit noise.\nSo we choose the SIMPLEST good model: degree 2.")
degree = 2

# %% STEP 3b - Build and train the final model (degree 2)
# No scaling needed for degree 2, and without it we can read the equation directly.
model = make_pipeline(PolynomialFeatures(degree=degree, include_bias=False), LinearRegression())
model.fit(X_train, y_train)
b0 = model[-1].intercept_
b1, b2 = model[-1].coef_
print(f"\nLearnt curve : mpg = {b0:.3f} + ({b1:.4f}) x hp + ({b2:.6f}) x hp^2")
print("New columns  :", list(model[0].get_feature_names_out()))

# %% STEP 4 - Predict on the test set
y_pred = model.predict(X_test)

# %% STEP 5 - Evaluate on the test set
mse  = np.mean((y_test - y_pred) ** 2)
rmse = np.sqrt(mse)
mae  = np.mean(np.abs(y_test - y_pred))
r2   = 1 - np.sum((y_test - y_pred) ** 2) / np.sum((y_test - y_test.mean()) ** 2)
line_pred = curves[1].predict(X_test)                       # straight line, for comparison
r2_line = 1 - np.sum((y_test - line_pred) ** 2) / np.sum((y_test - y_test.mean()) ** 2)

print(f"\n--- TEST SET RESULTS (degree {degree}) ---")
print(f"Test MSE  = {mse:.3f}")
print(f"Test RMSE = {rmse:.3f} mpg")
print(f"Test MAE  = {mae:.3f} mpg")
print(f"Test R2   = {r2:.4f}   (straight line had {r2_line:.4f})")

# %% STEP 6 - 10-fold cross-validation on the whole dataset
cv = cross_validate(model, X, y, cv=kfold, scoring=["neg_mean_squared_error", "r2"])
cv_mse_all = -cv["test_neg_mean_squared_error"]
print(f"10-fold CV MSE = {cv_mse_all.mean():.3f} +/- {cv_mse_all.std():.3f}")
print(f"10-fold CV R2  = {cv['test_r2'].mean():.4f} +/- {cv['test_r2'].std():.4f}")

# %% STEP 7 - Plots
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(13, 4.8))

ax1.scatter(X_train["horsepower"], y_train, s=12, color="lightgray", label="training cars")
hp = pd.DataFrame({"horsepower": np.linspace(X["horsepower"].min(), X["horsepower"].max(), 300)})
for d, words in [(1, "under-fits"), (2, "good"), (10, "wiggly")]:
    ax1.plot(hp["horsepower"], curves[d].predict(hp), lw=2, label=f"degree {d} ({words})")
ax1.set_xlabel("horsepower")
ax1.set_ylabel("mpg")
ax1.set_title("Polynomial fits of different degree")
ax1.legend()

degrees = list(train_mse)
ax2.plot(degrees, list(train_mse.values()), "o-", lw=2, label="training MSE")
ax2.plot(degrees, list(cv_mse.values()), "s-", lw=2, label="10-fold CV MSE")
ax2.axvline(degree, color="gray", ls="--", label=f"chosen degree = {degree}")
ax2.set_xlabel("polynomial degree")
ax2.set_ylabel("MSE")
ax2.set_xticks(degrees)
ax2.set_title("Training error keeps falling, CV error does not")
ax2.legend()

for ax in (ax1, ax2):
    ax.grid(alpha=0.3)
plt.tight_layout()
plt.show()

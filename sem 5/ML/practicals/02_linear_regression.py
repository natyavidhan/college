"""
PRACTICAL 2 - SIMPLE AND MULTIPLE LINEAR REGRESSION
===================================================
Aim     : Predict a car's fuel efficiency (mpg = miles per gallon)
          (A) from ONE feature  -> simple linear regression
          (B) from SIX features -> multiple linear regression
          (C) extra: get the same line by hand (least-squares formula and
              gradient descent) to show how the model learns it.

Dataset : Auto MPG - UCI repository (also used in the ISLP textbook, Ch. 3).
          398 cars (6 have a missing horsepower, so 392 are used).
          File: datasets/auto_mpg.csv

Idea    : Simple   : mpg = b0 + b1*horsepower
          Multiple : mpg = b0 + b1*x1 + b2*x2 + ... + b6*x6
          The b's are chosen to minimise the squared errors
          (ordinary least squares, OLS).

Run     : python 02_linear_regression.py
"""
from pathlib import Path

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split, KFold, cross_validate
from sklearn.linear_model import LinearRegression

# colour-blind-safe colours for the plots (optional): blue, orange, aqua
COLOURS = ["#2a78d6", "#eb6834", "#1baf7a"]
plt.rcParams["axes.prop_cycle"] = plt.cycler(color=COLOURS)

# %% STEP 1 - Load the data
df = pd.read_csv(Path(__file__).parent / "datasets" / "auto_mpg.csv")
print("Rows in file             :", len(df))
df = df.dropna()            # 6 cars have no horsepower value -> remove them
print("Rows after dropping NaNs :", len(df))
y = df["mpg"]               # target (what we predict)

# 10-fold cross-validation splitter, used for both models below
kfold = KFold(n_splits=10, shuffle=True, random_state=42)

# =====================================================================
# PART A - SIMPLE LINEAR REGRESSION: mpg from horsepower only
# =====================================================================
X1 = df[["horsepower"]]     # double brackets -> a table with one column

# %% STEP 2 - Split 80% train / 20% test
X_train, X_test, y_train, y_test = train_test_split(X1, y, test_size=0.2, random_state=42)

# %% STEP 3 - Build and train the model
simple = LinearRegression()
simple.fit(X_train, y_train)
b0, b1 = simple.intercept_, simple.coef_[0]
print("\n=== (A) SIMPLE LINEAR REGRESSION ===")
print(f"Learnt line : mpg = {b0:.3f} + ({b1:.4f}) x horsepower")
print(f"Meaning     : each extra 1 hp lowers mpg by about {-b1:.3f}")

# %% STEP 4 - Predict on the test set
y_pred = simple.predict(X_test)

# %% STEP 5 - Evaluate on the test set
mse  = np.mean((y_test - y_pred) ** 2)          # mean squared error
rmse = np.sqrt(mse)                             # same unit as mpg
mae  = np.mean(np.abs(y_test - y_pred))         # mean absolute error
r2   = 1 - np.sum((y_test - y_pred) ** 2) / np.sum((y_test - y_test.mean()) ** 2)
print(f"Test MSE  = {mse:.3f}")
print(f"Test RMSE = {rmse:.3f} mpg")
print(f"Test MAE  = {mae:.3f} mpg")
print(f"Test R2   = {r2:.4f}   ({r2:.0%} of the variation in mpg is explained)")

# %% STEP 6 - 10-fold cross-validation
cv = cross_validate(simple, X1, y, cv=kfold, scoring=["neg_mean_squared_error", "r2"])
cv_mse = -cv["test_neg_mean_squared_error"]     # scikit-learn returns MSE as a negative number
print(f"10-fold CV MSE = {cv_mse.mean():.3f} +/- {cv_mse.std():.3f}")
print(f"10-fold CV R2  = {cv['test_r2'].mean():.4f} +/- {cv['test_r2'].std():.4f}")
r2_simple = r2

# =====================================================================
# PART B - MULTIPLE LINEAR REGRESSION: mpg from six features
# =====================================================================
# 'origin' (usa/europe/japan) is a category and 'name' is text,
# so we keep only the six numeric features.
features = ["cylinders", "displacement", "horsepower", "weight", "acceleration", "model_year"]
X6 = df[features]

# %% STEP 2 - Split 80% train / 20% test (same random_state -> same cars in the test set)
X_train6, X_test6, y_train6, y_test6 = train_test_split(X6, y, test_size=0.2, random_state=42)

# %% STEP 3 - Build and train the model
multiple = LinearRegression()
multiple.fit(X_train6, y_train6)
print("\n=== (B) MULTIPLE LINEAR REGRESSION ===")
print(f"Intercept b0 = {multiple.intercept_:.3f}")
print(pd.Series(multiple.coef_, index=features).round(4).to_string())

# %% STEP 4 - Predict on the test set
y_pred6 = multiple.predict(X_test6)

# %% STEP 5 - Evaluate on the test set
mse  = np.mean((y_test6 - y_pred6) ** 2)
rmse = np.sqrt(mse)
mae  = np.mean(np.abs(y_test6 - y_pred6))
r2   = 1 - np.sum((y_test6 - y_pred6) ** 2) / np.sum((y_test6 - y_test6.mean()) ** 2)
print(f"Test MSE  = {mse:.3f}")
print(f"Test RMSE = {rmse:.3f} mpg")
print(f"Test MAE  = {mae:.3f} mpg")
print(f"Test R2   = {r2:.4f}   (simple model had {r2_simple:.4f})")

# %% STEP 6 - 10-fold cross-validation
cv = cross_validate(multiple, X6, y, cv=kfold, scoring=["neg_mean_squared_error", "r2"])
cv_mse = -cv["test_neg_mean_squared_error"]
print(f"10-fold CV MSE = {cv_mse.mean():.3f} +/- {cv_mse.std():.3f}")
print(f"10-fold CV R2  = {cv['test_r2'].mean():.4f} +/- {cv['test_r2'].std():.4f}")

# =====================================================================
# PART C (extra) - the simple line by hand, two ways
# =====================================================================
x = X_train["horsepower"].to_numpy()
t = y_train.to_numpy()

# (i) Least-squares formulas
#     b1 = sum((x - x_mean) * (y - y_mean)) / sum((x - x_mean)^2),   b0 = y_mean - b1 * x_mean
b1_ls = np.sum((x - x.mean()) * (t - t.mean())) / np.sum((x - x.mean()) ** 2)
b0_ls = t.mean() - b1_ls * x.mean()

# (ii) Gradient descent: start with w = b = 0 and keep stepping downhill on the MSE.
#      Scale x first (mean 0, std 1); with raw horsepower (46-230) it would crawl.
xs = (x - x.mean()) / x.std()
w, b, learning_rate, epochs = 0.0, 0.0, 0.1, 100
mse_history = []
for epoch in range(epochs):
    error = (w * xs + b) - t                         # prediction - actual
    mse_history.append(np.mean(error ** 2))
    w -= learning_rate * 2 * np.mean(error * xs)     # dMSE/dw
    b -= learning_rate * 2 * np.mean(error)          # dMSE/db
b1_gd = w / x.std()                                  # undo the scaling
b0_gd = b - b1_gd * x.mean()

print("\n=== (C) THE SAME LINE BY HAND ===")
print(f"scikit-learn     : mpg = {b0:.3f} + ({b1:.4f}) x horsepower")
print(f"Least squares    : mpg = {b0_ls:.3f} + ({b1_ls:.4f}) x horsepower")
print(f"Gradient descent : mpg = {b0_gd:.3f} + ({b1_gd:.4f}) x horsepower   (after {epochs} steps)")

# %% STEP 7 - Plots
fig, (ax1, ax2, ax3) = plt.subplots(1, 3, figsize=(16, 4.8))

ax1.scatter(X_train["horsepower"], y_train, s=14, alpha=0.5, label="training cars")
ax1.scatter(X_test["horsepower"], y_test, s=14, alpha=0.8, label="test cars")
hp = np.linspace(X1["horsepower"].min(), X1["horsepower"].max(), 100)
ax1.plot(hp, b0 + b1 * hp, color="black", lw=2, label=f"mpg = {b0:.1f} + ({b1:.3f}) x hp")
ax1.set_xlabel("horsepower")
ax1.set_ylabel("mpg")
ax1.set_title("(A) Simple linear regression")
ax1.legend()

ax2.scatter(y_test6, y_pred6, s=18, color=COLOURS[0])
ax2.plot([y.min(), y.max()], [y.min(), y.max()], "--", color="gray", label="perfect prediction")
ax2.set_xlabel("actual mpg")
ax2.set_ylabel("predicted mpg")
ax2.set_title(f"(B) Multiple regression on test set, R² = {r2:.3f}")
ax2.legend()

ax3.plot(mse_history, lw=2, color=COLOURS[1])
ax3.set_xlabel("gradient descent step (epoch)")
ax3.set_ylabel("training MSE")
ax3.set_title("(C) Gradient descent: error falls each step")

for ax in (ax1, ax2, ax3):
    ax.grid(alpha=0.3)
plt.tight_layout()
plt.show()

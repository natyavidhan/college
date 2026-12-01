"""
PRACTICAL 4 - LASSO AND RIDGE REGRESSION
========================================
Aim     : Add a penalty on big coefficients to linear regression
          (regularisation) and compare Linear vs Ridge vs Lasso.

Dataset : Auto MPG - UCI repository, 392 cars.
          6 numeric features -> mpg.   File: datasets/auto_mpg.csv

Idea    : Linear : minimise  SSE                          (SSE = sum of squared errors)
          Ridge  : minimise  SSE + alpha * sum(b_j ^ 2)   (L2 penalty)
                   -> shrinks every coefficient towards 0, never exactly 0
          Lasso  : minimise  SSE + alpha * sum(|b_j|)     (L1 penalty)
                   -> can make coefficients exactly 0 = feature selection
          alpha = 0 gives plain linear regression; a bigger alpha gives a
          simpler model (more bias, less variance). alpha is chosen by CV.
          Scale the features first: the penalty compares coefficient sizes,
          and a coefficient's size depends on its feature's unit.

Run     : python 04_lasso_ridge_regression.py
"""
from pathlib import Path

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split, KFold, cross_validate
from sklearn.preprocessing import StandardScaler, PolynomialFeatures
from sklearn.linear_model import LinearRegression, Ridge, Lasso, RidgeCV, LassoCV
from sklearn.pipeline import make_pipeline

# colour-blind-safe colours for the plots (optional), one per feature
COLOURS = ["#2a78d6", "#eb6834", "#1baf7a", "#eda100", "#e87ba4", "#008300"]
plt.rcParams["axes.prop_cycle"] = plt.cycler(color=COLOURS)

# %% STEP 1 - Load the data
df = pd.read_csv(Path(__file__).parent / "datasets" / "auto_mpg.csv").dropna()
features = ["cylinders", "displacement", "horsepower", "weight", "acceleration", "model_year"]
X = df[features]
y = df["mpg"]
print("Dataset :", len(df), "cars,", len(features), "features -> mpg")
# These features measure almost the same thing (engine size), which confuses plain regression:
print("Correlation cylinders vs displacement =", round(X["cylinders"].corr(X["displacement"]), 3))

# %% STEP 2 - Split 80% train / 20% test
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
kfold = KFold(n_splits=10, shuffle=True, random_state=42)

# %% STEP 3 - Choose alpha with 10-fold CV on the training data
# Try 51 values from 0.01 to 1000. RidgeCV / LassoCV fit every alpha and keep the best.
alphas = np.logspace(-2, 3, 51)
ridge_search = make_pipeline(StandardScaler(), RidgeCV(alphas=alphas, cv=10)).fit(X_train, y_train)
lasso_search = make_pipeline(StandardScaler(), LassoCV(alphas=alphas, cv=10)).fit(X_train, y_train)
ridge_alpha = ridge_search[-1].alpha_
lasso_alpha = lasso_search[-1].alpha_
# (scikit-learn scales the two penalties differently, so the two alphas are not comparable)
print(f"\nBest alpha by 10-fold CV: Ridge = {ridge_alpha:.4f} | Lasso = {lasso_alpha:.4f}")

# %% STEP 4 - Build the three models (each one scales the features first)
models = {
    "Linear": make_pipeline(StandardScaler(), LinearRegression()),
    "Ridge":  make_pipeline(StandardScaler(), Ridge(alpha=ridge_alpha)),
    "Lasso":  make_pipeline(StandardScaler(), Lasso(alpha=lasso_alpha)),
}

# %% STEP 5 - Train, predict and evaluate each model (test set + 10-fold CV)
print("\nmodel  | test MSE | test RMSE | test R2 | 10-fold CV MSE  | 10-fold CV R2")
coefficients = {}
for name, model in models.items():
    model.fit(X_train, y_train)
    y_pred = model.predict(X_test)
    mse  = np.mean((y_test - y_pred) ** 2)
    rmse = np.sqrt(mse)
    r2   = 1 - np.sum((y_test - y_pred) ** 2) / np.sum((y_test - y_test.mean()) ** 2)
    cv = cross_validate(model, X, y, cv=kfold, scoring=["neg_mean_squared_error", "r2"])
    cv_mse = -cv["test_neg_mean_squared_error"]
    print(f"{name:<6} | {mse:8.3f} | {rmse:9.3f} | {r2:7.4f} | "
          f"{cv_mse.mean():6.3f} +/- {cv_mse.std():5.3f} | "
          f"{cv['test_r2'].mean():.4f} +/- {cv['test_r2'].std():.4f}")
    coefficients[name] = model[-1].coef_

# %% STEP 6 - Compare the coefficients (features are scaled, so sizes are comparable)
table = pd.DataFrame(coefficients, index=features).round(3) + 0.0   # + 0.0 prints -0.0 as 0.0
print("\nCoefficients (effect of +1 standard deviation of each feature on mpg):")
print(table.to_string())
print("\nWhat to notice:")
print(" - Linear gives displacement a POSITIVE sign (bigger engine -> more mpg?!).")
print("   That is multicollinearity: correlated features fight over the effect.")
print(f" - Ridge shrinks the TOTAL size: sum of b^2 = {np.sum(coefficients['Linear'] ** 2):.1f}"
      f" -> {np.sum(coefficients['Ridge'] ** 2):.1f}.")
print("   It shares the effect among the correlated features and fixes that sign.")
dropped = [f for f, c in zip(features, coefficients["Lasso"]) if c == 0]
print(" - Lasso sets", ", ".join(dropped), "to exactly 0, so it does feature selection.")
print(" - Test accuracy is almost the same for all three: with 6 features and")
print(f"   {len(X_train)} training cars, plain regression was not over-fitting.")

# %% EXTRA - Where regularisation really helps: many features, few rows
# Turn the 6 features into every degree-3 term (x1^2, x1*x2, x1^2*x3, ...).
# That is 83 columns for only 313 training cars, so plain regression over-fits.
print("\n--- EXTRA: 83 polynomial features (degree 3) ---")
print("model  | train R2 | test R2 | non-zero coefficients")
for name, regressor in [("Linear", LinearRegression()),
                        ("Ridge", RidgeCV(alphas=alphas, cv=10)),
                        ("Lasso", LassoCV(alphas=alphas, cv=10, max_iter=10000))]:
    big = make_pipeline(PolynomialFeatures(degree=3, include_bias=False), StandardScaler(), regressor)
    big.fit(X_train, y_train)
    print(f"{name:<6} | {big.score(X_train, y_train):8.4f} | {big.score(X_test, y_test):7.4f} | "
          f"{np.sum(big[-1].coef_ != 0)} of {len(big[-1].coef_)}")
print("Linear: high train R2 but lower test R2 = over-fitting. Ridge/Lasso close that gap.")

# %% STEP 7 - Plots: how the coefficients change as alpha grows
scaled_X_train = StandardScaler().fit_transform(X_train)
ridge_path = [Ridge(alpha=a).fit(scaled_X_train, y_train).coef_ for a in alphas]
lasso_path = [Lasso(alpha=a).fit(scaled_X_train, y_train).coef_ for a in alphas]

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(13, 4.8), sharey=True)
for ax, path, best, title in [(ax1, ridge_path, ridge_alpha, "Ridge (L2): shrinks smoothly, never 0"),
                              (ax2, lasso_path, lasso_alpha, "Lasso (L1): drops features to exactly 0")]:
    ax.plot(alphas, path, lw=2)
    ax.axvline(best, color="gray", ls="--")
    ax.text(best, 0.03, f" chosen alpha = {best:.3g}", color="gray",
            transform=ax.get_xaxis_transform())       # x in data units, y as a fraction of the axis
    ax.axhline(0, color="black", lw=0.8)
    ax.set_xscale("log")
    ax.set_xlabel("alpha (penalty strength, log scale)")
    ax.set_title(title)
    ax.grid(alpha=0.3)
ax1.set_ylabel("coefficient (scaled features)")
ax1.legend(features, loc="lower right")

plt.tight_layout()
plt.show()

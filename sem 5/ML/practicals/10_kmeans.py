"""
PRACTICAL 10 - K-MEANS CLUSTERING
=================================
Aim     : Group iris flowers into clusters WITHOUT using their species
          (unsupervised learning), choose the number of clusters k,
          and check how good the clusters are.

Dataset : Iris - UCI repository (built into scikit-learn).
          150 flowers x 4 features, all in cm: sepal length, sepal width,
          petal length, petal width. There are 3 species (50 each), but the
          species is NOT given to the algorithm; we use it only at the end
          to check the clusters.

Idea    : 1. Put k centroids at random flowers.
          2. Assign every flower to its nearest centroid (Euclidean distance).
          3. Move each centroid to the mean of the flowers assigned to it.
          4. Repeat steps 2-3 until the assignments stop changing.
          This minimises the WCSS (within-cluster sum of squared distances,
          called "inertia" in scikit-learn).
          Choose k with the elbow method (WCSS vs k) and the silhouette score.

Run     : python 10_kmeans.py
"""
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.datasets import load_iris
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import silhouette_score, adjusted_rand_score

# colour-blind-safe colours for the plots (optional): blue, orange, aqua
COLOURS = ["#2a78d6", "#eb6834", "#1baf7a"]
plt.rcParams["axes.prop_cycle"] = plt.cycler(color=COLOURS)

# %% STEP 1 - Load the data
iris = load_iris(as_frame=True)
X = iris.data                                   # 150 rows x 4 columns (cm)
species = iris.target.map(dict(enumerate(iris.target_names)))   # only used for checking
print("Dataset :", X.shape[0], "flowers,", X.shape[1], "features:", list(X.columns))

# %% STEP 2 - Prepare the data
# No train/test split: there is no label to predict, we just look for groups.
# No scaling: all four features are lengths in the same unit (cm).
# (k-means uses distances, so features in different units WOULD need scaling.)

# %% STEP 3 - Choose k: elbow method and silhouette score
print("\n k | WCSS (inertia) | silhouette")
k_values = range(1, 11)
wcss, silhouettes = [], {}
for k in k_values:
    km = KMeans(n_clusters=k, n_init=10, random_state=42).fit(X)
    wcss.append(km.inertia_)
    if k >= 2:                                   # silhouette needs at least 2 clusters
        silhouettes[k] = silhouette_score(X, km.labels_)
    print(f"{k:2d} | {km.inertia_:14.2f} | " + (f"{silhouettes[k]:.4f}" if k >= 2 else "  -"))
print("Elbow: WCSS drops a lot up to k = 3 and only a little after -> k = 3.")
print("Silhouette is highest at k = 2: two of the species overlap, so 2 groups look cleaner.")
print("Elbow + knowing there are 3 species -> we choose k = 3.")

# %% STEP 4 - Build and train the model
model = KMeans(n_clusters=3,       # k
               n_init=10,          # run 10 times from different random centroids, keep the best
               random_state=42)    # same result every run
labels = model.fit_predict(X)      # cluster number (0, 1 or 2) for every flower

# %% STEP 5 - Look at the clusters
print("\n--- CLUSTERS (k = 3) ---")
print("Flowers per cluster:", np.bincount(labels).tolist())
print("Centroids (cm):")
print(pd.DataFrame(model.cluster_centers_, columns=X.columns).round(2).to_string())
print(f"WCSS (inertia)   = {model.inertia_:.2f}")
print(f"Silhouette score = {silhouette_score(X, labels):.4f}   (-1 bad ... +1 well separated)")

# %% STEP 6 - Check the clusters against the real species
table = pd.crosstab(labels, species, rownames=["cluster"], colnames=["species"])
purity = table.max(axis=1).sum() / len(X)
print("\n--- CLUSTERS vs REAL SPECIES (species were NOT used for training) ---")
print(table.to_string())
print(f"Purity = {purity:.4f}  (share of flowers in a cluster dominated by their own species)")
print(f"Adjusted Rand index = {adjusted_rand_score(species, labels):.4f}  (1 = perfect, 0 = random)")
print("Setosa is found perfectly; versicolor and virginica overlap a little.")

# %% EXTRA 1 - Distance metrics: how far apart are two flowers?
a, b = X.iloc[0].to_numpy(), X.iloc[100].to_numpy()     # a setosa and a virginica
print("\n--- DISTANCE BETWEEN FLOWER 0 AND FLOWER 100 ---")
print(f"Euclidean = sqrt(sum (a-b)^2) = {np.sqrt(np.sum((a - b) ** 2)):.3f}   <- used by k-means")
print(f"Manhattan = sum |a-b|         = {np.sum(np.abs(a - b)):.3f}")

# %% EXTRA 2 - Put a new flower into a cluster
new_flower = pd.DataFrame([[5.0, 3.4, 1.5, 0.2]], columns=X.columns)
cluster = model.predict(new_flower)[0]
print("\nNew flower", new_flower.iloc[0].tolist(), "-> cluster", cluster,
      "(its nearest centroid; that cluster is mostly", table.loc[cluster].idxmax() + ")")

# %% EXTRA 3 - Why we did not scale here
scaled = KMeans(n_clusters=3, n_init=10, random_state=42).fit_predict(StandardScaler().fit_transform(X))
print("\nAdjusted Rand index with scaling:", round(adjusted_rand_score(species, scaled), 4),
      "(worse: scaling gives sepal width, the least useful feature,")
print("the same weight as petal length, the most useful one)")

# %% STEP 7 - Plots
fig, (ax1, ax2, ax3) = plt.subplots(1, 3, figsize=(16, 4.8))

ax1.plot(list(k_values), wcss, "o-", lw=2)
ax1.axvline(3, color="gray", ls="--", label="elbow at k = 3")
ax1.set_xlabel("k (number of clusters)")
ax1.set_ylabel("WCSS (inertia)")
ax1.set_title("Elbow method")
ax1.legend()

ax2.plot(list(silhouettes), list(silhouettes.values()), "s-", lw=2, color=COLOURS[1])
ax2.set_xlabel("k (number of clusters)")
ax2.set_ylabel("silhouette score")
ax2.set_title("Silhouette score (higher = better separated)")

for c, marker in zip(range(3), ["o", "s", "^"]):
    ax3.scatter(X["petal length (cm)"][labels == c], X["petal width (cm)"][labels == c],
                marker=marker, s=28, alpha=0.8, label=f"cluster {c}")
ax3.scatter(model.cluster_centers_[:, 2], model.cluster_centers_[:, 3], marker="X", s=220,
            color="black", label="centroids")
ax3.set_xlabel("petal length (cm)")
ax3.set_ylabel("petal width (cm)")
ax3.set_title("Clusters found by k-means (k = 3)")
ax3.legend()

for ax in (ax1, ax2, ax3):
    ax.grid(alpha=0.3)
plt.tight_layout()
plt.show()

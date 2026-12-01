"""
PRACTICAL 11 - HIERARCHICAL (AGGLOMERATIVE) CLUSTERING
======================================================
Aim     : Build a tree of clusters (dendrogram) for the iris flowers,
          cut it into clusters, and compare the linkage methods.

Dataset : Iris - UCI repository (built into scikit-learn), same as
          practical 10. 150 flowers x 4 features (cm). The species is used
          only at the end, to check the clusters.

Idea    : Agglomerative = bottom-up:
            1. start with every flower as its own cluster (150 clusters)
            2. merge the two CLOSEST clusters
            3. repeat until only one cluster is left
          The merge history is drawn as a dendrogram: the height of each
          join is the distance at which the two clusters merged.
          Cut the dendrogram with a horizontal line to get the clusters,
          so k does not have to be fixed in advance.
          "Distance between two clusters" is the linkage:
            single   = closest pair of points          (makes long chains)
            complete = farthest pair of points          (compact clusters)
            average  = average over all pairs of points
            ward     = the merge that adds the least within-cluster variance
          (Divisive clustering is the top-down opposite: keep splitting.)

Run     : python 11_hierarchical_clustering.py
"""
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from scipy.cluster.hierarchy import linkage, fcluster, dendrogram, set_link_color_palette
from sklearn.datasets import load_iris
from sklearn.cluster import AgglomerativeClustering
from sklearn.metrics import silhouette_score, adjusted_rand_score

# colour-blind-safe colours for the plots (optional): blue, orange, aqua
COLOURS = ["#2a78d6", "#eb6834", "#1baf7a"]
plt.rcParams["axes.prop_cycle"] = plt.cycler(color=COLOURS)
set_link_color_palette(COLOURS)                  # colours for the dendrogram branches

# %% STEP 1 - Load the data
iris = load_iris(as_frame=True)
X = iris.data                                   # 150 rows x 4 columns (cm)
species = iris.target.map(dict(enumerate(iris.target_names)))   # only used for checking
print("Dataset :", X.shape[0], "flowers,", X.shape[1], "features:", list(X.columns))

# %% STEP 2 - Prepare the data
# No train/test split (no label to predict) and no scaling (all features in cm).

# %% STEP 3 - Build the whole merge tree (Euclidean distance, ward linkage)
Z = linkage(X, method="ward")
# Each row of Z is one merge: [cluster a, cluster b, merge height, size of new cluster]
heights = Z[:, 2]
print("\nThe last 5 merges happen at heights:", heights[-5:].round(2).tolist())
print(f"Biggest jump: {heights[-2]:.1f} -> {heights[-1]:.1f} (a cut there gives 2 clusters); "
      f"next: {heights[-3]:.1f} -> {heights[-2]:.1f} (3 clusters).")

# %% STEP 4 - Cut the tree with a horizontal line -> clusters
cut_height = 10                                  # between 6.4 and 12.3, so 3 clusters
labels = fcluster(Z, t=cut_height, criterion="distance") - 1   # fcluster counts from 1
print(f"Cutting at height {cut_height} gives {labels.max() + 1} clusters")

# %% STEP 5 - Look at the clusters
print("\n--- CLUSTERS ---")
print("Flowers per cluster:", np.bincount(labels).tolist())
print("Cluster means (cm):")
print(X.groupby(labels).mean().round(2).to_string())
print(f"Silhouette score = {silhouette_score(X, labels):.4f}   (-1 bad ... +1 well separated)")

# %% STEP 6 - Check the clusters against the real species
table = pd.crosstab(labels, species, rownames=["cluster"], colnames=["species"])
purity = table.max(axis=1).sum() / len(X)
print("\n--- CLUSTERS vs REAL SPECIES (species were NOT used for training) ---")
print(table.to_string())
print(f"Purity = {purity:.4f}  (share of flowers in a cluster dominated by their own species)")
print(f"Adjusted Rand index = {adjusted_rand_score(species, labels):.4f}  (1 = perfect, 0 = random)")

# %% EXTRA 1 - Compare the four linkage methods (3 clusters each)
print("\n--- LINKAGE METHODS (3 clusters each) ---")
print("linkage  | flowers per cluster | silhouette | adjusted Rand index")
for method in ["single", "complete", "average", "ward"]:
    m_labels = fcluster(linkage(X, method=method), t=3, criterion="maxclust")
    sizes = sorted(np.bincount(m_labels)[1:].tolist(), reverse=True)
    print(f"{method:<8} | {str(sizes):<19} | {silhouette_score(X, m_labels):10.4f} | "
          f"{adjusted_rand_score(species, m_labels):.4f}")
print("Single linkage chains the two overlapping species together (one huge cluster).")

# %% EXTRA 2 - scikit-learn's AgglomerativeClustering finds the same clusters
sk_labels = AgglomerativeClustering(n_clusters=3, linkage="ward").fit_predict(X)
print("\nscikit-learn AgglomerativeClustering vs SciPy, adjusted Rand index =",
      round(adjusted_rand_score(labels, sk_labels), 4), "(1.0 = identical clusters)")

# %% STEP 7 - Plots
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(15, 5.2), gridspec_kw={"width_ratios": [1.6, 1]})

tree = dendrogram(Z, color_threshold=cut_height, above_threshold_color="gray",
                  no_labels=True, ax=ax1)
ax1.axhline(cut_height, color="black", ls="--", lw=1,
            label=f"cut at height {cut_height} -> 3 clusters")
ax1.set_xlabel("150 flowers")
ax1.set_ylabel("merge distance (ward)")
ax1.set_title("Dendrogram (ward linkage)")
ax1.legend()

# give each cluster the same colour it has in the dendrogram
leaf_colour = dict(zip(tree["leaves"], tree["leaves_color_list"]))
cluster_colour = {labels[i]: leaf_colour[i] for i in range(len(X))}
for c, marker in zip(range(3), ["o", "s", "^"]):
    ax2.scatter(X["petal length (cm)"][labels == c], X["petal width (cm)"][labels == c],
                marker=marker, s=28, alpha=0.8, color=cluster_colour[c], label=f"cluster {c}")
ax2.set_xlabel("petal length (cm)")
ax2.set_ylabel("petal width (cm)")
ax2.set_title("Clusters from cutting the dendrogram")
ax2.legend()
ax2.grid(alpha=0.3)

plt.tight_layout()
plt.show()

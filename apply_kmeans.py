import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler
import numpy as np

# Load the extracted fixation data
input_file = "combined_fixation_data.csv"  # Replace with your extracted data file
data = pd.read_csv(input_file)

# Step 1: Visualize Mean Plot
plt.figure(figsize=(10, 8))
sns.scatterplot(
    x="Fixation point X",
    y="Fixation point Y",
    hue="Condition",
    data=data,
    palette={"center": "#1f77b4", "thirds": "#ff7f0e"},
    alpha=0.7
)
plt.title("Fixation Points: Center vs. Thirds", fontsize=16)
plt.xlabel("Fixation Point X", fontsize=12)
plt.ylabel("Fixation Point Y", fontsize=12)
plt.legend(title="Condition", fontsize=10)
plt.tight_layout()
plt.savefig("fixation_points_plot.png")
plt.show()

# Step 2: Apply K-Means Clustering
# Select only fixation points for clustering
features = data[["Fixation point X", "Fixation point Y"]]

# Normalize the features
scaler = StandardScaler()
normalized_features = scaler.fit_transform(features)

# Determine the number of clusters (e.g., 3)
optimal_k = 3
kmeans = KMeans(n_clusters=optimal_k, random_state=42)
clusters = kmeans.fit_predict(normalized_features)

# Add cluster labels to the data
data["Cluster"] = clusters

# Step 3: Visualize Clusters with K-Means Circles
plt.figure(figsize=(10, 8))
sns.scatterplot(
    x="Fixation point X",
    y="Fixation point Y",
    hue="Cluster",
    data=data,
    palette="viridis",
    alpha=0.7
)

# Draw cluster centers as circles
centers = scaler.inverse_transform(kmeans.cluster_centers_)
for center in centers:
    circle = plt.Circle((center[0], center[1]), radius=50, color="red", fill=False, linestyle="--", linewidth=2)
    plt.gca().add_artist(circle)

plt.title("K-Means Clustering on Fixation Points", fontsize=16)
plt.xlabel("Fixation Point X", fontsize=12)
plt.ylabel("Fixation Point Y", fontsize=12)
plt.legend(title="Cluster", fontsize=10)
plt.tight_layout()
plt.savefig("kmeans_fixation_clusters.png")
plt.show()

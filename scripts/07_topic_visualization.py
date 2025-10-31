import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.decomposition import PCA
from sklearn.cluster import KMeans

# === 1. 读取语料 ===
docs = pd.read_csv("outputs/topic_clusters.csv")
print(f"✅ Loaded {len(docs)} documents with cluster labels")

# === 2. 重新向量化文本，用于降维可视化 ===
vectorizer = TfidfVectorizer(stop_words='english', max_features=2000)
X = vectorizer.fit_transform(docs["text"])

# === 3. PCA 降维到二维空间 ===
pca = PCA(n_components=2, random_state=42)
reduced = pca.fit_transform(X.toarray())

# === 4. 颜色与聚类标签 ===
colors = plt.cm.tab10(np.linspace(0, 1, len(set(docs['cluster']))))

plt.figure(figsize=(10, 8))
for i, color in enumerate(colors):
    cluster_points = reduced[docs['cluster'] == i]
    plt.scatter(cluster_points[:, 0], cluster_points[:, 1], 
                s=25, color=color, label=f"Cluster {i+1}", alpha=0.7)

plt.title("Topic Clusters Visualization (PCA 2D Projection)", fontsize=14)
plt.xlabel("Principal Component 1")
plt.ylabel("Principal Component 2")
plt.legend(title="Clusters", loc="best")
plt.grid(True, linestyle='--', alpha=0.5)

# === 5. 保存输出 ===
plt.tight_layout()
plt.savefig("outputs/topic_map.png", dpi=300)
plt.show()

print("✅ Topic map saved -> outputs/topic_map.png")

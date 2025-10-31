import re
import json
import numpy as np
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.cluster import KMeans

# === 1. 读取并清洗语料 ===
text = open("outputs/final_corpus.txt", "r", encoding="utf-8").read().lower()
text = re.sub(r"[^a-z\s]", " ", text)
docs = [p.strip() for p in text.split("\n") if len(p.strip()) > 50]  # 每篇论文正文

print(f"✅ Loaded {len(docs)} documents for topic analysis")

# === 2. TF-IDF 向量化 ===
vectorizer = TfidfVectorizer(
    stop_words="english",
    max_features=3000,
    max_df=0.8,
    min_df=2
)
X = vectorizer.fit_transform(docs)
print(f"✅ TF-IDF matrix shape: {X.shape}")

# === 3. 聚类 ===
k = 5  # 你可以调整主题数量
kmeans = KMeans(n_clusters=k, random_state=42, n_init=10)
kmeans.fit(X)

labels = kmeans.labels_
terms = np.array(vectorizer.get_feature_names_out())

# === 4. 打印每个主题的 Top 10 关键词 ===
clusters = {}
for i in range(k):
    cluster_terms = terms[np.argsort(kmeans.cluster_centers_[i])[::-1][:10]]
    clusters[f"Cluster {i+1}"] = cluster_terms.tolist()
    print(f"\n🧭 Cluster {i+1}: {' | '.join(cluster_terms)}")

# === 5. 保存结果 ===
pd.DataFrame({
    "doc_id": range(len(docs)),
    "cluster": labels,
    "text": docs
}).to_csv("outputs/topic_clusters.csv", index=False)

with open("outputs/topic_keywords.json", "w", encoding="utf-8") as f:
    json.dump(clusters, f, indent=2)

print("\n✅ Saved topic clusters -> outputs/topic_clusters.csv")
print("✅ Saved top keywords -> outputs/topic_keywords.json")

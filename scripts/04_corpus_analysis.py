import re
from collections import Counter

# 读取语料
text = open("outputs/final_corpus.txt", "r", encoding="utf-8").read().lower()

# 基础清洗
text = re.sub(r"[^a-z\s]", " ", text)
words = [w for w in text.split() if len(w) > 3]

# 统计前50高频词
counter = Counter(words)
top50 = counter.most_common(50)

print("📊 Top 50 frequent terms in corpus:\n")
for w, c in top50:
    print(f"{w:<15} {c}")

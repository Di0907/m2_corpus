import pandas as pd
import re
from collections import Counter

# === 1. 读取语料文件 ===
df = pd.read_csv("outputs/topic_clusters.csv")
print(f"✅ Loaded {len(df)} documents for quality check")

# === 2. 检查重复文本 ===
duplicate_count = df['text'].duplicated().sum()
unique_ratio = 1 - duplicate_count / len(df)

# === 3. 检查空文本 ===
empty_count = df['text'].isna().sum()

# === 4. 检测可能包含个人信息 (email / name pattern) ===
email_pattern = re.compile(r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b")
pii_hits = df['text'].apply(lambda x: bool(email_pattern.search(str(x)))).sum()

# === 5. 综合评分 ===
score = 100
score -= duplicate_count * 0.5
score -= empty_count * 1.0
score -= pii_hits * 2.0
score = max(0, min(100, score))

# === 6. 生成报告 ===
report = f"""
===== QUALITY REPORT =====
Total Documents: {len(df)}
Unique Documents: {len(df) - duplicate_count}
Duplicate Entries: {duplicate_count}
Empty Entries: {empty_count}
PII (Email-like) Entries: {pii_hits}
------------------------------
Corpus Integrity Score: {score:.2f}/100
==============================
"""

print(report)

# === 7. 保存报告文件 ===
with open("outputs/quality_report.txt", "w", encoding="utf-8") as f:
    f.write(report)

print("✅ Report saved -> outputs/quality_report.txt")

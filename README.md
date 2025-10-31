# 🧠 M2 Corpus Project — Module 2 Assignment

**Author:** Di Han ([Di0907](https://github.com/Di0907))  
**Environment:** Python 3.12.2 + Virtual Environment (.venv)  
**Submission Date:** October 31, 2025  

---

## 🌍 Project Overview
This project collects 60 arXiv papers related to large language models (LLMs),  
cleans the text, merges them into a corpus, analyzes term frequencies,  
generates a word cloud, performs topic clustering with TF-IDF and PCA visualization,  
and produces a final corpus quality report.

---

## ⚙️ Scripts and Pipeline (Phases 1–8)
| Phase | Script | Description |
|:------|:--------|:-------------|
| 1 | `01_fetch_arxiv_urls.py` | Fetch 60 arXiv URLs |
| 2 | `02_extract_arxiv_html.py` | Download and clean HTML content |
| 3 | `03_merge_corpus.py` | Merge cleaned text into one corpus |
| 4 | `04_corpus_analysis.py` | Analyze frequent terms |
| 5 | `05_wordcloud.py` | Generate `outputs/wordcloud.png` |
| 6 | `06_topic_clustering.py` | Perform TF-IDF and KMeans clustering |
| 7 | `07_topic_visualization.py` | Visualize topics via PCA (save `topic_map.png`) |
| 8 | `08_quality_report.py` | Evaluate corpus quality (score out of 100) |

---

## 📂 Project Structure
m2_corpus/
├── data/
│ └── arxiv_html/ # Raw HTML files from arXiv
├── outputs/
│ ├── final_corpus.txt # Cleaned merged corpus
│ ├── wordcloud.png # Word frequency visualization
│ ├── topic_clusters.csv # Clustered topics
│ ├── topic_map.png # PCA-based topic map
│ └── quality_report.txt # Corpus quality report
├── scripts/
│ ├── 01_fetch_arxiv_urls.py
│ ├── 02_extract_arxiv_html.py
│ ├── 03_merge_corpus.py
│ ├── 04_corpus_analysis.py
│ ├── 05_wordcloud.py
│ ├── 06_topic_clustering.py
│ ├── 07_topic_visualization.py
│ └── 08_quality_report.py
├── requirements.txt
└── README.md

---

## 📊 Sample Outputs
| Visualization | Description |
|----------------|-------------|
| ![Word Cloud](outputs/wordcloud.png) | Highlights the most frequent terms across the corpus |
| ![Topic Map](outputs/topic_map.png) | PCA 2D projection of clustered topics |

---

## 🧠 Method Summary
- **Data Extraction:** Collected 60 LLM-related papers via arXiv API.  
- **Cleaning & Merging:** Removed HTML tags and merged all text files into a unified corpus.  
- **Analysis:** Computed term frequencies and generated a word cloud visualization.  
- **Topic Modeling:** Applied TF-IDF vectorization and KMeans clustering.  
- **Dimensionality Reduction:** Used PCA to visualize clusters in 2D space.  
- **Quality Evaluation:** Verified corpus integrity (duplicates, PII, completeness).

---

## 🧾 Outputs Summary
- **Corpus:** `outputs/final_corpus.txt`  
- **Word Cloud:** `outputs/wordcloud.png`  
- **Topic Clusters:** `outputs/topic_clusters.csv`  
- **Topic Map:** `outputs/topic_map.png`  
- **Quality Report:** `outputs/quality_report.txt` (Integrity Score: 100/100)

---

## 🧩 Environment Setup
To reproduce this project locally:
```bash
# 1. Create and activate virtual environment
python -m venv .venv
.venv\Scripts\activate     # (Windows)
# 2. Install dependencies
pip install -r requirements.txt
# 3. Run the pipeline step by step
python scripts/01_fetch_arxiv_urls.py
...
python scripts/08_quality_report.py
---

## 🏁 Result
✅ Successfully processed 117 documents  
✅ Generated all visualizations and reports  
✅ Achieved **Corpus Integrity Score: 100.00 / 100**

---

## 🔗 Repository
[https://github.com/Di0907/m2_corpus](https://github.com/Di0907/m2_corpus)

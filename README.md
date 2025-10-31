# 🧠 M2 Corpus Project - Module 2 Assignment  
**Author:** Yuxin Hu ([Di0907](https://github.com/Di0907))  
**Environment:** Python 3.12.2 + Virtual Environment (.venv)  
**Submission Date:** October 31, 2025  

---

## 🌍 Project Overview  

This project is part of the *Inference AI Course (Module 2)*.  
It builds an automated corpus processing pipeline for scientific papers related to **Large Language Models (LLMs)** using data from **arXiv**.  

The pipeline performs the following tasks automatically:
- Fetches URLs of recent arXiv papers  
- Downloads and cleans text content  
- Merges documents into a corpus  
- Conducts word frequency and topic analysis  
- Generates visualizations (word cloud and topic map)  
- Evaluates corpus integrity  

---

## ⚙️ Environment Setup  

### 1️⃣ Create and activate virtual environment  
```bash
python -m venv .venv
.\.venv\Scripts\activate

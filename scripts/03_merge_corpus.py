import json, os

data = json.load(open("outputs/arxiv_clean.json","r",encoding="utf-8"))

with open("outputs/final_corpus.txt","w",encoding="utf-8") as f:
    for d in data:
        f.write(f"### Title: {d['title']}\n")
        f.write(f"### URL: {d['url']}\n")
        f.write(d["abstract"] + "\n\n")

print(f"✅ Merged {len(data)} papers -> outputs/final_corpus.txt")

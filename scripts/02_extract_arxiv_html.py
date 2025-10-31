import json, os, re, time, requests
from tqdm import tqdm
from bs4 import BeautifulSoup

os.makedirs("data/arxiv_html", exist_ok=True)

def clean_text(t):
    return re.sub(r"\s+", " ", (t or "")).strip()

urls = json.load(open("outputs/arxiv_urls.json","r",encoding="utf-8"))
records = []

for i, u in enumerate(tqdm(urls, desc="fetching HTML")):
    url = u["abs"]
    try:
        r = requests.get(url, timeout=30)
        if r.status_code != 200:
            continue
        soup = BeautifulSoup(r.text, "html.parser")
        title = soup.find("h1", class_="title").get_text(strip=True).replace("Title:", "")
        abstract = soup.find("blockquote", class_="abstract").get_text(strip=True).replace("Abstract:", "")
        text = f"{title}\n\n{abstract}"
        with open(f"data/arxiv_html/{i:04d}.txt", "w", encoding="utf-8") as f:
            f.write(text)
        records.append({"id": i, "url": url, "title": title, "abstract": abstract})
        time.sleep(0.5)
    except Exception as e:
        print("Error:", e)
        continue

with open("outputs/arxiv_clean.json", "w", encoding="utf-8") as f:
    json.dump(records, f, ensure_ascii=False, indent=2)

print("✅ Saved -> outputs/arxiv_clean.json; count =", len(records))

import requests, time, json
from urllib.parse import urlencode

def fetch_cscl(max_results=60):
    base = "http://export.arxiv.org/api/query?"
    per = 100
    start = 0
    urls = []
    while start < max_results:
        params = {
            "search_query":"cat:cs.CL",
            "start": start,
            "max_results": min(per, max_results-start),
            "sortBy":"lastUpdatedDate",
            "sortOrder":"descending"
        }
        resp = requests.get(base + urlencode(params), timeout=30)
        feed = resp.text
        for e in feed.split("<entry>")[1:]:
            try:
                uid = e.split("<id>")[1].split("</id>")[0].strip()
                abs_url = uid.replace("http://arxiv.org/abs/","https://arxiv.org/abs/")
                pdf_url = abs_url.replace("/abs/","/pdf/") + ".pdf"
                urls.append({"abs": abs_url, "pdf": pdf_url})
            except:
                pass
        start += per
        time.sleep(1)
    return urls[:max_results]

if __name__ == "__main__":
    urls = fetch_cscl(60)
    with open("outputs/arxiv_urls.json","w",encoding="utf-8") as f:
        json.dump(urls,f,ensure_ascii=False,indent=2)
    print(f"Saved {len(urls)} urls -> outputs/arxiv_urls.json")

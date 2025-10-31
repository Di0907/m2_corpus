import re
from wordcloud import WordCloud
import matplotlib.pyplot as plt

# 读取语料
text = open("outputs/final_corpus.txt", "r", encoding="utf-8").read().lower()
text = re.sub(r"[^a-z\s]", " ", text)

# 生成词云
wc = WordCloud(width=1600, height=800, background_color="white", max_words=200).generate(text)

# 显示与保存
plt.figure(figsize=(14, 7))
plt.imshow(wc, interpolation="bilinear")
plt.axis("off")
plt.tight_layout(pad=0)
plt.savefig("outputs/wordcloud.png", dpi=200)
plt.show()

print("✅ Word cloud saved -> outputs/wordcloud.png")

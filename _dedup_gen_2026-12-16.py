# -*- coding: utf-8 -*-
import re, glob
dates = ["2026-12-01","2026-12-02","2026-12-03","2026-12-04","2026-12-07","2026-12-08","2026-12-09","2026-12-10","2026-12-11","2026-12-14","2026-12-15"]
titles = []
detail = {}
for d in dates:
    f = f"WB_{d}_硬件看板.html"
    try:
        s = open(f, encoding="utf-8").read()
    except Exception as e:
        print("SKIP", f, e); continue
    c = re.findall(r'class="card-title"[^>]*>(.*?)</div>', s, re.S)
    t = re.findall(r'class="td-title"[^>]*><a[^>]*>(.*?)</a>', s, re.S)
    c = [re.sub(r'<[^>]+>','',x).strip() for x in c]
    t = [re.sub(r'<[^>]+>','',x).strip() for x in t]
    detail[d] = (len(c), len(t))
    titles += c + t
seen=[]
for x in titles:
    if x and x not in seen: seen.append(x)
with open("_dedup_14d_2026-12-16.txt","w",encoding="utf-8") as fo:
    fo.write("\n".join(seen))
print("DETAIL", detail)
print("TOTAL raw", len(titles), "unique", len(seen))

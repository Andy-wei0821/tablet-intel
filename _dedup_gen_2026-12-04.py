import re, io, os
base = r"E:/AI相关/预研究/202608/03_输出"
issues = ["2026-11-20","2026-11-23","2026-11-24","2026-11-25","2026-11-27","2026-11-30","2026-12-01","2026-12-02","2026-12-03"]
titles = []
for d in issues:
    p = os.path.join(base, f"WB_{d}_硬件看板.html")
    with io.open(p, encoding="utf-8") as f: html = f.read()
    ms = re.findall(r'class="card-title"[^>]*>(.*?)</div>', html, re.S)
    ms += re.findall(r'class="td-title"[^>]*><a[^>]*>(.*?)</a>', html, re.S)
    for t in ms:
        t = re.sub(r'<[^>]+>', '', t).strip()
        if t and t not in titles: titles.append(t)
out = os.path.join(base, "_dedup_14d_2026-12-04.txt")
with io.open(out, "w", encoding="utf-8") as f:
    for t in titles: f.write(t + "\n")
print(len(titles), "titles from", len(issues), "issues")

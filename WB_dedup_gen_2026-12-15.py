# -*- coding: utf-8 -*-
"""重建14天去重表：扫描 12-01~12-14 看板，提取 card-title + td-title。
正则带 [^>]*> 修复 data-page-node-id 属性导致漏抓的历史 bug。
"""
import re, os
BASE = r"E:/AI相关/预研究/202608/03_输出/"
ISSUES = ["2026-12-01","2026-12-02","2026-12-03","2026-12-04",
          "2026-12-07","2026-12-08","2026-12-09","2026-12-10","2026-12-11","2026-12-14"]
titles = []
per = {}
for dt in ISSUES:
    fn = BASE + "WB_%s_硬件看板.html" % dt
    if not os.path.exists(fn):
        print("MISSING", fn); continue
    html = open(fn, encoding="utf-8").read()
    ct = re.findall(r'class="card-title"[^>]*>(.*?)</div>', html, re.S)
    td = re.findall(r'class="td-title"[^>]*><a[^>]*>(.*?)</a>', html, re.S)
    got = [re.sub(r'<[^>]+>','',x).strip() for x in ct if x.strip()]
    per[dt] = (len(ct), len(td))
    titles += got
with open(BASE + "_dedup_14d_2026-12-15.txt", "w", encoding="utf-8") as f:
    f.write("\n".join(titles))
print("per issue:", per)
print("TOTAL titles:", len(titles))

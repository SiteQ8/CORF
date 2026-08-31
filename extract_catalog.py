import pdfplumber, re, json, os

pdf = pdfplumber.open("corf.pdf")
BASELINES = {
    "CRB":  ("Cyber Resilience Baselines", 219, 295),
    "ORB":  ("Operational Resilience Baselines", 296, 339),
    "TPRM": ("Third-Party Risk Management Baselines", 340, 389),
}
DROP = [
    re.compile(r"^Chapter \d+"), re.compile(r"^Version 1\.0"),
    re.compile(r"CORF - Page \d+ of 389"), re.compile(r"^DOCUMENT CONTROL$"),
    re.compile(r"^TABLE OF CONTENTS$"), re.compile(r"^Date Version Author"),
    re.compile(r"^\d+ Dec 2025 1\.0"), re.compile(r"\.{4,}"), re.compile(r"^\s*\d+\s*$"),
]
# capture number, optional trailing period, and the rest
NUM = re.compile(r"^(\d+(?:\.\d+){0,3})(\.)?\s+(\S.*)$")

def norm(s):
    import re
    return re.sub(r"[\u2010\u2011\u2012\u2013\u2014\u2015\u2212]", "-", s or "")

def clean_lines(txt):
    txt=norm(txt)
    return [s for s in (l.strip() for l in txt.split("\n"))
            if s and not any(p.search(s) for p in DROP)]

def structural(num):
    parts = [int(x) for x in num.split(".")]
    return parts[0] <= 20 and all(x <= 199 for x in parts)

def start_page(s, e):
    for pno in range(s-1, e):
        if re.search(r"\bOverview:", pdf.pages[pno].extract_text() or ""):
            return pno
    return s-1

def parse_baseline(code):
    name, s, e = BASELINES[code]
    sp = start_page(s, e)
    text = "\n".join((pdf.pages[p].extract_text() or "") for p in range(sp, e))
    lines = clean_lines(text)

    items = []
    for i, line in enumerate(lines):
        m = NUM.match(line)
        if not m:
            continue
        num, period, rest = m.group(1), m.group(2), m.group(3)
        if not structural(num):
            continue
        depth = num.count(".") + 1
        if depth == 4 and not period:      # real controls carry a trailing period
            continue
        items.append([num, depth, rest, i])

    def body_of(k):
        st = items[k][3]; en = items[k+1][3] if k+1 < len(items) else len(lines)
        return " ".join([items[k][2]] + lines[st+1:en]).strip()

    domains = {}
    cur_d = cur_s = cur_a = None
    for k, (num, depth, rest, li) in enumerate(items):
        top = num.split(".")[0]
        if depth == 1:
            cur_d, cur_s, cur_a = num, None, None
            domains.setdefault(num, {"section": num, "name": rest, "subdomains": {}})
        elif depth == 2 and cur_d and top == cur_d:
            cur_s, cur_a = num, None
            domains[cur_d]["subdomains"].setdefault(num, {"num": num, "name": rest, "areas": {}})
        elif depth == 3 and cur_d and cur_s and top == cur_d:
            cur_a = num
            domains[cur_d]["subdomains"][cur_s]["areas"].setdefault(num, {"num": num, "name": rest, "controls": []})
        elif depth == 4 and cur_d and cur_s and cur_a and top == cur_d:
            domains[cur_d]["subdomains"][cur_s]["areas"][cur_a]["controls"].append({"id": num, "text": body_of(k)})

    out = []
    idx = 0
    for dn, d in domains.items():
        if sum(len(a["controls"]) for s in d["subdomains"].values() for a in s["areas"].values()) == 0:
            continue
        idx += 1
        subs = []
        for s in d["subdomains"].values():
            areas = [{"num": a["num"], "name": a["name"], "controls": a["controls"]}
                     for a in s["areas"].values() if a["controls"]]
            if areas:
                subs.append({"num": s["num"], "name": s["name"], "areas": areas})
        out.append({"domain": idx, "section": d["section"], "name": d["name"], "subdomains": subs})
    return {"code": code, "name": name, "domains": out}

catalog = {"framework": "CORF",
           "title": "Cyber and Operational Resilience Framework",
           "issuer": "Central Bank of Kuwait", "version": "1.0",
           "issued": "2025-12-03", "baselines": []}
for code in ["CRB", "ORB", "TPRM"]:
    b = parse_baseline(code)
    nd = len(b["domains"]); ns = sum(len(d["subdomains"]) for d in b["domains"])
    na = sum(len(s["areas"]) for d in b["domains"] for s in d["subdomains"])
    nc = sum(len(a["controls"]) for d in b["domains"] for s in d["subdomains"] for a in s["areas"])
    b["counts"] = {"domains": nd, "subdomains": ns, "control_areas": na, "controls": nc}
    catalog["baselines"].append(b)
    print(f"{code}: domains={nd} subdomains={ns} areas={na} controls={nc}")

# dedup + integrity check
allids = [c["id"] for b in catalog["baselines"] for d in b["domains"] for s in d["subdomains"] for a in s["areas"] for c in a["controls"]]
from collections import Counter
dups = [k for k,v in Counter(allids).items() if v>1]
print("duplicate ids:", dups[:10] if dups else "NONE")
total = len(allids)
print(f"TOTAL controls: {total}  (official: 876)")
json.dump(catalog, open("docs/corf-catalog.json","w"), ensure_ascii=False, indent=1)
print("wrote corf-catalog.json", round(os.path.getsize("docs/corf-catalog.json")/1024), "KB")

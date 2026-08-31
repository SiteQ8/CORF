#!/usr/bin/env python3
# Rebuilds docs/workbook.html by injecting the control catalog into the template.
# Run extract_catalog.py first if the catalog has changed.
import json
tpl = open("_workbook_template.html", encoding="utf-8").read()
cat = json.load(open("docs/corf-catalog.json", encoding="utf-8"))
out = tpl.replace("__CATALOG__", json.dumps(cat, ensure_ascii=False, separators=(",", ":")))
assert "__CATALOG__" not in out, "placeholder not replaced"
open("docs/workbook.html", "w", encoding="utf-8").write(out)
print("wrote docs/workbook.html")

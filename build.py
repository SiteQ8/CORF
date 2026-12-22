#!/usr/bin/env python3
"""Writes docs/workbook.html: the template with the list of controls inside it.

Run extract_catalog.py first when the framework's PDF has changed.
"""
import json

page = open("_workbook_template.html", encoding="utf-8").read()
catalog = json.load(open("docs/corf-catalog.json", encoding="utf-8"))

assert page.count("__CATALOG__") == 1, "the template should have one place for the catalog"
page = page.replace("__CATALOG__", json.dumps(catalog, ensure_ascii=False, separators=(",", ":")))

open("docs/workbook.html", "w", encoding="utf-8").write(page)
print("wrote docs/workbook.html,", len(page) // 1024, "KB")

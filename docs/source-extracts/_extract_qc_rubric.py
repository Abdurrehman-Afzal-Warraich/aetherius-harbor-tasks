#!/usr/bin/env python3
from pathlib import Path
import zipfile
from xml.etree import ElementTree as ET

xlsx = Path(__file__).resolve().parents[2] / "Core Quality Control Standards & Rubric.xlsx"
out = Path(__file__).resolve().parent / "core-qc-rubric.md"
NS = {"m": "http://schemas.openxmlformats.org/spreadsheetml/2006/main"}

try:
    import openpyxl

    wb = openpyxl.load_workbook(xlsx, data_only=True)
    lines = [f"# Core Quality Control Standards & Rubric\n", f"Source: `{xlsx.name}`\n"]
    for sheet in wb.sheetnames:
        ws = wb[sheet]
        lines.append(f"\n## Sheet: {sheet}\n")
        for row in ws.iter_rows(values_only=True):
            cells = ["" if c is None else str(c).replace("\n", " ").strip() for c in row]
            if any(cells):
                lines.append("| " + " | ".join(cells) + " |")
    out.write_text("\n".join(lines), encoding="utf-8")
    print("openpyxl", out, wb.sheetnames, out.stat().st_size)
except Exception as e:
    print("openpyxl failed:", e)
    with zipfile.ZipFile(xlsx) as z:
        ss = []
        if "xl/sharedStrings.xml" in z.namelist():
            root = ET.fromstring(z.read("xl/sharedStrings.xml"))
            for si in root.findall("m:si", NS):
                texts = [
                    t.text or ""
                    for t in si.iter("{http://schemas.openxmlformats.org/spreadsheetml/2006/main}t")
                ]
                ss.append("".join(texts))
        lines = ["# Core Quality Control Standards & Rubric\n", f"Source: `{xlsx.name}`\n"]
        for name in sorted(z.namelist()):
            if not (name.startswith("xl/worksheets/sheet") and name.endswith(".xml")):
                continue
            lines.append(f"\n## {name}\n")
            root = ET.fromstring(z.read(name))
            for row in root.findall("m:sheetData/m:row", NS):
                vals = []
                for c in row.findall("m:c", NS):
                    t = c.get("t")
                    v = c.find("m:v", NS)
                    if v is None or v.text is None:
                        vals.append("")
                    elif t == "s":
                        vals.append(ss[int(v.text)].replace("\n", " "))
                    else:
                        vals.append(v.text)
                if any(vals):
                    lines.append("| " + " | ".join(vals) + " |")
        out.write_text("\n".join(lines), encoding="utf-8")
        print("fallback", out, out.stat().st_size)

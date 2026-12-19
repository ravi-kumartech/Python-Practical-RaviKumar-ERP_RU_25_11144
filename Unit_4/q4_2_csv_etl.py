# Name: Ravi Kumar
# Roll Number: ERP_RU_25_11144
# Unit: 4 - File Handling & Introduction to NumPy
# Question: 4.2 - Structured Data ETL Pipeline (CSV -> JSON & XML & HTML)

import csv
import json
import os
import xml.etree.ElementTree as ET
from html import escape

BASE = os.path.dirname(os.path.abspath(__file__))
CSV_FILE = os.path.join(BASE, "students.csv")
JSON_FILE = os.path.join(BASE, "students_clean.json")
XML_FILE = os.path.join(BASE, "students_clean.xml")
HTML_FILE = os.path.join(BASE, "students_report.html")
THRESHOLD = 60

SAMPLE = [
    (1, "Aarav Mehta", "CSE", 88, "Active"),
    (2, "Diya Sharma", "CSE", 92, "Active"),
    (3, "Kabir Singh", "ECE", 54, "Active"),
    (4, "Meera Nair", "ECE", 71, "Active"),
    (5, "Rohan Das", "ME", 45, "Inactive"),
    (6, "Sneha Iyer", "ME", 67, "Active"),
    (7, "Vikram Rao", "CSE", 59, "Active"),
    (8, "Isha Verma", "CE", 83, "Active"),
    (9, "Arjun Patel", "CE", 62, "Inactive"),
    (10, "Tanvi Joshi", "ECE", 77, "Active"),
    (11, "Yash Gupta", "ME", 38, "Active"),
    (12, "Nisha Reddy", "CSE", 95, "Active"),
]


def create_csv():
    with open(CSV_FILE, "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["ID", "Name", "Branch", "Score", "Status"])
        w.writerows(SAMPLE)


def read_csv():
    with open(CSV_FILE, newline="") as f:
        rows = list(csv.DictReader(f))
    for r in rows:
        r["ID"] = int(r["ID"])
        r["Score"] = float(r["Score"])
    return rows


def summarize(rows):
    scores = [r["Score"] for r in rows]
    summary = {"count": len(rows), "mean": round(sum(scores) / len(scores), 2),
               "min": min(scores), "max": max(scores), "per_branch": {}}
    groups = {}
    for r in rows:
        groups.setdefault(r["Branch"], []).append(r["Score"])
    for branch, vals in sorted(groups.items()):
        summary["per_branch"][branch] = {"count": len(vals), "mean": round(sum(vals) / len(vals), 2)}
    return summary


def export_json(rows, summary):
    with open(JSON_FILE, "w") as f:
        json.dump({"threshold": THRESHOLD, "summary": summary, "records": rows}, f, indent=4)


def export_xml(rows, summary):
    root = ET.Element("students", threshold=str(THRESHOLD))
    for r in rows:
        s = ET.SubElement(root, "student", id=str(r["ID"]))
        ET.SubElement(s, "name").text = r["Name"]
        ET.SubElement(s, "branch").text = r["Branch"]
        ET.SubElement(s, "score").text = str(r["Score"])
        ET.SubElement(s, "status").text = r["Status"]
    summ = ET.SubElement(root, "summary", count=str(summary["count"]))
    ET.SubElement(summ, "mean").text = str(summary["mean"])
    ET.SubElement(summ, "min").text = str(summary["min"])
    ET.SubElement(summ, "max").text = str(summary["max"])
    tree = ET.ElementTree(root)
    ET.indent(tree, space="    ")
    tree.write(XML_FILE, encoding="utf-8", xml_declaration=True)


def export_html(rows, summary):
    head = "".join(f"<th>{h}</th>" for h in ("ID", "Name", "Branch", "Score", "Status"))
    body = "".join(
        f"<tr><td>{r['ID']}</td><td>{escape(r['Name'])}</td><td>{r['Branch']}</td>"
        f"<td>{r['Score']:.0f}</td><td>{r['Status']}</td></tr>\n" for r in rows)
    branch_rows = "".join(
        f"<tr><td>{b}</td><td>{v['count']}</td><td>{v['mean']}</td></tr>"
        for b, v in summary["per_branch"].items())
    html = f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><title>Student Report</title>
<style>
 body {{ font-family: Arial, sans-serif; margin: 30px; background: #f4f6f8; }}
 h1 {{ color: #1f3a5f; }}
 table {{ border-collapse: collapse; width: 70%; margin-bottom: 25px; background: #fff; }}
 th {{ background: #1f3a5f; color: #fff; padding: 10px; text-align: left; }}
 td {{ padding: 8px 10px; border-bottom: 1px solid #ddd; }}
 tr:nth-child(even) {{ background: #eef2f7; }}
</style></head><body>
<h1>Students scoring {THRESHOLD}+ (cleaned data)</h1>
<table><tr>{head}</tr>
{body}</table>
<h2>Summary (all records)</h2>
<p>Count: {summary['count']} | Mean: {summary['mean']} | Min: {summary['min']} | Max: {summary['max']}</p>
<table><tr><th>Branch</th><th>Count</th><th>Mean score</th></tr>{branch_rows}</table>
</body></html>"""
    with open(HTML_FILE, "w", encoding="utf-8") as f:
        f.write(html)


def main():
    create_csv()
    all_rows = read_csv()
    summary = summarize(all_rows)
    print("Summary statistics (all records):")
    print(f"  Count={summary['count']}  Mean={summary['mean']}  Min={summary['min']}  Max={summary['max']}")
    for branch, v in summary["per_branch"].items():
        print(f"  {branch:<4} count={v['count']}  mean={v['mean']}")

    cleaned = [r for r in all_rows if r["Score"] >= THRESHOLD and r["Status"] == "Active"]
    print(f"\nRecords with Score >= {THRESHOLD} and Status Active: {len(cleaned)}")
    for r in cleaned:
        print(f"  {r['ID']:>2} {r['Name']:<14}{r['Branch']:<5}{r['Score']:.0f}")

    export_json(cleaned, summary)
    export_xml(cleaned, summary)
    export_html(cleaned, summary)
    print("\nExported: students_clean.json, students_clean.xml, students_report.html")


if __name__ == "__main__":
    main()

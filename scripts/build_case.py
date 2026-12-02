"""Build docs/data/case.json and results/summary.json from the report transcription.

Usage: python scripts/build_case.py [--check]
--check fails if the committed files differ from a fresh build.
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "scripts" / "transcription.txt"
UPDATE = ROOT / "scripts" / "update_2026.json"
CASE_OUT = ROOT / "docs" / "data" / "case.json"
SUMMARY_OUT = ROOT / "results" / "summary.json"

ID_LISTS = {"lines", "artefacts", "people"}  # split on ";"
PROSE_LISTS = {"points"}  # split on ";;"


def parse(text):
    """Return {section: [row dicts]} from the transcription format."""
    sections, name, header = {}, None, None
    for n, raw in enumerate(text.splitlines(), 1):
        line = raw.rstrip()
        if not line or line.startswith("#"):
            continue
        if line.startswith("[") and line.endswith("]"):
            name, header = line[1:-1], None
            sections[name] = []
            continue
        cells = [c.strip() for c in line.split("|")]  # no field contains a pipe
        if header is None:
            header = cells
            continue
        if len(cells) != len(header):
            raise ValueError(f"line {n}: {len(cells)} fields, expected {len(header)} in [{name}]")
        row = {}
        for key, val in zip(header, cells):
            if key in ID_LISTS:
                row[key] = [v.strip() for v in val.split(";") if v.strip()]
            elif key in PROSE_LISTS:
                row[key] = [v.strip() for v in val.split(";;") if v.strip()]
            else:
                row[key] = val
        sections[name].append(row)
    return sections


def iso(stamp):
    """Report times are GMT (UTC in Feb and Mar 2023): add seconds and an offset."""
    if not stamp:
        return None
    return (stamp if stamp.count(":") == 2 else stamp + ":00") + "+00:00"


def build():
    s = parse(SRC.read_text(encoding="utf-8"))
    kv = lambda sec: {r["key"]: r["value"] for r in s[sec]}
    quotes = {q["event"]: q for q in s["quotes"]}
    events = []
    for e in s["events"]:
        ev = {
            "id": e["id"], "start": iso(e["start"]), "end": iso(e["end"]),
            "title": e["title"], "lines": e["lines"], "artefacts": e["artefacts"],
            "people": e["people"], "source": e["source"], "note": e["note"] or None,
        }
        if e["id"] in quotes:
            q = quotes[e["id"]]
            ev["quote"] = {"from": q["from"], "to": q["to"], "text": q["text"]}
        events.append(ev)
    events.sort(key=lambda e: e["start"])  # stable: keeps transcription order on ties

    exhibit = kv("exhibit")
    case = {
        "fictional": True,
        "case": kv("case"),
        "questions": [r["question"] for r in s["questions"]],
        "lines": s["lines"],
        "exhibit": exhibit,
        "software": s["software"],
        "artefacts": s["artefacts"],
        "people": s["people"],
        "nodes": s["nodes"],
        "edges": s["edges"],
        "events": events,
        "emailSummary": s["email_summary"],
        "bm": s["bm"],
        "acpo": [r["principle"] for r in s["acpo"]],
        "method": s["method"],
        "glossary": s["glossary"],
        "opinion": s["opinion"],
        "uncertain": s["uncertain"],
        "update2026": json.loads(UPDATE.read_text(encoding="utf-8")),
    }

    suspects = [p for p in s["people"] if p["kind"] == "additional"]
    enquiry = [l for l in s["lines"] if l["id"] != "case"]
    summary = {
        "project": "windows-disk-forensics-autopsy",
        "headline": (
            f"An interactive case file for the fictional Rex vs Djanko training case: one "
            f"{exhibit['size'].split(' (')[0]} Windows 8.1 image, {len(s['artefacts'])} artefact groups, "
            f"{len(events)} dated events across {len(enquiry)} lines of enquiry and {len(suspects)} further "
            f"suspects named."
        ),
        "metrics": [
            {"label": "Forensic images examined", "value": "1"},
            {"label": "Artefact groups", "value": str(len(s["artefacts"]))},
            {"label": "Timeline events", "value": str(len(events))},
            {"label": "Lines of enquiry", "value": str(len(enquiry))},
            {"label": "Further suspects named", "value": str(len(suspects))},
            {"label": "Scheduled drops", "value": str(sum(e["id"].startswith("E-drop-") for e in events))},
            {"label": "Files in image (Autopsy)", "value": f"{int(exhibit['files']):,}"},
            {"label": "Glossary terms", "value": str(len(s["glossary"]))},
        ],
        "charts": [],
    }
    return case, summary


def dump(obj):
    return json.dumps(obj, ensure_ascii=False, indent=1) + "\n"


def main():
    case, summary = build()
    outputs = {CASE_OUT: dump(case), SUMMARY_OUT: dump(summary)}
    if "--check" in sys.argv:
        stale = [str(p.relative_to(ROOT)) for p, t in outputs.items()
                 if not p.exists() or p.read_text(encoding="utf-8") != t]
        if stale:
            sys.exit("out of date, run python scripts/build_case.py: " + ", ".join(stale))
        print("case.json and summary.json are up to date")
        return
    for p, t in outputs.items():
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(t, encoding="utf-8")
    print(f"wrote {CASE_OUT.relative_to(ROOT)} ({len(case['events'])} events) and {SUMMARY_OUT.relative_to(ROOT)}")


if __name__ == "__main__":
    main()

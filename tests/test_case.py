import json
import re
import subprocess
import sys
from datetime import datetime
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
CASE = json.loads((ROOT / "docs" / "data" / "case.json").read_text(encoding="utf-8"))
SUMMARY = json.loads((ROOT / "results" / "summary.json").read_text(encoding="utf-8"))

ARTEFACTS = {a["id"] for a in CASE["artefacts"]}
PEOPLE = {p["id"] for p in CASE["people"]}
NODES = {n["id"] for n in CASE["nodes"]}
LINES = {l["id"] for l in CASE["lines"]}
EVENTS = CASE["events"]
HEX = {"md5": 32, "sha1": 40, "sha256": 64}


def test_committed_data_matches_transcription():
    r = subprocess.run([sys.executable, str(ROOT / "scripts" / "build_case.py"), "--check"],
                       capture_output=True, text=True)
    assert r.returncode == 0, r.stdout + r.stderr


def test_timestamps_parse_and_have_offset():
    for e in EVENTS:
        for key in ("start", "end"):
            if e[key] is not None:
                t = datetime.fromisoformat(e[key])
                assert t.utcoffset() is not None, e["id"]
        if e["end"]:
            assert e["end"] > e["start"], e["id"]


def test_chronology_is_sorted():
    starts = [datetime.fromisoformat(e["start"]) for e in EVENTS]
    assert starts == sorted(starts)


def test_event_ids_unique():
    ids = [e["id"] for e in EVENTS]
    assert len(ids) == len(set(ids))


@pytest.mark.parametrize("e", EVENTS, ids=lambda e: e["id"])
def test_event_references_exist(e):
    assert set(e["artefacts"]) <= ARTEFACTS
    assert set(e["people"]) <= PEOPLE
    assert e["lines"] and set(e["lines"]) <= LINES
    if "quote" in e:
        assert {e["quote"]["from"], e["quote"]["to"]} <= PEOPLE


def test_artefact_references_exist():
    for a in CASE["artefacts"]:
        assert set(a["people"]) <= PEOPLE, a["id"]
        assert set(a["lines"]) <= LINES, a["id"]


def test_relationship_edges_point_at_known_people_or_devices():
    known = PEOPLE | NODES
    for edge in CASE["edges"]:
        assert edge["from"] in known and edge["to"] in known, edge


def test_every_artefact_is_used_by_an_event_or_is_a_listed_exception():
    used = {a for e in EVENTS for a in e["artefacts"]}
    # The report gives no date for these findings, so they sit on the board only.
    undated = {"A1.2", "A1.8", "A1.9", "A1.10", "A1.13"}
    assert ARTEFACTS - used == undated


def test_hashes_are_valid_hex():
    found = 0
    texts = [f"{k}={v}" for k, v in CASE["exhibit"].items()] + [a["shows"] for a in CASE["artefacts"]]
    for kind, n in HEX.items():
        v = CASE["exhibit"].get(kind, "")
        if v.startswith("Not recorded"):
            continue
        assert re.fullmatch(rf"[0-9a-f]{{{n}}}", v), kind
        found += 1
    for t in texts:
        for h in re.findall(r"\b[0-9a-f]{20,}\b", t):
            assert len(h) in HEX.values(), h
            found += 1
    assert found >= 4  # exhibit MD5 and SHA1, Dropbox.exe MD5 and SHA-256


def test_suspect_count_matches_table_8():
    assert len([p for p in CASE["people"] if p["kind"] == "additional"]) == 5


def test_summary_numbers_follow_from_case():
    m = {x["label"]: x["value"] for x in SUMMARY["metrics"]}
    assert m["Timeline events"] == str(len(EVENTS))
    assert m["Artefact groups"] == str(len(ARTEFACTS))
    assert SUMMARY["project"] == "windows-disk-forensics-autopsy" and SUMMARY["charts"] == []


def test_update_items_are_sourced():
    up = CASE["update2026"]
    assert up["items"]
    for item in up["items"]:
        assert item["sources"] and item["changed"] and item["differently"]
        for s in item["sources"]:
            assert s["url"].startswith("https://") and s["accessed"] == up["checked"]


"""Data checks to run after each weekly update: pytest projects/competitor-ads"""
import csv
from datetime import date
from pathlib import Path

ROOT = Path(__file__).parents[1]
SITE = ROOT / "site"
COMPETITORS = {"ΔΕΗ", "Enerwave", "ΗΡΩΝ"}
PLATFORMS = {"Meta", "Google", "TikTok"}


def rows(name):
    with open(SITE / "data" / f"{name}.csv", encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def test_every_week_has_all_nine_counts():
    seen = [(r["week"], r["competitor"], r["platform"]) for r in rows("counts")]
    weeks = {s[0] for s in seen}
    assert sorted(seen) == sorted((w, c, p) for w in weeks for c in COMPETITORS for p in PLATFORMS)
    assert all(date.fromisoformat(w).weekday() == 0 for w in weeks), "weeks start on Monday"


def test_labels_match_numbers():
    for r in rows("counts") + rows("formats"):
        assert int(r["ads"]) >= 0 and int(r["label"].lstrip("~")) == int(r["ads"]), r


def test_creatives_are_complete():
    data = rows("creatives")
    keys = [(r["week"], r["ad_id"]) for r in data]
    assert len(keys) == len(set(keys)), "duplicate ad in a week"
    for r in data:
        assert r["competitor"] in COMPETITORS and r["platform"] in PLATFORMS, r
        assert r["url"].startswith("https://"), r
        date.fromisoformat(r["started"])
        assert (SITE / r["image"]).is_file(), r["image"]
        assert not r["post_image"] or (SITE / r["post_image"]).is_file(), r["post_image"]


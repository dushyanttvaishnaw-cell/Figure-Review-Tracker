from datetime import date
from pathlib import Path

import pandas as pd

from figreview.checks import check_claims
from figreview.tracker import run

ROOT = Path(__file__).resolve().parents[1]


def test_demo_catches_every_planted_mistake(tmp_path):
    rows = {r["id"]: r for r in run(ROOT / "manifest.yaml", date(2026, 11, 30), tmp_path)}
    found = {k: {f["check"] for f in r["findings"]} for k, r in rows.items()}
    assert "value_mismatch" in found["fig1_scores_with_ci"]
    assert {"missing_row", "units"} <= found["fig2_frontier_over_time"]
    assert {"claim", "caption_number"} <= found["fig3_compute_vs_score"]
    assert found["fig4_best_by_org_year"] == set()
    assert found["fig5_reasoning_effort"] == set()
    assert rows["fig4_best_by_org_year"]["status"] == "approved"


def test_clean_exports_all_pass(tmp_path):
    """The figures exactly as eval-figure-kit exported them have no problems."""
    import shutil, yaml
    m = yaml.safe_load((ROOT / "manifest.yaml").read_text())
    for e in m["figures"]:
        e["submitted"] = str(ROOT / "exported" / Path(e["submitted"]).name)
        e["source"] = str(ROOT / e["source"])
    (tmp_path / "m.yaml").write_text(yaml.safe_dump(m))
    rows = run(tmp_path / "m.yaml", date(2026, 11, 30), tmp_path / "out")
    assert all(r["status"] == "approved" for r in rows), [(r["id"], r["findings"]) for r in rows]


def test_increasing_claim():
    df = pd.DataFrame({"org": ["A", "A", "B", "B"], "year": [1, 2, 1, 2], "v": [1, 2, 3, 2]})
    claim = {"type": "increasing", "column": "v", "group_by": "org", "order_by": "year", "text": "all rose"}
    assert [f.check for f in check_claims([claim], df)] == ["claim"]


def test_outputs_written(tmp_path):
    run(ROOT / "manifest.yaml", date(2026, 11, 30), tmp_path)
    assert (tmp_path / "tracker.html").exists()
    assert (tmp_path / "tracker.csv").exists()
    assert (tmp_path / "followups.md").read_text().count("- Figure") == 3
    assert len(list((tmp_path / "feedback").glob("*.md"))) == 5

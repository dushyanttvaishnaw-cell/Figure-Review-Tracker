"""Create the demo "submitted figures" from the clean figure exports.

exported/ holds the figures exactly as eval-figure-kit exported them from Epoch AI
data (plotted values + title, labels, caption). This script copies them into
submissions/ and plants realistic mistakes in three of them, so the review has
something to catch. Each planted mistake is listed in PLANTED.

    python scripts/make_submissions.py
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SRC, OUT = ROOT / "exported", ROOT / "submissions"

PLANTED = {
    "fig1_scores_with_ci": "GPT-5 (high) GPQA Diamond score typed as 82.6; the source says 86.2 (digits swapped).",
    "fig2_frontier_over_time": "One Anthropic point (Sep 29, 2025) left out; y-axis label has no unit.",
    "fig3_compute_vs_score": "Caption adds a claim the data does not support: every 2026 model above 90%.",
    "fig4_best_by_org_year": "None. Should be approved.",
    "fig5_reasoning_effort": "None. Should be approved.",
}


def main():
    OUT.mkdir(exist_ok=True)
    for f in sorted(SRC.glob("*.json")):
        rec = json.loads(f.read_text(encoding="utf-8"))
        fid = rec["id"]
        if fid == "fig1_scores_with_ci":
            for p in rec["plotted"]:
                if p["model"] == "GPT-5 (high)" and p["benchmark"] == "GPQA Diamond":
                    p["score_pct"] = 82.6
        if fid == "fig2_frontier_over_time":
            rec["plotted"] = [p for p in rec["plotted"]
                              if not (p["organization"] == "Anthropic" and abs(p["release_year"] - 2025.742) < 1e-6)]
            rec["y_label"] = "Best score to date"
        if fid == "fig3_compute_vs_score":
            rec["caption"] += " Every 2026 model scored above 90%."
        (OUT / f.name).write_text(json.dumps(rec, indent=2), encoding="utf-8")
    print("Wrote", len(list(OUT.glob('*.json'))), "submissions. Planted mistakes:")
    for k, v in PLANTED.items():
        print(f"  {k}: {v}")


if __name__ == "__main__":
    main()

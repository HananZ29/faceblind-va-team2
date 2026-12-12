"""tracks.jsonl -> ownership.jsonl + events.jsonl.

python -m behavior.run TRACKS --out-dir OUT_DIR [--zones configs/zones/<camera_id>.yaml]
                       [--actions-model best.pt]
                       [--rgb-scores rgb_scores.jsonl [--fusion-run W32-s0]]

Ownership: the rules baseline (behavior/ownership/rules.py, configs/ownership/rules.yaml).
Events: the config-driven engine (behavior/events/engine.py; person_height_m from
configs/behavior_skeleton.yaml). Without --zones, the zone indicators produce no events. With
--actions-model (needs the `behavior` extra), the keypoint action model scores every person from
the keypoints in tracks.jsonl and its probabilities are added to each event's evidence. With
--rgb-scores (P2's RGB model's per-person scores, JSONL; behavior/actions/fusion.py), those are
late-fused with the keypoint scores at the weight frozen on val for --fusion-run in
configs/actions/p1_final.yaml (refused while no weight is frozen).
"""

from __future__ import annotations

import argparse
from pathlib import Path

import yaml

from behavior.events.engine import run_events
from behavior.events.zones import load_zones
from behavior.ownership.rules import compute_ownership
from contracts.validate import iter_records

CONFIGS = Path(__file__).resolve().parents[1] / "configs"


def run(
    tracks_path: Path,
    out_dir: Path,
    zones_path: Path | None = None,
    actions_model: Path | None = None,
    rgb_scores: Path | None = None,
    fusion_run: str | None = None,
) -> tuple[int, int]:
    cfg = yaml.safe_load((CONFIGS / "behavior_skeleton.yaml").read_text())
    indicators_cfg = yaml.safe_load((CONFIGS / "indicators.yaml").read_text())
    indicators = indicators_cfg["indicators"]
    ownership_cfg = yaml.safe_load((CONFIGS / "ownership" / "rules.yaml").read_text())
    frames = list(iter_records("tracks", tracks_path))  # validates every line on the way in

    actions = None
    if actions_model is not None:
        from behavior.actions.predict import ActionModel, score_tracks  # torch only when asked

        actions = score_tracks(frames, ActionModel.load(actions_model))
    if rgb_scores is not None:
        actions = fused_actions(actions, rgb_scores, fusion_run)

    ownership = compute_ownership(frames, ownership_cfg, indicators)
    zones = load_zones(zones_path)
    events = run_events(frames, ownership, indicators_cfg, cfg, zones, actions)

    out_dir.mkdir(parents=True, exist_ok=True)
    for name, records in (("ownership", ownership), ("events", events)):
        with open(out_dir / f"{name}.jsonl", "w", encoding="utf-8") as f:
            f.writelines(r.model_dump_json() + "\n" for r in records)
    print(f"{len(ownership)} ownership frames, {len(events)} events -> {out_dir}")
    return len(ownership), len(events)


def fused_actions(keypoint: dict | None, rgb_path: Path, run: str | None) -> dict:
    """Keypoint scores late-fused with P2's RGB scores at the weight frozen on val."""
    from behavior.actions import fusion

    if keypoint is None:
        raise ValueError("--rgb-scores needs --actions-model (late fusion of the two models)")
    final = yaml.safe_load((CONFIGS / "actions" / "p1_final.yaml").read_text())
    run = run or final["selected"]["runs"][0]
    w = fusion.pipeline_weight(final, run)
    tol = 0.5 * yaml.safe_load((CONFIGS / "actions" / "stgcn_pose.yaml").read_text())[
        "inference"]["stride_s"]  # fmt: skip
    return fusion.fuse_action_scores(keypoint, fusion.read_action_scores(rgb_path), w, tol)


def main(argv: list[str] | None = None) -> None:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawTextHelpFormatter)
    p.add_argument("tracks", type=Path)
    p.add_argument("--out-dir", type=Path, required=True)
    p.add_argument("--zones", type=Path, default=None, help="configs/zones/<camera_id>.yaml")
    p.add_argument("--actions-model", type=Path, default=None, help="keypoint model best.pt")
    p.add_argument("--rgb-scores", type=Path, default=None,
                   help="P2 per-person RGB scores (JSONL) to fuse")  # fmt: skip
    p.add_argument("--fusion-run", default=None,
                   help="frozen weight of this run (default: first)")  # fmt: skip
    a = p.parse_args(argv)
    run(a.tracks, a.out_dir, a.zones, a.actions_model, a.rgb_scores, a.fusion_run)


if __name__ == "__main__":
    main()

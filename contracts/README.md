# contracts/ — the framework's input and output formats

```
any perception system ──► tracks.jsonl ──► behavior/ ──► ownership.jsonl, events.jsonl
(detector, pose, head blur, tracker)          (actions, ownership, event engine)
```

The framework never imports a perception system. It reads one file, `tracks.jsonl`, and anything
that writes that file correctly can be plugged in: a full detector + pose + tracker pipeline, MEVA
ground-truth tracks, or the synthetic scenes in `behavior/ownership/synthetic.py`.

| File | Direction | Model in `schemas.py` | One record per |
|---|---|---|---|
| `tracks.jsonl` | **input**, written by the perception provider | `TracksFrame` → `Track` | sampled frame |
| `ownership.jsonl` | output of `behavior/` | `OwnershipFrame` → `ObjectOwnership` | sampled frame |
| `events.jsonl` | output of `behavior/` | `Event` | event |

`fixtures/*.sample.jsonl` are small hand-written examples of each file. Tests run on them and CI
validates them on every PR.

## Input: `tracks.jsonl`

JSON Lines, one record per sampled frame, in time order:

```json
{"video_id": "cam1_take01", "frame": 3, "t": 0.3,
 "tracks": [
   {"track_id": 7, "cls": "person", "bbox": [90, 40, 170, 320], "score": 0.91,
    "kpts": [[100, 50, 0.9], "... 17 entries ..."], "head_bbox": [110, 40, 150, 85],
    "floor_xy": [2.1, 4.0]},
   {"track_id": 3, "cls": "backpack", "bbox": [150, 200, 200, 280], "score": 0.84}]}
```

| Field | Required | Meaning |
|---|---|---|
| `video_id` | yes | one ID per video; track IDs are scoped to it |
| `frame`, `t` | yes | frame index in the original video, and seconds from its start |
| `track_id` | yes | integer ≥ 0, stable for one object while it is tracked |
| `cls` | yes | `person`, or an object class (`backpack`, `handbag`, `suitcase`, …) |
| `bbox` | yes | `[x1, y1, x2, y2]` in pixels of the original video, `x1 < x2`, `y1 < y2` |
| `score` | yes | detection confidence in [0, 1] |
| `kpts` | persons, for the action model | 17 × `[x, y, conf]`, COCO-17 order, original-video pixels |
| `head_bbox` | no | the region the provider blurred (persons only) |
| `floor_xy` | no | foot point on the floor in metres. Not used yet: distances are estimated from person box height (`person_height_m` in the configs) |

Unknown fields are rejected, so a provider that drifts from the format fails loudly.

**Settings a provider should match** (`configs/input_contract.yaml`): frames sampled at
`sample_fps` (10), keypoints from RTMPose-m (body7, 256 × 192 input), joints below 0.3 treated as
missing. The action model is trained on poses extracted with exactly these settings
(`behavior/actions/pose_extract.py`), so a different rate or keypoint model is a domain shift and
should be measured, not assumed away.

**Privacy requirements on the provider:** heads are blurred before any frame is stored or passed on;
no face features, embeddings or appearance attributes in the file; track IDs never linked across
videos.

### Plugging in a perception system

1. Write `tracks.jsonl` in the format above (one line per sampled frame, any subset of classes).
2. Check it: `uv run python -m contracts.validate tracks path/to/tracks.jsonl`.
3. Run the framework: `uv run python -m behavior.run path/to/tracks.jsonl --out-dir outputs/<video>`
   (add `--zones configs/zones/<camera>.yaml` for zone events, `--actions-model best.pt` for actions).

Validate any file the same way:

```bash
uv run python -m contracts.validate tracks contracts/fixtures/tracks.sample.jsonl
make validate-fixtures      # all three fixtures
```

## Status: draft v0.1

The fields follow the design agreed in the original course repository, where this format was the
interface between the perception pipeline and our work. It is versioned by `SCHEMA_VERSION`.

## Changing a contract

Changes break every producer or consumer of a file, so:

1. Open an issue with the **Contract change** template first. Say who is affected and how.
2. The PR touches `schemas.py`, the fixtures and the tests together, and bumps `SCHEMA_VERSION`.
3. Everyone who reads or writes the changed file agrees before it merges.
4. Add a record to `docs/decisions/` if the change is more than a typo.

Prefer **adding an optional field** over renaming or removing one: optional fields don't break readers.

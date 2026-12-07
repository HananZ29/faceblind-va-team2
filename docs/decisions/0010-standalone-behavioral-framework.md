# 0010 — Standalone behavioral analytics repository; perception is an external input provider

- **Status:** Proposed — needs @mms161 and @Tia-Charaf
- **Date:** 2026-12-07
- **Deciders:** @HananZ29 (proposer), @mms161, @Tia-Charaf
- **Affects:** whole repository

## Context
Our CMPS 364 project is the behavioral part of the Airbus face-blind video analytics work: actions,
ownership and events from face-blind tracks. It was developed in a joint course repository next to
the perception pipeline (detection, pose, head blur, tracking) built by another team. The course
submission needs a repository that holds our work alone.

## Decision
This repository is a standalone behavioral analytics framework. The perception pipeline is treated
as an external input provider: the framework reads only `tracks.jsonl`, whose format and expected
settings are documented in `contracts/README.md` and `configs/input_contract.yaml`.

- Kept: our code (`behavior/`, `evaluation/`, `data/scripts/`, `notebooks/team2/`), the shared
  contracts (schemas, validator, fixtures) and the MEVA preparation and pose extraction pipeline,
  which our training needs.
- Kept for provenance: the commit history of every kept file, with its original authors, the
  golden clip lists, and the decision records 0003, 0004, 0005 and 0009.
- Removed from the history: the perception and serving code, its configs, tests, notebooks and
  documents.
- The RTMPose settings our pose extraction needs moved from the perception config into
  `configs/input_contract.yaml`, with the same values.
- Work still on members' branches in the original repository moves here with
  `docs/branch-transfer.md`; each member pushes their own.

## Consequences
- The framework runs and is tested without any perception code (synthetic scenes, fixtures, MEVA
  ground-truth tracks).
- End-to-end results on real video need a provider's `tracks.jsonl`, which must match
  `configs/input_contract.yaml`; a different frame rate or pose model is a domain shift to measure.

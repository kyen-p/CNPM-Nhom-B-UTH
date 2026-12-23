#!/usr/bin/env python3
"""Group-based train/val/test splitter for Gate G1 JSONL datasets (anti data-leakage)."""

import argparse
import json
import random
import sys
from collections import defaultdict
from pathlib import Path


def split_by_group(
    input_path: Path,
    output_dir: Path,
    manifest_path: Path,
    task_id: str,
    seed: int | None = None,
) -> int:
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    if task_id not in manifest["tasks"]:
        print(f"[ERROR] Unknown task_id: {task_id}")
        return 1

    ratios = manifest["tasks"][task_id]["split_ratio"]
    used_seed = seed if seed is not None else manifest.get("fixed_seed", 42)

    groups: dict[str, list[dict]] = defaultdict(list)
    with input_path.open("r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            record = json.loads(line)
            gid = str(record["group_id"])
            groups[gid].append(record)

    group_ids = sorted(groups.keys())
    rng = random.Random(used_seed)
    rng.shuffle(group_ids)

    n = len(group_ids)
    if n < 3:
        train_gids = group_ids[: max(1, n - 2)]
        val_gids = group_ids[len(train_gids) : len(train_gids) + 1]
        test_gids = group_ids[len(train_gids) + 1 :]
    else:
        n_train = max(1, int(round(n * ratios["train"])))
        n_val = max(1, int(round(n * ratios["val"])))
        if n_train + n_val >= n:
            n_train = max(1, n - 2)
            n_val = 1
        train_gids = group_ids[:n_train]
        val_gids = group_ids[n_train : n_train + n_val]
        test_gids = group_ids[n_train + n_val :]

    splits = {"train": train_gids, "val": val_gids, "test": test_gids}
    output_dir.mkdir(parents=True, exist_ok=True)

    for split_name, gids in splits.items():
        out_file = output_dir / f"{split_name}.jsonl"
        count = 0
        with out_file.open("w", encoding="utf-8", newline="\n") as out:
            for gid in gids:
                for rec in groups[gid]:
                    out.write(json.dumps(rec, ensure_ascii=False) + "\n")
                    count += 1
        print(f"[INFO] Wrote {count} records ({len(gids)} groups) -> {out_file}")

    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="Split JSONL dataset by group_id.")
    parser.add_argument("--manifest", default="ai/data/dataset_manifest.json")
    parser.add_argument("--task", required=True, choices=["KNW-AI-01", "KNW-AI-02"])
    parser.add_argument("--input", required=True, help="Path to input JSONL file")
    parser.add_argument("--output-dir", required=True, help="Directory for train/val/test JSONL")
    parser.add_argument("--seed", type=int, default=None, help="Override fixed_seed from manifest")
    args = parser.parse_args()
    return split_by_group(
        Path(args.input),
        Path(args.output_dir),
        Path(args.manifest),
        args.task,
        args.seed,
    )


if __name__ == "__main__":
    sys.exit(main())

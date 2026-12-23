#!/usr/bin/env python3
"""Validate Gate G1 JSONL datasets against dataset_manifest.json (UTF-8 NFC, schema, PII)."""

import argparse
import json
import re
import sys
import unicodedata
from pathlib import Path

EMAIL_RE = re.compile(r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}")
PHONE_RE = re.compile(r"(?<!\d)(?:\+84|0)(?:\d[\s.-]?){8,10}(?!\d)")


def check_nfc(text: str) -> bool:
    return text == unicodedata.normalize("NFC", text)


def validate_file(data_path: Path, manifest_path: Path, task_id: str) -> int:
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    if task_id not in manifest["tasks"]:
        print(f"[ERROR] Unknown task_id: {task_id}")
        return 1

    required_fields = set(manifest["tasks"][task_id]["required_fields"])
    errors = 0
    total = 0

    raw_bytes = data_path.read_bytes()
    if raw_bytes.startswith(b"\xef\xbb\xbf"):
        print(f"[ERROR] {data_path}: file contains UTF-8 BOM.")
        errors += 1

    with data_path.open("r", encoding="utf-8") as f:
        for line_no, line in enumerate(f, start=1):
            line = line.strip()
            if not line:
                continue
            total += 1
            if not check_nfc(line):
                print(f"[ERROR] {data_path}:{line_no}: line is not UTF-8 NFC normalized.")
                errors += 1

            try:
                record = json.loads(line)
            except json.JSONDecodeError as exc:
                print(f"[ERROR] {data_path}:{line_no}: invalid JSON ({exc}).")
                errors += 1
                continue

            missing = required_fields - set(record.keys())
            if missing:
                print(f"[ERROR] {data_path}:{line_no}: missing fields {sorted(missing)}.")
                errors += 1

            if task_id == "KNW-AI-02":
                text_to_scan = record.get("source_text_redacted", "")
                for cit in record.get("citations", []):
                    text_to_scan += " " + cit.get("quote", "")
                if EMAIL_RE.search(text_to_scan) or PHONE_RE.search(text_to_scan):
                    print(f"[ERROR] {data_path}:{line_no}: potential unredacted PII detected.")
                    errors += 1

    print(f"[INFO] Checked {total} records in {data_path} for {task_id} -> {errors} error(s).")
    return 0 if errors == 0 else 1


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate G1 JSONL dataset files.")
    parser.add_argument("--manifest", default="ai/data/dataset_manifest.json")
    parser.add_argument("--task", required=True, choices=["KNW-AI-01", "KNW-AI-02"])
    parser.add_argument("--input", required=True, help="Path to JSONL file")
    args = parser.parse_args()
    return validate_file(Path(args.input), Path(args.manifest), args.task)


if __name__ == "__main__":
    sys.exit(main())

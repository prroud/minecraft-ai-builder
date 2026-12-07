"""Convert the canonical pilot set to chat-message JSONL for SFT tooling."""

from __future__ import annotations

import json
import sys
from pathlib import Path
from typing import Any

from .pilot_data_check import DATA_DIR, main as check_pilot_data


ROOT = Path(__file__).resolve().parent.parent
DEFAULT_OUTPUT = ROOT / "build" / "qwen35-blueprint-v2-pilot-chat.jsonl"


def main() -> int:
    import argparse

    parser = argparse.ArgumentParser(description="Export checked pilot examples as conversational messages JSONL.")
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT)
    args = parser.parse_args()

    if check_pilot_data() != 0:
        return 1

    try:
        manifest: dict[str, Any] = json.loads((DATA_DIR / "manifest.json").read_text(encoding="utf-8"))
        system_prompt = (DATA_DIR / manifest["system_prompt"]).read_text(encoding="utf-8").strip()
        template = manifest["training_input_template"]
        cases = [
            json.loads(line)
            for line in (DATA_DIR / manifest["train_file"]).read_text(encoding="utf-8").splitlines()
            if line.strip()
        ]
    except (OSError, json.JSONDecodeError, KeyError) as exc:
        print(f"Could not prepare chat dataset: {exc}", file=sys.stderr)
        return 2

    args.output.parent.mkdir(parents=True, exist_ok=True)
    with args.output.open("w", encoding="utf-8", newline="\n") as output:
        for case in cases:
            user_content = template.format(
                prompt=case["prompt"],
                options=json.dumps(case["options"], ensure_ascii=False, sort_keys=True),
            )
            messages = [
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_content},
                {"role": "assistant", "content": json.dumps(case["target_response"], ensure_ascii=False, separators=(",", ":"))},
            ]
            output.write(json.dumps({"id": case["id"], "family": case["family"], "messages": messages}, ensure_ascii=False) + "\n")

    print(f"Wrote {len(cases)} conversational SFT examples to {args.output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

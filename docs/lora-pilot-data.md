# LoRA Pilot Data and Fresh Holdout

The pilot data is separate from the prompt benchmark and its old holdout. It contains original project-authored requests and schema-v2 targets; no downloaded schematics, third-party prompts, or model-generated labels were used.

## Artifacts

- `datasets/qwen35-blueprint-v2-pilot/train.jsonl` — 27 SFT examples: 17 `generate` and 10 `clarify` responses.
- `datasets/qwen35-blueprint-v2-pilot/system-prompt-v2.txt` — shared training prompt. It defines natural-language dimensions as width × height × depth → x/y/z and says to ask when axes are unclear.
- `benchmarks/prompts/holdout-lora-v1.json` — 12 fresh evaluation cases, 6 generation and 6 clarification cases. It uses new case IDs, prompt families, and exact prompt texts. Do not copy these cases into training or tune from their outputs.
- `datasets/qwen35-blueprint-v2-pilot/manifest.json` — counts, versions, provenance, and formatting policy.

## Check and export

From the repository root:

```powershell
python -m mc_builder.pilot_data_check
python -m mc_builder.export_pilot_chat
```

The checker verifies every generated target through the current semantic validator, checks clarification tags, confirms width/height/depth are explicit for generation examples, and checks for exact prompt, ID, and family leakage against the old benchmark and fresh holdout. The export writes a standard conversational JSONL file to `build/qwen35-blueprint-v2-pilot-chat.jsonl`; it injects the shared system prompt and formats each input exactly as specified in the manifest.

## Before the LoRA comparison

Use the same schema-v2 system prompt for an untrained base-model run and for the fine-tuned model on `holdout-lora-v1.json`. Keep the old 18-case holdout retired. This pilot is intentionally small: it can show whether the model learns the response envelope and supported mapping, but it cannot establish broad product quality.

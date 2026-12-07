# Base Planner Evaluation

Run the prompt-to-blueprint benchmark against a local Ollama model from the repository root:

```powershell
python -m mc_builder.evaluate_planner --model qwen3.5:9b-q4_K_M --model-digest 56671c2ab938 --split all
```

The model digest above is the short ID reported by the user's `ollama ls` at initial baseline setup. If `ollama ls` reports a different ID after a pull/update, pass that ID instead. The Ollama server must be running at `http://localhost:11434`; override it with `--base-url` if needed.

The runner uses the same fixed Polish system prompt for every case, JSON mode, `think=false`, temperature 0, seed 42, context 8192, and an 800-token output cap. It does not repair outputs or alter prompts between cases. JSON mode constrains syntax only; the runner separately checks the response envelope and validates generated plans with the schema-v2 semantic validator. Soft style targets are listed for human review and are not scored automatically.

The one-pass development and holdout outputs are written under `build/baseline-qwen35-9b-q4-k-m/`. Each JSONL row retains the case ID, expected labels, raw model output, full Ollama API response, validation details, and timing/token metadata. The summary files report JSON validity, correct generate/clarify decisions, valid blueprints, hard-constraint matches, clarification-reason coverage, and overall hard-case passes.

## Initial baseline result

Measured 2026-12-07 with Ollama `0.40.21`, model tag `qwen3.5:9b-q4_K_M`, and digest `56671c2ab938`:

| Split | Decision correct | Valid generation blueprints | Exact hard matches | Clarification reason coverage | Hard cases passed |
| --- | ---: | ---: | ---: | ---: | ---: |
| Development (10) | 8/10 | 3/5 | 1/5 | 2/5 | 3/10 |
| Holdout (8) | 6/8 | 2/4 | 0/4 | 2/4 | 2/8 |
| **Combined (18)** | **14/18** | **5/9** | **1/9** | **4/9** | **5/18** |

JSON syntax was valid in all 18 responses. The run took about 156 seconds and generated 1,850 output tokens. Several outputs added unsupported blueprint keys such as `doors`, `windows`, `porch`, or `features`, so the strict v2 validator rejected them.

**Interpretation caveat:** several prompts give dimension triples such as `9 × 5 × 7` without naming width, height, and depth, while the expected target assumes `x × y × z`. Qwen sometimes interpreted the triple as width, depth, height. Keep these scores as the result for this exact benchmark and system prompt, but do not attribute every dimension mismatch to model capability alone. This holdout has now been used once; if the prompt convention or system prompt is changed, retire this holdout and prepare a fresh one for the next final comparison.

Treat the holdout output as final evaluation. Do not edit the system prompt based on holdout failures; if you do, retire that split and prepare a fresh one before comparing another planner.

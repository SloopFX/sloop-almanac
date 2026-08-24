# Sloop Almanac

Open-source data repository for AI model formats, benchmarks, and tooling.

## Status: Phase 1a Bootstrap (Day 0 Complete)

**Last updated**: 2025-10-06

| Category | Entries | Status |
|----------|---------|--------|
| **licenses** | 5 | ✅ Bootstrap complete |
| **formats** | 11 | ✅ Expanded (ONNX, TFLite, CoreML, TorchScript, TF SavedModel, GGML, Pickle, HDF5) |
| **benchmarks** | 0 | 🚧 Planned Phase 1c |

**Next**: Expand to 12 licenses (Week 1)

## Quick Start

```bash
# View data
cat licenses/licenses-roster.csv
cat formats/formats-roster.csv

# Validate (requires: pip install jsonschema)
python scripts/validate.py all

# Query with DuckDB (see examples/duckdb-examples.md)
duckdb -c "SELECT * FROM 'licenses/licenses-roster.csv'"
```

## License

- **Data** (CSV files): [CC-BY-SA-4.0](https://creativecommons.org/licenses/by-sa/4.0/) - Attribution + ShareAlike required
- **Code** (scripts, schemas): [Apache-2.0](https://www.apache.org/licenses/LICENSE-2.0) - Includes patent grant

See [LICENSE](LICENSE) for details.

[Full strategy & planning →](https://chatgpt.com/c/68e3e54f-4144-832d-ae59-98f6deb42032)

# contents

**Suggested first test**: formats (small, stable, legal=5) → tokenizers (medium, technical) → benchmarks (automated, high-value)

**Legal risk** (1=high, 5=safe): Factual data & public APIs = 5, vendor ToS restrictions = 2-3, proprietary app data = 1
**Dataset size** (1=tiny, 5=large): Estimated number of entries at maturity

**Note on routers/pricing**: Public pricing pages (OpenRouter, LiteLLM docs) are likely legal=4 (factual, public display). Skip for bootstrap, revisit Phase 3.

| **name**                         | **SEO** | **HT** | **∩** | **auto** | **Δ**     | **legal** | **size** | **phase** | **description**       | **examples**              |
| -------------------------------- | ------- | ------ | ----- | -------- | --------- | --------- | -------- | --------- | --------------------- | ------------------------- |
| **agents**                       | 2       | 3      | 2.5   | 3        | weekly    | 4         | 2        | **later** | harnesses             | AutoGPT                   |
| **apps**                         | 2       | 1      | 1.5   | 3        | weekly    | 2         | 2        | **later** | chat UIs              | ChatGPT, Claude           |
| **benchmarks & evals**           | 5       | 3      | 4     | 5        | daily     | 5         | 1        | **1**     | benchmark definitions | MMLU, HumanEval, GSM8K    |
| **cards & chips**                | 4       | 3      | 3.5   | 3        | monthly   | 5         | 3        | **later** | GPU/NPU specs         | A100, H100                |
| **challenges**                   | 3       | 2      | 2.5   | 5        | monthly   | 5         | 2        | **later** | AI tasks              | ARC                       |
| **CLIs**                         | 2       | 2      | 2     | 3        | monthly   | 4         | 2        | **later** | terminal UIs          | aider, llm                |
| **data centers**                 | 1       | 3      | 2     | 2        | yearly    | 4         | 2        | **later** | facilities            | Equinix                   |
| **datasets**                     | 3       | 4      | 3.5   | 5        | weekly    | 5         | 4        | **2**     | training corpora      | Common Crawl, arXiv       |
| **dictionaries**                 | 2       | 5      | 3.5   | 3        | monthly   | 5         | 3        | **3**     | token mappings        | vocab files               |
| **families**                     | 3       | 4      | 3.5   | 3        | monthly   | 5         | 2        | **2**     | architectures         | LLMs, SSMs                |
| **fine-tuners**                  | 2       | 4      | 3     | 3        | monthly   | 4         | 2        | **3**     | PEFT tools            | Unsloth, Axolotl          |
| **formats**                      | 4       | 5      | 4.5   | 4        | weekly    | 5         | 1        | **1**     | serialization, quant  | GGUF, SafeTensors         |
| **hosts**                        | 4       | 4      | 4     | 4        | daily     | 3         | 3        | **3**     | who serves what       | Fireworks, Together       |
| **IDEs**                         | 2       | 2      | 2     | 2        | quarterly | 3         | 2        | **later** | editor integrations   | Cursor, Continue          |
| **jailbreaks**                   | 1       | 1      | 1     | 4        | weekly    | 3         | 2        | **later** | adversarial prompts   | DAN, red-team             |
| **leaderboards**                 | 3       | 2      | 2.5   | 5        | daily     | 4         | 3        | **2**     | rankings, trends      | Chatbot Arena             |
| **models**                       | 5       | 5      | 5     | 4        | daily     | 5         | 5        | **1**     | model cards, specs    | Qwen, Mistral, GLM        |
| **papers, presos, talks, books** | 3       | 1      | 2     | 4        | weekly    | 5         | 4        | **later** | research              | Attention Is All You Need |
| **providers**                    | 5       | 4      | 4.5   | 3        | weekly    | 4         | 2        | **2**     | labs, policies        | OpenAI, Anthropic         |
| **routers**                      | 4       | 4      | 4     | 5        | hourly    | 4         | 2        | **later** | routing, fallbacks    | OpenRouter, LiteLLM       |
| **software**                     | 3       | 3      | 3     | 3        | weekly    | 5         | 3        | **later** | frameworks            | PyTorch, CUDA, TF         |
| **tokenizers**                   | 3       | 5      | 4     | 2        | monthly   | 5         | 2        | **3**     | vocab, algorithms     | BPE, tiktoken             |
| **tooling**                      | 3       | 3      | 3     | 4        | monthly   | 4         | 3        | **later** | protocols             | A2A, MCP                  |
| **wiki**                         | 2       | 1      | 1.5   | 2        | monthly   | 5         | 3        | **later** | glossary              | synthetic data, slop      |

# tbd / where to put?

- **performance** (model × benchmark results) - size=5, the actual scores/leaderboards
- RAG
- LoRA
- prompting & prompt techniques - ICL, k-shot, ?
- key files / specs - agents.md, llms.txt, .well-known, robots.txt, CloudFlare things?
- dspy, hypertokens, pydantic, other structured outputs, guardrails

[data ideas](https://chatgpt.com/c/68e3e54f-4144-832d-ae59-98f6deb42032)

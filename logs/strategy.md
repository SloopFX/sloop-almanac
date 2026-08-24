# Sloop Almanac: Implementation Strategy

## 1. DuckDB + Markdown Architecture

### Can DuckDB read Markdown?
**No** - DuckDB reads CSV/JSON/Parquet natively. Two approaches:

#### Option A: Dual Format (Recommended)
```
models/
├── qwen-2.5-70b.md          # Human-readable, SEO-optimized
└── qwen-2.5-70b.json        # Machine-readable, DuckDB-friendly
```

**Workflow**:
```python
# Write once, export both
model_data = {
    "id": "qwen-2.5-70b",
    "context_window": 131072,
    "license": "Apache-2.0",
    "modalities": ["text"]
}

# Generate JSON for DuckDB
write_json("models/qwen-2.5-70b.json", model_data)

# Generate MD for humans/SEO
write_markdown("models/qwen-2.5-70b.md", template(model_data))
```

**DuckDB query**:
```sql
SELECT * FROM read_json('models/*.json')
WHERE license = 'Apache-2.0'
  AND context_window > 100000;
```

#### Option B: CSV with Frontmatter MD
```markdown
---
id: qwen-2.5-70b
context_window: 131072
license: Apache-2.0
---

# Qwen 2.5 70B

[Human-readable narrative for SEO...]
```

**Pros**: Single file
**Cons**: Need parser to extract YAML frontmatter → CSV

#### **Recommendation: Option A**
- **JSON** = source of truth (DuckDB, APIs)
- **MD** = programmatically generated from JSON (SEO, humans)
- **CI/CD**: On commit, regenerate MD from JSON

---

## 2. Programmatic SEO Pages

### Template Examples

#### `/models/{model_id}/`
```jinja2
# {{ model.name }} - Model Card

**Context Window**: {{ model.context_window:,}} tokens
**License**: {{ model.license }}
**Modalities**: {{ model.modalities|join(", ") }}

## Benchmarks
{{ render_benchmarks(model.id) }}

## Available On
{{ render_hosts(model.id) }}

---
*Data from [Sloop Almanac](https://sloop.so/almanac) (CC0 1.0)*
```

#### `/compare/{model_a}-vs-{model_b}/`
```python
# Auto-generate comparison pages
for combo in itertools.combinations(top_models, 2):
    generate_comparison_page(combo[0], combo[1])
```

**SEO juice**: "GPT-4 vs Claude 3.5 Sonnet", "Qwen vs Mistral"

#### `/benchmarks/{task}/leaderboard/`
```sql
-- Top 10 models by task
SELECT model_id, score, date
FROM benchmarks
WHERE task = 'mmlu'
ORDER BY score DESC
LIMIT 10;
```

**Output**: `/benchmarks/mmlu/leaderboard/` (auto-updates daily)

---

## 3. CLA (Contributor License Agreement)

### Option 1: DCO (Developer Certificate of Origin) - Lightweight
**How it works**: Contributors sign commits with `-s` flag

```bash
git commit -s -m "Add Qwen 2.5 72B model card"
```

**Adds to commit**:
```
Signed-off-by: Jane Doe <jane@example.com>
```

**Legal text** (`.github/DCO.txt`):
```
By signing off commits, you agree to:

1. License contributions under CC0 1.0 (data) / Apache-2.0 (code)
2. Confirm you have rights to contribute this content
3. Grant Sloop perpetual rights to relicense if needed

See: https://developercertificate.org/
```

**Enforcement** (GitHub Actions):
```yaml
name: DCO Check
on: [pull_request]
jobs:
  dco:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3
      - uses: dco-check@v1
        with:
          require-signoff: true
```

**Pros**: Lightweight, used by Linux kernel, no central CLA service
**Cons**: Less enforceable than formal CLA

---

### Option 2: CLA Assistant (Free for OSS)
**Service**: https://github.com/cla-assistant/cla-assistant

**Setup**:
1. Create `CLA.md`:
```markdown
# Sloop Almanac Contributor Agreement

By contributing to this repository, you agree:

1. **Data Contributions** (JSON, CSV, MD content):
   - Licensed under CC0 1.0 (public domain)
   - You waive all copyright and related rights

2. **Code Contributions** (Python, SQL, scripts):
   - Licensed under Apache-2.0
   - You grant patent rights per Apache-2.0

3. **Relicensing Rights**:
   - You grant Sloop Inc. the right to relicense your contributions
     under future compatible licenses if needed

4. **Ownership**:
   - You confirm you have rights to contribute this content
   - No third-party IP is included without permission

Effective: {{ today }}
```

2. Install GitHub App: https://cla-assistant.io/
3. Configure to require signature on first PR

**Enforcement**: Bot comments on PRs until CLA signed

**Pros**: Automated, legally stronger, audit trail
**Cons**: Requires GitHub App, third-party service

---

### Option 3: Individual CLA (Heavy)
Like Apache Foundation: separate legal document per contributor

**Skip this** - overkill for data repo

---

### **Recommendation: DCO (Option 1) → upgrade to CLA Assistant if traction**

**Minimal `CONTRIBUTING.md`**:
```markdown
## How to Contribute

1. **Sign your commits**:
   ```bash
   git commit -s -m "Your message"
   ```
   This certifies you agree to our [DCO](DCO.txt).

2. **Data license**: All data contributions are CC0 1.0
3. **Code license**: All code contributions are Apache-2.0

See [DCO](DCO.txt) for legal details.
```

---

## 4. Kaggle Contest Ideas

### Contest 1: **Benchmark Prediction Challenge**
**Problem**: Given K benchmarks (e.g., MMLU, HumanEval, GSM8K), predict performance on N unseen benchmarks

**Dataset** (from almanac):
```csv
model_id,mmlu,humaneval,gsm8k,hellaswag,arc_challenge
gpt-4,86.4,67.0,92.0,95.3,96.3
claude-3.5,88.7,?,?,?,?
```

**Task**: Fill in `?` for new models or new benchmarks

**Metric**: Mean Absolute Error (MAE) on held-out test set

**Prize**: $5k, winner's model added to almanac scoring system

---

### Contest 2: **Model Capability Taxonomy**
**Problem**: Cluster models by true capabilities (not just size/family)

**Dataset**: Model metadata + benchmark scores + user ratings

**Task**: Unsupervised clustering that predicts:
- Which models are substitutable
- Which model to recommend for task X
- Capability "fingerprints"

**Evaluation**: Human judges rate cluster quality

---

### Contest 3: **Chat UI Pricing Optimizer**
**Problem**: Given user's usage pattern, recommend cheapest provider mix

**Dataset** (synthetic):
```json
{
  "user_profile": {
    "monthly_messages": 10000,
    "avg_input_tokens": 500,
    "avg_output_tokens": 200,
    "tasks": ["code", "writing", "analysis"]
  }
}
```

**Providers** (from almanac):
- ChatGPT Plus: $20/mo unlimited
- Claude Pro: $20/mo unlimited
- API pay-as-you-go: varies

**Task**: Recommend optimal plan (may be hybrid: API for code, subscription for writing)

**Metric**: Cost savings vs. naive baseline

---

### Contest 4: **Token-Efficient Prompting**
**Problem**: Rewrite prompts to use fewer tokens while maintaining quality

**Dataset**: 1000 prompts + desired outputs

**Task**: Compress prompts (e.g., "Please write a Python function that..." → "Write Python func:")

**Evaluation**: Output quality (LLM-as-judge) × token savings

**Use case**: Feeds into hypertoken cost optimization

---

## 5. Macro-Level Ideas

### A. **Almanac as Training Data**
```python
# Fine-tune on almanac facts
examples = [
    {
        "prompt": "What is Qwen 2.5 70B's context window?",
        "completion": "131,072 tokens (128k)"
    },
    {
        "prompt": "Which models support Apache-2.0 license?",
        "completion": "Qwen 2.5, Mistral, LLaMA 3.1, Gemma..."
    }
]
```

**Result**: Models that "know" the almanac (incentivizes contributions)

---

### B. **Version Snapshots (Almanac Editions)**
```
almanac-2025-Q1/   # Frozen snapshot
almanac-2025-Q2/   # Next quarter
almanac-latest/    # Rolling updates
```

**SEO**: "Best LLM 2025 Q1" → links to Q1 snapshot
**Science**: Reproducible research (cite specific edition)
**Kaggle**: Versioned datasets

---

### C. **API First**
```bash
# Query API instead of cloning repo
curl https://almanac.sloop.so/models?license=Apache-2.0&context>100k

# GraphQL for complex queries
query {
  models(where: {license: "Apache-2.0"}) {
    id
    benchmarks(task: "mmlu") { score }
    hosts { provider, region }
  }
}
```

**Upsell**: Free API (rate-limited) → paid API (real-time, hypertoken routing)

---

### D. **Community Curation Tiers**
| Tier | Status | Verification |
|------|--------|--------------|
| **Submitted** | User-contributed, unverified | ⚠️ |
| **Verified** | Checked by automation | ✓ |
| **Canonical** | Blessed by maintainers | ⭐ |

**Gamification**: Contributors earn "reputation" for canonical entries

---

### E. **Integration Partners**
- **LangChain**: `from langchain.model_registry import AlmanacLoader`
- **LlamaIndex**: Auto-populate model metadata from almanac
- **Ollama**: Pull almanac-verified model cards
- **Hugging Face**: Cross-link model pages

**Network effect**: Almanac becomes default source of truth

---

### F. **RSS/Atom Feeds**
```xml
<!-- /feeds/new-models.xml -->
<item>
  <title>Qwen 2.5 72B Released</title>
  <link>https://almanac.sloop.so/models/qwen-2.5-72b</link>
  <pubDate>Mon, 06 Oct 2025 12:00:00 GMT</pubDate>
</item>
```

**Subscribers**: Developers, researchers, vendors (keeps them coming back)

---

### G. **Diff Tracker**
```bash
almanac diff 2025-Q1 2025-Q2

# Output:
# ADDED: 42 models, 8 benchmarks
# REMOVED: 3 models (deprecated)
# CHANGED: GPT-4 context window 32k→128k
```

**SEO**: "What changed in AI models Q1→Q2 2025"

---

### H. **Model vs Benchmark Heatmap** (Your Idea)
```
          MMLU  HumanEval  GSM8K  ARC
GPT-4     86.4     67.0    92.0   96.3
Claude    88.7     70.2    95.1   95.9
Qwen      85.2     65.8    90.3   94.7
...
```

**Interactive**: Click cell → see methodology, date, repro link
**Filterable**: By use case (code, math, reasoning)

---

## 6. Bootstrap Phase 1 Checklist

### Week 1-2: **Models**
- [ ] Scrape Hugging Face new models (API)
- [ ] Extract: id, family, context_window, license, modalities
- [ ] Generate: `models/{id}.json` + `models/{id}.md`
- [ ] DuckDB table: `models.db`

### Week 2-3: **Benchmarks**
- [ ] Scrape: Open LLM Leaderboard, Chatbot Arena, Artificial Analysis
- [ ] Schema: `(model_id, task, dataset, metric, score, date, source_url)`
- [ ] Parquet: `benchmarks.parquet` (time-series)
- [ ] Generate: `/benchmarks/{task}/leaderboard.md`

### Week 3-4: **Formats**
- [ ] Document: GGUF, SafeTensors, GGML, ONNX
- [ ] Schema: format, version, compression, tool support
- [ ] MD: `/formats/{format}.md`

### Week 4: **CI/CD**
- [ ] GitHub Actions: daily scrape → commit → regenerate MD
- [ ] DCO check on PRs
- [ ] Link checker (dead URLs)
- [ ] JSON Schema validation

---

## 7. File Structure (Bootstrap)

```
sloop-almanac/
├── README.md
├── STRATEGY.md (this file)
├── CONTRIBUTING.md
├── DCO.txt
├── LICENSE (CC0 for data, Apache for code)
├── .github/
│   └── workflows/
│       ├── daily-scrape.yml
│       ├── dco-check.yml
│       └── validate-json.yml
├── data/
│   ├── models/
│   │   ├── qwen-2.5-70b.json
│   │   ├── mistral-large-2.json
│   │   └── ...
│   ├── benchmarks/
│   │   └── benchmarks.parquet
│   └── formats/
│       ├── gguf.json
│       └── safetensors.json
├── db/
│   └── almanac.duckdb (auto-generated)
├── docs/
│   ├── models/
│   │   ├── qwen-2.5-70b.md (generated from JSON)
│   │   └── ...
│   ├── benchmarks/
│   │   ├── mmlu.md
│   │   └── leaderboard.md
│   └── formats/
│       ├── gguf.md
│       └── ...
├── schemas/
│   ├── model.schema.json
│   ├── benchmark.schema.json
│   └── format.schema.json
├── scripts/
│   ├── scrape_hf_models.py
│   ├── scrape_leaderboards.py
│   ├── generate_docs.py (JSON → MD)
│   └── build_duckdb.py (JSON → DuckDB)
└── api/ (future)
    └── server.py (FastAPI + DuckDB)
```

---

## 8. Router/Pricing Legal Assessment

**Question**: Are public pricing pages legally OK to scrape?

**Answer**: **Yes, likely Legal=4** (upgraded from 2)

### Why It's Likely Legal:
1. **Factual data**: Prices are facts, not creative expression (not copyrightable)
2. **Public display**: Intended for prospective customers to see
3. **Industry practice**: Comparison sites (PriceLabs, CompareCloud) scrape pricing
4. **No authentication**: No login wall to bypass

### Specific Sources:

| Source | Legal Risk | Rationale |
|--------|------------|-----------|
| **OpenRouter** public pricing page | 4 | Publicly displayed, intended for comparison |
| **LiteLLM** GitHub docs | 5 | Open-source (MIT), GitHub scraping is standard |
| **Portkey/Unify** pricing pages | 3-4 | Public pages, but check robots.txt |

### Best Practices for Pricing:
```python
# Safe approach
sources = {
    "openrouter": {
        "url": "https://openrouter.ai/docs/models",  # Public docs
        "rate_limit": 60,  # 1 req/min
        "robots_ok": True
    },
    "litellm": {
        "url": "https://github.com/BerriAI/litellm/blob/main/model_prices_and_context_window.json",
        "rate_limit": 300,  # GitHub API: 5000/hour
        "robots_ok": True  # GitHub allows
    }
}
```

### Mitigation:
- Check robots.txt first
- Use official APIs where available (OpenRouter has API)
- Rate limit: 1 req/min (not 1 req/sec)
- Attribute source clearly
- Consider asking permission (builds partnerships)

**Recommendation**: **Include pricing in Phase 3** (not bootstrap, but not risky if done right)

---

## 9. Recommended First Test Projects

### Option 1: **Formats** (Easiest, Best Test Case)
**Why start here**:
- ✅ **Smallest** (size=1): ~10-15 formats total (GGUF, SafeTensors, GGML, ONNX, Pickle, etc.)
- ✅ **Stable**: Formats change slowly (weekly updates, mostly docs)
- ✅ **Legal=5**: Technical specs, open-source definitions
- ✅ **Manual-friendly**: Can hand-curate initially, automate later
- ✅ **Clear success criteria**: "Did we document all major formats?"

**Data structure**:
```json
{
  "id": "gguf",
  "name": "GGUF (GPT-Generated Unified Format)",
  "description": "Binary format for LLM weights optimized for llama.cpp",
  "version": "3",
  "file_extension": ".gguf",
  "created": "2023-08",
  "creator": "Georgi Gerganov",
  "license": "MIT",
  "repo": "https://github.com/ggerganov/ggml",
  "spec": "https://github.com/ggerganov/ggml/blob/master/docs/gguf.md",
  "tools": ["llama.cpp", "Ollama", "LM Studio"],
  "features": ["quantization", "mmap", "fast_load"],
  "advantages": "Faster loading, memory-mapped I/O",
  "disadvantages": "Less ecosystem support than SafeTensors"
}
```

**Effort**: 1-2 days to complete
**Outcome**: Proves JSON→MD pipeline, DuckDB ingestion, GitHub Actions

---

### Option 2: **Tokenizers** (Medium Complexity)
**Why good second test**:
- ✅ **Small** (size=2): ~20-30 tokenizers (BPE, tiktoken, SentencePiece, WordPiece, etc.)
- ✅ **High HT value** (HT=5): Critical for hypertoken understanding
- ✅ **Legal=5**: Algorithms + vocab files (factual/technical)
- ✅ **Mix of manual + automated**: Scrape vocab sizes from HF, document algorithms manually

**Data structure**:
```json
{
  "id": "tiktoken",
  "name": "tiktoken",
  "algorithm": "BPE (Byte Pair Encoding)",
  "creator": "OpenAI",
  "license": "MIT",
  "repo": "https://github.com/openai/tiktoken",
  "models_using": ["gpt-4", "gpt-3.5-turbo", "text-embedding-ada-002"],
  "vocab_sizes": {
    "cl100k_base": 100256,
    "p50k_base": 50281
  },
  "special_tokens": ["<|endoftext|>", "<|im_start|>", "<|im_end|>"],
  "languages_supported": ["multilingual"],
  "normalization": "NFC",
  "characteristics": "No whitespace pre-tokenization, handles bytes directly"
}
```

**Effort**: 2-3 days
**Outcome**: Tests scraping from GitHub, cross-referencing models

---

### Option 3: **Benchmarks** (Definitions, Small & Clean)
**Why good test**:
- ✅ **Small** (size=1): ~20-50 benchmark definitions (MMLU, HumanEval, GSM8K, ARC, HellaSwag, etc.)
- ✅ **Legal=5**: Academic papers, public methodology docs
- ✅ **Stable**: Benchmarks change infrequently (mostly new versions)
- ✅ **Manual-friendly**: Can document core benchmarks by hand

**Data structure** (benchmark definition, NOT results):
```json
{
  "id": "mmlu",
  "name": "MMLU (Massive Multitask Language Understanding)",
  "description": "57-subject multiple-choice exam covering STEM, humanities, social sciences",
  "task_type": "multiple_choice_qa",
  "created": "2020-09",
  "creators": ["Dan Hendrycks", "et al."],
  "paper": "https://arxiv.org/abs/2009.03300",
  "license": "MIT",
  "num_questions": 15908,
  "num_subjects": 57,
  "languages": ["en"],
  "metric": "accuracy",
  "few_shot_default": 5,
  "evaluation_harness": "lm-evaluation-harness",
  "leaderboard_url": "https://huggingface.co/spaces/open-llm-leaderboard/open_llm_leaderboard"
}
```

**Note**: Actual **performance** (model × benchmark scores) is a separate category:
- **Performance** = size=5 (thousands of results, auto=5, daily scraping)
- **Benchmarks** = size=1 (definitions only, manual curation)

**Effort**: 1-2 days (manual documentation of ~20 core benchmarks)
**Outcome**: Clean reference docs for what each benchmark measures

---

## 10. Recommended Test Sequence

### Week 1: **Formats** (Learning Phase)
1. Hand-curate 10 formats (GGUF, SafeTensors, GGML, ONNX, Pickle, HDF5, Parquet, GPTQ, AWQ, EXL2)
2. Create JSON schema: `schemas/format.schema.json`
3. Write: `data/formats/*.json`
4. Generate: `docs/formats/*.md` (from JSON)
5. Build: `db/almanac.duckdb` (from JSON)
6. Test: Query `SELECT * FROM formats WHERE quantization = true`

**Success criteria**: Can we query formats in DuckDB? Are MD pages SEO-ready?

---

### Week 2: **Tokenizers** (Scraping Practice)
1. Scrape GitHub repos (tiktoken, sentencepiece, tokenizers)
2. Extract vocab sizes from HuggingFace model configs
3. Document algorithms (BPE, Unigram, WordPiece)
4. Cross-reference: Which models use which tokenizers?
5. Generate comparison page: `/tokenizers/comparison/`

**Success criteria**: Can we auto-extract vocab size from HF API?

---

### Week 3: **Benchmarks** (Definitions Only)
1. Document 20 core benchmarks (MMLU, HumanEval, GSM8K, ARC, HellaSwag, TruthfulQA, etc.)
2. Extract metadata from papers (arXiv links, licenses, creators)
3. Create: `data/benchmarks/*.json`
4. Generate: `docs/benchmarks/*.md` (what each benchmark measures)
5. Cross-reference: Which evaluation harnesses support which benchmarks?

**Success criteria**: Clean reference guide to major benchmarks

**Note**: Actual **performance data** (leaderboard scraping) is a separate, larger project for later

---

### Week 4: **Integration & Polish**
1. Models scraper (HF API)
2. Cross-link: Models ↔ Benchmarks ↔ Formats ↔ Tokenizers
3. Landing page: `/` with stats (500 models, 10 formats, 5 benchmarks)
4. API preview: FastAPI + DuckDB read-only queries
5. First quarterly snapshot: `almanac-2025-Q1/`

---

## 11. Final Recommendation

**Start with**: **Formats** (easiest win, proves infrastructure)
**Then**: **Tokenizers** (high HT value, medium complexity)
**Then**: **Benchmarks** (automation showcase, SEO powerhouse)

**Rationale**:
- Formats = **small test** (10 entries, manual OK)
- Tokenizers = **medium test** (20 entries, mix of manual + scraping)
- Benchmarks = **small test** (20 definitions, manual documentation)

All three are size=1-2, proving the pipeline without automation complexity yet.

This progression lets you:
1. Learn tooling on small dataset (formats)
2. Practice scraping on medium dataset (tokenizers)
3. Document reference data (benchmarks)
4. **Later**: Add performance data (model scores) for full automation showcase

**By end of 3 weeks**: You'll have validated the entire pipeline (JSON → MD → DuckDB → SEO → API → CI/CD)

---

## 12. Next Steps

1. **This week**: Set up repo structure (see file tree in section 7)
2. **Week 1**: Formats (manual curation, infrastructure test)
3. **Week 2**: Tokenizers (scraping practice)
4. **Week 3**: Benchmarks (automation showcase)
5. **Week 4**: Models + integration

**Key metric**: By end of Phase 1, almanac should have:
- 10 formats ✓
- 20 tokenizers ✓
- 20 benchmark definitions ✓
- 500+ models ✓
- Infrastructure proven (JSON→MD→DuckDB→API) ✓

**Phase 2** (later): Add performance data (model × benchmark scores, thousands of entries, daily auto-scraping)

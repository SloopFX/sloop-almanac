# Agents - Data Collection & Enrichment

This folder contains AI agent workflows for mustering (collecting) and enriching almanac data.

**Note**: These agents may be proprietary and could be moved to a private repo in the future.

## Structure

```
agents/
├── muster/          # Data collection agents
├── enrich/          # Data enrichment agents
├── validate/        # Quality assurance agents
└── templates/       # Agent prompt templates
```

## Agent Types

### Muster Agents (Data Collection)
Automated scraping and collection from public sources.

- `muster-formats.md` - Scrape format specs from GitHub, docs
- `muster-licenses.md` - Collect license metadata from SPDX, OSI
- `muster-benchmarks.md` - Scrape leaderboards (HuggingFace, LMSYS)
- `muster-models.md` - Collect model cards from HuggingFace

### Enrich Agents (Data Enhancement)
Fill in missing fields, cross-reference data.

- `enrich-formats.md` - Find Python/JS libraries for formats
- `enrich-models.md` - Extract model metadata (context window, license)
- `cross-reference.md` - Link formats ↔ models ↔ hosts

### Validate Agents (Quality Assurance)
Check data quality, find inconsistencies.

- `validate-links.md` - Check URLs are live
- `validate-licenses.md` - Verify SPDX IDs
- `detect-duplicates.md` - Find similar entries

## Usage Pattern

Each agent workflow is documented as a markdown file with:

1. **Objective** - What data to collect
2. **Sources** - Where to get it (URLs, APIs)
3. **Steps** - Procedure to follow
4. **Output** - Expected format (CSV rows, JSON)
5. **Validation** - How to verify quality

## Example: muster-formats.md

```markdown
# Muster Agent: Formats

## Objective
Collect format specifications for AI model serialization.

## Sources
- GitHub repos (GGUF, SafeTensors specs)
- Documentation sites
- Papers with Code

## Steps
1. Search GitHub for "model format" + "specification"
2. Extract: name, extension, creator, license, spec URL
3. Identify key features (quantization, mmap, etc.)
4. Assess security (pickle risk, code execution)
5. Find libraries (Python, JS, Rust)

## Output
CSV row for formats-roster.csv

## Validation
- Spec URL is live
- License ID exists in licenses-roster.csv
- At least one library identified
```

## Running Agents

**Manual** (current):
1. Read agent workflow (e.g., `muster/muster-formats.md`)
2. Follow steps manually or with AI assistance
3. Add results to `{category}-roster.csv`
4. Run `python scripts/validate.py {category}`

**Automated** (future):
```bash
# Using AI agent framework (Claude, GPT, etc.)
agent run agents/muster/muster-formats.md --output formats/formats-roster.csv
```

## Agent Development Notes

- Keep agents **deterministic** where possible (scraping > LLM generation)
- Use **explicit sources** (URLs, API endpoints)
- Include **validation criteria** in every agent
- Document **rate limits** for APIs
- Respect **robots.txt** and ToS

## Legal Compliance

All agents must follow guidelines in [LEGAL.md](../LEGAL.md):
- Check robots.txt
- Rate limit requests (1 req/sec max)
- Attribute sources
- No login-walled content
- Factual data only

## Future: CI/CD Integration

```yaml
# .github/workflows/daily-muster.yml
name: Daily Muster
on:
  schedule:
    - cron: '0 6 * * *'  # 6am UTC daily

jobs:
  muster-benchmarks:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3
      - name: Run muster agent
        run: |
          agent run agents/muster/muster-benchmarks.md
          python scripts/validate.py benchmarks
      - name: Commit if changed
        run: |
          git add benchmarks/benchmarks-roster.csv
          git commit -m "Muster: Update benchmarks [bot]" || echo "No changes"
```

---

**Status**: Manual workflows only (Day 0)
**Next**: Create first 3 muster agent workflows

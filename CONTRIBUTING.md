# Contributing to Sloop Almanac

Thank you for contributing! This guide will help you add or update entries.

## Quick Start

1. Edit the appropriate CSV file in the category folder
2. Run validation: `python scripts/validate.py all`
3. Submit your changes

## Adding a New License

1. **Edit** `licenses/licenses-roster.csv`
2. **Add a row** with these fields:

   ```csv
   id,name,full_name,spdx_id,url,category,license_type,osi_approved,cc_approved,dfsg_compatible,commercial_ok,copyleft
   ```

3. **Guidelines**:
   - `id`: lowercase slug (e.g., `mit`, `apache-2.0`)
   - `spdx_id`: Check [SPDX License List](https://spdx.org/licenses/)
   - `category`: `permissive`, `copyleft`, `public-domain`, or `custom`
   - `license_type`: `code`, `data`, `model`, or `dual`
   - Booleans: `true` or `false` (lowercase)

4. **Validate**:
   ```bash
   python scripts/validate.py licenses
   ```

5. **Keep alphabetical order** by `id`

See [agents/muster/muster-licenses.md](agents/muster/muster-licenses.md) for detailed collection workflow.

## Adding a New Format

1. **Edit** `formats/formats-roster.csv`
2. **Add a row** with these fields:

   ```csv
   id,name,full_name,extension,spec_url,creator,license_id,primary_use,key_features,security_level,where_to_get,hosts_serving,libs_python,stable
   ```

3. **Guidelines**:
   - `license_id`: Must match an existing license in `licenses/licenses-roster.csv`
   - Multi-value fields: Use pipe delimiter `|` (e.g., `huggingface|ollama`)
   - `security_level`: `safe`, `warning`, or `unsafe`
   - `stable`: `true` or `false`

4. **Validate**:
   ```bash
   python scripts/validate.py formats
   ```

5. **Keep alphabetical order** by `id`

See [agents/muster/muster-formats.md](agents/muster/muster-formats.md) for detailed collection workflow.

## Validation

### Validate all categories
```bash
python scripts/validate.py all
```

### Validate specific category
```bash
python scripts/validate.py licenses
python scripts/validate.py formats
```

### What validation checks:
- ✓ CSV parses correctly
- ✓ All required fields present
- ✓ Field values match schema (enums, patterns, types)
- ✓ Foreign keys valid (e.g., `formats.license_id` → `licenses.id`)
- ✓ Boolean values are `true` or `false`

## Schema Changes

If you need to add/modify fields:

1. Update `{category}/{category}-schema.json`
2. Update corresponding CSV file
3. Run validation
4. Update muster documentation in `agents/muster/`

## Testing with DuckDB

```bash
# Install DuckDB
pip install duckdb

# Run test queries
python scripts/test-duckdb.py

# Or query directly
duckdb -c "SELECT * FROM 'licenses/licenses-roster.csv'"
```

See [examples/duckdb-examples.md](examples/duckdb-examples.md) for more query examples.

## Code Style

- **Python**: Follow PEP 8
- **CSV**: Use commas, quote fields with commas/newlines
- **JSON Schema**: 2-space indent
- **Markdown**: Use `#` headers, code fences with language tags

## Legal Compliance

When collecting data:

1. **Only factual data** (specs, licenses, benchmarks)
2. **Respect robots.txt** and rate limits
3. **Cite sources** in `-log.md` files
4. **No proprietary data** without clear licensing

See [LEGAL.md](LEGAL.md) for detailed guidelines.

## Commit Messages

Use clear, concise messages:

```
Add CC-BY-4.0 license
Update GGUF format with Llama 3.3 support
Fix Apache-2.0 SPDX identifier
```

## License

By contributing, you agree to license:
- **Data** (CSV files) under [CC-BY-SA-4.0](https://creativecommons.org/licenses/by-sa/4.0/)
- **Code** (scripts, schemas) under [Apache-2.0](https://www.apache.org/licenses/LICENSE-2.0)

See [LICENSE](LICENSE) for details.

## Questions?

- Check [agents/muster/](agents/muster/) for collection workflows
- Review [examples/duckdb-examples.md](examples/duckdb-examples.md) for queries
- See [logs/](logs/) for planning history

---

**Thank you for contributing to the almanac!** 🧭

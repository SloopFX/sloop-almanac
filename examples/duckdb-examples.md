# DuckDB Query Examples

The sloop-almanac CSV files can be queried directly with DuckDB without importing.

## Installation

```bash
# macOS
brew install duckdb

# Ubuntu/Debian
wget https://github.com/duckdb/duckdb/releases/latest/download/duckdb_cli-linux-amd64.zip
unzip duckdb_cli-linux-amd64.zip

# Or use Python
pip install duckdb
```

## Basic Queries

### View all licenses

```bash
duckdb -c "SELECT * FROM 'licenses/licenses-roster.csv'"
```

### Count licenses by category

```bash
duckdb -c "
  SELECT category, COUNT(*) as count
  FROM 'licenses/licenses-roster.csv'
  GROUP BY category
  ORDER BY count DESC
"
```

### Find OSI-approved permissive licenses

```bash
duckdb -c "
  SELECT id, name, url
  FROM 'licenses/licenses-roster.csv'
  WHERE osi_approved = true
    AND category = 'permissive'
"
```

### View all formats

```bash
duckdb -c "SELECT * FROM 'formats/formats-roster.csv'"
```

### Formats with their license details (JOIN)

```bash
duckdb -c "
  SELECT
    f.id as format_id,
    f.name as format_name,
    f.extension,
    l.name as license,
    l.category as license_category,
    f.security_level
  FROM 'formats/formats-roster.csv' f
  JOIN 'licenses/licenses-roster.csv' l
    ON f.license_id = l.id
  ORDER BY f.name
"
```

### Find safe formats with permissive licenses

```bash
duckdb -c "
  SELECT
    f.name,
    f.security_level,
    l.name as license
  FROM 'formats/formats-roster.csv' f
  JOIN 'licenses/licenses-roster.csv' l
    ON f.license_id = l.id
  WHERE f.security_level = 'safe'
    AND l.category = 'permissive'
"
```

### Export to JSON

```bash
duckdb -c "
  COPY (
    SELECT * FROM 'licenses/licenses-roster.csv'
  ) TO 'licenses-export.json' (FORMAT JSON, ARRAY true)
"
```

### Python Example

```python
import duckdb

# Query licenses
result = duckdb.query("""
    SELECT id, name, category, license_type
    FROM 'licenses/licenses-roster.csv'
    WHERE commercial_ok = true
""").df()

print(result)

# Join formats + licenses
formats_with_licenses = duckdb.query("""
    SELECT
        f.name as format,
        f.extension,
        l.name as license,
        l.license_type
    FROM 'formats/formats-roster.csv' f
    JOIN 'licenses/licenses-roster.csv' l
        ON f.license_id = l.id
""").df()

print(formats_with_licenses)
```

## Advanced Queries

### Find data licenses (for datasets)

```bash
duckdb -c "
  SELECT id, name, full_name, url
  FROM 'licenses/licenses-roster.csv'
  WHERE license_type IN ('data', 'dual')
  ORDER BY name
"
```

### Cross-category analysis: formats by license type

```bash
duckdb -c "
  SELECT
    l.license_type,
    COUNT(f.id) as format_count,
    STRING_AGG(f.name, ', ') as formats
  FROM 'formats/formats-roster.csv' f
  JOIN 'licenses/licenses-roster.csv' l
    ON f.license_id = l.id
  GROUP BY l.license_type
  ORDER BY format_count DESC
"
```

### Find formats suitable for commercial ML projects

```bash
duckdb -c "
  SELECT
    f.name,
    f.primary_use,
    f.security_level,
    l.name as license
  FROM 'formats/formats-roster.csv' f
  JOIN 'licenses/licenses-roster.csv' l
    ON f.license_id = l.id
  WHERE l.commercial_ok = true
    AND l.copyleft = false
    AND f.security_level = 'safe'
"
```

## Tips

- DuckDB reads CSVs with headers automatically
- Use single quotes for file paths: `'path/to/file.csv'`
- Pipe-delimited fields (like `libs_python`) can be split with `string_split()`
- Boolean values work directly in WHERE clauses
- Results default to table format; add `-json` or `-csv` for other formats

## Performance

DuckDB can query CSVs directly without importing:
- Small files (<100MB): Instant queries
- Larger files: Consider materializing as Parquet for repeat queries

```bash
# Convert to Parquet for faster repeated queries
duckdb -c "
  COPY (SELECT * FROM 'licenses/licenses-roster.csv')
  TO 'licenses.parquet' (FORMAT PARQUET)
"
```

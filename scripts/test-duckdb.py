#!/usr/bin/env python3
"""
Test DuckDB with Sloop Almanac CSVs

Usage: python scripts/test-duckdb.py
"""

try:
    import duckdb
except ImportError:
    print("❌ DuckDB not installed")
    print("Run: pip install duckdb")
    exit(1)

print("✓ DuckDB installed\n")

# Connect to in-memory database
con = duckdb.connect(':memory:')

print("=" * 60)
print("TESTING: Read licenses CSV directly")
print("=" * 60)

result = con.execute("""
    SELECT *
    FROM read_csv_auto('licenses/licenses-roster.csv')
""").fetchall()

print(f"Found {len(result)} licenses:")
for row in result:
    print(f"  - {row[1]} ({row[0]}) - {row[5]}")

print("\n" + "=" * 60)
print("TESTING: Read formats CSV directly")
print("=" * 60)

result = con.execute("""
    SELECT *
    FROM read_csv_auto('formats/formats-roster.csv')
""").fetchall()

print(f"Found {len(result)} formats:")
for row in result:
    print(f"  - {row[1]} ({row[0]}) - {row[9]}")

print("\n" + "=" * 60)
print("TESTING: JOIN licenses and formats")
print("=" * 60)

result = con.execute("""
    SELECT
        f.name AS format,
        f.creator,
        l.name AS license,
        l.category
    FROM read_csv_auto('formats/formats-roster.csv') f
    JOIN read_csv_auto('licenses/licenses-roster.csv') l
      ON f.license_id = l.id
    ORDER BY f.name
""").fetchall()

print("Format | Creator | License | Category")
print("-" * 60)
for row in result:
    print(f"{row[0]:<15} | {row[1]:<20} | {row[2]:<10} | {row[3]}")

print("\n" + "=" * 60)
print("TESTING: Query safe formats with Python support")
print("=" * 60)

result = con.execute("""
    SELECT name, security_level, libs_python
    FROM read_csv_auto('formats/formats-roster.csv')
    WHERE security_level = 'safe'
      AND libs_python IS NOT NULL
""").fetchall()

print(f"Found {len(result)} safe formats with Python libraries:")
for row in result:
    print(f"  - {row[0]}: {row[2]}")

print("\n" + "=" * 60)
print("TESTING: Create persistent database")
print("=" * 60)

# Create persistent database file
db_path = 'db/almanac.duckdb'

import os
os.makedirs('db', exist_ok=True)

persistent_con = duckdb.connect(db_path)

# Create tables from CSVs
persistent_con.execute("""
    CREATE OR REPLACE TABLE licenses AS
    SELECT * FROM read_csv_auto('licenses/licenses-roster.csv')
""")

persistent_con.execute("""
    CREATE OR REPLACE TABLE formats AS
    SELECT * FROM read_csv_auto('formats/formats-roster.csv')
""")

# Verify tables
tables = persistent_con.execute("SHOW TABLES").fetchall()
print(f"Created database: {db_path}")
print(f"Tables: {[t[0] for t in tables]}")

# Count rows
licenses_count = persistent_con.execute("SELECT COUNT(*) FROM licenses").fetchone()[0]
formats_count = persistent_con.execute("SELECT COUNT(*) FROM formats").fetchone()[0]

print(f"  - licenses: {licenses_count} rows")
print(f"  - formats: {formats_count} rows")

persistent_con.close()

print("\n✅ All DuckDB tests passed!")
print(f"\nDatabase saved to: {db_path}")
print("\nYou can now query it:")
print("  duckdb db/almanac.duckdb -c 'SELECT * FROM formats'")

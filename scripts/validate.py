#!/usr/bin/env python3
"""
Sloop Almanac CSV Validator

Validates CSV roster files against JSON Schema definitions.
Also checks foreign key relationships (e.g., formats.license_id → licenses.id).

Usage:
    python scripts/validate.py <category>
    python scripts/validate.py all

Examples:
    python scripts/validate.py licenses
    python scripts/validate.py formats
    python scripts/validate.py all
"""

import csv
import json
import sys
from pathlib import Path

try:
    import jsonschema
except ImportError:
    print("❌ Error: jsonschema not installed")
    print("Run: pip install jsonschema")
    sys.exit(1)


def validate_category(category: str) -> bool:
    """Validate a category's roster against its schema."""

    roster_path = Path(f"{category}/{category}-roster.csv")
    schema_path = Path(f"{category}/{category}-schema.json")

    # Check files exist
    if not roster_path.exists():
        print(f"❌ {roster_path} not found")
        return False

    if not schema_path.exists():
        print(f"❌ {schema_path} not found")
        return False

    # Load schema
    with open(schema_path) as f:
        try:
            schema = json.load(f)
        except json.JSONDecodeError as e:
            print(f"❌ Invalid JSON in {schema_path}: {e}")
            return False

    # Validate each row
    errors = []
    row_count = 0

    with open(roster_path, encoding='utf-8') as f:
        reader = csv.DictReader(f)

        for i, row in enumerate(reader, start=2):  # start=2 (row 1 is header)
            row_count += 1

            # Convert boolean strings to actual booleans
            for key, value in row.items():
                if value.lower() in ('true', 'false'):
                    row[key] = value.lower() == 'true'

            try:
                jsonschema.validate(row, schema)
            except jsonschema.ValidationError as e:
                errors.append(f"  Row {i} ({row.get('id', '?')}): {e.message}")

    if errors:
        print(f"❌ Validation failed for {category}:")
        for err in errors:
            print(err)
        return False

    print(f"✓ {category}: All {row_count} entries valid")
    return True


def check_foreign_keys() -> bool:
    """Check that foreign key relationships are valid."""

    formats_path = Path('formats/formats-roster.csv')
    licenses_path = Path('licenses/licenses-roster.csv')

    # Only check if both files exist
    if not (formats_path.exists() and licenses_path.exists()):
        return True  # Skip check if files don't exist yet

    # Load all license IDs
    licenses = set()
    with open(licenses_path, encoding='utf-8') as f:
        for row in csv.DictReader(f):
            licenses.add(row['id'])

    # Check formats reference valid licenses
    errors = []
    with open(formats_path, encoding='utf-8') as f:
        for i, row in enumerate(csv.DictReader(f), start=2):
            license_id = row.get('license_id', '').strip()
            if license_id and license_id not in licenses:
                errors.append(
                    f"  Row {i} ({row['id']}): "
                    f"license_id '{license_id}' not found in licenses-roster.csv"
                )

    if errors:
        print("❌ Foreign key violations:")
        for err in errors:
            print(err)
        return False

    print("✓ Foreign keys: All license_id references valid")
    return True


def main():
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(1)

    category = sys.argv[1]

    if category == 'all':
        print("Validating all categories...\n")
        success = True

        # Validate each category
        for cat in ['licenses', 'formats']:
            cat_path = Path(f"{cat}/{cat}-roster.csv")
            if cat_path.exists():
                success &= validate_category(cat)

        # Check foreign keys
        print()
        success &= check_foreign_keys()

        print()
        if success:
            print("✅ All validations passed!")
        else:
            print("❌ Some validations failed")

        sys.exit(0 if success else 1)

    else:
        # Validate single category
        success = validate_category(category)
        sys.exit(0 if success else 1)


if __name__ == '__main__':
    main()

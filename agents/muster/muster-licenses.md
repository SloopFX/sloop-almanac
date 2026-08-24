# Muster Agent: Licenses

**Category**: licenses
**Type**: Data collection (muster)
**Frequency**: Monthly or as new licenses appear
**Legal risk**: 5 (safe - public license texts, SPDX database)

---

## Objective

Collect comprehensive metadata about software and data licenses relevant to AI models, formats, and datasets.

## Sources

### Primary Sources (Legal=5)
- **SPDX License List**: https://spdx.org/licenses/
  - Canonical source for OSI-approved licenses
  - Machine-readable JSON: https://raw.githubusercontent.com/spdx/license-list-data/main/json/licenses.json
- **Open Source Initiative**: https://opensource.org/licenses/
- **Creative Commons**: https://creativecommons.org/licenses/
- **Official license texts**: From repos, foundation sites

### Reference Sources
- **choosealicense.com**: https://choosealicense.com/ (GitHub's guide)
- **TLDRLegal**: https://tldrlegal.com/ (plain English summaries)

## Target Licenses (Day 1 Expansion)

Add these 7-10 to reach 12-15 total:

### Data Licenses
1. **CC-BY-4.0** - Attribution required
2. **CC-BY-SA-4.0** - Share-alike (Wikipedia)
3. **ODbL-1.0** - Open Database License

### Software Licenses
4. **AGPL-3.0** - Network copyleft
5. **LGPL-3.0** - Lesser GPL (libraries)
6. **MPL-2.0** - Mozilla Public License
7. **Unlicense** - Public domain dedication

### Custom AI Licenses
8. **Llama-2** - Meta's custom license
9. **Mistral** - Mistral AI license
10. **OpenRAIL-M** - Responsible AI license

## Collection Steps

### For Each License:

#### 1. Identify License
- Short name (e.g., "MIT", "Apache-2.0")
- Full official name
- SPDX identifier (if exists)

#### 2. Find Official Text
- URL to canonical license text
- Prefer: spdx.org, opensource.org, official foundation

#### 3. Categorize
- **permissive**: MIT, Apache, BSD (minimal restrictions)
- **copyleft**: GPL, AGPL, CC-BY-SA (share-alike required)
- **public-domain**: CC0, Unlicense (no restrictions)
- **custom**: Llama-2, OpenRAIL (special terms)

#### 4. Determine License Type
- **code**: Traditional software licenses (MIT, Apache, GPL, BSD)
- **data**: Dataset/content licenses (CC-BY, CC0, ODbL)
- **model**: ML model weights licenses (often custom)
- **dual**: Both code and data (rare)

#### 5. Determine Standards Compliance
- **OSI approved**: Check https://opensource.org/licenses/
  - Software licenses: yes/no
  - Data licenses (CC): not OSI-approved (different domain)
- **CC approved**: Creative Commons licenses only
  - CC0, CC-BY, CC-BY-SA, etc.: true
  - Software licenses: false
- **DFSG compatible**: Debian Free Software Guidelines
  - Check: https://wiki.debian.org/DFSGLicenses
  - Most permissive + strong copyleft: yes
  - Custom/restricted licenses: no/unknown

#### 6. Determine Usage Properties
- **Commercial OK**: Can be used commercially?
  - Most: yes
  - Llama-2: restricted (>700M MAU)
- **Copyleft**: Derivatives must use same license?
  - GPL, AGPL, CC-BY-SA: yes
  - MIT, Apache, BSD: no

#### 7. Special Notes
- Restrictions (e.g., Llama-2 MAU limit)
- Patent grants (Apache-2.0)
- Network copyleft (AGPL)

## Output Format

CSV row for `licenses/licenses-roster.csv`:

```csv
id,name,full_name,spdx_id,url,category,license_type,osi_approved,cc_approved,dfsg_compatible,commercial_ok,copyleft
```

### Example: CC-BY-4.0

```csv
cc-by-4.0,CC-BY-4.0,Creative Commons Attribution 4.0 International,CC-BY-4.0,https://creativecommons.org/licenses/by/4.0/,permissive,data,false,true,true,true,false
```

### Example: Apache-2.0

```csv
apache-2.0,Apache-2.0,Apache License 2.0,Apache-2.0,https://www.apache.org/licenses/LICENSE-2.0,permissive,code,true,false,true,true,false
```

### Example: Llama-2 (Custom)

```csv
llama-2,Llama-2,Llama 2 Community License Agreement,LicenseRef-Llama2,https://github.com/facebookresearch/llama/blob/main/LICENSE,custom,model,false,false,false,false,false
```

**Note**: Llama-2 has commercial restrictions (>700M MAU), so `commercial_ok=false`. Document details in `licenses-log.md`.

## Validation Checklist

Before adding to roster:

- [ ] SPDX ID is correct (check spdx.org)
- [ ] URL points to official license text
- [ ] Category is accurate (permissive/copyleft/public-domain/custom)
- [ ] OSI approval status verified
- [ ] Commercial restrictions documented
- [ ] Copyleft status clear

## Quality Criteria

**Good entry**:
- SPDX ID from official list
- URL is canonical (spdx.org, opensource.org, creativecommons.org)
- Properties accurately reflect license terms

**Needs improvement**:
- Generic URL (Wikipedia, TLDRLegal)
- Missing SPDX ID for common licenses
- Incorrect category

## Common Pitfalls

- **CC licenses are NOT OSI-approved** (they're for content, not software)
- **AGPL ≠ GPL** (network provision triggers AGPL)
- **BSD-3-Clause ≠ BSD-2-Clause** (different SPDX IDs)
- **Apache-2.0 has patent grant** (important for AI models)

## Special Cases

### Custom AI Licenses
- **Llama-2**: `commercial_ok = limited` (note: >700M MAU restricted)
- **OpenRAIL**: Includes responsible AI use restrictions
- **Mistral**: Custom terms, check official repo

Use `category = custom` and document restrictions in notes field (future).

## Automation Potential

Can semi-automate from SPDX JSON:

```bash
curl https://raw.githubusercontent.com/spdx/license-list-data/main/json/licenses.json | \
  jq '.licenses[] | select(.isOsiApproved == true) | {id: .licenseId, name: .name, url: .reference}'
```

But still need manual review for:
- Category assignment
- Commercial restrictions
- AI-specific licenses

## Post-Collection

1. Add new row(s) to `licenses/licenses-roster.csv`
2. Keep alphabetical order by `id`
3. Run validation:
   ```bash
   python scripts/validate.py licenses
   ```
4. Update `licenses/licenses-log.md`
5. Check formats/models don't reference missing licenses:
   ```bash
   python scripts/validate.py all
   ```

## Rate Limits

- SPDX API: No strict limit
- GitHub raw files: 60 req/hour (unauthenticated)

## Priority

Focus on licenses actually used by:
1. AI model formats (Apache-2.0, MIT, BSD)
2. Model weights (Llama-2, Mistral, Apache-2.0)
3. Datasets (CC0, CC-BY, ODbL)
4. Frameworks (PyTorch=BSD, TensorFlow=Apache)

---

**Last run**: 2025-10-06 (Day 0 - 5 licenses)
**Next run**: 2025-10-07 (Day 1 - target 12 total)

# Muster Agent: Formats

**Category**: formats
**Type**: Data collection (muster)
**Frequency**: Weekly or as new formats emerge
**Legal risk**: 5 (safe - public specs, GitHub, documentation)

---

## Objective

Collect comprehensive metadata about AI model serialization formats (weights, checkpoints, etc.).

## Sources

### Primary Sources (Legal=5)
- **GitHub repos**: Format specifications, READMEs
  - Example: https://github.com/ggerganov/ggml/blob/master/docs/gguf.md
  - Example: https://github.com/huggingface/safetensors
- **Official documentation sites**
  - PyTorch docs: https://pytorch.org/docs/stable/
  - TensorFlow docs: https://www.tensorflow.org/guide/
- **ONNX**: https://onnx.ai/
- **Papers with Code**: Format descriptions in papers

### Secondary Sources (Legal=4)
- **HuggingFace library tags**: https://huggingface.co/models?library=gguf
- **Model hosting sites**: Where formats are actually used

## Target Formats (Day 1 Expansion)

Add these 7 to reach 10 total:

1. **GPTQ** - 4-bit quantization
2. **AWQ** - Activation-aware quantization
3. **ONNX** - Cross-framework interchange
4. **Parquet** - Columnar data (embeddings, benchmarks)
5. **GGML** - Legacy llama.cpp format
6. **Pickle** - Python serialization (security warning)
7. **SavedModel** - TensorFlow format

## Collection Steps

### For Each Format:

#### 1. Identify Format
- Name (short & full)
- File extension(s)
- Creator/maintainer

#### 2. Find Specification
- Link to official spec or doc
- GitHub repo (if open-source)

#### 3. Determine License
- Check repo LICENSE file
- Map to license ID in `licenses-roster.csv`
- If new license needed, add to licenses first

#### 4. Document Usage
- Primary use case (1 sentence)
- Key features (pipe-separated):
  - Technical (mmap, zero-copy, quantization)
  - Performance (fast-load, lazy-load)
  - Security (safe, pickle-based)

#### 5. Assess Security
- **safe**: No code execution (GGUF, SafeTensors, ONNX)
- **warning**: Some risk, well-known (PyTorch with pickle)
- **danger**: Arbitrary code execution (raw Pickle)

#### 6. Locate Sample Files
- Find small example file (< 1GB preferred)
- Note URL and size
- Example: TinyLlama GGUF models

#### 7. Discovery Info
- Where to get models in this format
- Which hosts serve this format
- Pipe-separated list

#### 8. Find Libraries
- **Python**: Search PyPI, GitHub
  - Example: `gguf`, `llama-cpp-python` for GGUF
- **JavaScript**: Search npm
  - Example: `safetensors-js`
- **Rust**: Search crates.io
- **C++**: Check repo for native implementation

#### 9. Status Check
- Is this stable/production-ready?
- Is it deprecated? (supersedes field)

## Output Format

CSV row for `formats/formats-roster.csv`:

```csv
id,name,full_name,extension,spec_url,creator,license_id,primary_use,key_features,security_level,where_to_get,hosts_serving,libs_python,stable
```

### Example: GPTQ

```csv
gptq,GPTQ,GPT Quantization Format,.safetensors,https://arxiv.org/abs/2210.17323,Frantar et al.,mit,4-bit post-training quantization,int4|group-quant|minimal-loss,safe,HuggingFace|TheBloke,huggingface,auto-gptq;optimum,true
```

## Validation Checklist

Before adding to roster:

- [ ] Spec URL is live and accessible
- [ ] License ID exists in `licenses-roster.csv`
- [ ] Extension is valid (starts with `.`)
- [ ] At least one library identified OR note "native-only"
- [ ] Security level assessed (safe/warning/danger)
- [ ] Key features listed (at least 2)
- [ ] Primary use is clear and concise

## Quality Criteria

**Good entry**:
- Spec URL is official/authoritative
- Features are technical and specific
- At least one Python library identified
- Security accurately assessed

**Needs improvement**:
- Vague features ("good", "fast")
- No libraries found (needs more research)
- Dead spec URL
- Generic description

## Post-Collection

1. Add new row(s) to `formats/formats-roster.csv`
2. Keep alphabetical order by `id`
3. Run validation:
   ```bash
   python scripts/validate.py formats
   ```
4. Update `formats/formats-log.md`:
   ```markdown
   ## 2025-10-07 - Added 7 formats
   - GPTQ, AWQ (quantization)
   - ONNX (cross-framework)
   - ...
   ```
5. Commit:
   ```bash
   git add formats/
   git commit -m "Muster: Add 7 formats (GPTQ, AWQ, ONNX, Parquet, GGML, Pickle, SavedModel)"
   ```

## Rate Limits

- GitHub: 60 req/hour (unauthenticated), 5000/hour (authenticated)
- HuggingFace: No strict limit, but stay under 1 req/sec
- General: 1 request per second per domain

## Notes

- Focus on formats actually used for LLMs and AI models
- Include quantization formats (high HT value for hypertoken work)
- Don't create entries for every codec/compression format
- Prioritize formats with active communities

---

**Last run**: 2025-10-06 (Day 0 - 3 formats)
**Next run**: 2025-10-07 (Day 1 - target 10 total)

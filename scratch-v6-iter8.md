# QA Iteration 8: Where to Get & Hosts Serving Verification

## Findings and Confirmations

### 1. PEFT (LoRA Adapters)
**Current**: `where_to_get: HuggingFace|CivitAI`, `hosts_serving: huggingface|civitai`
**Verification**:
- ✅ **HuggingFace**: MLX community has 7,403+ compatible models, TheBloke namespace for quantized models
- ✅ **CivitAI**: Confirmed extensive LoRA library in safetensors format
  - API endpoint: `https://civitai.com/api/download/models/{MODEL_ID}?type=Model&format=SafeTensor`
  - 2025 Update guide available on CivitAI
  - Stable Diffusion LoRAs heavily hosted here
**Status**: ✓ Accurate

### 2. GPTQ
**Current**: `where_to_get: HuggingFace|GitHub`, `hosts_serving: huggingface|github`
**Verification**:
- ✅ **HuggingFace**: TheBloke namespace dominates GPTQ models (e.g., Mistral-7B-v0.1-GPTQ)
  - Generous support from a16z grant
  - Most auto-gptq models under TheBloke
- ✅ **GitHub**: AutoGPTQ repository and releases
**Status**: ✓ Accurate

### 3. AWQ
**Current**: `where_to_get: HuggingFace|GitHub`, `hosts_serving: huggingface|github`
**Verification**:
- ✅ **HuggingFace**: Most auto-awq models under TheBloke namespace
  - Examples: Mistral-7B-v0.1-AWQ, Qwen-14B-Chat-AWQ, law-LLM-AWQ
  - Integrated with Transformers library
- ✅ **GitHub**: MIT Han Lab llm-awq repository
**Status**: ✓ Accurate

### 4. MLX
**Current**: `where_to_get: HuggingFace|GitHub`, `hosts_serving: huggingface|github`
**Verification**:
- ✅ **HuggingFace**: MLX Community organization (mlx-community)
  - 7,403+ MLX-compatible models (as of 2024)
  - 4,400+ LLMs for Apple Silicon
  - Direct integration with HF Hub (no conversion needed)
- ✅ **GitHub**: ml-explore/mlx, ml-explore/mlx-lm repositories
**Status**: ✓ Accurate

### 5. Checkpoint (PyTorch Lightning)
**Current**: `where_to_get: HuggingFace|GitHub|Weights & Biases`, `hosts_serving: huggingface|github|wandb`
**Verification**:
- ✅ **HuggingFace**: Training checkpoints often uploaded
- ✅ **GitHub**: Research repos with .ckpt files
- ✅ **Weights & Biases**: Confirmed checkpoint storage integration
  - ModelCheckpoint callback support
  - W&B Artifacts for model registry
  - Automatic aliasing (latest/best checkpoints)
  - Lightning 2.5.5 documentation current
**Status**: ✓ Accurate

### 6. Diffusers
**Current**: `where_to_get: HuggingFace|CivitAI`, `hosts_serving: huggingface|civitai`
**Verification**:
- ✅ **HuggingFace**: Primary hub for Diffusers pipelines
  - Stable Diffusion models
  - FLUX, SDXL, and other diffusion models
- ✅ **CivitAI**: Major source for Stable Diffusion variants
  - Checkpoints in safetensors format
  - Community models and custom trained diffusion models
**Status**: ✓ Accurate

### 7. JAX (Orbax Checkpoints)
**Current**: `where_to_get: HuggingFace|GitHub`, `hosts_serving: huggingface|github`
**Verification**:
- ✅ **HuggingFace**: JAX/Flax models available (smaller ecosystem than PyTorch)
- ✅ **GitHub**: google/orbax repository
  - Research repos with JAX checkpoints
  - google/flax examples
**Status**: ✓ Accurate

### 8. NCNN
**Current**: `where_to_get: GitHub`, `hosts_serving: github`
**Verification**:
- ✅ **GitHub**: Primary distribution method
  - Tencent/ncnn main repository
  - Model zoo in: `python/ncnn/model_zoo/`
  - Supported models: YOLO variants, MobileNet, face detection (MTCNN, RetinaFace)
  - Community repositories: Baiyuetribe/ncnn-models, nilseuropa/ncnn_models
- ❓ **Should add**: Conversion from other formats (PyTorch, ONNX) is common workflow
**Consideration**: NCNN models often converted locally, not pre-distributed
**Status**: ✓ Accurate (conversion-based workflow is primary)

---

## Additional Findings

### TheBloke's Impact
- Dominates quantized model space on HuggingFace
- Supported by a16z grant
- Provides GPTQ, AWQ, and GGUF versions of popular models
- Should potentially document in sources or credits

### CivitAI's Role
- Major hub for Stable Diffusion ecosystem
- LoRA adapters are huge use case
- SafeTensors format standard
- API for programmatic access

### HuggingFace Organizations to Note
- `mlx-community` - Apple Silicon models
- `TheBloke` - Quantized models (GPTQ, AWQ, GGUF)
- Community-driven model hosting

---

## Hosts Serving Accuracy Check

### Format: hosts_serving field
All verified as lowercase slugs (good for future foreign key relationships):

1. ✅ `huggingface` (not huggingface.co)
2. ✅ `github` (not github.com)
3. ✅ `civitai` (not civitai.com)
4. ✅ `kaggle` (TFLite, TF SavedModel, HDF5)
5. ✅ `zenodo` (HDF5 - scientific data repository)
6. ✅ `ollama` (GGUF)
7. ✅ `gpt4all` (GGUF)
8. ✅ `wandb` (Checkpoint - Weights & Biases)

All are consistent lowercase slugs ready for future `hosts` category ✓

---

## Summary of Iteration 8

✅ All "where_to_get" sources verified accurate
✅ All "hosts_serving" slugs verified correct
✅ Confirmed major platforms (HuggingFace, CivitAI, GitHub, W&B)
✅ Discovered TheBloke's significant contribution (worth documenting)
✅ No changes needed to data

**All 8 QA iterations complete!** Ready to implement.

---

## Final Pre-Implementation Checklist

### Licenses (6 total):
- [x] apache-2.0 ✓
- [x] bsd-3-clause ✓
- [x] cc0-1.0 ✓
- [x] gpl-3.0 ✓
- [x] mit ✓
- [ ] psf-2.0 - **NEED TO ADD**

### License Corrections (2):
- [ ] CoreML: apache-2.0 → bsd-3-clause
- [ ] Pickle: apache-2.0 → psf-2.0

### New Formats (8):
- [ ] awq
- [ ] checkpoint
- [ ] diffusers
- [ ] gptq
- [ ] jax
- [ ] mlx
- [ ] ncnn
- [ ] peft

### Documentation Updates:
- [ ] formats-log.md (add 8 new formats section)
- [ ] README.md (update counts: 6 licenses, 19 formats)

### Final Validation:
- [ ] Run `python scripts/validate.py all`
- [ ] Verify all foreign keys
- [ ] Check CSV formatting

**Ready to implement!** 🚀

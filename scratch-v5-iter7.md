# QA Iteration 7: Security Levels and Key Features Verification

## Security Findings

### 1. SafeTensors (format used by GPTQ, AWQ, PEFT, Diffusers)
**Current Rating**: `safe`
**Finding**: ✓ Confirmed safe
- External security audit (Trail of Bits, 2023) confirmed no arbitrary code execution
- Restricts to pure data structures (tensors, lists, dicts)
- **BUT**: 2024 vulnerability in HuggingFace conversion *service* (not format itself)
- Conversion infrastructure was compromised (supply chain attack vector)
- Format itself remains secure
**Recommendation**: Keep `safe` - format is secure, service issues are separate
**Status**: ✓ No change

### 2. JAX/Orbax Checkpoints
**Current Rating**: `warning`
**Finding**: ✓ Correct rating
- Orbax can use pickle internally
- 80%+ of ML models use pickle serialization (vulnerable to code injection)
- Orbax supports multiple backends, some may use pickle
- No specific 2024 CVE for Orbax, but inherits pickle risks
**Recommendation**: Keep `warning` (pickle-based serialization risk)
**Status**: ✓ No change

### 3. NCNN
**Current Rating**: `safe`
**Finding**: ✓ Confirmed safe
- Text .param file + binary .bin weights
- No code execution mechanism
- Format includes validation (magic number 7767517)
- No 2024 vulnerabilities reported
- 32-bit alignment requirements (technical, not security)
**Recommendation**: Keep `safe`
**Status**: ✓ No change

### 4. MLX
**Current Rating**: `safe`
**Finding**: ✓ Confirmed safe
- Uses .npz (NumPy archives) and .safetensors
- No specific MLX format vulnerabilities in 2024
- Apple's official framework, actively maintained
- No code execution on load
**Recommendation**: Keep `safe`
**Status**: ✓ No change

### 5. GPTQ/AWQ (both use safetensors)
**Current Rating**: `safe`
**Finding**: ✓ Confirmed safe
- Both store in safetensors format
- GPTQModel (June 2024) added security hash check of loaded weights
- Inherits safetensors security properties
- Quantization process doesn't introduce code execution risks
**Recommendation**: Keep `safe`
**Status**: ✓ No change

### 6. Checkpoint (PyTorch Lightning)
**Current Rating**: `warning`
**Finding**: ✓ Correct rating
- Pickle-based format (dictionary serialization)
- Arbitrary code execution risk when loading
- Same risks as PyTorch .pt/.pth files
- Sharded checkpoints use same underlying format
**Recommendation**: Keep `warning`
**Status**: ✓ No change

### 7. Diffusers
**Current Rating**: `safe`
**Finding**: ✓ Confirmed safe
- Uses safetensors by default (since 2023)
- Multi-component structure (unet, vae, scheduler, text_encoder)
- Config files are JSON (safe)
- Legacy .bin files (pickle) are deprecated
**Recommendation**: Keep `safe` (modern Diffusers uses safetensors)
**Status**: ✓ No change

---

## Key Features Verification

### GPTQ Key Features
**Current**: `int4-weights|gpu-optimized|one-shot-quant|safetensors-storage`
**Verification**:
- ✓ int4-weights (can do 8/4/3/2 bit, 4 is most common)
- ✓ gpu-optimized (5x faster than GGUF on GPU)
- ✓ one-shot-quant (post-training quantization, no retraining)
- ✓ safetensors-storage (use_safetensors=True default)
**Status**: ✓ Accurate

### AWQ Key Features
**Current**: `activation-aware|1pct-salient|int3-int4|hardware-friendly`
**Verification**:
- ✓ activation-aware (observes activations not weights)
- ✓ 1pct-salient (protects 1% important weights)
- ✓ int3-int4 (3-bit and 4-bit quantization)
- ✓ hardware-friendly (designed for efficient inference)
**Status**: ✓ Accurate

### MLX Key Features
**Current**: `unified-memory|metal-acceleration|lazy-eval|apple-silicon`
**Verification**:
- ✓ unified-memory (uses Apple Silicon unified memory architecture)
- ✓ metal-acceleration (uses Metal framework for GPU)
- ✓ lazy-eval (lazy evaluation for efficiency)
- ✓ apple-silicon (optimized for M1/M2/M3/M4)
**Status**: ✓ Accurate

### Diffusers Key Features
**Current**: `multi-component|unet-vae-scheduler|pipeline-based|safetensors`
**Verification**:
- ✓ multi-component (text_encoder, tokenizer, scheduler, unet, vae)
- ✓ unet-vae-scheduler (core components)
- ✓ pipeline-based (DiffusionPipeline class structure)
- ✓ safetensors (default since 2023)
**Status**: ✓ Accurate

### PEFT Key Features
**Current**: `tiny-size|lora-adapters|safetensors-based|adapter-config`
**Verification**:
- ✓ tiny-size (LoRA ~260KB vs 420MB base model)
- ✓ lora-adapters (LoRA-A and LoRA-B matrices)
- ✓ safetensors-based (adapter_model.safetensors)
- ✓ adapter-config (adapter_config.json required)
**Status**: ✓ Accurate

### NCNN Key Features
**Current**: `text-param|binary-weights|mobile-optimized|cross-platform`
**Verification**:
- ✓ text-param (.param text file for structure)
- ✓ binary-weights (.bin binary weights)
- ✓ mobile-optimized (designed for mobile phones)
- ✓ cross-platform (Android, iOS, Linux, Windows)
**Status**: ✓ Accurate

### JAX Key Features
**Current**: `pytree-serialization|orbax-checkpointing|functional-ml|msgpack`
**Verification**:
- ✓ pytree-serialization (saves JAX PyTrees)
- ✓ orbax-checkpointing (Orbax is current standard)
- ✓ functional-ml (JAX functional programming paradigm)
- ✓ msgpack (legacy serialization, Orbax now preferred)
**Note**: msgpack still accurate but Orbax may use other formats
**Status**: ✓ Accurate (with note)

### Checkpoint Key Features
**Current**: `full-training-state|pickle-based|sharded-support|resume-training`
**Verification**:
- ✓ full-training-state (model + optimizer + epoch + hyperparams)
- ✓ pickle-based (uses pickle for serialization)
- ✓ sharded-support (state_dict_type="sharded" available)
- ✓ resume-training (primary use case)
**Status**: ✓ Accurate

---

## Important Security Notes for Documentation

### Safetensors 2024 Update
- **Format is secure** (no arbitrary code execution)
- **HuggingFace conversion service** had vulnerability (March 2024)
- Supply chain attack vector through conversion bot
- Users should verify model sources, not just format

### General Recommendations
1. **Safe formats**: SafeTensors, ONNX, GGUF, TFLite, CoreML, HDF5, NCNN, MLX
2. **Warning formats**: PyTorch, TorchScript, JAX (can use pickle), Checkpoint (pickle-based)
3. **Danger formats**: Pickle (arbitrary code execution)
4. **Deprecated**: GGML (use GGUF), TorchScript (use torch.export)

---

## Summary of Iteration 7

✅ All security levels verified correct
✅ All key features verified accurate
✅ Added important security context (safetensors conversion service vulnerability)
✅ No changes needed to data

**Next**: Iteration 8 - Verify where_to_get and hosts_serving accuracy

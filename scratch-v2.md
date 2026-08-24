# Formats Expansion Research - Version 2

## QA Pass 1 - License Corrections Needed

### Current Errors Found:
1. **CoreML**: Listed as `apache-2.0` → Should be `bsd-3-clause` ✓ (coremltools uses BSD-3-Clause)
2. **Pickle**: Listed as `apache-2.0` → Should be `psf-2.0` ✗ (need to add PSF-2.0 license)
3. **HDF5**: Listed as `bsd-3-clause` → ✓ Correct (BSD-style license)

### Action Items:
- [ ] Add `psf-2.0` license to licenses-roster.csv
- [ ] Fix CoreML `license_id`: `apache-2.0` → `bsd-3-clause`
- [ ] Fix Pickle `license_id`: `apache-2.0` → `psf-2.0`

---

## Research Results - Top 9 New Formats

### 1. LoRA/PEFT Adapters
- **Format**: SafeTensors-based (adapter_model.safetensors + adapter_config.json)
- **Creator**: HuggingFace (PEFT library)
- **License**: Apache-2.0
- **Extension**: .safetensors (+ .json config)
- **Spec**: https://huggingface.co/docs/peft/developer_guides/checkpoint
- **Use**: Parameter-efficient fine-tuning adapters
- **Key Features**: tiny-size|lora-A-lora-B|safetensors-based|adapter-config
- **Security**: Safe (uses safetensors)
- **Where**: HuggingFace, CivitAI (SD LoRAs)
- **Hosts**: huggingface|civitai
- **Libs**: peft;transformers;diffusers
- **Stable**: true
- **Notes**: Typical LoRA is ~260KB vs 420MB base model. Uses safetensors format.

### 2. GPTQ
- **Format**: Quantization method (stores in safetensors)
- **Creator**: AutoGPTQ (based on GPTQ paper)
- **License**: Apache-2.0 (AutoGPTQ)
- **Extension**: .safetensors (quantized weights)
- **Spec**: https://github.com/AutoGPTQ/AutoGPTQ
- **Use**: 4-bit post-training quantization for LLMs
- **Key Features**: int4-weights|safetensors-storage|gpu-optimized|one-shot-quantization
- **Security**: Safe (uses safetensors)
- **Where**: HuggingFace (TheBloke models), GitHub
- **Hosts**: huggingface|github
- **Libs**: auto-gptq;transformers
- **Stable**: true (but may be deprecated, GPTQModel recommended)
- **Notes**: Weight-only quantization. Restored to fp16 during inference.

### 3. AWQ
- **Format**: Quantization method (stores in safetensors)
- **Creator**: MIT Han Lab (MIT-HAN-LAB)
- **License**: Apache-2.0 (llm-awq)
- **Extension**: .safetensors (quantized weights)
- **Spec**: https://github.com/mit-han-lab/llm-awq
- **Use**: Activation-aware 3/4-bit quantization for LLMs
- **Key Features**: activation-aware|1pct-salient-weights|int3-int4|hardware-friendly
- **Security**: Safe (uses safetensors)
- **Where**: HuggingFace (AWQ models), GitHub
- **Hosts**: huggingface|github
- **Libs**: awq;transformers
- **Stable**: true
- **Notes**: MLSys 2024 Best Paper Award. Protects 1% salient weights.

### 4. MLX
- **Format**: NumPy-like arrays with lazy evaluation
- **Creator**: Apple ML Research
- **License**: MIT
- **Extension**: .npz, .safetensors
- **Spec**: https://github.com/ml-explore/mlx
- **Use**: Apple Silicon optimized ML (Metal backend)
- **Key Features**: unified-memory|metal-acceleration|lazy-eval|apple-silicon
- **Security**: Safe
- **Where**: HuggingFace (MLX Community), GitHub
- **Hosts**: huggingface|github
- **Libs**: mlx;mlx-lm
- **Stable**: true
- **Notes**: Optimized for M1/M2/M3/M4 chips. Uses Metal framework.

### 5. Diffusers
- **Format**: Directory structure with multiple components
- **Creator**: HuggingFace
- **License**: Apache-2.0
- **Extension**: (folder structure with .safetensors/.bin + .json)
- **Spec**: https://github.com/huggingface/diffusers
- **Use**: Stable Diffusion and diffusion model pipelines
- **Key Features**: multi-component|unet-vae-scheduler|pipeline-based|safetensors
- **Security**: Safe (uses safetensors by default)
- **Where**: HuggingFace (diffusion models), CivitAI
- **Hosts**: huggingface|civitai
- **Libs**: diffusers;transformers
- **Stable**: true
- **Notes**: Components: text_encoder, tokenizer, scheduler, unet, vae

### 6. TensorRT Engine
- **Format**: Optimized binary engine
- **Creator**: NVIDIA
- **License**: Proprietary (NVIDIA TensorRT License)
- **Extension**: .engine, .trt
- **Spec**: https://developer.nvidia.com/tensorrt (no public format spec)
- **Use**: NVIDIA GPU optimized inference engines
- **Key Features**: gpu-optimized|compiled-binary|hardware-specific|restricted-license
- **Security**: Safe (compiled binary)
- **Where**: Generated locally (not distributed)
- **Hosts**: (none - must compile locally)
- **Libs**: tensorrt;tensorrt-llm
- **Stable**: true
- **Notes**: Hardware-specific. Cannot use to train other models (license restriction).

### 7. JAX/Flax Checkpoint
- **Format**: Orbax checkpoints (PyTree serialization)
- **Creator**: Google (JAX/Flax teams)
- **License**: Apache-2.0
- **Extension**: (folder structure with msgpack or pickle)
- **Spec**: https://github.com/google/orbax
- **Use**: JAX/Flax model checkpoints and serialization
- **Key Features**: pytree-serialization|orbax-checkpointing|msgpack|functional-ml
- **Security**: Warning (can use pickle internally)
- **Where**: HuggingFace, GitHub
- **Hosts**: huggingface|github
- **Libs**: jax;flax;orbax-checkpoint
- **Stable**: true
- **Notes**: Orbax replaces legacy msgpack serialization. Functional ML paradigm.

### 8. Checkpoint (.ckpt)
- **Format**: PyTorch Lightning checkpoint
- **Creator**: Lightning AI (PyTorch Lightning)
- **License**: Apache-2.0
- **Extension**: .ckpt
- **Spec**: https://lightning.ai/docs/pytorch/stable/common/checkpointing_basic.html
- **Use**: Training state snapshots (model + optimizer + epoch)
- **Key Features**: full-training-state|pickle-based|sharded-support|resume-training
- **Security**: Warning (pickle-based)
- **Where**: HuggingFace, GitHub, Weights & Biases
- **Hosts**: huggingface|github|wandb
- **Libs**: pytorch-lightning;torch
- **Stable**: true
- **Notes**: Contains model, optimizer, epoch, hyperparameters. Can be sharded.

### 9. NCNN
- **Format**: Dual file format (.param + .bin)
- **Creator**: Tencent
- **License**: BSD-3-Clause
- **Extension**: .param, .bin
- **Spec**: https://github.com/Tencent/ncnn/wiki/param-and-model-file-structure
- **Use**: Mobile inference (Android, iOS, embedded)
- **Key Features**: text-param|binary-weights|mobile-optimized|cross-platform
- **Security**: Safe
- **Where**: GitHub, model conversion from PyTorch/ONNX
- **Hosts**: github
- **Libs**: ncnn (C++);ncnn-python
- **Stable**: true
- **Notes**: .param is text (model structure), .bin is binary (weights). Popular in Asia.

---

## Updated Coverage Analysis

### After Adding 9 Formats (Total: 20)

**By Use Case:**
- ✅ Local inference: GGUF, GGML, MLX
- ✅ Secure distribution: SafeTensors
- ✅ Training: PyTorch, Checkpoint
- ✅ Cross-framework: ONNX, JAX/Flax
- ✅ Mobile: TFLite, CoreML, NCNN
- ✅ Production: TorchScript, TF SavedModel, TensorRT
- ✅ Legacy: Pickle, HDF5, GGML
- ✅ Quantization: GPTQ, AWQ
- ✅ Adapters: LoRA/PEFT
- ✅ Diffusion: Diffusers

**By Ecosystem:**
- HuggingFace: SafeTensors, PyTorch, PEFT, Diffusers, GPTQ, AWQ ✅
- Apple: CoreML, MLX ✅
- NVIDIA: TensorRT ✅
- Google: TFLite, TF SavedModel, JAX/Flax ✅
- Meta: PyTorch, TorchScript ✅
- Local LLM: GGUF, GGML ✅
- Mobile (Asia): NCNN ✅

**Missing Formats (Future Phases):**
- EXL2 (ExLlamaV2 specific)
- MXNet (declining)
- OpenVINO IR (Intel)
- Caffe (legacy vision)
- PaddlePaddle (China market)
- NNEF (Khronos standard)
- SNPE (Qualcomm)
- BentoML/MLflow (packaging, not formats)

---

## QA Pass 2 - Verify Licenses Exist

### Licenses Needed in Roster:
1. ✅ apache-2.0 (exists)
2. ✅ mit (exists)
3. ✅ bsd-3-clause (exists)
4. ❌ psf-2.0 (NEED TO ADD for Pickle)
5. ❌ proprietary (for TensorRT? Or use custom category?)

### TensorRT License Issue:
- TensorRT is proprietary NVIDIA software
- Cannot redistribute engines
- Restricted usage (cannot train other models with output)
- Options:
  a) Add "proprietary" or "nvidia-tensorrt" license
  b) Skip TensorRT from roster (not truly a "format" people download)
  c) Document as "not applicable" or "restricted"

**Decision**: Skip TensorRT for now (engines are hardware-specific and not distributed like model files). Consider adding in Phase 3 with proper licensing taxonomy.

---

## Refined Top 8 (excluding TensorRT)

1. LoRA/PEFT ✅
2. GPTQ ✅
3. AWQ ✅
4. MLX ✅
5. Diffusers ✅
6. JAX/Flax ✅
7. Checkpoint (.ckpt) ✅
8. NCNN ✅

**Skip for now:**
- TensorRT (proprietary, hardware-specific, not distributed)

---

## QA Pass 3 - Verify Format IDs

### Proposed IDs (alphabetical):
1. `awq` - AWQ quantization
2. `checkpoint` or `lightning-ckpt` - PyTorch Lightning checkpoint
3. `diffusers` - HuggingFace Diffusers
4. `gptq` - GPTQ quantization
5. `jax-flax` or `orbax` - JAX/Flax checkpoints
6. `lora-peft` or `peft` - LoRA/PEFT adapters
7. `mlx` - Apple MLX
8. `ncnn` - Tencent NCNN

**Naming considerations:**
- Use `peft` not `lora-peft` (PEFT is the library name, covers LoRA and others)
- Use `checkpoint` not `lightning-ckpt` (more generic, used by others too)
- Use `jax` not `jax-flax` or `orbax` (JAX is the framework)

### Final IDs:
1. `awq`
2. `checkpoint`
3. `diffusers`
4. `gptq`
5. `jax`
6. `mlx`
7. `ncnn`
8. `peft`

---

## QA Pass 4 - Extension Consistency

### Issues:
1. **GPTQ/AWQ**: Listed as `.safetensors` but that's the underlying storage. These are quantization methods, not formats per se.
   - **Resolution**: Keep extension as `.safetensors` but note they're quantization methods in `primary_use`

2. **PEFT**: Extension is `.safetensors` + `.json` config
   - **Resolution**: Use `.safetensors` as primary extension

3. **JAX**: Multiple files in folder structure
   - **Resolution**: Use `(folder)` or leave blank? Check existing patterns...
   - Looking at TF SavedModel: uses `.pb`
   - Looking at Diffusers: uses `(folder structure)`
   - **Resolution**: Use `(orbax checkpoint)` or `.msgpack` or folder indicator

4. **Checkpoint**: Uses `.ckpt` extension ✓

5. **Diffusers**: Folder structure
   - **Resolution**: Use `(folder)` or note in description

### Consistency Check with Current Formats:
- Single extension: `.gguf`, `.onnx`, `.tflite`, `.safetensors`
- Multiple extensions: `".pt,.pth,.bin"`, `".mlmodel,.mlpackage"`, `".h5,.hdf5"`, `".pkl,.pickle"`
- Folder/complex: TF SavedModel uses `.pb` (main file), Diffusers should use similar approach

**Decisions:**
- GPTQ: `.safetensors` (with note about quantization)
- AWQ: `.safetensors` (with note about quantization)
- PEFT: `.safetensors` (with note about adapter_config.json)
- JAX: `(orbax)` or `.msgpack` - use `(orbax)` to indicate folder structure
- Diffusers: `(diffusers)` or `.safetensors` - use `(diffusers)` to indicate pipeline
- MLX: `.npz,.safetensors`
- Checkpoint: `.ckpt`
- NCNN: `.param,.bin`

---

## QA Pass 5 - Security Level Review

### Security Classifications:
1. **GPTQ**: Safe (safetensors) ✓
2. **AWQ**: Safe (safetensors) ✓
3. **PEFT**: Safe (safetensors) ✓
4. **MLX**: Safe ✓
5. **Diffusers**: Safe (safetensors default) ✓
6. **JAX**: Warning (can use pickle internally per docs) ✓
7. **Checkpoint**: Warning (pickle-based) ✓
8. **NCNN**: Safe (text + binary, no code exec) ✓

**Updated Security Summary (20 formats):**
- Safe: 13 formats
- Warning: 4 formats (PyTorch, TorchScript, JAX, Checkpoint)
- Danger: 1 format (Pickle)
- Deprecated: 2 formats (GGML, TorchScript)

---

## Final Format List for Addition (8 new)

### Ready to Add:
1. ✅ AWQ - Activation-aware quantization
2. ✅ Checkpoint - PyTorch Lightning training state
3. ✅ Diffusers - HuggingFace diffusion pipelines
4. ✅ GPTQ - 4-bit quantization
5. ✅ JAX - JAX/Flax Orbax checkpoints
6. ✅ MLX - Apple Silicon optimized
7. ✅ NCNN - Tencent mobile inference
8. ✅ PEFT - LoRA and adapter weights

### Total after addition: 19 formats (11 current + 8 new)

**Target was 20, we'll have 19.** Close enough for Phase 1!

---

## Next Actions:

1. Add PSF-2.0 license to licenses roster
2. Fix CoreML and Pickle license_id values
3. Add 8 new formats to formats-roster.csv
4. Update formats-log.md
5. Update README.md status
6. Validate all

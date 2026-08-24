# Formats Expansion Research - Version 1

## QA Findings on Current 11 Formats

### Issues Found:
1. **CoreML license**: Listed as `apache-2.0` but coremltools uses **BSD-3-Clause** ❌
2. **Pickle license**: Listed as `apache-2.0` but Python stdlib uses **PSF-2.0** ❌
3. **HDF5 license**: Listed as `bsd-3-clause` ✓ (correct, BSD-style confirmed)

### Corrections Needed:
- CoreML: Change `license_id` from `apache-2.0` → need to add PSF-2.0 or use bsd-3-clause
- Pickle: Change from `apache-2.0` → need to add `psf-2.0` to licenses roster

---

## Proposed 20 NEW Formats (not in current 11)

### Quantization Formats (3):
1. **GPTQ** - GPU post-training quantization (uses safetensors storage)
2. **AWQ** - Activation-aware weight quantization (uses safetensors)
3. **EXL2** - ExLlamaV2 optimized quantization

### ML Frameworks (5):
4. **JAX/Flax** - Functional ML, msgpack format
5. **MXNet** - Apache MXNet model format
6. **PaddlePaddle** - Baidu's framework
7. **ONNX Runtime** - Wait, this is a runtime not format, skip
8. **OpenVINO IR** - Intel intermediate representation
9. **MLX** - Apple Silicon optimized (Metal)

### Specialized/Domain-Specific (4):
10. **Transformers (HF)** - HuggingFace native format
11. **Diffusers** - HuggingFace diffusion models
12. **PEFT/LoRA** - Parameter-efficient fine-tuning adapters
13. **SentencePiece** - Tokenizer model format

### Production/Serving (3):
14. **TorchServe MAR** - PyTorch model archive
15. **MLflow** - Model packaging format
16. **BentoML** - Model serving package format

### Embedded/Hardware (3):
17. **TensorRT Engine** - NVIDIA optimized inference
18. **NNEF** - Neural Network Exchange Format
19. **NCNN** - Tencent mobile framework

### Legacy/Other (2):
20. **Caffe Model** - .caffemodel format
21. **Keras H5** - Wait, HDF5 already covers this
22. **MXNet Params** - .params files
23. **Checkpoint (.ckpt)** - Generic training checkpoint

Let me refine to exactly 20...

---

## REFINED 20 NEW Formats

### Model Weights & Serialization (6):
1. **GPTQ** (quantization method using safetensors)
2. **AWQ** (quantization method using safetensors)
3. **EXL2** (ExLlamaV2 quantization)
4. **JAX/Flax** (msgpack serialization)
5. **MLX** (Apple Silicon / Metal)
6. **Checkpoint** (.ckpt - generic training state)

### Framework-Specific (5):
7. **MXNet** (Apache MXNet params)
8. **PaddlePaddle** (Baidu framework)
9. **Caffe** (.caffemodel)
10. **OpenVINO IR** (Intel intermediate representation)
11. **TensorRT Engine** (.engine - NVIDIA optimized)

### HuggingFace Ecosystem (3):
12. **Transformers (HF)** (model.safetensors + config.json structure)
13. **Diffusers** (diffusion pipeline format)
14. **PEFT/LoRA** (adapter weights)

### Production/Packaging (3):
15. **TorchServe MAR** (.mar model archive)
16. **MLflow Models** (MLmodel format)
17. **BentoML** (bento package)

### Mobile/Embedded (3):
18. **NCNN** (Tencent mobile-optimized)
19. **NNEF** (Khronos Neural Network Exchange Format)
20. **SNPE** (Qualcomm Snapdragon NPU)

---

## Coverage Analysis

### Current 11 Formats Coverage:

**By Use Case:**
- Local inference: GGUF, GGML ✓
- Secure distribution: SafeTensors ✓
- Training: PyTorch ✓
- Cross-framework: ONNX ✓
- Mobile: TFLite, CoreML ✓
- Production: TorchScript, TF SavedModel ✓
- Legacy: Pickle, HDF5 ✓

**Gaps:**
- ❌ No quantization-specific formats (GPTQ, AWQ, EXL2)
- ❌ No HuggingFace ecosystem formats (Transformers, Diffusers, LoRA)
- ❌ No Apple Silicon specific (MLX)
- ❌ No NVIDIA production (TensorRT Engine)
- ❌ No serving/packaging formats (MLflow, BentoML, TorchServe)
- ❌ No other mobile frameworks (NCNN, SNPE)
- ❌ Missing JAX/Flax
- ❌ Missing Chinese frameworks (PaddlePaddle)

### Where People Get Models (2024-2025):

**Top Sources:**
1. **HuggingFace Hub** - Dominates (covered: most formats)
2. **Ollama** - GGUF specialist (covered ✓)
3. **CivitAI** - Diffusion models, LoRA (❌ missing Diffusers, LoRA)
4. **GitHub** - Research releases (covered ✓)
5. **Model Zoos** - ONNX, TensorFlow (covered ✓)
6. **Replicate** - API-served models (not a format)
7. **Together AI** - Mostly GGUF/SafeTensors (covered ✓)

**Model Types:**
- LLMs: GGUF, SafeTensors, PyTorch ✓
- Diffusion (Stable Diffusion, FLUX): SafeTensors, Diffusers ❌
- Vision (YOLO, SAM): ONNX, PyTorch, CoreML ✓
- Adapters (LoRA, QLoRA): PEFT format ❌

### Modern Relevance Score (1-5):

| Format | LLMs | Diffusion | RNNs | Vision | Mobile | Score |
|--------|------|-----------|------|--------|--------|-------|
| **Current 11** |
| GGUF | 5 | 1 | 2 | 1 | 1 | 5 (LLM king) |
| SafeTensors | 5 | 5 | 4 | 5 | 2 | 5 (universal) |
| PyTorch | 5 | 5 | 5 | 5 | 2 | 5 (training) |
| ONNX | 4 | 3 | 4 | 5 | 4 | 4 (cross-platform) |
| TFLite | 2 | 2 | 3 | 4 | 5 | 4 (mobile) |
| CoreML | 3 | 2 | 3 | 4 | 5 | 4 (Apple) |
| TF SavedModel | 3 | 3 | 4 | 4 | 3 | 3 (TF ecosystem) |
| TorchScript | 3 | 3 | 3 | 3 | 2 | 2 (deprecated) |
| HDF5 | 2 | 2 | 3 | 3 | 2 | 3 (Keras legacy) |
| Pickle | 3 | 3 | 3 | 3 | 2 | 2 (legacy danger) |
| GGML | 2 | 1 | 1 | 1 | 1 | 1 (deprecated) |
| **Proposed 20** |
| GPTQ | 5 | 2 | 2 | 2 | 1 | 5 (LLM quant) |
| AWQ | 5 | 2 | 2 | 2 | 1 | 5 (LLM quant) |
| EXL2 | 5 | 1 | 1 | 1 | 1 | 4 (fast LLM) |
| JAX/Flax | 4 | 3 | 3 | 4 | 2 | 4 (research) |
| MLX | 5 | 3 | 3 | 4 | 5 | 5 (Apple Silicon) |
| Checkpoint | 4 | 4 | 4 | 4 | 2 | 4 (training) |
| Diffusers | 1 | 5 | 1 | 2 | 1 | 5 (diffusion) |
| LoRA/PEFT | 5 | 5 | 3 | 4 | 1 | 5 (adapters) |
| TensorRT | 5 | 3 | 3 | 5 | 2 | 5 (NVIDIA prod) |
| NCNN | 2 | 2 | 2 | 4 | 5 | 4 (mobile CN) |

### Recommended Next 9 for Total of 20:

**Priority 1 (Must Have - Modern Essentials):**
1. **LoRA/PEFT** - Adapters are everywhere (CivitAI, HF)
2. **GPTQ** - Major quantization method
3. **AWQ** - Major quantization method
4. **MLX** - Apple Silicon is huge for local inference
5. **Diffusers** - Stable Diffusion ecosystem standard

**Priority 2 (Strong Coverage):**
6. **TensorRT Engine** - NVIDIA production standard
7. **JAX/Flax** - Growing research framework
8. **Checkpoint** - Generic training state (Lightning, etc.)
9. **NCNN** - Mobile/edge in Asia

**Priority 3 (Considered but Lower):**
- EXL2 (niche, ExLlama-specific)
- MXNet (declining popularity)
- OpenVINO IR (Intel-specific)
- BentoML/MLflow (packaging, not formats per se)

---

## Next Steps:

1. **Add missing licenses** to licenses-roster.csv:
   - PSF-2.0 (Python Software Foundation)
   - Need to verify others as we research

2. **Fix current errors**:
   - CoreML: apache-2.0 → bsd-3-clause
   - Pickle: apache-2.0 → psf-2.0

3. **Research Phase 2** - Deep dive on top 9 formats:
   - Specs, licenses, creators, security, where to get

4. **Iterate 5x** on QA with web searches

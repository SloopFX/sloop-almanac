# Formats Expansion - Final Implementation Plan (v3)

## Summary

- Current formats: 11
- Adding: 8 new formats
- Total after: 19 formats
- Fixes: 2 license corrections (CoreML, Pickle)
- New license needed: PSF-2.0

---

## Step 1: Add PSF-2.0 License

```csv
psf-2.0,PSF-2.0,Python Software Foundation License 2.0,PSF-2.0,https://spdx.org/licenses/PSF-2.0.html,permissive,code,false,false,true,true,false
```

**Fields:**
- id: `psf-2.0`
- name: `PSF-2.0`
- full_name: `Python Software Foundation License 2.0`
- spdx_id: `PSF-2.0`
- url: `https://spdx.org/licenses/PSF-2.0.html`
- category: `permissive`
- license_type: `code`
- osi_approved: `false` (it's PSF-specific, not OSI-approved)
- cc_approved: `false`
- dfsg_compatible: `true` (BSD-like, permissive)
- commercial_ok: `true`
- copyleft: `false`

---

## Step 2: Fix Existing Format License IDs

### CoreML
Change: `license_id` from `apache-2.0` → `bsd-3-clause`

### Pickle
Change: `license_id` from `apache-2.0` → `psf-2.0`

---

## Step 3: Add 8 New Formats (Alphabetical Order)

### 1. AWQ
```csv
awq,AWQ,Activation-aware Weight Quantization,.safetensors,https://github.com/mit-han-lab/llm-awq,MIT Han Lab,apache-2.0,LLM 3/4-bit quantization (stores in safetensors),activation-aware|1pct-salient|int3-int4|hardware-friendly,safe,HuggingFace|GitHub,huggingface|github,awq;transformers,true
```

### 2. Checkpoint
```csv
checkpoint,Checkpoint,PyTorch Lightning Checkpoint,.ckpt,https://lightning.ai/docs/pytorch/stable/common/checkpointing_basic.html,Lightning AI,apache-2.0,Training state snapshots (model + optimizer + epoch),full-training-state|pickle-based|sharded-support|resume-training,warning,HuggingFace|GitHub|Weights & Biases,huggingface|github|wandb,pytorch-lightning;torch,true
```

### 3. Diffusers
```csv
diffusers,Diffusers,HuggingFace Diffusers Pipeline,(diffusers),https://github.com/huggingface/diffusers,Hugging Face,apache-2.0,Stable Diffusion and diffusion model pipelines,multi-component|unet-vae-scheduler|pipeline-based|safetensors,safe,HuggingFace|CivitAI,huggingface|civitai,diffusers;transformers,true
```

### 4. GPTQ
```csv
gptq,GPTQ,GPTQ 4-bit Quantization,.safetensors,https://github.com/AutoGPTQ/AutoGPTQ,AutoGPTQ,apache-2.0,LLM 4-bit post-training quantization (stores in safetensors),int4-weights|gpu-optimized|one-shot-quant|safetensors-storage,safe,HuggingFace|GitHub,huggingface|github,auto-gptq;transformers,true
```

### 5. JAX
```csv
jax,JAX,JAX/Flax Orbax Checkpoint,(orbax),https://github.com/google/orbax,Google,apache-2.0,JAX/Flax model checkpoints and serialization,pytree-serialization|orbax-checkpointing|functional-ml|msgpack,warning,HuggingFace|GitHub,huggingface|github,jax;flax;orbax-checkpoint,true
```

### 6. MLX
```csv
mlx,MLX,Apple MLX Format,".npz,.safetensors",https://github.com/ml-explore/mlx,Apple ML Research,mit,Apple Silicon optimized ML (Metal backend),unified-memory|metal-acceleration|lazy-eval|apple-silicon,safe,HuggingFace|GitHub,huggingface|github,mlx;mlx-lm,true
```

### 7. NCNN
```csv
ncnn,NCNN,Tencent NCNN Format,".param,.bin",https://github.com/Tencent/ncnn,Tencent,bsd-3-clause,Mobile inference (Android iOS embedded),text-param|binary-weights|mobile-optimized|cross-platform,safe,GitHub,github,ncnn (C++);ncnn-python,true
```

### 8. PEFT
```csv
peft,PEFT,Parameter-Efficient Fine-Tuning Adapters,.safetensors,https://huggingface.co/docs/peft,Hugging Face,apache-2.0,LoRA and adapter weights (tiny fine-tuned deltas),tiny-size|lora-adapters|safetensors-based|adapter-config,safe,HuggingFace|CivitAI,huggingface|civitai,peft;transformers;diffusers,true
```

---

## Step 4: Complete Updated Formats Roster (19 total, alphabetical)

```csv
id,name,full_name,extension,spec_url,creator,license_id,primary_use,key_features,security_level,where_to_get,hosts_serving,libs_python,stable
awq,AWQ,Activation-aware Weight Quantization,.safetensors,https://github.com/mit-han-lab/llm-awq,MIT Han Lab,apache-2.0,LLM 3/4-bit quantization (stores in safetensors),activation-aware|1pct-salient|int3-int4|hardware-friendly,safe,HuggingFace|GitHub,huggingface|github,awq;transformers,true
checkpoint,Checkpoint,PyTorch Lightning Checkpoint,.ckpt,https://lightning.ai/docs/pytorch/stable/common/checkpointing_basic.html,Lightning AI,apache-2.0,Training state snapshots (model + optimizer + epoch),full-training-state|pickle-based|sharded-support|resume-training,warning,HuggingFace|GitHub|Weights & Biases,huggingface|github|wandb,pytorch-lightning;torch,true
coreml,CoreML,Apple Core ML Format,".mlmodel,.mlpackage",https://developer.apple.com/documentation/coreml,Apple,bsd-3-clause,Apple device (iOS/macOS) inference,on-device|neural-engine|encrypted-models|editable-metadata,safe,Apple ML Models|HuggingFace|GitHub,github|huggingface,coremltools,true
diffusers,Diffusers,HuggingFace Diffusers Pipeline,(diffusers),https://github.com/huggingface/diffusers,Hugging Face,apache-2.0,Stable Diffusion and diffusion model pipelines,multi-component|unet-vae-scheduler|pipeline-based|safetensors,safe,HuggingFace|CivitAI,huggingface|civitai,diffusers;transformers,true
ggml,GGML,GPT-Generated Model Language (legacy),.ggml,https://github.com/ggml-org/ggml,Georgi Gerganov,mit,Legacy quantized inference (superseded by GGUF),quantized|cpu-optimized|c-library|deprecated,safe,HuggingFace (archived)|GitHub (legacy),github,ggml (unmaintained),false
gguf,GGUF,GPT-Generated Unified Format,.gguf,https://github.com/ggerganov/ggml/blob/master/docs/gguf.md,Georgi Gerganov,mit,Local quantized LLM inference,mmap|multi-quant|fast-load,safe,HuggingFace|Ollama|GPT4All,huggingface|ollama|gpt4all,gguf;llama-cpp-python,true
gptq,GPTQ,GPTQ 4-bit Quantization,.safetensors,https://github.com/AutoGPTQ/AutoGPTQ,AutoGPTQ,apache-2.0,LLM 4-bit post-training quantization (stores in safetensors),int4-weights|gpu-optimized|one-shot-quant|safetensors-storage,safe,HuggingFace|GitHub,huggingface|github,auto-gptq;transformers,true
hdf5,HDF5,Hierarchical Data Format 5,".h5,.hdf5",https://www.hdfgroup.org/solutions/hdf5/,HDF Group,bsd-3-clause,Keras model storage and scientific data,hierarchical|compressed|large-arrays|metadata-rich,safe,HuggingFace|Kaggle|Zenodo,kaggle|huggingface|zenodo,h5py;keras;tensorflow,true
jax,JAX,JAX/Flax Orbax Checkpoint,(orbax),https://github.com/google/orbax,Google,apache-2.0,JAX/Flax model checkpoints and serialization,pytree-serialization|orbax-checkpointing|functional-ml|msgpack,warning,HuggingFace|GitHub,huggingface|github,jax;flax;orbax-checkpoint,true
mlx,MLX,Apple MLX Format,".npz,.safetensors",https://github.com/ml-explore/mlx,Apple ML Research,mit,Apple Silicon optimized ML (Metal backend),unified-memory|metal-acceleration|lazy-eval|apple-silicon,safe,HuggingFace|GitHub,huggingface|github,mlx;mlx-lm,true
ncnn,NCNN,Tencent NCNN Format,".param,.bin",https://github.com/Tencent/ncnn,Tencent,bsd-3-clause,Mobile inference (Android iOS embedded),text-param|binary-weights|mobile-optimized|cross-platform,safe,GitHub,github,ncnn (C++);ncnn-python,true
onnx,ONNX,Open Neural Network Exchange,.onnx,https://github.com/onnx/onnx,LFAI & Data Foundation,apache-2.0,Cross-framework model interchange,framework-agnostic|protobuf-based|operator-library|hardware-optimized,safe,HuggingFace|ONNX Model Zoo|GitHub,huggingface|github,onnx;onnxruntime,true
peft,PEFT,Parameter-Efficient Fine-Tuning Adapters,.safetensors,https://huggingface.co/docs/peft,Hugging Face,apache-2.0,LoRA and adapter weights (tiny fine-tuned deltas),tiny-size|lora-adapters|safetensors-based|adapter-config,safe,HuggingFace|CivitAI,huggingface|civitai,peft;transformers;diffusers,true
pickle,Pickle,Python Pickle Serialization,".pkl,.pickle",https://docs.python.org/3/library/pickle.html,Python Software Foundation,psf-2.0,Legacy Python model serialization,python-native|arbitrary-objects|simple-api|code-execution-risk,danger,HuggingFace|GitHub|Kaggle,huggingface|kaggle|github,pickle (stdlib);joblib;dill,true
pytorch,PyTorch,PyTorch Checkpoint Format,".pt,.pth,.bin",https://pytorch.org/docs/stable/generated/torch.save.html,Meta AI,bsd-3-clause,Training checkpoints,flexible|pickle-based,warning,HuggingFace|GitHub,huggingface|github,torch,true
safetensors,SafeTensors,SafeTensors Secure Serialization Format,.safetensors,https://github.com/huggingface/safetensors,Hugging Face,apache-2.0,Secure model distribution,zero-copy|lazy-load|no-exec,safe,HuggingFace|CivitAI,huggingface|civitai,safetensors,true
tf-savedmodel,TF SavedModel,TensorFlow SavedModel Format,.pb,https://www.tensorflow.org/guide/saved_model,Google,apache-2.0,Complete TensorFlow model deployment,protobuf|signatures|full-graph|tf-serving,safe,TensorFlow Hub|HuggingFace|Kaggle,kaggle|huggingface,tensorflow;tf-keras,true
tflite,TFLite,TensorFlow Lite (now LiteRT),.tflite,https://ai.google.dev/edge/litert,Google,apache-2.0,Mobile and edge device inference,flatbuffers|quantized|multi-framework|edge-optimized,safe,TensorFlow Hub|HuggingFace|Kaggle,kaggle|huggingface,tensorflow;tflite-runtime,true
torchscript,TorchScript,PyTorch TorchScript Serialization,".pt,.pth",https://pytorch.org/docs/stable/jit.html,Meta AI,bsd-3-clause,Production deployment (deprecated),static-graph|c++-compatible|optimized|no-python-dep,warning,HuggingFace|GitHub|PyTorch Hub,huggingface|github,torch,false
```

---

## Step 5: Updated Licenses Roster (6 total)

```csv
id,name,full_name,spdx_id,url,category,license_type,osi_approved,cc_approved,dfsg_compatible,commercial_ok,copyleft
apache-2.0,Apache-2.0,Apache License 2.0,Apache-2.0,https://www.apache.org/licenses/LICENSE-2.0,permissive,code,true,false,true,true,false
bsd-3-clause,BSD-3-Clause,BSD 3-Clause License,BSD-3-Clause,https://opensource.org/licenses/BSD-3-Clause,permissive,code,true,false,true,true,false
cc0-1.0,CC0-1.0,Creative Commons Zero v1.0,CC0-1.0,https://creativecommons.org/publicdomain/zero/1.0/,public-domain,data,false,true,true,true,false
gpl-3.0,GPL-3.0,GNU General Public License v3.0,GPL-3.0,https://www.gnu.org/licenses/gpl-3.0.html,copyleft,code,true,false,true,true,true
mit,MIT,MIT License,MIT,https://opensource.org/licenses/MIT,permissive,code,true,false,true,true,false
psf-2.0,PSF-2.0,Python Software Foundation License 2.0,PSF-2.0,https://spdx.org/licenses/PSF-2.0.html,permissive,code,false,false,true,true,false
```

---

## Final Statistics

### By Security Level (19 formats):
- **Safe**: 13 formats (GGUF, SafeTensors, ONNX, TFLite, CoreML, TF SavedModel, HDF5, GGML, GPTQ, AWQ, PEFT, Diffusers, MLX, NCNN)
- **Warning**: 4 formats (PyTorch, TorchScript, JAX, Checkpoint)
- **Danger**: 1 format (Pickle)
- **Deprecated**: 2 formats (GGML, TorchScript)

### By License (19 formats):
- **Apache-2.0**: 9 formats (ONNX, TFLite, TF SavedModel, SafeTensors, GPTQ, AWQ, PEFT, Diffusers, JAX, Checkpoint)
- **MIT**: 3 formats (GGUF, GGML, MLX)
- **BSD-3-Clause**: 5 formats (PyTorch, TorchScript, CoreML, HDF5, NCNN)
- **PSF-2.0**: 1 format (Pickle)

### By Ecosystem Coverage:
- ✅ HuggingFace (SafeTensors, PEFT, Diffusers, GPTQ, AWQ, PyTorch)
- ✅ Apple (CoreML, MLX)
- ✅ Google (TFLite, TF SavedModel, JAX/Flax)
- ✅ Meta (PyTorch, TorchScript)
- ✅ Local LLM (GGUF, GGML)
- ✅ Quantization (GPTQ, AWQ)
- ✅ Adapters (PEFT/LoRA)
- ✅ Diffusion (Diffusers)
- ✅ Mobile Asia (NCNN)
- ✅ Training (Checkpoint, PyTorch)

### By Use Case:
- LLMs: GGUF, SafeTensors, PyTorch, GPTQ, AWQ, PEFT, MLX ✓
- Diffusion: Diffusers, SafeTensors, PEFT ✓
- Mobile: TFLite, CoreML, NCNN, MLX ✓
- Production: ONNX, TF SavedModel, TorchScript ✓
- Training: PyTorch, Checkpoint, JAX ✓
- Adapters: PEFT ✓

---

## Implementation Order

1. ✅ Add PSF-2.0 to licenses-roster.csv
2. ✅ Fix CoreML license_id (apache-2.0 → bsd-3-clause)
3. ✅ Fix Pickle license_id (apache-2.0 → psf-2.0)
4. ✅ Add 8 new formats to formats-roster.csv (keeping alphabetical)
5. ✅ Validate all
6. ✅ Update formats-log.md
7. ✅ Update README.md (5 licenses, 19 formats)
8. ✅ Final validation

Ready to implement!

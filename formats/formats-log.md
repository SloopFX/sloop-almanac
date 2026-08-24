# Formats Change Log

## 2025-10-06 - Initial Bootstrap (Day 0)

Added 3 foundational formats:

### GGUF (GPT-Generated Unified Format)
- **Creator**: Georgi Gerganov
- **License**: MIT
- **Use**: Local quantized LLM inference (llama.cpp ecosystem)
- **Security**: Safe (no code execution)
- **Where**: HuggingFace (library:gguf filter), Ollama, GPT4All

### SafeTensors
- **Creator**: Hugging Face (Nicolas Patry)
- **License**: Apache-2.0
- **Use**: Secure model distribution (HuggingFace standard)
- **Security**: Safe (specifically designed to prevent pickle vulnerabilities)
- **Where**: HuggingFace (increasingly default), CivitAI

### PyTorch
- **Creator**: Meta AI
- **License**: BSD-3-Clause
- **Use**: Training checkpoints, research model distribution
- **Security**: Warning (uses pickle, can execute arbitrary code on load)
- **Where**: HuggingFace (.bin files), GitHub releases, PyTorch Hub

---

All entries validated against `formats-schema.json` ✓
Foreign key check: All license_id values exist in licenses-roster.csv ✓

## 2025-10-06 - Expansion to 11 Formats

Added 8 additional formats covering production deployment, mobile/edge, and legacy ecosystems:

### ONNX (Open Neural Network Exchange)
- **Creator**: LFAI & Data Foundation
- **License**: Apache-2.0
- **Use**: Cross-framework model interchange (PyTorch ↔ TensorFlow ↔ etc.)
- **Security**: Safe
- **Where**: HuggingFace, ONNX Model Zoo, GitHub

### TFLite (TensorFlow Lite / LiteRT)
- **Creator**: Google (rebranded to LiteRT in 2024)
- **License**: Apache-2.0
- **Use**: Mobile and edge device inference (Android, iOS, embedded)
- **Security**: Safe (FlatBuffers format)
- **Where**: TensorFlow Hub, HuggingFace, Kaggle

### TorchScript
- **Creator**: Meta AI
- **License**: BSD-3-Clause
- **Use**: Production deployment (DEPRECATED - use torch.export instead)
- **Security**: Warning
- **Where**: HuggingFace, GitHub, PyTorch Hub
- **Note**: Deprecated in 2024

### CoreML
- **Creator**: Apple
- **License**: Apache-2.0 (coremltools)
- **Use**: Apple device (iOS/macOS) inference with Neural Engine support
- **Security**: Safe
- **Where**: Apple ML Models, HuggingFace, GitHub

### TensorFlow SavedModel
- **Creator**: Google
- **License**: Apache-2.0
- **Use**: Complete TensorFlow model deployment with TF Serving
- **Security**: Safe
- **Where**: TensorFlow Hub, HuggingFace, Kaggle

### GGML
- **Creator**: Georgi Gerganov
- **License**: MIT
- **Use**: Legacy quantized inference (superseded by GGUF in August 2023)
- **Security**: Safe
- **Where**: HuggingFace (archived), GitHub (legacy repos)
- **Note**: No longer supported by llama.cpp

### Pickle
- **Creator**: Python Software Foundation
- **License**: Apache-2.0 (Python stdlib)
- **Use**: Legacy Python model serialization
- **Security**: **DANGER** - Arbitrary code execution on load
- **Where**: HuggingFace, GitHub, Kaggle
- **Warning**: Only load from trusted sources!

### HDF5
- **Creator**: HDF Group
- **License**: BSD-like
- **Use**: Keras model storage and scientific data (hierarchical arrays)
- **Security**: Safe
- **Where**: HuggingFace, Kaggle, Zenodo

---

All 11 entries validated against `formats-schema.json` ✓
Foreign key check: All license_id values exist in licenses-roster.csv ✓

## Coverage Summary

**By Security Level:**
- Safe: 8 formats (GGUF, SafeTensors, ONNX, TFLite, CoreML, TF SavedModel, GGML, HDF5)
- Warning: 2 formats (PyTorch, TorchScript) - pickle-based
- Danger: 1 format (Pickle) - arbitrary code execution

**By Stability:**
- Stable: 9 formats
- Unstable/Deprecated: 2 formats (TorchScript, GGML)

**By License:**
- Apache-2.0: 6 formats
- MIT: 2 formats
- BSD-3-Clause: 3 formats

## Next Steps

Phase 2 expansion targets:
- Add quantization methods (GPTQ, AWQ, EXL2) as separate entries or document as techniques
- Add emerging formats (MLX for Apple Silicon)
- Add container formats (Docker, GGUF+GGML hybrid)
- Document format conversion workflows

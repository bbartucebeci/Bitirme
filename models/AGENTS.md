# `models/` — Knowledge Distillation, Student Architectures & Saved Checkpoints

Holds WP4 compact student neural architectures for FPGA deployment and fine-tuned LoRA teacher weights.

## Subfolders
- `distillation/` — WP4 Teacher -> Compact Student compression pipeline:
  - `student_models.py`: Hardware-friendly architectures (`CompactGRUStudent`, `CompactCausalTCNBlock`, `CompactTCNStudent`) sized for Xilinx/AMD Kria KV260 DSP/BRAM budgets and `< 50 us` target latency.
  - `distill_trainer.py`: Knowledge distillation + INT8 Quantization-Aware Training (`train_student_model`, `evaluate_student`, `load_all_training_data`).
  - `student_gru_fp32.pt`, `student_gru_int8.pt`: Trained student checkpoints (note: `models/distillation/*.pt` is gitignored when oversized/regenerated).
- `lora_sft/` — Saved LoRA fine-tuned weights:
  - `chronos2/` (gitignored heavy weights under `/models/lora_sft/chronos2/`).
  - `timesfm/` (adapter weights across `pri/`, `frequency/`, `pw/`, `aoa/`, `amplitude/`, `multivariate_fixed/`, `multivariate_varying/`, `varying/`).

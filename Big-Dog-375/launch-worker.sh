#!/usr/bin/env bash
set -euo pipefail
: "${RUN_IQ:?Set RUN_IQ to the patched binary}"
: "${TRUNK:?Set TRUNK to qwen4_iq.q4iq}"
: "${PLE:?Set PLE to the original Q8_0 PLE shard}"
: "${DFLASH:?Set DFLASH to dflash2_q4.q4iq}"
: "${EXPERT_PROFILE:?Set EXPERT_PROFILE to expert_profile_q4ep.bin}"

export CUDA_CACHE_DISABLE=1 QWEN4_CPU_THREADS=8 BIGDOG_HOST_EXPERTS=duplex
export BIGDOG_SWAPS=192 QWEN4_GPU_COLD_PCT=75 QWEN4_GPU_UVA_MIN=2

exec "$RUN_IQ" --model "$TRUNK" --ple-gguf "$PLE" --ple-io direct \
  --dflash "$DFLASH" --expert-profile "$EXPERT_PROFILE" --max-seq 32768 \
  --kv int8 --serve-stdin --allow-sampling --vram-reserve-mb 650 \
  --ple-direct-cache 131072 --prefix-cache-slots 2

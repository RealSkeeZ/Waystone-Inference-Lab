# Big Dog on an RTX 4070

On December 26, 2026, Qwen4-35B-A3B GSQ-RCO IQ3_XXS reached **375.23 generated tokens per second** on the fastest eligible decode step of an offline sales reconciliation task. The PC used a Ryzen 7 7700X, an RTX 4070 with 12 GB VRAM, and 32 GB of installed system RAM.

Take 4 finished in **7.2 seconds** and passed **8/8 checks**. The peak step generated 1,612 tokens, including 1,008 reasoning tokens. The runner reported 4,290.72 ms of decode time and 5,035.99 ms of wall time for that step, with 1,024 cached prompt tokens and 1,546 reprefill tokens. The peak measures a single decode step. Whole-job time measures the full sequence of model turns and file operations.

All ten takes finished and passed all eight checks each. The per-take peak ranged from 347.79 to 375.23 tok/s, with a median of 368.12. Median whole-job time was 7.7 seconds. An independent monitor recorded networking disabled and zero IPv4 or IPv6 default routes during the session. The per-step timing table includes steps below the speed cutoff. The overlay scores the fastest step with at least 200 generated tokens.

- [All ten takes](all-takes.csv)
- [Per-step timing and token counts](steps.csv)
- [Exact task prompt and synthetic inputs](fixture/)
- [Expected summary output](fixture/expected-summary.json)

## Hardware and software

| Item | Recorded value |
|---|---|
| GPU | GeForce RTX 4070, 12 GB, 12,282 MiB reported |
| CPU | AMD Ryzen 7 7700X, 8 cores / 16 threads |
| Memory | 32 GB installed. Configured transfer rate was not captured in the filmed run receipts. |
| OS and kernel | Ubuntu 24.04.5 LTS x86-64, Linux 7.0.0-56-generic (same-machine inspection) |
| Driver and CUDA | NVIDIA 620.73.04, driver-reported CUDA 13.5 (same-machine inspection). The pinned engine was built with nvcc 12.9.86 and linked with libcublas.so.12. |
| Network | INTERNET OFF for all ten takes, confirmed separately with networking and route checks. |

## Native runner settings

Use the [pinned qwen4_fast source](https://github.com/chenwainuo/qwen4_fast/tree/647a9a616fe119fe7f925e8bbd88ac7c405d5cf4) with the [host-pool patch](host-pool.patch) and its [license](LICENSE). The [original build reference](compile-reference.sh) targets CUDA sm_89 with C++17, `-O3`, and `--use_fast_math`. It assumes a staged toolchain and libraries in the lab directory layout. The tested service launched a single worker under bubblewrap, with read-only model assets and no network access.

Use the [pinned IQ3_XXS assets](https://huggingface.co/chenwainuo/Qwen4-35B-A3B-qwen4_fast/tree/19470ce0e2f23c891123b288879d9396980a437e/iq3_xxs) and the [original IQ3_XXS PLE companion shard](https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF/tree/59927ab1c064e8e822557d052bc92023ec7e26c3/ngram). The launch below transcribes the native worker invocation with asset paths represented by shell variables. DFlash2 tree speculation was enabled through its default. GPU clocks and power settings stayed at their existing values.

```bash
CUDA_CACHE_DISABLE=1 \
QWEN4_CPU_THREADS=8 \
BIGDOG_HOST_EXPERTS=duplex \
BIGDOG_SWAPS=192 \
QWEN4_GPU_COLD_PCT=75 \
QWEN4_GPU_UVA_MIN=2 \
"$RUN_IQ" --model "$TRUNK" --ple-gguf "$PLE" --ple-io direct \
  --dflash "$DFLASH" --expert-profile "$EXPERT_PROFILE" \
  --max-seq 32768 --kv int8 --serve-stdin --allow-sampling \
  --vram-reserve-mb 650 --ple-direct-cache 131072 --prefix-cache-slots 2
```

| Artifact | SHA-256 recorded in lab manifest |
|---|---|
| Packed trunk | `6e264dfdf96fd8486e46be767340aece189225e4cbec0c2c1e214ecc32d44215` |
| Original PLE shard | `537fac733dd303202d4d13e517fd27eb0726b4e6452a45ae6540fa5db067ba0e` |
| DFlash2 Q4 draft | `315ed661c82d1be9ca05885bb631689ac075f2e732137939a26d355168d4d208` |
| Expert profile | `0d511b8a70d248bbc5f96c523902d926d18b1b21037bef8e37a4bfd8f496d9ed` |
| Patched run-iq | `737387b11035960739ba38a65fee0f67a8b53796fe02847a0b8615175d8c1971` |

The native engine has no `-ngl`, batch-size, or flash-attention switch in this launch. Expert placement uses the duplex host pool and the pinned expert profile. The native CUDA engine selects its prefill and attention paths internally. Temperature, top-p, top-k and seed belong to the request, outside the worker command. The filmed adapter defaults to temperature 0.0, top-p 1.0 and top-k 0, and draws a seed when a request omits one. The per-turn seeds were not recorded.

## Build and run

From this experiment directory, with CUDA Toolkit 12.9, a compatible host compiler, and zlib development files installed:

```bash
experiment="$PWD"
git clone https://github.com/chenwainuo/qwen4_fast.git
cd qwen4_fast
git checkout 647a9a616fe119fe7f925e8bbd88ac7c405d5cf4
git apply --check "$experiment/host-pool.patch"
git apply "$experiment/host-pool.patch"
CUDA_HOME="${CUDA_HOME:-/usr/local/cuda-12.9}"
"$CUDA_HOME/bin/nvcc" -O3 -std=c++17 -Icsrc -I"$CUDA_HOME/include" \
  --use_fast_math -gencode arch=compute_89,code=sm_89 -Xptxas=-v \
  csrc/engine_iq.cu -L"$CUDA_HOME/lib64" -l:libcublas.so.12 -l:libz.so.1 \
  -o run-iq
export RUN_IQ="$PWD/run-iq"
export LD_LIBRARY_PATH="$CUDA_HOME/lib64${LD_LIBRARY_PATH:+:$LD_LIBRARY_PATH}"
```

Set `TRUNK` to the downloaded `qwen4_iq.q4iq`, `DFLASH` to `dflash2_q4.q4iq`, and `EXPERT_PROFILE` to `expert_profile_q4ep.bin`. Set `PLE` to `Qwen4-35B-A3B-ngram-Q8_0.gguf` from the linked original revision. The filmed machine stored that same file under the local name `Qwen4-35B-A3B-GSQ-RCO-IQ3_XXS-00002-of-00002.gguf`. Use absolute paths and a filesystem that supports direct I/O for PLE. Obtain `tokenizer-compat/tokenizer.json` and `tokenizer-compat/chat_template.jinja` from the same pinned qwen4_fast asset revision. Set `TOKENIZER_DIR` to that directory and export the four asset path variables before launching.

With Python packages `tokenizers` and `jinja2` available, start the upstream loopback adapter from the checked-out source:

```bash
python3 tools/serve.py --host 127.0.0.1 --port 18385 \
  --engine-cmd "bash $(printf '%q' "$experiment/launch-worker.sh")" \
  --tokenizer "$TOKENIZER_DIR" --track iq3_xxs --mode hybrid \
  --max-seq 32768 --kv int8 --model-id Qwen4-IQ3_XXS \
  --allow-sampling --default-temp 0 --default-top-p 1 --default-top-k 0
```

In a second terminal, from the experiment directory:

```bash
python3 benchmark.py ./my-run --takes 10
python3 grade.py ./my-run/take-01/summary.json
```

The harness uses the exact synthetic task and the original eight grading criteria, makes one warmup request, and runs up to 40 tool turns per take. The portable adapter and tool schemas differ from the filmed Waystone adapter, so tokenization, cache hits and speed can differ. Use `--seed 42` for a repeatable request configuration if desired. The published timing tables contain the original run data. The harness and grader were checked with a local mock endpoint. A fresh GPU run from these public build instructions is pending.

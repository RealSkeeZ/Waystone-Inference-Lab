# Operation Infinity Gauntlet

## From 59 to 97 tokens/second on a 12 GB RTX 4070

**Date:** December 7, 2026 (Eastern time) | **Operator:** Neon | **Machine:** Ryzen 7 7700X, Windows 11, 32 GB installed RAM (31.16 GiB reported), RTX 4070 (12,282 MiB reported VRAM).

We wanted to see whether a very recent compressed Qwen4-35B-A3B model could run usefully on a normal gaming PC. Rather than accepting the first working configuration, we varied the runtime settings, recorded hardware measurements and kept the unsuccessful runs.

This is an initial public summary of the local lab's reports. The original raw logs and test harnesses are not included in this package; no claim of independent reproduction is made.

## What worked

| Metric | Stock L0 | Optimized L7 |
|---|---:|---:|
| First-turn decode (tokens/s) | 59.13 | 97.43 |
| Warm second-turn decode (tokens/s) | 58.01 | 97.93 |
| Minimum free system RAM (GiB) | 7.22 | 12.14 |
| Minimum free VRAM (MiB) | 1973 | 1229 |
| Peak GPU temperature (°C) | 63.8 | 58.1 |
| Startup (s) | 6.84 | 22.20 |

The improvement in decode throughput was 64.8% and 68.8% on the two measured turns. Startup became slower and free VRAM decreased; the optimized configuration was a trade-off, not a win on every metric. Decode includes generated reasoning tokens, not only visible answer text. The optimized first turn generated 2731 tokens in 29.819 seconds total; first visible text arrived at 17.602 seconds. Warm turn: 929 generated tokens, 10.804 seconds total, first visible text at 7.686 seconds. Different output lengths complicate end-to-end latency comparisons.

## Model and runtime

- Model: `Qwen4-35B-A3B-GSQ-RCO-IQ3_XXS`, by [ISTA-DASLab](https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF), model revision `59927ab1c064e8e822557d052bc92023ec7e26c3`.
- Runtime: [llama.cpp build b12977](https://github.com/ggml-org/llama.cpp/releases/tag/b12977), CUDA 12.4 Windows x64, commit `1579b0254` as recorded in the lab.
- Main GGUF: 15,537,914,144 bytes. Companion Q8_0 n-gram shard: 21,760,487,616 bytes. Both together occupy about 37.30 GB on disk, not 15.54 GB. The lab's verbose log reports the companion table mapped on CPU with lazy reads and prefetch; this does not mean the entire model resides in 12 GB of VRAM or that the mapped file uses no physical memory.
- [Download provenance and SHA-256 values](provenance.json). These are recorded local manifest values; this publication did not re-download the files or independently inspect their licenses. Obtain them from the upstream sources and follow their terms.

## Reproduction recipe (Windows PowerShell)

Download both matching GGUF files and the two runtime archives from the provenance manifest. Extract the runtime and CUDA dependencies to the same runtime directory. Keep the two GGUF files together, using the exact local names in the manifest (the n-gram download is renamed to the second shard filename). Change the example paths below to your actual locations. No files need to be downloaded from this repository.

Close GPU-heavy applications yourself before testing; do not terminate another application or service automatically. The original launcher required at least 13.5 GiB available system RAM and 9000 MiB free VRAM, an idle Ollama instance and a GPU temperature no greater than 80°C before launch. These are lab preflight thresholds, not universal safety guarantees. Monitor your system and stop if it becomes unstable. Use a dedicated free port, localhost only, and stop the test server before changing profiles. This command is a path-portable transcription of the tested L7 command; it has not been rerun from this publication package and does not implement the original ongoing telemetry guard.

```powershell
$server = 'C:\AI\runtime\llama-server.exe'
$model = 'C:\AI\models\Qwen4-35B-A3B-GSQ-RCO-IQ3_XXS-00001-of-00002.gguf'
& $server -m $model --host 127.0.0.1 --port 18385 --no-webui --offline `
  --log-verbosity 4 -c 8192 -np 1 -t 8 -b 2048 -ub 512 `
  --load-mode none --lazy-mode on --cache-type-k f16 --cache-type-v f16 `
  --flash-attn on --ctx-checkpoints 32 --jinja --reasoning on `
  --reasoning-budget 1536 --alias Qwen4-IQ3_XXS -ngl auto --fit on `
  --fit-target 1536 --moe-cache-mib 2048 --spec-type draft-mtp --spec-draft-n-max 1
```

For the stock comparison, use `--load-mode auto`, `--fit-target 2048`, and omit the `--moe-cache-mib`, `--spec-type` and `--spec-draft-n-max` options. The original two-turn ladder used temperature 0, seed 42, a 192-token first prompt and a warm follow-up whose total prompt length varied (1149–1424 tokens). The first question asked the model to interpret a prior small-model experiment; the follow-up requested a five-bullet failure-mode checklist. Exact original harness and prompts are not yet included, so the command allows configuration reproduction, not exact benchmark replication. Measure server-reported decode, prefill, startup, visible first-token latency, output length, and RAM/VRAM separately. The selected build may support flags that other builds do not.

### Context profiles

| Configured context | Actual prompt tokens | KV cache | Decode (t/s) | Prefill (t/s) | Reported prefill/first-token time (s) | Minimum free RAM (GiB) | Minimum free VRAM (MiB) |
|---|---:|---|---:|---:|---:|---:|---:|
| 16384 | 11892 | f16 | 95.91 | 993.4 | 12.0 | 12.32 | 1185 |
| 32768 | 25552 | f16 | 92.92 | 1023.5 | 25.0 | 11.76 | 1207 |
| 32768 | 25552 | q8_0 | 85.70 | 1047.4 | 24.4 | 12.13 | 1189 |
| 65536 | 49008 | q8_0 | 74.26 | 1029.7 | 47.6 | 11.39 | 1289 |

Change `-c` and both KV cache flags together for the intended profile. These long-context runs used the L7 optimization core and a different synthetic retrieval workload, with a 1024-token reasoning budget in the context harness. They are not equivalent to the short ladder benchmark. The 64K setting was tested with 49,008 input tokens, not a full 65,536-token input. Each context case passed the specific needle and wrong-project checks. This is not a general long-context accuracy guarantee.

## What did not work

- Three speculative draft tokens without the expert cache reduced first-turn speed to 46.55 tokens/s, versus 58.53 in the prior lazy-load configuration. The result does not isolate the effects of cache and draft length in every combination.
- A 1024 MiB fit target with caching and MTP-1 left only 677 MiB free VRAM in L5; L7 deliberately retained more margin.
- Increasing the expert cache from 2048 to 3072 MiB gave little speed benefit and reduced free system RAM by about 1 GiB.
- At 32K, q8_0 KV reduced decode from 92.92 to 85.70 tokens/s; it was useful for fitting the tested 64K configuration.
- The first 16K prompt attempt exceeded the context limit and returned HTTP 400; the fixture estimator was corrected.
- The optimized run had longer startup; storage cache warmth and cold-boot disk/page-fault cost remain unmeasured. GPU temperatures and memory readings are observed samples, not universal limits.

## Quality observations and limits

On a separate matched pair of prompt-instruction configurations at 16K, both passed five bounded adversarial evidence cases (including two wrong-project controls); one automated check missed a valid abstention and required manual review. Three isolated file-tool cases passed both automated and human checks. A fourth generated HTML task passed automated checks but had a real semantic error found by human review. These tests were not independent, broad quality benchmarks and do not establish zero quality loss from quantization or universal frontier-model parity. No comparison against full-precision Qwen4 was performed here.

The original report records no hardware guard trips across the 15 completed run groups. It also notes that OS-mapped disk reads may not appear in the process's conventional I/O counters, and the model shard may have been warm in Windows standby cache. There was no cold-boot comparison.

## Data and attribution

[Runtime ladder CSV](runtime-ladder.csv) transcribes the original report, rounded as reported. [Context CSV](context-scaling.csv) likewise transcribes the original context table. These are summaries, not raw telemetry. Credit to the Qwen team, ISTA-DASLab for GSQ-RCO quantization, llama.cpp contributors for the runtime, and Neon for the local tuning work. We welcome independent reports with exact environment and workload details, especially on comparable 12 GB GPUs.

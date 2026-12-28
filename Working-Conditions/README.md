# He had terrible working conditions

We asked a tiny AI model (Liquid LFM2.5 1.2B) to find a folder's number in a list of 17. Same model, same folders, no retraining. We only changed how each line was written.

| How each line looks | Right answers, out of 85 |
|---|---|
| `06 Daily Steps (Web)` | 25 (29%) |
| `Folder ID: 06 => Daily Steps (Web)` | 43 (51%) |
| `Daily Steps (Web) 06` | 65 (76%) |
| `Daily Steps (Web) => Folder ID: 06` | **71 (84%)** |

That's five made-up lists of 17, set before the first run. Each was run 10 times and the table shows the most common total. By list, lowest to highest:

| List | Number first | Number last and labeled |
|---|---|---|
| 1 look-alike apps | 4 to 5 | 15 to 16 |
| 2 all different names | 3 to 4 | 17 |
| 3 many versions of the same app | 3 to 4 | 12 |
| 4 office folders | 5 to 7 | 12 to 13 |
| 5 game projects | 4 to 5 | 15 |

The video's "4 out of 17" and "15 out of 17" are the most common scores on our own private folder list, December 28, 2026. We kept those names private. List 1 is built like it.

What this doesn't show: whether other models act the same way, or longer lists. Lists 3 and 4 show it still struggles when names are nearly identical.

## Try it
1. Get `LFM2.5-1.2B-Instruct-Q4_K_M.gguf` from https://huggingface.co/LiquidAI/LFM2.5-1.2B-Instruct-GGUF
2. `llama-server -m LFM2.5-1.2B-Instruct-Q4_K_M.gguf -c 32768 -np 4 -ngl 99 --port 18977 --jinja`
3. `python3 test.py`

Every answer from our run is in `results.json`. We used llama.cpp build 13597. If you get something different, open an issue.

**Correction, December 28, 2026:** this page first said the run above used an RTX 4070. It actually ran on the processor. We ran the same test again on the RTX 4070, and the result held:

| How each line looks | Processor | RTX 4070 |
|---|---|---|
| Number first | 25 of 85 | 26 of 85 |
| Label, number first | 43 of 85 | 43 of 85 |
| Number last | 65 of 85 | 65 of 85 |
| Number last and labeled | 71 of 85 | 73 of 85 |

The graphics card answers are in `results-gpu.json`.

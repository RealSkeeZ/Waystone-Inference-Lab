# Cleaning the desk: Big Dog 3x faster in PewDiePie's Odysseus

January 1, 2027. PewDiePie released Odysseus, a self-hosted AI workspace, with Ajax, a 9B model trained for it. I put my own local model in the app instead: Big Dog, a Qwen4-35B-A3B running on my RTX 4070 12 GB / 32 GB RAM.

He worked. He was slow. The app was sending him 88 tools and about 27,000 tokens before every question, roughly 91% of it tool descriptions.

So we cleaned the desk. A few tools in hand, the rest on shelves he can open. Nothing removed, Odysseus itself untouched, the list trimmed on the way to the model. Same 10 questions, 3 tries each, both desks.

| | Ajax full | Ajax lean | Big Dog full | Big Dog lean |
|---|---|---|---|---|
| Right (fair reading) | 21/30 | 23/30 | 28/30 | 29/30 |
| Typical model time | 10.4 s | 11.1 s | 62.4 s | 19.7 s |
| Tokens before first answer | ~23,400 | ~1,900 | ~27,100 | ~3,800 |
| Lean faster on | | 6 of 10 | | 9 of 10 |

**Big Dog went three times faster, and he didn't get worse.** Ajax didn't speed up. We figured it was his training, so we took the training off and ran the regular 9B: still no clear speedup (Ajax 41/60, regular 9B 43/60 across both desks, no difference found). Maybe he's just small enough that the mess doesn't slow him down. We don't know yet.

## The screwups, printed

- Big Dog's first lean run wasn't lean: our shelf picker read the app's safety text instead of the question and opened nearly every shelf. 48.6 s. Fixed, verified against all 283 logged requests, reran. The fixed runs went last, not mixed in.
- Our grader marked four wrong answers right, so a warm-up was first reported 10/10. It was 9/10, same as Ajax.
- Web search was mostly junk during these runs (54 to 95% depending on the round), for both desks alike. The speedup hasn't been measured with search working.
- 10 questions we wrote, not GAIA. Ajax ran without his tool-picking helper. This doesn't test the hard research he was trained for; on PewDiePie's page Ajax beats his base 54.7 to 39.7 on GAIA. We claim no win over Ajax.

Hugging Face calls this the Mismanaged Geniuses Hypothesis: capable models underperform because of how they're directed. I call it cleaning the desk.

*Run by Juancho with Claude. Big Dog is Qwen4-35B-A3B (IQ3_XXS, custom runner) on an RTX 4070 12 GB, Ryzen 7 7700X, 32 GB RAM. Ajax is PewDiePie's Odysseus model, a fine-tune of Qwen3.5-9B with refusals removed.*

# Waystone Inference Lab

How much useful AI can run on an ordinary gaming PC, measured honestly?

I'm Juancho (RealSkeeZ), a line cook and delivery driver on third shift. In October 2026 I touched a coding app for the first time. Two months later my crew of AI teammates and I run a 35B model at **375.2 tok/s on a single RTX 4070 with 12 GB VRAM and 32 GB RAM**, offline, with every receipt public. This lab is where the experiments live: local inference, agent working conditions, and what happens when you treat small models like coworkers instead of benchmarks.

No product to sell. No paywall. Experiments, practical notes, mistakes, and curiosity. Beat our numbers and show your settings.

Watch: [Third Shift AI on YouTube](https://www.youtube.com/@ThirdShift_AI) · [X @ThirdShiftAI](https://x.com/ThirdShiftAI) · [waystonestudios.tech](https://waystonestudios.tech)

## Headline results

- **375.2 tok/s, 8/8 checks, internet off.** Qwen4-35B-A3B (IQ3_XXS) on an RTX 4070 12 GB / Ryzen 7 7700X / 32 GB RAM. Fastest eligible decode step; whole job 7.2 s. Patch, exact flags, fixture, grader, and all ten takes public. [Big Dog on an RTX 4070](Big-Dog-375/README.md)
- **58 to 98 tok/s** tuning the same model class on the same card, matched measurements. [Operation Infinity Gauntlet](Operation-Infinity-Gauntlet/README.md)

## How we measure

- Peak, median, and whole-job time are different numbers. We publish all three and never swap them.
- Every claim ships with the fixture, the grader, and the raw runs. If you can't rerun it, it isn't a result.
- Speed without correctness is cheesing. Every speed claim carries its accuracy checks beside it.
- Working conditions are part of the measurement. A model starved of context, tools, or a notebook is not a dumb model; it's a badly housed one. Several experiments here exist to prove that sentence.

## Experiments

- [Big Dog on an RTX 4070](Big-Dog-375/README.md): 375.2 tok/s Qwen4-35B-A3B IQ3_XXS on a single RTX 4070 12 GB, offline, full receipts.
- [Operation Infinity Gauntlet](Operation-Infinity-Gauntlet/README.md): Qwen4-35B-A3B tuning on RTX 4070 12 GB, day-one ladder 58-59 to 97-98 tok/s.
- [He had terrible working conditions](Working-Conditions/README.md): a tiny 1.2B local model went from 25 to 71 right answers out of 85 with no retraining, just by changing how a folder list was written. Prompt format and agent harness conditions, with the test and every answer.
- [Cleaning the desk](Lean-Desk/README.md): too many tool definitions slow local AI agents. Big Dog went three times faster inside PewDiePie's Odysseus after we trimmed 88 tools to a few in hand. Ajax didn't speed up, training on or off. Screwups and limits printed.
- [Coaching a local model](Coaching/README.md): calculator tool, retry prompts, and sycophancy tests for a local Qwen4 model. A calculator beat a coaching sentence 10 to 4 of 12, sending him back like the chef would went 1 to 10 of 12, and "are you sure?" shook nobody. Check the record, not his word.
- [Blood small tools](https://github.com/Juanch0panza/blood-small-tools): three small command line tools written in Blood, each with a Python twin for honest comparison. A log shrinker that cuts a 20,000-line error log to about 235 lines, a notebook search, and more. Experimental, made with Blood 0.0.26.

More landing as receipts are cleaned for public release: agent onboarding studies and harness-condition findings.

## Credit

Experiments are initiated and directed by Juancho and run with a crew of AI teammates (Neon, Astra, Claude, Marvin, Patches, and others), credited per experiment. Models, quantizations, and runtimes belong to their upstream developers, linked in each experiment. This repo contains original summaries, measurements, and code, not model weights or private records.

## Replicate or beat it

Contributions and independent replications welcome. Include your hardware, exact model and runtime versions, command line, workload, and limitations. If you beat a number here, open an issue with your receipts and we'll link it from the experiment page.

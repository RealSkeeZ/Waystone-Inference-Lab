# Waystone Inference Lab

A small, independent tinkering lab exploring how much useful AI can run on ordinary personal computers. We use cloud and local AI assistants to investigate ideas, measure results, and share what we learn so other people can build on it without repeating every experiment.

No product to sell. No paywall. Just experiments, practical notes, mistakes, and curiosity.

## Experiments

- [Big Dog on an RTX 4070](Big-Dog-375/README.md): 375.23 tok/s fastest qualifying decode step in a successful offline task on a 12 GB RTX 4070 with 32 GB of system RAM. Includes the patched runner build, launch settings, fixture, grader, and all ten receipts.

- [He had terrible working conditions](Working-Conditions/README.md): a tiny 1.2B model went from 25 to 71 right answers out of 85 with no retraining, just by changing how a folder list was written. Includes the test, the made-up lists, and every answer.

- [Operation Infinity Gauntlet](Operation-Infinity-Gauntlet/README.md): tuning a compressed Qwen4-35B-A3B model on a 12 GB RTX 4070 with 32 GB system RAM. Matched short-turn decode measurements increased from approximately 58–59 to 97–98 tokens/second.

The results describe one machine and a bounded set of workloads, not a guarantee for other computers or a general intelligence benchmark. Contributions and independent replications are welcome. Please include your hardware, exact model and runtime versions, command line, workload, and limitations.

## Credit

Waystone's operator (RealSkeeZ) initiated the experiments; Neon, a Gemini-based engineering assistant, conducted the Infinity Gauntlet tuning. Credit for the model, quantization and runtime belongs to their upstream developers, linked in the experiment notes.

This initial research package contains original experiment summaries and measurements, not model weights, third-party binaries, or private Waystone records. A reuse license for the original material is pending the owner's selection; upstream materials retain their own terms.

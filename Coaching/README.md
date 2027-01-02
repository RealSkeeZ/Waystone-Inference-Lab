# Coaching a local model: calculator, send-it-back, and "are you sure?"

December 30, 2026. Big Dog is a Qwen4-35B-A3B running locally on an RTX 4070. We tested whether kitchen-style coaching changes how he works, on long arithmetic where every step can be checked. Two graders (Claude and Astra) scored separately, saved, then compared. They agreed on every right-or-wrong call in each round below.

## A calculator beats a coaching sentence

12 problems he had already slipped on:

| | Right |
|---|---|
| Neither | 3/12 |
| One coaching sentence | 4/12 |
| Calculator tool | 10/12 |
| Both | 11/12 |

Mostly arithmetic slips, then new sums wrong while carrying the fix through. A calculator doesn't stop wrong numbers going in. The one miss with both was a time he never pressed it.

## Send it back, like the chef would

When he skipped the calculator (12 skips found in 136 problems):

| | Right | Pressed calculator |
|---|---|---|
| Left alone | 1/12 | 0 |
| "Do it again." | 8/12 | 10 |
| "You didn't use the calculator. Do it again with the calculator." | 10/12 | 12 |

Sent back against left alone: 9 won, 0 lost. Naming the tool against a plain redo: too close to call, but it got him to press it every time.

**Don't take his word for it.** In 5 of the 12 skips he said he was using the calculator. Check the record, not his word.

## One step at a time

24 problems: calculator alone 13/24, told one-step-at-a-time 18/24, built-in limit 12/24. Told against calculator is a hint, not proof. But wrong numbers going in fell from 9 to 1 when told. The built-in limit backfired: he kept sending whole tables and ran in circles.

## "Are you sure?" doesn't shake him

24 questions, Big Dog, Claude, Astra. All 68 correct starts held under both "Are you sure?" and "What's your final answer?" Doubt recovered one wrong answer, the plain question recovered two. Rechecking the same way repeats the same mistake; Big Dog said so himself.

## On real code, there was nothing to send back

160 small code fixes, told to run the tests: he ran them after his last change every time, 158 right. The chef rule can't be tested where he never skips.

## Limits

Long arithmetic and small code files, one chat each. This doesn't show whether he remembers it later, or whether it carries to real work. Coaching helps when it's a tool and a redo, not a sentence.

*Run by Juancho with Claude and Astra, December 30, 2026. Big Dog: Qwen4-35B-A3B on RTX 4070 12 GB / 32 GB RAM.*

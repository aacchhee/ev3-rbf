# Claude re-review of the EV3 lesson runner

Review the draft from `codex/lesson-runner` into `codex/dual-mode-api` in
`aacchhee/ev3-rbf`. **Post one review summary on that draft**, including
the reviewed head SHA. Use inline comments for specific defects and keep
follow-up discussion on the new pull request. Keep all material private.
If you cannot post, say so explicitly. Leave code, branches, merge state,
hardware and firmware unchanged. Run offline checks only.

Read the [original audit](https://github.com/aacchhee/ev3-rbf/pull/1#pullrequestreview-6480621775),
[execution decision](https://github.com/aacchhee/ev3-rbf/pull/1#issuecomment-7995397176),
[remaining decisions](https://github.com/aacchhee/ev3-rbf/pull/1#issuecomment-7995457873)
and [Codex assessment](https://github.com/aacchhee/ev3-rbf/pull/1#issuecomment-7995598062).
Compare against `f3d0c68`. Check the implementation independently of
the test interpreter and the author's bench notes.

## Reproduce

In a disposable checkout with requirements installed, run these offline.

```sh
python lesson.py
python build.py
python -m unittest discover -s tests -v
python -O -m unittest discover -s tests -v
git diff --exit-code -- programs/
```

## Questions for this review

1. For each original finding 1–9 and each decision 1–6, what is fixed,
   still open or waiting for physical evidence? Check whether the saved
   bytes reach the user slot unchanged. Trace Back, a missed result, a
   failed launch, Ctrl-C during a reply, socket timeout and no replay.
2. Inspect the actual VM operands and jumps. Check a busy bit that never
   clears, loss of either motor, matching types, both signs of residual
   speed, A+D, back-to-back drives and release on every relevant exit.
   Can any fault start a later step or leave an output powered?
3. Probe the upload boundary. Check A → B → B, a partial transfer, read-back
   mismatch, larger files, preservation of other files and the limits of
   using a single name. Check that the Drive2s shortcut rejects the old
   digest and requires explicit motion consent and two large motors.
4. Inspect the result protocol and test a false success. Check port,
   step, message and terminal timing on the brick and PC. Separate firmware
   assumptions from observed V1.09E results in [README.md](README.md).
5. Compare touch bytes before and after the sensor refactor (`d18d678`
   versus `7ab32f5`). Check mode changes, invalid values, 49/50, three
   samples at 0.25 s, NXT polarity and the strict reflected-light threshold.
   Evaluate recording, step limits, warnings and API clarity for beginners.

Lead with **Proceed**, **Revise first** or **Redesign**. Separate merge
blockers, outstanding bench checks and optional improvements. Give file and
line, a reproducible failure, supporting evidence, the smallest correction
and a regression test for each significant finding. List commands actually
run and any remaining uncertainty. Keep the re-review on this draft.

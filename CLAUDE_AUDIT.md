# Focused re-review of the EV3 stop and brake fixes

Review the draft from `codex/braking-and-cancellation` into
`codex/lesson-runner` in `aacchhee/ev3-rbf`. Compare with `997898f`.
**Post your review on this new draft** with the head SHA. Keep follow-up
discussion in this private repo. Use offline checks only. Leave code,
branches, merge state, hardware and firmware unchanged.

Read [the PR #2 audit](https://github.com/aacchhee/ev3-rbf/pull/2#pullrequestreview-6481223341)
and [the response](https://github.com/aacchhee/ev3-rbf/pull/2#issuecomment-7996821711).
Focus on the two remaining blockers and regressions in this diff.

1. **Cancellation.** Trace two Ctrl-C events in one Bluetooth reply and
   across monitor, guarded stop and idle confirmation. Inspect the actual
   direct command, including branch offsets, a slot that has already stopped,
   a missing or wrong signature, startup, invalid results and a lost reply.
   Can this stop an unrelated program, miss a requested stop, replay an
   uncertain command or leave the signal handler installed?
2. **Final brake.** Check both configured outputs, signed readings, timer and
   local alignment. Trace immediate zero, one motor still moving, 300 ms
   with nonzero readings, a trailing step, consecutive drives, loss and
   deadline faults. Check that release precedes result publication and
   faults bypass settling. Verify the rebuilt Drive2s reference and digest.
3. **Evidence.** Revisit the four surviving mutations. Compare the
   timestamped bench log on the PR with the claims. Separate software
   SIGINT from physical keys, and reported speed from wheel resistance and
   stopping distance. Identify only checks still needed for merge.

In a disposable checkout with requirements installed, run these checks.

```sh
python lesson.py
python build.py
python -m unittest discover -s tests -v
python -O -m unittest discover -s tests -v
git diff --exit-code -- programs/
```

Give a verdict for A and B, the commands you ran and any remaining bench
requirements. For each blocking defect cite the file and line, a reproducible
case, the smallest fix and a test. Use one summary and inline findings as
needed. Leave hardware checks to the operator.

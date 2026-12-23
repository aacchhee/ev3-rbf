# Claude design review request

Review the proposed Python API in the private GitHub repository
`aacchhee/ev3-rbf` before we commit to more features. Find the open pull
request from `codex/dual-mode-api` to `main`. **Publish the audit on that
pull request** as a GitHub review or top-level comment. Use the PR for
clarifications, responses and re-review. A reply only in a chat or a local
report will not reach the other reviewer. Include the reviewed commit SHA.
If GitHub write access is unavailable, report that limitation explicitly.

Act as an independent reviewer. Work from the actual diff and code. Leave
implementation, branches, merge state and hardware unchanged. Do not run
Bluetooth, USB, upload, firmware or motor operations. Keep all review
material inside this private repository.

## Decision

Can a beginner write one short Python lesson with the ease of EV3 Classroom,
try it live through ev3_dc, then run it independently on stock EV3 firmware?
Should we keep this design, revise particular decisions or change direction
before adding more actions and sensors?

## Reproduce

Read `README.md`, `DESIGN.md`, `lesson.py`, `robot.py`, `rbf.py` and the
tests. Compare with the original builders on `main`. Check the pinned
ev3_dc implementation and linked LEGO firmware sources when relevant.
Run the following offline in an isolated checkout with requirements installed.

```sh
python lesson.py
python build.py
python -m unittest discover -s tests -v
git diff --exit-code -- programs/
```

## Review priorities

1. Trace a beep, a touch wait and two consecutive drives through both
   targets. Identify any divergence in action order, timing, device checks,
   failure paths or what happens after disconnect. Distinguish build-time
   Python from decisions evaluated by the brick.
2. Check the VM details independently, including constant versus variable
   encoding, memory alignment, relative branches, direct command termination,
   packet size and replies. Look for errors the shared test interpreter could
   reproduce in both paths without detecting them.
3. Examine motor safety and failure handling, including busy motors, residual
   speed, missing devices, a lost acknowledgement and accidental replay.
   Identify which properties require hardware evidence. Propose safe tests
   but leave them to the operator.
4. Check EV3 and NXT touch handling on an EV3 brick, including recognition,
   mode selection, polarity, invalid readings, a held button and timeout.
   Recommend the smallest sensible extension for another sensor family.
   Flag assumptions about third-party hardware and unsupported combinations.
5. Evaluate the API from a beginner's perspective. Is recording actions
   clear? Are units, ports, defaults and error messages discoverable? Compare
   the current design with one credible alternative using the same criteria.
   Suggest only changes justified before wider development.

## Post the result on GitHub

Lead with **Proceed**, **Revise first**, or **Redesign** and a short rationale.
Separate blocking issues from optional improvements. For each significant
finding include file and line, a concrete failure scenario, evidence, the
smallest correction and a regression test. State which checks you ran and
what remains uncertain. End with a short ordered list of decisions and
acceptance criteria. Use inline PR comments for precise code findings and
keep a single summary in the PR conversation.

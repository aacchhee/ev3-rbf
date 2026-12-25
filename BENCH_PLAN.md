# Future bench plan

No hardware results are claimed for the new drafts. This checklist is for
a later supervised session. **Do not run motor lessons containing loops
until #6 is reviewed and merged.** Review the dependent controller changes
before testing them. Begin each phase with the motors disconnected or
mechanisms unloaded as appropriate. Stop on any unexpected movement,
fault, missing message or unexpected final action.

1. Record the commit, firmware, motor and sensor types, actual wiring,
   battery level and launch mode. Compare the preview and motor mask
   with the expected outputs. Confirm that the physical Back button and
   power control will be accessible.
2. Use input-only lessons first. Read touch released/pressed, two known
   light levels and a known color. Compare ultrasound against a ruler
   and include no echo. Record IR readings separately in relative units.
   Check the gyro sign, zero and drift with the brick stationary first.
3. For each input, compare the PC-triggered and menu-run outcome.
   Retrieve each log before another logging lesson. Record whether the
   file is complete, timestamps advance and the CSV matches the screen.
4. With no powered movement, read an encoder, save software zero and
   turn an unloaded shaft by hand. Confirm sign, repeatability and no
   additional holding force. Repeat after a cable remap.
5. After explicit approval for physical motion, use isolated raised and
   unloaded motors, hands clear, and one short action per run. Check
   direction, Back cancellation, the final encoder reading and release.
   Only then compare independent and synchronized commands. Never
   deliberately jam a motor or rely on a PC link for emergency stopping.
6. Verify an actual switch's travel and direction by hand before trying
   any powered homing. Start with it already pressed. Check that there
   is no approach motion. Use a short bounded approach with unobstructed
   travel before testing a position relative to zero.
7. Verify each sensor stop independently. Compare target present, target
   reached and timeout. Measure overshoot, setup delay and stopping time
   on the actual build. Leave full mechanisms, loaded tools, gyro steering
   and multi-step controllers for a separately reviewed session.

Record results on the relevant GitHub draft with inputs, observed display,
measured values, motion, final state and any differences from offline replay.
Unknown or unobserved outcomes stay open.

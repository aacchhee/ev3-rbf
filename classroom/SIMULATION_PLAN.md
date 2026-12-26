# Virtual EV3 plan

The virtual brick replays a lesson with supplied inputs. It knows every block in the palette and
explains any step it cannot do. It is a preview, not proof that the robot behaves the same way.

## After the hardware tests

Expanding the virtual EV3 waits for the first tests on a real EV3. The measurements decide what to build.

1. Run the same lessons on the EV3 and on the virtual brick. Note every difference in timing,
   motor angle, stopping, sensor readings, sound and screen.
2. Correct the virtual brick where it differs. Start with motor speed and ramps, **hold** and
   **brake**, sensor delay and the time a loop takes. Keep each recorded run as a test.
3. Explain what still differs in the simulation itself, in all four languages.
4. Then build the simulation field below.

## Simulation field

This is a separate project.

The first exercise should work entirely on one tablet. Place an Endeavour or Discovery
on a field, add a wall and a strip of dark tape, and program the robot to follow the line
and stop before the wall. Change the starting position and run the same lesson again.

1. Add a **Simulation** tab next to the editor and guides. The student can move and rotate
   the robot, add or remove obstacles and lines, and reset to the starting position.
   Provide keyboard and touch controls, zoom and numeric alternatives to dragging.
2. Keep the active Blocks or Python lesson in the same editor. Store the field separately
   from the portable `.py` lesson. Share a clock with the existing simulator. Provide
   pause, single step and restart without ever opening a physical connection.
3. Read wheel spacing, wheel diameter, drive direction, sensor ports and optional attachments
   from the selected model. Step the pose from left and right wheel travel. Stop the body
   at collisions. Show an overhead path, wheel angles and sensor readings alongside the brick.
4. Calculate touch from bumper contact, ultrasonic range from the sensor's position and view,
   reflected light and colour from the patch beneath the sensor, and gyro heading and rate
   from rotation. Missing sensors must behave like missing inputs. Feed the values back
   **during** execution so the robot can react to the field. Manual input mode stays available.
5. Test repeated runs from a known start, mirrored turns, line edges, distance thresholds,
   wall contact, sensor offsets, both model profiles and time limits. A simulation must
   never issue a serial command. Measure real straight travel, turning, stopping distance,
   sensor response and gyro drift in a later supervised bench session before claiming accuracy.

## Rotating a build

Students should be able to check which side of a beam a pin enters without losing their place. This is a proposed guide feature, independent of the simulation field. The current site ships static pictures only.

1. Pilot four fixed views on Triple Torque. Start with step 22 (LXF 19.4). Turn the assembly left or right by a quarter turn and offer a way to restore the instruction angle. Keep the new pieces in colour, earlier pieces pale and the parts list unchanged. Compare the opposite side with the original, including which pin ends protrude.
2. Use the [preserved models](https://github.com/aacchhee/ev3-rbf/tree/cad/geometry/studio/guides/cad/geometry) for teacher review. Verify each model and its camera against the [drawing inventory](../studio/guides/lessons/DRAWING-AUDIT.md) before enabling new angles. A photographed joint may only have a partial reconstruction. Never complete an unseen side by guessing.
3. If fixed views help students, try free rotation in the expanded drawing with touch, mouse, keyboard, labelled buttons, zoom and reset. Keep the original static view when rendering is unavailable. Keep instructions and controls accessible at high zoom in all four languages.
4. Measure memory, startup and interaction on a classroom Android tablet and a Windows PC. Keep full source geometry out of the website bundle. Any future interactive version should load only the selected model on request, with an option to keep it offline. Test that rotation never changes the step, quantity, wiring, Python or connection state.

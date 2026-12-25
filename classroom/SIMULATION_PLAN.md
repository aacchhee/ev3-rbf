# Future simulation field

This is a separate project. The current virtual brick replays a lesson with supplied inputs.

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

# DroidBot Jr · source and assembly notes

Start with the [original manual](https://ev3lessons.com/RobotDesigns/instructions/DroidJR.pdf), the [finished robot on page 62](../../../../lessons/ev3lessons/droidbot-jr/62.webp) and the [original digital model](https://ev3lessons.com/RobotDesigns/instructions/DroidJR.lxf). Sanjay Seshan and Arvind Seshan designed the robot. Anderson Harayashiki Moreira prepared the instructions.

The [LDraw model](model.ldr) keeps all 150 part references from the 146 bricks in the digital design. Each stage starts with the LXF reference numbers, in placement order. X points towards the medium motor, Y down. The LXF has no step sequence. The stages group parts by their final positions and the order of the printed build. The LXF colours, brackets and pins take precedence where the two versions differ. Use the PDF to check the order of insertion and the orientation of concealed connections.

* [Pages 3–16](../../../../lessons/ev3lessons/droidbot-jr/16.webp) show the motor frame, long rails and four outer rollers. Check the rear rail fasteners against the LXF. The digital design uses stop axles at references 46 and 72.
* [Pages 17–28](../../../../lessons/ev3lessons/droidbot-jr/28.webp) place the touch switch beside the medium motor. The [colour sensor faces down](../../../../lessons/ev3lessons/droidbot-jr/36.webp). Two [bare rear rims](../../../../lessons/ev3lessons/droidbot-jr/42.webp) act as rollers.
* [PDF page 24, printed step 22](https://ev3lessons.com/RobotDesigns/instructions/DroidJR.pdf#page=24) shows a blue axle pin seated in each hollow red stop pin. The two named geometry exceptions record this nesting at placements 51–52 and 58–59 in stage 5. Both placements retain their original digital positions.
* [Pages 43–58](../../../../lessons/ev3lessons/droidbot-jr/58.webp) show how to fit the controller, handle and braces. The drawings use final positions even for detached modules. Install the two tyres on the drive wheels only.
* **Stop at stage 12 for the PDF configuration.** The final 20 references form a separate infrared unit in the LXF, absent from the printed instructions. Its mounting clearance and cable routing need a physical check. All views are static. They do not establish fit or movement.

To regenerate, put `DroidJR.lxf` and the [pinned conversion table](../../../prepare.py) in a local folder. Run `python -B assemble.py path/to/folder` from here. The script verifies both inputs. It uses the EV3 drive hub in place of LDD's common hub mapping. No meshes are bundled.

Original design © 2020 EV3Lessons.com. Converted placement data, regrouped stages and drawings by Brick Studio under [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). Parts from [LDraw.org](https://library.ldraw.org/).

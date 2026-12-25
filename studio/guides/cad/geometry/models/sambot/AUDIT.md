# SamBot · build from loose parts

Begin with the [original illustrated instructions](https://ev3lessons.com/RobotDesigns/instructions/SamBot.pdf) by Anderson Harayashiki Moreira from [EV3Lessons](https://ev3lessons.com/en/RobotDesigns.html). Compare the [cover](https://ev3lessons.com/RobotDesigns/instructions/SamBot.pdf#page=1) and the [inventory](https://ev3lessons.com/RobotDesigns/instructions/SamBot.pdf#page=51) before gathering parts. The numbers below refer to PDF pages, including the cover.

Gather the parts on page 51 and **eight orange brick separators** shown on [page 34](https://ev3lessons.com/RobotDesigns/instructions/SamBot.pdf#page=34). The separators are absent from the final parts chart. The 140 placements include three large motors, two ultrasonic sensors, one touch sensor and three 2 × 6 × 2 weight bricks. The scoop points forward.

## Build sequence

1. [Pages 2–5](https://ev3lessons.com/RobotDesigns/instructions/SamBot.pdf#page=2) Stand three large motors side by side, sockets up. Pin a frame and a blue spacer to each outer motor.
2. [Pages 6–10](https://ev3lessons.com/RobotDesigns/instructions/SamBot.pdf#page=6) Join the tops with a 13-hole beam. Turn the motors around and fit the two lower frames and L beams.
3. [Pages 11–14](https://ev3lessons.com/RobotDesigns/instructions/SamBot.pdf#page=11) Stack two 15-hole beams across the front. Stagger the black pins between layers.
4. [Pages 15–19](https://ev3lessons.com/RobotDesigns/instructions/SamBot.pdf#page=15) Build a fork on each side. Trap a four-pin connector between the L beams and point the lower blue pins forward.
5. [Pages 20–25](https://ev3lessons.com/RobotDesigns/instructions/SamBot.pdf#page=20) Fit the long open frame above the forks. Pair each upright T beam with an inverted one and add the side braces.
6. [Pages 26–29](https://ev3lessons.com/RobotDesigns/instructions/SamBot.pdf#page=26) Pin the short L beams outside the forks. Add a vertical seven-hole beam on each side.
7. [Pages 30–32](https://ev3lessons.com/RobotDesigns/instructions/SamBot.pdf#page=30) Fit one bent black arm, seat the EV3 with the screen tilted back and close the other side with the second arm.
8. [Pages 33–36](https://ev3lessons.com/RobotDesigns/instructions/SamBot.pdf#page=33) Sandwich eight orange brick separators between two 16-stud Technic bricks. Clip the scoop to both forks.
9. [Pages 37–40](https://ev3lessons.com/RobotDesigns/instructions/SamBot.pdf#page=37) Work underneath. Pin two more long bricks behind the scoop and bridge the rows with four 2 × 4 plates.
10. [Pages 41–43](https://ev3lessons.com/RobotDesigns/instructions/SamBot.pdf#page=41) Make a T from three black weights. Centre it behind the four plates and cover the underside with the 6 × 12 plate.
11. [Pages 44–45](https://ev3lessons.com/RobotDesigns/instructions/SamBot.pdf#page=44) Thread the long black axle through two motor hubs and the short grey one through the other. Fit a wheel at each end.
12. [Pages 46–49](https://ev3lessons.com/RobotDesigns/instructions/SamBot.pdf#page=46) Build two mirror-image sensor brackets. Mount the ultrasonic sensors with the two eyes stacked vertically and facing forward.
13. [PDF page 50, printed step 45](https://ev3lessons.com/RobotDesigns/instructions/SamBot.pdf#page=50) Thread two long blue pins through the outer touch-sensor mounting holes and the matching holes in the grey three-hole beam. Press the exposed ends into the EV3 beside the screen. The inset confirms the pin axes and the order of the sensor and spacer. Rotate the sensor about the direction of its button so the mounting holes are coaxial with the pins. The corrected model passes the checker with 140 placements and zero faults.

## Reading the model

The [guide close-up of the touch sensor](../../../../lessons/cad-tracked/sambot-touch-p50.png) uses just the four placements from stage 13, viewed from `[0.9, -0.8, -0.85]` with the shared CAD renderer. The blue ends shown exposed in the close-up go into the EV3.

The three hubs lie on one straight line, five holes apart. The black bent arms set the screen angle. The wheel centres and the exact insertion depth of the unequal axles are estimated from pages 44–45. The underside of each weight is hard to see, so this drawing uses the plate-bottom version. The ultrasonic rings can appear pale in an opaque renderer. Cables are omitted. Check axle engagement and ground clearance against the original before applying power.

Run `python assemble.py` in this folder to regenerate `model.ldr`. Open it with a current LDraw parts library. Each numbered group ends at a step break or the end of the file. The four captions in `steps.json` follow the order English, Norwegian Bokmål, Russian and German. The model uses +Y down and +Z forward.

Original design by Anderson Harayashiki Moreira, © 2020 EV3Lessons.com. New LDraw placements, grouped directions and translations by Brick Studio, adapted under [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). LDraw part files are referenced separately and retain their own terms.

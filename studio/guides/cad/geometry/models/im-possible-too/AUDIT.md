# I'm Possible Too · build from loose parts

Begin with the [original illustrated instructions](https://ev3lessons.com/RobotDesigns/instructions/impossible-too.pdf) by Stu Nicholls from [EV3Lessons](https://ev3lessons.com/en/RobotDesigns.html). Compare the [cover](https://ev3lessons.com/RobotDesigns/instructions/impossible-too.pdf#page=1) and the [inventory](https://ev3lessons.com/RobotDesigns/instructions/impossible-too.pdf#page=60) before gathering parts. The numbers below refer to PDF pages, including the cover.

This walker uses one medium motor, an infrared sensor and two large Type 2 Technic turntables. Gather the additional gearing and joint pieces from page 60 before starting. Prepare a matched pair of transmissions and a matched pair of feet. The [underside view on page 41](https://ev3lessons.com/RobotDesigns/instructions/impossible-too.pdf#page=41) shows the small gear inside each ring.

## Build sequence

1. [Pages 2–6](https://ev3lessons.com/RobotDesigns/instructions/impossible-too.pdf#page=2) Turn the medium motor so its lugs point up. Fit two red brackets and stack the black, grey and black beams across its output.
2. [Pages 7–9](https://ev3lessons.com/RobotDesigns/instructions/impossible-too.pdf#page=7) Put the 7L axle in the motor and four 9L axles beside it. Fit three 8-tooth gears between two 24-tooth gears.
3. [Pages 10–13](https://ev3lessons.com/RobotDesigns/instructions/impossible-too.pdf#page=10) Slide on the three short bearings. Hold four bushes between the two seven-hole beams.
4. [Pages 14–18](https://ev3lessons.com/RobotDesigns/instructions/impossible-too.pdf#page=14) Close the axle row with the remaining bearing beams. Centre the four-pin connector on the front beam.
5. [Pages 19–22](https://ev3lessons.com/RobotDesigns/instructions/impossible-too.pdf#page=19) Lock the short black beam to the front. Stack two nine-hole beams above it and leave the two outer blue pins pointing up.
6. [Page 23](https://ev3lessons.com/RobotDesigns/instructions/impossible-too.pdf#page=23) Join the white rails with three grey crossbars. Keep four black pins free on top for the EV3.
7. [Pages 24–26](https://ev3lessons.com/RobotDesigns/instructions/impossible-too.pdf#page=24) Push two black sleeves onto the front axle pins. Add the short red axles and angle both elbows down.
8. [Pages 27–28](https://ev3lessons.com/RobotDesigns/instructions/impossible-too.pdf#page=27) Fit the infrared sensor. Make two U-shaped gear units. Slide the first onto a long black axle between two 11-hole legs.
9. [Pages 29–31](https://ev3lessons.com/RobotDesigns/instructions/impossible-too.pdf#page=29) Mirror the drive on the other side. Secure the ends with grey bushes and yellow half bushes. Add two ball stops and two rollers.
10. [Pages 32–37](https://ev3lessons.com/RobotDesigns/instructions/impossible-too.pdf#page=32) Build two matching soles from 5 × 7 frames and side beams. Set a turntable in each and secure the base with four blue pins.
11. [Pages 38–44](https://ev3lessons.com/RobotDesigns/instructions/impossible-too.pdf#page=38) Fit each upper frame, the two stop axles and the small gear inside the ring. Couple the joint to the vertical shaft and pin both ends to the legs.
12. [Pages 45–49](https://ev3lessons.com/RobotDesigns/instructions/impossible-too.pdf#page=45) Join two black angle connectors with a grey 3L axle through the side hole in the black perpendicular pin connector. [Page 46](https://ev3lessons.com/RobotDesigns/instructions/impossible-too.pdf#page=46) shows this joint in the [redrawn close-up](../../../../lessons/cad-tracked/im-possible-too-link-p46.png) and page 48 calls for two copies. Fit one completed bar along the inside of each foot. In both bars the axle is coaxial with the side eye. The named allowances cover bounding-axis reports on placements 173/172 and 181/180, where the checker extends the nominal pin core into the eye.
13. [Pages 50–51](https://ev3lessons.com/RobotDesigns/instructions/impossible-too.pdf#page=50) Mount four short L beams at the feet. Pin a vertical nine-hole beam to each, leaving its upper end free.
14. [Pages 52–54](https://ev3lessons.com/RobotDesigns/instructions/impossible-too.pdf#page=52) Close the upper joints with four more L beams. The blue axle ends fit the cross-shaped holes.
15. [Pages 55–58](https://ev3lessons.com/RobotDesigns/instructions/impossible-too.pdf#page=55) Tie the inner legs with two short black crossbars and the long rear bar. Route the motor and sensor cables between the white rails as shown on page 58.
16. [Page 59](https://ev3lessons.com/RobotDesigns/instructions/impossible-too.pdf#page=59) Seat the EV3 on the four pins with its display above the sensor end. Check both cable routes against the original before powering on.

## Reading the model

The infrared sensor defines the front. Each foot has two LDraw turntable halves. The two flexible cables follow [pages 58–59](https://ev3lessons.com/RobotDesigns/instructions/impossible-too.pdf#page=58) and are omitted from the 231 rigid placements. Gear phase, insertion depths, roller style and the articulation of the two small drive joints are estimates from the illustrations. This is a static assembly. Check each gear mesh, both joints and freedom of movement by hand before fitting the controller.

Run `python assemble.py` in this folder to regenerate `model.ldr`. Open it with a current LDraw parts library. Each numbered group ends at a step break or the end of the file. The four captions in `steps.json` follow the order English, Norwegian Bokmål, Russian and German. The model uses +Y down and +Z forward.

Original design by Stu Nicholls, © 2020 EV3Lessons.com. New LDraw placements, grouped directions and translations by Brick Studio, adapted under [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). LDraw part files are referenced separately and retain their own terms.

# DomaBot · 2011 NXT classroom build

Use the [19-picture sequence by Damien Kee](https://damienkee.com/blog/domabot-classroom-robot-design-damien-kee/). Each stage in [BUILD.md](BUILD.md) links its corresponding original pictures. The model follows picture 19, including the downward light sensor. [Kee’s PDF](https://damienkee.com/img/storage/domabot_build.pdf) confirms the instrument layout on its cover. It gives a different base on pp. 3–9 with additional pins and longer drive axles. Follow the web version’s 6L axles, double pins and 5L light post here. The printed touch bumper on pp. 10–12 and pen holder on pp. 14–15 are separate attachments.

## Check before building

The NXT controller, two NXT geared motors, off-road tyres, paired pulley caster, sound, ultrasonic and light sensors follow pictures 1–19. An NXT educational assortment with these sensors is needed. Verify two 3×5 angles, two grey four-pin blocks, two double pins, three 5L axles and the twin-hole sensor connector against the [parts list](INVENTORY.md). The project’s NXT+EV3 label and B/C + touch 1 profile describe a software alternative. No EV3 controller or touch switch appears in this view. The suggested NXT cabling is a convention, since the source pictures show no routing. Keep all leads clear of the caster. Flexible wires are omitted from CAD.

## Dimensions and retention

The drive centres sit 14 pitches apart. Each end of the 15L beam joins a motor at the middle and inner holes. The 6L axle sits flush with the inside of the motor, then runs through the bush and cross-shaped wheel sleeve with 1L exposed beyond it. The sleeve holds by friction as in the pictured build. The swept tyre edge is 8 LDraw units outside the narrow part of the motor. Its wider casing begins 116 units behind the hub, beyond the 71-unit tyre radius.

In the upright stack of picture 8, the yellow half bush is between the full lower bush and the fork. The upper bush is set 1 LDraw unit above the black pivot to prevent binding. The pulleys sit 1 unit clear of each side of the fork and their upper rims clear the back beam by 10 units throughout a full swivel. Both pulleys turn on a shared shaft. Check the friction grip on both ends before driving.

The downward sensor uses the middle and socket-side holes of the tab. The lens-side hole is free. The nominal light housing stays at least 2.97 LDraw units (about 1.2 mm) above a flat, rigid floor over the full swivel, including 1 unit of spindle play. The bound uses a 2.70° maximum nose-down pitch and an enclosing box. Check it with the tyres loaded. If the sensor rubs, shift the sensor one hole up using the middle and lens-side holes and recheck cable clearance. This higher position is an adjustment, not the illustrated pose.

The two underside holes, light tab position, exact spacer gaps and rim mould are inferred. A straight underside view would confirm them. Run `python -B domabot/check_fit.py` from the models directory for the joint and envelope checks. No physical roll, grip or load test was performed.

[Reproduction and offline checks](../CLASSROOM.md) · run `python -B domabot/assemble.py` and `python -B classroom.py domabot --render PATH_TO_BUILD` from the models directory. Original images and instructions remain with Damien Kee. The geometry and text are independent reconstructions. No third-party manual, artwork or model is included. No physical test.

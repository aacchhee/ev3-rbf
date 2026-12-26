# EL3CTRIC GUITAR · Home 31313

Daniele Benedettelli designed this instrument. Keep the [original LEGO instructions](https://www.lego.com/cdn/product-assets/product.bi.additional.extra.pdf/31313_X_EL3CTRIC%20GUITAR.pdf) beside the [illustrated steps](BUILD.md). The drawings and captions here are an independent reconstruction. Original art and design rights remain with their owners.

## Before you start

Sort the [246 rigid parts](INVENTORY.md), including the separate stand. Set aside a red elastic and three 25 cm leads as well. The static CAD omits these flexible parts and the panel graphics. See the [official Home kit inventory, page 47](https://www.lego.com/cdn/product-assets/product.bi.core.pdf/6124045.pdf#page=47) and the [parts catalogue](https://www.brickowl.com/catalog/lego-mindstorms-ev3-set-31313/inventory). Keep the grey 7L and 9L axles separate from the black beams. You will use all 38 long blue friction pins, all 12 black double bends and all six black 7L beams.

Place the screen face up and point the neck to the left. Attach each lead while you can still reach the socket. Plug the infrared sensor into 4, the touch sensor into 1 and the motor into D. Leave the sensor window clear and keep the leads away from the moving handle.

## Fit checks

* **Switch, stages 6–10.** Seat the black mounting pin through the transverse eye of the grey long pin. The stopped 4L axle is the pivot. Both cams share the red 2L. The drawing shows the lever held at the edge of the motor frame once that frame is fitted. At this limit the cams just touch the button. Loop the elastic over the upper grey and lower black anchor balls. Check the return and button travel by hand.
* **Handle, stages 11–15.** The grey 5L secures the motor. Three grey 3L axles carry the shaft and the two ends of the splice. Turn the hub to match the illustrated shaft, with the handle raised about 10°. The library motor has a fixed rotor. Fit both white covers smooth side up with the end sockets towards the rim. Check clearance above the EV3 before moving the handle.
* **Body, stages 16–25.** Lock both lower double bends to the 9L. Alternate the rim layers and side bends before fitting the stopped axles. Point the teeth towards the neck with the recesses up. Dry-fit the red blocks against each wing before pressing them home. The inside lip of each modelled panel meets the rounded shoulder of the block with a small overlap. Stop if a block binds. Fit two black pins past the bend on each wing and push them into the red neck bridges. Check the leads and levers for clearance.
* **Slider, stages 26–31.** Thread the carriage onto the red end before fitting the long panels. Slide it gently along the three-layer rail. Stop before the projecting pins.
* **Stand, stages 32–35.** Both diagonal braces use their two end holes. The four-interval spans on the frame and posts and the six-interval diagonal set the inferred tilt. Support the instrument until it rests securely in both cradles.

## Offline checks

From the models folder, run `python -B el3ctric-guitar/assemble.py` to regenerate the model and step data. The generator checks part colours and counts, key shaft and bearing axes, the rim and the stand. Run `python -B el3ctric-guitar/check_fit.py PATH_TO_LDRAW_ZIP` for the mesh tests. Use `python -B classroom.py el3ctric-guitar --render PATH_TO_BUILD` for the manual and plates. See [offline preparation](../CLASSROOM.md).

The mesh checks cover the EV3 mounting holes, transverse pin joint, motor covers and keyed teeth. They also test 21 handle positions from 5° to 15° relative to the brick and 73 carriage positions along 18 studs of rail.

The inferred lever limit is about 55° from vertical, where the arm meets the frame. The resting angle depends on the elastic and the button spring. The static LDraw sensor shows its button fully extended, so the cams overlap the movable button slightly. The fit check moves the button separately. Across 13 lever positions from that limit to 40°, the required depression increases from 0.10 to 2.95 LDraw units (about 0.04 to 1.18 mm). The fixed housing starts 10 units below the extended button face. That distance bounds external clearance only. Verify actual switch travel, elastic return, sensor response, cable routing, panel fit, full motor travel and loaded stand stability by hand.

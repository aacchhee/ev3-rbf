# BALANC3R · EV3 gyro version

[Laurens Valk’s original tutorial](https://robotsquare.com/2014/06/23/tutorial-building-balanc3r/) gives two alternatives. The [manual](BUILD.md) follows photographs 01–18 and the corrected [19b](https://robotsquare.com/wp-content/uploads/2014/06/BALANC3R_19b.jpg). Photos [20](https://robotsquare.com/wp-content/uploads/2014/06/BALANC3R_20.jpg) and [21b](https://robotsquare.com/wp-content/uploads/2014/06/BALANC3R_21b.jpg) show the mutually exclusive HiTechnic NXT gyro on the speaker side. Do not stack the two mounts. The remote profile retains the EV3 gyro on input 2 and infrared sensor on 4. Supply the external infrared beacon separately. Both builds require the Home kit 31313 plus the gyro. The EV3 gyro is extra.

## Registration and checks

Both large motor output centres lie on one X-axis, ten pitches apart. The gyro is on the USB side with its sensing axis parallel to the wheel shafts. Match the rotation arrows and the cable exit to photo 19b before pressing home. The static upright pose assumes external support. A render cannot establish stable balance, firmware response or sensor calibration. Route the two motor leads up the back as in photo 14 and seat both sensor plugs before closing the cable loops. Flexible leads and the hand-held controller are omitted from the CAD.

The rails and bearings use the 20 LDU hole grid. Sight through the free rail holes before inserting the stop axles. The wheel bush depth and the hidden side of the articulated red head links are inferred. Check for end float, free wheel travel, a clear infrared window and room for the plug behind it. A square side-on view of the head hinge and an unloaded wheel close-up would resolve the remaining offsets. Verify quantities in the [inventory](INVENTORY.md) against your set. This is an untested independent reconstruction.

[Off-line reproduction](../CLASSROOM.md) · run `python -B balanc3r/assemble.py` and `python -B classroom.py balanc3r --render PATH_TO_BUILD` from the models directory. Original photos and design remain with Laurens Valk. No original illustrations or external CAD are included.

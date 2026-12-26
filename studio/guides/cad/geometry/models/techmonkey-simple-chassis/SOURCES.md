# Simple EV3 chassis

[Build in English, Bokmål, Russian or German](guide.qmd) · [Editable model](model.ldr) · [Inventory](parts.md) · [Side](side.png) · [Underside](underside.png)

## Source and rights

[Robotics2b – Lego Mindstorms EV3 Body Building](https://www.techmonkeybusiness.com/articles/Robotics2b-Mindstorm_EV3_Body_Building.html), by Hamish Trolove, *A Suggested Robot Chassis*, illustrated HTML version inspected 26 December 2026. The page supplies no revision number. This reconstruction uses the nine figures linked below and the [finished photograph](https://www.techmonkeybusiness.com/images/Tech/EasyChassis.png). No PDF, original pictures or attachment files are distributed here.

Trolove's licence statement directly below step 9 applies to this document. Original and adapted design, placements, guide text and illustrations use [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). The ev3-rbf contributors inferred the coordinates and hidden joints, regrouped the build, drew the new views and wrote the four language versions. Keep these credits, licence and change notice with the adaptation. Code keeps the [project licence](../../../../../../LICENSE). [LDraw.org](https://library.ldraw.org/) part geometry is credited separately in [credits.json](credits.json) under [CC BY 2.0](https://creativecommons.org/licenses/by/2.0/) and [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The distribution includes only part references and rendered pictures.

## From the article to this build

Trolove describes several running gears. The suggested build uses two short fairings as a fixed skid. It has no swivelling caster or sensor attachment. The small illustrations give no part numbers. This **mechanical interpretation** infers the frame positions, motor spacing, axle lengths and hidden joints. The guide prepares both supports before joining the drives and substitutes two studded axles for the side pins in figure 2 to fit the centre cross sockets. The model has not been physically assembled or driven.

| Trolove | Guide | Placements and inspection |
|---|---|---|
| [1](https://www.techmonkeybusiness.com/images/Tech/LegoMindstormsSimpleChassis1.png) | 1–2 | 1–8. Two 95658 motors at X ±100. Each has a light grey 5L axle, a 56908 rim and a 41897 tyre. Rim centres at X ±166 leave about 1 LDU to the casings. The shafts look light in the drawing. Their length is inferred. Each spans 90.5–189.5 LDU out from the midline. It reaches 40.5 LDU into the detected motor socket and covers the 146–166 LDU rim cross bore. Including its two mouths, the detected span is 145–167. |
| [2](https://www.techmonkeybusiness.com/images/Tech/LegoMindstormsSimpleChassis2.png), [3](https://www.techmonkeybusiness.com/images/Tech/LegoMindstormsSimpleChassis3.png) | 3, 6 | 9–13. Stand one closed 64179 on a long edge. Two short black pins face up. The two dark beige 6587 axles at X ±80, Y −60, Z −60 bridge the gaps to the motors. Each stud faces in. This changes the side connectors shown in figure 2. The step 6 detail separates the motors to show the joints. |
| [4](https://www.techmonkeybusiness.com/images/Tech/LegoMindstormsSimpleChassis4.png), [5](https://www.techmonkeybusiness.com/images/Tech/LegoMindstormsSimpleChassis5.png) | 4–6 | 14–20. The second 64179 lies flat, seven studs across. Two black pins point down at X ±60, Z −200. Push all four red 32054 stops through the short sides from inside. They reach the round holes of the inner motor feet at X ±80 and Z −140, −180. Leave the cross holes between them open. Slide each drive sideways onto its two red pins and one studded axle. |
| [6](https://www.techmonkeybusiness.com/images/Tech/LegoMindstormsSimpleChassis6.png), [7](https://www.techmonkeybusiness.com/images/Tech/LegoMindstormsSimpleChassis7.png) | 7–8 | 21–24. The 87080 and 87086 sit side by side. Both curves face down. The 6558 pins run across the chassis at Z −180 and −160. The two 2780 pins from guide step 4 enter the round mounts 120 LDU apart. The first detail shows the open joint. The second shows it seated. |
| [7](https://www.techmonkeybusiness.com/images/Tech/LegoMindstormsSimpleChassis7.png), [8](https://www.techmonkeybusiness.com/images/Tech/LegoMindstormsSimpleChassis8.png) | 9–10 | 25–33. Set the 64178 flat at the cable ends. Four short black pins meet the inner and centre round holes of the upper motor tabs at X ±80 and ±100, Y −100, Z −200. Four more face upwards. The outer upward pair is inferred from the faint box in figure 7 and grouped here. Step 10 shows the joint before and after closure. |
| [9](https://www.techmonkeybusiness.com/images/Tech/LegoMindstormsSimpleChassis9.png) | 11 | 34. Lower the AA version of 95646 onto all six pins. The detail separates the EV3 from the supports to show its underside. No allowance for the deeper rechargeable pack is assumed. |

### Why these joints

* One stud is 20 LDraw units. The underside of the EV3 has two rows of holes at Z ±120. With the EV3 at Z −180 these rows lie at −60 and −300. Both supports meet its underside at Y −110. Turning the EV3 across the chassis would require rows at X ±120, outside the frames.
* A narrower eight-stud spacing places the upright frame inside the motor walls. At Y −40.04 and Z −52.2 the frame occupies 52–68 LDU out from the centre. At the chosen ten-stud spacing the inner motor walls begin at 80, leaving 12 LDU on that line. Both motor meshes clear the three frame bodies, skid and controller.
* The centre sockets above the hubs are cross-shaped. The motor casing in the pinned library uses `axlehol4.dat` there. A round pin will not fit. Each 6587 enters 19.5 LDU into its cross socket and passes freely through the round frame hole. The two stop discs occupy 50–52 LDU from the midline, seated against opposite inner shoulders of the frame. The motor cross sockets grip the shafts. The front frame can pivot until the EV3 is fitted. Support it during assembly and check that both studs remain seated.
* The grey ends in figure 4 can suggest an H frame and figure 8 can look like a closed frame. The upper rear motor tabs start at X ±80. A closed 64179 lying across the back has longitudinal bores only as far out as X ±40. The 64178 reaches both tabs. Its tips extend about one stud beyond the sides of the EV3. The photo does not settle this detail. At the bottom the five-stud opening of the flat 64179 leaves room for the four red stops. With the first seated, four studs remain to insert its three-stud opposite.
* Figures 2, 4 and 8 appear to show four, two and six black pins respectively. With four red and two blue pins, three frames, two fairings, eight drive pieces and the EV3 that gives 32 pieces. Figure 7 may show two extra black pins. Its text also describes the downward pair already in figure 4. We reuse the downward pair and infer an extra pair for the upper support, giving 34. Replacing the two side pins in figure 2 with studded axles leaves **12 black, four red and two blue pins, plus two studded axles**. There is no definitive written total.

[LEGO Education's 45544 survey](https://assets.education.lego.com/v3/assets/blt293eea581807678a/bltd9e811d9ff83b385/5f8801d5887a311d8fa19812/45544_element_survey.pdf) identifies the selected elements on pages 1, 2, 4 and 5. The [kit extract](kit.json) records quantity, survey page and element number. No additional rigid pieces are required for this interpretation. Two loose motor cables are needed. The original leaves length and ports to the builder. Two 25 cm cables from the four on page 5 are a suggestion. No cable paths are modelled.

The [side drawing](side.png) uses the wheel axis as the origin. On a level frame the tyre radius is 70 LDU and the fairings reach 49 LDU down. Rotating about the wheel axis by 5.2909° brings both fairings to the nominal tyre plane at X ±20, Z −230 in the unrotated model. The two blue pins then reach 64.39 and 62.55 LDU. This is a static estimate. Check the skid and cable clearance on a flat surface before use.

## Reproduce

Run from the repository root. Use Python 3.11+, NumPy, Node 22.15+ and a private scratch folder containing the [pinned archive](../../../prepare.py) named `ldraw-library.zip`. Generated part meshes stay in that folder.

```sh
python -B studio/guides/cad/geometry/models/techmonkey-simple-chassis/assemble.py SCRATCH
python -B studio/guides/cad/geometry/check.py SCRATCH/ldraw-library.zip studio/guides/cad/geometry/models/techmonkey-simple-chassis/model.ldr
```

Render `guide.qmd` in a Quarto project with the CTM Assessment filter installed. Keep all neighbouring files and the steps folder with the HTML for offline use. The source article and licence links are external references. No web service is used to draw the model.

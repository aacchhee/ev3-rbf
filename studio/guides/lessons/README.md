# Illustrated guides

The original [Enterprise](https://ev3lessons.com/RobotDesigns/instructions/Enterprise.pdf)
and [Discovery](https://ev3lessons.com/RobotDesigns/instructions/discovery.pdf) manuals
and drawings are by Sanjay and Arvind Seshan, © 2020 [EV3Lessons](https://ev3lessons.com/en/RobotDesigns.html).
The manuals and our adaptations here (illustrations, selections, chapter headings and step
captions) are distributed under [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/).
Keep the credits, source links and licence with copies. These materials are separate from
the GPL code. No endorsement is implied.

The first two pages are WebP reproductions. For pages 3–8 we extracted the original
1701 × 2201 RGB images losslessly to PNG. The [drawing audit](DRAWING-AUDIT.md) maps the original views to redrawn parts, details
and assemblies. Regions give left, top, right and bottom coordinates
on an 850 × 1100 reference grid. Each heading and step contains four Quarto
spans marked with the language codes `en`, `nb`, `ru` and `de`. Translations share
the same step number, page and image coordinates. The complete pages remain available alongside the steps.
Enterprise skips the printed number 18, so the rear view serves as a check with no new pieces.
Discovery shows the motor module of the printed step 14 as steps 14 to 21, one joint at a time, so the printed steps 15 to 20 are our steps 22 to 27.

Original PDF SHA-256 digests

- Enterprise `d8384c7cde030a6c0729cef77d08ccf19905d6fc6d8db0613214d3a58f8f573e`
- Discovery `27b0e02d257b1bc8404a372b82c719c358f040acd4a59dba3a6885f233398125`

## Redrawn views

The [tracked chassis](cad-tracked/AUDIT.md) is adapted from [Philippe Hurbain’s TRACK3R](https://library.ldraw.org/omr/sets/1018). The 29 drawings in `cad-tracked/` retain [CC BY 2.0](https://creativecommons.org/licenses/by/2.0/) attribution. [The shared chapters](assemblies.yml) supply the same 23 steps to Wytch3 and TRACK3R. Each guide then continues with its own attachments. The Quarto build expands each `include` in place, assigns local numbers and copies each PNG once. When reusing a section, verify all pins, orientation and cable routing. Keep any differences outside the shared section.

The [CAD process](../cad/README.md) renders geometry from the authors' digital models and
the [LDraw.org parts library](https://library.ldraw.org/). New instructional drawings and
captions for the EV3Lessons models are shared under the same CC BY-NC-SA 4.0 as the manuals.
This covers all rendered PNGs in `cad/`, `cad-drive/`, `cad-nxt/`, `cad-sumo/`, `cad-steps/`, `cad-covers/`, `cad-parts/`, `cad-bases/` and `cad-animals/`. This includes parts, insets, digital build sequences and reconstructions based on photographs.
Each PNG carries its source, credit, change notice and [licence URL](https://creativecommons.org/licenses/by-nc-sa/4.0/) in text metadata. Keep these with copies and credit the original designers if your software strips the metadata.
The [LDraw library terms](https://library.ldraw.org/documentation/licenses-and-legal/legal-information) apply to the underlying parts.
The site includes rendered images, with no part meshes. LDraw part contributors used here include

Adriano Aicardi, Alex Taylor [anathema], Chris Dee [cwdee], Donald Sutter [technog], Evert-Jan Boer [ejboer], Franklin W. Cain [fwcain], Gerald Lasser [GeraldLasser], Guy Vivan [guyvivan], Ishino Keiichiro, J.C. Tchang [tchang], James Jessiman, Jeff Boen [onyx], Jens Brühl [jb70], Jeroen Ottens [JeroenOttens], Joerg Sommerer [Brickaneer], John Riley [jriley], Jonathan P. Brown, Kevin Clague [kclague], Lance Hopenwasser [cavehop], Lutz Uhlmann [El-Lutzo], Magnus Forsberg [MagFors], Marc Klein [marckl], Mark Kennedy [mkennedy], Massimo Maso [Sirio], Max Martin Richter [MMR1988], Max Murtazin [SwampKryakwa], Michael Heidemann [mikeheide], Niels Karsdorp [nielsk], Orion Pobursky [OrionP], Owen Burgoyne [C3POwen], Paul Easter [pneaster], Philippe Hurbain [Philo], Remco Braak [remco1974], Ross Crawford [rosco], Santeri Piippo [arezey], Steffen [Steffen], Steve Bliss [sbliss], Tim Gould [timgould], Tore Eriksson [Tore_Eriksson], Travis Cobbs [tcobbs], William Howard [WilliamH], Willy Tschager [Holly-Wood], [PTadmin].

See [EV3Lessons picture sources](ev3lessons/CREDITS.md) for the other illustrated guides. The notes for LEGO, book, video and subscription entries link to their original publications. Private picture packs are never published.

# Rebuild the EV3 drive drawings

Start with the [original models and comparison guide](../../lessons/cad-drive/AUDIT.md). The three complete views and five intermediate views are static PNGs with a 1440-pixel long edge.

Use Python 3.11+ and Node 22.15+ from the repository root. Place these trusted downloads in the ignored `build/` directory with the filenames shown.

| File | Source |
|---|---|
| `ev3lessons-endeavour.lxf` | [Endeavour](https://ev3lessons.com/RobotDesigns/instructions/Endeavour.lxf) |
| `ev3lessons-compact-bot.lxf` | [Compact Bot with ball caster](https://ev3lessons.com/RobotDesigns/instructions/compact-bot_ball-caster.lxf) |
| `ev3lessons-triple-torque.lxf` | [Triple Torque Battlebot](https://ev3lessons.com/RobotDesigns/instructions/TripleTorqueBattlebot.lxf) |
| `ldraw-library.zip` | [LDraw official parts library](https://library.ldraw.org/library/updates/complete.zip) |
| `ldraw.xml` | [Sylvain Sauvage's conversion map](http://slswww.free.fr/ldraw.xml) |

```sh
python -B studio/guides/cad/drive/redraw.py
```

[redraw.py](redraw.py) and [the shared preparation code](../prepare.py) verify all five input digests. The script expands each LXF part and writes only `build/drive-*.json` intermediates. It reads the nested Triple Torque instructions, rejecting duplicate or missing references. The other two models have no recorded steps.

[render.cjs](render.cjs) applies the inverse LDraw mapping, converts positions at 25 LDraw units per LDD unit and uses the [shared renderer](../renderer.cjs). The EV3 case and rotor are drawn separately. The LDD hub mapping for part 54725 supplies its placement. The EV3 large motor shortcut 95658 supplies the correct hub mesh 99617c01. The axis correction preserves the recorded spin of the centre motor. White housing surfaces use the current LDraw colour and the teaching palette uses tan for dark tan.

The script checks unique references and validates every large hub against its casing and each tyre against its rim. It verifies that both Triple Torque gear pairs have three studs between shaft centres. The [audit guide](../../lessons/cad-drive/AUDIT.md) lists visible checks and source differences. See [LDraw contributor credits](../../lessons/README.md#redrawn-views). The detailed file-to-author index is regenerated in `build/drive-cad-credits.json`.

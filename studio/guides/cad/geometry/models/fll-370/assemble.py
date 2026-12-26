"""3 Minute Robot 370. Reinforced 45544 classroom variant with a rolling ball."""
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from rover import Rover, SIDES

bot = Rover(__file__, "3 Minute Robot · 370 · 45544 variant", "370-3-minute-lego-robot")

bot.put(95646, 15, 0, 0, 0, "XyZ")
bot.step((-.84, -.7, 1),
         "Lay the EV3 screen up. Turn the lettered ports towards you. Build matching sides with the drive hubs at the screen end.|"
         "Legg EV3-en med skjermen opp og bokstavportene mot deg. Bygg to speilvendte sider med drivnavene ved skjermenden.|"
         "Положите EV3 экраном вверх и буквенными портами к себе. Соберите стороны зеркально, ведущие ступицы у экрана.|"
         "Lege den EV3 mit dem Display nach oben und den Buchstabenanschlüssen zu dir. Baue beide Seiten spiegelbildlich mit den Antriebsnaben am Displayende.")

for s in SIDES:
    for z in (-80, -40):
        bot.put(2780, 0, 90*s, 0, z)
bot.step((.94, -.32, -.7),
         "Put black pins into the first and third holes of each horizontal side row nearest the display. Leave the centre holes open.|"
         "Sett svarte pinner i første og tredje hull i hver vannrette hullrekke nærmest skjermen. La midthullene stå åpne.|"
         "Вставьте чёрные штифты в первое и третье отверстия горизонтальных боковых рядов у экрана. Оставьте средние отверстия свободными.|"
         "Stecke schwarze Stifte in das erste und dritte Loch jeder waagerechten Seitenreihe am Display. Lass die mittleren Löcher frei.",
         detail=(-1, -.24, -.5), context=(1,), side=-1)

for s in SIDES:
    bot.put(32526, 15, 100*s, 80, -80, "zXY")
bot.step((-.86, -.36, -.56),
         "Fit the short arms of two white L beams onto the pairs. The long arms hang down beside the lettered ports. Seat the hidden pins fully.|"
         "Tre de korte armene på to hvite L-bjelker over pinneparene. De lange armene henger ned ved bokstavportene. Trykk de skjulte pinnene helt inn.|"
         "Наденьте короткие плечи двух белых уголков на пары штифтов. Длинные плечи свисают у буквенных портов. Вдавите скрытые штифты до упора.|"
         "Setze die kurzen Schenkel der weißen Winkel auf die Stiftpaare. Die langen Schenkel hängen neben den Buchstabenanschlüssen nach unten. Drücke die verdeckten Stifte ganz ein.",
         detail=(1, -.2, .5), context=(2,), side=1)

for s in SIDES:
    for y in (20, 40, 60):
        bot.put(2780, 0, 110*s, y, -80)
bot.step((.91, .24, -.53),
         "Count from each top corner. Insert three black pins from outside in holes 2, 3 and 4. Keep both end holes clear of these new pins.|"
         "Tell fra øverste hjørne. Sett tre svarte pinner utenfra i hull 2, 3 og 4. De to endehullene skal være fri for nye pinner.|"
         "Считайте от верхнего угла. Вставьте снаружи по три чёрных штифта в отверстия 2, 3 и 4. В крайние отверстия новые штифты не ставьте.|"
         "Zähle von der oberen Ecke. Stecke von außen drei schwarze Stifte in Loch 2, 3 und 4. An den Enden kommen keine weiteren Stifte hinzu.",
         detail=(-1, -.3, -.4), context=(3,), side=-1)

for s in SIDES:
    bot.put(32526, 15, 120*s, 0, -80, "zxy")
    for z in (-80, -40):
        bot.put(2780, 0, 130*s, 80, z)
bot.step((-.7, .63, -.85),
         "Fit a second white L over the three pins. Its short leg runs along the bottom towards ports 1–4. Put black pins in the two end holes of that leg.|"
         "Tre en ny hvit L-bjelke på de tre pinnene. Den korte armen går nederst mot portene 1–4. Sett svarte pinner i begge endehullene på denne armen.|"
         "Наденьте второй белый уголок на три штифта. Его короткое плечо проходит снизу к портам 1–4. Поставьте чёрные штифты в крайние отверстия этого плеча.|"
         "Stecke einen zweiten weißen Winkel auf die drei Stifte. Sein kurzer Schenkel verläuft unten zu den Anschlüssen 1–4. Stecke schwarze Stifte in die beiden äußeren Löcher dieses Schenkels.",
         detail=(1, -.14, .56), context=(3, 4), side=1)

for s in SIDES:
    bot.put(95658, 15, 140*s, 140, -120, "XyZ")
bot.step((-.8, -.53, .67),
         "Fit the outer holes of the upper motor tabs onto the two black pins on each side. Red hubs face A–D, cable sockets face 1–4. Support both motors until the bridge is in place.|"
         "Fest ytterhullene i de øvre motorfestene på de to svarte pinnene på hver side. De røde navene skal være ved A–D og kabelkontaktene ved 1–4. Støtt motorene til broen er på plass.|"
         "Установите крайние отверстия верхних креплений моторов на пары чёрных штифтов. Красные ступицы у A–D, разъёмы моторов у 1–4. Поддерживайте моторы до установки перемычки.|"
         "Stecke die äußeren Löcher der oberen Motorlaschen auf die schwarzen Stiftpaare. Die roten Naben liegen bei A–D, die Kabelbuchsen bei 1–4. Stütze die Motoren, bis die Brücke sitzt.",
         detail=(.85, -.62, -.61), context=(5,), side=1)

bot.ball_support(1)
bot.wheels(140, -120)
bot.finish((-.97, -.46, .63), drive_z=-120)

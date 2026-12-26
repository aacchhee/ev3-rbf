"""EasyBotEV3 338, reinforced classroom variant for one 45544."""
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from rover import Rover, SIDES, out, rim

bot = Rover(__file__, "EasyBotEV3 · 338 · 45544 variant", "338-easybotev3-simplest")

bot.put(95646, 15, 0, -120, -120)
bot.step((-.72, -.55, 1),
         "Put the EV3 display up with A–D towards you. This end will carry the drive wheels. Repeat each side assembly as a mirror pair.|"
         "Legg EV3-en med skjermen opp og A–D mot deg. Drivhjulene skal sitte i denne enden. Bygg de to sidene speilvendt.|"
         "Положите EV3 экраном вверх, портами A–D к себе. Здесь будут ведущие колёса. Собирайте обе стороны зеркально.|"
         "Lege den EV3 mit dem Display nach oben und A–D zu dir. An dieses Ende kommen die Antriebsräder. Baue die Seiten spiegelbildlich.")

for s in SIDES:
    for y in (-120, -80):
        bot.put(6558, 1, 100*s, y, -40, out(s))
    bot.put(2780, 0, 90*s, -120, -80)
bot.step((-.8, -.25, 1),
         "Insert the short ends of two blue pins in the top and bottom of each front column. Put a black pin two pitches behind each top pin.|"
         "Sett kortendene på to blå pinner øverst og nederst i hver fremre hullrekke. Sett en svart pinne to hullavstander bak hver øvre pinne.|"
         "Вставьте короткие концы синих штифтов в верхнее и нижнее отверстия передних столбцов. Поставьте чёрные штифты на два шага позади верхних.|"
         "Setze die kurzen Enden der blauen Stifte oben und unten in die vorderen Lochspalten. Setze je einen schwarzen Stift zwei Lochabstände hinter den oberen blauen Stift.",
         detail=(1, -.12, .35), context=(1,), side=1)

for s in SIDES:
    bot.put(32316, 71, 100*s, -120, -40, "ZXy")
    bot.put(32009, 15, 100*s, 0, -80, "ZXy")
bot.step((.9, -.24, .55),
         "Count from the top. Put holes 3 and 5 of the grey 5L beam over the blue pins. Hang the white double bend by hole 3 on the black pin, foot towards the back.|"
         "Tell ovenfra. Tre hull 3 og 5 på den grå bjelken på 5L over de blå pinnene. Heng den hvite dobbeltbøyde bjelken i hull 3 på den svarte pinnen med foten bakover.|"
         "Считайте сверху. Наденьте серую балку 5L отверстиями 3 и 5 на синие штифты. Подвесьте белую изогнутую балку за третье отверстие на чёрный штифт, направив лапку назад.|"
         "Zähle von oben. Schiebe Loch 3 und 5 des grauen 5L-Balkens auf die blauen Stifte. Hänge den weißen doppelt gebogenen Balken mit Loch 3 an den schwarzen Stift. Der Fuß zeigt nach hinten.",
         detail=(-.95, .12, -.35), context=(2,), side=-1)

for s in SIDES:
    bot.put(6558, 1, 120*s, -60, -80, out(s))
    bot.put(32526, 71, 120*s, -140, -40, "ZXy")
    bot.put(2780, 0, 130*s, -60, -40)
bot.step((-.93, -.3, .42),
         "Insert the short blue end in white hole 6. Fit the grey L over the three exposed blue pins with its short arm pointing back. Add a black pin at the elbow.|"
         "Sett den korte blå enden i hvitt hull 6. Tre den grå L-bjelken på de tre blå pinnene med den korte armen bakover. Sett en svart pinne i hjørnet.|"
         "Вставьте короткий синий конец в шестое отверстие белой балки. Наденьте серый уголок на три синих штифта коротким плечом назад. Вставьте в угол чёрный штифт.|"
         "Stecke das kurze blaue Ende in Loch 6 des weißen Balkens. Setze den grauen Winkel auf alle drei blauen Stifte. Der kurze Arm zeigt nach hinten. Stecke einen schwarzen Stift ins Eckloch.",
         detail=(1, .12, -.35), context=(2, 3), side=1)

for s in SIDES:
    bot.put(95658, 15, 140*s, 0, 0)
bot.step((.76, -.56, 1),
         "Press the first and last holes of each upper motor tab onto the black and blue pins together. The red hubs point towards A–D and the sockets face back.|"
         "Trykk første og siste hull i hvert øvre motorfeste på den svarte og den blå pinnen samtidig. De røde navene skal være ved A–D og kontaktene bak.|"
         "Одновременно наденьте крайние отверстия верхнего крепления каждого мотора на чёрный и синий штифты. Красные ступицы у портов A–D, разъёмы моторов сзади.|"
         "Drücke das erste und letzte Loch jeder oberen Motorlasche gleichzeitig auf den schwarzen und blauen Stift. Die roten Naben liegen bei A–D, die Buchsen hinten.",
         detail=(-.8, -.5, -.4), context=(4,), side=-1)

for s in SIDES:
    bot.put(6558, 1, 100*s, 0, -180, out(-s))
    bot.put(32526, 15, 100*s, 40, -260, "Yxz")
bot.step((-.45, .8, -1),
         "Turn over. Push the short end of a blue pin into the last hole of each inner motor tab. Add a white L by the tip of its short arm, with the long arm below the motor pointing back.|"
         "Snu modellen. Sett kortenden av en blå pinne i bakerste hull i hvert indre motorfeste. Tre på tuppen av den korte armen på en hvit L-bjelke. Den lange armen går bakover under motoren.|"
         "Переверните модель. Вставьте короткий синий конец в заднее отверстие внутреннего крепления мотора. Наденьте край короткого плеча белого уголка. Длинное плечо идёт назад под мотором.|"
         "Drehe das Modell um. Stecke das kurze Ende eines blauen Stifts ins hinterste Loch der inneren Motorlasche. Setze die Spitze des kurzen weißen Winkelschenkels darauf. Der lange Schenkel zeigt unter dem Motor nach hinten.",
         detail=(.7, .8, -.8), context=(3, 5), side=1)

for s in SIDES:
    bot.put(32526, 15, 80*s, 0, -140, "yxZ")
    bot.put(6558, 1, 100*s, 0, -140, out(s))
bot.step((.4, .75, -.94),
         "Fit hole 3 of the inner white L over the free blue tip. Its short arm points down at the back. From inside, push a long blue end through hole 1, the white foot and the motor tab.|"
         "Tre hull 3 på den indre hvite L-bjelken over den ledige blå enden. Den korte armen peker ned bak. Skyv en lang blå ende innenfra gjennom hull 1, den hvite foten og motorfestet.|"
         "Наденьте внутренний белый уголок третьим отверстием на свободный синий конец. Короткое плечо сзади направлено вниз. Изнутри вставьте длинный синий конец через отверстие 1, белую лапку и крепление мотора.|"
         "Setze Loch 3 des inneren weißen Winkels auf das freie blaue Ende. Der kurze Arm zeigt hinten nach unten. Drücke ein langes blaues Ende von innen durch Loch 1, den weißen Fuß und die Motorlasche.",
         detail=(-.82, .38, -.5), context=(3, 6), side=1)

for s in SIDES:
    bot.put(32524, 71, 120*s, 40, -280, "YXZ")
    bot.put(6558, 1, 100*s, 40, -220, out(s))
    bot.put(32054, 4, 120*s, 40, -260, out(-s))
bot.step((-.8, .34, -.9),
         "Lay a grey 7L rail outside the two white angles. At the front hole, push a long blue end through both angles from inside. Lock hole 3 with a red stop from outside.|"
         "Legg en grå bjelke på 7L utenfor de to hvite vinklene. Ved fremste hull skyver du en lang blå ende gjennom begge vinklene innenfra. Lås hull 3 med en rød stoppinne utenfra.|"
         "Положите серую балку 7L снаружи белых уголков. Изнутри проведите длинный синий конец через оба уголка в переднее отверстие. В отверстие 3 вставьте красный стопор снаружи.|"
         "Lege einen grauen 7L-Balken außen an beide weißen Winkel. Drücke von innen ein langes blaues Ende durch beide Winkel bis ins vordere Loch. Sichere Loch 3 von außen mit dem roten Anschlagstift.",
         detail=(1, -.4, -.6), context=(6, 7), side=1)

for s in SIDES:
    bot.put(3749, 19, 130*s, 40, -340, out(s))
    bot.put("4185b", 72, 135*s, 40, -340, rim(s))
    bot.put("32123b", 14, 145*s, 40, -340, rim(s))
bot.step((.72, -.3, -1),
         "Put a tan frictionless pin in each last hole, round end in. Fit a bare pulley and yellow half-bush outside. Let each pulley spin independently without rubbing.|"
         "Sett en beige friksjonsfri pinne i hvert siste hull med rund ende inn. Tre på en trinse uten dekk og en gul halvbøssing. Begge trinsene skal snurre fritt og uavhengig.|"
         "Вставьте бежевые штифты без трения круглым концом в последние отверстия. Снаружи наденьте шкив без шины и жёлтую полувтулку. Оба шкива должны свободно вращаться независимо друг от друга.|"
         "Stecke je einen beigen reibungsarmen Stift mit dem runden Ende ins letzte Loch. Setze eine Rolle ohne Reifen und eine gelbe Halbbuchse auf. Beide Rollen sollen sich unabhängig frei drehen.",
         detail=(-.9, -.25, -.46), context=(8,), side=-1)

bot.wheels(0, 0)
bot.finish((-.75, -.5, 1))

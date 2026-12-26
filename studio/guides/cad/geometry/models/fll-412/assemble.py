"""Easy Bot v3 412. A geared bare-rim 45544 classroom variant."""
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from assembly import tilt
from rover import Rover, SIDES, out, rim

bot = Rover(__file__, "Easy Bot v3 · 412 · 45544 variant",
            "412-easy-bot-v3-simple-two-motors-ev3-mindstorms-robot-with-gears")

bot.put(95646, 15, 0, 0, 0, "XyZ")
bot.step((-.72, -.6, 1),
         "Lay the EV3 display up with ports 1–4 towards you. The gears go at this end. Build the two sides as mirror images.|"
         "Legg EV3-en med skjermen opp og portene 1–4 mot deg. Tannhjulene skal sitte i denne enden. Bygg sidene speilvendt.|"
         "Положите EV3 экраном вверх, портами 1–4 к себе. Здесь будут шестерни. Соберите стороны зеркально.|"
         "Lege den EV3 mit dem Display nach oben und den Anschlüssen 1–4 zu dir. Hier kommen die Zahnräder hin. Baue beide Seiten spiegelbildlich.")

for s in SIDES:
    bot.put(32526, 15, 100*s, 80, 40, "zXY")
    for z in (40, 80):
        bot.put(32054, 4, 100*s, 0, z, out(-s))
bot.step((.96, -.34, .57),
         "Place the short arm of a white L on each row beside ports 1–4. Hang the long arms down away from the ports. Lock both ends of the short arms with red stops facing out.|"
         "Legg kortarmen på en hvit L-bjelke langs hver hullrekke ved portene 1–4. Langarmene henger ned lengst fra portene. Fest begge ender av kortarmene med røde stoppinner med kragen ut.|"
         "Уложите короткие плечи белых уголков вдоль рядов отверстий у портов 1–4. Длинные плечи свисают с дальних от портов концов. Зафиксируйте оба конца коротких плеч красными штифтами с упорами наружу.|"
         "Lege die kurzen weißen Winkelschenkel an die Lochreihen neben den Anschlüssen 1–4. Die langen Schenkel hängen am jeweils entfernteren Ende nach unten. Sichere beide Enden der kurzen Schenkel mit roten Anschlägen nach außen.",
         detail=(-.92, -.18, .49), context=(1,), side=-1)

for s in SIDES:
    bot.put(48989, 71, 120*s, 80, 60, "yzx")
    bot.put(49130, 71, 120*s, 60, 40)
bot.step((.87, .37, .68),
         "Make two grey brackets. Press the two lower pegs of each angle into a four-peg block. Push one inward peg into the bottom hole of the white L. Keep the block pointing towards ports 1–4.|"
         "Lag to grå fester. Trykk de to nedre tappene på hver vinkel inn i en blokk med fire tapper. Trykk en innvendig tapp i nederste hull på den hvite L-bjelken. Blokken peker mot portene 1–4.|"
         "Соберите два серых крепления. Вставьте два нижних штыря каждого уголка в блок с четырьмя штырями. Вставьте один внутренний штырь в нижнее отверстие белого уголка. Блок направлен к портам 1–4.|"
         "Baue zwei graue Halter. Drücke die beiden unteren Zapfen jedes Winkels in einen Vierstiftblock. Schiebe einen inneren Zapfen in das unterste Loch des weißen Winkels. Der Block zeigt zu den Anschlüssen 1–4.",
         detail=(-1, .4, .54), context=(2,), side=-1)

for s in SIDES:
    bot.put(2780, 0, 110*s, 20, 40)
bot.step((-.94, .07, .35),
         "Join each grey bracket to the white L with a black pin in the first hole below the red stop. Check both brackets are locked.|"
         "Fest hver grå vinkel til den hvite L-bjelken med en svart pinne i første hull under den røde stoppinnen. Sjekk at begge festene sitter fast.|"
         "Соедините серые крепления с белыми уголками чёрными штифтами через первые отверстия под красными упорами. Проверьте, что крепления не качаются.|"
         "Verbinde jeden grauen Halter mit dem weißen Winkel. Setze einen schwarzen Stift ins erste Loch unter dem roten Anschlag. Prüfe den festen Sitz.",
         detail=(1, -.13, -.31), context=(2, 3), side=1)

for s in SIDES:
    bot.put(95658, 15, 140*s, 140, 120)
bot.step((-.8, -.4, 1),
         "Press the outer holes of each upper motor tab onto both grey pegs. The red hubs face ports 1–4. Support the motors until the bridge is complete.|"
         "Trykk de ytterste hullene i hvert øvre motorfeste på de to grå tappene. De røde navene skal være ved portene 1–4. Støtt motorene til broen er ferdig.|"
         "Наденьте крайние отверстия верхнего крепления каждого мотора на два серых штыря. Красные ступицы у портов 1–4. Придерживайте моторы до установки перемычки.|"
         "Drücke die äußeren Löcher der oberen Motorlaschen auf die grauen Zapfen. Die roten Naben zeigen zu den Anschlüssen 1–4. Stütze die Motoren, bis die Brücke fertig ist.",
         detail=(.8, -.77, .52), context=(3, 4), side=1)

bot.ball_support(-1)

for s in SIDES:
    for z in (-60, -20):
        bot.put(6558, 1, 180*s, 140, z, out(s))
    bot.put(32278, 15, 180*s, 140, 80, "YXZ")
bot.step((-.86, .3, -.68),
         "Insert short blue ends into the first and last holes of each outer motor tab. Fit a 15L beam by holes 1 and 3, counting from the cable end. Hole 10 lines up with the red hub.|"
         "Sett korte blå ender i første og siste hull i hvert ytre motorfeste. Tre på en 15L-bjelke med hull 1 og 3 regnet fra kabelenden. Hull 10 skal stå rett foran det røde navet.|"
         "Вставьте короткие концы синих штифтов в крайние отверстия наружных креплений моторов. Наденьте балку 15L отверстиями 1 и 3, считая от разъёма. Отверстие 10 напротив красной ступицы.|"
         "Stecke die kurzen blauen Enden in die äußeren Löcher der seitlichen Motorlaschen. Setze je einen 15L-Balken mit Loch 1 und 3 vom Kabelende aus auf. Loch 10 liegt über der roten Nabe.",
         detail=(.9, -.24, .48), context=(5,), side=1)

for s in SIDES:
    bot.put(32316, 71, 200*s, 140, -20, "YXZ")
    for z in (-40, 0):
        bot.put(2780, 0, 210*s, 140, z)
bot.step((.84, -.4, -.76),
         "Slide holes 1 and 3 of grey 5L beams over the blue tips. Put black pins in holes 2 and 4, with their free ends out.|"
         "Tre hull 1 og 3 på grå 5L-bjelker over de blå endene. Sett svarte pinner i hull 2 og 4 med de ledige endene ut.|"
         "Наденьте серые балки 5L отверстиями 1 и 3 на синие концы. Вставьте чёрные штифты в отверстия 2 и 4 свободными концами наружу.|"
         "Schiebe die grauen 5L-Balken mit Loch 1 und 3 über die blauen Enden. Setze schwarze Stifte in Loch 2 und 4. Die freien Enden zeigen nach außen.",
         detail=(-.86, -.3, -.48), context=(11,), side=-1)

for s in SIDES:
    bot.put(44294, 71, 170*s, 140, 120)
    bot.put("32123b", 14, 105*s, 140, 120, rim(s))
    bot.put("3648b", 72, 200*s, 140, 120, rim(s))
bot.step((.87, .69, .53),
         "Slide a 7L axle through hole 10 and the red hub. Fit a yellow half-bush inside, flush with the axle end. Slide a dark grey 24-tooth gear on outside. Leave 1½L projecting.|"
         "Skyv en 7L-aksel gjennom hull 10 og det røde navet. Sett en gul halvbøssing i flukt med akselenden på innsiden. Tre et mørkegrått tannhjul med 24 tenner på utsiden. La 1½L stikke ut.|"
         "Проведите ось 7L через отверстие 10 и красную ступицу. Изнутри поставьте жёлтую полувтулку заподлицо с концом оси. Снаружи наденьте тёмно-серую шестерню с 24 зубьями. Оставьте свободными 1½L.|"
         "Schiebe eine 7L-Achse durch Loch 10 und die rote Nabe. Setze innen eine gelbe Halbbuchse bündig ans Achsende. Schiebe außen ein dunkelgraues Zahnrad mit 24 Zähnen auf. Lass 1½L frei.",
         detail=(-.66, .72, .85), context=(5, 11), side=-1)

for s in SIDES:
    bot.put(60485, 71, 240*s, 140, 160, tilt("xyz", 22.5))
    bot.put(3713, 71, 160*s, 140, 160, tilt(rim(s), 22.5))
    bot.put(10928, 72, 200*s, 140, 160, tilt(rim(s), 22.5))
bot.step((-.98, .34, 1),
         "Skip one hole. Run a 9L axle through hole 12. Put a full grey bush flush with its inner end. Fit an 8-tooth gear outside. Turn the axle slightly until teeth sit in gaps.|"
         "Hopp over ett hull. Skyv en 9L-aksel gjennom hull 12. Sett en hel grå bøssing i flukt med den indre enden. Tre på et tannhjul med 8 tenner ute. Drei litt til tennene griper i hverandre.|"
         "Пропустите одно отверстие. Вставьте ось 9L в отверстие 12. Поставьте серую втулку заподлицо с внутренним концом. Снаружи наденьте шестерню с 8 зубьями. Слегка поверните ось для зацепления.|"
         "Überspringe ein Loch. Schiebe eine 9L-Achse durch Loch 12. Setze innen eine ganze graue Buchse bündig ans Ende. Schiebe außen ein Zahnrad mit 8 Zähnen auf. Drehe die Achse leicht, bis die Zähne ineinandergreifen.",
         detail=(1, -.2, .35), context=(11, 13), side=1)

for s in SIDES:
    bot.put(32278, 15, 220*s, 140, 80, "YXZ")
    bot.put(6558, 1, 200*s, 140, 220, out(s))
bot.step((.92, -.35, .64),
         "Guide an outer 15L beam over both axles and both black pins. Join the tips at hole 15 with one blue pin across the gap. Check the gears still turn.|"
         "Før en ytre 15L-bjelke over begge akslene og de to svarte pinnene. Koble spissene ved hull 15 med en blå pinne over mellomrommet. Sjekk at tannhjulene fortsatt går rundt.|"
         "Наденьте наружную балку 15L на обе оси и оба чёрных штифта. Соедините концы балок через отверстия 15 синим штифтом, оставив зазор. Проверьте вращение шестерён.|"
         "Führe außen einen 15L-Balken über beide Achsen und beide schwarzen Stifte. Verbinde die Spitzen mit einem blauen Stift durch Loch 15 über den Zwischenraum. Prüfe, ob sich die Zahnräder drehen.",
         detail=(-.75, -.43, .64), context=(11, 12, 13, 14), side=-1)

for s in SIDES:
    bot.put("32123b", 14, 235*s, 140, 120, rim(s))
    bot.put("32123b", 14, 235*s, 140, 160, tilt(rim(s), 22.5))
    bot.put(3713, 71, 250*s, 140, 160, tilt(rim(s), 22.5))
bot.step((-.92, -.27, .36),
         "Fit a yellow half-bush to each exposed axle. Add a full grey bush on each longer axle. Keep a little end play so the gears turn freely.|"
         "Sett en gul halvbøssing på hver synlige aksel. Legg til en hel grå bøssing på de lange akslene. La det være litt slark slik at tannhjulene går lett.|"
         "На каждый выступающий конец оси наденьте жёлтую полувтулку. На длинные оси добавьте по полной серой втулке. Оставьте небольшой осевой люфт для свободного вращения.|"
         "Setze auf jedes freie Achsende eine gelbe Halbbuchse. Auf die längeren Achsen kommt zusätzlich je eine ganze graue Buchse. Lass etwas Axialspiel, damit die Zahnräder frei drehen.",
         detail=(.83, .36, .48), context=(13, 14, 15), side=1)

for s in SIDES:
    bot.put(56908, 71, 280*s, 140, 160, tilt(rim(s), 22.5))
    bot.put(3713, 71, 310*s, 140, 160, tilt(rim(s), 22.5))
bot.step((-.84, -.32, .68),
         "Slide on the bare rims, cross-shaped sockets inwards. Secure each with a full grey bush. Leave the tyres off. Check each rim clears its beam for a whole revolution.|"
         "Tre på felgene med de korsformede åpningene inn. Lås hver med en hel grå bøssing. La dekkene ligge. Sjekk at felgen går klar av bjelken hele veien rundt.|"
         "Наденьте обода крестообразными отверстиями внутрь. Закрепите каждый полной серой втулкой. Шины отложите. Прокрутите каждый обод на полный оборот и проверьте зазор до балки.|"
         "Schiebe die Felgen mit den kreuzförmigen Öffnungen nach innen auf. Sichere jede mit einer ganzen grauen Buchse. Lass die Reifen weg. Prüfe eine volle Umdrehung lang den Abstand zum Balken.",
         detail=(.9, -.44, .63), context=(14, 15, 16), side=1)

bot.finish((-.87, -.67, .73), drive_z=160, radius=54)

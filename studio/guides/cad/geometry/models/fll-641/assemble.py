"""Editable proposal in LDraw units. +Y down. One row per physical occurrence."""
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from assembly import basis
from fieldguide import build

steps = []
side = (-1, 1)
front = (.7, -.45, -1)
rear = (-.65, -.48, 1)
right = (1, -.32, -.42)
left = (-1, -.32, -.42)
low = (.74, .6, -1)
X, Y, Z = "xyz", "yxZ", "zxy"
# Full beams have local holes along Y and length along Z.
along_z, along_y, along_x = "yxZ", "zxy", "yzx"


def p(pid, colour, x, y, z, axis="xyz"):
    return pid, colour, x, y, z, basis(axis) if isinstance(axis, str) else axis


def add(eye, parts, captions, detail=None, close=None):
    start = sum(len(step["parts"]) for step in steps)
    item = dict(parts=parts, eye=eye, text=captions.split("|"),
                source=f"Independent variant · FLLCasts challenge #{number}")
    if detail is not None:
        prior = [i for n in detail for i in steps[n-1]["rows"]]
        item.update(focus=prior + list(range(start, start + len(parts))), detail_eye=close or eye)
    item["rows"] = list(range(start, start + len(parts)))
    steps.append(item)


def finish(title, cover):
    for step in steps:
        del step["rows"]
    build(__file__, title + " · " + number, "ev3-rbf contributors (challenge by FLLCasts)", url, steps,
          cover=cover, front=(.12, -.18, -1), back=(-.18, -.28, 1), underside=(.24, 1, -.3))


number = "641"
url = "https://www.fllcasts.com/materials/641-securitydoor-robot-door-built-with-lego-mindstorms-ev3"

# +Z faces the reader. The two grey hinge pins share X = 200, Z = 0.
face = (-.35, -.35, 1)
upright = "Xzy"
beam = "Zyx"
bottom, top = -30, -350
ends = (0, 220)
def deck(y):
    return [p(64179, 71, x, y, -40, "zYx") for x in (40, 180)]
def rail(y):
    return [p(2780, 0, x, y, -90, Z) for x in (80, 140)] + [p(41239, 71, 100, y, -100, along_x)]
add(face, deck(bottom),
    "Lay two grey frames flat, short ends touching. The right frame carries the hinge."
    "|Legg to grå rammer flatt med kortsidene sammen. Høyre ramme bærer hengslet."
    "|Положите две серые рамки встык короткими сторонами. Петля будет справа."
    "|Lege zwei graue Rahmen mit den kurzen Seiten aneinander. Der rechte trägt das Scharnier.")
add(front, rail(bottom),
    "Put black pins beside the seam at the rear. Bridge them with the 13L beam, leaving one extra hole at the left."
    "|Sett svarte pinner bak ved skjøten. Fest en 13L-bjelke med ett ekstra hull til venstre."
    "|Установите чёрные штифты сзади по сторонам стыка. Соедините балкой 13L с запасным отверстием слева."
    "|Setze hinten neben der Fuge schwarze Stifte ein. Der 13L-Träger steht links um ein Loch über.", [1], low)
add(low, [p(2780, 0, x, -20, z, Y) for x in (20, 240) for z in (-80, 0)] + [p(41239, 71, x, -10, -40) for x in (20, 240)],
    "Push four pins up from below. Centre the two long feet across the sill."
    "|Trykk inn fire pinner nedenfra. Sentrer begge føttene på tvers av terskelen."
    "|Вставьте снизу четыре штифта. Установите поперечные опоры по центру порога."
    "|Stecke vier Stifte von unten ein. Zentriere die beiden Querfüße unter der Schwelle.", [1], (-.3, 1, .4))
add(front, [p(32278, 15, x, -190, -100, upright) for x in ends] + [p(32524, 71, x, y, -120, upright) for x in ends for y in (-90, -290)],
    "Lay out two white posts. Overlap each end with a grey 7L strip, one hole beyond the white end."
    "|Legg ut to hvite stolper. Legg en grå 7L-bjelke over hver ende med ett hull utenfor."
    "|Положите две белые стойки. Накройте концы серыми балками 7L с выступом на одно отверстие."
    "|Lege zwei weiße Pfosten aus. An jedem Ende steht ein grauer 7L-Träger um ein Loch über.")
add(front, [p(2780, 0, x, y, -110, Z) for x in ends for y in (-50, -70, -250, -330)] + [p(6558, 1, x, bottom, -100, Z) for x in ends],
    "Lock each overlap twice. Pass the long blue pins through the bottom extensions and rail into the frames."
    "|Lås hvert overlapp med to pinner. Før lange blå pinner gjennom nedre ender og skinnen inn i rammene."
    "|Скрепите каждое перекрытие двумя штифтами. Проведите синие штифты через нижние концы и балку в рамки."
    "|Sichere jede Überlappung zweimal. Schiebe lange blaue Stifte durch die unteren Enden und den Steg in die Rahmen.", [4], (.5, .2, -1))
add(face, [p("95646c01", 15, -140, -150, -120, "XZY")] + [p(2780, 0, x, y, -120) for x in (-230, -50) for y in (-70, -90)],
    "Stand the EV3 with its screen facing you. Put two pins low on each side, one hole apart."
    "|Reis EV3 med skjermen mot deg. Sett to pinner nederst på hver side i nabohull."
    "|Поставьте EV3 экраном к себе. Вставьте по два штифта в соседние нижние отверстия с боков."
    "|Stelle den EV3 mit dem Display zu dir. Setze unten beidseits zwei Stifte in benachbarte Löcher.", [], (.85, -.4, 1))
add(face, [p(32009, 15, x, -10, -120, "zxy") for x in (-240, -40)],
    "Fit both bent legs with their toes towards you. Align the feet with the sill supports."
    "|Fest begge vinkelbeina med tærne mot deg. Rett inn føttene etter støttene under terskelen."
    "|Наденьте изогнутые ножки носками к себе. Выровняйте их с опорами порога."
    "|Setze die Winkelbeine mit den Spitzen zu dir auf. Richte sie an den Schwellenfüßen aus.", [6], right)
add(front, [p(43093, 1, -30, y, -120) for y in (-150, -110)] + [p(6536, 71, -20, y, -120) for y in (-150, -110)] + [p(2780, 0, -20, y, -130, Z) for y in (-90, -130)] + [p(6558, 1, 0, y, -120, Z) for y in (-90, -130)] + [p(32523, 0, 0, y, -140, along_x) for y in (-90, -130)],
    "Fit the cross blocks to the leg on blue axle pins. At the rear, join the inner leg to the left post with two short black bars. Use blue pins through three layers."
    "|Fest kryssblokkene på blå akselpinner. Fest det innerste beinet til venstre stolpe bak med to svarte bjelker. Bruk blå pinner gjennom tre lag."
    "|Установите соединители на синие полуоси. Сзади соедините внутреннюю ножку с левой стойкой двумя чёрными балками. Синие штифты проходят три слоя."
    "|Stecke die Kreuzverbinder auf blaue Achsstifte. Verbinde hinten das innere Bein und den linken Pfosten mit zwei kurzen schwarzen Trägern. Blau geht durch drei Lagen.", [7, 4], front)
add(front, [p(2780, 0, 0, -170, -110, Z), p(2780, 0, 0, -210, -110, Z), p(32526, 71, 80, -170, -120, "YzX"), p(32073, 71, 80, -170, -100, Z), p(3713, 71, 80, -170, -140)],
    "Pin the sensor arm to the left post. Pass a 5L shaft through the far end, with one bush behind."
    "|Fest sensorarmen til venstre stolpe. Før en 5L-aksel gjennom den frie enden med en bøssing bak."
    "|Закрепите кронштейн на левой стойке. На свободном конце пропустите ось 5L со втулкой сзади."
    "|Stecke den Sensorarm links an. Führe eine 5L-Achse durch das freie Ende und sichere sie hinten mit einer Buchse.", [4], low)
add(face, [p(6536, 71, 80, -170, z, "zYx") for z in (-100, -80)] + [p(3713, 71, 80, -170, -60)],
    "Slide two cross blocks on with round holes up. Add the front bush."
    "|Skyv på to kryssblokker med runde hull øverst. Sett på den fremre bøssingen."
    "|Наденьте два соединителя круглыми отверстиями вверх. Добавьте переднюю втулку."
    "|Schiebe zwei Kreuzverbinder mit den runden Löchern nach oben auf. Setze vorne die Buchse ein.", [9], right)
add(face, [p(43093, 1, 90, -190, -100), p(2780, 0, 90, -190, -80), p(95648, 15, 100, -190, -100, "XyZ")],
    "Seat the blue axle end in the sensor cross and black pin in the front hole. Face the red button towards the leaf."
    "|Sett den blå akselenden i krysset og svart pinne i fremste hull. Vend den røde knappen mot dørbladet."
    "|Синий конец оси вставьте в крест датчика, чёрный штифт в переднее отверстие. Кнопку направьте к створке."
    "|Setze das blaue Achsende ins Sensorkreuz und den schwarzen Stift ins vordere Loch. Der rote Taster zeigt zum Türblatt.", [10], (.6, .6, 1))
add(face, [p(64179, 71, 160, y, 0, "yzx") for y in (-90, -190, -290)],
    "Build the leaf separately. Stack three open frames with their long sides horizontal."
    "|Bygg dørbladet separat. Legg tre åpne rammer over hverandre med langsidene vannrett."
    "|Отдельно соберите створку. Расположите три открытые рамки длинными сторонами горизонтально."
    "|Baue das Türblatt separat. Lege drei offene Rahmen mit den langen Seiten waagerecht übereinander.", [], front)
add(face, [p(2780, 0, x, y, 10, Z) for x in (100, 220) for y in (-50, -130, -150, -230, -250, -330) if (x, y) != (100, -230)] + [p(32278, 15, x, -190, 20, upright) for x in (100, 220)],
    "Pin two white stiles across the frame corners. Leave the left corner above the middle opening for the handle."
    "|Fest to hvite stolper over hjørnene. La venstre hjørne over midtåpningen stå ledig til håndtaket."
    "|Соедините углы двумя белыми стойками. Оставьте левый угол над средним проёмом для ручки."
    "|Verbinde die Ecken mit zwei weißen Leisten. Lass die linke Ecke über dem mittleren Fenster für den Griff frei.", [12], (1, -.2, .5))
add(face, [p(3705, 0, 100, -230, 20, Z), p(32123, 14, 100, -230, -15), p(3713, 71, 100, -230, 40), p(32123, 14, 100, -230, 55)],
    "Fit the handle shaft. A yellow half bush behind the leaf meets the button. Fit a full and half bush in front."
    "|Sett i håndtaksakselen. En gul halv bøssing bak møter knappen. Sett en hel og en halv bøssing foran."
    "|Вставьте ось ручки. Сзади жёлтая полувтулка касается кнопки. Спереди поставьте втулку и полувтулку."
    "|Setze die Griffachse ein. Hinten trifft eine gelbe Halbbuchse auf den Taster. Vorne sitzen eine ganze und eine halbe Buchse.", [11], left)
add(face, [p(3673, 71, 200, y, 0, Y) for y in (-40, -340)],
    "Seat the lower smooth hinge pin in the second vertical bore from the right. Match the top pin on the same axis."
    "|Sett den glatte nedre hengselpinnen i andre loddrette hull fra høyre. Sett den øvre på samme akse."
    "|Вставьте нижний гладкий штифт во второе вертикальное отверстие справа. Верхний установите на той же оси."
    "|Setze den unteren glatten Stift ins zweite senkrechte Loch von rechts. Richte den oberen auf derselben Achse aus.", [1, 12], low)
add(rear, deck(top) + rail(top) + [p(2780, 0, 100, -340, -80, Y), p(32316, 71, 100, -330, -60)] + [p(6558, 1, x, top, -100, Z) for x in ends],
    "Assemble the header like the sill with a 5L stop underneath, lower it over the hinge and fit both rear pins. The handle provides manual drive. Inspect gaps only, with power off."
    "|Bygg overstykket som terskelen med en 5L-stopper under, senk det over hengslet og sett i bakpinnene. Håndtaket driver døren manuelt. Kontroller bare klaringen uten strøm."
    "|Соберите верх как порог с упором 5L снизу, опустите на петлю и закрепите сзади. Привод ручной, за рукоятку. Без питания проверьте только зазоры."
    "|Baue den Sturz wie die Schwelle mit 5L-Anschlag darunter, senke ihn über das Scharnier und stecke hinten beide Stifte ein. Der Griff dient als Handantrieb. Prüfe nur die Abstände, stromlos.", [15], front)

# Show just the axle pins on the inner foot before the cross blocks cover them.
steps[7]["focus"] = steps[6]["rows"] + steps[7]["rows"][:2]
steps[7]["detail_eye"] = right
finish("SecurityDoor · Three lights", (.46, -.35, 1))

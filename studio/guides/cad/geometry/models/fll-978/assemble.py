"""Opposed clock motors. The front is -Z and the fixed dial lies in XY."""
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from assembly import basis
from fieldguide import build

source = "https://www.fllcasts.com/materials/978-chronos-lego-mindstorms-ev3-clock-robot"
steps = []
sides = (-1, 1)


def p(pid, colour, x, y, z, axis="xyz"):
    rot = basis(axis) if isinstance(axis, str) else axis
    a, b, c, d, e, f, g, h, i = rot
    assert abs(a*(e*i-f*h) + b*(f*g-d*i) + c*(d*h-e*g) - 1) < 1e-7, (pid, axis)
    return (pid, colour, x, y, z, rot)


def add(view, parts, en, nb, ru, de, detail=None, earlier=()):
    n = sum(len(s["parts"]) for s in steps)
    row = dict(eye=view, parts=parts, text=[en, nb, ru, de],
               source="FLLCasts 978 · independent classroom variant")
    if detail:
        include = [i for k in earlier for i in steps[k-1]["indices"]]
        row.update(focus=include + list(range(n, n+len(parts))), detail_eye=detail)
    row["indices"] = list(range(n, n+len(parts)))
    steps.append(row)


front = [.35, -.4, -1]
rear = [-.45, -.3, 1]
end = [1, -.38, -.24]
under = [-.4, 1, -.48]

# One drive and its hand per side. The two anti-rotation pins enter the
# red disc, not its stationary housing. The 6L cross axles never meet.
add(front, [p(95658, 15, 0, 0, d*80, "ZxY") for d in sides],
    "Stand both motors on their socket ends. Face the red hubs together. Keep five modules clear between the inner faces.",
    "Still motorene med kontaktene ned. Vend de røde navene mot hverandre. La det være fem moduler mellom innsiden av navene.",
    "Поставьте моторы разъёмами вниз. Обратите красные ступицы друг к другу. Оставьте между их внутренними гранями пять модулей.",
    "Stelle beide Motoren mit den Buchsen nach unten. Die roten Naben zeigen zueinander. Lasse fünf Module zwischen den Innenflächen.")
add(rear, [p(6558, 1, x, y, d*40, "zxy" if d < 0 else "ZxY")
           for d, x, y in [(-1, -20, 0), (-1, 20, 0), (1, 0, -20), (1, 0, 20)]] +
    [p(32523, 4, 0, 0, -40, "yzx"), p(32523, 4, 0, 0, 40, "xZy")],
    "Work on the loose motors. Press the short ends of two blue pins into each inner red disc. Use left and right holes in front, top and bottom at the back. Fit a red 3L spacer on each pair.",
    "Arbeid med løse motorer. Trykk kortendene på to blå pinner inn i hver indre røde skive. Bruk sidehullene foran og hullene over og under bak. Sett en rød 3L-bjelke på hvert par.",
    "Работайте с отдельными моторами. В каждый внутренний диск вставьте короткие концы двух синих штифтов. Спереди используйте левое и правое отверстия, сзади верхнее и нижнее. Наденьте на каждую пару красную балку 3L.",
    "Arbeite an den losen Motoren. Drücke die kurzen Enden zweier blauer Stifte in jede innere rote Scheibe. Nutze vorn die seitlichen Löcher und hinten die oberen und unteren. Setze je einen roten 3L-Abstandhalter auf.",
    [.85, -.4, -.6])
add(front, [p(32316, 71, 20, 0, -20, "yzx"), p(32524, 71, 0, -40, 20, "xZy")],
    "Point the 5L hand right on the front spacer. Point the 7L hand up on the rear spacer. Press holes 1 and 3 from the short tail onto both pins. Keep both spacers in place to clear the motor cases.",
    "La 5L-viseren peke mot høyre foran og 7L-viseren opp bak. Trykk hull 1 og 3 fra den korte enden på pinnene. Begge røde avstandsstykkene må sitte på for å gå klar av motorhusene.",
    "На передней прокладке направьте стрелку 5L вправо, на задней стрелку 7L вверх. Наденьте отверстия 1 и 3 от короткого хвоста на штифты. Обе красные прокладки нужны для зазора до корпусов.",
    "Richte den 5L-Zeiger vorn nach rechts und den 7L-Zeiger hinten nach oben. Drücke Loch 1 und 3 vom kurzen Ende auf beide Stifte. Beide roten Abstandhalter halten die Zeiger von den Gehäusen frei.",
    rear, [2])
add(end, [p(3706, 0, 0, 0, d*70, "zxy") for d in sides] +
    [p(3713, 71, 0, 0, d*120) for d in sides],
    "Put a grey bush on one end of each 6L axle. Insert each axle from outside through its hub, spacer and hand hole 2. Seat the bush against the red disc. The inner axle tips are flush with the hands, one module apart.",
    "Sett en grå bøssing på én ende av hver 6L-aksel. Før akslene utenfra gjennom nav, avstandsstykke og hull 2 i viserne. Press bøssingene mot de røde skivene. Innsiden av akslene ligger i flukt med viserne, én modul fra hverandre.",
    "Наденьте серую втулку на один конец каждой оси 6L. Вставьте оси снаружи через ступицу, прокладку и отверстие 2 стрелки. Доведите втулки до красных дисков. Внутренние концы осей вровень со стрелками на расстоянии одного модуля.",
    "Setze je eine graue Buchse ans Ende jeder 6L-Achse. Führe die Achsen von außen durch Nabe, Abstandhalter und Zeigerloch 2. Drücke die Buchsen an die roten Scheiben. Die inneren Achsenden schließen bündig mit den Zeigern ab und liegen ein Modul auseinander.",
    [1, -.22, .5], [3])
add(front, [p(32009, 15, x, y, 0, axis) for x, y, axis in
            [(-160, -160, "yZX"), (160, -160, "XZY"), (160, 160, "YZx"), (-160, 160, "xZy")]],
    "On the table arrange four double bends in a square. From the top left the longer legs run right, down, left and up. Leave three empty positions in each gap.",
    "Legg fire dobbeltvinkler i en firkant på bordet. Fra øvre venstre hjørne går de lange armene mot høyre, ned, til venstre og opp. La tre plasser stå åpne per side.",
    "Разложите на столе четыре двойных уголка квадратом. От левого верхнего угла длинные плечи идут вправо, вниз, влево и вверх. В каждом промежутке оставьте три свободные позиции.",
    "Lege vier Doppelwinkel als Quadrat auf den Tisch. Von links oben verlaufen die langen Schenkel nach rechts, unten, links und oben. Lasse je drei Plätze frei.",
    [.12, -.12, -1])
add(front, [p(11478, 0, x, y, -15, ax) for x, y, ax in
            [(40, -160, "yzx"), (-40, 160, "yzx"), (160, 40, "xZy"), (-160, -40, "xZy")]],
    "Lay a thin black 5L link over each gap. Match the end crosses. The three round holes in each link stay empty.",
    "Legg et tynt svart 5L-ledd over hver åpning. Rett inn kryssene i endene. La de tre runde hullene i hvert ledd stå åpne.",
    "Накройте каждый зазор тонкой чёрной планкой 5L. Совместите крайние кресты. Оставьте три круглых отверстия каждой планки пустыми.",
    "Lege je einen dünnen schwarzen 5L-Verbinder über die Lücken. Richte die Endkreuze aus. Die drei runden Löcher bleiben jeweils frei.",
    rear, [5])
add(front, [p(32062, 4, x, y, -10, "zxy") for x, y in
            [(0, -160), (80, -160), (-80, 160), (160, 0), (160, 80), (-160, -80), (-160, 0)]],
    "Insert seven red axles from the front, flush at the back. Save the cross on the centreline directly below the hubs for the long black shaft.",
    "Sett inn sju røde aksler forfra, i flukt med baksiden. Spar krysset rett under navene på midtlinjen til den lange svarte akselen.",
    "Вставьте спереди семь красных осей заподлицо с задней стороной. Крест внизу прямо под ступицами оставьте для длинной чёрной оси.",
    "Stecke sieben rote Achsen von vorn ein, hinten bündig. Halte das Kreuz mittig unter den Naben für die lange schwarze Achse frei.",
    [.25, .4, -1], [5, 6])
add(end, [p(3708, 0, 0, 160, 0, "zxy")] +
    [p(3713, 71, 0, 160, z) for z in (-40, 20, 40)] +
    [p("32123a", 14, 0, 160, z) for z in (-115, -25, 115)],
    "Thread the 12L shaft through the lower cross. Inside the front fork fit a full bush then a half bush against the black link. Use two full bushes behind the dial. Slide on the motors by the middle fork crosses. Cap both outer ends with yellow half bushes.",
    "Tre 12L-akselen gjennom det nederste krysset. Fra fremre gaffel setter du en hel og så en halv bøssing mot det svarte leddet. Bruk to hele bak skiven. Skyv motorene inn på midtkryssene i gaflene. Sett gule halvbøssinger ytterst.",
    "Проденьте ось 12L через нижний крест. Между передней вилкой и чёрной планкой поставьте целую втулку и половинку. Сзади поставьте две целые. Надвиньте моторы средними крестами вилок на ось. Закройте концы жёлтыми полувтулками.",
    "Führe die 12L-Achse durch das untere Kreuz. Von der vorderen Gabel aus folgen eine ganze und eine halbe Buchse bis zum schwarzen Verbinder. Hinten sitzen zwei ganze Buchsen. Schiebe die Motoren mit den mittleren Gabelkreuzen auf. Sichere außen mit gelben Halbbuchsen.",
    [-1, .45, -.15])
add(under, [p(2780, 0, x, 210, d*80, "yXz") for d in sides for x in (-100, -20)],
    "Turn the assembly over. In each row of three holes below a motor use the middle hole. Keep both socket openings clear.",
    "Snu enheten. Bruk midthullet i hver rad med tre hull under motorene. Hold begge kontaktene frie.",
    "Переверните узел. Под моторами вставьте штифты в среднее отверстие каждого ряда из трёх. Оставьте разъёмы открытыми.",
    "Drehe die Einheit um. Nutze unter den Motoren jeweils das mittlere Loch jeder Dreierreihe. Halte beide Buchsen frei.",
    [.2, 1, .35], [1])
add(front, [p(64178, 71, x, 260, 0, "yXz") for x in (-100, -20)],
    "Span both motors with two upright 5 × 11 frames. Seat the two outer pins of each row through the frame edges, one hole in from each end. Leave the motor casings between the frames.",
    "Forbind motorene med to stående 5 × 11-rammer. Fest pinnene i kanthullene én plass fra hver ende. La motorhusene ligge mellom rammene.",
    "Соедините оба мотора двумя вертикальными рамками 5 × 11. Закрепите штифты в торцевых отверстиях в одном шаге от концов. Корпуса моторов находятся между рамками.",
    "Verbinde beide Motoren mit zwei aufrechten 5 × 11-Rahmen. Nutze die Randlöcher einen Platz von den Enden entfernt. Die Motorgehäuse liegen zwischen den Rahmen.",
    rear, [9])
add(under, [p(2780, 0, x, 310, d*80, "yXz") for d in sides for x in (-100, -20)] +
    [p(32278, 15, 40, 320, d*80, "Zyx") for d in sides],
    "Mirror the four upper pin positions underneath. Press on two white feet by holes 1 and 5 from the left. Both feet extend to the right.",
    "Gjenta de fire pinneplasseringene under rammene. Sett på to hvite føtter i hull 1 og 5 fra venstre. Begge stikker ut mot høyre.",
    "Повторите снизу расположение четырёх верхних штифтов. Прижмите две белые опоры отверстиями 1 и 5 слева. Обе выступают вправо.",
    "Wiederhole die vier oberen Stiftpositionen unten. Drücke zwei weiße Füße mit Loch 1 und 5 von links auf. Beide ragen nach rechts.",
    [.8, .48, -.4], [10])
add([.4, -1, .55], [p(2780, 0, x, 310, d*80, "yXz") for d in sides for x in (60, 160)] +
    [p(41239, 71, x, 300, 0) for x in (60, 160)],
    "Join the feet with two grey 13L rails. Use holes 9 and 14 on the feet and hole 3 from each end of both rails.",
    "Bind føttene sammen med to grå 13L-bjelker. Bruk hull 9 og 14 i føttene og hull 3 fra hver ende av bjelkene.",
    "Свяжите опоры двумя серыми балками 13L. На опорах используйте отверстия 9 и 14, на балках третьи от каждого конца.",
    "Verbinde die Füße mit zwei grauen 13L-Trägern. Nutze Fußlöcher 9 und 14 sowie Loch 3 von jedem Trägerende.",
    under, [11])
add(end, [p(2780, 0, x, 290, d*120, "yXz") for d in sides for x in (60, 160)],
    "Fit upright pins at the four rail tips. Check the dial clears the future screen. Leave the space beside the hands empty.",
    "Sett loddrette pinner i alle fire ender. Sjekk at skiven går klar av skjermen. La området ved viserne være tomt.",
    "Поставьте вертикальные штифты на четыре конца балок. Проверьте зазор над будущим экраном. Оставьте пространство у стрелок свободным.",
    "Setze aufrechte Stifte an die vier Trägerenden. Prüfe den Platz für das Display unter dem Zifferblatt. Halte den Zeigerraum frei.",
    [.65, -.4, .7], [12])
add(front, [p(95646, 15, 120, 200, 0)],
    "Lower the EV3 with inputs 1–4 forward. Use the outer left and middle right underside holes at each end. Sight along the two hand planes. Leave power off.",
    "Senk EV3 med inngang 1–4 frem. Bruk ytterste venstre og midtre høyre hull under hver ende. Se langs de to viserplanene. La strømmen være av.",
    "Опустите EV3 входами 1–4 вперёд. Внизу с каждого края используйте крайнее левое и среднее правое отверстия. Посмотрите вдоль плоскостей стрелок. Не включайте питание.",
    "Senke den EV3 mit Eingängen 1–4 nach vorn ab. Nutze unten je das äußere linke und mittlere rechte Loch. Peile entlang beider Zeigerebenen. Lasse den Strom aus.",
    under, [12, 13])

for step in steps:
    del step["indices"]

build(__file__, "Chronos · 978", "ev3-rbf contributors (challenge by FLLCasts)", source, steps,
      cover=[.42, -.38, -1], front=[.07, -.06, -1],
      back=[-.32, -.25, 1], underside=under)

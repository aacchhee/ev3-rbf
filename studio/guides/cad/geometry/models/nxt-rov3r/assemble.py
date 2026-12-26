"""Generate NXT Rov3r from loose parts, using the final raised fork for display."""
from collections import Counter
from functools import partial
from math import atan2, degrees
import json
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from assembly import (part as add, tilt, black, blue, red, white, orange, grey, dark,
                      nxt_motor, driven_wheel)

rows = ['0 NXT Rov3r - photographic reconstruction',
        '0 Name: model.ldr', '0 Author: Brick Studio, after Ahmad Sahar / Tomafuwi Productions',
        '0 Original design (c) 2020 EV3Lessons.com. Adaptation CC BY-NC-SA 4.0.',
        '0 https://creativecommons.org/licenses/by-nc-sa/4.0/',
        '0 https://ev3lessons.com/RobotDesigns/instructions/NXTRov3r.pdf',
        '0 See AUDIT.md for placement assumptions. +Z front, +Y down.']
part = partial(add, rows)
steps = []


def stage(page, eye, en, nb, ru, de, first=1):
    """The camera can isolate a loose module until it joins the chassis."""
    if steps:
        rows.append('0 STEP')
    rows.append(f'0 // Page {page}. {en}')
    step = dict(page=page, eye=eye, text=[en, nb, ru, de])
    if first != 1:
        step['first'] = first
    steps.append(step)


front = [.8, -.7, 1]
rear = [-.75, -.6, -1]
top = [.4, -1.4, .5]
for s, offset in ((1, 0), (-1, 11)):
    out = 'xyz' if s == 1 else 'XyZ'
    inward = 'XyZ' if s == 1 else 'xyz'
    eye = [s, -.62, .64]
    start = len(steps) + 1
    stage(4 + offset, [s, -.9, .4],
          "On a bare motor, pin the dark L upright through the rearmost top hole. Slide the 8L axle outwards through the orange hub.",
          "Fest den mørke L-bjelken stående i bakerste topphull på en løs motor. Skyv 8L-akselen utover gjennom det oransje navet.",
          "На отдельном моторе закрепите тёмный уголок стойкой вверх в заднем верхнем отверстии. Проденьте ось 8L через оранжевую ступицу наружу.",
          "Stecke den dunklen Winkel aufrecht ins hinterste obere Loch eines einzelnen Motors. Schiebe die 8L-Achse nach außen durch die orange Nabe.", start)
    nxt_motor(part, s)
    part(32526, dark, s*40, -40, 0, 'YXZ')
    part(6558, blue, s*60, -40, -60, out)
    part(55013, dark, s*110, 0, 0, inward)

    stage(5 + offset, eye,
          "Fit a second long blue pin at the front top hole. On the white beam, point the bend down and the short black pin inwards. Leave the middle motor hole open.",
          "Sett en ny lang blå pinne i fremste topphull. Vend knekken på den hvite bjelken ned og den svarte pinnen innover. La det midterste motorhullet stå åpent.",
          "Вставьте второй длинный синий штифт в переднее верхнее отверстие. Направьте изгиб белой балки вниз, чёрный штифт внутрь. Оставьте среднее отверстие мотора свободным.",
          "Stecke einen zweiten langen blauen Stift ins vordere obere Loch. Richte den Knick des weißen Balkens nach unten und den schwarzen Stift nach innen. Lass das mittlere Motorloch frei.", start)
    part(6558, blue, s*80, -40, -20, out)
    part(2780, black, s*70, -40, 40)
    part(32271, white, s*80, -40, -80, 'yXz')

    bracket = len(steps) + 1
    stage(7 + offset, [-s, -.48, .72],
          "Prepare the dark 2 × 4 angle separately. Aim one black pin each way. The blue axle pin fits the cross hole. Put the long blue pin at the short tip.",
          "Bygg den mørke 2 × 4-vinkelen separat. Vend de svarte pinnene hver sin vei. Sett den blå akselpinnen i krysshullet og den lange blå pinnen i den korte enden.",
          "Отдельно соберите тёмный уголок 2 × 4. Направьте чёрные штифты в разные стороны. Вставьте синий штифт с осью в крестовое отверстие, длинный синий в короткое плечо.",
          "Bereite den dunklen 2 × 4-Winkel einzeln vor. Richte die schwarzen Stifte entgegengesetzt aus. Setze den blauen Achsstift ins Kreuzloch und den langen blauen Stift ans kurze Ende.", bracket)
    part(32140, dark, s*100, 20, 0, 'zXY')
    part(6558, blue, s*80, -40, 20, inward)
    part(2780, black, s*90, -40, 0)
    part(2780, black, s*110, -20, 0)
    part(43093, blue, s*110, 20, 0, inward)

    stage(9 + offset, eye,
          "Add the dark three-hole beam outside the angle. Slide both over the drive axle and press the upper pins into the white beam.",
          "Sett den mørke trehullsbjelken utenpå vinkelen. Tre begge på drivakselen og trykk de øvre pinnene inn i den hvite bjelken.",
          "Прикрепите снаружи тёмную балку с тремя отверстиями. Наденьте узел на ведущую ось и вдавите верхние штифты в белую балку.",
          "Setze den dunklen Dreilochbalken außen auf den Winkel. Schiebe beides über die Antriebsachse und drücke die oberen Stifte in den weißen Balken.", start)
    part(32523, dark, s*120, 0, 0, 'zxy')

    stage(12 + offset, eye,
          "Fit a black pin and a blue axle pin at the white bend. Join the grey arm with its stopped 4L axle pointing outwards. The other side is a mirror image.",
          "Sett en svart pinne og en blå akselpinne i den hvite knekken. Monter den grå armen med 4L-akselen med stopp vendt utover. Den andre siden er speilvendt.",
          "У изгиба белой балки поставьте чёрный штифт и синий штифт с осью. Закрепите серый рычаг осью 4L с упором наружу. Вторая сторона зеркальная.",
          "Setze einen schwarzen Stift und einen blauen Achsstift in den weißen Knick. Befestige den grauen Arm mit der 4L-Stoppachse nach außen. Die Gegenseite ist spiegelbildlich.", start)
    part(2780, black, s*90, -24, 52)
    # Match the inclined cross bore at the end of the white 32271.
    part(43093, blue, s*90, -8, 64, tilt(inward, -degrees(atan2(4, 3))))
    part(32348, grey, s*100, 8, 136, 'YXZ')
    part(87083, dark, s*130, 8, 136, inward)

stage(27, [.6, -.92, 1],
      "Pass the grey 7L axle through the bottom of the black upright. Put a two-hole link on each side. Both links point forward and their black pins point out.",
      "Tre den grå 7L-akselen gjennom bunnen av den svarte stolpen. Sett en tohullsbjelke på hver side. Begge peker fremover med svarte pinner utover.",
      "Проденьте серую ось 7L в нижнее отверстие чёрной стойки. Наденьте по короткой балке с каждой стороны. Балки направьте вперёд, чёрные штифты наружу.",
      "Schiebe die graue 7L-Achse unten durch die schwarze Stütze. Setze je einen Zweilochbalken auf beide Seiten. Beide zeigen nach vorn, die schwarzen Stifte nach außen.", first=11)
part(44294, grey, 0, -40, -40)
part(32184, black, 0, -60, -40)
for s in (-1, 1):
    part(60483, black, s*20, -40, -40, 'yXz')
    part(2780, black, s*30, -40, -20)

stage(28, top,
      "Join the sides. Feed the grey axle through the middle top holes and the black pins into the dark inner beams. Slide the black 12L axle through the rear corners behind the upright.",
      "Føy sidene sammen. Før den grå akselen gjennom de midterste topphullene og pinnene inn i de mørke innerbjelkene. Skyv den svarte 12L-akselen gjennom de bakre hjørnene bak stolpen.",
      "Соедините боковины. Серая ось проходит через средние верхние отверстия, штифты входят в тёмные внутренние балки. Пропустите чёрную ось 12L через задние углы позади стойки.",
      "Verbinde beide Seiten. Führe die graue Achse durch die mittleren oberen Löcher und die Stifte in die dunklen Innenbalken. Schiebe die schwarze 12L-Achse hinter der Stütze durch die hinteren Winkel.")
part(3708, black, 0, -40, -80)

stage(31, [.24, -.8, 1],
      "Push blue axle pins into the two grey blocks. Press the blocks onto the projecting pins inside the white beams. The round blue ends face up.",
      "Sett blå akselpinner i de to grå klossene. Trykk klossene på pinnene på innsiden av de hvite bjelkene. De runde blå endene peker opp.",
      "Вставьте синие штифты с осью в два серых блока. Наденьте блоки на выступающие штифты с внутренней стороны белых балок. Круглые синие концы смотрят вверх.",
      "Stecke blaue Achsstifte in die beiden grauen Verbinder. Drücke die Verbinder innen auf die vorstehenden Stifte der weißen Balken. Die runden blauen Enden zeigen nach oben.")
for s in (-1, 1):
    part(42003, grey, s*60, -40, 40, 'YZx')
    part(43093, blue, s*60, -50, 60, 'yXz')

stage(32, front,
      "Press the white seven-hole beam onto those two pins. Leave all five middle holes clear.",
      "Trykk den hvite sjuhullsbjelken ned på pinnene. La de fem midterste hullene være åpne.",
      "Наденьте белую балку с семью отверстиями на оба штифта. Оставьте пять средних отверстий свободными.",
      "Drücke den weißen Siebenlochbalken auf beide Stifte. Lass die fünf mittleren Löcher frei.")
part(32524, white, 0, -60, 60, 'Zyx')

stage(34, [-1, -.8, .5],
      "Start the grey stop pins from outside at the tops of the dark uprights. Leave room for the third motor between them.",
      "Sett de grå stoppinnene litt inn fra utsiden øverst på de mørke stolpene. La det være plass til den tredje motoren imellom.",
      "Наживите серые штифты с упором снаружи вверху тёмных стоек. Оставьте между ними место для третьего мотора.",
      "Setze die grauen Stoppstifte oben von außen in die dunklen Stützen ein. Lass dazwischen Platz für den dritten Motor.")
for s in (-1, 1):
    part(32054, grey, s*40, -80, -80, 'XyZ' if s == 1 else 'xyz')

stage(35, [1, -.35, .55],
      "Lower the lift motor with its hub forward. Seat the pins at the back. Pass the 3L axle through the front pair of lugs and the black upright, skipping the middle pair.",
      "Senk løftemotoren med navet fremover. Trykk inn pinnene bak. Tre 3L-akselen gjennom fremre festepunkt på begge sider og den svarte stolpen. Hopp over det midterste paret.",
      "Опустите подъёмный мотор ступицей вперёд. Зафиксируйте заднюю пару отверстий штифтами. Проденьте ось 3L через переднюю пару и чёрную стойку. Среднюю пару оставьте свободной.",
      "Setze den Hubmotor mit der Nabe nach vorn ein. Drücke die Stifte hinten ein. Führe die 3L-Achse durch das vordere Laschenpaar und die schwarze Stütze. Das mittlere Paar bleibt frei.")
part(53787, white, 0, -100, 100, 'XYz')
part(4519, grey, 0, -80, -40)

stage(39, [-.95, -.4, 1],
      "Push a 9L axle into the short end of a bent arm and through the orange hub. The drawing shows the raised position from page 109.",
      "Tre en 9L-aksel gjennom den korte enden av en vinkelarm og det oransje navet. Tegningen viser løftet stilling fra side 109.",
      "Проденьте ось 9L через короткий конец изогнутого рычага и оранжевую ступицу. Здесь показано поднятое положение со страницы 109.",
      "Schiebe eine 9L-Achse durch das kurze Ende eines gebogenen Arms und die orange Nabe. Die Zeichnung zeigt die angehobene Stellung von Seite 109.")
part(60485, grey, 0, -100, 100)
part(32009, grey, 80, -100, 180, tilt('YXZ', 90))

stage(40, front,
      "Fit the second arm parallel to the first. Join the long ends with the other 9L axle. Check both ends sit flush.",
      "Monter den andre armen parallelt med den første. Koble de lange endene sammen med den andre 9L-akselen. Sjekk at begge endene flukter.",
      "Поставьте второй рычаг параллельно первому. Соедините длинные концы второй осью 9L. Проверьте, что концы оси стоят заподлицо.",
      "Setze den zweiten Arm parallel zum ersten auf. Verbinde die langen Enden mit der zweiten 9L-Achse. Prüfe, ob beide Enden bündig sind.")
part(60485, grey, 0, -260, 180)
part(32009, grey, -80, -100, 180, tilt('YXZ', 90))

stage(43, [.85, -.5, -.65],
      "Put a black pin at each lower bend. Mirror the grey corner blocks at the tops. Each leaves two pins pointing up.",
      "Sett en svart pinne i hver nedre knekk. Monter de grå hjørneklossene speilvendt på toppen. To pinner skal peke opp fra hver kloss.",
      "Вставьте по чёрному штифту у нижних изгибов. Сверху зеркально установите серые уголки, по два штифта вверх.",
      "Setze je einen schwarzen Stift am unteren Knick ein. Montiere die grauen Eckverbinder oben spiegelbildlich mit je zwei Stiften nach oben.", first=19)
for s in (-1, 1):
    part(32009, grey, s*100, -40, 0, 'ZXy')
    part(2780, black, s*90, -40, -40)
    part(55615, grey, s*80, -180, 0, 'ZYX' if s == 1 else 'zYx')

stage(46, rear,
      "Fit both braces over the black axle ends and pin them to the white beams. Press the nine-hole bar onto the four upper pins.",
      "Tre begge stagene på endene av den svarte akselen og fest dem i de hvite bjelkene. Trykk nihullsbjelken på de fire øvre pinnene.",
      "Наденьте обе стойки на концы чёрной оси и закрепите на белых балках. На четыре верхних штифта наденьте балку с девятью отверстиями.",
      "Stecke die Streben auf die schwarze Achse und befestige sie an den weißen Balken. Drücke den Neunlochbalken auf die vier oberen Stifte.")
part(40490, white, 0, -200, 0, 'Zyx')

for s, page in ((1, 48), (-1, 50)):
    stage(page, [s, -.38, .52],
          "Fit a tyre to a rim. Slide the wheel onto this axle with the spokes out. Add the orange pointer.",
          "Sett et dekk på en felg. Skyv hjulet inn på denne akselen med eikene ut. Sett på den oransje viseren.",
          "Наденьте шину на обод. Установите колесо спицами наружу. Закрепите оранжевый указатель.",
          "Ziehe einen Reifen auf eine Felge. Stecke das Rad mit den Speichen nach außen auf diese Achse. Setze den orangefarbenen Zeiger auf.")
    driven_wheel(part, s)
    part(41669, orange, s*188, 0, 0, 'zXY')

stage(52, [.52, -.4, 1],
      "Start the rear frame separately. Place pins in holes 1, 5, 7 and 11 of both white bars. On the lower bar, add four pins facing the other way in holes 2, 4, 8 and 10.",
      "Bygg bakrammen separat. Sett pinner i hull 1, 5, 7 og 11 på begge hvite bjelker. Sett fire pinner motsatt vei i hull 2, 4, 8 og 10 på den nederste.",
      "Отдельно соберите заднюю раму. Поставьте штифты в отверстия 1, 5, 7 и 11 обеих белых перекладин. На нижней вставьте ещё четыре с другой стороны в отверстия 2, 4, 8 и 10.",
      "Baue den Heckrahmen separat. Stecke Stifte in die Löcher 1, 5, 7 und 11 beider weißen Balken. Setze unten vier weitere von der Gegenseite in die Löcher 2, 4, 8 und 10.", first=23)
for y in (0, -80):
    part(32525, white, 0, y, -220, 'yzx')
    for x in (-100, -20, 20, 100):
        part(2780, black, x, y, -230, 'zxy')
for x in (-80, -40, 40, 80):
    part(2780, black, x, 0, -210, 'zxy')

stage(53, [.41, -.26, -1],
      "Bridge both bars with the grey five-hole beams. Fit white rails outside, using holes 1 and 5 from the bottom. Put a forward-facing pin in each top hole.",
      "Koble bjelkene sammen med de grå femhullsbjelkene. Fest de hvite sideskinnene i hull 1 og 5 nedenfra. Sett en pinne fremover i hvert topphull.",
      "Соедините перекладины серыми балками с пятью отверстиями. По краям закрепите белые стойки через отверстия 1 и 5 снизу. В верхние отверстия вставьте штифты вперёд.",
      "Verbinde die Balken mit den grauen Fünflochbalken. Befestige außen die weißen Streben an Loch 1 und 5 von unten. Stecke oben je einen Stift nach vorn.", first=23)
for s in (-1, 1):
    part(32316, grey, 20*s, -40, -240, 'xZy')
    part(32525, white, 100*s, -100, -240, 'xZy')
    part(2780, black, 100*s, -200, -230, 'zxy')

stage(56, [.78, -.7, -.7],
      "Press the rear frame onto both motors as on page 54. For the caster, put a half bush and a full bush on one 5L axle. Slide the bare rim over the full bush and add the other half bush.",
      "Fest bakrammen på begge motorene som på side 54. Tre en halv og en hel foring på en 5L-aksel. Skyv felgen uten dekk over den hele foringen og sett på den andre halve foringen.",
      "Закрепите раму на моторах, как на странице 54. На ось 5L наденьте половинную и целую втулки. Надвиньте обод без шины на целую втулку и поставьте вторую половинную втулку.",
      "Drücke den Heckrahmen wie auf Seite 54 auf beide Motoren. Schiebe eine halbe und eine ganze Buchse auf eine 5L-Achse. Schiebe die Felge ohne Reifen über die ganze Buchse und ergänze die zweite halbe Buchse.", first=25)
part(32073, grey, 0, 20, -380)
part('32123a', grey, 25, 20, -380, 'Zyx')
part(3713, grey, 10, 20, -380, 'Zyx')
part(56145, grey, 0, 20, -380, 'Zyx')
part('32123a', grey, -25, 20, -380, 'Zyx')

stage(57, [.85, -.94, .46],
      "Pin a grey block outside each dark angle with two black pins. Put a red 2L axle in each block pointing up. Fit the angles onto the ends of the rim axle.",
      "Fest en grå kloss utenpå hver mørke vinkel med to svarte pinner. Sett en rød 2L-aksel opp fra hver kloss. Monter vinklene på endene av hjulakselen.",
      "Закрепите снаружи каждого тёмного уголка серый блок двумя чёрными штифтами. Поставьте красные оси 2L вверх. Наденьте уголки на концы оси обода.",
      "Befestige außen an jedem dunklen Winkel einen grauen Verbinder mit zwei schwarzen Stiften. Setze je eine rote 2L-Achse nach oben ein. Stecke die Winkel auf die Enden der Radachse.", first=26)
for s in (-1, 1):
    part(32526, dark, 40*s, 20, -380, 'Yxz')
    for z in (-340, -360):
        part(2780, black, 50*s, 20, z)
    part(42003, grey, 60*s, 20, -340, 'yZX')
    part(32062, red, 60*s, 10, -320, 'yXz')

stage(59, [.52, -.82, 1],
      "Add the upper grey links and short connectors. Slide the second 5L axle through both angles and all three connectors. The middle eye faces the chassis.",
      "Monter de øvre grå leddene og de korte koblingene. Før den andre 5L-akselen gjennom vinklene og alle tre koblingene. Det midterste øyet vender mot understellet.",
      "Поставьте верхние серые планки и короткие соединители. Проденьте вторую ось 5L через уголки и все три соединителя. Среднюю проушину направьте к шасси.",
      "Setze die oberen grauen Glieder und kurzen Verbinder ein. Schiebe die zweite 5L-Achse durch die Winkel und alle drei Verbinder. Das mittlere Auge zeigt zum Fahrgestell.", first=25)
for s in (-1, 1):
    part(42003, grey, 40*s, 0, -320, 'yXz' if s == 1 else 'Yxz')
    part(2780, black, 20*s, 0, -310, 'zxy')
    part(6536, grey, 20*s, -20, -300)
part(6536, grey, 0, -20, -300, 'xzY')
part(32073, grey, 0, -20, -300)

stage(62, [-.68, -.78, 1],
      "Sandwich the middle eye between the grey connectors. Insert the tan pivot pin vertically. Slide one 3L axle through each outer cross hole.",
      "Legg det midterste øyet mellom de grå koblingene. Sett den beige dreiepinnen loddrett gjennom. Tre en 3L-aksel gjennom hvert ytre krysshull.",
      "Поместите среднюю проушину между серыми соединителями. Вставьте бежевый поворотный штифт вертикально. Проденьте по оси 3L в наружные крестовые отверстия.",
      "Lege das mittlere Auge zwischen die grauen Verbinder. Setze den beigefarbenen Drehstift senkrecht ein. Schiebe je eine 3L-Achse durch die äußeren Kreuzlöcher.", first=25)
for y in (-40, 0):
    part(6536, grey, 0, y, -260, 'xZy')
    part(4519, grey, 0, y, -260)
part('32556b', 19, 0, -20, -280, 'yXz')

stage(65, [.34, -.47, 1],
      "Fit black blocks over both axle ends. Press their middle pins into the grey rear rails, one hole above the lower bar.",
      "Tre de svarte klossene over akselendene på begge sider. Trykk midtpinnene inn i de grå skinnene ett hull over den nedre tverrbjelken.",
      "По бокам наденьте чёрные блоки на концы осей. Вдавите центральные штифты в серые стойки на одно отверстие выше нижней перекладины.",
      "Stecke die schwarzen Verbinder auf die Achsenden. Drücke ihre mittleren Stifte ein Loch über dem unteren Querbalken in die grauen Streben.", first=25)
for s in (-1, 1):
    part(32184, black, 20*s, -20, -260)
    part(2780, black, 20*s, -20, -250, 'zxy')

stage(68, [-.4, -.64, -1],
      "Stack the dark three-hole beams. Use both long blue pins through their ends into the grey rails just below the upper bar.",
      "Legg de mørke trehullsbjelkene sammen. Fest dem i endene med to lange blå pinner i de grå skinnene rett under øvre tverrbjelke.",
      "Сложите вместе две тёмные балки с тремя отверстиями. Длинными синими штифтами закрепите концы на серых стойках под верхней перекладиной.",
      "Lege die dunklen Dreilochbalken aufeinander. Befestige die Enden mit zwei langen blauen Stiften an den grauen Streben direkt unter dem oberen Querbalken.")
for z in (-260, -280):
    part(32523, dark, 0, -60, z, 'yzx')
for s in (-1, 1):
    part(6558, blue, 20*s, -60, -260, 'Zyx')

stage(71, [.48, -.6, -1],
      "Fit blue axle pins into both ends of the black blocks. Press their round ends into holes 3, 5, 9 and 11 of the white 13L beam.",
      "Sett blå akselpinner i endene på de svarte klossene. Trykk de runde endene i hull 3, 5, 9 og 11 på den hvite 13L-bjelken.",
      "Вставьте синие штифты с осью в концы чёрных блоков. Круглые концы вдавите в отверстия 3, 5, 9 и 11 белой балки 13L.",
      "Stecke blaue Achsstifte in die Enden der schwarzen Verbinder. Drücke die runden Enden in die Löcher 3, 5, 9 und 11 des weißen 13L-Balkens.", first=31)
for s in (-1, 1):
    part(32184, black, s*60, -200, -240, 'zxy')
    for x in (40, 80):
        part(43093, blue, s*x, -200, -230, 'Zyx')
part(41239, white, 0, -200, -220, 'yzx')

stage(74, [-.52, -1, -1],
      "Attach the bar to the rear uprights. Set two black pins in the rear blocks and two in the front crossbar. All four point up.",
      "Fest bjelken på bakstolpene. Sett to svarte pinner i de bakre klossene og to i fremre tverrbjelke. Alle fire peker opp.",
      "Прикрепите балку к задним стойкам. Вставьте по два чёрных штифта в задние блоки и в переднюю перекладину. Все четыре смотрят вверх.",
      "Stecke den Balken auf die hinteren Stützen. Setze zwei schwarze Stifte in die hinteren Verbinder und zwei in den vorderen Querbalken. Alle vier zeigen nach oben.")
for s in (-1, 1):
    for z in (-240, 0):
        part(2780, black, s*60, -210, z, 'yXz')

stage(75, front,
      "Press the NXT onto all four pins with its motor sockets towards the fork. Follow pages 76–87 for the leads. Facing the fork, connect the left drive to C, the right to B and the lift to A.",
      "Trykk NXT-en på de fire pinnene med motorportene mot gaffelen. Følg side 76–87 for kablene. Sett forfra kobles venstre drivmotor til C, høyre til B og løftemotoren til A.",
      "Установите NXT на четыре штифта моторными портами к вилке. Проведите кабели, как на страницах 76–87. Если смотреть со стороны вилки, левый мотор подключите к C, правый к B, подъёмный к A.",
      "Drücke den NXT mit den Motorbuchsen zur Gabel auf alle vier Stifte. Verlege die Kabel wie auf den Seiten 76–87. Von vorn gesehen kommt der linke Antrieb an C, der rechte an B und der Hubmotor an A.")
part(53788, white, 0, -210, -120)

stage(89, [.83, -.65, 1],
      "Prepare two grey blocks with blue axle pins pointing up. Insert both long blue pins from the same side.",
      "Sett blå akselpinner opp i to grå klosser. Sett inn begge lange blå pinner fra samme side.",
      "Установите синие штифты с осью в два серых блока вверх. Вставьте оба длинных синих штифта с одной стороны.",
      "Setze blaue Achsstifte nach oben in zwei graue Verbinder. Schiebe beide langen blauen Stifte von derselben Seite ein.", first=34)
for s in (-1, 1):
    part(42003, grey, s*20, -40, 40, 'YZx')
    part(43093, blue, s*20, -50, 60, 'yXz')
for z in (20, 40):
    part(6558, blue, 0, -40, z)

stage(92, [.35, .74, 1],
      "Clamp the ultrasonic sensor between the blocks with the long pins. Press it under the white crossbeam, eyes forward. Route the lead to input 4.",
      "Fest ultralydsensoren mellom klossene med de lange pinnene. Trykk den under den hvite tverrbjelken med øynene fremover. Før kabelen til inngang 4.",
      "Закрепите ультразвуковой датчик между блоками длинными штифтами. Вставьте его снизу в белую перекладину глазами вперёд. Подключите ко входу 4.",
      "Befestige den Ultraschallsensor mit den langen Stiften zwischen den Verbindern. Drücke ihn von unten mit den Augen nach vorn an den weißen Querbalken. Verlege das Kabel zu Eingang 4.")
part(53792, dark, 0, -40, 40, 'xYZ')

stage(96, [.91, -.62, 1],
      "Prepare a dark L with two pins on the same face, one at the elbow and one beside it on the long arm.",
      "Sett to pinner på samme side av en mørk L-bjelke, én i hjørnet og én ved siden av på den lange armen.",
      "Поставьте два штифта с одной стороны тёмного уголка, в угол и в соседнее отверстие длинного плеча.",
      "Stecke zwei Stifte von derselben Seite in einen dunklen Winkel, einen am Knick und den zweiten daneben am langen Arm.", first=36)
part(32140, dark, 120, 8, 136, 'ZxY')
for y in (-52, -32):
    part(2780, black, 130, y, 136)

stage(98, [1, -.28, .6],
      "Facing the fork, fit this switch on your left. Slide the L onto the projecting axle with the button down. Connect to input 3. The free button needs about 2.4 mm of travel on a level surface. Check by hand.",
      "Sett forfra skal denne bryteren være til venstre. Tre L-bjelken på akselen med knappen ned. Koble til inngang 3. På flatt underlag må knappen kunne trykkes inn omtrent 2,4 mm. Kontroller for hånd.",
      "Если смотреть со стороны вилки, установите этот датчик слева. Наденьте уголок на ось кнопкой вниз. Подключите ко входу 3. На ровном полу кнопке нужен ход около 2,4 мм. Проверьте вручную.",
      "Setze diesen Taster von vorn gesehen links ein. Schiebe den Winkel mit dem Knopf nach unten auf die Achse. Verbinde ihn mit Eingang 3. Auf ebenem Boden braucht der Taster etwa 2,4 mm Hub. Prüfe dies von Hand.")
part(53793, white, 140, -32, 136, 'XZY')

stage(102, [-.75, -.76, .55],
      "Build the second dark L with pins in the same holes but pointing in opposite directions. The elbow pin faces the chassis.",
      "Bygg den andre mørke L-bjelken med pinnene i de samme hullene, men i motsatt retning av hverandre. Hjørnepinnen peker inn mot understellet.",
      "На втором тёмном уголке вставьте штифты в те же отверстия с противоположных сторон. Штифт в углу направьте к шасси.",
      "Stecke die Stifte am zweiten dunklen Winkel von entgegengesetzten Seiten in dieselben Löcher. Der Stift am Knick zeigt zum Fahrgestell.", first=38)
part(32140, dark, -120, 8, 136, 'YXZ')
part(2780, black, -130, 8, 96)
part(2780, black, -110, 8, 76)

stage(104, [-1, -.48, .7],
      "Attach the second switch on your right with its button forward. Seat the elbow pin in the grey arm. Connect to input 1 and keep all leads clear of the fork.",
      "Monter den andre bryteren til høyre med knappen fremover. Trykk hjørnepinnen inn i den grå armen. Koble til inngang 1 og hold kablene unna gaffelen.",
      "Поставьте второй датчик справа кнопкой вперёд. Вставьте угловой штифт в серый рычаг. Подключите ко входу 1. Отведите все кабели от вилки.",
      "Befestige den zweiten Taster rechts mit dem Knopf nach vorn. Drücke den Stift am Knick in den grauen Arm. Verbinde ihn mit Eingang 1 und halte alle Kabel von der Gabel fern.")
part(53793, white, -140, 8, 116, 'XyZ')

expected = Counter({
    '2780': 42, '43093': 12, '6558': 10, '42003': 8, '32184': 5, '6536': 5,
    '32526': 4, '32140': 4, '32523': 4, '32009': 4, '32525': 4, '53787': 3,
    '4519': 3, '56145': 3, '55013': 2, '32271': 2, '32348': 2, '87083': 2,
    '60483': 2, '60485': 2, '32054': 2, '55615': 2, '44309': 2, '41669': 2,
    '32316': 2, '32073': 2, '32123a': 2, '32062': 2, '53793': 2, '3708': 1,
    '44294': 1, '32524': 1, '40490': 1, '32556b': 1, '41239': 1, '53788': 1,
    '53792': 1, '3713': 1,
})
actual = Counter(r.split()[-1][:-4] for r in rows if r.startswith('1 '))
assert actual == expected, (expected - actual, actual - expected)
assert len(steps) == 39
for name, text in (('model.ldr', '\n'.join(rows)),
                   ('steps.json', json.dumps(steps, indent=2, ensure_ascii=False))):
    Path(__file__).with_name(name).write_text(text + '\n', encoding='utf8', newline='\n')
print(len(steps), 'stages,', actual.total(), 'part placements')

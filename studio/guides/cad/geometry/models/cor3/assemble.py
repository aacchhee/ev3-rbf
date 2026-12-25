"""Rebuild the photographed reference assembly in model.ldr. No network or extra packages."""
import json
from math import cos, sin, radians
from pathlib import Path


def basis(code):
    """Three local axes in world coordinates. Uppercase denotes a negative direction."""
    columns = [[(1 if k.islower() else -1) * int(k.lower() == c) for c in 'xyz'] for k in code]
    return sum(zip(*columns), ())


def tilt(code, degrees):
    """Pitch the assembly around its transverse X axis."""
    c, s = cos(radians(degrees)), sin(radians(degrees))
    m = basis(code)
    return (*m[:3], *(c*a - s*b for a, b in zip(m[3:6], m[6:])),
            *(s*a + c*b for a, b in zip(m[3:6], m[6:])))


def part(number, color, x, y, z, orientation='xyz'):
    matrix = basis(orientation) if isinstance(orientation, str) else orientation
    a,b,c,d,e,f,g,h,i = matrix
    assert abs(a*(e*i-f*h) + b*(f*g-d*i) + c*(d*h-e*g) - 1) < 1e-7, (number, orientation)
    values = ' '.join(f'{v:.6f}'.rstrip('0').rstrip('.') if abs(v) > 1e-6 else '0'
                      for v in (x, y, z, *matrix))
    line = f'1 {color} {values} {number}.dat'
    assert line not in rows
    rows.append(line)


# For 43093 the first letter gives the axle direction. The round pin faces the opposite way.
black, blue, red, yellow, white, orange, grey, dark = 0, 1, 4, 14, 15, 25, 71, 72
rows = ['0 COR3 - reference assembly',
        '0 Name: model.ldr', '0 Author: Brick Studio, after Michael Buss Andersen',
        '0 Original design (c) 2020 EV3Lessons.com. Adaptation CC BY-NC-SA 4.0.',
        '0 https://creativecommons.org/licenses/by-nc-sa/4.0/',
        '0 https://ev3lessons.com/RobotDesigns/instructions/COR3.pdf',
        '0 See AUDIT.md for placement assumptions. +Z front, +Y down.']
steps = []


def stage(page, eye, en, nb, ru, de):
    if steps:
        rows.append("0 STEP")
    rows.append(f"0 Page {page}. {en}")
    steps.append(dict(page=page, text=[en, nb, ru, de], eye=eye))


front = [0.85, -0.48, 1]
back = [0.8, -0.65, -1]


def motor(s):
    part(95658, white, s*60, 0, 0)
    part(32524, grey, s*40, -60, -20, 'yXz')
    for z in (-80, -40, -20):
        part(6558, blue, s*60, -60, z, 'xyz' if s > 0 else 'XyZ')
    part(2780, black, s*50, -60, 0)
    part(32526, white, s*60, -60, -20, 'Yxz')


def tower(s):
    part(32140, red, s*40, -80, 60, 'zXY')
    part(32526, grey, s*40, -140, 100, 'ZXy')
    part(60484, black, s*20, -120, 60, 'yXz')
    for y, z in [(-140, 100), (-100, 100), (-120, 60)]:
        part(2780, black, s*30, y, z)
    part(6558, blue, s*40, -60, 60, 'xyz' if s>0 else 'XyZ')
    part(43093, blue, s*50, -80, 60, 'XyZ' if s>0 else 'xyz')


stage(3, [-1, -0.5, 0.7],
      "Pin the seven-hole beam and white elbow above the first hub.",
      "Fest sjuhullsbjelken og den hvite vinkelen over det første navet.",
      "Закрепите балку с семью отверстиями и белый уголок над первой ступицей.",
      "Befestige den Siebenlochbalken und den weißen Winkel über der ersten Nabe.")
motor(1)
stage(4, [-1, -0.5, 0.7],
      "Add the upright and fit the knob gear to the medium motor.",
      "Monter stolpen og sett knasthjulet på den mellomstore motoren.",
      "Поставьте стойку и установите кулачковую шестерню на средний мотор.",
      "Setze die Stütze ein und stecke das Knopfrad auf den mittleren Motor.")
tower(1)
part(99455, white, 0, -80, 70, 'XyZ')
part(3705, black, 0, -80, 90, 'zYx')
part(32072, black, 0, -80, 80)
stage(6, [-0.8, 0.42, 1],
      "Hang the touch sensor facing forward and the colour sensor facing down.",
      "Fest trykksensoren forover og fargesensoren nedover.",
      "Направьте датчик касания вперёд, а датчик цвета вниз.",
      "Richte den Berührungssensor nach vorn und den Farbsensor nach unten.")
for s in (-1, 1):
    part(99773, grey, s*15, -40, 60, 'zxy')
part(3705, black, 0, -40, 20)
part(4519, grey, 0, -40, 100)
part(6536, grey, 0, -40, 100, 'xyz')
part(6558, blue, -20, -20, 100, 'XyZ')
part(95648, white, -40, -20, 80, 'xYZ')
part(95650, white, 40, -20, 80, 'XZY')
part(6558, blue, 20, -40, 60)
part(32523, black, 20, -40, 80, 'zxy')
part(2780, black, 30, -40, 80)
part(62462, grey, 50, -40, 60)
part(2780, black, 70, -40, 60)
part(32062, red, -30, -20, 80)
part(32126, dark, -20, -20, 60, 'XyZ')
stage(10, front,
      "Close the front tower, join the rear lugs and fit the second motor.",
      "Lukk frontstativet, koble sammen de bakre festene og sett på den andre motoren.",
      "Соберите вторую стойку, соедините задние крепления и добавьте второй мотор.",
      "Schließe den vorderen Rahmen, verbinde die hinteren Laschen und setze den zweiten Motor ein.")
tower(-1)
for s in (-1, 1):
    part(32523, black, s*20, 0, -160, 'yXz')
    part(32062, red, s*30, 0, -160)
    part(2780, black, s*30, 0, -180)
part(3673, grey, 0, 0, -140)
motor(-1)
stage(15, front,
      "Centre the transverse knob gear between the yellow half bushes. Add the red sleeves.",
      "Sentrer knasthjulet mellom de gule halvforingene og sett på de røde hylsene.",
      "Поместите поперечную шестерню между жёлтыми полувтулками. Наденьте красные муфты.",
      "Zentriere das Querrad zwischen den gelben Halbbuchsen. Stecke die roten Hülsen auf.")
part(60485, grey, 0, -120, 80)
part(32072, black, 0, -120, 80, tilt('Zyx', 45))
for s in (-1, 1):
    part('32123b', yellow, s*15, -120, 80, 'Zyx')
    part('6538b', red, s*90, -120, 80, 'Zyx')
    part(32140, red, s*80, -60, 40, 'yXz')
    part(43093, blue, s*70, -60, 40, 'xyz' if s>0 else 'XyZ')
    part(32526, white, s*80, -60, -80, 'Yxz')
    part(2780, black, s*70, -100, 0)
    part(60483, dark, s*100, -60, 90, 'yXz')
    part(2780, black, s*90, -60, 80)
    part(2780, black, s*110, -60, 100)
part(32523, black, 60, -100, 80, 'zxy')
part(32072, black, -60, -120, 80, tilt('Zyx', 45))
part(32072, black, -60, -80, 80, 'Zyx')
part(87083, dark, -60, -80, 80, 'XyZ')
stage(19, back,
      "Pin a large black gear to each hub and attach the two rear frames.",
      "Fest et stort svart tannhjul på hvert nav og monter de to bakre rammene.",
      "Закрепите большие чёрные шестерни на ступицах и добавьте две задние рамы.",
      "Stecke ein großes schwarzes Zahnrad auf jede Nabe und befestige die beiden hinteren Rahmen.")
for s in (-1, 1):
    part(32498, black, s*100, 0, 0, 'Zyx')
    for z in (-20, 20):
        part(2780, black, s*90, 0, z)
    part(64179, grey, s*140, 0, -160)
    for z in (-180, -140):
        part(2780, black, s*90, 0, z)
stage(21, back,
      "Trap the steel ball in its socket and brace the back with two white bends.",
      "Sett stålkulen i holderen og stiv av bakenden med to hvite vinkelbjelker.",
      "Вставьте стальной шар в держатель и укрепите заднюю часть двумя белыми балками.",
      "Drücke die Stahlkugel in die Halterung und versteife das Heck mit zwei weißen Winkelbalken.")
for s in (-1, 1):
    part(32013, black, s*60, 0, -200, 'xyz')
    part(43093, blue, s*60, 0, -190, 'Zyx')
    part(6536, red, s*20, 0, -220, 'xYZ')
    part(2780, black, s*20, -10, -220, 'yxZ')
    part(32009, white, s*180, 20, -240, 'XyZ' if s>0 else 'xYZ')
    for z in (-200, -160):
        part(2780, black, s*180, 10, z, 'yxZ')
    part(2780, black, s*100, 10, -240, 'yxZ')
part(92911, dark, 0, 40, -220, 'xzY')
part(99948, 383, 0, 40, -220)
part(41239, grey, 0, 0, -240, 'Zyx')
part(6558, blue, 0, 0, -220)
stage(24, back,
      "Stand the third frame upright behind the motor sockets. Leave both ports clear.",
      "Reis den tredje rammen bak motorkontaktene. Hold begge portene åpne.",
      "Установите третью раму вертикально за моторами. Оставьте оба разъёма доступными.",
      "Stelle den dritten Rahmen hinter den Motorbuchsen auf. Lass beide Anschlüsse frei.")
part(64179, grey, 0, -60, -260, 'yzx')
for s in (-1, 1):
    part(32013, black, s*60, -100, -200, 'xZy')
    part(2780, black, s*60, -20, -250, 'zYx')
    part(62462, grey, s*60, -100, -230, 'zYx')
    part(2780, black, s*60, -100, -250, 'zYx')
    part(43093, 19, s*60, -130, -200, 'Yxz')
part(44294, grey, 0, -100, -200)
stage(27, front,
      "Extend both white guards around the wheel openings and brace their ends.",
      "Legg de hvite bøylene rundt hjulåpningene og fest endene.",
      "Обведите колёсные ниши белыми балками и закрепите концы.",
      "Führe die weißen Bügel um die Radausschnitte und befestige die Enden.")
for s in (-1, 1):
    part(32524, white, s*200, 20, -140)
    part(32523, black, s*200, 0, -160, 'yXz')
    for z in (-180, -140):
        part(2780, black, s*190, 0, z)
    part(2780, black, s*200, 10, -160, 'yxZ')
    part(32009, white, s*200, 20, 100, 'XYz' if s>0 else 'xyz')
    part(32523, black, s*200, 0, -20, 'yXz')
    part(60483, black, s*200, 0, -70, 'yXz')
    part(32523, black, s*120, -40, 100, 'zxy')
    part(32062, red, s*120, 0, 100, 'yxZ')
    part(3713, black, s*120, 0, 100, 'xZy')
    for z in (-40, -60, -80):
        part(2780, black, s*200, 10, z, 'yxZ')
stage(31, front,
      "Seat the tyres on the grey rims. Slide an axle through each hub and fit the bushes.",
      "Sett dekkene på de grå felgene. Skyv en aksling gjennom hvert nav og sett på foringene.",
      "Наденьте шины на серые диски. Проведите оси через ступицы и закрепите втулками.",
      "Ziehe die Reifen auf die grauen Felgen. Schiebe die Achsen durch die Naben und sichere sie mit Buchsen.")
for s in (-1, 1):
    axle = 'Zyx' if s>0 else 'zyX'
    part(56908, grey, s*148, 0, 0, axle)
    part(41897, black, s*148, 0, 0, axle)
    part(60485, grey, s*130, 0, 0)
    part(3713, grey, s*180, 0, 0, axle)
stage(32, front,
      "Lower the EV3 onto the supports and lock the two side stays beside the screen.",
      "Senk EV3 ned på støttene og lås de to stagene ved skjermen.",
      "Опустите EV3 на опоры и закрепите боковые распорки у экрана.",
      "Setze den EV3 auf die Stützen und befestige die beiden Streben neben dem Bildschirm.")
part(95646, white, 0, -204, -72)
for s in (-1, 1):
    part(32271, grey, s*100, -60, 0, 'ZxY')
    part(6558, blue, s*80, -80, 0)
    part(32316, grey, s*120, -180, 0, tilt('yXz', -36.869898))
    part(43093, 19, s*130, -156, 32, 'xyz' if s>0 else 'XyZ')
    part(6558, blue, s*100, -204, -32)
    part(2780, black, s*110, -180, 0)
    part(6589, 19, s*136, -156, 32, 'Zyx')

for filename, source in (("model.ldr", "\n".join(rows)),
                         ("steps.json", json.dumps(steps, indent=2, ensure_ascii=False))):
    Path(__file__).with_name(filename).write_text(source+"\n", encoding="utf8", newline="\n")

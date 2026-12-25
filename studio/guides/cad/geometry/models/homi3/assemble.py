"""Rebuild the photographed reference assembly in model.ldr. No network or extra packages."""
import json
from pathlib import Path


def basis(code):
    """Three local axes in world coordinates. Uppercase denotes a negative direction."""
    columns = [[(1 if k.islower() else -1) * int(k.lower() == c) for c in 'xyz'] for k in code]
    return sum(zip(*columns), ())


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
rows = ['0 HOMI3 - reference assembly',
        '0 Name: model.ldr', '0 Author: Brick Studio, after Markus Böge, Team SAPfinity',
        '0 Original design (c) 2020 EV3Lessons.com. Adaptation CC BY-NC-SA 4.0.',
        '0 https://creativecommons.org/licenses/by-nc-sa/4.0/',
        '0 https://ev3lessons.com/RobotDesigns/instructions/HOMI.pdf',
        '0 See AUDIT.md for placement assumptions. +Z front, +Y down.']
steps = []


def stage(page, eye, en, nb, ru, de):
    if steps:
        rows.append("0 STEP")
    rows.append(f"0 Page {page}. {en}")
    steps.append(dict(page=page, text=[en, nb, ru, de], eye=eye))


front = [0.88, -0.55, 1]
rear = [-0.85, -0.55, -1]
below = [0.78, 0.78, -1]
tan = 19

stage(2, front,
      "Pin both large motors below the grey frame and slide in the two long axles.",
      "Fest begge de store motorene under den grå rammen og skyv inn de to lange akslingene.",
      "Прикрепите оба больших мотора под серой рамой и вставьте две длинные оси.",
      "Befestige beide großen Motoren unter dem grauen Rahmen und schiebe die langen Achsen ein.")
part(64178, grey, 0, -60, -60, 'Zyx')
for s in (-1, 1):
    part(95658, white, s*80, 0, 0)
    part(43093, blue, s*90, -60, -60, 'XyZ' if s>0 else 'xyz')
    part(2780, black, s*90, -60, -40)
    part(55013, dark, s*130, 0, 0, 'XyZ' if s>0 else 'xyz')

stage(4, rear,
      "Tie the motor backs together with the black beam and red connectors.",
      "Bind motorene sammen bak med den svarte bjelken og de røde koblingene.",
      "Соедините моторы сзади чёрной балкой и красными соединителями.",
      "Verbinde die Motoren hinten mit dem schwarzen Balken und den roten Verbindern.")
part(41239, black, 0, -100, -240, 'yzx')
for s in (-1, 1):
    for x in (60, 100):
        part(6558, blue, s*x, -100, -240, 'Zyx')
    part(42003, red, s*80, -100, -260, 'yxZ')

stage(6, below,
      "Run the axle through the red rails. Capture the small roller between the two red links.",
      "Før akslingen gjennom de røde bjelkene. Sett den lille rullen mellom de to røde leddene.",
      "Проденьте ось через красные балки. Вставьте маленький ролик между красными звеньями.",
      "Schiebe die Achse durch die roten Balken. Setze die kleine Rolle zwischen die roten Verbinder.")
for s in (-1, 1):
    part(32525, red, s*80, 0, -240, 'yXz')
    part(32062, red, s*70, 0, -280)
    part(6536, grey, s*60, 0, -280, 'xZy')
    part(32184, red, s*20, 20, -300)
part(60485, grey, 0, 0, -300)
part(4519, grey, 0, 40, -300)
part(3713, grey, 0, 40, -300, 'Zyx')

stage(11, below,
      "Close the rear crossbar and pin the two rails to the motor lugs.",
      "Lukk tverrbjelken bak og fest bjelkene til motorfestene.",
      "Замкните заднюю поперечину и прикрепите балки к проушинам моторов.",
      "Schließe den hinteren Querbalken und stecke die Seitenträger an die Motorlaschen.")
part(40490, black, 0, 0, -360, 'Zyx')
for s in (-1, 1):
    part(6536, red, s*100, 0, -320, 'xyz')
    part(2780, black, s*90, 0, -320)
    part(43093, blue, s*100, 10, -340, 'Yxz')
    part(6558, blue, s*20, 20, -340, 'Zyx')
    part(2780, black, s*80, 0, -350, 'zYx')
    for z in (-180, -140):
        part(6558, blue, s*80, 0, z, 'xyz' if s>0 else 'XyZ')

stage(16, front,
      "Attach the long inner beams and red tips. Fit both wheels between the yellow spacers and red bushes.",
      "Fest de lange innerbjelkene og de røde endene. Monter hjulene mellom gule avstandsstykker og røde foringer.",
      "Добавьте длинные внутренние балки с красными концами. Установите колёса между жёлтыми и красными втулками.",
      "Befestige die langen inneren Balken und die roten Enden. Setze die Räder zwischen gelbe und rote Buchsen.")
for s in (-1, 1):
    axis = 'Zyx' if s>0 else 'zyX'
    part(32278, black, s*120, 0, -40, 'yXz')
    part(48989, grey, s*140, 0, -160, 'yzx')
    part(42003, red, s*100, 0, 100, 'yZX')
    part(43093, blue, s*110, 0, 80)
    part('32123b', yellow, s*135, 0, 0, axis)
    part(56145, black, s*165, 0, 0, axis)
    part(55976, black, s*165, 0, 0, axis)
    part('32123b', yellow, s*195, 0, 0, axis)
    part(3713, red, s*210, 0, 0, axis)

stage(20, below,
      "Build two outer rails with the red strips on top. Join them beside the wheels.",
      "Bygg to ytterbjelker med de røde listene opp. Fest dem langs hjulene.",
      "Соберите две внешние балки красными планками вверх и закрепите их по бокам колёс.",
      "Baue zwei Außenholme mit den roten Streben oben. Befestige sie neben den Rädern.")
for s in (-1, 1):
    part(32278, black, s*240, 0, -20)
    part(32524, black, s*240, 0, -240)
    part(32316, black, s*240, 20, -160)
    part(32525, red, s*240, -20, -80)
    part(48989, grey, s*220, 0, -160, 'yzx')
    part(32523, black, s*200, 0, -160, 'yXz')
    part(32526, black, s*160, 0, -240, 'XYz' if s<0 else 'xyz')
    for z in (-200, -160):
        part(6558, blue, s*240, 0, z, 'yxZ')
    for z in (-100, -40):
        part(2780, black, s*240, -10, z, 'yxZ')
    part(2780, black, s*240, 10, -220, 'yxZ')

stage(24, front,
      "Turn the front corners inward. Set the two upright axles and make the central red hinge.",
      "Bøy de fremre hjørnene innover. Sett inn de to stående akslingene og bygg det røde hengslet i midten.",
      "Поверните передние углы внутрь. Установите две вертикальные оси и соберите красный шарнир по центру.",
      "Winkle die vorderen Ecken nach innen ab. Setze zwei senkrechte Achsen ein und baue das rote Mittelgelenk.")
for s in (-1, 1):
    part(32009, black, s*240, 20, 140, 'Zyx' if s>0 else 'ZYX')
    part(87083, dark, s*80, -10, 140, 'yxZ')
    part('32123b', yellow, s*80, 5, 140, 'xZy')
    part(43093, blue, s*240, 10, 80, 'yxZ')
    part(2780, black, s*240, 10, 60, 'yxZ')
    part(32140, black, s*20, 0, 120, 'zyX' if s<0 else 'Zyx')
    part(6536, red, s*20, 0, 100, 'xyz')
    part(2780, black, s*40, 0, 130, 'zYx')
part(32062, red, 0, 0, 100)

stage(30, rear,
      "Bridge the front and add the two rear bends. Check that the outside rails are parallel.",
      "Koble sammen fronten og monter de to bakre vinkelbjelkene. Sjekk at ytterbjelkene er parallelle.",
      "Соедините передние части и установите две задние угловые балки. Проверьте параллельность боковин.",
      "Verbinde die Front und setze beide hinteren Winkelbalken ein. Prüfe, ob die Außenholme parallel sind.")
for s in (-1, 1):
    part(40490, black, s*160, 0, 140, 'Zyx')
    part(87083, dark, s*40, 0, 140, 'yxZ')
    part(32009, black, s*240, 20, -340, 'zYx' if s>0 else 'zyX')
    part(2780, black, s*240, 10, -280, 'yxZ')
    part(2780, black, s*80, 10, -340, 'yxZ')
part(32524, black, 0, 20, 140, 'Zyx')
part(32316, black, 0, 40, 140, 'Zyx')
part(48989, grey, 0, 0, 140, 'zxy')
part(32524, black, 0, 20, -360, 'Zyx')
part(32523, black, 0, 40, -360, 'Zyx')

stage(36, front,
      "Add the two short black supports to the centre of the grey frame.",
      "Fest de to korte svarte støttene midt på den grå rammen.",
      "Установите две короткие чёрные опоры в центре серой рамы.",
      "Stecke die beiden kurzen schwarzen Stützen mittig auf den grauen Rahmen.")
for z in (-100, -20):
    part(32316, black, 0, -80, z, 'Zyx')
    for x in (-40, 40):
        part(2780, black, x, -70, z, 'yxZ')

stage(38, front,
      "Build the medium motor carrier. Fit the two tan gears at right angles and support the cross axle.",
      "Bygg holderen til den mellomstore motoren. Sett de to beige tannhjulene i rett vinkel og støtt tverrakslingen.",
      "Соберите раму среднего мотора. Установите бежевые шестерни под прямым углом и закрепите поперечную ось.",
      "Baue den Träger für den mittleren Motor. Setze die beigen Zahnräder rechtwinklig ein und stütze die Querachse.")
part(99455, white, 0, -140, 70, 'XyZ')
part(32062, red, 0, -140, 70, 'zYx')
part('32198a', tan, 0, -140, 80)
part(44294, grey, 0, -140, 100)
part('32198a', tan, 20, -140, 100, 'zyX')
part('32123b', yellow, 30, -140, 100, 'Zyx')
for x in (-10, -30):
    part(3713, red, x, -140, 100, 'Zyx')
for s in (-1, 1):
    part(48989, grey, s*40, -100, 0, 'xZy')
    part(40490, black, s*60, -120, -40, 'yXz')
    part(60484, black, s*40, -140, 60, 'yXz')
    part(2780, black, s*30, -120, 60)
    for z in (-20, 20):
        part(2780, black, s*50, -120, z)

stage(44, front,
      "Make the front arch with two black bends and a grey axle. Seat the assembly above the drive motors.",
      "Lag frontbøylen med to svarte vinkler og en grå aksling. Sett den på plass over drivmotorene.",
      "Соберите переднюю арку из двух чёрных уголков и серой оси. Установите узел над ведущими моторами.",
      "Baue den vorderen Bügel aus zwei schwarzen Winkeln und einer grauen Achse. Setze ihn über die Antriebsmotoren.")
part(32524, black, 0, -100, 60, 'Zyx')
for s in (-1, 1):
    part(32013, red, s*60, -120, 60, 'xzY')
    part(43093, blue, s*50, -120, 60, 'xyz' if s>0 else 'XyZ')
    part(42003, red, s*40, -80, 80, 'yZX')
    part(32062, red, s*50, -80, 100)
    part(32271, black, s*60, -80, 100, 'ZxY')
    part(2780, black, s*50, -120, 100)
part(44294, grey, 0, -224, 68)

stage(49, rear,
      "Raise four red posts and seat the EV3 with the numbered ports at the front.",
      "Monter fire røde stolper og sett EV3 på plass med de nummererte portene foran.",
      "Установите четыре красные стойки и поставьте EV3 пронумерованными портами вперёд.",
      "Montiere vier rote Stützen und setze den EV3 mit den nummerierten Anschlüssen nach vorn auf.")
for s in (-1, 1):
    part(4519, grey, s*60, -120, -260, 'yxZ')
    part(3713, red, s*60, -120, -260, 'xZy')
    part(32054, red, s*60, -160, -260, 'Yxz')
    part(32062, red, s*60, -140, 0, 'yxZ')
    part(32054, red, s*60, -160, 0, 'Yxz')
part(95646, white, 0, -260, -120, 'XyZ')
stage(52, front,
      "Clip the bent black stays between the EV3 and the motor frame on both sides.",
      "Fest de svarte vinkelstagene mellom EV3 og motorrammen på begge sider.",
      "Закрепите чёрные изогнутые распорки между EV3 и рамой моторов с обеих сторон.",
      "Stecke auf beiden Seiten die schwarzen Winkelstreben zwischen EV3 und Motorrahmen.")
for s in (-1, 1):
    part(32009, black, s*100, -220, -120, 'zXY')
    part(2780, black, s*90, -220, -40)
    part(43093, blue, s*90, -60, -120, 'xyz' if s>0 else 'XyZ')
    part(6536, black, s*80, -60, -120, 'xyz')

stage(53, front,
      "Pair one long and one short white panel on each side. Keep the smooth faces out.",
      "Sett sammen et langt og et kort hvitt panel på hver side. La de glatte flatene vende ut.",
      "С каждой стороны соедините длинную и короткую белые панели гладкой стороной наружу.",
      "Verbinde je eine lange und eine kurze weiße Verkleidung pro Seite. Die glatten Flächen zeigen nach außen.")
for s in (-1, 1):
    part(64681 if s>0 else 64393, white, s*240, -40, -100)
    part(87086 if s>0 else 87080, white, s*240, -40, -120, 'XyZ')
    for y in (-40, -60):
        part(2780, black, s*220, y, -110, 'zYx')
    for z in (-40, -20):
        part(2780, black, s*240, -30, z, 'yxZ')
    part(2780, black, s*240, -30, -180, 'yxZ')

stage(59, front,
      "Fit the colour sensor in the front corner with its lenses down. Leave room for the plug.",
      "Fest fargesensoren i fremre hjørne med linsene ned. La det være plass til pluggen.",
      "Установите датчик цвета в переднем углу линзами вниз. Оставьте место для штекера.",
      "Setze den Farbsensor mit den Linsen nach unten in die vordere Ecke. Lass Platz für den Stecker.")
part(95650, white, 160, -20, 60, 'XZY')
part(4519, grey, 160, -20, 60)
for x in (140, 180):
    part(6536, grey, x, -20, 60)
    part(6558, blue, x, 0, 80, 'zYx')

for filename, source in (("model.ldr", "\n".join(rows)),
                         ("steps.json", json.dumps(steps, indent=2, ensure_ascii=False))):
    Path(__file__).with_name(filename).write_text(source+"\n", encoding="utf8", newline="\n")

"""MINDCUB3R in stud units. Right, down, back are positive X, Y, Z.
The origin is the table centre at the height of the drive hub.
"""
import json
from math import cos, sin, radians
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from assembly import basis, part, tilt
sys.path.insert(0, str(HERE))
from linkage import PARK, PIVOT, HUB, RETURN, fork_points, SCAN_AXIS, SCAN_BASE, SCAN_PARK, angle, scan

BLACK, BLUE, RED, YELLOW, WHITE, GREY, DARK = 0, 1, 4, 14, 15, 71, 72
BEAM = {3:32523, 5:32316, 7:32524, 9:40490, 11:32525, 13:41239, 15:32278}
ROD = {2:32062, 3:4519, 4:3705, 5:32073, 6:3706, 7:44294, 8:3707, 10:3737, 12:3708}
AX = {"x":"xyz", "y":"yXz", "z":"zxy"}
BORE = {"x":"yzx", "y":"xZy", "z":"xyz"}
LINES = {"xy":"Zyx", "xz":"yzx", "yz":"Xzy", "yx":"zxy", "zy":"xyz", "zx":"YXZ"}
SIDES = (-1,1)
FRONT, BACK, UNDER = (.75,-.53,-1), (-.76,-.56,1), (-.64,.87,-1)


def spin(deg):
    c,s = cos(radians(deg)),sin(radians(deg))
    return c,-s,0,s,c,0,0,0,1


def apply(m,p):
    return tuple(sum(a*b for a,b in zip(m[i:i+3],p)) for i in (0,3,6))


def product(a,b):
    return tuple(sum(a[i+k]*b[j+3*k] for k in range(3)) for i in (0,3,6) for j in range(3))


def phased(code,degrees):
    """Rotate about a vertical shaft, retaining its world position."""
    c,s = cos(radians(degrees)),sin(radians(degrees))
    return product((c,0,s,0,1,0,-s,0,c),basis(code))


class Build:
    def __init__(self, education):
        self.ed = education
        self.offset_z = 0
        self.body = GREY if education else BLACK
        self.long = WHITE if education else BLACK
        self.plates = []
        self.ldr = []
        self.reset()

    def reset(self):
        self.origin, self.rotation = (0,0,0), basis("xyz")

    def local(self, origin, angle):
        self.origin, self.rotation = origin, spin(angle)

    def add(self,pid,col,x,y,z,r="xyz"):
        p = apply(self.rotation,(x,y,z))
        p = (p[0], p[1], p[2] + self.offset_z)
        m = product(self.rotation,basis(r) if isinstance(r,str) else r)
        part(self.ldr,pid,col,*(20*(a+b) for a,b in zip(p,self.origin)),m)

    def beam(self,n,c,x,y,z,d="xy"):
        self.add(BEAM[n],c,x,y,z,LINES[d])

    def pin(self,x,y,z,d="z",n=2):
        self.add(6558 if n==3 else 2780,BLUE if n==3 else BLACK,x,y,z,AX[d])

    def axle(self,n,x,y,z,d="z",colour=None):
        self.add(ROD[n],colour if colour is not None else (RED if n==2 else GREY if n%2 else BLACK),
                 x,y,z,AX[d])

    def stage(self,h,e,words,eye=FRONT,first=1):
        self.reset()
        src = str(e if self.ed else h)
        en,nb,ru,de = words.split("|")
        self.plates.append(dict(source="PDF "+src, en=en,nb=nb,ru=ru,de=de,eye=eye,first=first))
        if self.ldr:
            self.ldr.append("0 STEP")
        self.ldr.append("0 // PDF "+src+" - "+en)
        return len(self.plates)

    def save(self):
        dest = HERE/"45544" if self.ed else HERE
        dest.mkdir(exist_ok=True)
        name = "Education 45544 + 45560" if self.ed else "Home 31313"
        self.plates[-1]["front"] = (.27,-.38,-1)
        hdr = ["0 MINDCUB3R "+name+" - independent study of David Gilday's design",
               "0 Name: model.ldr", "0 Author: ev3-rbf contributors",
               "0 // Joint checks and substitutions in AUDIT.md. No cables or reference cube in this file."]
        (dest/"model.ldr").write_bytes(("\n".join(hdr+self.ldr)+"\n").encode())
        (dest/"stages.json").write_bytes((json.dumps(self.plates,ensure_ascii=False,indent=2)+"\n").encode())


def bed(b):
    a, beam, pin, axle, stage = b.add, b.beam, b.pin, b.axle, b.stage
    c, long = b.body, b.long
    clips = DARK if b.ed else RED
    stage("3–5","3–5",
          "Centre a three-hole link behind each crossbar. Feed two axles through the outer eyes from the left. Cap both pairs. The two middle holes stay open.|Sentrer et trehullsledd bak hver tverrbjelke. Før to akslinger fra venstre gjennom ytterhullene. Lukk begge par. La midten stå åpen.|Совместите тройные соединители с центрами поперечин. Слева вставьте по две оси в крайние отверстия и наденьте парные соединители. Центры свободны.|Setze je einen Dreifachverbinder mittig an die Querträger. Schiebe von links zwei Achsen durch die äußeren Löcher. Stecke die Gegenstücke auf. Die Mitte bleibt frei.",
          (.55,-.96,-1))
    for x in (-13,6):
        beam((13 if x<0 else 15) if b.ed else 9,c if x<0 else long,x,4,0,"zx")
        for sign in SIDES:
            axle(4 if b.ed and x<0 else 3,x-(.5 if b.ed and x<0 else 0),4,sign,"x")
            a(32184,clips,x+sign,4,0,"xZy")
        if b.ed:
            for z in (-6,6):
                pin(x,4,z,"x",3 if x<0 else 2)
    stage("6–8","6–8",
          "Lay the lower spine holes up. Set the long rail over the right foot and the short end over the left. Seat the upright 5 × 7 frame on three pins. Leave the centre shaft line clear.|Legg hovedbjelken med hullene opp. Legg den lange over høyre fot og den korte enden over venstre. Trykk 5 × 7-rammen på tre pinner. Hold senterlinjen fri.|Положите продольные балки отверстиями вверх, длинную над правой опорой, короткий конец над левой. Поставьте рамку 5 × 7 на три штифта. Оставьте проход для оси.|Lege die Längsträger mit Löchern nach oben, den langen über den rechten Fuß und das kurze Ende über den linken. Setze den 5 × 7-Rahmen auf drei Stifte. Halte die Achsmitte frei.")
    if b.ed:
        beam(15,WHITE,-9,3,0)
        beam(15,WHITE,1,2,0)
        beam(7,GREY,-10,2,0)
    else:
        beam(7,BLACK,-13,3,0)
        beam(15,BLACK,1,2,0)
        beam(7,BLACK,-10,2,0)
        beam(3,BLACK,-8,3,0)
        pin(-9,2.5,0,"y")
    a(60484,0,-14,2,0,"zyX")
    for x in (-16,-15): pin(x,2.5,0,"y")
    pin(-13,3.5,0,"y")
    a(32526,long,6,3,4,"XyZ")
    pin(5,2.5,0,"y")
    pin(6,3,0,"y",3)
    a(64179,GREY,-12,-1,0,"yzx")
    for x in (-14,-12,-10): pin(x,1.5,0,"y")
    stage("9–11","9–13",
          "Thread two 25 cm leads under the spine, A to the left and C to the right. Fit the bent legs in mirror pairs. Pin across the legs at offsets ±3 and ±4 from centre (Education ±5 and ±6, including the preloaded pins). Keep the loops below the frame.|Tre to kabler på 25 cm under bjelken, A til venstre og C til høyre. Speilvend beina parvis. Sett pinner på tvers ved ±3 og ±4 fra midten (Education ±5 og ±6 med de første pinnene). Hold løkkene under rammen.|Пропустите два кабеля 25 см под балкой, A влево и C вправо. Поставьте изогнутые ноги зеркальными парами. Ставьте штифты поперёк на ±3 и ±4 от центра (Education ±5 и ±6 с учётом первых штифтов). Петли под рамой.|Fädle zwei 25-cm-Kabel unter den Träger, A nach links und C nach rechts. Montiere die Beine spiegelbildlich. Setze Querstifte bei ±3 und ±4 ab Mitte (Education ±5 und ±6 mit den ersten Stiften). Die Schlaufen bleiben unten.",BACK)
    for x in (-12,7):
        for s in SIDES:
            a(32009,long if x>0 else c,x,4,s,"YXZ" if s>0 else "Yxz")
            for z in (5,6) if b.ed else (3,4):
                if b.ed and z==6: continue
                pin(x-.5,4,z*s,"x")
    stage("12–15","14–17",
          "Bridge the rear toes with two 11s, joined end to end over the shorter splice. Pin the seam from below. Check both rails are level. Keep the four outer ends accessible.|Legg to 11-bjelker over bakføttene med skjøten på en kortere bjelke. Fest nedenfra. Sjekk at bjelkene ligger vannrett og at alle fire ender er frie.|Соедините задние ноги двумя балками на 11, подложив короткую под стык. Закрепите снизу. Проверьте горизонтальность и доступ ко всем четырём концам.|Verbinde die hinteren Füße mit zwei 11ern über einem kürzeren Träger. Sichere die Naht von unten. Prüfe die waagerechte Lage und den Zugang zu allen vier Enden.",BACK)
    for x in (-8,3): beam(11,c if b.ed else RED,x,3,9)
    beam(11 if b.ed else 9,c,-2,4,9)
    for x in (-6,-4,1): pin(x,3.5,9,"y")
    pin(-2,4,9,"y",3)
    stage("16–17","18–19",
          "Lay motor B on its side with the hub up and socket at the rear. Pin its rear lugs to the two vertical 3s. Step the right socket bracket back two pitches and bush its axle below. Pass the third 25 cm lead forward clear of the hub.|Legg motor B på siden med navet opp og kontakten bak. Fest ørene bak til to stående 3-ere. Flytt høyre feste to hull bakover og tre en bøssing på akslingen under. Før den tredje 25 cm-kabelen frem utenom navet.|Уложите мотор B на бок ступицей вверх, разъёмом назад. Прикрепите задние проушины к двум вертикальным балкам 3. Сдвиньте правое крепление на два шага назад и наденьте втулку на ось снизу. Протяните третий кабель 25 см вперёд в обход ступицы.|Lege Motor B auf die Seite, Nabe oben und Buchse hinten. Befestige die hinteren Laschen an zwei senkrechten 3ern. Setze die rechte Halterung zwei Löcher zurück und schiebe die Buchse unten auf die Achse. Führe das dritte 25-cm-Kabel nach vorn an der Nabe vorbei.",BACK)
    a(95658,WHITE,3,0,0,"yxZ")
    beam(9,c,1,3,10)
    for s in SIDES:
        beam(3,c,2*s,1,11,"yz")
        for y in (0,1): pin(2*s,y,10.5)
        # Step the right bracket behind the socket on the large motor.
        z = 12 if s>0 else 10
        pin(2*s,2,11+.5*s)
        a(6536,DARK if b.ed else RED,s,2,z,"yxZ" if s>0 else "yXz")
        if s>0:
            beam(3,c,1,4,11,"zy")
            pin(1,3.5,10,"y")
            a(3713,GREY if b.ed else RED,1,3,12,"xZy")
            axle(3,1,3,12,"y")
        else:
            a(43093,BLUE,s,2.5,z,"Yxz")
        beam(3,c,3*s,2,9,"zy")
        pin(3*s,2.5,10,"y")
        if s<0 or b.ed: pin(3*s,3,9,"y",3)
        else: pin(3*s,2.5,9,"y")
    stage("18–21","20–23",
          "Stack the bent bearings around the idle shaft. Feed two 6L axles down through the 15-hole top rail in holes 6 and 12 from the left. Fit a 12-tooth gear on each. Count six pitches between centres.|Legg de bøyde lagrene rundt den frie akslingen. Før to 6L-akslinger ned i hull 6 og 12 fra venstre i 15-bjelken. Sett på to 12-tannshjul. Sjekk seks hullavstander mellom sentrene.|Уложите изогнутые опоры вокруг свободной оси. Вставьте оси 6L сверху в отверстия 6 и 12 слева балки на 15. Насадите по шестерне на 12 зубьев. Проверьте шесть шагов между центрами.|Lege die geknickten Lager um die freie Achse. Stecke zwei 6L-Achsen von oben in Loch 6 und 12 des 15ers von links. Setze je ein 12er-Zahnrad auf. Prüfe sechs Lochabstände.")
    for y in (-1,1):
        a(32009,long,0,y,0,"zYx")
    a(48989,GREY,-5,0,0,"zxy")
    pin(-7,0,0,"y",3)
    axle(3,0,0,4,"y")
    pin(0,0,2,"y",3)
    beam(15,long,-1,-2,0)
    # Two identical 12T pinions. Turn both shafts by half a tooth to
    # present a gap to the 36T wheel, leaving the tray square.
    gear = phased("xZy",15)
    for x in (-3,3):
        a(3706,BLACK,x,-.5,0,phased("yXz",15))
        a(32270,BLACK,x,-3,0,gear)
    if b.ed:
        a(3713,GREY,-3,0,0,gear)
    else:
        for y in (-.25,.25): a(32123,YELLOW,-3,y,0,gear)
    stage("22–25","24–32",
          "Build up the left end of the frame. Stand A with its hub above the rail and outlet down. Slide the 7L axle across the hub. Check equal projection on both sides before fixing the cheeks.|Bygg opp venstre rammeende. Sett A med navet øverst og kontakten ned. Skyv 7L-akslingen gjennom navet. Sjekk at den stikker like langt ut på hver side før du fester vangene.|Нарастите левый край рамки. Установите A ступицей вверх, гнездом вниз. Проведите ось 7L через ступицу. Выступы с обеих сторон должны быть равны до установки щёк.|Erhöhe das linke Rahmenende. Stelle A mit der Nabe oben und der Buchse unten auf. Schiebe die 7L-Achse durch die Nabe. Prüfe vor dem Anbau der Wangen den gleichen Überstand.")
    a(48989,GREY,-7,-3,0,"zxy")
    pin(-12,-3.5,0,"y")
    beam(9,c,-10,-4,0)
    for s in SIDES:
        beam(7,c,-13,-5,s,"xz")
    for x,r in ((-13,"zXY"),(-12,"zxy")):
        a(6536,c,x,-5,0,r)
        axle(3,x,-5,0)
    for x in (-14,-11): pin(x,-4.5,0,"y")
    a(95658,WHITE,-22,-7,0,"zXY")
    axle(7,-22,-7,0,"z")
    pin(-19,-3,0,"z",3)
    stage("26–34","33–43",
          "Pin on the doglegs. Fit both cranks to A pointing down and slightly left. Join hole 2 of each 7 to its crank with the axle end in the crank. Leave the far end free for the fork.|Fest de bøyde bjelkene. Sett begge veiver på A ned og litt til venstre. Fest hull 2 i hver 7-er med akselenden i veiven. La den andre enden være fri til gaffelen.|Закрепите изогнутые балки. Поставьте кривошипы A вниз и чуть влево. Подсоедините вторые отверстия балок на 7 осевыми концами штифтов в кривошипы. Оставьте дальние концы для вилки.|Befestige die geknickten Träger. Richte beide Kurbeln an A nach unten und leicht nach links. Verbinde Loch 2 jedes 7ers mit dem Achsende des Stifts in der Kurbel. Halte das andere Ende für die Gabel frei.",BACK)
    for s in SIDES:
        a(32009,long,-19,-3,s,"YzX")
        if s>0: pin(-13,-3,0,"z",3)
        tail, driver, *_ = fork_points()
        b.local((*HUB,3*s),angle(HUB,driver))
        a(32184,BLACK if b.ed else RED,1,0,0,"zxy")
        b.local((*driver,4*s),angle(driver,tail))
        b.beam(7,c,2,0,0,"xz")
        b.reset()
        a(43093,BLUE,*driver,s*3.5,"Zyx" if s>0 else "zxy")
    a(64179,GREY,-12,-1,-2,"yzx")
    for x in (-14,-10):
        pin(x,-3,-1,"z",3)
    stage("35–38","44–46",
          "Fit the right tower on the two leg pins. Turn the base over. Insert the four vertical foot axles through the corner blocks. Keep the lower ends parallel.|Fest høyre tårn på de to beinpinnene. Snu understellet. Sett fire loddrette fotakslinger gjennom hjørnefestene. Hold endene parallelle.|Закрепите правую стойку на двух штифтах ног. Переверните основание. Вставьте четыре вертикальные оси через угловые блоки. Концы параллельны.|Stecke den rechten Turm auf die beiden Beinstifte. Drehe den Boden um. Führe vier senkrechte Fußachsen durch die Eckverbinder. Die Enden bleiben parallel.",UNDER)
    beam(5,c,7,-3,0)
    for x in (5,6): pin(x,-2.5,0,"y")
    for s in SIDES:
        beam(5,c,8,-1,1*s,"yx")
        pin(7.5,1,s,"x")
        a(43093,BLUE,7.5,0,s,"XyZ")
        for x in (-13,8):
            a(32013,DARK if b.ed else RED,x,4,9*s,"xzY")
            axle(2,x-.5 if x>0 else x+.5,4,9*s,"x")
            axle(4 if b.ed else 3,x,6.5 if b.ed else 6,9*s,"y")
            if b.ed: a(32123,YELLOW,x,5.75,9*s,"xZy")
    stage(39,47,
          "Press tyres over all four rims. Slide them flat onto the axles from below, spokes up. Place on a level surface and check that every tyre bears weight.|Tre dekk på alle fire felger. Skyv dem flatt på akslingene nedenfra med eikene opp. Sjekk at alle dekk hviler på et plant underlag.|Наденьте шины на четыре диска. Установите их снизу горизонтально спицами вверх. На ровном столе все четыре шины должны касаться опоры.|Ziehe die vier Reifen auf die Felgen. Stecke sie flach von unten auf die Achsen, Speichen nach oben. Prüfe auf ebener Fläche, ob alle Reifen aufliegen.")
    for x in (-13,8):
        for s in SIDES:
            y=6.75 if b.ed else 6.5
            a(41896 if b.ed else 56145,c,x,y,s*9,"xZy")
            a(41897 if b.ed else 44309,0,x,y,s*9,"xZy")


def turntable(b):
    a, beam, pin, axle, stage, c = b.add, b.beam, b.pin, b.axle, b.stage, b.body
    start=stage("40–43","48–51",
        "Build the tray separately. Thread two parallel 8L axles through the outer bores of the cross blocks. Keep the middle row vertical and the two ends square. Check the proposed spacing against the gear.|Bygg brettet separat. Tre to parallelle 8L-akslinger gjennom ytterhullene i kryssblokkene. Hold midtraden loddrett og endene i vinkel. Sjekk foreslått avstand mot tannhjulet.|Собирайте лоток отдельно. Проденьте две оси 8L через крайние отверстия блоков. Средний ряд направьте вертикально, торцы выровняйте. Сверьте предложенный шаг с шестернёй.|Baue den Teller separat. Schiebe zwei parallele 8L-Achsen durch die äußeren Öffnungen der Kreuzblöcke. Richte die mittlere Reihe senkrecht aus. Prüfe den vorgeschlagenen Abstand am Zahnrad.",UNDER)
    for s in SIDES:
        axle(8,0,-4,s,"x")
    for x in range(-3,4):
        a(32184,(DARK if b.ed else RED) if abs(x)<2 else c,x,-4,0,"xZy")
    stage("44–45","52–54",
        "Push two blue axle pins through opposite gear sockets, one pitch either side of centre. Clip the 36-tooth wheel under the tray. Lower the 8L centre shaft through both. Check for a straight spindle.|Sett blå akselpinner i motsatte hull ett trinn fra midten. Klikk 36-tannshjulet under brettet. Før en 8L-aksling ned i midten. Sjekk at den er rett.|Вставьте два синих осевых штифта в противоположные гнёзда на шаг от центра. Защёлкните шестерню 36 под лотком. Вставьте ось 8L сверху в центр. Убедитесь, что она не перекошена.|Setze zwei blaue Achsstifte gegenüber je ein Loch neben die Mitte. Klipse das 36er-Rad unter den Teller. Schiebe die 8L-Achse mittig nach unten. Prüfe den geraden Sitz.",UNDER,start)
    a(32498,0,0,-3,0,"xZy")
    for s in SIDES:
        a(43093,BLUE,s,-3.5,0,"yXz")
    axle(8,0,-1.5,0,"y")
    stage("46–48","55–58",
        "Pin the four small blocks upright over the ends of the base. Set a 5 and two 7s on each side. Pin the slats through their middle holes. Pass two 7L axles through all six slats and the inner blocks, one pitch either side of centre.|Fest fire små blokker over endene. Legg en 5-er og to 7-ere på hver side. Fest bjelkene i midten. Før to 7L-akslinger gjennom alle seks bjelker og de indre blokkene, ett hull på hver side av midten.|Закрепите четыре маленьких блока у концов основания. С каждой стороны положите одну балку на 5 и две на 7. Вставьте штифты в середину. Проденьте две оси 7L через все шесть балок и внутренние блоки в шаге от центра.|Befestige die vier kleinen Blöcke an den Enden. Lege auf jede Seite einen 5er und zwei 7er. Verbinde die Leisten in der Mitte mit Stiften. Schiebe zwei 7L-Achsen durch alle sechs Leisten und die inneren Blöcke, je ein Loch neben der Mitte.",(.73,-.9,-1),start)
    for s in SIDES:
        # X bores at each side take the lower ends of the short rails.
        a(32184,c,3*s,-5,0,"xZy")
        a(6536,c,s,-5,0,"zxy" if s>0 else "zXY")
        for x in (2,3): pin(s*x,-4.5,0,"y")
        for z,n in ((1,5),(2,7),(3,7)):
            beam(n,c,0,-5,z*s,"xz")
        pin(0,-5,2*s,"z",3)
        for x in (-2,2): pin(x,-5,1.5*s)
        axle(7,s,-5,0)
    stage("49–53","59–62",
        "Stand two blocks on each long edge, axle holes up. Pin the lower holes to the outer slat. Thread each 7L axle through a bush, block, half bush, sleeve and their mirror partners. Centre the sleeve.|Sett to blokker på hver langside med akselhullene opp. Fest nedre hull til ytterste bjelke. Træ hver 7L gjennom bøssing, blokk, halvbøssing, hylse og samme deler i motsatt rekkefølge. Sentrer hylsen.|Поставьте по два блока по длинным краям осевыми отверстиями вверх. Приколите низ к крайней балке. Нанижите на 7L втулку, блок, полувтулку, муфту и те же детали в обратном порядке. Выровняйте муфту.|Stelle je zwei Blöcke an die langen Kanten, Achslöcher oben. Verbinde sie unten mit der äußeren Leiste. Schiebe Buchse, Block, Halbbuchse, Hülse und die übrigen Teile spiegelbildlich auf jede 7L-Achse. Mittig ausrichten.",FRONT,start)
    for s in SIDES:
        axle(7,0,-7,4*s,"x")
        a(6538,GREY,0,-7,4*s,"yzx")
        for t in SIDES:
            a(32123,YELLOW,1.25*t,-7,4*s,"yzx")
            a(42003,c,2*t,-6,4*s)
            pin(2*t,-5,3.5*s)
            a(3713,GREY if b.ed else RED,3*t,-7,4*s,"yzx")
    stage("54–58","63–67",
        "Key the short sides to the outer blocks with red 2L axles. Put one bush between each pair and pass a 5L axle through all three. Bush both ends. Measure eight pitches between opposite shafts.|Sett de korte sidene på ytterblokkene med røde 2L-akslinger. Legg en bøssing mellom hvert par og skyv en 5L gjennom alle tre. Sett bøssinger på endene. Mål åtte hullavstander mellom motstående akslinger.|Соедините короткие борта с крайними блоками красными осями 2L. Между каждой парой поставьте втулку и пропустите через все три детали ось 5L. Зафиксируйте концы втулками. Между противоположными осями восемь шагов.|Verbinde die kurzen Seiten mit roten 2L-Achsen an den äußeren Blöcken. Lege je eine Buchse dazwischen und schiebe eine 5L-Achse durch alle drei Teile. Sichere die Enden mit Buchsen. Prüfe acht Lochabstände zwischen gegenüberliegenden Achsen.",BACK,start)
    for s in SIDES:
        axle(5,4*s,-7,0)
        a(3713,GREY if b.ed else RED,4*s,-7,0)
        for t in SIDES:
            a(42003,c,4*s,-6,t,"zyX")
            axle(2,3.5*s,-5,t,"x")
            a(3713,GREY if b.ed else RED,4*s,-7,2*t)
    stage(59,68,
        "Feed the shaft through the central bearing. Trap the spacer between the bearing rails before pushing through the bottom hole. Turn slowly. Both small gears must stay in mesh without lifting the tray.|Før akslingen ned i senterlageret. Tre på avstandsstykket mellom bjelkene før du skyver gjennom nederste hull. Drei sakte. Begge småhjulene skal gripe uten at brettet løftes.|Опустите ось в среднюю опору. Наденьте распорку между балками до прохода через нижнее отверстие. Медленно вращайте. Обе малые шестерни должны зацепляться без подъёма лотка.|Führe die Achse ins Mittellager. Fädle den Abstandhalter vor dem Durchschieben durch das untere Loch zwischen den Trägern auf. Drehe langsam. Beide Ritzel müssen greifen, ohne den Teller anzuheben.",(.9,-.23,-1))
    if b.ed:
        for y in (-1,0,1): a(3713,GREY,0,y,0,"xZy")
    else:
        a(4716,GREY,0,0,0,"xZy")
        for y in (-1.25,1.25): a(32123,YELLOW,0,y,0,"xZy")
    assert (12+36)*2.5/2 == 3*20


def fork(b):
    a, beam, pin, axle, stage, c = b.add, b.beam, b.pin, b.axle, b.stage, b.body
    # Define the moving fork flat, then rotate the complete module about its pivot.
    def pose():
        b.local((*PIVOT,0),PARK)
    def rail(p,y,z,n,col):
        beam(n,col,p,y,z,"xz")
    start=stage("60–63","69–74",
        "Build the two cheeks separately. Overlap each 11 and 7 by four holes. Push long blue pins through the first and third holes of the overlap. Leave one pitch projecting inward.|Lag to sider hver for seg. La hver 11-er og 7-er overlappe fire hull. Før lange blå pinner gjennom første og tredje hull i skjøten med én hullavstand innover.|Соберите боковины по отдельности. Наложите балки на 11 и 7 с перекрытием в четыре отверстия. Вставьте длинные синие штифты в первое и третье, оставив по шагу внутри.|Baue beide Seiten einzeln. Lege die 11er und 7er vier Löcher übereinander. Stecke lange blaue Stifte ins erste und dritte Loch der Überlappung. Lasse innen eine Lochbreite frei.",(.3,-.56,-1))
    pose()
    for s in SIDES:
        rail(1,0,5*s,11,c if b.ed else RED)
        rail(6,0,4*s,7,c)
        for x in (3,5): pin(x,0,4*s, "z",3)
    stage("64–67","75–78",
        "Press the 15s onto the inner ends and add the short doublers. Slide the 10L across the middle holes of both 15s. Fit half bushes outside and keep the arms parallel.|Trykk 15-erne på de indre endene og sett på de korte forsterkningene. Før 10L gjennom midthullet på begge 15-erne. Sett halvbøssinger utenpå og hold armene parallelle.|Насадите балки на 15 изнутри и добавьте короткие накладки. Проведите 10L через средние отверстия обеих балок на 15. Поставьте снаружи полувтулки. Проверьте параллельность.|Drücke die 15er innen auf und füge die kurzen Verstärkungen an. Schiebe die 10L-Achse durch beide Mittellöcher der 15er. Setze außen Halbbuchsen auf und halte die Arme parallel.",FRONT,start)
    pose()
    for s in SIDES:
        rail(9,0,3*s,15,b.long)
        rail(11,0,4*s,3,c)
        for x in (4,6,12): pin(x,0,3.5*s)
        pin(10,0,3.5*s)
        a(32123,YELLOW,8,0,4.75*s)
    axle(10,8,0,0)
    stage("68–73","79–84",
        "Pin an elbow to the last and third-last holes of each 15. Pass the second 10L across the penultimate holes below. Centre the sleeve between two bushes on each side. Secure the ends with half bushes.|Fest en vinkel i siste og tredje siste hull i hver 15-er. Før den andre 10L gjennom de nest nederste hullene. Sentrer hylsen med to bøssinger på hver side. Lås endene med halvbøssinger.|Прикрепите уголки к последним и третьим с конца отверстиям балок на 15. Через вторые снизу отверстия проведите вторую ось 10L. По сторонам муфты поставьте по две втулки. На концах поставьте полувтулки.|Stecke die Winkel am letzten und drittletzten Loch der 15er fest. Schiebe die zweite 10L-Achse durch die vorletzten Löcher unten. Setze je zwei Buchsen neben die mittlere Hülse. Sichere außen mit Halbbuchsen.",(-.52,-.6,-1),start)
    pose()
    for s in SIDES:
        a(32526,c,16,4,4*s,"XZY")
        for x in (14,16): pin(x,0,3.5*s)
        a(32123,YELLOW,16,3,s*4.75)
        for z in (1.5,2.5): a(3713,GREY if b.ed else BLACK,16,3,s*z)
    axle(10,16,3,0)
    a(6538,RED,16,3,0)
    stage("74–80","85–91",
        "Put a 7 inside each long arm, one hole past the cross shaft. Join the lower ends to two parallel cranks. Pass a 7L axle through the right ends of the two base rails and fit the cranks outside.|Fest en 7-er innenfor hver lang arm ett hull etter tverrakslingen. Koble nedre ender til to parallelle veiver. Før en 7L gjennom høyre ende av begge grunnskinnene og sett veivene utenpå.|Закрепите изнутри по балке на 7 через отверстие сразу после поперечной оси. Подсоедините снизу параллельные кривошипы. Проденьте 7L через правые концы реек основания и насадите кривошипы снаружи.|Setze je einen 7er innen ein Loch hinter der Querachse ein. Verbinde die unteren Enden mit zwei parallelen Kurbeln. Führe eine 7L-Achse durch die rechten Enden beider Grundschienen. Stecke die Kurbeln außen auf.",BACK,start)
    tail, driver, tip, pick, follower = fork_points()
    for s in SIDES:
        b.local((*pick,s*2),angle(pick,follower))
        beam(7,c,3,0,0,"xz")
        b.local((*RETURN,s*3),angle(RETURN,follower))
        a(32184,BLACK,1,0,0,"zxy")
        b.reset()
        a(3673,GREY,*pick,s*2.5,"zxy")
        a(43093,BLUE,*follower,s*2.5,"zxy" if s>0 else "Zyx")
    axle(7,*RETURN,0)
    stage("81–83","92–94",
        "Line up the fifth holes of the 11s with the left base pivots. Fit the 12L axle and half bushes. Pin each free rod end to hole 2 of its 11. Add the panels. Move by hand and stop at first contact.|Rett inn femte hull på 11-erne med venstre lagerhull. Sett i 12L og halvbøssinger. Fest hver fri stangende i hull 2 på sin 11-er. Sett på panelene. Beveg for hånd til første kontakt.|Совместите пятые отверстия балок на 11 с левыми опорами. Вставьте ось 12L и полувтулки. Закрепите концы тяг во вторых отверстиях балок на 11. Поставьте панели. Двигайте рукой до первого касания.|Richte die fünften Löcher der 11er an den linken Lagern aus. Setze die 12L-Achse mit Halbbuchsen ein. Befestige jede freie Stange am zweiten Loch ihres 11ers. Bringe die Blenden an. Bewege von Hand bis zur ersten Berührung.",(-.45,-.32,-1))
    axle(12,*PIVOT,0)
    for s in SIDES:
        a(32123,YELLOW,*PIVOT,5.75*s)
        a(3673,GREY,*tail,4.5*s,"zxy")
    pose()
    for s in SIDES:
        # Use the transverse holes in the fairings, with their ribs facing out.
        a(64681 if s<0 else 64393,0 if b.ed else WHITE,5,0,6*s,"YzX" if s<0 else "yZX")
        for x in (1,2): pin(x,0,5.5*s)
        rail(10,0,5*s,3,c)
        a(64391 if s<0 else 64683,0 if b.ed else WHITE,6,0,6*s,"yzx" if s<0 else "YZx")
        pin(9,0,5*s,"z",3)
        pin(10,0,5.5*s)
        pin(11,0,4*s,"z",3)


def scanner(b):
    a, beam, pin, axle, stage, c = b.add, b.beam, b.pin, b.axle, b.stage, b.body
    start = stage("84–86","95–98",
        "Point C up with the lugs inside the H. Pin the second row from the bottom. Pass the 6L through the last row, one hole out to the left. Face the tan teeth up on the 3L. Leave about one pitch above C.|Vend C opp med festene i H-en. Fest andre rad nedenfra. Skyv 6L gjennom nederste rad med én hullavstand fri til venstre. Sett det lyse hjulet med tennene opp på 3L omtrent én hullavstand over C.|Направьте C вверх, ушки внутри Н-рамки. Вставьте штифты во второй ряд снизу, ось 6L в нижний с выступом на шаг слева. Поставьте бежевую шестерню зубьями вверх на 3L примерно на шаг выше C.|Richte C nach oben mit den Laschen im H. Setze die Stifte in die zweite Reihe von unten, die 6L-Achse unten mit einem Loch Überstand links. Stecke das beige Rad mit den Zähnen nach oben etwa einen Lochabstand über C auf die 3L-Achse.",FRONT)
    a(64178,GREY,13,-6,-2,"xZy")
    a(99455,WHITE,13,-3.5,0,"xZy")
    axle(6,12.5,-1,-2,"x")
    for x in (11.5,14.5): pin(x,-2,-2,"x")
    a(4519,GREY,13,-4,0,phased("yXz",15))
    a(6589,19,13,-4.6,0,phased("xzY",15))
    stage("87–91","99–105",
        "Hang the blocks between bushes. Slide the 7L shaft through the front bearing, 36T wheel, two bushes and rear bearing. Mesh teeth with valleys. Set both cranks two pitches right, slightly down. Turn by hand.|Heng blokkene mellom bøssinger. Før 7L gjennom fremre lager, 36-hjul, to bøssinger og bakre lager. Før tennene i mellomrommene. Rett begge veivene to hull mot høyre og litt ned. Drei for hånd.|Подвесьте опоры между втулками. Проведите 7L через переднюю опору, колесо 36T, две втулки и заднюю опору. Совместите зубья с впадинами. Направьте кривошипы на два шага вправо и чуть вниз. Проверните вручную.|Hänge die Lagerblöcke zwischen Buchsen. Führe die 7L-Achse durch vorderes Lager, 36er-Rad, zwei Buchsen und hinteres Lager. Richte die Zähne auf die Lücken aus. Stelle beide Kurbeln zwei Löcher nach rechts und leicht nach unten. Prüfe von Hand.",BACK,start)
    a(64178,GREY,13,-6,2,"xZy")
    a(32498,BLACK,13,-7,-1)
    for z in (0,1): a(3713,GREY if b.ed else RED,13,-7,z)
    axle(7,*SCAN_AXIS,0)
    upper, takeoff, crank, lens = scan()
    for s in SIDES:
        axle(5,13,-8,s*2,"x")
        for x in (12,14): a(3713,GREY if b.ed else RED,x,-8,s*2,"yzx")
        a(42003,DARK if b.ed else RED,*SCAN_AXIS,s*2)
        b.local((*SCAN_AXIS,s*3),angle(SCAN_AXIS,crank))
        a(32184,BLACK if b.ed else RED,1,0,0,"zxy")
        b.reset()
    stage("92–94","106–108",
        "Join the two bent beams with their long ends facing left. Key the colour sensor to those ends with a 3L axle. The window looks straight down. Overlap the L and straight rails with their end holes four pitches apart. Add the two inner rockers between matching end holes.|Vend de lange endene av vinkelbjelkene mot venstre. Fest fargesensoren der med 3L-akslingen og vinduet ned. Legg L-bjelkene og de rette skinnene sammen med fire hullavstander mellom endehullene. Sett de to innerste armene mellom tilsvarende hull.|Разверните длинные плечи угловых балок влево. Закрепите там датчик цвета осью 3L окном вниз. Наложите Г-образные балки на прямые, между крайними отверстиями четыре шага. Поставьте пару внутренних рычагов между соответствующими отверстиями.|Richte die langen Schenkel nach links. Befestige den Farbsensor mit der 3L-Achse am Ende, Fenster nach unten. Lege die L-Träger und die geraden Schienen übereinander, vier Lochabstände zwischen den Enden. Die beiden inneren Arme verbinden die entsprechenden Endlöcher.",FRONT,start)
    ux, uy = upper
    for s in SIDES:
        beam(5,c,13,-3,3*s,"xz")
        b.local((*SCAN_BASE,4*s),SCAN_PARK)
        beam(13,c,6,0,0,"xz")
        b.reset()
        a(32009,c,ux,uy-3,s,"yzx")
        a(32526,c,ux+4,uy,2*s,"YzX")
        beam(5,c,ux+2,uy,3*s,"xz")
        pin(ux,uy-1,1.5*s)
        for i in (1,3): pin(ux+i,uy,2.5*s)
    axle(10,ux,uy,0)
    for s in SIDES: a(32123,YELLOW,ux,uy,4.75*s)
    a(95650,WHITE,ux-8,uy-3,0,"ZxY")
    axle(3,ux-8,uy-3,0)
    stage("95–97","109–112",
        "Fit the second 13s parallel to the first pair. In this linkage, take hole 4 from the foot of each inner arm to hole 1 of a 5. Join hole 4 of that 5 to the crank with the 3L shaft and a bush in between. Keep the fifth hole free. Swing both sides together. The sensor must stay level.|Monter neste par 13-ere parallelt. Forbind hull 4 fra foten på hver indre arm med hull 1 i en 5-er. Fest hull 4 på 5-eren til veiven med 3L-aksling og en bøssing imellom. La hull 5 stå fritt. Beveg begge sider sammen. Sensoren skal være vannrett.|Установите вторую пару балок 13 параллельно первой. Соедините отверстие 4 от низа каждого внутреннего рычага с первым отверстием балки 5. Из отверстия 4 балки 5 проведите ось 3L через втулку в кривошип. Отверстие 5 свободно. Поверните обе стороны вместе. Датчик остаётся горизонтальным.|Setze das zweite Paar 13er parallel zum ersten. Verbinde Loch 4 von unten am inneren Arm mit Loch 1 eines 5ers. Verbinde Loch 4 des 5ers über eine Buchse mit der Kurbel durch die 3L-Achse. Loch 5 bleibt frei. Bewege beide Seiten zusammen. Der Sensor bleibt waagerecht.",BACK,start)
    for s in SIDES:
        b.local((15,-3,4*s),SCAN_PARK)
        beam(13,c,6,0,0,"xz")
        b.reset()
        for x,y in ((15,-3),(ux+4,uy)):
            a(32556,GREY,x,y,3*s,"zxy")
        b.local((*takeoff,5*s),angle(takeoff,crank))
        beam(5,RED if b.ed else BLACK,2,0,0,"xz")
        b.reset()
        a(3673,GREY,*takeoff,s*4.5,"zxy")
        axle(3,*crank,s*4)
        a(3713,GREY if b.ed else RED,*crank,4*s)
    stage("98","113",
        "Fit the lower brace to the projecting 6L. Pin the bridge above the end of the right rail. Lock its blocks with a blue pin and feed the 10L through both inner rocker feet. Fit half bushes. Park the sensor to the right.|Sett nedre støtte på 6L-enden. Fest broen over enden av høyre skinne. Lås blokkene med en blå pinne og før 10L gjennom begge indre armføtter. Lås med halvbøssinger. Parker sensoren til høyre.|Наденьте распорку на конец 6L. Закрепите мост над концом правой рейки. Соедините блоки синим штифтом. Проведите 10L через низ обеих внутренних стоек и поставьте полувтулки. Отведите датчик вправо.|Setze die untere Strebe auf den 6L-Überstand. Befestige die Brücke über dem Ende der rechten Schiene. Verbinde die Blöcke mit einem blauen Stift. Stecke die 10L-Achse durch die inneren Armfüße und sichere sie mit Halbbuchsen. Parke den Sensor rechts.",FRONT)
    for s in SIDES:
        a(42003,DARK if b.ed else RED,10,-3,s,"yxZ")
        a(43093,BLUE,9,-3.5,s,"yXz")
        a(32123,YELLOW,*SCAN_BASE,4.75*s)
    axle(10,*SCAN_BASE,0)
    pin(10,-3,0,"z",3)
    beam(3,c,9,-4,0,"zy")
    pin(9,-3.5,0,"y")
    beam(3,c,10,-1,-1,"zx")
    beam(3,c,9,-1,0,"zx")
    pin(9,-1,-1,"x",3)
    pin(9.5,-1,0,"x")


def head(b):
    # Set back the rear sensor, mask and all mast links together for cube clearance.
    b.offset_z = 3
    a, beam, pin, axle, stage, c = b.add, b.beam, b.pin, b.axle, b.stage, b.body
    if b.ed:
        start=stage(0,"114–118",
            "Build the black lower and white upper supports in mirror pairs. Pass the top axle through the lower elbows. Pin the ultrasonic sensor above the white pair with both red eyes facing the tray.|Bygg de svarte og hvite støttene speilvendt. Før toppakslingen gjennom de nedre knekkene. Fest ultralydsensoren over det hvite paret med røde øyne mot brettet.|Соберите зеркальные чёрные нижние и белые верхние опоры. Пропустите ось через нижние колена. Установите ультразвуковой датчик над белой парой красными глазами к лотку.|Baue die schwarzen unteren und weißen oberen Stützen spiegelbildlich. Stecke die Achse durch die unteren Knicke. Befestige den Ultraschallsensor über dem weißen Paar mit roten Augen zum Teller.",BACK)
        for s in SIDES:
            a(32009,0,1+s*3,-10,10,"ZxY")
            a(32348,WHITE,1+s,-11,6,"zxy")
        axle(7,1,-10,6,"x")
        a(95652,WHITE,1,-12,6)
        for y in (-11,-12): pin(1,y,6,"x",3)
        stage(0,"119–122",
            "Fit the two cams from the front. Use the 3L shaft to clear the transverse pin. Fit the grey side clips, then two red links from each side. Check the face stays below the two lenses.|Skyv kamskivene inn forfra. Bruk 3L-akslingen så tverrpinnen går fri. Fest grå sideklips og to røde ledd fra hver side. Hold ansiktet under linsene.|Поставьте два кулачка спереди. Возьмите ось 3L, чтобы не задеть поперечный штифт. Добавьте серые скобы и по два красных звена с каждой стороны. Линзы должны остаться открытыми.|Schiebe beide Nocken von vorn auf. Mit der 3L-Achse bleibt der Querstift frei. Setze die grauen Clips und je zwei rote Laschen seitlich ein. Halte beide Linsen frei.",FRONT,start)
        axle(3,1,-11,3.5,"z")
        for z in (3,3.5): a(6575,0,1,-11,z)
        for x in (-.5,2.5):
            a(6536,GREY,x,-11,3)
            for y in (-11.5,-10.5):
                a(60483,RED,x-.5,y,2,"yzx")
        stage(0,"123–129",
            "Prepare the crest separately. Feed two posts through the top bar and splay the black panels in matching pairs, tallest inside. Clip the assembly behind the sensor. Test the inferred pin depths before tightening.|Bygg kronen separat. Før to stolper gjennom toppbjelken. Spre svarte paneler parvis med de høyeste innerst. Fest bak sensoren. Sjekk antatt pinnedyp før du presser til.|Отдельно соберите гребень. Вставьте две стойки через верхнюю балку. Разведите чёрные панели парами, длинные внутри. Закрепите сзади датчика. Проверьте глубину штифтов.|Baue die Krone separat. Führe zwei Stützen durch den Querträger. Fächere die schwarzen Platten paarweise auf, die längsten innen. Klipse sie hinter den Sensor. Prüfe die geschätzte Stifttiefe.",(-.35,-.18,-1),start)
        beam(5,BLACK,1,-16,6,"xy")
        beam(11,BLACK,1,-15,8.5,"xz")
        for side in SIDES:
            pin(1+side*3,-15,8)
            pin(1+side*4,-15,9)
        for s in SIDES:
            axle(3,1+2*s,-16,6,"y")
            b.local((1+s*1.8,-16.8,5.5),s*12)
            a(64392 if s>0 else 64682,0,0,0,0,"xzY")
            b.local((1+s*3.5,-16,7.5),s*39)
            a(64391 if s>0 else 64683,0,0,0,0,"xzY")
            b.local((1+s*4.5,-15,10),s*80)
            a(87080 if s>0 else 87086,0,0,0,0,"xzY")
            b.reset()
    else:
        start=stage("99–104",0,
            "Build the infrared head separately. Turn the dark window forward. Fit the side blocks and pass two 6L shafts through the red connectors above the window. Leave the centre for the crest.|Lag IR-hodet separat med mørkt vindu frem. Monter sideblokkene og før to 6L-akslinger gjennom de røde koblingene over vinduet. La midten stå fri til kronen.|Соберите ИК-головку отдельно тёмным окном вперёд. Поставьте боковые блоки и две оси 6L через красные соединители над окном. Оставьте место в центре для гребня.|Baue den Infrarotkopf separat mit dem dunklen Fenster nach vorn. Führe zwei 6L-Achsen durch die roten Verbinder über dem Fenster. Lasse die Mitte für den Kamm frei.",FRONT)
        a(95654,WHITE,1,-10,6)
        for s in SIDES:
            a(48989,GREY,1+s*2.5,-13,6,"xyz")
            a(6536,RED,1+s,-15,5,"xyz")
            axle(6,1+s,-15,5)
            a(11946 if s<0 else 11947,WHITE,1+2*s,-15,5,"zyX" if s<0 else "Zyx")
        stage("105–109",0,
            "Pass a 7L axle through both black struts and the lower sensor lug. Fit the short front mask on a 3L. Check the dark window faces the tray.|Skyv en 7L-aksling gjennom begge svarte støtter og nedre sensorfeste. Sett den korte fronten på en 3L. Sjekk at det mørke vinduet vender mot brettet.|Проденьте ось 7L через чёрные стойки и нижнюю проушину датчика. Поставьте короткую маску на 3L. Проверьте, что тёмное окно смотрит на лоток.|Führe eine 7L-Achse durch beide schwarzen Stützen und die untere Sensorlasche. Setze die kurze Front auf eine 3L-Achse. Das dunkle Fenster zeigt zum Teller.",BACK,start)
        axle(7,1,-10,6,"x")
        axle(3,1,-10,3)
        beam(3,RED,1,-10,3,"xz")
        for s in SIDES:
            a(32009,0,1+3*s,-10,10,"ZxY")
            a(60483,RED,1+2*s,-10,3,"yzx" if s>0 else "YzX")
        stage(110,0,
            "Press three blade roots into the red crown connectors. Place the tallest upright, then fan the others towards the rear. Confirm all tips clear the arm.|Sett de tre bladene inn i de røde koblingene. Sett det høyeste loddrett og spre resten bakover. Sjekk klaring til armen.|Вставьте три лопасти в красные соединители. Высокую направьте вертикально, остальные веером назад. Проверьте зазор до рычага.|Stecke die drei Klingen in die roten Verbinder. Stelle die höchste senkrecht und fächere die anderen nach hinten auf. Prüfe den Abstand zum Arm.",(.82,-.3,-1),start)
        for k,deg in enumerate((0,24,62)):
            a(32013,RED,1,-15.75,3.8+k*1.4,"xzY")
            a(98568,RED,1,-16.2,3.8+k*1.4,tilt("xZy",-deg))
    stage("111–113","130–132",
        "Fit the two 7s six pitches apart behind the bed. Seat the left 5 under the splice on the projecting blue pin. Clip the uprights onto both blocks. With the fork raised, check a 56 mm gauge. Route the 35 cm lead below, leave the 50 cm loop outside the scanner arms.|Legg de to 7-erne seks hullavstander fra hverandre bak rammen. Fest venstre 5-er under skjøten på den blå pinnen. Fest stolpene på begge blokkene. Løft gaffelen og prøv en kube på 56 mm. Før 35 cm under, la løkken på 50 cm ligge utenfor skanneren.|Установите две балки на 7 сзади с интервалом в шесть шагов. Под стыком слева закрепите балку на 5 на выступающем синем штифте. Установите стойки на блоки. Поднимите вилку и проверьте куб 56 мм. Кабель 35 см проложите снизу, петлю 50 см оставьте снаружи сканера.|Setze beide 7er hinten mit sechs Lochabständen ein. Stecke den linken 5er unter der Verbindung auf den blauen Stift. Befestige die Stützen an den Blöcken. Prüfe bei angehobener Gabel einen 56-mm-Würfel. Führe das 35-cm-Kabel unten und die 50-cm-Schlaufe außen um den Scanner.",BACK)
    for x in (-2,4):
        s = 1 if x > 0 else -1
        beam(7,c,x,4,10 if s<0 else 9,"zy")
        if s<0:
            beam(5,c,x,5,7,"zy")
            for z in (7,9): pin(x,4.5,z,"y")
        else:
            for z in (6,7): pin(x,3.5,z,"y")
        a(42003,DARK if b.ed else RED,x,3,11,"xzY")
        for z in (11,12): pin(x,3.5,z,"y")
        a(43093,BLUE,x+s*.5,3,10,"XyZ" if s>0 else "xyz")
        beam(7,BLACK,x+s,0,10,"yx")
        pin(x+s*.5,-3,10,"x")
        axle(2,x+s*.5,-2,10,"x")
    b.offset_z = 0
    stage("114–116","133–135",
        "Seat the EV3 screen up, buttons left. Trace A to the fork, B to the tray, C to the scanner. In the original, distance goes to 1 and colour to 2. The project expects colour on 3. Check your choice and test an empty sweep first.|Sett EV3 med skjermen opp og knappene til venstre. Spor A til gaffel, B til brett og C til skanner. Originalen bruker avstand på 1 og farge på 2. Prosjektet bruker farge på 3. Sjekk valget og prøv bevegelsen uten kube først.|Поставьте EV3 экраном вверх, кнопками влево. A ведёт к вилке, B к лотку, C к сканеру. В оригинале дальномер на 1, цвет на 2. В проекте цвет на 3. Сверьте вариант и проверьте ход без кубика.|Setze den EV3 mit Display oben und Tasten links ein. A führt zur Gabel, B zum Teller, C zum Scanner. Im Original liegt Abstand auf 1 und Farbe auf 2. Das Projekt nutzt Farbe an 3. Prüfe die Wahl und bewege zuerst ohne Würfel.",(-.48,-.38,-1))
    a(95646,WHITE,-8,-1,-7,"Zyx")
    beam(5,GREY,-14,4,-7,"zy")
    for z in (-8,-5 if b.ed else -6): pin(-14,3.5,z,"y")
    pin(-12,1,-2.5)
    beam(3,GREY,-12,-1,-2,"xz")
    for x in (-12,-11): pin(x,-1,-2.5)


def make(education):
    b = Build(education)
    bed(b)
    turntable(b)
    fork(b)
    scanner(b)
    head(b)
    b.save()


if __name__ == "__main__":
    make(False)
    make(True)

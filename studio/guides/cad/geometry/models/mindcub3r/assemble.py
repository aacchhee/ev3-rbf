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

BLACK, BLUE, RED, YELLOW, WHITE, GREY, DARK = 0, 1, 4, 14, 15, 71, 72
BEAM = {3:32523, 5:32316, 7:32524, 9:40490, 11:32525, 13:41239, 15:32278}
ROD = {2:32062, 3:4519, 4:3705, 5:32073, 6:3706, 7:44294, 8:3707}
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
               "0 // Provisional joints and substitutions in AUDIT.md. No cables or reference cube in this file."]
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
    for x in (-6,-4,-2,1): pin(x,3.5,9,"y")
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
    for x in (-3,3):
        axle(6,x,-.5,0,"y")
        a(32270,BLACK,x,-3,0,"xZy")
    if b.ed:
        a(3713,GREY,-3,0,0,"xZy")
    else:
        for y in (-.25,.25): a(32123,YELLOW,-3,y,0,"xZy")
    stage("22–25","24–32",
          "Build up the left end of the frame. Stand A with its hub above the rail and outlet down. Slide the 7L axle across the hub. Check equal projection on both sides before fixing the cheeks.|Bygg opp venstre rammeende. Sett A med navet øverst og kontakten ned. Skyv 7L-akslingen gjennom navet. Sjekk at den stikker like langt ut på hver side før du fester vangene.|Нарастите левый край рамки. Установите A ступицей вверх, гнездом вниз. Проведите ось 7L через ступицу. Выступы с обеих сторон должны быть равны до установки щёк.|Erhöhe das linke Rahmenende. Stelle A mit der Nabe oben und der Buchse unten auf. Schiebe die 7L-Achse durch die Nabe. Prüfe vor dem Anbau der Wangen den gleichen Überstand.")
    a(48989,GREY,-7,-3,0,"zxy")
    pin(-12,-3.5,0,"y")
    beam(9,c,-10,-4,0)
    beam(7,c,-13,-5,0)
    for x in (-14,-11): pin(x,-4.5,0,"y")
    a(95658,WHITE,-22,-7,0,"zXY")
    axle(7,-22,-7,0,"z")
    pin(-19,-3,0,"z",3)
    stage("26–34","33–43",
          "Add the mirrored doglegs along the frame. Slide the short crank links onto the hub axle from outside. Match both angles. Leave the outer pivots free to receive the fork.|Legg de speilvendte knekkbjelkene langs rammen. Skyv de korte veivene inn på navakslingen utenfra. Still begge likt. La de ytre festene være frie til gaffelen.|Установите зеркальные изогнутые балки вдоль рамы. Наденьте короткие кривошипы снаружи под одним углом. Оставьте внешние шарниры свободными для вилки.|Lege die geknickten Träger spiegelbildlich an den Rahmen. Schiebe die kurzen Kurbeln von außen auf die Nabenachse. Richte beide gleich aus. Die äußeren Gelenke bleiben für die Gabel frei.",BACK)
    for s in SIDES:
        a(32009,long,-19,-3,s,"YzX")
        if s>0: pin(-13,-3,0,"z",3)
        b.local((-22,-7,3*s),0)
        a(42003,BLACK if b.ed else RED,0,1,0,"zyX")
        b.beam(7,c,3,2,s,"xz")
        pin(0,2,s*.5)
        b.reset()
    a(64179,GREY,-12,-1,-2,"yzx")
    for x in (-14,-10):
        pin(x,-3,-1,"z",3)
    stage("35–38","44–46",
          "Fit the right tower on the two leg pins. Turn the base over. Insert the four vertical foot axles through the corner blocks. Keep the lower ends parallel.|Fest høyre tårn på de to beinpinnene. Snu understellet. Sett fire loddrette fotakslinger gjennom hjørnefestene. Hold endene parallelle.|Закрепите правую стойку на двух штифтах ног. Переверните основание. Вставьте четыре вертикальные оси через угловые блоки. Концы параллельны.|Stecke den rechten Turm auf die beiden Beinstifte. Drehe den Boden um. Führe vier senkrechte Fußachsen durch die Eckverbinder. Die Enden bleiben parallel.",UNDER)
    beam(7,c,8,-3,0)
    for x in (5,6): pin(x,-2.5,0,"y")
    for s in SIDES:
        beam(5,c,8,-1,1*s,"yx")
        pin(7.5,1,s,"x")
        pin(7.5,0,s,"x")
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
        "Cover the hub with parallel slats. Pin the outer slats first, then slide the two 9-hole edge beams over the projecting pins. Check the centre is flat and nothing rubs below.|Dekk navet med parallelle bjelker. Fest de ytre først og skyv de to 9-bjelkene inn på pinnene. Kontroller at midten er flat og at ingenting subber under.|Закройте ступицу параллельными балками. Скрепите крайние, затем наденьте две балки на 9 на выступающие штифты. Проверьте плоскость и свободный ход снизу.|Decke die Nabe mit parallelen Trägern ab. Verbinde zuerst die äußeren. Schiebe zwei 9er auf die vorstehenden Stifte. Prüfe die ebene Mitte und den Freigang unten.",(.73,-.9,-1),start)
    for z in range(-2,3):
        beam(5,c,0,-5,z,"xz")
    for s in SIDES:
        beam(7,c,3*s,-5,0,"zy")
        pin(3*s,-4.5,0,"y")
        beam(5,c,0,-5,s*3,"xz")
        beam(9,c,0,-5,s*4,"xz")
        for x in (-2,0,2):
            pin(x,-5,3*s,"z",3)
            if x and s>0: pin(x,-5,0,"z",3)
        pin(s,-5,-s,"z",3)
    stage("49–53","59–62",
        "Lift the front and rear stops from the ends of each 9. Slide an 8L axle through their top eyes, with one sleeve between two bushes. Leave the faces parallel.|Reis stoppene i begge ender av 9-bjelkene. Skyv en 8L-aksling gjennom topphullene med en hylse mellom to bøssinger. Sidene skal være parallelle.|Поднимите ограничители у концов балок на 9. Пропустите ось 8L сквозь верхние отверстия, поставив муфту между двумя втулками. Грани параллельны.|Richte an den Enden der 9er die Anschläge auf. Schiebe eine 8L-Achse durch die oberen Augen, eine Hülse zwischen zwei Buchsen. Die Seiten bleiben parallel.",FRONT,start)
    for s in SIDES:
        axle(8,0,-7,4*s,"x")
        a(6538,GREY,0,-7,4*s,"yzx")
        for t in SIDES:
            a(3713,GREY if b.ed else RED,1.5*t,-7,4*s,"yzx")
            a(60483,c,2.5*t,-7,4*s,"zxy")
            a(60483,c,3.5*t,-7,4*s,"zxy")
            pin(3*t,-6,4*s,"x")
    stage("54–58","63–67",
        "For this proposed tray use two shorter 6L side rails to clear the 8L ends. Centre the sleeves. Put two upright links on either side of each sleeve. Lock the lower edges with paired 5s. Check the opposing rails are eight pitches apart.|Bruk to kortere 6L-sideakslinger i dette forslaget så 8L-endene går fri. Sentrer hylsene. Sett to stående ledd på hver side av hver hylse. Lås underkantene med par av 5-bjelker. Kontroller åtte hullavstander mellom motstående stenger.|Здесь предложены боковые оси 6L, чтобы концы осей 8L оставались свободными. Выровняйте муфты по центру. Поставьте по два вертикальных звена с каждой стороны муфты и закрепите низ парами балок на 5. Между осями противоположных сторон восемь шагов.|Nimm hier versuchsweise zwei kürzere 6L-Seitenachsen, damit die 8L-Enden frei bleiben. Zentriere die Hülsen. Setze je zwei aufrechte Laschen auf beide Seiten jeder Hülse. Sichere die Unterkanten mit je zwei 5ern. Prüfe acht Lochabstände zwischen gegenüberliegenden Stangen.",BACK,start)
    for s in SIDES:
        axle(6,4*s,-7,0,"z")
        a(6538,GREY if b.ed else RED,4*s,-7,0)
        for t in SIDES:
            a(60483,c,4*s,-7,t*1.5,"Xzy")
            a(60483,c,4*s,-7,t*2.5,"Xzy")
            pin(4*s,-6,t*2)
            a(43093,BLUE,4*s,-5,t*3.5,"zxy" if t>0 else "Zyx")
            beam(5,c,2.5*t,-4,4*s,"xz")
            a(42003,DARK if b.ed else RED,5*t,-6,4*s,"xyz")
            pin(4.5*t,-4,3.5*s)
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
        b.local((-16,-5,0),-48)
    def rail(p,y,z,n,col):
        beam(n,col,p,y,z,"xz")
    start=stage("60–63","69–74",
        "Start the fork separately. Make opposite cheeks, short bent ends inward. Insert the blue pins from the outside. Overlap the 11-hole tails by four holes, keeping both tails flush.|Start gaffelen separat. Lag to speilvendte sider med knekkene inn. Sett blå pinner inn utenfra. Overlapp 11-bjelkene med fire hull og rett inn endene.|Соберите вилку отдельно. Короткие загибы направьте внутрь. Снаружи вставьте синие штифты. Наложите хвостовики на 11 с перекрытием в четыре отверстия. Выровняйте концы.|Baue die Gabel separat. Richte die kurzen Knicke nach innen. Setze die blauen Stifte von außen ein. Überlappe die 11er um vier Löcher. Richte beide Enden bündig aus.",(.3,-.56,-1))
    pose()
    for s in SIDES:
        rail(1,0,5*s,11,c if b.ed else RED)
        rail(6,0,4*s,7,c)
        for x in (3,5): pin(x,0,4*s, "z",3)
    stage("64–67","75–78",
        "Join both sides with the 7-hole ties. Push the 15s onto the outer pins and add the short tip connectors. Count the same number of exposed holes on each side.|Bind sidene sammen med 7-bjelkene. Trykk 15-bjelkene på ytterpinnene og sett korte koblinger i spissene. Tell like mange frie hull på begge sider.|Свяжите стороны перемычками на 7. Насадите балки на 15 на внешние штифты и добавьте короткие наконечники. Сверьте число свободных отверстий по сторонам.|Verbinde beide Seiten mit den 7ern. Drücke die 15er auf die äußeren Stifte und ergänze die kurzen Endverbinder. Zähle auf beiden Seiten gleich viele freie Löcher.",FRONT,start)
    pose()
    for s in SIDES:
        rail(9,0,3*s,15,b.long)
        rail(12,0,4*s,5,c)
        for x in (4,6,8,10,12):
            pin(x,0,3.5*s)
        a(42003,DARK if b.ed else RED,15,1,4*s,"xyz")
        pin(15,0,3.5*s)
    for x in (5,9):
        beam(7,c,x,1,0,"zy")
        for s in SIDES:
            if x==5: rail(7,1,4*s,5,RED)
            pin(x,1,3.5*s)
    stage("68–73","79–84",
        "Make the pressing bar. Sandwich the two hanging ends between 9s. Insert red stops from the front, then the axle and spacers below. Seat the bar squarely across the fork. Both stops must face the tray.|Lag pressbøylen. Legg de hengende endene mellom to 9-bjelker. Sett inn røde stoppere forfra, så aksling og avstandsstykker under. Fest bøylen på tvers med begge stoppere mot brettet.|Соберите прижим. Зажмите подвесы между балками на 9. Вставьте красные упоры спереди, ниже ось с втулками. Закрепите поперёк вилки. Оба упора обращены к лотку.|Baue den Druckbügel. Lege die Hänger zwischen zwei 9er. Stecke rote Anschläge von vorn, dann Achse und Hülsen unten ein. Setze den Bügel quer ein. Beide Anschläge zeigen zum Teller.",(-.52,-.6,-1),start)
    pose()
    for x in (17,18): beam(9,c,x,0,0,"zx")
    for s in SIDES:
        beam(5,c,16,2,4*s,"yx")
        for z in (2,3): pin(17.5,0,z*s,"x")
        pin(17,0,s*4,"x",3)
        a(32054,RED,16,4,s*4)
        beam(3,DARK if b.ed else RED,17,2,s*4,"yx")
        pin(16.5,2,4*s,"x")
    axle(8,16,3,0)
    a(6538,RED,16,3,0)
    for z in (-2,2): a(3713,GREY if b.ed else BLACK,16,3,z)
    stage("74–80","85–91",
        "Assemble the return yoke from the bottom axle up. Put the two black angles between the bushes. Insert the upper pins last. This proposed linkage should fold without twisting the two arms.|Bygg returbøylen fra den nedre akslingen. Legg de svarte vinklene mellom bøssingene. Sett inn toppinnene sist. Prøv at det foreslåtte leddet foldes uten å vri armene.|Соберите обратную тягу с нижней оси. Между втулками поместите два чёрных уголка. Верхние штифты вставьте последними. Проверьте, что предложенная тяга складывается без перекоса.|Baue den Rückführbügel von der unteren Achse aus. Setze beide schwarzen Winkel zwischen die Buchsen. Stecke die oberen Stifte zuletzt ein. Prüfe, ob die vorgeschlagene Kopplung ohne Verwindung einklappt.",BACK,start)
    dx, dy, _ = apply(spin(-48),(9,0,0))
    tx, ty = -16+dx, -5+dy
    vx, vy, _ = apply(spin(6),(0,6,0))
    bx, by = tx+vx, ty+vy
    for s in SIDES:
        b.local((tx,ty,s*2),6)
        beam(7,c,0,3,0,"yz")
        b.reset()
        pin(tx,ty,s*2.5)
    axle(8,bx,by,0)
    for s in SIDES:
        a(32123,YELLOW,bx,by,3.25*s)
        a(32526,BLACK,bx,by,s,"xzY")
    stage("81–83","92–94",
        "Lower the fork over A. Feed the pivot axles from the outside and pin the fairings on with their narrow ends down. The crank angle is inferred. Move by hand and stop at any contact with the brick.|Senk gaffelen over A. Før akslingene inn utenfra og fest panelene med spissene ned. Veivvinkelen er anslått. Beveg for hånd og stopp ved kontakt med EV3.|Опустите вилку над A. Введите оси снаружи и закрепите панели узкими концами вниз. Угол кривошипа предположительный. Двигайте рукой до первого касания блока.|Senke die Gabel über A. Schiebe die Achsen von außen ein. Befestige die Verkleidung mit Spitzen nach unten. Der Kurbelwinkel ist geschätzt. Bewege von Hand und stoppe bei Kontakt mit dem Stein.",(-.45,-.32,-1))
    pose()
    for s in SIDES:
        axle(3,0,0,s*4)
        a(48989,GREY,0,0,2*s,"xyz")
        a(64681 if s<0 else 64393,0 if b.ed else WHITE,4,0,6*s,"zyX")
        a(64391 if s<0 else 64683,0 if b.ed else WHITE,5,0,6*s,"Zyx")
        for x in (1,2): pin(x,0,5.5*s)


def scanner(b):
    a, beam, pin, axle, stage, c = b.add, b.beam, b.pin, b.axle, b.stage, b.body
    start = stage("84–86","95–98",
        "Stand one H frame upright. Pin C to the inside, socket down. Put a 3L shaft and the tan bevel on the upward output. Check the small gear turns without touching the frame.|Reis én H-ramme. Fest C på innsiden med kontakten ned. Sett en 3L-aksling og det lyse vinkelhjulet på utgangen øverst. Sjekk at hjulet går fritt.|Поставьте Н-раму вертикально. Закрепите C изнутри гнездом вниз. На верхний выход поставьте ось 3L и бежевую коническую шестерню. Проверьте зазор до рамы.|Stelle einen H-Rahmen auf. Befestige C innen mit der Buchse unten. Stecke eine 3L-Achse und das beige Kegelrad oben auf. Prüfe den Abstand zum Rahmen.",BACK)
    a(64178,GREY,13,-4,-2,"xZy")
    a(99455,WHITE,13,-3.5,0,"zxy")
    for x in (12,14): pin(x,-3,-1.5)
    axle(3,13,-4,0,"y")
    a(6589,19,13,-4.25,0,"xZy")
    if b.ed:
        a(32123,YELLOW,13,-4.75,0,"xZy")
        a(6536,RED,13,-5.5,0,"yXz")
    stage("87–91","99–105",
        "Mirror the H frame. Insert the 36-tooth wheel between the frames before closing them. Run the 7L axle horizontally through the bearing links. Check the proposed bevel mesh by hand before fitting the crank.|Speilvend H-rammen. Legg 36-tannshjulet mellom rammene før de lukkes. Før 7L-akslingen vannrett gjennom lagerleddene. Kontroller inngrepet for hånd før du monterer sveiven.|Установите вторую Н-раму зеркально. До закрытия поместите между рамами колесо на 36 зубьев. Проденьте ось 7L горизонтально через опоры. Проверьте предполагаемое зацепление до установки кривошипа.|Spiegele den H-Rahmen. Setze das 36er-Rad vor dem Schließen zwischen die Rahmen. Schiebe die 7L-Achse waagerecht durch die Lager. Prüfe den vorgeschlagenen Eingriff vor der Kurbelmontage.",(.78,-.74,-1),start)
    a(64178,GREY,13,-4,2,"xZy")
    for x in (12,14): pin(x,-3,1.5)
    for s in SIDES:
        beam(3, DARK if b.ed else RED,13,-6.5,s*3,"xz")
        if s<0: a(48989,GREY,16,-3,0,"xyz")
        pin(12,-6.5,s*2.5)
    a(32498,BLACK,13,-6.5,-.75)
    axle(7,13,-6.5,0)
    for s in SIDES:
        a(32184,BLACK if b.ed else RED,12,-6.5,s*4,"zxy")
    stage("92–94","106–108",
        "Pin the first two 13s outside the uprights. Build the sensor bridge with the bends facing each other. Feed its axle through the centre of the colour sensor tab. Aim the window down, socket up.|Fest de to første 13-bjelkene på utsiden. Bygg sensorbroen med knekkene mot hverandre. Før akslingen gjennom midten av fargesensorens feste. Vindu ned, kontakt opp.|Снаружи установите первые две балки на 13. Соберите мостик загибами навстречу. Проденьте ось через центр крепления датчика цвета. Окно вниз, гнездо вверх.|Stecke die ersten beiden 13er außen an die Stützen. Baue die Sensorbrücke mit den Knicken zueinander. Schiebe die Achse durch die Mitte der Farbsensorlasche. Fenster unten, Buchse oben.",FRONT,start)
    theta = -53.130102354156
    for s in SIDES:
        b.local((11,-2,3*s),theta)
        beam(13,c,6,0,0,"xz")
        b.reset()
        pin(11,-2,2.5*s)
        a(32009,c,18.2,-13.6,s,"yzx")
    a(95650,WHITE,10.2,-13.6,0,"ZxY")
    axle(3,10.2,-13.6,0)
    stage("95–97","109–112",
        "Close the parallelogram with the second pair of 13s. Feed pivots inwards through the ends. Match both crank links. Sweep the head by hand. The lens must stay horizontal and the links clear the gear.|Lukk parallellogrammet med det andre paret 13-bjelker. Sett leddpinner innover gjennom endene. Still veivene likt. Beveg hodet for hånd. Linsen skal ligge vannrett og leddene gå klar av tannhjulet.|Замкните параллелограмм второй парой балок на 13. Вставьте шарниры снаружи через концы. Выровняйте кривошипы. Вручную проверьте горизонтальность окна и зазор до колеса.|Schließe das Parallelogramm mit den übrigen 13ern. Stecke die Gelenke von außen ein. Stelle beide Kurbeln gleich. Prüfe von Hand, ob die Linse waagerecht bleibt und die Streben am Zahnrad vorbeilaufen.",BACK,start)
    for s in SIDES:
        b.local((15,-2,3*s),theta)
        beam(13,c,6,0,0,"xz")
        b.reset()
        pin(15,-2,s*2.5)
        beam(7,c,19.2,-11.6,s*2,"xz")
        pin(18.2,-11.6,s*2,"z",3)
        pin(22.2,-11.6,s*2.5)
        beam(5,RED if b.ed else BLACK,13,-6.5,s*5,"xz")
        a(43093,BLUE,11,-6.5,s*4.5,"Zyx" if s>0 else "zxy")
    stage("98","113",
        "Offer the tower to the right-hand bracket. Slide the 5L cross axle in from the front. Check the proposed attachment at both lower corners. Move the head away from the tray for loading.|Sett tårnet mot festet til høyre. Før 5L-akslingen inn forfra. Kontroller de foreslåtte festene i begge nedre hjørner. Flytt hodet bort fra brettet før innlasting.|Подведите башню к правой опоре. Вставьте ось 5L спереди. Проверьте предложенные нижние крепления с обеих сторон. Отведите головку от лотка перед загрузкой.|Setze den Turm rechts an. Schiebe die 5L-Achse von vorn ein. Prüfe beide vorgeschlagenen unteren Eckbefestigungen. Schwenke den Kopf vor dem Einsetzen vom Teller weg.",FRONT)
    axle(5,11,-3,0)
    for s in SIDES:
        beam(3,c,10,-3,s,"xz")
        if s>0: pin(10,-3,0,"z",3)
        a(32054,RED,9,-3,2*s,"zxy" if s<0 else "Zyx")
    assert abs((7.2**2+9.6**2)**.5-12)<1e-8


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
        axle(7,0,-10,8,"x")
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
        a(95654,WHITE,1,-11,6)
        for s in SIDES:
            a(48989,GREY,1+s*2.5,-13,6,"xyz")
            a(6536,RED,1+s,-15,5,"xyz")
            axle(6,1+s,-15,5)
            a(11946 if s<0 else 11947,WHITE,1+2*s,-15,5,"zyX" if s<0 else "Zyx")
        stage("105–109",0,
            "Build the lower mask on a 5L axle. Clip it below the IR window, then add the two bent struts from behind. Check the struts lean towards the tray and the window stays open.|Bygg underdelen på en 5L-aksling. Fest under IR-vinduet. Legg til de to knekkbjelkene bakfra. De skal helle mot brettet og la vinduet være fritt.|Соберите нижнюю часть на оси 5L. Закрепите под ИК-окном, затем поставьте сзади две изогнутые стойки. Наклоните их к лотку, оставив окно открытым.|Baue die Unterseite auf einer 5L-Achse. Befestige sie unter dem IR-Fenster und setze hinten zwei geknickte Streben an. Sie neigen sich zum Teller. Das Fenster bleibt frei.",BACK,start)
        axle(5,1,-10,4)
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
        "Fit the two 5s behind the rail, posts six pitches apart. The proposed setback adds three pitches behind the tray. Check a 56 mm cube with the fork parked. Run the 35 cm distance lead underneath. Leave a loop in the 50 cm colour lead outside the moving arms. Check both sight lines with the tray empty.|Fest to 5-ere bak bjelken, stolper seks hullavstander fra hverandre. Forslaget flytter hodet tre hull bakover. Prøv en kube på 56 mm med gaffelen oppe. Legg avstandskabelen på 35 cm under. La fargekabelen på 50 cm ha en løkke utenfor armene. Sjekk siktlinjene med tomt brett.|Закрепите две балки 5 за рельсом, между стойками шесть шагов. Головка смещена назад на три шага. Примерьте кубик 56 мм с поднятой вилкой. Снизу проложите провод дальномера 35 см. Оставьте петлю провода цвета 50 см снаружи рычагов. Проверьте обзор обоих датчиков.|Setze zwei 5er hinter die Schiene, Pfosten sechs Lochabstände auseinander. Der Kopf ist probeweise drei Löcher nach hinten versetzt. Prüfe mit einem 56-mm-Würfel bei gehobener Gabel. Führe das 35-cm-Abstandskabel unten durch. Lasse im 50-cm-Farbkabel außen eine Schlaufe. Prüfe beide Sichtlinien bei leerem Teller.",BACK)
    for x in (-2,4):
        s = 1 if x > 0 else -1
        beam(5,c,x,4,9,"zy")
        a(48989,GREY,x,3,10,"yZX")
        for z in (7,9,11): pin(x,3.5,z,"y")
        beam(7,BLACK,x+s,0,10,"yx")
        for y in (3,-3): pin(x+s*.5,y,10,"x")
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

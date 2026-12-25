"""Robot Educator, Education 45544. Hole pitch is one, +Z faces the forks."""
import json
from math import asin, atan2, cos, hypot, sin
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from home_steps import Build, Vec, X, Y, Z, U, RED, BLUE, GREY, WHITE, BLACK, DARK, YELLOW
from render import stages

ENTRY = next(e for e in json.loads((HERE.parents[3] / "catalogue.json").read_text(encoding="utf8"))
             if e["id"] == "driving-base")
PAIR = (-1, 1)
REAR = (-.8, -.55, -1)
FRONT = (.86, -.53, 1)


# 41897 radius 70 LDU. The 22.5 LDU ball is 40 down and 260 behind the hubs.
# In the pitched frame the rear contact lies at 40 cos(a) + 260 sin(a) + 22.5.
PITCH = asin((70-22.5) / hypot(40, 260)) - atan2(40, 260)


def pitched(v):
    x, y, z = v
    return Vec(x, cos(PITCH)*y - sin(PITCH)*z, sin(PITCH)*y + cos(PITCH)*z)


class Mounted(Build):
    def part(self, pid, colour, pos, x=X, y=Y):
        # The driven wheels can spin about the axle. Keep a tread and a pole
        # of the free steel ball precisely on the floor even in the faceted mesh.
        if pid in (41897, 56908, 41669, 55013, 99948):
            super().part(pid, colour, pitched(pos), x, y)
        else:
            super().part(pid, colour, pitched(pos), pitched(x), pitched(y))


def make(key, title):
    folder = HERE if key == "driving-base" else HERE / key
    folder.mkdir(exist_ok=True)
    cls = Build if key == 'cuboid' else Mounted
    return cls(folder / "model.ldr", kit=45544, title=title,
                 manual=ENTRY.get("modules", {}).get(key, ENTRY["url"]))


def drive(b, s):
    # The grey beam drops 4/5 stud per hole past its elbow.
    b.part(95658, WHITE, (3*s, 0, 0))
    b.pin((4*s, -3, -2), s*X, 6558)
    b.part(32271, GREY, (4*s, -3, -4), Y, -X)
    b.axle(4, (3.5*s, -3, -4))
    b.wheel(59443, RED, (1.5*s, -3, -4))
    b.pin((4.5*s, -1.4, 3.2), -s*X, 43093)
    b.pin((4.5*s, -3, 0))
    for z in (1, 2):
        b.pin((4*s, -3, z), -s*X, 6558)


def hub(b, s):
    b.part(32526, GREY, (5*s, 1, 0), Z, -X)
    for y in (-1, 1):
        b.pin((5.5*s, y, 0))
    b.pin((5.4*s, 0, 0), -s*X, 55013, DARK)
    b.beam(3, (6*s, 0, 0), Y)


def fork(b, s):
    b.part(32348, WHITE, (5*s, .2, 7.4), U, -X)
    b.pin((4.5*s, -2.2, 2.6), s*X, 43093)
    b.pin((6.4*s, .2, 7.4), -s*X, 87083, DARK)


def base():
    b = make("driving-base", "Robot Educator · Driving base")
    b.chapter("First drive and bridge|Første drivverk og bro|Первый привод и перемычка|Erster Antrieb und Brücke")
    b.step("2-5", "Put a long blue pin above the hub. Fit the grey bent rail with its tip down. Join the black 4L axle to a red sleeve at the rear. Add an axle pin at the tip and three pins along the rail.|Sett en lang blå pinne over navet. Fest den grå vinkelbjelken med spissen ned. Koble den svarte 4L-akselen til en rød hylse bak. Sett en akselpinne i spissen og tre pinner langs bjelken.|Вставьте длинный синий штифт над ступицей. Поставьте серую балку концом вниз. Сзади соедините чёрную ось 4L с красной муфтой. Вставьте полуось на конце и три штифта вдоль балки.|Stecke einen langen blauen Stift über die Nabe. Setze den grauen Winkelbalken mit der Spitze nach unten auf. Verbinde hinten die schwarze 4L-Achse mit einer roten Hülse. Setze einen Achsstift in die Spitze und drei Stifte in den Balken.", eye=FRONT)
    drive(b, 1)
    b.step("6-8", "Hang the grey L from the rail. Pin above and below the hub. Pass the 8L axle from inside and cap the two pins with the black beam.|Heng den grå L-bjelken på skinnen. Sett pinner over og under navet. Skyv 8L-akselen inn fra innsiden og fest den svarte bjelken på pinnene.|Подвесьте серый уголок. Поставьте штифты над и под ступицей. Проденьте ось 8L изнутри и наденьте чёрную балку на штифты.|Hänge den grauen L-Balken ein. Setze je einen Stift über und unter die Nabe. Schiebe die 8L-Achse von innen ein und setze den schwarzen Balken auf die Stifte.", eye=FRONT)
    hub(b, 1)
    b.step("9", "Fit the white fork to the slope with a blue axle pin. Push the 4L stop axle out through its nose. The cross ends of the two blue axle pins face opposite ways, each into an end hole.|Fest den hvite gaffelen i skrådelen med en blå akselpinne. Før 4L-akselen med stopp ut gjennom spissen. Kryssendene på de to blå akselpinnene peker hver sin vei inn i hvert sitt endehull.|Прикрепите белую вилку к скосу синей полуосью. Проденьте ось 4L с упором наружу через носок. Крестовые концы двух синих полуосей направьте в противоположные стороны, каждый в крайнее отверстие балки.|Befestige die weiße Gabel mit einem blauen Achsstift an der Schräge. Schiebe die 4L-Achse mit Anschlag nach außen durch die Spitze. Die Kreuzenden der zwei blauen Achsstifte zeigen in entgegengesetzte Richtungen, jeweils in ein Endloch.", eye=FRONT)
    fork(b, 1)
    b.step("10-12", "Build the 5 × 7 bridge separately. Insert two black pins along the top edge. Put two blue axle pins and grey cross blocks on the lower corners.|Bygg broen på 5 × 7 separat. Sett to svarte pinner øverst. Fest to blå akselpinner og grå krysskoblinger i de nedre hjørnene.|Отдельно соберите раму 5 × 7. Вставьте два чёрных штифта сверху. Установите в нижних углах синие полуоси и серые поперечные соединители.|Baue die Brücke aus dem 5 × 7-Rahmen separat. Stecke oben zwei schwarze Stifte ein. Setze unten zwei blaue Achsstifte und graue Querverbinder in die Ecken.", start=4, eye=REAR)
    b.part(64179, GREY, (0, -4, 2), U, Z)
    for s in PAIR:
        b.pin((2*s, -6.5, 2), U)
        b.pin((3*s, -2, 1.5), -Z, 43093)
        b.part(6536, GREY, (3*s, -2, 1), Z, U)
    b.step("13-14", "Press the bridge onto the two projecting blue pins. Insert the grey 3L axle halfway across the red coupling.|Trykk broen på de to blå pinnene. Skyv den grå 3L-akselen inn til midten av den røde koblingen.|Насадите раму на два синих штифта. Вставьте серую ось 3L до середины красной муфты.|Drücke die Brücke auf die beiden blauen Stifte. Schiebe die graue 3L-Achse bis zur Mitte der roten Kupplung ein.", eye=(-1,-1,-1))
    b.axle(3, (0, -3, -4))
    b.chapter("Second drive and floor|Andre drivverk og bunn|Второй привод и основание|Zweiter Antrieb und Boden")
    b.step("15-17", "Start the opposite motor separately. Mirror the rail and pin layout. Point the second red sleeve towards the first.|Bygg den andre motoren separat. Speilvend skinnen og pinnene. Vend den andre røde hylsen mot den første.|Отдельно соберите второй мотор. Установите балку и штифты зеркально. Направьте красные муфты друг к другу.|Baue den zweiten Motor separat. Spiegle die Anordnung des Balkens und der Stifte. Richte die zweite rote Hülse auf die erste aus.", start=6)
    drive(b, -1)
    b.step("18-20", "Pin on the L and black beam. Feed the second 8L axle out through the red hub.|Fest L-bjelken og den svarte bjelken. Før den andre 8L-akselen ut gjennom det røde navet.|Закрепите уголок и чёрную балку. Выведите вторую ось 8L через красную ступицу.|Stecke den L-Balken und den schwarzen Balken fest. Führe die zweite 8L-Achse durch die rote Nabe nach außen.", start=6)
    hub(b, -1)
    b.step("21", "Add the other white fork and outward stop axle. Keep both fork tips level.|Fest den andre hvite gaffelen med stoppakselen utover. Hold spissene i samme høyde.|Установите вторую белую вилку и ось с упором наружу. Выровняйте носки вилок.|Montiere die zweite weiße Gabel und die Achse mit Anschlag nach außen. Beide Spitzen liegen gleich hoch.", start=6)
    fork(b, -1)
    b.step("22-24", "Join both motors at the bridge and red sleeves. Turn over. Lock the long frame across the motor tails with two red bush pins per side.|Koble motorene ved broen og de røde hylsene. Snu. Fest den lange rammen på tvers bak med to røde pinner med bøssing på hver side.|Соедините моторы рамой и муфтами. Переверните. Закрепите длинную раму поперёк задней части двумя красными штифтами с втулкой с каждой стороны.|Verbinde die Motoren an der Brücke und den Hülsen. Drehe alles um. Sichere den langen Rahmen quer unter den Motorenden mit je zwei roten Buchsenstiften.", eye=(-.9,1,-.65))
    b.part(64178, GREY, (0, 0, -8), Z, Y)
    for s in PAIR:
        for z in (-9, -7):
            b.pin((4*s, 0, z), -s*X, 32054)
    b.chapter("Ball caster and EV3|Kulehjul og EV3|Шаровая опора и EV3|Kugelrolle und EV3")
    b.step("25-29", "Make a separate caster. Slide the axle and long pin through a red elbow, socket and matching elbow. Clip a grey corner unit on each side.|Bygg kulehjulet separat. Før akselen og den lange pinnen gjennom rød vinkel, skål og motsatt vinkel. Fest en grå hjørnedel på hver side.|Отдельно соберите опору. Проденьте ось и длинный штифт через красный уголок, гнездо и второй уголок. Закрепите по серому угловому соединителю с каждой стороны.|Baue die Rolle separat. Führe Achse und langen Stift durch den roten Winkel, die Fassung und den zweiten Winkel. Befestige seitlich je einen grauen Eckverbinder.", start=10, eye=(1,.7,-1))
    b.part(32140, RED, (-1, 0, -14), U, X)
    b.axle(3, (0, 0, -14))
    b.pin((0, 0, -12), X, 6558)
    b.part(55615, GREY, (-2, 0, -11), U, Z)
    b.part(92911, DARK, (0, 2, -13), Z, -X)
    b.part(32140, RED, (1, 0, -14), U, X)
    b.part(55615, GREY, (2, 0, -11), Y, Z)
    b.step("30-32", "Make two black crossbars with two blue axle pins and one black pin each. Fit both, press in the steel ball and attach the caster behind the long frame.|Bygg to svarte tverrstykker med to blå akselpinner og én svart pinne hver. Fest begge, trykk inn stålkulen og monter kulehjulet bak rammen.|Соберите две чёрные перекладины с двумя синими полуосями и одним чёрным штифтом каждая. Закрепите их, вставьте стальной шар и поставьте опору за рамой.|Baue zwei schwarze Querverbinder mit je zwei blauen Achsstiften und einem schwarzen Stift. Setze sie auf, drücke die Stahlkugel ein und befestige die Rolle hinter dem Rahmen.", eye=(.72,.6,-1))
    for s in PAIR:
        b.part(32184, BLACK, (3*s, -1, -11), Y, X)
        b.pin((3*s, -1, -10.5), Z)
        for x in (2, 4):
            b.pin((x*s, -.5, -11), U, 43093)
    b.part(99948, 80, (0, 2, -13))
    b.step("33-35", "Press four pins into the rear motor ears. Add the grey five-hole beam between the red corners. Point two new pins up.|Sett fire pinner bak på motorene. Fest den grå femhullsbjelken mellom de røde hjørnene. Sett to nye pinner oppover.|Вставьте четыре штифта сзади моторов. Поставьте серую балку на пять отверстий между красными уголками. Два новых штифта направьте вверх.|Stecke vier Stifte hinten in die Motorlaschen. Setze den grauen Fünferbalken zwischen die roten Ecken. Stecke zwei neue Stifte nach oben.", eye=REAR)
    b.beam(5, (0, -5, -11), X, Z, GREY)
    for s in PAIR:
        for x in (2, 3):
            b.pin((x*s, -5, -10.5), Z)
        b.part(44809, RED, (3*s, -6, -11), Z, -X)
        b.pin((3*s, -6.5, -10), U)
    b.step("36-37", "Fit the battery pack as shown by LEGO. Lower the EV3 onto the four upright pins with outputs A–D towards the forks.|Sett inn batteripakken som vist av LEGO. Senk EV3 ned på fire pinner med utgangene A–D mot gaflene.|Установите аккумулятор по схеме LEGO. Опустите EV3 на четыре штифта выходами A–D к вилкам.|Setze den Akku wie bei LEGO gezeigt ein. Senke den EV3 mit den Ausgängen A–D zu den Gabeln auf die vier Stifte.", eye=FRONT)
    b.part('95646c01', WHITE, (0, -11, -4))
    b.chapter("Wheels and wiring|Hjul og kabler|Колёса и кабели|Räder und Kabel")
    for s, pages, caption in [
        (1, "38-40", "Pin the tall white brace between the rail and EV3. Press the rim into the tyre. Slide it onto the shaft and secure it with the white tooth. Seat the tooth against the centre boss with the tip pointing forward.|Fest den høye hvite støtten mellom skinnen og EV3. Trykk felgen i dekket. Skyv hjulet på akselen og lås med den hvite tannen. Skyv tannen inn mot navet med spissen fremover.|Закрепите белую стойку между балкой и EV3. Вставьте обод в шину. Наденьте колесо на ось и закрепите белым зубом. Прижмите зуб к ступице остриём вперёд.|Stecke die hohe weiße Strebe zwischen Balken und EV3. Drücke die Felge in den Reifen. Schiebe das Rad auf die Achse und sichere es mit dem weißen Zahn. Schiebe den Zahn bis an die Nabe, die Spitze zeigt nach vorn."),
        (-1, "41-46", "Mirror the brace, wheel and tooth. Run separate 35 cm leads from left motor to B and right motor to C, facing forward from the caster. Keep the loops clear of both wheels. The nose rises about 1.66° at rest. Check both tyres and the ball touch the floor and both wheels clear their braces.|Speilvend støtten, hjulet og tannen. Sett fra kulehjulet mot fronten går en 35 cm kabel fra venstre motor til B og en fra høyre til C. Hold kablene unna hjulene. Fronten peker omtrent 1,66° opp i hvile. Kontroller at begge dekk og kulen når gulvet, og at hjulene går fri av støttene.|Повторите стойку, колесо и зуб с другой стороны. Если смотреть от шаровой опоры вперёд, соедините левый мотор с B и правый с C кабелями 35 см. Отведите петли от колёс. В покое передняя часть приподнята примерно на 1,66°. Оба колеса и шар должны касаться пола. Колёса не должны задевать стойки.|Spiegle Strebe, Rad und Zahn. Von der Kugelrolle nach vorn gesehen kommt der linke Motor an B und der rechte an C. Halte beide 35-cm-Kabel von den Rädern fern. Vorn ist das Fahrgestell in Ruhe um etwa 1,66° angehoben. Beide Reifen und die Kugel müssen den Boden berühren. Prüfe, ob die Räder frei laufen.")]:
        b.step(pages, caption, eye=(s, -.44, .55))
        b.part(32009, WHITE, (5*s, -3, 0), -Z, -X)
        b.pin((4.5*s, -11, 0), s*X, 43093)
        b.pin((4.5*s, -9, 0))
        b.wheel(56908, GREY, (7.5*s, 0, 0), -s*X)
        b.wheel(41897, BLACK, (7.5*s, 0, 0), -s*X)
        b.part(41669, WHITE, (9*s, 0, 0), s*Y, s*X)
    b.finish()
    return b


if __name__ == "__main__":
    base()
    from modules import options
    render = "--render" in sys.argv
    if render:
        sys.argv.remove("--render")
    options(render)

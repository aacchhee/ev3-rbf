"""Common LDraw construction operations for the 45544 classroom variants."""
from math import asin, atan2, cos, hypot, sin

from assembly import basis
from fieldguide import build

SIDES = (-1, 1)


def out(side):
    """Local +X points away from the centre line."""
    return "xyz" if side > 0 else "XyZ"


def rim(side):
    """Open circular recess faces outwards, along local +Z."""
    return "Zyx" if side > 0 else "zyX"


class Rover:
    def __init__(self, script, title, material):
        self.script = script
        self.title = title
        self.source = "https://www.fllcasts.com/materials/" + material
        self.steps = []
        self.pending = []

    def put(self, number, colour, x, y, z, axes="xyz"):
        matrix = basis(axes) if isinstance(axes, str) else axes
        self.pending.append((str(number), colour, x, y, z, matrix))

    def step(self, eye, captions, *, detail=None, context=(), side=0):
        """Detail views keep selected previous stages and the new parts on one side."""
        text = captions.split("|")
        stage = dict(parts=self.pending, eye=eye, text=text,
                     source=f"[FLLCasts]({self.source}) · [45544 variant](SOURCES.md)")
        if detail:
            focus = []
            offset = 0
            for n, old in enumerate(self.steps + [stage], 1):
                if n in context or old is stage:
                    focus.extend(offset + i for i, row in enumerate(old["parts"])
                                 if side * row[2] >= 0)
                offset += len(old["parts"])
            stage.update(detail_eye=detail, focus=focus)
        self.steps.append(stage)
        self.pending = []

    def wheels(self, y, z):
        """Retained 56 mm drive wheels. The red hub occupies |x| = 110..170."""
        view = (.9, -.4, 1 if not z else -1)
        for s in SIDES:
            self.put(44294, 71, 180*s, y, z)
            self.put(3713, 71, 180*s, y, z, rim(s))
        self.step(view,
                  "Slide a grey 7L axle through each motor until flush inside. Slide on a full grey bush from outside, leaving 3L exposed.|"
                  "Skyv en grå aksel på 7L gjennom hver motor til den flukter på innsiden. Skyv en hel grå bøssing inn fra utsiden. La 3L stikke ut.|"
                  "Вставьте в каждый мотор серую ось 7L заподлицо с внутренней стороной. Снаружи наденьте полную серую втулку. Оставьте снаружи 3L.|"
                  "Schiebe je eine graue 7L-Achse innen bündig durch den Motor. Schiebe von außen eine ganze graue Buchse auf. 3L bleiben frei.",
                  detail=(-.6, -.4, view[2]), side=-1)
        axle_step = len(self.steps)
        for s in SIDES:
            self.put(56908, 71, 210*s, y, z, rim(s))
            self.put(41897, 0, 210*s, y, z, rim(s))
        self.step((-.7, -.4, view[2]),
                  "Seat the two 56 mm tyres on their rims. Turn the cross-shaped sockets inwards. Push the wheels onto the axles until the sleeves meet the bushes.|"
                  "Sett de to dekkene på 56 mm på felgene. Vend de korsformede åpningene innover. Skyv hjulene på akslene til navene møter bøssingene.|"
                  "Наденьте шины 56 мм на обода. Поверните крестообразные отверстия внутрь. Надвиньте колёса на оси до втулок.|"
                  "Ziehe die beiden 56-mm-Reifen auf die Felgen. Die kreuzförmigen Öffnungen zeigen nach innen. Schiebe die Räder bis an die Buchsen.",
                  detail=(1, .35, -.35*view[2]), context=(axle_step,), side=1)
        for s in SIDES:
            self.put(3713, 71, 240*s, y, z, rim(s))
        self.step(view,
                  "Fit one full grey bush outside each hub. Leave a hair of end play. Turn each wheel and check the tyre clears the motor all the way round.|"
                  "Fest en hel grå bøssing utenfor hvert nav. La det være litt slark langs akselen. Drei hjulene og se at dekkene går klar av motorene hele veien.|"
                  "Наденьте снаружи на каждую ось полную серую втулку. Оставьте небольшой осевой люфт. Прокрутите колёса и проверьте зазор между шинами и моторами.|"
                  "Setze außen auf jede Nabe eine ganze graue Buchse. Lass etwas Axialspiel. Drehe jedes Rad und prüfe, ob der Reifen rundum frei läuft.",
                  detail=(-1, -.12, .24), context=(axle_step, axle_step+1), side=-1)

    def ball_support(self, end):
        """Tie both motor tabs to the underside of the controller at the cable end."""
        first = len(self.steps) + 1
        self.put(32278, 15, 0, 120, 100*end, "yzx")
        for s in SIDES:
            for x in (120, 140):
                self.put(2780, 0, x*s, 120, 90*end, "zxy")
        self.step((.49, .65, end),
                  "Turn over. Lay a white 15L beam across the motor ends below the cable sockets. Pin its outer two holes at each end to the motors.|"
                  "Snu modellen. Legg en hvit bjelke på 15L på tvers av motorendene under kabelkontaktene. Fest de to ytterste hullene på hver side til motorene.|"
                  "Переверните модель. Положите белую балку 15L поперёк торцов моторов под разъёмами. Два крайних отверстия с каждой стороны закрепите на моторах.|"
                  "Drehe das Modell um. Lege einen weißen 15L-Balken quer über die Motorenden unterhalb der Kabelbuchsen. Verbinde die beiden äußeren Löcher an jedem Ende mit den Motoren.",
                  detail=(-.55, .8, end), context=(first-1,))
        self.put(32524, 71, 0, 100, 120*end, "Zyx")
        self.put(48989, 71, 0, 120, 120*end, "yxZ")
        for s in SIDES:
            self.put(2780, 0, 20*s, 110, 120*end, "yxZ")
        self.step((-.68, 1, .62*end),
                  "First build the small unit separately. Pin the four-peg block to holes 3 and 5 of a grey 7L beam. Slide it onto holes 7 and 9 of the white beam with the 7L against the EV3.|"
                  "Bygg først en egen liten del. Fest blokken med fire tapper i hull 3 og 5 på en grå bjelke på 7L. Skyv tappene inn i hull 7 og 9 på den hvite bjelken med 7L mot EV3-en.|"
                  "Сначала соберите узел отдельно. Прикрепите блок с четырьмя штырями к отверстиям 3 и 5 серой балки 7L. Вставьте штыри в отверстия 7 и 9 белой балки, прижав балку 7L к EV3.|"
                  "Baue zuerst die kleine Einheit separat. Befestige den Vierstiftblock in Loch 3 und 5 eines grauen 7L-Balkens. Schiebe die Zapfen in Loch 7 und 9 des weißen Balkens. Der 7L-Balken liegt am EV3 an.",
                  detail=(.6, .74, -.7*end))
        for s in SIDES:
            self.put(2780, 0, 60*s, 90, 120*end, "yxZ")
        self.step((.42, 1, .7*end),
                  "Pin holes 1 and 7 of the grey beam to the outermost underside holes of the EV3. Check that neither motor can pivot.|"
                  "Fest hull 1 og 7 på den grå bjelken til de ytterste hullene under EV3-en. Sjekk at ingen av motorene kan vippe.|"
                  "Закрепите отверстия 1 и 7 серой балки на крайних отверстиях блока EV3 снизу. Проверьте, что моторы не качаются.|"
                  "Verbinde Loch 1 und 7 des grauen Balkens mit den äußersten Löchern unter dem EV3. Prüfe, ob beide Motoren fest sitzen.",
                  detail=(-.45, 1, .38*end), context=(1, first, first+1))
        self.put(92911, 72, 0, 160, 140*end, "XZY" if end > 0 else "xzY")
        self.step((-.54, .85, end),
                  "Push the outer holes of the dark socket onto the two remaining pegs. Its circular opening must face the floor.|"
                  "Trykk de ytterste hullene i den mørke holderen på de to ledige tappene. Den runde åpningen skal vende mot gulvet.|"
                  "Наденьте крайние отверстия тёмного держателя на два оставшихся штыря. Круглое отверстие должно смотреть в пол.|"
                  "Drücke die äußeren Löcher der dunklen Fassung auf die freien Zapfen. Die runde Öffnung zeigt zum Boden.",
                  detail=(.7, .55, end), context=(first+1,))
        self.put(99948, 494, 0, 160, 140*end)
        self.step((.45, .95, end),
                  "Press in the steel ball until it stays behind the lip. Check that it rolls freely in every direction.|"
                  "Trykk stålkulen inn til kanten holder den på plass. Kontroller at den ruller fritt i alle retninger.|"
                  "Вдавите стальной шар за кромку держателя. Убедитесь, что он свободно вращается во все стороны.|"
                  "Drücke die Stahlkugel über den Rand, bis sie hält. Prüfe, ob sie sich in alle Richtungen frei drehen lässt.",
                  detail=(-.6, .74, end), context=(first+3,))

    def finish(self, cover, *, drive_z=0, radius=70):
        if self.pending:
            raise ValueError("Unassigned parts")
        if drive_z:
            # Tilt the whole frame until both rolling radii meet the same tangent plane.
            span = abs(drive_z) + 140
            pitch = asin((radius - 22.5) / hypot(span, 20)) - atan2(20, span)
            angle = pitch if drive_z > 0 else -pitch
            c, s = cos(angle), sin(angle)
            for step in self.steps:
                pitched = []
                for pid, colour, x, y, z, m in step["parts"]:
                    matrix = (*m[:3], *(c*a-s*b for a,b in zip(m[3:6],m[6:])),
                              *(s*a+c*b for a,b in zip(m[3:6],m[6:])))
                    pitched.append((pid, colour, x, c*y-s*z, s*y+c*z, matrix))
                step["parts"] = pitched
        front = -1 if drive_z < 0 else 1
        build(self.script, self.title, "FLLCasts", self.source, self.steps, cover=cover,
              front=(.15, -.2, front), back=(-.25, -.2, -front), underside=(.25, 1, -.35*front))

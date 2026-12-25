"""EV3D4 and the separate controller shown on the last 24 pages."""
import sys
from pathlib import Path
from math import cos, sin, radians
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from assembly import basis, part

STEPS = []
EYE = [.64, -.43, -1]
WHITE, BLACK, RED, BLUE, GREY, DARK, TAN, GOLD, YELLOW = 15,0,4,1,71,72,19,28,14


def stage(first, last, caption, eye=EYE):
    global rows
    rows = []
    STEPS.append((first, last, caption.split('|'), rows, eye))


def matrix(code, angle=0, axis='x'):
    # First two local axes in world space, third chosen by the right-hand rule.
    if len(code) == 2:
        u,v = code
        w = next(a for a in 'xyz' if a not in code.lower())
        code += w if ((u+v+w).lower() in ('xyz','yzx','zxy')) == (u.isupper()==v.isupper()) else w.upper()
    m = list(basis(code))
    i = ('xyz'.index(axis)+1)%3
    j = (i+1)%3
    c,s = cos(radians(angle)), sin(radians(angle))
    for a,b in zip(range(i*3,i*3+3),range(j*3,j*3+3)):
        m[a],m[b] = c*m[a]-s*m[b], s*m[a]+c*m[b]
    return m


def p(pid, col, x, y, z, code='xy', angle=0, axis='x'):
    m = matrix(code,angle,axis) if isinstance(code,str) else code
    if lean:
        a = radians(lean)
        c,s = cos(a),sin(a)
        y,z = cy+(y-cy)*c-(z-cz)*s, cz+(y-cy)*s+(z-cz)*c
        m = [*m[:3], *(c*i-s*j for i,j in zip(m[3:6],m[6:])),
             *(s*i+c*j for i,j in zip(m[3:6],m[6:]))]
    if lean < 0:
        # Translate the pitched spine and head together relative to the three feet.
        y,z = y+32,z+18
    if 7 <= len(STEPS) <= 16 and abs(x) >= 90:
        x -= 10 if x > 0 else -10
    part(rows,pid,col,x,y,z,m)


def pin(x,y,z,code='xy',pid=2780):
    p(pid, {2780:0,6558:1,43093:1,32054:4,3673:71,6628:0,87082:71,32556:19}[pid], x,y,z,code)


def beam(n,x,y,z,code='xy',col=0,angle=0,axis='x'):
    p({2:60483,3:32523,5:32316,7:32524,9:40490,11:32525,13:41239,15:32278}[n],
      col,x,y,z,code,angle,axis)



SHA256 = 'c21862e51b9eb8dbe4928cfd69cbf3030f2f5132354c906e3c52c11c18db7dca'
sides = (-1,1)
back = [-.75,-.42,1]
under = [.6,1,-.7]
# All motor and head dimensions are set before pitching the torso.
lean,cy,cz = -22,-320,0
FOCUS = {4:4, 5:4}

stage(2,4,"Lay a 5×7 frame flat. Fit the six black pins, then the four grey eye pins. Attach the two red 11L rails in parallel and leave their end pins projecting.|Legg en 5×7-ramme flatt. Sett i seks svarte pinner og fire grå øyepinner. Fest to røde 11L-bjelker parallelt med pinnene ut i endene.|Положите раму 5×7 плашмя. Вставьте шесть чёрных штифтов и четыре серых с ушком. Закрепите параллельно две красные балки 11L, оставив концы штифтов снаружи.|Lege einen 5×7-Rahmen flach. Setze sechs schwarze Stifte und vier graue Ösenstifte ein. Stecke zwei rote 11L-Träger parallel auf und lass die Endstifte herausragen.",back)
p(64179,71,0,-270,-40,'xz')
for s in sides:
    for y in (-310,-250):
        pin(40*s,y,-50,'zx')
    pin(50*s,-230,-40)
    for z in (-40,0):
        pin(40*s,-310,z,'Yx',87082)
    beam(11,40*s,-210,-20,'xz',4)
    pin(40*s,-130,-10,'zx')
    pin(40*s,-150,-20,'Zx',32054)

stage(5,8,"Turn the medium motor output up. Lock its tab to the frame with two long pins. Fit the two grey four-pin blocks, two 3×5 brackets and the black, tan and blue pins.|Vend motorutgangen opp. Fest tappen i rammen med to lange pinner. Monter to grå blokker med fire pinner, to 3×5-vinkler og svarte, lysebrune og blå pinner.|Направьте выход среднего мотора вверх. Закрепите выступ на раме двумя длинными штифтами. Установите два серых блока с четырьмя штифтами, два уголка 3×5 и чёрные, бежевые и синие штифты.|Richte den Abtrieb nach oben. Sichere die Lasche am Rahmen mit zwei langen Stiften. Setze zwei graue Vierstiftblöcke, zwei 3×5-Winkel und die schwarzen, beigen und blauen Stifte ein.",back)
p(99455,15,0,-320,0,'xZ')
for s in sides:
    pin(40*s,-290,-40,'xy',6558)
    p(48989,71,40*s,-310,0,'zy',90,'x')
    pin(50*s,-310,0)
    p(32526,0,60*s,-230,-20,'zX')
    for z in (-20,20):
        pin(60*s,-320,z,'yx')
    pin(20*s,-330,0,'yx',32556)
    pin(20*s,-330,40,'yx',6558)

stage(9,12,"Add both 5L bars. Join the tapered panels with a 9L rail and two 3×5 brackets. Attach the bent supports and plug in the 25 cm lead before raising the spine.|Fest begge 5L-bjelkene. Koble ryggpanelene med en 9L-bjelke og to 3×5-vinkler. Monter de bøyde støttene og sett i 25 cm-kabelen før ryggen reises.|Установите обе балки 5L. Соедините задние панели балкой 9L и двумя уголками 3×5. Поставьте гнутые опоры и подключите кабель 25 см, затем поднимите каркас.|Setze beide 5L-Träger auf. Verbinde die Rückenverkleidungen mit einem 9L-Träger und zwei 3×5-Winkeln. Ergänze die gebogenen Stützen und stecke vor dem Aufrichten das 25-cm-Kabel ein.",back)
for s in sides:
    beam(5,60*s,-330,0)
beam(9,0,-220,60,'xz')
beam(3,0,-320,60,'Zy')
for s in sides:
    p(64681 if s>0 else 64393,15,50*s,-310,80,'zx' if s>0 else 'ZX')
    pin(0,-210+20*s,60,'xy',6558)
    p(32526,0,s*20,-350,-60,'xy' if s>0 else 'XY')
    for z in (-20,0,20):
        pin(40*s,-340,z,'yx')
    p(32348,0,20*s,-370,40,'xy' if s>0 else 'Xy',180 if s>0 else 0,'y')

lean = 0
stage(13,17,"Begin the centre foot with a bent beam and three blue pins. Add two pairs of curved blades and red links. Fit the matching white panels with their points ahead and insert the two tan 3L axles.|Begynn midtfoten med en bøyd bjelke og tre blå pinner. Fest to par buede blader og røde ledd. Sett på hvite paneler med spissene frem og før inn to lysebrune 3L-aksler.|Начните переднюю опору с гнутой балки и трёх синих штифтов. Добавьте две пары изогнутых лезвий и красные звенья. Поставьте белые панели остриём вперёд и две бежевые оси 3L.|Beginne den Mittelfuß mit einem gebogenen Träger und drei blauen Stiften. Ergänze zwei Paar gebogene Klingen und rote Glieder. Setze die weißen Verkleidungen mit der Spitze nach vorn und zwei beige 3L-Achsen ein.")
p(32271,0,0,-20,-300,'Yx')
for z in (-280,-240,-200):
    pin(0,-20,z,'xy',6558)
p(4519,71,0,-20,-300)
p(4519,71,0,-32,-156)
for s in sides:
    p(98347,15,15*s,-20,-240)
    p(3713,4,20*s,-20,-300,'zy')
    p(42003,4,20*s,-32,-156,'xy')
    p(98347,15,15*s,-20,-200)
    p(64391 if s>0 else 64683,15,40*s,10,-184,'Xy',6)
    p(6587,28,20*s,0,-180,'zx')

stage(18,24,"Make a U-shaped carrier from the red blocks, short beam and one grey eye pin. Pin it between the cheeks. Fit the small grey wheel inside its fork, rolling edge below the foot.|Bygg en U-holder av røde blokker, kort bjelke og én grå øyepinne. Fest den mellom sidene. Sett det lille grå hjulet i gaffelen slik at det stikker ned under foten.|Соберите П-образную опору из красных блоков, короткой балки и одного серого штифта с ушком. Закрепите между боковинами. Вставьте серое колесо в вилку так, чтобы оно выступало снизу.|Baue aus roten Blöcken, kurzem Träger und einem grauen Ösenstift einen U-Halter. Stecke ihn zwischen die Wangen. Setze das kleine graue Rad in die Gabel, sodass es unten übersteht.",under)
p(32184,4,0,0,-280,'zx')
for s in sides:
    p(4519,71,20*s,0,-280,'zx')
    p(32034,4,20*s,0,-240,'xy')
    p(6536,4,20*s,0,-300,'zy')
    pin(20*s,0,-210,'Zx',43093)
pin(0,0,-240,'xy',87082)
pin(0,20,-300,'xy',6558)
beam(2,0,0,-300,'zx')
p(32184,4,0,0,-200,'zx')
pin(0,0,-200,'yx',3673)
p(92907,71,0,4,-236,'zx')
p(42610,71,0,24,-246,'zy')
p(32062,4,0,24,-246)

stage(25,31,"Centre the 6L ankle axle with two half bushes. Fit the bush connectors, grey double pins with axle holes and black elbows. Offer the elbows to the lower red rails and press both sides home together.|Sentrer 6L-ankelakselen med to halvbøssinger. Fest bøssingkoblingene, grå dobbeltpinner med akselhull og svarte vinkler. Press begge vinklene inn i de røde skinnene samtidig.|Отцентрируйте ось 6L двумя полувтулками. Добавьте соединители с втулками, серые двойные штифты с отверстием под ось и чёрные уголки. Прижмите обе стороны к красным балкам одновременно.|Zentriere die 6L-Fußachse mit zwei Halbbuchsen. Ergänze Buchsenverbinder, graue Doppelstifte mit Achsloch und schwarze Winkel. Drücke beide Winkel gleichzeitig an die unteren roten Träger.")
p(3706,0,0,-52,-156)
for s in sides:
    p(42003,4,s*20,-72,-156,'yx')
    p('32123b',14,35*s,-52,-156,'zy')
    pin(40*s,-92,-156,'zx',43093)
    p(32039,71,50*s,-52,-156,'Yx')
    p(32062,4,s*40,-92,-166,'zx')
    p(32138,71,40*s,-102,-136,'xy')
    p(32140,0,40*s,-132,-116,'zx',-22)

def leg(s, first):
    global lean,cy,cz
    lean,cy,cz = 22,0,50
    eye = [s,-.47,-.8]
    x=s*150
    start = len(STEPS)+1
    side = ("First motor|Første motor|Первый мотор|Erster Motor" if s>0 else
            "Opposite motor|Motsatt motor|Второй мотор|Zweiter Motor")
    stage(first,first+2,'|'.join(a+" · "+b for a,b in zip(side.split('|'),(
        "Turn the hub down. Pin two 3L beams to the gearbox. At the socket, fit a four-pin block and a third 3L beam. Use a short blue axle pin for the red elbow.|Vend navet ned. Fest to 3L-bjelker til girhuset. Monter en blokk med fire pinner og en tredje 3L-bjelke ved kontakten. Fest den røde vinkelen med en kort blå akselpinne.|Опустите ступицу. Прикрепите две балки 3L к редуктору. У разъёма поставьте блок с четырьмя штифтами и третью балку 3L. Закрепите красный уголок коротким синим штифтом с полуосью.|Richte die Nabe nach unten. Stecke zwei 3L-Träger ans Getriebe. Setze Vierstiftblock und dritten 3L-Träger an die Buchse. Befestige den roten Winkel mit einem kurzen blauen Achsstift.").split('|'))),eye)
    p(95658,15,x,0,50,'xZ')
    for y in (-80,-40):
        pin(x,y,110,'xy',6558)
    for t in sides:
        beam(3,x+20*t,-60,110,'zx')
    pin(x+30*s,-60,110,'xy')
    pin(x-30*s,-60,110,'Xy' if s>0 else 'xy',43093)
    p(48989,71,x,-200,70,'zy')
    pin(x,-230,70,'Yx',43093)
    beam(3,x,-220,70,'Zy')
    p(32013,4,x,-260,70,'xz')

    stage(first+3,first+7,"Build the drive wheel on a stopped axle. Seat the yellow half bush, red block and pulley, then stretch the thin black tyre around the rim. Fit the white side cover and red split block.|Bygg drivhjulet på en stoppaksel. Tre på gul halvbøssing, rød kobling og remskive og legg den tynne svarte ringen rundt kanten. Fest det hvite dekselet og den røde delte blokken.|Соберите колесо на оси с упором. Наденьте жёлтую полувтулку, красный блок и шкив. Натяните тонкую шину на обод. Добавьте белый кожух и красную разрезную опору.|Setze Halbbuchse, roten Verbinder und Riemenscheibe auf die Anschlagachse. Ziehe den dünnen schwarzen Reifen um die Scheibe. Ergänze die weiße Abdeckung und den roten geteilten Verbinder.",eye)
    lean = 0
    p(87083,72,180*s,0,50,'Xy' if s>0 else 'xy')
    p('32123b',14,195*s,0,50,'zy')
    p(32184,4,210*s,0,70,'xz')
    for z in (30,70):
        pin(210*s,-10,z+40,'yx',43093)
    p('4185a',71,185*s,0,50,'zy')
    p(2815,0,185*s,0,50,'zy')
    p(64391 if s>0 else 64683,15,230*s,10,110,'Xy')
    for y in (-30,-10,10):
        pin(210*s,y,100,'zx')
    p(41678,4,210*s,-10,110,'xy')

    stage(first+8,first+13,"Add the rear skid with its tan axle, bush, grey rim and black knob wheel. Slide the tyre axle into the motor. Attach the bent retaining beam and three short spacers at the toe.|Lag bakstøtten av lysebrun aksel, bøssing, grå felg og svart knasthjul. Skyv hjulakselen inn i motoren. Fest den bøyde bjelken og tre korte avstandsstykker foran.|Добавьте заднюю опору из бежевой оси, втулки, серого обода и чёрного кулачкового колеса. Вставьте ось колеса в мотор. Поставьте гнутую балку и три проставки у носка.|Baue die hintere Stütze aus beiger Achse, Buchse, grauer Felge und schwarzem Knopfrad. Schiebe die Radachse in den Motor. Sichere den gebogenen Träger und drei kurze Abstandhalter an der Spitze.",eye)
    p(99008,19,x,0,130,'yx')
    p(32140,0,210*s,-10,130,'Yx',180,'y')
    p(32073,71,x,-40,130)
    p(32013,4,210*s,-40,130,'Zy' if s>0 else 'zy')
    beam(2,110*s,-40,130)
    p(3713,4,170*s,-40,130,'zy')
    p(42610,71,x,10,130,'xz')
    p(32072,0,x,30,130,'xz')
    p(32271,0,110*s,-40,150,'yx')
    pin(120*s,-40,30,'xy',6558)
    p(32073,71,x,-8,6)
    for i in (130,150,170):
        beam(2,i*s,-16,12,'yx',0,53.130102354)
    p(41669,15,190*s,-8,6,'xy',-32)
    p(41669,4,110*s,-40,150,'Xy')
    lean = 22

    stage(first+14,first+20,"Plug in the 25 cm lead. Join the bent beams with pins and two grey 3L axles. Add the red link, ball end and first 5L beam. Leave its long pin projecting.|Sett i 25 cm-kabelen. Fest de bøyde bjelkene sammen med pinner og to grå 3L-aksler. Sett på det røde leddet, kulen og første 5L-bjelke. La den lange pinnen stikke ut.|Подключите кабель 25 см. Соедините гнутые балки штифтами и двумя серыми осями 3L. Добавьте красное звено, шар и первую балку 5L. Оставьте длинный штифт выступающим.|Stecke das 25-cm-Kabel ein. Verbinde die gebogenen Träger mit Stiften und zwei grauen 3L-Achsen. Ergänze das rote Glied, den Kugelkopf und den ersten 5L-Träger. Lass den langen Stift herausragen.",eye)
    p(32009,0,170*s,-220,30,'zX')
    p(32348,0,190*s,-160,30,'zx')
    for y in (-100,-140):
        pin(180*s,y,30,'xy')
    pin(160*s,-260,70,'xy')
    pin(180*s,-160,50,'xy')
    for y in (-140,-180):
        pin(x,y,50,'xy',6558)
    pin(x,-180,70,'xy',6558)
    p(4519,71,170*s,-220,110)
    p(4519,71,170*s,-220,30)
    p(6536,4,210*s,-60,30,'xy')
    p(3713,4,210*s,-40,30,'zy')
    p(42003,4,210*s,-120,30)
    pin(200*s,-120,30)
    p(2736,71,220*s,-140,30,'Xy' if s>0 else 'xy')

    lean,cy,cz = -22,-320,0
    beam(5,80*s,-250,0,'yx')
    pin(70*s,-250,-40)
    pin(80*s,-250,0,'xy',6558)

    stage(first+21,first+(24 if s>0 else 23),"Fit the second 5L beam. Build the inner V around a 3L spacer with two short blue axle pins. Add the long pin above. Mount with the wheel outside and the wire inside the V.|Fest den andre 5L-bjelken. Bygg den indre V-en rundt en 3L-bjelke med to korte blå akselpinner. Sett den lange pinnen øverst. Monter med hjulet ut og kabelen inne i V-en.|Установите вторую балку 5L. Соберите V-образную опору с проставкой 3L и двумя короткими синими штифтами с полуосью. Сверху поставьте длинный штифт. Колесо снаружи, провод внутри опоры.|Setze den zweiten 5L-Träger ein. Baue das innere V mit einem 3L-Träger als Abstandhalter und zwei kurzen blauen Achsstiften. Ergänze oben den langen Stift. Montiere das Rad außen und führe das Kabel im V.",[s,-.35,1])
    beam(5,60*s,-250,0,'yx')
    lean,cy,cz = 22,0,50
    # Pages 54 and 79. Two axle pins face opposite ways through a 3L spacer.
    p(32009,0,110*s,-240,110,'Zx')
    beam(3,90*s,-100,110,'Zx')
    p(32271,0,60*s,-100,110,'zX')
    pin(100*s,-80,110,'xy' if s>0 else 'Xy',43093)
    pin(70*s,-100,110,'Xy' if s>0 else 'xy',43093)
    pin(90*s,-200,110,'xy',6558)
    for n in range(start,start+4):
        FOCUS[n]=start


leg(1,32)
leg(-1,57)
lean,cy,cz = -22,-320,0
stage(81,82,"Bridge the lower sides with a 13L beam. Seat the EV3 display forward. Connect the neck motor to A and the two large motors to B and C following the overhead socket diagram.|Sett en 13L-bjelke mellom nedre sider. Fest EV3 med skjermen frem. Koble nakkemotoren til A og de to store motorene til B og C etter bildet ovenfra.|Соедините низ балкой 13L. Поставьте EV3 экраном вперёд. Подключите мотор шеи к A, большие моторы к B и C по схеме сверху.|Verbinde die unteren Seiten mit dem 13L-Träger. Setze den EV3 mit Display nach vorn ein. Schließe den Halsmotor an A und die großen Motoren laut Draufsicht an B und C an.")
beam(13,0,-130,20,'yz')
for s in sides:
    pin(s*80,-130,20,'zx',32054)
p(95646,15,0,-170,-140,'xz')

head = len(STEPS)+1
stage(83,86,"Point the IR window forward. Insert two long blue pins and the grey axle. Fit the two long and three short red blocks with one more long pin. Add two blue axle pins underneath.|Vend IR-vinduet frem. Sett i to lange blå pinner og den grå akselen. Monter to lange og tre korte røde blokker med én lang pinne til. Sett to blå akselpinner under.|Направьте ИК-окно вперёд. Вставьте два длинных синих штифта и серую ось. Соедините два длинных и три коротких красных блока ещё одним длинным штифтом. Снизу вставьте два синих штифта с полуосью.|Richte das IR-Fenster nach vorn. Setze zwei lange blaue Stifte und die graue Achse ein. Verbinde zwei lange und drei kurze rote Blöcke mit einem weiteren langen Stift. Setze unten zwei blaue Achsstifte ein.")
p(95654,15,0,-430,-50)
p(4519,71,0,-430,-50)
for s in sides:
    pin(0,-430,-50+s*20,'xy',6558)
    p(42003,4,20*s,-430,-70,'zy')
    p(6536,4,20*s,-430,-10,'yZ')
    pin(20*s,-420,-10,'Yx',43093)
# The centre cross block and through pin are shared by both red supports.
p(6536,4,0,-410,-50,'YZ')
pin(0,-410,-70,'xy',6558)

stage(87,89,"Angle the touch and colour sensors out either side of the IR window. Attach the second 5×7 frame below them using the red blocks and blue pins.|Vinkle trykk- og fargesensoren utover på hver side av IR-vinduet. Fest den andre 5×7-rammen under dem med røde koblinger og blå pinner.|Разверните датчики касания и цвета по бокам ИК-окна наружу. Закрепите снизу вторую раму 5×7 красными блоками и синими штифтами.|Richte Tast- und Farbsensor seitlich neben dem IR-Fenster nach außen. Stecke den zweiten 5×7-Rahmen mit roten Verbindern und blauen Stiften darunter.")
for s in sides:
    p(95648 if s<0 else 95650,15,s*80,-430,0,'xy',-s*42,'y')
    p(32192,4,s*60,-430,-30,'yx')
    p(41678,4,80*s,-410,-20,'zy')
    p(3713,4,80*s,-430,-30,'zy')
    p(32054,4,80*s,-430,30,'yx')
    for z in (0,20):
        p(4519,71,80*s,-430,z,'xy',-s*42,'y')
    p(32062,4,80*s,-410,20,'yx')
p(64179,71,0,-390,0)
for s in sides:
    for z in (-40,40):
        pin(40*s,-400,z,'yx',43093)
    p(32184,4,60*s,-390,0,'xz')
    pin(60*s,-390,0,'xy',6558)
    pin(20*s,-390,60,'yx',32054)
beam(3,0,-390,80,'Zy')

stage(90,93,"Tie the rear with the red 11L beam. Put the large gear on the stopped axle and the small gear three holes away. Add the 5L bearing beam. Keep the grey block and long pin for docking.|Bind sammen baksiden med den røde 11L-bjelken. Monter det store hjulet på stoppakselen og det lille tre hull unna. Fest 5L-bjelken. Spar den grå blokken og den lange pinnen til monteringen.|Стяните заднюю часть красной балкой 11L. Поставьте большую шестерню на ось с упором, малую через три шага. Снизу закрепите балку 5L. Оставьте серый блок и длинный штифт для стыковки.|Verbinde die Rückseite mit dem roten 11L-Träger. Setze das große Rad auf die Anschlagachse und das kleine drei Lochabstände daneben. Ergänze den 5L-Träger. Lege den grauen Block und den langen Stift für die Montage bereit.",under)
for s in sides:
    p(60484,0,0,-390+10*s,-60,'Xy')
    pin(20*s,-390,-60,'yx')
p(6587,28,0,-390,-100,'yx')
beam(11,0,-410,60,'Zy',4)
for s in sides:
    p(42003,4,20*s,-430,60,'yZ')
    pin(100*s,-420,60,'yx',43093)
    pin(80*s,-420,60,'yx',32054)
    pin(40*s,-410,60,'yx',6558)
p(32184,4,0,-430,60,'yx')
pin(0,-410,40,'yx',6558)
p(32209,72,0,-410,60,'yx')
p(32209,72,0,-370,0,'yx')
p(32498,0,0,-370,0,'xz')
p(87083,72,0,-320,60,'yx')
p(32270,0,0,-370,60,'xz')
beam(5,0,-350,20)


stage(94,97,"Build the two bent cheeks with the red tips inside. Add T pieces and curved covers at the ears. Pin the short rear panels together with the grey block, then press the 7L bar across them.|Bygg to bøyde sider med røde spisser inn. Fest T-stykker og buede øredeksler. Koble de korte bakpanelene med grå blokk og trykk 7L-bjelken over dem.|Соберите две гнутые боковины красными концами внутрь. Добавьте Т-балки и изогнутые накладки. Соедините короткие задние панели серым блоком и поставьте балку 7L.|Baue die gebogenen Wangen mit den roten Spitzen nach innen. Ergänze T-Stücke und gebogene Ohrabdeckungen. Verbinde die kurzen Heckteile mit dem grauen Block und drücke den 7L-Träger darüber.",back)
for s in sides:
    p(32192,4,s*20,-410,-100,'yx')
    p(41669,4,s*40,-410,-80,'zy')
    for y in (-390,-370):
        p(32009,0,100*s,y,-100,'Xy' if s>0 else 'xY')
    p(4519,71,20*s,-390,-100,'yx')
    p(32062,4,40*s,-410,-100)
    for z in (-60,-40,20):
        pin(100*s,-380,z,'yx')
    p(60484,0,s*120,-390,20,'xy')
    p(48989,71,s*120,-410,60,'xy')
    p(61070 if s>0 else 61071,15,s*110,-415,48,'yX' if s>0 else 'YX')
    p(64683 if s>0 else 64391,15,s*60,-490,110,'zx' if s>0 else 'ZX')
    for x in (40,60):
        pin(s*x,-430,100,'zx')
    pin(s*60,-410,80,'zx',6558)
beam(7,0,-430,100,'yz')
p(48989,71,0,-450,110,'zy')
beam(3,0,-410,100,'yz')
p(32140,0,-60,-410,80,'yZ')

stage(98,101,"Plug in two 35 cm leads and the 50 cm lead before closing the top. Thread them through the rear opening. Lock the long white panels together with a 3L axle and red bush.|Sett i to kabler på 35 cm og én på 50 cm før toppen lukkes. Før dem ut bak. Lås de lange hvite panelene med en 3L-aksel og rød bøssing.|Перед закрытием верха подключите два кабеля 35 см и один 50 см. Выведите их назад. Скрепите длинные панели осью 3L с красной втулкой.|Schließe vor dem Schließen des Dachs zwei 35-cm-Kabel und ein 50-cm-Kabel an. Führe sie hinten heraus. Verbinde die langen weißen Teile mit 3L-Achse und roter Buchse.",[.65,-1,1])
for s in sides:
    p(64681 if s>0 else 64393,15,10*s,-490,80,'YX' if s>0 else 'yx')
    pin(20*s,-480,60,'yx',6628)
    pin(40*s,-470,40,'yx',43093)
    p(41669,15,40*s,-490,40,'yx')
p(32138,71,0,-470,60)
p(4519,71,0,-470,80)
p(3713,4,20,-470,80,'zy')
for n in range(head,len(STEPS)+1):
    FOCUS[n]=head
stage(102,104,"Fit the block and long pin as on page 93. Lower the head onto the neck axis, engaging the three locating pins. Connect touch to 1, colour to 3 and IR to 4. Allow a cable loop behind the joint and keep both drive wheels clear.|Fest blokken og den lange pinnen som på side 93. Senk hodet på nakkeakselen og treff de tre pinnene. Koble trykk til 1, farge til 3 og IR til 4. La kablene ha en løkke bak leddet, klar av begge drivhjul.|Установите блок и длинный штифт, как на с. 93. Опустите голову на ось шеи, совместив три штифта. Подключите касание к 1, цвет к 3 и ИК к 4. Оставьте петлю позади шарнира вдали от ведущих колёс.|Setze Block und langen Stift wie auf Seite 93 ein. Setze den Kopf mit den drei Stiften auf die Halsachse. Schließe Taster an 1, Farbe an 3 und IR an 4 an. Lass hinter dem Gelenk eine Schlaufe frei von beiden Antriebsrädern.")
# Show the page 93 locating pin and block in colour at the docking step.
pin(0,-340,20,'yx',6558)
p(48989,71,0,-335,60,'xz')

# The beacon and its spacecraft-shaped cradle are a separate loose assembly.
lean = 0
remote = len(STEPS)+1
u = -420
stage(105,106,"Start the separate handset with four black pins in the beacon. Build two rods using the 8L stopped axles, red blocks, grey sleeves and worms. Trap each worm between yellow half bushes.|Begynn den separate fjernkontrollen med fire svarte pinner i senderen. Bygg to stenger av 8L-stoppaksler, røde blokker, grå hylser og snekker. Sett gule halvbøssinger på hver side av snekkene.|Начните отдельный пульт с четырёх чёрных штифтов в маяке. Соберите две штанги из осей 8L с упором, красных блоков, серых трубок и червяков. Зажмите каждый червяк между жёлтыми полувтулками.|Stecke vier schwarze Stifte in die separate Fernbedienung. Baue zwei Stangen aus 8L-Anschlagachsen, roten Verbindern, grauen Hülsen und Schnecken. Sichere jede Schnecke zwischen gelben Halbbuchsen.")
p(72156,15,u,-80,0)
for s in sides:
    for z in (-50,-30):
        pin(u+s*50,-80,z)
    p(55013,72,u+s*60,-60,-100,'zx')
    p(32291,4,u+s*60,-60,-40,'Yz')
    p(75535,71,u+s*60,-60,-70,'zx')
    p(4716,71,u+s*60,-60,-120)
    for z in (-20,-95,-145):
        p('32123b',14,u+s*60,-60,z)

stage(107,108,"Join two grey pin blocks behind each long panel. Add the red tooth, 20T and 36T gears to the rear axle. Mirror the second side with the two panel points alongside the worms.|Koble to grå blokker bak hvert langpanel. Sett rød tann, 20T- og 36T-hjul på bakakselen. Speil andre siden med spissene langs snekkene.|Соедините два серых блока за каждой панелью. Добавьте красный зуб, колёса 20T и 36T на заднюю ось. Отразите вторую сторону остриём вдоль червяка.|Verbinde zwei graue Blöcke hinter jedem langen Seitenteil. Ergänze roten Zahn sowie 20er- und 36er-Rad auf der Hinterachse. Spiegle die andere Seite mit den Spitzen neben den Schnecken.",back)
for s in sides:
    x=u+s*80
    p(63869,71,x,-40,60,'zy')
    p(64393 if s>0 else 64681,15,u+s*96,-100,60,'yx' if s>0 else 'YX')
    for z in (20,40):
        p(48989,71,x,-60,z,'zy')
    p(41669,4,x,-20,40,'yx')
    p(55013,72,x,-20,100,'Zx')
    p(32269,0,x,-20,60)
    p(32498,0,x,-20,100)
    pin(x,-80,70,'zx')

stage(109,112,"Pin the 9L crossbeam between the large gears. Fit the two ball pins beside the central blue axle pin and push the knob wheel onto it. Add both black rims and grey gears.|Fest 9L-bjelken mellom de store tannhjulene. Sett kulepinnene ved siden av den blå akselpinnen i midten og trykk knasthjulet på den. Sett på felgene og de grå tannhjulene.|Закрепите балку 9L между большими шестернями. По бокам от синего штифта с полуосью поставьте два шаровых штифта. Наденьте кулачковое колесо на полуось. Добавьте обода и серые шестерни.|Befestige den 9L-Träger zwischen den großen Zahnrädern. Setze die Kugelstifte neben den blauen Achsstift in der Mitte und stecke das Knopfrad darauf. Setze beide Felgen und die grauen Zahnräder auf.",back)
beam(9,u,-60,80,'yz')
for s in sides:
    pin(u+s*80,-60,90,'zx')
    pin(u+s*20,-60,90,'Zx',6628)
    p(56145,0,u+s*80,-20,140)
    p('3648b',72,u+s*80,-20,175)
pin(u,-60,90,'zx',43093)
p(32072,0,u,-60,100,'xy')

stage(113,118,"Pin a 5L rail inside the bent underside beam. Fit the little grey roller between two red arms with the 3L and 5L axles. Build the central cross joint and attach the two red supports.|Fest en 5L-bjelke innenfor den bøyde bunnbjelken. Monter den lille grå rullen mellom røde armer med 3L- og 5L-aksler. Lag kryssleddet og fest begge røde støtter.|Поставьте балку 5L внутри изогнутой нижней балки. Закрепите серый ролик между красными рычагами осями 3L и 5L. Соберите крестовину и добавьте красные опоры.|Stecke einen 5L-Träger innen an den gebogenen Bodenträger. Setze die graue Rolle mit 3L- und 5L-Achse zwischen die roten Arme. Ergänze Kreuzgelenk und rote Stützen.",under)
p(32271,0,u+40,-20,60,'yx')
beam(5,u+20,-20,20,'yx')
pin(u+30,-20,60)
for s in sides:
    p(32184,4,u+s*20,0,-70,'xy',35)
    p(32073,71,u,-20,20*s)
p(32184,4,u,-20,0,'xz')
pin(u,-10,0,'yx')
p(32073,71,u,-16,-82)
p(4519,71,u,16,-58)
p(42610,71,u,16,-58,'zy')
p(32034,4,u,-20,-40,'zy')
pin(u,-20,-60,'xy',6558)
pin(u,-20,-80,'zx',87082)
pin(u-30,-20,-40,'xy',43093)
p(32034,4,u+40,-20,-40,'yz')
p(32184,4,u+60,-20,20,'xz')
pin(u+40,-10,-40,'yx')
pin(u+60,-30,20,'yx')
for z in (0,40):
    p(4519,71,u+40,-20,z)

stage(119,123,"Insert the ball ends under the large central gear. Close the opposite side of the cradle with the matching 5L and bent beams. Push the two pins into the underside of the handset.|Sett kulene under det store tannhjulet i midten. Lukk den andre siden med tilsvarende 5L-bjelke og vinklet bjelke. Trykk de to pinnene inn under fjernkontrollen.|Поставьте шаровые наконечники под большую центральную шестерню. Закройте вторую сторону держателя парной балкой 5L и гнутой балкой. Вставьте два штифта снизу пульта.|Setze die Kugeln unter das große mittlere Zahnrad. Schließe die Gegenseite mit dem passenden 5L-Träger und dem gebogenen Träger. Drücke die beiden Stifte in die Unterseite der Fernbedienung.",under)
p(32498,0,u,10,0,'xz')
for s in sides:
    p(2736,71,u+10*s,20,0,'Yx')
beam(5,u-20,-20,20,'yx')
p(32271,0,u-40,-20,60,'yx')
p(32184,4,u-60,-20,20,'xz')
pin(u-60,-30,20,'yx')
for z in (0,40):
    p(4519,71,u-40,-20,z)
pin(u-30,-20,60)

stage(124,128,"Fit the 7L nose axle with its yellow stop. Slide on the remaining rim, pulley, black gear, tan bevel, small black gear and final tan bevel. Turn the controller buttons up. Keep it separate from the robot.|Monter 7L-akselen i nesen med gul stopp. Tre på felg, remskive, svart hjul, lyst konisk hjul, lite svart hjul og siste lyse hjul. Vend knappene opp og hold fjernkontrollen separat.|Установите носовую ось 7L с жёлтым ограничителем. Наденьте обод, шкив, чёрное колесо, бежевое коническое, малое чёрное и последнее бежевое. Поверните отдельный пульт кнопками вверх.|Setze die 7L-Achse mit gelbem Anschlag in die Spitze. Schiebe Felge, Scheibe, schwarzes Rad, beiges Kegelrad, kleines schwarzes und letztes beiges Rad auf. Drehe die separate Fernbedienung mit den Tasten nach oben.")
p(44294,71,u,-20,-130,'zx')
for pid,color,z in [('32123b',14,-70),(56145,0,-100),('4185a',71,-130),
                    (32269,0,-145),('32198a',19,-160),(32270,0,-175),(6589,19,-190)]:
    p(pid,color,u,-20,z)
for n in range(remote,len(STEPS)+1):
    FOCUS[n]=remote

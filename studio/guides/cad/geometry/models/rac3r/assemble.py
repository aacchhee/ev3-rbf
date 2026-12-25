"""Laurens Valk's RAC3 TRUCK. Steering output at (0,0,0), forward is -Z."""
import sys
from pathlib import Path
from math import cos, sin, radians
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from assembly import basis, part

STEPS = []
EYE = [.78, -.52, -1]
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
    part(rows, pid, col, x, y, z, matrix(code,angle,axis) if isinstance(code,str) else code)


def pin(x,y,z,code='xy',pid=2780):
    p(pid, {2780:0,6558:1,43093:1,32054:4,3673:71,6628:0,87082:71,32556:19}[pid], x,y,z,code)


def beam(n,x,y,z,code='xy',col=0,angle=0,axis='x'):
    p({2:60483,3:32523,5:32316,7:32524,9:40490,11:32525,13:41239,15:32278}[n],
      col,x,y,z,code,angle,axis)


def wheel(x,y,z):
    p(56145,0,x,y,z,'Zy' if x>0 else 'zy')
    p(44309,256,x,y,z,'Zy')

SHA256 = '7a87d2a9d6d47ac31e2078bf5c1cb0d986df42ca67775cce8212dca82d073555'
below = [.78, .68, -1]
rear = [-.82, -.68, 1]
sides = (-1,1)

stage(3,3,"Turn the medium motor upside down, output forward. Pin two 9L rails to the lower tabs and fit the 3L upright and red elbow on one side.|Snu den mellomstore motoren opp ned med akselen frem. Fest to 9L-bjelker i de nedre festene, en 3L-bjelke på høykant og en rød vinkel på én side.|Переверните средний мотор выходом вперёд. Закрепите две балки 9L на нижних проушинах, стойку 3L и красный уголок с одной стороны.|Drehe den mittleren Motor um, Abtrieb nach vorn. Stecke zwei 9L-Träger an die unteren Laschen und seitlich einen senkrechten 3L-Träger mit rotem Winkel an.",below)
p(99455,15,0,0,0)
for s in sides:
    for z in (30,70,150,190):
        pin(30*s if z<100 else 50*s,40,z)
    beam(9,40*s,40,110,'yx')
    pin(20*s,0,0,'zx')
pin(30,20,10)
beam(3,40,0,10,'zx')
pin(40,-20,10,'Xy',6558)
p(32013,4,60,-20,10,'xz')
pin(60,-50,10,'yX',43093)

stage(4,4,"Fit a 13L crossbeam to the two front pins. Put one knob wheel on the tan 4L axle at the output and its mate two holes away on the stopped axle.|Fest en 13L-tverrbjelke på de to pinnene foran. Sett ett knasthjul på den lysebrune 4L-akselen ved utgangen og det andre to hull unna på akselen med stopp.|Установите поперечину 13L на два передних штифта. Одно кулачковое колесо посадите на бежевую ось 4L у выхода, второе через два шага на ось с упором.|Setze den 13L-Querträger auf die vorderen Stifte. Stecke ein Knopfrad auf die beige 4L-Abtriebsachse und das zweite zwei Lochabstände daneben auf die Achse mit Anschlag.",below)
beam(13,0,0,-10,'yz')
p(99008,19,0,0,-20,'zx')
p(87083,72,40,0,-38,'zx')
p(32072,0,0,0,-30)
p(32072,0,40,0,-30,'xy',45,'z')
p(59443,4,0,0,-60)

stage(5,6,"Slide the fork and 12T bevel onto the offset axle. Add the bent arm, red cross blocks and second 13L beam. Pass the 9L shaft through the 20T bevel and fork, trapping the yellow half bush.|Skyv gaffelen og 12T-hjulet på sideakselen. Monter vinkelarmen, de røde koblingene og den andre 13L-bjelken. Før 9L-akselen gjennom 20T-hjulet og gaffelen med den gule halvbøssingen på plass.|Наденьте вилку и шестерню 12T на боковую ось. Добавьте уголок, красные соединители и вторую балку 13L. Проденьте ось 9L через шестерню 20T и вилку с жёлтой полувтулкой.|Schiebe Gabel und 12er-Kegelrad auf die versetzte Achse. Ergänze Winkelarm, rote Verbinder und zweiten 13L-Träger. Führe die 9L-Achse mit gelber Halbbuchse durch das 20er-Kegelrad und die Gabel.",below)
p(87408,0,40,0,-40,'xz')
p(6589,19,40,0,-63,'xy')
p(32526,0,-40,0,10,'YX')
pin(-30,20,10)
pin(-40,-20,10,'xy',6558)
p(32013,4,-60,-20,10,'xz')
pin(-60,-50,10,'yx',43093)
for z in (-30,-50):
    pin(-40,0,z,'xy',6558)
for x in (-60,-20):
    p(42003,4,x,0,-50,'yz')
    pin(x,10,-70,'Yx',43093)
beam(13,0,0,-70,'Zy')
p('32198a',19,40,15,-90,'xz')
p('32123b',14,40,-15,-90,'xz')
p(60485,71,40,-30,-90,'yx')
for s in sides:
    pin(s*100,10,-90,'yx')
    pin(s*80,20,-50,'Yx',6558)

stage(7,8,"Fit the grey end blocks and point both blue bumper pins forward. Lock the red arms to the short axles. Secure the double pin on the upright steering shaft with a red bush.|Monter de grå endestykkene og rett begge blå støtfangerpinnene frem. Lås de røde armene til de korte akslene. Sikre dobbeltpinnen på styreakselen med en rød bøssing.|Поставьте серые концевые блоки и направьте синие штифты бампера вперёд. Закрепите красные рычаги на коротких осях. Зафиксируйте двойной штифт на рулевом валу красной втулкой.|Setze die grauen Endblöcke ein und richte die blauen Stoßfängerstifte nach vorn. Sichere die roten Arme mit den kurzen Achsen. Befestige den Doppelstift an der Lenkwelle mit einer roten Buchse.",below)
for s in sides:
    p(63869,71,100*s,20,-90,'xz')
    p(32013,4,80*s,20,-90,'yz')
    pin(80*s,20,-120,'Zx',43093)
p(32184,4,60,40,-70,'yx')
pin(60,40,-90,'Zx',43093)
pin(80,40,-90,'Zx',43093)
p(4519,71,40,40,-70,'yx')
p(32034,4,-40,-20,-70,'xy')
pin(-50,-20,-70)
p(59443,4,-40,20,-70,'xz')
pin(-40,-50,-70,'Yx',43093)
p(32138,71,40,-80,-90,'xz')
p(3713,4,40,-100,-90,'xz')

stage(9,10,"Sandwich the rear frame between two T pieces. Join the large motors to the frame and the 9L rails, sockets toward the steering unit. Add the bent outer rails and bridge the sockets.|Legg bakrammen mellom to T-stykker. Fest de store motorene til rammen og 9L-bjelkene med kontaktene mot styringen. Monter de bøyde ytterskinnene og broen over kontaktene.|Зажмите заднюю раму между двумя Т-образными балками. Соедините большие моторы с рамой и балками 9L разъёмами к рулевому узлу. Добавьте гнутые боковины и перемычку над разъёмами.|Setze den hinteren Rahmen zwischen zwei T-Stücke. Verbinde die großen Motoren mit Rahmen und 9L-Trägern, Buchsen zur Lenkung. Montiere die gebogenen Außenträger und die Brücke über den Buchsen.",rear)
p(64179,71,0,-20,250)
for s in sides:
    p(60484,0,0,-20+20*s,350,'xY')
    pin(20*s,-20,310,'yx',6558)
    p(95658,15,80*s,40,330)
    p(32009,0,100*s,-20,370,'yX')
    for z in (250,290):
        pin(80*s,-20,z,'xy' if s>0 else 'Xy',6558)
    for x in (60,80):
        pin(x*s,-60,120,'zx')
p('32556a',19,0,-20,350,'yx')
beam(9,0,-60,110,'yz')

stage(11,11,"Pin the second frame between the two front arches. Keep the three red mounting pins accessible. Join each arch to its grey block with a 2L red axle.|Fest den andre rammen mellom de to fremre buene. Hold de tre røde festepinnene tilgjengelige. Koble hver bue til sin grå blokk med en rød 2L-aksel.|Закрепите вторую раму между передними арками. Оставьте доступ к трём красным креплениям. Соедините арки с серыми блоками красными осями 2L.|Befestige den zweiten Rahmen zwischen den vorderen Bögen. Lass die drei roten Befestigungsstifte frei. Verbinde jeden Bogen mit seinem grauen Block durch eine rote 2L-Achse.")
p(64179,71,0,-60,50,'zy')
for s in sides:
    p(32009,0,s*80,-60,-70,'yx')
    pin(70*s,-60,70)
    pin(70*s,-60,90,'xy' if s>0 else 'Xy',43093)
    for z in (30,50):
        pin(60*s,-60,z,'xy' if s>0 else 'Xy',32054)
    p(32062,4,90*s,20,-70)
for x in (-40,0,40):
    pin(x,-60,90,'zx',32054)

stage(12,13,"Pin the two steering blocks to the ends of the 15L beam. Fit black ball pins between the grey pegs, then add stopped axles, red bushes and wheels. Retain with yellow half bushes. Close the linkage with a 13L tie bar.|Fest styreblokkene i endene av 15L-bjelken. Sett svarte kulepinner mellom de grå tappene og monter stoppaksler, røde bøssinger og hjul. Lås med gule halvbøssinger. Lukk styringen med en 13L-styrestang.|Поставьте поворотные блоки на концы балки 15L. Вставьте чёрные шаровые штифты между серыми выступами. Установите оси с упорами, красные втулки и колёса. Закрепите жёлтыми полувтулками. Замкните механизм тягой 13L.|Stecke die Lenkblöcke an die Enden des 15L-Trägers. Stecke schwarze Kugelstifte zwischen die grauen Zapfen. Montiere Achsen mit Anschlag, rote Buchsen und Räder. Sichere sie mit gelben Halbbuchsen und ergänze die 13L-Spurstange.",below)
beam(15,0,60,-90,'Zy')
for s in sides:
    out='xy' if s>0 else 'Xy'
    p(48989,71,s*120,40,-70,'xz')
    pin(s*120,30,-70,'yx',6628)
    p(32209,72,s*150,40,-90,out)
    p(3713,4,s*140,40,-90,'zy')
    wheel(s*175,40,-90)
    p('32123b',14,s*205,40,-90,'zy')
beam(13,0,60,-50,'Zy')

def sill(s, first, text):
    stage(first,first+1,text,[s,-.45,-.65])
    axis = 'xy' if s>0 else 'Xy'
    p(64681 if s>0 else 64393,15,140*s,20,10,'xy')
    pin(120*s,0,30,'Zx',32054)
    beam(7,100*s,0,90,'yx')
    for z in (70,90):
        pin(100*s,0,z,axis,6558)
    pin(90*s,0,30)
    p(42003,4,80*s,0,70,'yz')
    p(6536,4,80*s,0,30,'yz')
    pin(90*s,0,110,axis,43093)
    beam(15,100*s,40,190,'yx')
    pin(110*s,40,190)
    pin(100*s,40,130,'yx',6558)
    p(41669,4,120*s,40,150,'yX' if s>0 else 'Yx',180,'x')
    p(4519,71,100*s,40,150)
    p(6536,4,80*s,40,150,'xy')

sill(-1,14,"Pin a 7L beam inside the first long white panel. Add a 15L sill, red tooth and 3L axle. Engage the red front pin and the rear motor tab.|Fest en 7L-bjelke inni det første lange hvite panelet. Monter en 15L-list, rød tann og 3L-aksel. Fest den røde pinnen foran og motorfestet bak.|Закрепите балку 7L внутри первой длинной белой панели. Добавьте балку 15L, красный зуб и ось 3L. Зацепите передний красный штифт и заднее крепление мотора.|Stecke einen 7L-Träger innen an die erste lange weiße Verkleidung. Ergänze 15L-Schweller, roten Zahn und 3L-Achse. Verbinde den vorderen roten Stift und die hintere Motorlasche.")
sill(1,16,"Mirror the other sill with the opposite panel. Face both red teeth toward the rear wheels. Pin the long beams to the motor tabs.|Speil den andre siden med motsatt panel. Rett de røde tennene mot bakhjulene. Fest de lange bjelkene til motorfestene.|Соберите второй порог зеркально с парной панелью. Направьте оба красных зуба к задним колёсам. Закрепите длинные балки на проушинах моторов.|Baue die zweite Seite mit der anderen Verkleidung spiegelbildlich. Richte beide roten Zähne zu den Hinterrädern und stecke die langen Träger an die Motorlaschen.")

stage(18,18,"On each 8L stopped axle slide on a yellow half bush, a tyre on its rim and a red bush. Feed through the rear bracket into the red output hub.|Tre en gul halvbøssing, et hjul med dekk og en rød bøssing på hver 8L-stoppaksel. Før den gjennom bakfestet og inn i det røde navet.|На каждую ось 8L с упором наденьте жёлтую полувтулку, колесо с шиной и красную втулку. Вставьте ось через задний кронштейн в красную ступицу.|Schiebe je eine gelbe Halbbuchse, ein Rad mit Reifen und eine rote Buchse auf die 8L-Achsen mit Anschlag. Führe sie durch die hintere Halterung in die roten Naben.",rear)
for s in sides:
    p(55013,72,120*s,40,330,'xy' if s>0 else 'Xy')
    p('32123b',14,190*s,40,330,'zy')
    wheel(160*s,40,330)
    p(3713,4,120*s,40,330,'zy')

stage(19,19,"Set two black ball pins between the plain pins in a 9L beam. Angle the short panels outwards, add blue axle pins and red bushes and press the bumper onto the two blue pins.|Sett to svarte kulepinner mellom de vanlige pinnene i en 9L-bjelke. Vinkle kortpanelene utover, sett på blå akselpinner og røde bøssinger og trykk støtfangeren på de to blå pinnene.|Поставьте два чёрных шаровых штифта между обычными штифтами балки 9L. Разведите короткие панели, добавьте синие полуоси и красные втулки и наденьте бампер на два синих штифта.|Setze zwei schwarze Kugelstifte zwischen die normalen Stifte im 9L-Träger. Spreize die kurzen Verkleidungen, ergänze blaue Achsstifte und rote Buchsen und drücke den Stoßfänger auf die beiden blauen Stifte.")
beam(9,0,20,-130,'yz')
for s in sides:
    pin(60*s,20,-140,'zx')
    pin(20*s,20,-140,'zx',6628)
    p(64391 if s>0 else 64683,15,20*s,0,-164,'zY' if s>0 else 'ZY',-s*20,'y')
    pin(20*s,40,-152,'zx',43093)
    p(3713,4,20*s,40,-142)

stage(20,21,"Plug a 25 cm lead into the IR sensor before enclosing it. Face the black lens forward. Bridge two L beams with a 5L beam. Place the three-way hub with three yellow half bushes on the steering shaft.|Koble en 25 cm kabel til IR-sensoren før den bygges inn. Vend linsen fremover. Koble to L-bjelker med en 5L-bjelke. Monter treveiskoblingen med tre gule halvbøssinger på styreakselen.|Заранее подключите к ИК-датчику кабель 25 см. Направьте линзу вперёд. Соедините два уголка балкой 5L. Поставьте тройник с тремя жёлтыми полувтулками на рулевой вал.|Schließe vor dem Einbau das 25-cm-Kabel am IR-Sensor an. Richte die Linse nach vorn. Verbinde zwei L-Träger mit einem 5L-Träger. Setze die Dreifachnabe mit drei gelben Halbbuchsen auf die Lenkwelle.")
p(95654,15,0,-80,-90,'XY')
beam(5,0,-100,-110,'Zy')
for s in sides:
    pin(40*s,-90,-110,'yx')
    p(32526,0,40*s,-80,-90,'xY' if s>0 else 'Xy')
p(57585,71,40,-120,-90)
for angle in (0,120,240):
    p('32123b',14,40+22*sin(radians(angle)),-120,-90+22*cos(radians(angle)),'xy',angle,'y')

stage(22,22,"Thread the stopped axles through a 9L dashboard, yellow half bushes, red connectors and short beams. Add the bent pillars and mirrors. Stack three pulleys on a 3L axle with the rubber ring on top.|Tre stoppakslene gjennom en 9L-bjelke, gule halvbøssinger, røde koblinger og korte bjelker. Monter stolper og speil. Stable tre remskiver på en 3L-aksel med gummiringen øverst.|Проденьте оси с упором через приборную балку 9L, жёлтые полувтулки, красные соединители и короткие балки. Добавьте стойки и зеркала. Соберите руль из трёх шкивов на оси 3L с кольцом наверху.|Führe die Anschlagachsen durch den 9L-Armaturenträger, gelbe Halbbuchsen, rote Verbinder und kurze Träger. Montiere Säulen und Spiegel. Staple drei Riemenscheiben auf einer 3L-Achse, Gummiring oben.")
beam(9,0,-185,-108,'Zy')
for s in sides:
    p(87083,72,80*s,-157,-108,'Yx')
    p('32123b',14,80*s,-170,-108,'xz')
    p(6536,4,80*s,-155,-108,'yz')
    beam(2,80*s,-135,-108,'Zy' if s>0 else 'zy')
    pin(90*s,-155,-88)
    p(32271,0,100*s,-171,-100,'Yx',-57)
    p(32192,4,120*s,-171,-100,'xy',-20)
    pin(110*s,-171,-100)
    pin(120*s,-166,-126,'Zx',43093)
    p(32062,4,120*s,-201,-80,'yx',-25)
    beam(2,120*s,-218,-73,'zy' if s>0 else 'Zy')
p(4519,71,40,-182,-96,'yx',-24)
for y,z in [(-160,-106),(-169,-102),(-199,-89)]:
    p('4185a',71,40,y,z,'xz',-24)
for dx,dz in [(0,20),(17.32,-10),(-17.32,-10)]:
    pin(40+dx,-155+.407*dz,-107+.914*dz,'Yx',43093)
p(2815,0,40,-199,-89,'xz',-24)

stage(23,24,"Pin the short white panels together at the centre. Secure the grey split blocks with four red axles on the 13L rail. Fit a black ball pin from the outside of each block. Lower the four pins into the sensor bridge, then fasten the pillars to the front frame.|Koble kortpanelene sammen i midten. Fest de grå delte koblingene med fire røde aksler på 13L-bjelken. Sett en svart kulepinne inn fra utsiden av hver kobling. Senk de fire pinnene ned i sensorbroen og fest stolpene til frontrammen.|Соедините короткие белые панели в центре. Закрепите серые разрезные блоки четырьмя красными осями на балке 13L. Снаружи вставьте в каждый блок чёрный шаровой штифт. Вставьте четыре штифта в мост датчика и закрепите стойки на передней раме.|Verbinde die kurzen weißen Verkleidungen mittig. Sichere die grauen geteilten Blöcke mit vier roten Achsen am 13L-Träger. Setze von außen je einen schwarzen Kugelstift ein. Stecke die vier Stifte in die Sensorbrücke und befestige die Säulen am vorderen Rahmen.")
beam(13,0,-160,-130,'yz')
for x in (-40,0,40):
    pin(x,-160,-140,'zx')
for s in sides:
    # p. 23, inset 2. The wedge straddles the rail. Its upper bore runs across the cab.
    p(92907,71,80*s,-180,-130,'zy' if s>0 else 'Zy')
    for x in (80,100):
        p(32062,4,x*s,-160,-130,'zx')
    pin(90*s,-180,-130,'Xy' if s>0 else 'xy',6628)
    p(64391 if s>0 else 64683,15,20*s,-160,-158,'zY' if s>0 else 'ZY')
    for x in (60,80):
        pin(x*s,-100,-138,'yx')
p(48989,71,0,-140,-135,'Zy')

stage(25,25,"Push a grey twin-pin block into each curved mudguard. Insert both pairs into the arches with the long lips over the front tyres.|Trykk en grå dobbeltkobling inn i hver buet skjerm. Sett dem i buene med de lange kantene over forhjulene.|Вставьте серый двойной блок в каждое крыло. Закрепите их на арках длинной кромкой над передними колёсами.|Stecke je einen grauen Doppelverbinder in die gebogenen Kotflügel. Drücke sie in die Bögen, die langen Kanten über den Vorderreifen.")
for s in sides:
    p(32138,71,s*100,-60,-20,'xz')
    p(61071 if s>0 else 61070,15,s*120,-60,-10)

stage(26,27,"Fit three white teeth to the roof rail. Pin both long side panels beneath it. Add the red hinges, grey towball axles and tan axles. Join the two short visor halves and clip them across the hinges.|Fest tre hvite tenner på takbjelken. Fest langpanelene under den. Sett på røde hengsler, grå kuleaksler og lysebrune aksler. Koble de to korte skjermene sammen og fest dem på hengslene.|Закрепите три белых зуба на поперечине крыши, а под ней длинные панели. Добавьте красные шарниры, серые оси с шаровыми головками и бежевые оси. Соедините две половины козырька и установите на шарниры.|Stecke drei weiße Zähne auf den Dachträger und die langen Seitenteile darunter. Ergänze rote Scharniere, graue Kugelachsen und beige Achsen. Verbinde die kurzen Blendenteile und stecke sie auf die Scharniere.")
beam(15,0,-300,10,'Zy')
for x in (-140,0,140):
    pin(x,-310,10,'Yx',43093)
    p(41669,15,x,-320,10,'xy')
for s in sides:
    for x in (100,120):
        pin(x*s,-290,10,'yx')
    p(64393 if s>0 else 64681,15,s*120,-280,10,'Xz')
    for y in (-240,-220):
        pin(120*s,y,20,'zx')
    p(32184,4,s*80,-300,-30,'yx')
    p(32062,4,s*60,-290,-30,'yx')
    p(32039,71,s*60,-280,-30,'xz')
    pin(100*s,-290,-30,'Yx',43093)
    # The tan pivot passes through the white side panel, red carrier and grey bush.
    p(32184,4,s*80,-260,-50,'xz')
    p(2736,71,s*90,-260,-70,'Xy' if s>0 else 'xy')
    p(6587,28,s*80,-260,-30,'xy' if s>0 else 'Xy')
    p(64391 if s>0 else 64683,15,20*s,-300,-50,'yz' if s>0 else 'Yz')
    pin(80*s,-300,-40,'zx')
p(48989,71,0,-280,-70,'yz')

stage(28,29,"Pin the roof to the battery side. Fit the L feet and mount the EV3 upright, screen facing back and input ports to the side. Snap both 6L links between the grey upper and black lower balls.|Fest taket på batterisiden. Monter L-føttene og sett EV3 på høykant med skjermen bakover og inngangene til siden. Knepp begge 6L-stagene på de grå kulene oppe og de svarte nede.|Прикрепите крышу со стороны батарей. Поставьте угловые опоры и закрепите EV3 вертикально экраном назад и входами вбок. Защёлкните тяги 6L на серых верхних и чёрных нижних шарах.|Befestige das Dach an der Batterieseite. Montiere die Winkelfüße und stelle den EV3 mit Display nach hinten und Eingängen zur Seite auf. Raste beide 6L-Stangen oben auf die grauen und unten auf die schwarzen Kugeln.",rear)
p(95646,15,0,-180,120,'yZ')
for s in sides:
    p(32140,0,s*20,-80,120,'Zy' if s>0 else 'zy')
    for x in (40,60,80):
        pin(x*s,-90,120,'yx')
    pin(20*s,-70,120,'Yx',43093)
    p(32005,0,101*s,-180,-130,'Yx',53.130102354)

# The cables are flexible. The final step keeps them as instructions.
STEPS[-1] = (28,32,[a+" "+b for a,b in zip(STEPS[-1][2],[
    "Use four 25 cm leads. Route IR to 4, the drive motors to B and C as marked on page 31 and steering to A. Keep leads off the shaft.",
    "Bruk fire 25 cm kabler. Koble IR til 4, drivmotorene til B og C som på side 31 og styringen til A. Hold kablene unna akselen.",
    "Возьмите четыре кабеля 25 см. Подключите ИК к 4, приводы к B и C по с. 31, рулевой мотор к A. Отведите кабели от вала.",
    "Nimm vier 25-cm-Kabel. Verbinde IR mit 4, den Antrieb wie auf Seite 31 mit B und C und die Lenkung mit A. Halte die Welle frei."])],rows,rear)

"""Independent teaching chassis. 20 LDU per stud, +Z to the nose and +Y down."""
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from assembly import basis
from fieldguide import build

title = "Through Shaft · Small Boomer 404 · workshop variant"
url = "https://www.fllcasts.com/materials/404-small-boomer-lego-mindstorms-car-with-two-wheel-drive-with-one-large-motor"
steps = []
sides = (-1, 1)
normal = [1, -.72, .68]
low = [-1, .64, .58]

def p(pid, c, x, y, z, rotation="xyz"):
    a,b,k,d,e,f,g,h,i = matrix = basis(rotation)
    assert a*(e*i-f*h) + b*(f*g-d*i) + k*(d*h-e*g) == 1
    return (pid,c,x,y,z,matrix)

def step(rows, words, eye=normal, detail=None, other=low):
    first = sum(len(s["parts"]) for s in steps)
    entry = dict(parts=rows, eye=eye, text=words.split("|"), source="Original EV3 workshop variant · " + title)
    assert len(entry["text"]) == 4
    if detail is not None:
        entry.update(focus=list(detail)+list(range(first,first+len(rows))), detail_eye=other)
    steps.append(entry)
    return list(range(first,first+len(rows)))

def hub(d):
    return "Zyx" if d>0 else "zyX"

def wheel(x,z):
    return [p(pid,c,d*x,0,z,hub(d)) for d in sides for pid,c in [(56908,71),(41897,0)]]

# The two red output cheeks of one through-hub form the bearing datum.
drive = step([p(95658,15,0,0,0,"XyZ")],
    "Place the large motor on its side with the red hub at the rear. Use the central cross bore as the axle line.|Legg den store motoren på siden med det røde navet bak. Bruk krysshullet i midten som aksellinje.|Положите большой мотор красной ступицей назад. Ось пройдёт через центральное крестообразное отверстие.|Lege den großen Motor mit der roten Nabe nach hinten hin. Das mittlere Kreuzloch legt die Achslinie fest.")
shaft = step([p(3708,0,0,0,0)]+[p(3713,71,d*x,0,0,hub(d)) for d in sides for x in (40,60)],
    "Centre a 12L axle through the motor. Measure 4½ modules beyond each face before sliding on two full bushes per side.|Sentrer en 12L-aksel i motoren. Mål 4½ moduler på hver side før du setter på to hele bøssinger per side.|Отцентрируйте ось 12L в моторе. Проверьте выступы по 4½ модуля и наденьте с каждой стороны по две полные втулки.|Zentriere eine 12L-Achse im Motor. Prüfe auf jeder Seite 4½ Module Überstand und schiebe jeweils zwei ganze Buchsen auf.", [1,.25,-.8],drive,[-1,-.18,.2])
step(wheel(90,0)+[p("32123b",14,d*115,0,0,hub(d)) for d in sides],
    "Seat the tyres on the rims. The picture shows their final positions, recesses out. Set the wheels and yellow half bushes aside until the frames are on in step 5.|Sett dekkene på felgene. Bildet viser sluttplasseringen med fordypningene ut. Legg hjulene og de gule halvbøssingene til side til rammene er montert i trinn 5.|Наденьте шины на диски. На рисунке показано конечное положение выемками наружу. До установки рамок на шаге 5 отложите колёса и жёлтые полувтулки.|Ziehe die Reifen auf die Felgen. Das Bild zeigt die spätere Lage mit den Vertiefungen außen. Lege Räder und gelbe Halbbuchsen bis nach dem Rahmenbau in Schritt 5 beiseite.",[-1,-.5,-1],shaft,[-1,.22,.38])
post = step([p(6558,1,0,-60,z) for z in (40,80)],
    "Centre two blue 3L pins in the upright tab. Leave its middle hole open. The four ends will carry the deck.|Sentrer to blå 3L-pinner i festet. Hold midthullet åpent. De fire endene skal bære dekket.|Отцентрируйте два синих штифта 3L в выступе. Оставьте среднее отверстие свободным. Четыре конца поддержат настил.|Zentriere zwei blaue 3L-Stifte in der Lasche. Lasse die Mitte frei. Die vier Enden tragen später das Deck.",[.6,-1,.7],drive,[-1,-.18,.2])
upright = 20
# A separately supported, removable deck. Check the station of each vertical post.
posts = step([p(64179,71,d*upright,-100,20,"yxZ") for d in sides],
    "Press a 5×7 frame onto each pair of ends. Use holes 5 and 7 of the lower edge, counting from the rear. Now slide on both wheels, recesses outward. Retain each wheel with a yellow half bush.|Trykk en 5×7-ramme på hvert par med ender. Bruk hull 5 og 7 langs nedre kant telt bakfra. Skyv nå på begge hjulene med fordypningene ut. Fest hvert hjul med en gul halvbøssing.|Наденьте рамки 5×7 на штифты, используя отверстия 5 и 7 нижней стороны, считая сзади. Теперь наденьте оба колеса выемками наружу. Зафиксируйте каждое колесо жёлтой полувтулкой.|Drücke je einen 5×7-Rahmen auf die Stiftenden. Nutze unten Loch 5 und 7 von hinten. Schiebe jetzt beide Räder mit den Vertiefungen nach außen auf. Sichere jedes Rad mit einer gelben Halbbuchse.",normal,post)
tops = step([p(2780,0,d*((40+upright)//2),-140,z) for d in sides for z in (40,80)],
    "Insert the four top pins directly above the lower ones, towards the rails. Check a four-module gap between the left and right rail centres.|Sett de fire øvre pinnene rett over de nedre, mot vangene. Kontroller fire moduler mellom vangene.|Вставьте четыре штифта прямо над нижними в сторону продольных балок. Расстояние между осями балок четыре модуля.|Stecke die vier oberen Stifte direkt über den unteren in Richtung der Träger. Prüfe vier Module Abstand zwischen deren Mittellinien.",[-1,-.8,.4],posts,[1,-.85,.25])
rails = step([p(32278,15,d*40,-140,180,"Yxz") for d in sides],
    "Seat the two white 15L rails on holes 1 and 3 counted from the rear. Their free ends extend towards the front.|Fest de hvite 15L-vangene i hull 1 og 3 regnet bakfra. De frie endene peker fremover.|Наденьте белые балки 15L на штифты через отверстия 1 и 3 от заднего края. Свободные концы направьте вперёд.|Befestige die weißen 15L-Träger an Loch 1 und 3 von hinten. Die freien Enden zeigen nach vorn.",normal,tops)
feet = step([p(2780,0,d*30,-140,z) for d in sides for z in (120,320)]+
    [p(6536,71,d*20,-140,z,a) for d in sides for z,a in ((100,"yzx"),(340,"YZx"))],
    "Fit the black pins from inside the white rails at holes 5 and 15. Bring the four grey blocks in one at a time through the centre. Keep the cross bores upright, one hole beyond each pin towards the nearer end.|Sett de svarte pinnene fra innsiden i hull 5 og 15 i de hvite bjelkene. Før de fire grå klossene inn én om gangen gjennom midten. Hold krysshullene loddrette, ett hull forbi hver pinne mot nærmeste ende.|Вставьте чёрные штифты изнутри в отверстия 5 и 15 белых балок. По одному заведите четыре серых блока через середину. Крестовые отверстия должны стоять вертикально, на один шаг от каждого штифта к ближайшему концу.|Stecke die schwarzen Stifte von innen in Loch 5 und 15 der weißen Träger. Setze die vier grauen Blöcke einzeln durch die Mitte ein. Die Kreuzlöcher stehen senkrecht und liegen ein Loch weiter zum näheren Ende als der jeweilige Stift.",[-.6,-1,.7],rails)
pins = step([p(43093,1,d*20,-150,z,"yXz") for d in sides for z in (100,340)],
    "Press the blue cross ends down. Check twelve modules between front and rear pairs. Leave the round ends exposed.|Trykk de blå kryssendene ned. Mål tolv moduler mellom parene. La de runde endene stå opp.|Вдавите синие крестовые концы вниз. Между парами двенадцать модулей. Круглые концы смотрят вверх.|Drücke die blauen Kreuzenden nach unten. Prüfe zwölf Module zwischen den Paaren. Die runden Enden bleiben oben frei.",normal,feet)
lap = step([p(2780,0,50*d,-140,z) for d in sides for z in (260,300)]+[p(40490,71,d*60,-140,340,"Yxz") for d in sides],
    "Push two black pins out through the white rail on each side. Align the outside grey 9L beams at holes 1 and 3 from the rear as shown. Leave both grey beams loose until step 13.|Trykk to svarte pinner utover gjennom hver hvite bjelke. Rett inn de grå 9L-bjelkene på utsiden med hull 1 og 3 telt bakfra. La begge ligge løse til trinn 13.|Вставьте по два чёрных штифта наружу через каждую белую балку. Совместите с ними отверстия 1 и 3 серых балок 9L, считая сзади. До шага 13 не закрепляйте серые балки.|Drücke je zwei schwarze Stifte nach außen durch die weißen Träger. Richte die grauen 9L-Träger außen mit Loch 1 und 3 vom Heck aus. Lass beide bis Schritt 13 lose.",normal,rails)
F = 440
motor = step([p(99455,15,0,-70,F,"XZY")],
    "Prepare the medium motor separately. Point its shaft down and its mounting feet back towards the brick.|Klargjør mellomstor motor for seg. Vend akselen ned og føttene bakover mot styreenheten.|Подготовьте средний мотор отдельно. Вал направьте вниз, крепления назад к блоку.|Bereite den mittleren Motor getrennt vor. Die Welle zeigt nach unten, die Füße zeigen zum Steuerstein.",low,[])
mount = step([p(2780,0,d*30,-100,F-40) for d in sides]+[p(32140,4,d*40,-80,F-40,"ZxY") for d in sides],
    "Fit a red L to each foot, short arm back. Pin hole 2 from the lower tip near the output.|Sett en rød L ved hver fot med kortarmen bakover. Fest hull 2 nedenfra i hullet nærmest utgangen.|Приложите к каждой опоре красный уголок коротким плечом назад. Закрепите второе снизу отверстие у крепления выходного вала.|Lege je einen roten Winkel mit kurzem Arm nach hinten an die Füße. Befestige das zweite Loch von unten am Loch nahe dem Abtrieb.",low,motor,[1,-.42,-.66])
step([p(2780,0,d*50,-140,F-60) for d in sides]+[p(6558,1,d*40,-140,F-40,"XyZ" if d>0 else "xyz") for d in sides],
    "Insert each blue pin long end first through the red upright into the motor foot. Put a black pin in each short arm pointing out. Press each grey 9L beam on from outside. Use holes 1 and 3 for the rail pins, 7 for the black arm pin and 8 for the blue end. Keep the cable clear above.|Stikk den lange enden av hver blå pinne gjennom den røde stolpen og inn i motorfestet. Sett en svart pinne utover i hver kortarm. Trykk de grå 9L-bjelkene på utenfra. Bruk hull 1 og 3 til vangepinnene, 7 til den svarte pinnen på armen og 8 til den blå enden. Gi kabelen plass over motoren.|Вставьте каждый синий штифт длинным концом через красную стойку в лапку мотора. В короткие плечи вставьте чёрные штифты наружу. Прижмите серые балки 9L снаружи. Отверстия 1 и 3 наденьте на штифты рамы, 7 — на чёрный штифт плеча, 8 — на синий конец. Оставьте место для кабеля сверху.|Stecke die blauen Stifte mit dem langen Ende durch die roten Stützen in den Motorfuß. Setze je einen schwarzen Stift nach außen in die kurzen Schenkel. Drücke die grauen 9L-Träger von außen auf. Loch 1 und 3 nehmen die Rahmenstifte auf, Loch 7 den schwarzen Stift am Schenkel und Loch 8 das blaue Ende. Lass oben Platz für das Kabel.",normal,lap+motor+mount,[-1,-.42,-.55])
# The whole crosshead turns. The front shaft runs in three round bores.
cross = step([p(32184,0,x,0,F+20,"yzx") for x in (-40,0,40)],
    "Line up the three black blocks. The round bores face the wheels and the cross bores stand upright.|Still de tre svarte blokkene på linje. Vend de runde hullene mot hjulene og krysshullene opp.|Выровняйте три чёрных блока. Круглые отверстия смотрят к колёсам, крестообразные вверх.|Richte die drei schwarzen Blöcke aus. Runde Löcher zeigen zu den Rädern, Kreuzlöcher nach oben.",low,[])
joint = step([p(43093,1,x,10,z,"Yxz") for x in (-40,0,40) for z in (F,F+40) if (x,z)!=(0,F)]+
    [p(32316,71,0,20,z,"Zyx") for z in (F,F+40)],
    "Push the round ends of five blue pins down into the two 5L ties. Leave the rear centre hole empty. Lift the ties and seat the upper cross ends in the black blocks.|Trykk de runde endene av fem blå pinner ned i de to 5L-bjelkene. La midthullet bak stå åpent. Løft bjelkene og trykk kryssendene inn i de svarte klossene.|Вставьте круглые концы пяти синих штифтов сверху в две балки 5L. Оставьте свободным среднее отверстие задней балки. Поднимите балки и вдавите крестообразные концы в чёрные блоки.|Drücke die runden Enden der fünf blauen Stifte von oben in die beiden 5L-Querträger. Lass das hintere Mittelloch frei. Hebe die Träger an und drücke die Kreuzenden in die schwarzen Blöcke.",low,cross,[.4,1,-.5])
steer = step([p(44294,71,0,-20,F,"yXz")]+[p(3713,71,0,y,F,"xzY") for y in (-60,-40,-20,40)],
    "Pass the vertical 7L axle through the empty hole and the central cross. Fit the spacers shown, then insert the top into the output. Centre the crosshead.|Før den loddrette 7L-akselen gjennom det åpne hullet og krysset. Sett på avstandsstykkene som vist. Før toppen inn i motoren og rett opp hjulholderen.|Проденьте вертикальную ось 7L через свободное отверстие и крест. Установите проставки по рисунку. Вставьте верхний конец в мотор и выровняйте поперечину.|Führe die senkrechte 7L-Achse durch das freie Loch und das Kreuz. Setze die gezeigten Abstandhalter auf. Stecke das obere Ende in den Motor und richte den Querträger gerade aus.",[.9,.22,1],cross+joint+motor,[1,.06,.3])
swivel = step([p(3708,0,0,0,F+20)]+[p(3713,71,d*60,0,F+20,hub(d)) for d in sides],
    "Run the 12L axle through all three round holes. Add a full bush outside each bearing. Check that the axle can rotate.|Tre 12L-akselen gjennom de tre runde hullene. Sett en hel bøssing utenfor hvert lager. Kontroller fri rotasjon.|Проведите ось 12L через три круглых отверстия. Добавьте полные втулки у внешних опор. Проверьте свободное вращение.|Führe die 12L-Achse durch die drei runden Löcher. Schiebe außen je eine ganze Buchse auf. Prüfe den freien Lauf.",[1,.55,1],cross+joint)
step(wheel(90,F+20)+[p("32123b",14,d*115,0,F+20,hub(d)) for d in sides],
    "Fit both front tyres and rims, recesses out. Use a yellow half bush outside each rim sleeve. Allow slight end play. Both wheels turn together on this axle.|Sett på begge forhjul med fordypningene ut. Bruk gule halvbøssinger utenfor navene med litt slakk. Hjulene roterer sammen.|Поставьте передние колёса выемками наружу. Установите снаружи жёлтые полувтулки с небольшим зазором. Оба колеса вращаются вместе.|Setze die Vorderräder mit den Vertiefungen nach außen auf. Lasse an den äußeren gelben Halbbuchsen etwas Spiel. Beide Räder drehen gemeinsam.",normal,swivel,[-1,-.17,.38])
step([p(95646,15,0,-240,220)],
    "Route the leads above the frame. Lower the EV3 onto all four pins with the display clear. Leave slack at every plug.|Før kablene over rammen. Senk EV3 ned på alle fire pinnene med fri skjerm. La det være slakk ved pluggene.|Проведите кабели над рамой. Опустите EV3 на четыре штифта, оставив экран открытым. Не натягивайте кабели у разъёмов.|Führe die Kabel über den Rahmen. Senke den EV3 auf alle vier Stifte. Halte die Anzeige frei und lasse an jedem Stecker Spiel.",[-1,-.68,.75],pins,[.7,1,-.5])
build(__file__,title,"ev3-rbf contributors · concept credit FLLCasts",url,steps,
      cover=[1,-.67,.85],front=[.12,-.2,1],back=[-.12,-.2,-1],underside=[.24,1,.16])

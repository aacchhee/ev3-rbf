"""Inventory for independent builds. A posed hub is part of its motor."""

# Assembly groups, LDraw references, physical items, separate EV3 cables.
DISCOVERY = {
    "lava-r3x": (21, 190, 187, 3),
    "snatch3r": (25, 182, 180, 5),
    "sk3tchbot": (19, 65, 65, 5),
    "formula-ev3": (17, 102, 102, 3),
}
MOTORS = {"99550c01": ("99617c01", "95658"), "99535c01": ("99543", "99455")}


def physical(rows):
    """Combine adjacent case and rotor placements within a single step."""
    it = iter(rows)
    for row in it:
        part, color = row[:2]
        if part in MOTORS:
            hub, unit = MOTORS[part]
            rotor = next(it, None)
            # A generated row has a position vector and a matrix. A source
            # placement has three coordinates and a matrix.
            if rotor is None or rotor[0] != hub or row[2:-1] != rotor[2:-1]:
                raise ValueError(f"Missing matching hub for {part}")
            yield unit, color
        elif any(part == hub for hub, _ in MOTORS.values()):
            raise ValueError(f"Unpaired hub {part}")
        else:
            yield part, color


TONES = {
    0: ("Black", "Svart", "Чёрный", "Schwarz"),
    1: ("Blue", "Blå", "Синий", "Blau"),
    4: ("Red", "Rød", "Красный", "Rot"),
    14: ("Yellow", "Gul", "Жёлтый", "Gelb"),
    15: ("White", "Hvit", "Белый", "Weiß"),
    19: ("Tan", "Beige", "Бежевый", "Beige"),
    71: ("Light grey", "Lys grå", "Светло-серый", "Hellgrau"),
    72: ("Dark grey", "Mørk grå", "Тёмно-серый", "Dunkelgrau"),
    256: ("Black rubber", "Svart gummi", "Чёрная резина", "Schwarzer Gummi"),
}
PARTS = {
    "95646": ("EV3 brick", "EV3-kloss", "Блок EV3", "EV3-Stein"),
    "95658": ("Large motor", "Stor motor", "Большой мотор", "Großer Motor"),
    "99455": ("Medium motor", "Mellomstor motor", "Средний мотор", "Mittlerer Motor"),
    "95648": ("Touch sensor", "Trykksensor", "Датчик касания", "Berührungssensor"),
    "95650": ("Colour sensor", "Fargesensor", "Датчик цвета", "Farbsensor"),
    "95654": ("IR sensor", "IR-sensor", "ИК-датчик", "IR-Sensor"),
    "6558": ("3L friction pin", "Friksjonspinne 3L", "Пин с трением 3L", "Reibungsstift 3L"),
    "2780": ("2L friction pin", "Friksjonspinne 2L", "Пин с трением 2L", "Reibungsstift 2L"),
    "3673": ("2L smooth pin", "Glatt pinne 2L", "Гладкий пин 2L", "Glatter Stift 2L"),
    "32556": ("3L smooth pin", "Glatt pinne 3L", "Гладкий пин 3L", "Glatter Stift 3L"),
    "43093": ("Axle pin", "Akselpinne", "Пин с полуосью", "Achsstift"),
    "42003": ("3L cross block", "Kryssblokk 3L", "Блок 3L с отверстием под ось", "Kreuzverbinder 3L"),
    "6536": ("Perpendicular connector", "Vinkelkobling", "Перпендикулярный блок", "Winkelverbinder"),
    "60483": ("2L beam, axle and pin", "Bjelke 2L, aksel og pinne", "Балка 2L под ось и пин", "Balken 2L, Achse und Stift"),
    "32009": ("Double bent beam", "Dobbelt vinklet bjelke", "Балка с двумя изгибами", "Doppelt gewinkelter Balken"),
    "32526": ("3×5 bent beam", "Vinkelbjelke 3×5", "Угловая балка 3×5", "Winkelbalken 3×5"),
    "32140": ("2×4 bent beam", "Vinkelbjelke 2×4", "Угловая балка 2×4", "Winkelbalken 2×4"),
    "64179": ("5×7 frame", "Ramme 5×7", "Рама 5×7", "Rahmen 5×7"),
    "64178": ("5×11 frame", "Ramme 5×11", "Рама 5×11", "Rahmen 5×11"),
    "3713": ("Bush", "Bøssing", "Втулка", "Buchse"),
    "32123b": ("Half bush", "Halvbøssing", "Полувтулка", "Halbe Buchse"),
    "55013": ("8L axle with stop", "Aksel 8L med stopp", "Ось 8L с упором", "Achse 8L mit Anschlag"),
    "32062": ("2L notched axle", "Aksel 2L med spor", "Ось 2L с пазами", "Achse 2L mit Kerben"),
    "56145": ("20×30 rim", "Felg 20×30", "Диск 20×30", "Felge 20×30"),
    "53992-f1": ("36-ridge track", "Belte med 36 ribber", "Гусеница с 36 рёбрами", "Raupenband mit 36 Rippen"),
    "44309": ("Tyre 22/30×30", "Dekk 22/30×30", "Шина 22/30×30", "Reifen 22/30×30"),
    "10928": ("8-tooth gear", "Tannhjul, 8 tenner", "Шестерня, 8 зубьев", "Zahnrad, 8 Zähne"),
    "3649": ("40-tooth gear", "Tannhjul, 40 tenner", "Шестерня, 40 зубьев", "Zahnrad, 40 Zähne"),
    "45590": ("Flexible axle joiner", "Fleksibel akselkobling", "Гибкая муфта", "Flexibler Achsverbinder"),
    "41669": ("Curved tooth", "Buet tann", "Изогнутый зуб", "Gebogener Zahn"),
}
for length, pid in [(3, "32523"), (7, "32524"), (9, "40490"), (11, "32525"), (13, "41239"), (15, "32278")]:
    PARTS[pid] = tuple(f"{name} {length}L" for name in ("Beam", "Bjelke", "Балка", "Balken"))
for length, pid in [(3, "4519"), (4, "3705"), (5, "32073"), (6, "3706"), (7, "44294"),
                    (8, "3707"), (9, "60485"), (10, "3737"), (12, "3708")]:
    PARTS[pid] = tuple(f"{name} {length}L" for name in ("Axle", "Aksel", "Ось", "Achse"))


def labels(part, color):
    return [f"{name} · {tone}" for name, tone in zip(PARTS[part], TONES[color], strict=True)]

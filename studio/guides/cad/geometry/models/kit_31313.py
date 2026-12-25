"""Selected 31313 inventory checks. See BONUS.md and each model's AUDIT.md."""
from collections import Counter, defaultdict

# LDraw design -> (LDraw colour, LEGO element, quantity per set).
# https://www.lego.com/cdn/product-assets/product.bi.core.pdf/6124045.pdf#page=47
# SHA-256 a5477efbebbaf75bf9932358b3e6b1d9122100932dfc0b2bcf41a85fc5a1b6d8
STOCK = {
    '2736': (71, 4211375, 6),    # axle ball
    '6536': (4, 4188298, 8),     # axle / pin
    '6558': (1, 4514553, 38),    # long friction pin
    '6628': (0, 4184169, 6),     # friction-pin ball
    '32009': (0, 4111998, 12),   # double bend
    '32034': (4, 4234429, 6),    # straight No. 2
    '32138': (71, 4211888, 4),   # double pin with axle hole
    '32140': (0, 4120017, 8),    # 2 x 4 L
    '32525': (4, 4562805, 4),    # 11L
    '32526': (0, 4142823, 6),    # 3 x 5 L
    '40490': (0, 4645732, 8),    # 9L
    '42003': (4, 4175442, 14),   # axle / pin / pin
    '43093': (1, 4206482, 28),   # axle pin
    '48989': (71, 4225033, 12),  # four-pin block
}

# Identity transforms in the pinned LDraw archive, including moved files.
ALIASES = {
    '50': '6628', '120': '40490', '153': '32526', '391': '6558',
    '32136': '32138', '41486': '32009', '64289': '40490',
    '64290': '32525', '66906': '6628',
}

# One PDF page number per new physical piece. Repeated numbers are intentional.
# The cover is page 1. Installed views, inset repeats and parts keys add nothing.
CALLOUTS = {
    'rac3r': {
        '6628': (12, 12, 19, 19, 23, 23),
        '2736': (27, 27),
    },
    'robodoz3r': {
        '32140': (34, 34, 41, 41, 49, 58, 59, 60),
        '32526': (18, 21, 22, 25),
    },
    'ev3d4': {
        '6558': (5, 5, 8, 8, 10, 10, 13, 13, 13, 20,
                 32, 32, 44, 47, 47, 48, 52, 54,
                 57, 57, 69, 72, 72, 73, 77, 79,
                 83, 83, 84, 89, 89, 91, 91, 91, 93, 97, 97, 116),
        '43093': (21, 21, 27, 27, 32, 34, 36, 36, 54, 54, 57, 59, 61, 61,
                  79, 79, 86, 86, 89, 89, 89, 89, 91, 91, 100, 100, 109, 116),
        '48989': (6, 6, 34, 59, 93, 96, 96, 97, 107, 107, 108, 108),
        '32138': (28, 28, 100),
        '6536': (20, 20, 50, 75, 84, 84, 85),
        '42003': (15, 15, 25, 26, 51, 76, 84, 85, 91, 91),
    },
    'kraz3': {'32525': (14, 22, 30, 38)},
    'plott3r': {
        '40490': (11, 24, 33, 37, 37, 38, 38, 43),
        '32525': (22, 26, 31, 36),
        '6628': (20, 20, 20, 20, 39, 51),
    },
    'wack3m': {
        '32009': (12, 15, 18, 20, 41, 46, 52, 53, 76, 79, 82, 84),
        '32034': (15, 18, 38, 47, 79, 82),
        '32525': (18, 24, 29, 82),
        '32138': (58, 58, 58, 58),
        '6628': (21, 50, 55, 55, 85),
    },
}


def inventory(robot, groups, steps):
    """Apply per-kit limits independently to each model and recount its trays."""
    counts = defaultdict(Counter)
    for stage, (_, refs) in enumerate(groups, 1):
        for part, colour, *_ in refs:
            part = ALIASES.get(part, part)
            if part not in STOCK:
                continue
            expected = STOCK[part][0]
            if colour != expected:
                raise ValueError((robot, stage, part, 'colour', colour, 'expected', expected))
            counts[part][stage] += 1

    for part, staged in counts.items():
        _, element, limit = STOCK[part]
        if staged.total() > limit:
            raise ValueError((robot, part, element, 'over kit stock', staged.total(), limit))

    page_stage = {page: i for i, (start, end, *_) in enumerate(steps, 1)
                  for page in range(start, end+1)}
    for part, pages in CALLOUTS.get(robot, {}).items():
        expected = Counter()
        for page in pages:
            # EV3D4 sets two parts aside at p. 93 and shows them at docking.
            if robot == 'ev3d4' and page == 93 and part in ('6558', '48989'):
                page = 102
            expected[page_stage[page]] += 1
        if counts[part] != expected:
            raise ValueError((robot, part, 'stage counts', dict(counts[part]),
                              'expected from booklet', dict(expected)))
    return len(CALLOUTS.get(robot, {}))

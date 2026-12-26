"""Find the drawing on each author page that a step shows, so the reader can leave out empty margins.

Usage, from the studio folder after a build: python guides/crop.py PAGE_FOLDER BUILD_HTML
Writes crops.json: guide -> page -> size of the page, boxes to show and, where the step number and
parts list can stand beside the drawing, their own box (tag) and the paper colour that hides them in the drawing.
The page files never change, and the reader still offers the full page.
"""
import json, re, sys
from pathlib import Path
from PIL import Image, ImageChops, ImageFilter

SMALL = 320
# Six drawings on one tall page. A wide screen shows them three by two instead.
PANELS = {'porter': {page: [[x, y, 455, 404] for y in (213, 657, 1094) for x in (77, 577)]
                     for page in range(3, 16)}}
# One step a page, with its number and parts in the upper left corner.
SPLIT = {'homi3', 'quadcopter', 'quadcopter/controller', 'im-possible-too', 'droidbot-jr', 'sambot'}

def papers(image):
    """The paper under the drawing, then the page around it. A part-assembly has a coloured band on white."""
    small = image.convert('RGB').resize((80, 80), Image.NEAREST)
    return max(small.getcolors(6400))[1], small.getpixel((0, 0))

# Two or three steps under one another. Each becomes a window of its own.
ROWS = {'cor3'}

def rows(image, box):
    """Cut a box at the thin empty strips between its steps."""
    x, y, width, height = box
    ink = image.convert('L').crop((x, y, x+width, y+height)).point(lambda v: 255 if v < 225 else 0)
    empty = [ink.crop((0, row, width, row+1)).getbbox() is None for row in range(height)]
    cuts, start = [0], None
    for row, blank in enumerate(empty):
        if blank and start is None: start = row
        elif not blank and start is not None:
            if .2*height < start < .8*height and row-start < 12: cuts.append((start+row)//2)
            start = None
    return [[x, y+top, width, end-top] for top, end in zip(cuts, [*cuts[1:], height])]

def marks(image):
    """Boxes of connected marks on a small copy of the page."""
    small = image.convert('RGB').resize((SMALL, round(SMALL*image.height/image.width)), Image.LANCZOS)
    inks = []
    band, paper = papers(image)
    # Photos fill their page. Only drawings on plain white or cream paper have margins.
    if max(paper) < 250: return None, small.size
    for colour in (band, paper):
        red, green, blue = ImageChops.difference(small, Image.new('RGB', small.size, colour)).split()
        inks.append(ImageChops.lighter(ImageChops.lighter(red, green), blue).point(lambda v: 255 if v > 14 else 0))
    ink = ImageChops.darker(*inks).filter(ImageFilter.MaxFilter(5))
    data, (w, h) = bytearray(ink.tobytes()), small.size
    boxes = []
    for start in range(w*h):
        if not data[start]: continue
        data[start] = 0
        stack, box = [start], [w, h, 0, 0]
        while stack:
            at = stack.pop(); y, x = divmod(at, w)
            box = [min(box[0], x), min(box[1], y), max(box[2], x+1), max(box[3], y+1)]
            for near, ok in ((at-1, x), (at+1, x < w-1), (at-w, y), (at+w, y < h-1)):
                if ok and data[near]:
                    data[near] = 0
                    stack.append(near)
        # The edge of the band is not part of the drawing.
        if box[3]-box[1] < h*.95 or box[2]-box[0] > 10: boxes.append(box)
    return boxes, small.size

def crop(image, split=False, stacked=False):
    boxes, (w, h) = marks(image)
    if not boxes: return None
    # A page number or a web address at the foot is not part of the drawing. A note such as "x2" is.
    foot = lambda x, y, right, end: y > h*.91 and (right-x < 17 or right-x > 4*(end-y))
    kept = [b for b in boxes if not foot(*b)]
    if not kept: return None
    pad, scale = 3, image.width/w
    def around(group):
        x, y = max(0, min(b[0] for b in group)-pad), max(0, min(b[1] for b in group)-pad)
        right, end = min(w, max(b[2] for b in group)+pad), min(h, max(b[3] for b in group)+pad)
        return [round(v*scale) for v in (x, y, right-x, end-y)]
    if split:
        first = min(kept, key=lambda b: b[0]+b[1])
        # The number is small. Its parts list, if any, starts right beside it.
        tag = [b for b in kept if b is first or
               first[2]-2 <= b[0] <= first[2]+10 and b[1] < first[3] and (b[2]-b[0]) < w*.75 and b[3] < h*.6]
        edge = [min(b[0] for b in tag), min(b[1] for b in tag), max(b[2] for b in tag), max(b[3] for b in tag)]
        rest = [b for b in kept if not (b[0] >= edge[0] and b[1] >= edge[1] and b[2] <= edge[2] and b[3] <= edge[3])]
        if first[1] < h*.12 and first[2]-first[0] < w*.98 and first[3]-first[1] < h*.6 and rest:
            paper = '#%02x%02x%02x' % papers(image)[0]
            return dict(boxes=[around(rest)], tag=around(tag), paper=paper)
    x, y = max(0, min(b[0] for b in kept)-pad), max(0, min(b[1] for b in kept)-pad)
    right, end = min(w, max(b[2] for b in kept)+pad), min(h, max(b[3] for b in kept)+pad)
    if (right-x)*(end-y) > .88*w*h: return None
    return dict(boxes=rows(image, around(kept)) if stacked else [around(kept)])

if __name__ == '__main__':
    folder, html = Path(sys.argv[1]), Path(sys.argv[2]).read_text('utf8')
    found = {}
    for part in html.split('<div id="guide-')[1:]:
        guide = part.split('"')[0]
        for step in re.findall(r'<[^>]*class="step[^>]*>', part):
            page = int((re.search(r'data-page="(\d+)"', step) or [0, 0])[1])
            file = folder/guide/f'{page}.webp'
            if not page or not file.is_file(): continue
            image = Image.open(file)
            panels = PANELS.get(guide, {}).get(page)
            view = dict(boxes=panels) if panels else crop(image, guide in SPLIT, guide in ROWS)
            if view: found.setdefault(guide, {})[page] = dict(size=image.size, **view)
    Path(__file__).with_name('crops.json').write_text(json.dumps(found, sort_keys=True).replace('}, ', '},\n ')+'\n', 'utf8')
    print({k: len(v) for k, v in found.items()})

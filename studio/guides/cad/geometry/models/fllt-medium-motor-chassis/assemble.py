"""Regenerate the placements, inventory and teaching views without network access."""
from argparse import ArgumentParser
from collections import Counter
from pathlib import Path
import json
import re
import subprocess
import sys

HERE = Path(__file__).resolve().parent
CC = "https://creativecommons.org/licenses/by-nc-sa/4.0/"
EYES = dict(m=[-.35,-.45,-1], p=[-.35,-.45,1], t=[-.6,-1,.5], a=[.5,-1,-.5],
            f=[-1,-.3,.34], b=[1,-.35,.42], u=[-.48,1,.45], v=[.4,1,-.5])
LABELS = ("EN", "NB", "RU", "DE")
def read(name):
    return (HERE/name).read_text("utf8")
def save(name, value):
    (HERE/name).write_text(value.rstrip()+"\n", encoding="utf8", newline="\n")
def refs(words):
    out = []
    for term in words.split():
        a,*b = map(int,term.split("-"))
        out.extend(range(a,(b[0] if b else a)+1))
    if len(set(out)) != len(out):
        raise ValueError(words)
    return out

def generate():
    cli = ArgumentParser(description=__doc__)
    cli.add_argument("library",type=Path,help="Scratch directory with the pinned ldraw-library.zip")
    cli.add_argument("--cad",type=Path,default=HERE.parents[2],help="Directory containing prepare.py")
    cli.add_argument("--data-only",action="store_true")
    cli.add_argument("--only",help="Limit rendering by filename regular expression")
    args = cli.parse_args()
    cad=args.cad.resolve()
    models=cad/"geometry"/"models"
    sys.path.insert(0,str(models))
    import fieldguide
    from render import stages
    fieldguide.prepare.BUILD=args.library.resolve()
    design=json.loads(read("geometry.json"))
    title,by,url=[design[x] for x in ("title","credit","url")]
    groups={}
    for ref,placement in design["placements"]:
        groups.setdefault(ref,[]).append(placement)
    stem=HERE.name+"-"
    part_ids={row.split()[-1][:-4] for items in groups.values() for row in items}
    names,colors=fieldguide.library(HERE,part_ids,stem)
    titles={part:names[part] for part in sorted(part_ids)}
    ldr=[f"0 {title}", "0 Name: model.ldr", "0 Author: ev3-rbf contributors",
         f"0 // Original design by {by} | {url}", f"0 // Adapted placements and sequence: CC BY-NC-SA 4.0 {CC}",
         "0 // Source Brick refIDs per step below. See SOURCES.md and credits.json."]
    cards=[]
    ordered=[]
    for i,line in enumerate(read("sequence.txt").strip().splitlines(),1):
        selected,view,close,name,*texts=line.split("|")
        assert len(texts)==4 and all(texts)
        new,detail=refs(selected),refs(close)
        if i>1: ldr.append("0 STEP")
        ldr.extend([f"0 // {name} | source refs {selected}","0 // "+texts[0]])
        for ref in new:
            if ref in ordered: raise ValueError(f"Repeated source brick {ref}")
            ordered.append(ref)
            ldr.extend(groups[ref])
        if set(detail)-set(ordered): raise ValueError((i,"unknown reference",detail))
        cards.append(dict(name=name,refs=selected,eye=EYES[view],detail=detail,text=texts))
    assert set(ordered)==set(groups),set(groups)-set(ordered)
    save("model.ldr","\n".join(ldr))
    rows,source,jobs=[],[],[]
    counts=Counter()
    use={}
    def plate(name,eye,indices,start,size):
        jobs.append([name,eye,[rows[k] for k in indices],sum(k<start for k in indices),size])
    for i,(card,(_,fresh)) in enumerate(zip(cards,stages(HERE/"model.ldr"),strict=True),1):
        old=len(rows)
        rows.extend(fresh)
        for ref in refs(card["refs"]):
            source.extend([ref]*len(groups[ref]))
        assert len(source)==len(rows)
        card.update(first=old+1,last=len(rows))
        # The loose motor and both bench rails have not yet joined the main chassis.
        current = range(old,len(rows)) if i in (3,11,13) else range(len(rows))
        plate(f"steps/{i:02}.png",card["eye"],current,old,1240)
        focus=[j for j,ref in enumerate(source) if j>=old or ref in card["detail"]]
        angle=card["eye"].copy()
        if angle[1]<0: angle[1]=.35
        else: angle[1]=-.48
        if i not in (3,11,13) and len(focus)<len(rows):plate(f"steps/{i:02}-detail.png",angle,focus,old,1000)
        for ref in refs(card["refs"]):
            pid,color=design["physical"][str(ref)]
            counts[pid,color]+=1
            use.setdefault((pid,color),Counter())[i]+=1
    for i,label,eye,reference in design["panels"]:
        keep=set(refs(reference))
        select=[j for j,k in enumerate(source) if k in keep]
        assert {source[j] for j in select}==keep and max(select)<cards[i-1]["last"]
        plate(f"steps/{i:02}-{label}.png",EYES[eye],select,0,1100)
        cards[i-1].setdefault("panels",[]).append(label)
    for label,eye in dict(cover=[-.86,-.63,1],front=[-1,-.12,.05],back=[1,-.12,-.05],underside=[-.04,1,.10]).items():
        plate(label+".png",eye,range(len(rows)),0,1440)
    save("steps.json",json.dumps(cards,indent=2,ensure_ascii=False))
    detail=[f"# {title} · {len(ordered)} source pieces","", design["bom_note"],"",
            "| Qty | Part | LDraw | Colour | Step × qty |","|---:|:---|:---|:---|:---|"]
    for (p,c),quantity in sorted(counts.items()):
        steps=", ".join(f"{n} × {k}" for n,k in sorted(use[p,c].items()))
        label=design["special"].get(p,titles.get(p,""))
        assert label
        detail.append(f"| {quantity} | {label} | {p} | {colors[c]} ({c}) | {steps} |")
    save("parts.md","\n".join(detail))
    print(f"{title}: {len(cards)} steps, {len(ordered)} pieces, {len(rows)} LDraw placements, {len(jobs)} views",flush=True)
    if args.data_only:return
    (HERE/"steps").mkdir(exist_ok=True)
    meta=dict(Source=url,Copyright=f"Design: {by}. Reconstruction: ev3-rbf contributors.",
              License=f"Adaptation: CC BY-NC-SA 4.0 {CC} | LDraw parts CC BY 2.0/4.0, see credits.json",
              Description="Converted geometry, new order, detail views and captions. Static assembly only.")
    if args.only:
        jobs=[job for job in jobs if re.fullmatch(args.only,job[0])]
        if not jobs:raise ValueError("No drawings selected")
    subprocess.run(["node",str(models/"fieldplates.cjs"),str(fieldguide.prepare.BUILD/(stem+"cad.json")),str(HERE)],
                   input=json.dumps([meta,jobs]).encode(),check=True)
    for file,*_ in jobs:
        assert b"Source\0"+url.encode() in (HERE/file).read_bytes()

if __name__=="__main__":
    generate()
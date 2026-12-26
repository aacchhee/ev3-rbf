"""Render Jerry Nicholls' attributed PDF plates for the offline guides.
Requires pypdfium2 and Pillow. This is separate from CAD rendering.
"""
import hashlib
from pathlib import Path
import sys
from PIL import Image, PngImagePlugin
import pypdfium2 as pdf

LICENCE='https://creativecommons.org/licenses/by-nc-sa/4.0/'
SOURCES={
'Scann3r.pdf':('2eafa8f41d13931515ee65ca0c3304ceaef2bfdb6be4a1dac01388a4ec7f535b',71),
'Braill3-Mk2.pdf':('091826714525f395a3be989d25d331d449e70e335e82e81201394ad935d74ed5',139)
}
def plates(source,destination):
    sha,total=SOURCES[source.name]
    if hashlib.sha256(source.read_bytes()).hexdigest()!=sha:
        raise ValueError('Use the cited edition of the instructions')
    doc=pdf.PdfDocument(str(source))
    assert len(doc)==total
    destination.mkdir(exist_ok=True,parents=True)
    for n,page in enumerate(doc,1):
        meta=PngImagePlugin.PngInfo()
        meta.add_text('Source','https://jander.me.uk/LEGO/resources/'+source.name)
        meta.add_text('Description',f'{source.name} page {n}. Rasterized and palette reduced by ev3-rbf contributors.')
        meta.add_text('Copyright','Original instructions by Jerry Nicholls. Adaptation by ev3-rbf contributors.')
        meta.add_text('License','CC BY-NC-SA 4.0 '+LICENCE)
        image=page.render(scale=1728/page.get_width()).to_pil().convert('RGB')
        image=image.quantize(colors=256,method=Image.Quantize.FASTOCTREE,dither=Image.Dither.NONE)
        image.save(destination/f'{n:03d}.png',pnginfo=meta)
        print(n,end=' ',flush=True)
        page.close()
    doc.close()
if __name__=='__main__':
    plates(Path(sys.argv[1]),Path(sys.argv[2]))

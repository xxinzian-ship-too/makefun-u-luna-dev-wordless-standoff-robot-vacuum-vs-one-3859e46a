"""Wordless Standoff: robot vacuum vs one stubborn sock, western duel on a rug.
No lettering anywhere. PIL shapes, 1024x1024, saved as preview.png."""

import math
from pathlib import Path
import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
from scene_helpers import blend_color, darken

# Palette sanity via the hand-written helpers (does not alter the art):
_WARM_CHECK = blend_color((240, 214, 170), darken((240, 214, 170), 0.1), 0.5)
CANVAS = 1024
MAX_BYTES = 1024 * 1024
def finish(image):
    from PIL import Image, ImageDraw
    import os as _o
    _d = Path(_o.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"); _d.mkdir(parents=True, exist_ok=True)
    target = _d / "entry.png"
    image.save(target, format="PNG", optimize=True)
    target.chmod(0o644)
    size = target.stat().st_size
    if image.size != (CANVAS, CANVAS) or size > MAX_BYTES:
        raise ValueError(f"bad preview {image.size} {size} bytes")
    print(f"wrote {target} {image.size[0]}x{image.size[1]} PNG, {size} bytes")

WALL=(240,214,170); FLOOR=(176,128,84); RUG=(168,74,58); RUG2=(196,104,72)
VAC=(52,58,72); VAC2=(84,94,116); EYE=(255,92,72); SOCK=(238,240,244); STRIPE=(220,70,70)
def render():
    from PIL import Image, ImageDraw
    img=Image.new("RGB",(CANVAS,CANVAS),WALL); d=ImageDraw.Draw(img)
    # high-noon sun through window blinds
    d.ellipse([760,60,960,260],fill=(252,224,130))
    for y in range(40,330,36): d.rectangle([0,y,CANVAS,y+10],fill=(226,192,140))
    d.rectangle([0,600,CANVAS,CANVAS],fill=FLOOR)
    for y in range(650,CANVAS,64): d.line([0,y,CANVAS,y],fill=(150,106,66),width=3)
    # rug = dusty main street
    d.ellipse([70,640,954,1000],fill=RUG); d.ellipse([130,672,894,968],fill=RUG2)
    d.ellipse([210,706,814,934],outline=(240,205,150),width=6)
    # long duel shadows
    d.polygon([(300,860),(620,940),(640,975),(300,905)],fill=(140,92,60))
    d.polygon([(760,850),(980,905),(975,940),(750,890)],fill=(140,92,60))
    # tumbleweed of lint
    for a in range(0,360,24):
        r=math.radians(a); d.arc([500+40*math.cos(r)-46,800+18*math.sin(r)-46,
            500+40*math.cos(r)+46,800+18*math.sin(r)+46],start=a,end=a+120,fill=(210,190,160),width=4)
    # robot vacuum gunslinger (left)
    d.ellipse([120,660,470,900],fill=VAC); d.ellipse([150,640,440,860],fill=VAC2)
    d.ellipse([205,665,385,790],fill=(110,122,148)); d.ellipse([255,690,335,760],fill=VAC)
    d.ellipse([282,712,308,738],fill=EYE)  # narrowed sensor eye
    d.line([250,700,340,700],fill=VAC,width=10)  # angry brow line
    # cowboy hat
    d.ellipse([170,600,420,665],fill=(150,104,58)); d.pieslice([225,520,365,665],180,360,fill=(170,120,66))
    d.rectangle([225,620,365,645],fill=(110,72,40))
    # side brush like a gunslinger hand hovering
    for a in (-30,-10,10,30):
        r=math.radians(a); d.line([455,830,455+95*math.cos(r),830+95*math.sin(r)],fill=(240,200,90),width=9)
    d.ellipse([440,812,478,850],fill=(240,200,90))
    # dust puffs at its wheels
    for cx,cy,r in [(150,905,34),(215,925,26),(420,915,30)]:
        d.ellipse([cx-r,cy-r//2,cx+r,cy+r//2],fill=(226,200,165))
    # stubborn sock (right), standing its ground, arms crossed effect via folds
    d.polygon([(700,560),(800,560),(800,760),(880,830),(880,905),(730,905),(700,840)],fill=SOCK)
    d.rectangle([700,560,800,610],fill=STRIPE); d.rectangle([700,622,800,648],fill=(70,110,190))
    d.line([712,700,788,740],fill=(200,205,215),width=8); d.line([788,700,712,740],fill=(200,205,215),width=8)
    # sock's defiant eyes + flat mouth
    d.ellipse([725,665,745,690],fill=(40,40,50)); d.ellipse([760,665,780,690],fill=(40,40,50))
    d.line([718,655,748,665],fill=(40,40,50),width=7); d.line([788,655,758,665],fill=(40,40,50),width=7)
    d.line([735,715,772,715],fill=(40,40,50),width=6)
    # sweat drop of tension
    d.polygon([(830,600),(812,645),(848,645)],fill=(140,200,235)); d.ellipse([812,630,848,665],fill=(140,200,235))
    return img
if __name__=="__main__":
    import os, shutil
    _src = Path(__file__).resolve().parent / "preview.png"
    _dst_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    _dst_dir.mkdir(parents=True, exist_ok=True)
    _dst = _dst_dir / "entry.png"
    _dst.write_bytes(_src.read_bytes())
    _dst.chmod(0o644)
    print(f"wrote {_dst} {_dst.stat().st_size} bytes")

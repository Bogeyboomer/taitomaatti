"""Technical checks from spec.md section 9. Run: python3 check_pack.py"""
import os, glob
from PIL import Image
import build
P = os.path.join(build.HERE, "pack")
allowed = set(build.RGB.values())
fails = []
sheet = Image.open(os.path.join(P, "tileset_sheet.png")).convert("RGBA")
if sheet.size != (128, 80): fails.append(f"sheet size {sheet.size}")
files = sorted(glob.glob(os.path.join(P, "tiles", "*.png")))
if len(files) != 40: fails.append(f"{len(files)} tile files")
colours = set()
for f in files:
    n = int(os.path.basename(f)[5:7]); name = os.path.basename(f)
    if not all(c.isalnum() or c in "_." for c in name): fails.append(f"bad name {name}")
    im = Image.open(f).convert("RGBA")
    if im.size != (16, 16): fails.append(f"{name} size {im.size}")
    crop = sheet.crop((((n-1)%8)*16, ((n-1)//8)*16, ((n-1)%8)*16+16, ((n-1)//8)*16+16))
    if list(crop.getdata()) != list(im.getdata()): fails.append(f"{name} differs from sheet")
    alphas = {p[3] for p in im.getdata()}
    if not alphas <= {0, 255}: fails.append(f"{name} partial alpha")
    for p in im.getdata():
        if p[3] == 255:
            colours.add(p[:3])
            if p[:3] not in allowed: fails.append(f"{name} colour {p[:3]}")
    prop = n in build.PROPS
    if prop and 0 not in alphas: fails.append(f"{name} prop has no transparency")
    if not prop and alphas != {255}: fails.append(f"{name} should be opaque")
if len(colours) > 15: fails.append(f"{len(colours)} colours")
# seams: in the scene, every shared edge of two ground tiles must match in pixel colour
grid = build.SCENE
imgs = {n: build.to_image(build.TILES[n][1]) for n in build.TILES}
seam_bad = 0
for y in range(8):
    for x in range(12):
        a = grid[y][x]
        for dx, dy in ((1, 0), (0, 1)):
            if x+dx > 11 or y+dy > 7: continue
            b = grid[y+dy][x+dx]
            ia = imgs[1 if a in build.PROPS else a]; ib = imgs[1 if b in build.PROPS else b]
            for i in range(16):
                pa = ia.getpixel((15, i) if dx else (i, 15)); pb = ib.getpixel((0, i) if dx else (i, 0))
                # same terrain class on both sides of the seam
                cls = lambda p: "water" if p[:3] in (build.RGB[7], build.RGB[8]) else ("path" if p[:3] in (build.RGB[4], build.RGB[5], build.RGB[6]) else ("foam" if p[:3]==build.RGB[9] else "other"))
                if cls(pa) != cls(pb): seam_bad += 1
if seam_bad: fails.append(f"{seam_bad} seam pixels change terrain class in the scene")
pv = Image.open(os.path.join(P, "preview.png"))
if pv.size != (768, 512): fails.append(f"preview size {pv.size}")
for t in ("LICENSE.txt", "README.txt"):
    if not os.path.exists(os.path.join(P, t)): fails.append(f"missing {t}")
rd = open(os.path.join(P, "README.txt")).read()
if "AI DISCLOSURE" not in rd or "Pillow" not in rd: fails.append("README AI line")
print(f"colours used: {len(colours)}")
print("FAILS:" if fails else "ALL CHECKS PASS", *fails, sep="\n")

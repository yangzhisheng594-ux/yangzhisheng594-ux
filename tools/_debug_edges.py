from PIL import Image, ImageOps, ImageFilter
src = r"D:\Pictures\本地保存\志五的头像.jpg"
im = Image.open(src).convert("RGB")
mask = im.convert("L").point(lambda p: 255 if p < 244 else 0)
bb = mask.getbbox()
print("size", im.size, "bbox", bb)
g = ImageOps.autocontrast(ImageOps.grayscale(im.crop(bb) if bb else im))
e = g.filter(ImageFilter.FIND_EDGES)
print("edge extrema", e.getextrema())
e2 = ImageOps.autocontrast(e, cutoff=1)
print("edge2 extrema", e2.getextrema())
w, h = 60, int(60 * e2.height / e2.width / 2.15)
sm = e2.resize((w, h), Image.LANCZOS)
print("resized extrema", sm.getextrema())
vals = list(sm.getdata())
print("mean", sum(vals) / len(vals), "max", max(vals))
for thr in (10, 20, 40, 60):
    print("thr", thr, "count>", sum(1 for v in vals if v > thr))

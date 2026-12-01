"""Reel ALEXMAR "HOT SALE · Esto es lo que te espera" (productos, sin audio, con subtítulos).
Uso: python build_productos.py <dir con v*.mp4 y p*.jpg> <salida.mp4>"""
import os, sys, subprocess
from PIL import Image, ImageDraw, ImageFont, ImageFilter
SRC, OUT = sys.argv[1], sys.argv[2]
D = os.path.dirname(os.path.abspath(__file__)); R = os.path.join(D, "..", "..", "plantillas")
ANTON = f"{R}/fonts/Anton.ttf"; M9 = f"{R}/fonts/Mont900.ttf"; M7 = f"{R}/fonts/Mont700.ttf"
TERRA = (217, 119, 87); LIGHT = (240, 165, 126); CREAM = (245, 240, 232); HOT = (232, 84, 46)
W, H, BAR = 1080, 1920, 250
LOGO = Image.open(f"{R}/assets/logo_alexmar_sticker.png").convert("RGBA"); LOGO = LOGO.crop(LOGO.getbbox())
TMP = os.path.join(os.path.dirname(os.path.abspath(OUT)), "_prod"); os.makedirs(TMP, exist_ok=True)
XF = 0.25; END = 3.8

# (fuente, inicio, duración, título, subtítulo)
SEG = [("v165916", 0.0, 3.0, None, None),                                             # gancho: luces encendidas
       ("p5", 0, 3.4, "BOMBILLOS LED SCORPIONS", "Hasta 40.000 lúmenes · H4, H7, H11 y más"),
       ("v165833", 0.5, 3.6, "PANTALLAS PIONEER", "CarPlay · Android Auto · GPS · Cámara"),
       ("v165808", 2.9, 2.8, "REPRODUCTOR 6307PRO", "Bluetooth · USB carga rápida · 50W x4"),
       ("v165916", 6.0, 3.6, "LUCES LED PARA CAMIONES", "Stops · Cruces · Barras · Plafones"),
       ("v165958", 0.0, 2.6, "ANTENAS VERTECH", "Para tu camión o camioneta"),
       ("v165947", 5.0, 2.2, None, None),
       ("v165720", 7.0, 3.8, "ALFOMBRAS TIPO BANDEJA", "Con el logo de tu marca")]


def shadow(im, blur=10, op=200, off=(0, 4)):
    pad = blur * 3; base = Image.new("RGBA", (im.width + pad * 2, im.height + pad * 2), (0, 0, 0, 0))
    a = im.split()[3].point(lambda v: v * op // 255); blk = Image.new("RGBA", im.size, (0, 0, 0, 255)); blk.putalpha(a)
    sh = Image.new("RGBA", base.size, (0, 0, 0, 0)); sh.paste(blk, (pad + off[0], pad + off[1]), blk)
    sh = sh.filter(ImageFilter.GaussianBlur(blur)); base.alpha_composite(sh); base.alpha_composite(im, (pad, pad)); return base, pad


def text(cv, cx, y, s, font, fill, sp=0, sh=True, op=200):
    dr = ImageDraw.Draw(cv); w = sum(dr.textlength(c, font=font) for c in s) + sp * (len(s) - 1)
    lay = Image.new("RGBA", (int(w) + 40, int(font.size * 1.6)), (0, 0, 0, 0)); ld = ImageDraw.Draw(lay); xx = 20
    for c in s: ld.text((xx, 10), c, font=font, fill=fill + (255,)); xx += ld.textlength(c, font=font) + sp
    lay = lay.crop(lay.getbbox()); p = 0
    if sh: lay, p = shadow(lay, 10, op)
    cv.alpha_composite(lay, (int(cx - lay.width // 2), int(y - p))); return y + lay.height - 2 * p


def blank(): return Image.new("RGBA", (W, H), (0, 0, 0, 0))


# barras con la marca grande + sello HOT SALE
cv = blank(); dr = ImageDraw.Draw(cv)
dr.rectangle((0, 0, W, BAR), fill=(0, 0, 0, 255)); dr.rectangle((0, H - BAR, W, H), fill=(0, 0, 0, 255))
dr.rectangle((0, BAR - 6, W, BAR), fill=TERRA + (255,)); dr.rectangle((0, H - BAR, W, H - BAR + 6), fill=TERRA + (255,))
lw = 230; lg = LOGO.resize((lw, int(LOGO.height * lw / LOGO.width)), Image.LANCZOS)
lg, p = shadow(lg, 10, 200); cv.alpha_composite(lg, (40 - p, (BAR - 6 - (lg.height - 2 * p)) // 2 - p))
fa = ImageFont.truetype(ANTON, 118); dr = ImageDraw.Draw(cv); bb = dr.textbbox((0, 0), "ALEXMAR", font=fa)
x0 = 40 + lw + 34; dr.text((x0, (BAR - 6 - (bb[3] - bb[1])) // 2 - bb[1] - 10), "ALEXMAR", font=fa, fill=TERRA)
dr.text((x0 + 4, BAR - 58), "AUTOPERIQUITOS Y ROTULADOS", font=ImageFont.truetype(M9, 22), fill=LIGHT)
fp = ImageFont.truetype(ANTON, 100); s_ = "0416-676 83 93"; bb = dr.textbbox((0, 0), s_, font=fp)
dr.text(((W - (bb[2] - bb[0])) // 2 - bb[0], H - BAR + 34 - bb[1]), s_, font=fp, fill=CREAM)
fl = ImageFont.truetype(M9, 30); s_ = "TOVAR  ·  PUEBLO LLANO  ·  @autoalexmar_car"
dr.text(((W - dr.textlength(s_, font=fl)) // 2, H - 78), s_, font=fl, fill=LIGHT)
t = Image.new("RGBA", (1500, 420), (0, 0, 0, 0)); ImageDraw.Draw(t).text((20, 0), "ALEXMAR", font=ImageFont.truetype(ANTON, 320), fill=(255, 255, 255, 18))
t = t.rotate(58, expand=True, resample=Image.BICUBIC); cv.alpha_composite(t, ((W - t.width) // 2, (H - t.height) // 2))
fs1 = ImageFont.truetype(ANTON, 58); fs2 = ImageFont.truetype(M9, 24); dr = ImageDraw.Draw(cv)
sw = max(dr.textlength("HOT SALE", font=fs1), dr.textlength("4 Y 5 DE DICIEMBRE", font=fs2)) + 56
sx, sy = W - 30 - sw, BAR + 26
dr.rounded_rectangle((sx, sy, sx + sw, sy + 122), radius=22, fill=HOT + (240,))
dr.text((sx + (sw - dr.textlength("HOT SALE", font=fs1)) / 2, sy + 4), "HOT SALE", font=fs1, fill=CREAM)
dr.text((sx + (sw - dr.textlength("4 Y 5 DE DICIEMBRE", font=fs2)) / 2, sy + 84), "4 Y 5 DE DICIEMBRE", font=fs2, fill=(20, 20, 20))
cv.save(f"{TMP}/bars.png")


def band(cv, y0, y1):
    g = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(g); pad = 60
    for yy in range(y0 - pad, y1 + pad):
        e = min(1, (yy - (y0 - pad)) / pad, ((y1 + pad) - yy) / pad); d.line((0, yy, W, yy), fill=(8, 8, 8, int(185 * max(0, e))))
    cv.alpha_composite(g)


def product(name, big, sub, y=1180, size=124):
    cv = blank(); fb = ImageFont.truetype(ANTON, size); dr = ImageDraw.Draw(cv)
    while dr.textlength(big, font=fb) + 4 * len(big) > W - 110: size -= 4; fb = ImageFont.truetype(ANTON, size)
    band(cv, y - 10, y + 360)
    fp_ = ImageFont.truetype(M9, 32); pw = dr.textlength("PRECIO ESPECIAL HOT SALE", font=fp_) + 60
    ImageDraw.Draw(cv).rounded_rectangle(((W - pw) / 2, y, (W + pw) / 2, y + 58), radius=29, fill=HOT + (255,))
    ImageDraw.Draw(cv).text(((W - pw) / 2 + 30, y + 10), "PRECIO ESPECIAL HOT SALE", font=fp_, fill=CREAM)
    yy = text(cv, W // 2, y + 84, big, fb, CREAM, sp=4, op=230) + 18
    ImageDraw.Draw(cv).rectangle((W // 2 - 60, yy, W // 2 + 60, yy + 6), fill=TERRA + (255,)); yy += 26
    text(cv, W // 2, yy, sub, ImageFont.truetype(M9, 38), LIGHT, sp=1, op=230)
    cv.save(f"{TMP}/{name}.png")


def hook(name):
    cv = blank(); band(cv, 1050, 1530); y = 1060
    y = text(cv, W // 2, y, "VIERNES 4 Y SÁBADO 5 DE DICIEMBRE", ImageFont.truetype(M9, 36), LIGHT, sp=4, op=230) + 10
    y = text(cv, W // 2, y, "HOT SALE", ImageFont.truetype(ANTON, 240), HOT, sp=8, op=240) + 10
    text(cv, W // 2, y, "ESTO ES LO QUE TE ESPERA", ImageFont.truetype(ANTON, 96), CREAM, sp=3, op=230)
    cv.save(f"{TMP}/{name}.png")


hook("hook")
for i, (_, _, _, big, sub) in enumerate(SEG):
    if big: product(f"t{i}", big, sub)

# cierre
cv = Image.new("RGBA", (W, H), (10, 10, 10, 255)); dr = ImageDraw.Draw(cv)
lw = 520; lg = LOGO.resize((lw, int(LOGO.height * lw / LOGO.width)), Image.LANCZOS); lg, p = shadow(lg, 18, 210)
cv.alpha_composite(lg, ((W - lg.width) // 2, 150 - p)); y = 150 + int(LOGO.height * lw / LOGO.width) + 40
y = text(cv, W // 2, y, "AUTOPERIQUITOS  Y  ROTULADOS", ImageFont.truetype(M9, 38), CREAM, sp=8) + 10
y = text(cv, W // 2, y, "ALEXMAR", ImageFont.truetype(ANTON, 210), TERRA, sp=12) + 34
fb1 = ImageFont.truetype(ANTON, 120); bw = dr.textlength("HOT SALE", font=fb1) + 120
ImageDraw.Draw(cv).rounded_rectangle(((W - bw) / 2, y, (W + bw) / 2, y + 170), radius=34, fill=HOT + (255,))
text(cv, W // 2, y + 14, "HOT SALE", fb1, CREAM, sp=6); y += 200
y = text(cv, W // 2, y, "VIERNES 4 Y SÁBADO 5 DE DICIEMBRE", ImageFont.truetype(M9, 44), LIGHT, sp=2) + 34
y = text(cv, W // 2, y, "0416-676 83 93", ImageFont.truetype(ANTON, 120), CREAM, sp=4) + 26
y = text(cv, W // 2, y, "Sede Pueblo Llano", ImageFont.truetype(M9, 46), CREAM) + 12
y = text(cv, W // 2, y, "C-9, sector La Curva de Los Luises", ImageFont.truetype(M7, 40), CREAM) + 14
text(cv, W // 2, y, "@autoalexmar_car", ImageFont.truetype(M9, 40), LIGHT)
cv.convert("RGB").save(f"{TMP}/end.png")

# 1) segmentos
durs = []
for i, (c, ss, d, _, _) in enumerate(SEG):
    out = f"{TMP}/s{i}.mp4"
    if c.startswith("p"):
        n = int(d * 30)
        subprocess.check_call(["ffmpeg", "-v", "error", "-y", "-loop", "1", "-t", str(d), "-i", f"{SRC}/{c}.jpg", "-vf",
                               f"scale=2160:3840:force_original_aspect_ratio=increase,crop=2160:3840,zoompan=z='1.0+0.0016*on':d=1:x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':s=1080x1920:fps=30,setsar=1",
                               "-frames:v", str(n), "-c:v", "libx264", "-crf", "15", "-preset", "fast", out])
    else:
        vf = "scale=1080:1920:force_original_aspect_ratio=increase:flags=lanczos,crop=1080:1920,unsharp=5:5:0.5,fps=30,setsar=1"
        subprocess.check_call(["ffmpeg", "-v", "error", "-y", "-ss", str(ss), "-t", str(d), "-i", f"{SRC}/{c}.mp4", "-an", "-vf", vf,
                               "-c:v", "libx264", "-crf", "15", "-preset", "fast", out])
    durs.append(float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", out])))

# 2) cadena de fundidos
TR = ["fadewhite", "slideleft", "smoothup", "slideleft", "circleopen", "fade", "slideleft"]
inp = []; fc = []
for i in range(len(SEG)): inp += ["-i", f"{TMP}/s{i}.mp4"]
starts = [0.0]; off = durs[0] - XF; prev = "0:v"
for i in range(1, len(SEG)):
    fc.append(f"[{prev}][{i}:v]xfade=transition={TR[i - 1]}:duration={XF}:offset={off:.3f}[x{i}]"); prev = f"x{i}"
    starts.append(off); off += durs[i] - XF
MAIN = off + XF
subprocess.check_call(["ffmpeg", "-v", "error", "-y", *inp, "-filter_complex", ";".join(fc), "-map", f"[{prev}]",
                       "-c:v", "libx264", "-crf", "15", "-preset", "fast", f"{TMP}/chain.mp4"])

# 3) color + barras + subtítulos + cierre
s = starts + [MAIN]
ovl = [("hook", 0.1, s[1])]
for i, (_, _, _, big, _) in enumerate(SEG):
    if big:
        j = i + 1
        while j < len(SEG) and not SEG[j][3]: j += 1
        ovl.append((f"t{i}", s[i] + XF + 0.05, s[j]))
inputs = ["-i", f"{TMP}/chain.mp4", "-loop", "1", "-t", f"{MAIN:.2f}", "-i", f"{TMP}/bars.png"]
for n, _, _ in ovl: inputs += ["-loop", "1", "-t", f"{MAIN:.2f}", "-i", f"{TMP}/{n}.png"]
inputs += ["-loop", "1", "-t", f"{END}", "-i", f"{TMP}/end.png"]
fc = ["[0:v]eq=contrast=1.06:saturation=1.10:gamma=0.98,vignette=PI/5,format=rgba[g]", "[g][1:v]overlay=0:0[b0]"]
last = "b0"
for k, (n, a, b) in enumerate(ovl):
    d = b - a
    fc.append(f"[{k + 2}:v]format=rgba,trim=0:{d:.2f},fade=in:st=0:d=0.15:alpha=1,fade=out:st={max(0.1, d - 0.15):.2f}:d=0.15:alpha=1,setpts=PTS-STARTPTS+{a:.2f}/TB[o{k}]")
    fc.append(f"[{last}][o{k}]overlay=0:0:eof_action=pass[b{k + 1}]"); last = f"b{k + 1}"
e = len(ovl) + 2
fc.append(f"[{last}]trim=0:{MAIN:.2f},setpts=PTS-STARTPTS,fps=30,format=yuv420p,settb=1/30[m]")
fc.append(f"[{e}:v]scale=1080:1920,fps=30,format=yuv420p,settb=1/30[en]")
fc.append(f"[m][en]xfade=transition=fadeblack:duration=0.4:offset={MAIN - 0.4:.2f},format=yuv420p[v]")
tot = MAIN - 0.4 + END
subprocess.check_call(["ffmpeg", "-v", "error", "-y", *inputs, "-f", "lavfi", "-t", f"{tot:.2f}", "-i", "anullsrc=r=44100:cl=stereo",
                       "-filter_complex", ";".join(fc), "-map", "[v]", "-map", f"{e + 1}:a",
                       "-c:v", "libx264", "-crf", "20", "-preset", "medium", "-maxrate", "12M", "-bufsize", "24M", "-c:a", "aac", "-shortest",
                       "-pix_fmt", "yuv420p", "-movflags", "+faststart", OUT])
print("ok", OUT, "dur≈", round(tot, 2))

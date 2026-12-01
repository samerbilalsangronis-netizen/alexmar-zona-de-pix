"""Historias del miércoles 2-dic (Hot Sale): producto estrella y encuesta. Uso: python historias_mie.py <dir fotos> <dir salida>"""
import sys, os, importlib.util, subprocess
from PIL import Image, ImageDraw, ImageFont
SRC, OUTD = sys.argv[1], sys.argv[2]
D = os.path.dirname(os.path.abspath(__file__)); R = os.path.join(D, "..", "..", "plantillas")
ANTON = f"{R}/fonts/Anton.ttf"; M9 = f"{R}/fonts/Mont900.ttf"
TERRA = (217, 119, 87); LIGHT = (240, 165, 126); CREAM = (245, 240, 232); HOT = (232, 84, 46)
W, H, BAR = 1080, 1920, 250
BARS = Image.open(os.path.join(os.path.dirname(os.path.abspath(OUTD)), "_prod", "bars.png")).convert("RGBA")
def fit(p, w, h, cy=0.5):
    im = Image.open(p).convert("RGB"); s = max(w / im.width, h / im.height)
    im = im.resize((int(im.width * s) + 1, int(im.height * s) + 1), Image.LANCZOS)
    x = (im.width - w) // 2; y = int((im.height - h) * cy); return im.crop((x, y, x + w, y + h))
def tc(d, y, s, f, fill, stroke=4):
    w = d.textlength(s, font=f); d.text(((W - w) / 2, y), s, font=f, fill=fill, stroke_width=stroke, stroke_fill=(15, 15, 15))
def band(cv, y0, y1, a=190):
    g = Image.new("RGBA", (W, H)); d = ImageDraw.Draw(g); pad = 60
    for yy in range(y0 - pad, y1 + pad):
        e = min(1, (yy - (y0 - pad)) / pad, ((y1 + pad) - yy) / pad); d.line((0, yy, W, yy), fill=(8, 8, 8, int(a * max(0, e))))
    cv.alpha_composite(g)
# 1) producto estrella 12:30 pm
cv = fit(f"{SRC}/p5.jpg", W, H).convert("RGBA"); band(cv, 1080, 1560); cv.alpha_composite(BARS); d = ImageDraw.Draw(cv)
fp = ImageFont.truetype(M9, 34); s = "PRODUCTO ESTRELLA DEL HOT SALE"; pw = d.textlength(s, font=fp) + 60
d.rounded_rectangle(((W - pw) / 2, 1090, (W + pw) / 2, 1152), radius=31, fill=HOT); d.text(((W - pw) / 2 + 30, 1100), s, font=fp, fill=CREAM)
tc(d, 1175, "BOMBILLOS LED", ImageFont.truetype(ANTON, 150), CREAM); tc(d, 1350, "SCORPIONS", ImageFont.truetype(ANTON, 120), TERRA)
tc(d, 1500, "Viernes 4 y sábado 5 · Sede Pueblo Llano", ImageFont.truetype(M9, 38), LIGHT, 3)
cv.convert("RGB").save(f"{OUTD}/mie_1230_bombillos_scorpions.jpg", quality=93)
# 2) encuesta 7:30 pm
cv = Image.new("RGBA", (W, H), (14, 14, 14, 255))
tiles = [("p4", "LUCES LED"), ("p5", "BOMBILLOS"), ("p2", "PANTALLAS"), ("p6", "ALFOMBRAS")]
tw, th, gap, top = 525, 495, 10, 645
for i, (p, lab) in enumerate(tiles):
    x = 10 + (i % 2) * (tw + gap); y = top + (i // 2) * (th + gap); cv.paste(fit(f"{SRC}/{p}.jpg", tw, th), (x, y))
    d = ImageDraw.Draw(cv); f = ImageFont.truetype(M9, 34); lw = d.textlength(lab, font=f) + 44
    d.rounded_rectangle((x + (tw - lw) / 2, y + th - 76, x + (tw + lw) / 2, y + th - 20), radius=28, fill=TERRA); d.text((x + (tw - lw) / 2 + 22, y + th - 68), lab, font=f, fill=(20, 20, 20))
cv.alpha_composite(BARS); d = ImageDraw.Draw(cv)
tc(d, 418, "¿QUÉ LE COMPRAS", ImageFont.truetype(ANTON, 92), CREAM); tc(d, 520, "A TU CARRO EN EL HOT SALE?", ImageFont.truetype(ANTON, 66), HOT)
cv.convert("RGB").save(f"{OUTD}/mie_1930_encuesta_que_compras.jpg", quality=93)
for n in ["mie_1230_bombillos_scorpions", "mie_1930_encuesta_que_compras"]:
    subprocess.check_call(["ffmpeg", "-v", "error", "-y", "-loop", "1", "-i", f"{OUTD}/{n}.jpg", "-f", "lavfi", "-i", "anullsrc=r=44100:cl=stereo", "-t", "12",
        "-vf", "scale=2160:3840,zoompan=z='min(1+0.0004*on,1.10)':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s=1080x1920:fps=30,format=yuv420p",
        "-c:v", "libx264", "-crf", "21", "-c:a", "aac", "-shortest", "-movflags", "+faststart", f"{OUTD}/{n}_video_sin_audio.mp4"])
print("ok")

"""Carrusel jueves 3-dic "Ofertas del HOT SALE" (1080x1350, sin precios). Uso: python carrusel_jueves.py <dir fotos p1..p6> <dir salida>"""
import sys, os
from PIL import Image, ImageDraw, ImageFont, ImageFilter
SRC, OUTD = sys.argv[1], sys.argv[2]; os.makedirs(OUTD, exist_ok=True)
D = os.path.dirname(os.path.abspath(__file__)); R = os.path.join(D, "..", "..", "plantillas")
ANTON = f"{R}/fonts/Anton.ttf"; M9 = f"{R}/fonts/Mont900.ttf"; M7 = f"{R}/fonts/Mont700.ttf"
TERRA = (217, 119, 87); LIGHT = (240, 165, 126); CREAM = (245, 240, 232); HOT = (232, 84, 46); BK = (14, 14, 14)
W, H, TOP, BOT = 1080, 1350, 170, 120
LOGO = Image.open(f"{R}/assets/logo_alexmar_sticker.png").convert("RGBA"); LOGO = LOGO.crop(LOGO.getbbox())
F = lambda f, s: ImageFont.truetype(f, s)


def fit(p, w, h, cy=0.5):
    im = Image.open(p).convert("RGB"); s = max(w / im.width, h / im.height)
    im = im.resize((int(im.width * s) + 1, int(im.height * s) + 1), Image.LANCZOS)
    x = (im.width - w) // 2; y = int((im.height - h) * cy); return im.crop((x, y, x + w, y + h))


def tc(d, y, s, f, fill, stroke=3):
    w = d.textlength(s, font=f); d.text(((W - w) / 2, y), s, font=f, fill=fill, stroke_width=stroke, stroke_fill=BK)


def band(cv, y0, y1, a=200):
    g = Image.new("RGBA", (W, H)); d = ImageDraw.Draw(g); pad = 50
    for yy in range(max(0, y0 - pad), min(H, y1 + pad)):
        e = min(1, (yy - (y0 - pad)) / pad, ((y1 + pad) - yy) / pad); d.line((0, yy, W, yy), fill=BK + (int(a * max(0, e)),))
    cv.alpha_composite(g)


def bars(cv, n=None):
    d = ImageDraw.Draw(cv)
    d.rectangle((0, 0, W, TOP), fill=BK); d.rectangle((0, TOP - 5, W, TOP), fill=TERRA)
    d.rectangle((0, H - BOT, W, H), fill=BK); d.rectangle((0, H - BOT, W, H - BOT + 5), fill=TERRA)
    lw = 160; lg = LOGO.resize((lw, int(LOGO.height * lw / LOGO.width)), Image.LANCZOS); cv.alpha_composite(lg, (30, (TOP - lg.height) // 2))
    d = ImageDraw.Draw(cv); fa = F(ANTON, 92); d.text((30 + lw + 26, 10), "ALEXMAR", font=fa, fill=TERRA)
    d.text((30 + lw + 30, TOP - 48), "AUTOPERIQUITOS Y ROTULADOS", font=F(M9, 20), fill=LIGHT)
    # sello
    s1, s2 = F(ANTON, 50), F(M9, 20); sw = max(d.textlength("HOT SALE", font=s1), d.textlength("4 Y 5 DE DICIEMBRE", font=s2)) + 44
    sx = W - 26 - sw; d.rounded_rectangle((sx, 26, sx + sw, TOP - 26), radius=18, fill=HOT)
    d.text((sx + (sw - d.textlength("HOT SALE", font=s1)) / 2, 28), "HOT SALE", font=s1, fill=CREAM)
    d.text((sx + (sw - d.textlength("4 Y 5 DE DICIEMBRE", font=s2)) / 2, TOP - 58), "4 Y 5 DE DICIEMBRE", font=s2, fill=(20, 20, 20))
    fp = F(ANTON, 62); s = "0416-676 83 93"; d.text(((W - d.textlength(s, font=fp)) / 2 - (60 if n else 0), H - BOT + 14), s, font=fp, fill=CREAM)
    s = "TOVAR · PUEBLO LLANO · @autoalexmar_car"; f = F(M9, 22); d.text(((W - d.textlength(s, font=f)) / 2, H - 34), s, font=f, fill=LIGHT)
    if n: f = F(M9, 26); d.text((W - 110, H - BOT + 30), n, font=f, fill=LIGHT)
    # marca de agua
    t = Image.new("RGBA", (1300, 360)); ImageDraw.Draw(t).text((10, 0), "ALEXMAR", font=F(ANTON, 260), fill=(255, 255, 255, 16))
    t = t.rotate(52, expand=True, resample=Image.BICUBIC); cv.alpha_composite(t, ((W - t.width) // 2, (H - t.height) // 2))


PROD = [("p5", "BOMBILLOS LED", "SCORPIONS", "Hasta 40.000 lúmenes · H4, H7, H11 y más", 0.45),
        ("p2", "PANTALLA PIONEER 7\"", "DAH-A708", "CarPlay · Android Auto · GPS · Cámara de retroceso", 0.5),
        ("p1", "REPRODUCTOR", "6307PRO", "Bluetooth · USB carga rápida · 50W x4", 0.5),
        ("p4", "LUCES LED", "PARA CAMIONES", "Stops · Cruces · Barras · Plafones", 0.5),
        ("p3", "ANTENAS", "VERTECH", "Para tu camión o camioneta", 0.5),
        ("p6", "ALFOMBRAS", "TIPO BANDEJA", "Con el logo de tu marca: Chevrolet, Ford, Toyota y más", 0.35)]
N = len(PROD) + 2

# 1) portada
cv = fit(f"{SRC}/p4.jpg", W, H - TOP - BOT).convert("RGBA"); full = Image.new("RGBA", (W, H), BK + (255,)); full.paste(cv, (0, TOP)); cv = full
cv = Image.alpha_composite(cv, Image.new("RGBA", (W, H), BK + (95,))); band(cv, 470, 1100, 210); bars(cv, f"1/{N}"); d = ImageDraw.Draw(cv)
tc(d, 470, "VIERNES 4 Y SÁBADO 5 DE DICIEMBRE", F(M9, 34), LIGHT, 2)
tc(d, 520, "HOT SALE", F(ANTON, 250), HOT, 5)
tc(d, 820, "OFERTAS PARA TU CARRO", F(ANTON, 92), CREAM)
tc(d, 945, "Sede Pueblo Llano · Desliza para ver »", F(M9, 38), LIGHT, 2)
cv.convert("RGB").save(f"{OUTD}/00_portada.jpg", quality=94)

# 2) productos
for i, (p, a, b, sub, cy) in enumerate(PROD):
    ph = fit(f"{SRC}/{p}.jpg", W, H - TOP - BOT, cy); cv = Image.new("RGBA", (W, H), BK + (255,)); cv.paste(ph, (0, TOP))
    band(cv, H - BOT - 380, H - BOT, 215); bars(cv, f"{i + 2}/{N}"); d = ImageDraw.Draw(cv)
    y = H - BOT - 360; f = F(M9, 30); s = "PRECIO ESPECIAL HOT SALE"; pw = d.textlength(s, font=f) + 56
    d.rounded_rectangle(((W - pw) / 2, y, (W + pw) / 2, y + 54), radius=27, fill=HOT); d.text(((W - pw) / 2 + 28, y + 10), s, font=f, fill=CREAM)
    fa = F(ANTON, 110)
    while d.textlength(a, font=fa) > W - 100: fa = F(ANTON, fa.size - 4)
    tc(d, y + 70, a, fa, CREAM, 4); tc(d, y + 70 + int(fa.size * 1.12), b, F(ANTON, 84), TERRA, 4)
    fs = F(M9, 32)
    while d.textlength(sub, font=fs) > W - 80: fs = F(M9, fs.size - 2)
    tc(d, y + 70 + int(fa.size * 1.12) + 112, sub, fs, LIGHT, 2)
    cv.convert("RGB").save(f"{OUTD}/{i + 1:02d}_{p}.jpg", quality=94)

# 3) cierre
cv = Image.new("RGBA", (W, H), BK + (255,)); bars(cv, f"{N}/{N}"); d = ImageDraw.Draw(cv)
lw = 330; lg = LOGO.resize((lw, int(LOGO.height * lw / LOGO.width)), Image.LANCZOS); cv.alpha_composite(lg, ((W - lw) // 2, TOP + 30)); d = ImageDraw.Draw(cv)
y = TOP + 40 + lg.height
tc(d, y, "ALEXMAR", F(ANTON, 150), TERRA, 0); y += 185
fb = F(ANTON, 96); bw = d.textlength("HOT SALE", font=fb) + 100
d.rounded_rectangle(((W - bw) / 2, y, (W + bw) / 2, y + 130), radius=28, fill=HOT); tc(d, y + 6, "HOT SALE", fb, CREAM, 0); y += 155
tc(d, y, "VIERNES 4 Y SÁBADO 5 DE DICIEMBRE", F(M9, 38), LIGHT, 0); y += 70
tc(d, y, "Sede Pueblo Llano", F(M9, 44), CREAM, 0); y += 60
tc(d, y, "C-9, sector La Curva de Los Luises", F(M7, 36), CREAM, 0); y += 60
tc(d, y, "¡Te esperamos!", F(ANTON, 70), CREAM, 0)
cv.convert("RGB").save(f"{OUTD}/{N - 1:02d}_cierre.jpg", quality=94)
print("ok", N)

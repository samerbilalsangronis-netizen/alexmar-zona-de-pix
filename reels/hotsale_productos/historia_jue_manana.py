"""Historia jueves 3-dic 7:30 pm: cuenta regresiva "¡MAÑANA!" del HOT SALE. Uso: python historia_jue_manana.py <foto fondo> <bars.png> <dir salida>"""
import sys, os, subprocess
from PIL import Image, ImageDraw, ImageFont
BG, BARS, OUTD = sys.argv[1], sys.argv[2], sys.argv[3]
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "plantillas")
ANTON = f"{R}/fonts/Anton.ttf"; M9 = f"{R}/fonts/Mont900.ttf"; M7 = f"{R}/fonts/Mont700.ttf"
TERRA = (217, 119, 87); LIGHT = (240, 165, 126); CREAM = (245, 240, 232); HOT = (232, 84, 46)
W, H = 1080, 1920
im = Image.open(BG).convert("RGB"); s = max(W / im.width, H / im.height)
im = im.resize((int(im.width * s) + 1, int(im.height * s) + 1), Image.LANCZOS); x = (im.width - W) // 2; y = (im.height - H) // 2
cv = im.crop((x, y, x + W, y + H)).convert("RGBA")
cv = Image.alpha_composite(cv, Image.new("RGBA", (W, H), (10, 10, 10, 150)))
cv.alpha_composite(Image.open(BARS).convert("RGBA")); d = ImageDraw.Draw(cv)
def tc(y, t, f, fill, st=5):
    w = d.textlength(t, font=f); d.text(((W - w) / 2, y), t, font=f, fill=fill, stroke_width=st, stroke_fill=(12, 12, 12))
tc(470, "EL HOT SALE ES", ImageFont.truetype(ANTON, 96), CREAM)
tc(580, "¡MAÑANA!", ImageFont.truetype(ANTON, 250), HOT, 7)
f = ImageFont.truetype(M9, 44); t = "VIERNES 4 Y SÁBADO 5"; pw = d.textlength(t, font=f) + 70
d.rounded_rectangle(((W - pw) / 2, 890, (W + pw) / 2, 965), radius=37, fill=TERRA); d.text(((W - pw) / 2 + 35, 902), t, font=f, fill=(20, 20, 20))
# espacio libre 1000-1380 para el sticker de cuenta regresiva
tc(1410, "Sede Pueblo Llano", ImageFont.truetype(M9, 52), CREAM, 4)
tc(1480, "C-9, sector La Curva de Los Luises", ImageFont.truetype(M7, 40), LIGHT, 3)
tc(1545, "¡Precios especiales para tu carro!", ImageFont.truetype(M9, 42), CREAM, 3)
out = f"{OUTD}/jue_1930_manana_hot_sale"
cv.convert("RGB").save(out + ".jpg", quality=93)
subprocess.check_call(["ffmpeg", "-v", "error", "-y", "-loop", "1", "-i", out + ".jpg", "-f", "lavfi", "-i", "anullsrc=r=44100:cl=stereo", "-t", "12",
    "-vf", "scale=2160:3840,zoompan=z='min(1+0.0004*on,1.10)':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s=1080x1920:fps=30,format=yuv420p",
    "-c:v", "libx264", "-crf", "21", "-c:a", "aac", "-shortest", "-movflags", "+faststart", out + "_video_sin_audio.mp4"])
print("ok")

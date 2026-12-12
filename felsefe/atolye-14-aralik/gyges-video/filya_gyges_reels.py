# Filya · Gyges'in Yüzüğü · dikey reels, sade animasyon (seslendirmesiz)
import subprocess, math, sys, random
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H, S, FPS = 1080, 1920, 2, 30
TOTAL = 54.0
KOYU = (32, 43, 35); KREM = (243, 238, 200); SARI = (255, 216, 95); TUR = (244, 122, 60)
YESIL2 = (44, 60, 48); YESIL3 = (58, 79, 63); GECE = (21, 28, 23); TUNC = (176, 104, 52); TUNC2 = (132, 76, 38)
FD = sys.argv[1]; OUT = sys.argv[2]; LOGO = sys.argv[3]
F_BIG = ImageFont.truetype(FD + '/Literata-600.ttf', 84 * S)
F_MED = ImageFont.truetype(FD + '/Literata-400.ttf', 56 * S)
FF = '/mnt/c/Users/YAKIN EVREN/AppData/Local/Microsoft/WinGet/Packages/Gyan.FFmpeg_Microsoft.Winget.Source_8wekyb3d8bbwe/ffmpeg-9.0.2-full_build/bin/ffmpeg.exe'
logo = Image.open(LOGO).convert('RGBA'); lw = 620 * S; logo = logo.resize((lw, int(logo.height * lw / logo.width)), Image.LANCZOS)

def sm(x): x = max(0, min(1, x)); return x * x * (3 - 2 * x)
def ramp(t, a, b): return sm((t - a) / (b - a)) if b > a else float(t >= a)
def mix(c1, c2, k): return tuple(int(c1[i] + (c2[i] - c1[i]) * k) for i in range(3))
def P(*xy): return [v * S for v in xy]

# --- metin kartları: (başlangıç, bitiş, satırlar) ; satır = [(metin, renk)] ; vurgu satırı altı turuncu çizgi
TEXTS = [
    (0.0, 3.4, [[("Kimse sizi", KREM)], [("göremeseydi", KREM)], [("ne yapardınız?", SARI)]], 2),
    (3.8, 9.2, [[("Lidyalı bir çoban:", KREM)], [("Gyges", SARI)]], 1),
    (9.6, 15.2, [[("Bir gün", KREM)], [("yer yarıldı.", SARI)]], 1),
    (15.6, 22.2, [[("Yarığın dibinde", KREM)], [("tunçtan bir at", SARI)]], 1),
    (22.6, 28.2, [[("İçinde bir dev", KREM)], [("ve altın bir yüzük", SARI)]], 1),
    (29.0, 34.0, [[("Taşı içeri çevirdi:", KREM)], [("görünmez oldu.", SARI)]], 1),
    (34.4, 39.6, [[("Dışarı çevirdi:", KREM)], [("yeniden göründü.", SARI)]], 1),
    (40.2, 44.2, [[("Şimdi yüzük", KREM)], [("sizde.", SARI)]], 1),
    (44.6, 49.6, [[("Kimse görmüyor.", KREM)], [("Ne yapardınız?", SARI)]], 1),
]

def draw_texts(img, t):
    for a, b, lines, vur in TEXTS:
        if not (a <= t <= b): continue
        al = min(ramp(t, a, a + 0.5), 1 - ramp(t, b - 0.45, b))
        lay = Image.new('RGBA', img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
        y = 300 * S; lh = 108 * S
        for k, ln in enumerate(lines):
            txt = ''.join(s for s, _ in ln); col = ln[0][1]
            tw = d.textlength(txt, font=F_BIG); x = (W * S - tw) / 2
            dy = (1 - ramp(t, a + k * 0.15, a + 0.6 + k * 0.15)) * 30 * S
            # okunurluk için yumuşak gölge
            d.text((x + 3 * S, y + dy + 4 * S), txt, font=F_BIG, fill=(10, 14, 11, int(150 * al)))
            d.text((x, y + dy), txt, font=F_BIG, fill=col + (int(255 * al),))
            if k == vur:
                p = ramp(t, a + 0.6, a + 1.4); x0 = W * S / 2 - tw * 0.38; x1 = x0 + tw * 0.76 * p
                yy = y + 126 * S
                if p > 0: d.line([(x0, yy + 6 * S), ((x0 + x1) / 2, yy), (x1, yy + 4 * S)], fill=TUR + (int(255 * al),), width=7 * S, joint='curve')
            y += lh
        img.alpha_composite(lay)

def person(d, x, y, sc=1.0, body=KREM, cloak=TUR, staff=True, a=255, head=None):
    s = sc * S; x *= S; y *= S
    head = head or body
    if staff: d.line([(x + 55 * s, y - 200 * s), (x + 55 * s, y + 10 * s)], fill=KREM + (a,), width=int(8 * s))
    d.polygon([(x - 48 * s, y - 120 * s), (x + 48 * s, y - 120 * s), (x + 60 * s, y), (x - 60 * s, y)], fill=cloak + (a,))
    d.polygon([(x - 30 * s, y - 125 * s), (x + 30 * s, y - 125 * s), (x + 38 * s, y - 10 * s), (x - 38 * s, y - 10 * s)], fill=body + (a,))
    d.ellipse([x - 32 * s, y - 196 * s, x + 32 * s, y - 132 * s], fill=head + (a,))

def sitting(d, x, y, sc, col, a=255, outline=False):
    s = sc * S; x *= S; y *= S
    pts = [(x - 50 * s, y - 110 * s), (x + 50 * s, y - 110 * s), (x + 75 * s, y), (x - 75 * s, y)]
    if outline:
        d.polygon(pts, outline=KREM + (a,), width=int(4 * s)); d.ellipse([x - 32 * s, y - 182 * s, x + 32 * s, y - 118 * s], outline=KREM + (a,), width=int(4 * s))
    else:
        d.polygon(pts, fill=col + (a,)); d.ellipse([x - 32 * s, y - 182 * s, x + 32 * s, y - 118 * s], fill=col + (a,))

def sheep(d, x, y, t, ph):
    b = math.sin(t * 3 + ph) * 4
    x *= S; y = (y + b) * S
    d.ellipse([x - 46 * S, y - 30 * S, x + 46 * S, y + 30 * S], fill=KREM + (255,))
    d.ellipse([x + 30 * S, y - 34 * S, x + 62 * S, y - 4 * S], fill=KOYU + (255,))

def ring(d, cx, cy, r, glow_t=0.0, img=None):
    cx *= S; cy *= S; r *= S
    if img is not None:
        g = Image.new('RGBA', img.size, (0, 0, 0, 0)); gd = ImageDraw.Draw(g)
        gr = r * (2.2 + 0.25 * math.sin(glow_t * 4))
        gd.ellipse([cx - gr, cy - gr, cx + gr, cy + gr], fill=SARI + (70,))
        img.alpha_composite(g.filter(ImageFilter.GaussianBlur(r * 0.9)))
        d = ImageDraw.Draw(img)
    d.ellipse([cx - r, cy - r * 0.8, cx + r, cy + r * 0.8], outline=SARI + (255,), width=int(r * 0.28))
    d.ellipse([cx - r * 0.42, cy - r * 1.18, cx + r * 0.42, cy - r * 0.55], fill=SARI + (255,))

def hills(d, base, c1, c2):
    d.ellipse(P(-500, base - 40, 900, base + 900), fill=c1 + (255,))
    d.ellipse(P(200, base + 60, 1700, base + 1100), fill=c2 + (255,))
    d.rectangle(P(0, base + 400, W, H), fill=c2 + (255,))

def scene(t):
    img = Image.new('RGBA', (W * S, H * S), KOYU + (255,)); d = ImageDraw.Draw(img)
    if t < 3.6:  # kanca: karanlıkta yüzük
        ring(d, 540, 1180 - 20 * ramp(t, 0, 3.4), 70 + 20 * ramp(t, 0, 3.4), t, img)
    elif t < 9.4:  # çoban ve tepeler
        u = t - 3.6
        d.ellipse(P(700, 760 - 40 * sm(u / 6), 860, 920 - 40 * sm(u / 6)), fill=SARI + (255,))
        hills(d, 1080, YESIL2, YESIL3)
        for i, (sx, sy) in enumerate([(220, 1330), (360, 1400), (760, 1380), (880, 1450), (600, 1470)]): sheep(d, sx + u * 6, sy, t, i)
        person(d, 470 + u * 8, 1360, 1.15)
    elif t < 15.4:  # fırtına, yarık
        u = t - 9.4
        dark = ramp(u, 0, 1.2); img.paste(mix(KOYU, GECE, dark) + (255,), [0, 0, W * S, H * S]); d = ImageDraw.Draw(img)
        hills(d, 1080, YESIL2, YESIL3)
        w = 140 * ramp(u, 1.6, 4.0)
        if w > 1:
            d.polygon(P(540 - w, 1150, 540 + w * 0.6, 1150, 540 + w * 0.25, 1500, 540 + w * 0.5, 1920, 540 - w * 0.6, 1920, 540 - w * 0.2, 1500), fill=(8, 10, 9, 255))
        for i, (sx, sy) in enumerate([(200, 1330), (880, 1380), (760, 1500)]): sheep(d, sx - u * 30 * (1 if sx < 540 else -1) * 0.4, sy, t * 2, i)
        person(d, 300, 1400, 1.1)
        for fl in (1.2, 1.5, 3.4):
            if fl <= u < fl + 0.14:
                img.alpha_composite(Image.new('RGBA', img.size, KREM + (60,))); d = ImageDraw.Draw(img)
                d.line(P(720, 650, 640, 820, 720, 840, 600, 1080), fill=SARI + (255,), width=14 * S, joint='curve')
    elif t < 22.4:  # mağara ve tunç at
        u = t - 15.4
        img.paste(GECE + (255,), [0, 0, W * S, H * S]); d = ImageDraw.Draw(img)
        beam = Image.new('RGBA', img.size, (0, 0, 0, 0)); bd = ImageDraw.Draw(beam)
        bd.polygon(P(430, 0, 650, 0, 900, 1650, 180, 1650), fill=KREM + (28,)); img.alpha_composite(beam); d = ImageDraw.Draw(img)
        d.rectangle(P(0, 1650, W, H), fill=YESIL2 + (255,))
        dx = -60 * sm(u / 7)
        hx, hy = 600 + dx, 1300
        for lx in (-150, -95, 95, 150): d.rectangle(P(hx + lx - 18, hy + 60, hx + lx + 18, 1650), fill=TUNC2 + (255,))
        d.ellipse(P(hx - 210, hy - 110, hx + 210, hy + 110), fill=TUNC + (255,))
        d.polygon(P(hx + 110, hy - 60, hx + 190, hy - 230, hx + 260, hy - 200, hx + 210, hy - 10), fill=TUNC + (255,))
        d.polygon(P(hx + 180, hy - 250, hx + 250, hy - 290, hx + 360, hy - 200, hx + 330, hy - 160, hx + 240, hy - 180), fill=TUNC + (255,))
        d.polygon(P(hx + 190, hy - 260, hx + 205, hy - 310, hx + 225, hy - 268), fill=TUNC + (255,))
        d.line(P(hx - 205, hy - 30, hx - 260, hy + 120), fill=TUNC2 + (255,), width=22 * S, joint='curve')
        d.rounded_rectangle(P(hx - 60, hy - 60, hx + 30, hy + 60), radius=10 * S, fill=TUNC2 + (255,), outline=KOYU + (255,), width=4 * S)
        person(d, 260 + dx * 0.3, 1650, 0.62)
    elif t < 28.4:  # kapının içi: dev ve yüzük
        u = t - 22.4
        img.paste((92, 56, 30, 255), [0, 0, W * S, H * S]); d = ImageDraw.Draw(img)
        z = 1 + 0.08 * sm(u / 6)
        def Z(x, y): return ((540 + (x - 540) * z) * S, (1250 + (y - 1250) * z) * S)
        d.rounded_rectangle([*Z(120, 860), *Z(960, 1700)], radius=40 * S, fill=(24, 18, 14, 255))
        d.rounded_rectangle([*Z(210, 1260), *Z(880, 1420)], radius=70 * S, fill=(120, 112, 92, 255))
        d.ellipse([*Z(120, 1210), *Z(330, 1440)], fill=(120, 112, 92, 255))
        hxy = Z(760, 1250); d.ellipse([hxy[0] - 50 * S, hxy[1] - 30 * S, hxy[0] + 50 * S, hxy[1] + 50 * S], fill=(120, 112, 92, 255))
        gl = ramp(u, 1.5, 2.5)
        if gl > 0: ring(d, hxy[0] / S, hxy[1] / S - 10, 34 * gl + 0.1, t, img)
    elif t < 40.0:  # ateş başı: görünür / görünmez
        u = t - 28.4
        img.paste(GECE + (255,), [0, 0, W * S, H * S]); d = ImageDraw.Draw(img)
        for sx, sy in [(120, 820), (300, 700), (520, 780), (760, 690), (950, 820), (860, 900)]: d.ellipse(P(sx, sy, sx + 6, sy + 6), fill=KREM + (200,))
        d.rectangle(P(0, 1420, W, H), fill=YESIL2 + (255,))
        glow = Image.new('RGBA', img.size, (0, 0, 0, 0)); gd = ImageDraw.Draw(glow)
        gd.ellipse(P(250, 1000, 830, 1580), fill=TUR + (70,)); img.alpha_composite(glow.filter(ImageFilter.GaussianBlur(70 * S))); d = ImageDraw.Draw(img)
        fx, fy = 540, 1470
        for k, (c, hgt) in enumerate([(TUR, 210), (SARI, 120)]):
            fl = math.sin(t * 9 + k) * 16
            d.polygon(P(fx - 85 + k * 28, fy, fx + fl, fy - hgt - fl, fx + 85 - k * 28, fy), fill=c + (255,))
        for x, sc in [(800, 1.35), (965, 1.3)]: sitting(d, x, 1450, sc, YESIL3)
        sitting(d, 680, 1600, 1.5, (70, 92, 74))
        vis = 1 - ramp(u, 1.0, 1.9) + ramp(u, 6.4, 7.1)
        vis = max(0, min(1, vis))
        if vis > 0.02:
            lay = Image.new('RGBA', img.size, (0, 0, 0, 0)); ld = ImageDraw.Draw(lay)
            ld.polygon(P(220, 1310, 360, 1310, 395, 1460, 185, 1460), fill=TUR + (255,))
            sitting(ld, 290, 1460, 1.45, KREM)
            lay.putalpha(lay.getchannel('A').point(lambda v: int(v * vis))); img.alpha_composite(lay); d = ImageDraw.Draw(img)
        if vis < 0.98: sitting(d, 290, 1460, 1.45, KREM, a=int(120 * (1 - vis)), outline=True)
        ring(d, 380, 1385, 18, t)
    elif t < 50.0:  # yüzük sizde
        u = t - 40.0
        ring(d, 540, 1220, 80 + 60 * sm(u / 9), t, img)
    else:  # kapanış: logo
        u = t - 50.0
        a = ramp(u, 0.1, 0.9)
        lay = Image.new('RGBA', img.size, (0, 0, 0, 0))
        lay.alpha_composite(logo, ((W * S - logo.width) // 2, 820 * S))
        ld = ImageDraw.Draw(lay); txt = "Sorunu soruya çevirmek."
        tw = ld.textlength(txt, font=F_MED); ld.text(((W * S - tw) / 2, 1080 * S), txt, font=F_MED, fill=KREM + (255,))
        lay.putalpha(lay.getchannel('A').point(lambda v: int(v * a))); img.alpha_composite(lay)
    draw_texts(img, t)
    # sahne geçişlerinde kısa kararma
    for c in (3.6, 9.4, 15.4, 22.4, 28.4, 40.0, 50.0):
        k = 1 - min(1, abs(t - c) / 0.35)
        if k > 0: img.alpha_composite(Image.new('RGBA', img.size, KOYU + (int(255 * k),)))
    return img.convert('RGB').resize((W, H), Image.LANCZOS)

def w(p): return subprocess.check_output(['wslpath', '-w', p]).decode().strip()
if len(sys.argv) > 4:  # önizleme kareleri
    ts = [float(x) for x in sys.argv[4].split(',')]
    ims = [scene(x).resize((270, 480)) for x in ts]
    c = Image.new('RGB', (270 * len(ims), 480))
    for i, im in enumerate(ims): c.paste(im, (270 * i, 0))
    c.save(OUT); sys.exit()
p = subprocess.Popen([FF, '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                      '-c:v', 'libx264', '-preset', 'medium', '-crf', '19', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', w(OUT)], stdin=subprocess.PIPE)
n = int(TOTAL * FPS)
for i in range(n):
    p.stdin.write(scene(i / FPS).tobytes())
    if i % 300 == 0: print(i, n, flush=True)
p.stdin.close(); p.wait(); print('ok')

#!/usr/bin/env python3
"""High-fidelity Telegram Android dark/RTL demo mockups.

Reference metrics (dp, 360x720 @3x): status 24, app bar 56, avatar 40,
message 16sp/22 line-height, bubble radius 16 (tail corner ~6),
inline buttons 38 high / 3 gap / radius 8, input bar 52.
Conversation is bottom-anchored like the real client.
"""
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import base64, io, os, random

S = 3
W, H = 360*S, 720*S
OUT = os.path.expanduser('~/workspace/github/telegram-portfolio-bot/docs')

FA_R = '/usr/share/fonts/truetype/noto/NotoSansArabic-Regular.ttf'
FA_M = '/usr/share/fonts/truetype/noto/NotoSansArabic-Medium.ttf'
FA_B = '/usr/share/fonts/truetype/noto/NotoSansArabic-Bold.ttf'
EN_R = '/usr/share/fonts/truetype/noto/NotoSans-Regular.ttf'
EN_M = '/usr/share/fonts/truetype/noto/NotoSans-Medium.ttf'
EN_B = '/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf'

BG      = (14, 22, 33)
BAR     = (23, 33, 43)
IN_BUB  = (24, 37, 51)
OUT_BUB = (43, 82, 120)
BTN     = (44, 71, 95)
WHITE   = (255, 255, 255)
SUB     = (125, 143, 161)
TIME_IN = (106, 130, 152)
TIME_OUT= (168, 202, 234)
LINK    = (100, 181, 239)
ACCENT  = (47, 157, 244)
GOLD    = (255, 213, 128)

def F(path, dp): return ImageFont.truetype(path, round(dp*S))
def fa(dp, w='r'): return F({'r': FA_R, 'm': FA_M, 'b': FA_B}[w], dp)
def en(dp, w='r'): return F({'r': EN_R, 'm': EN_M, 'b': EN_B}[w], dp)
def rr(d, box, r, fill=None, outline=None, width=1):
    d.rounded_rectangle(box, radius=r, fill=fill, outline=outline, width=width)
def tr(d, x, y, s, f, fill=WHITE):
    d.text((x-d.textlength(s, font=f), y), s, font=f, fill=fill)
def tl(d, x, y, s, f, fill=WHITE): d.text((x, y), s, font=f, fill=fill)
def tc(d, cx, y, s, f, fill=WHITE):
    d.text((cx-d.textlength(s, font=f)/2, y), s, font=f, fill=fill)

# ---------- background doodle ----------
def doodle(im):
    ov = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
    rnd = random.Random(7); col = (255, 255, 255, 9)
    for _ in range(110):
        x, y = rnd.uniform(0, W), rnd.uniform(130*S, H-56*S)
        k, r = rnd.randrange(6), rnd.uniform(3.5, 9)*S
        if k == 0: d.ellipse([x-r, y-r, x+r, y+r], outline=col, width=2)
        elif k == 1:
            d.polygon([(x, y-r), (x+r*.25, y-r*.25), (x+r, y), (x+r*.25, y+r*.25),
                       (x, y+r), (x-r*.25, y+r*.25), (x-r, y), (x-r*.25, y-r*.25)], outline=col)
        elif k == 2:
            d.polygon([(x-r, y+r*.55), (x+r, y-r*.65), (x+r*.15, y+r*.75), (x-r*.1, y+r*.1)], outline=col)
        elif k == 3:
            d.line([(x-r*.55, y), (x+r*.55, y)], fill=col, width=3)
            d.line([(x, y-r*.55), (x, y+r*.55)], fill=col, width=3)
        elif k == 4:  # heart-ish
            d.arc([x-r, y-r*.7, x, y+r*.3], 180, 360, fill=col, width=2)
            d.arc([x, y-r*.7, x+r, y+r*.3], 180, 360, fill=col, width=2)
            d.line([(x-r, y-r*.2), (x, y+r*.85), (x+r, y-r*.2)], fill=col, width=2, joint='curve')
        else:
            for dx, dy in [(0, 0), (r, r*.35), (r*.3, r*.9)]:
                d.ellipse([x+dx-2, y+dy-2, x+dx+2, y+dy+2], fill=col)
    im.alpha_composite(ov)

# ---------- chrome ----------
def avatar(im, cx, cy, r):
    av = Image.new('RGBA', (2*r, 2*r), (0, 0, 0, 0)); px = av.load()
    top, bot = (120, 182, 243), (42, 108, 208)
    for j in range(2*r):
        t = j/(2*r-1)
        c = tuple(round(top[i]+(bot[i]-top[i])*t) for i in range(3))
        for i in range(2*r):
            if (i-r+.5)**2+(j-r+.5)**2 <= r*r: px[i, j] = c+(255,)
    im.alpha_composite(av, (cx-r, cy-r))
    d = ImageDraw.Draw(im)
    f = en(16, 'm'); bb = d.textbbox((0, 0), 'AZ', font=f)
    d.text((cx-(bb[2]-bb[0])/2-bb[0], cy-(bb[3]-bb[1])/2-bb[1]), 'AZ', font=f, fill=WHITE)

def status_bar(d):
    d.rectangle([0, 0, W, 24*S], fill=BAR)
    tl(d, 16*S, 5*S, '14:38', en(12.5, 'm'))
    # signal
    bx = W-86*S
    for i, h in enumerate([4, 6.5, 9, 11.5]):
        rr(d, [bx+i*6*S, (19-h)*S, bx+i*6*S+3.5*S, 19*S], 1*S, WHITE)
    # wifi
    wx, wy = W-52*S, 18*S
    for r in (9*S, 6*S, 3.2*S):
        d.arc([wx-r, wy-r, wx+r, wy+r], 222, 318, fill=WHITE, width=round(1.7*S))
    d.ellipse([wx-1.6*S, wy-1.6*S, wx+1.6*S, wy+1.6*S], fill=WHITE)
    # battery
    rr(d, [W-38*S, 7.5*S, W-15*S, 17.5*S], 3*S, outline=(255,255,255), width=2)
    rr(d, [W-36*S, 9.5*S, W-20*S, 15.5*S], 1.5*S, WHITE)
    d.rectangle([W-14*S, 10.5*S, W-12.5*S, 14.5*S], fill=WHITE)

def header(im):
    d = ImageDraw.Draw(im)
    d.rectangle([0, 24*S, W, 80*S], fill=BAR)
    cy = 52*S
    # back arrow (RTL: at right, pointing right)
    ax = W-24*S
    d.line([(ax-9*S, cy), (ax+9*S, cy)], fill=WHITE, width=round(2*S))
    d.line([(ax+2*S, cy-7*S), (ax+9*S, cy), (ax+2*S, cy+7*S)], fill=WHITE,
           width=round(2*S), joint='curve')
    avatar(im, W-62*S, cy, 20*S)
    d = ImageDraw.Draw(im)
    tr(d, W-92*S, 34*S, 'ربات نمونه‌کار امیر مهدی', fa(16.5, 'm'))
    tr(d, W-92*S, 57*S, 'bot', en(13.5), SUB)
    # search
    sx, sy = 58*S, cy-1*S
    d.ellipse([sx-8*S, sy-8*S, sx+8*S, sy+8*S], outline=WHITE, width=round(2*S))
    d.line([(sx+6*S, sy+6*S), (sx+11*S, sy+11*S)], fill=WHITE, width=round(2*S))
    # overflow
    for dy in (-9, 0, 9):
        d.ellipse([19*S, cy+dy*S-1.8*S, 22.6*S, cy+dy*S+1.8*S], fill=WHITE)

def pinned(d):
    d.rectangle([0, 80*S, W, 126*S], fill=(19, 29, 40))
    d.rectangle([W-3*S, 87*S, W-1.5*S, 119*S], fill=ACCENT)
    tr(d, W-13*S, 84*S, 'پیام سنجاق‌شده', fa(13.5, 'm'), LINK)
    tr(d, W-13*S, 103*S, 'نمونه‌کارهای هوش مصنوعی و وب', fa(13.5), SUB)
    d.line([(15*S, 95*S), (23*S, 103*S)], fill=SUB, width=round(1.8*S))
    d.line([(23*S, 95*S), (15*S, 103*S)], fill=SUB, width=round(1.8*S))

def input_bar(im):
    d = ImageDraw.Draw(im); y0 = H-52*S
    d.rectangle([0, y0, W, H], fill=BAR)
    cx, cy, r = 27*S, y0+26*S, 21*S
    d.ellipse([cx-r, cy-r, cx+r, cy+r], fill=ACCENT)
    # microphone glyph
    rr(d, [cx-3.6*S, cy-10*S, cx+3.6*S, cy+2*S], 3.6*S, WHITE)
    d.arc([cx-7.5*S, cy-5*S, cx+7.5*S, cy+8*S], 0, 180, fill=WHITE, width=round(2*S))
    d.line([(cx, cy+8*S), (cx, cy+12*S)], fill=WHITE, width=round(2*S))
    d.line([(cx-4.5*S, cy+12*S), (cx+4.5*S, cy+12*S)], fill=WHITE, width=round(2*S))
    # field
    rr(d, [56*S, y0+6*S, W-8*S, H-6*S], 20*S, (13, 24, 36))
    # emoji (right inside)
    ex, ey = W-29*S, cy
    d.ellipse([ex-10*S, ey-10*S, ex+10*S, ey+10*S], outline=SUB, width=round(1.7*S))
    d.ellipse([ex-4.6*S, ey-3.6*S, ex-2.2*S, ey-1.2*S], fill=SUB)
    d.ellipse([ex+2.2*S, ey-3.6*S, ex+4.6*S, ey-1.2*S], fill=SUB)
    d.arc([ex-5.5*S, ey-2.5*S, ex+5.5*S, ey+6.5*S], 25, 155, fill=SUB, width=round(1.7*S))
    tr(d, W-47*S, cy-10.5*S, 'پیام', fa(15.5), SUB)
    # paperclip (left inside) — two nested arcs
    ax, ay = 78*S, cy
    d.arc([ax-5*S, ay-11*S, ax+7*S, ay+11*S], 115, 445, fill=SUB, width=round(1.9*S))
    d.line([(ax+4.5*S, ay-8*S), (ax-3.5*S, ay+6*S)], fill=SUB, width=round(1.9*S))
    d.arc([ax-6.5*S, ay-4*S, ax+3.5*S, ay+9*S], 115, 445, fill=SUB, width=round(1.9*S))

def base():
    im = Image.new('RGBA', (W, H), BG+(255,))
    doodle(im)
    d = ImageDraw.Draw(im)
    status_bar(d); header(im); pinned(d); input_bar(im)
    return im

# ---------- bubbles ----------
def bubble_shape(d, box, tail, fill):
    x0, y0, x1, y1 = box; r = 16*S
    rr(d, box, r, fill)
    if tail == 'right':   # incoming in RTL: tail bottom-right, small curve
        d.rectangle([x1-r, y1-r, x1, y1], fill=fill)
        pts = [(x1-16*S, y1), (x1-4*S, y1), (x1+4.5*S, y1),
               (x1+1*S, y1-5*S), (x1, y1-13*S), (x1-3*S, y1-4*S), (x1-9*S, y1)]
        d.polygon(pts, fill=fill)
    else:                 # outgoing: tail bottom-left
        d.rectangle([x0, y1-r, x0+r, y1], fill=fill)
        pts = [(x0+16*S, y1), (x0+4*S, y1), (x0-4.5*S, y1),
               (x0-1*S, y1-5*S), (x0, y1-13*S), (x0+3*S, y1-4*S), (x0+9*S, y1)]
        d.polygon(pts, fill=fill)

def shadowed(im, box, tail, fill):
    sh = Image.new('RGBA', (W, H), (0, 0, 0, 0)); sd = ImageDraw.Draw(sh)
    bubble_shape(sd, [box[0], box[1]+1.2*S, box[2], box[3]+1.2*S], tail, (0, 0, 0, 70))
    im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(1.6*S)))
    d = ImageDraw.Draw(im); bubble_shape(d, box, tail, fill); return d

def checks(d, x, y):
    for off in (0, 6*S):
        d.line([(x+off, y), (x+off+3.6*S, y+3.6*S), (x+off+10*S, y-5.5*S)],
               fill=(126, 199, 247), width=round(1.6*S), joint='curve')

LH = 22.5*S
def line_font(kind):
    return {'title': fa(16, 'b'), 'fa': fa(16), 'gold': fa(16, 'm'),
            'en': en(15.5, 'm'), 'link': en(14.5), 'small': fa(14)}[kind]
def line_color(kind):
    return {'gold': GOLD, 'link': LINK}.get(kind, WHITE)

def measure(lines, extra=0):
    d = ImageDraw.Draw(Image.new('RGB', (10, 10)))
    w = max(d.textlength(t, font=line_font(k)) for t, k in lines if k != 'blank')
    return min(316*S, max(w, extra) + 22*S)

def bot_height(lines, rows, preview=False):
    h = 8*S + LH*sum(0.55 if k == 'blank' else 1 for _, k in lines) + 14*S
    if preview: h += 58*S
    if rows: h += 3*S + len(rows)*(38*S+3*S) - 3*S
    return h

def draw_bot(im, y, lines, time, rows, bw, link_rows=(), preview=None):
    x1 = W-9*S; x0 = x1-bw
    bh = 8*S + LH*sum(0.55 if k == 'blank' else 1 for _, k in lines) + 14*S
    if preview: bh += 58*S
    d = shadowed(im, [x0, y, x1, y+bh], 'right', IN_BUB)
    ty = y+7*S
    for text, kind in lines:
        if kind == 'blank': ty += LH*0.55; continue
        tr(d, x1-11*S, ty, text, line_font(kind), line_color(kind)); ty += LH
    if preview:
        py = ty+2*S
        d.rectangle([x1-14*S, py, x1-11.5*S, py+44*S], fill=ACCENT)
        tr(d, x1-21*S, py-1*S, preview[0], fa(14.5, 'm'), LINK)
        tr(d, x1-21*S, py+19*S, preview[1], fa(13.5), SUB)
    tl(d, x0+10*S, y+bh-17*S, time, en(11), TIME_IN)
    # inline keyboard
    by = y+bh+3*S
    for ri, row in enumerate(rows):
        n = len(row); gap = 3*S; btnw = (bw-gap*(n-1))/n
        for ci, label in enumerate(row):
            bx1 = x1-ci*(btnw+gap); bx0 = bx1-btnw
            rr(d, [bx0, by, bx1, by+38*S], 8*S, BTN)
            is_en = not any('\u0600' <= c <= '\u06ff' for c in label)
            f = en(14.5, 'm') if is_en else fa(14.5, 'm')
            tc(d, (bx0+bx1)/2, by+9*S, label, f)
            if ri in link_rows:
                ax, ay = bx0+9*S, by+8*S
                d.line([(ax, ay+6*S), (ax+6*S, ay)], fill=(175, 212, 242), width=round(1.4*S))
                d.line([(ax+1.5*S, ay), (ax+6*S, ay), (ax+6*S, ay+4.5*S)],
                       fill=(175, 212, 242), width=round(1.4*S))
        by += 41*S
    return by-3*S if rows else y+bh

def draw_command(im, cmd, time, y):
    d = ImageDraw.Draw(im); f = fa(16) if any('\u0600' <= c <= '\u06ff' for c in cmd) else en(16)
    bw = d.textlength(cmd, font=f) + 72*S
    box = [9*S, y, 9*S+bw, y+37*S]
    d = shadowed(im, box, 'left', OUT_BUB)
    tl(d, box[0]+11*S, y+7*S, cmd, f)
    tl(d, box[2]-56*S, y+16*S, time, en(11), TIME_OUT)
    checks(d, box[2]-23*S, y+25*S)
    return y+37*S

def date_pill(im, cy):
    d = ImageDraw.Draw(im); f = fa(13, 'm')
    w = d.textlength('امروز', font=f)+22*S
    rr(d, [(W-w)/2, cy-12*S, (W+w)/2, cy+12*S], 12*S, (24, 38, 52))
    tc(d, W/2, cy-9.5*S, 'امروز', f)

def compose(cmd, time, lines, rows, link_rows=(), preview=None, follow=None, prior=None):
    """Bottom-anchored conversation like the real client."""
    im = base()
    bw = measure(lines, extra=250*S if preview else 0)
    total = 37*S + 7*S + bot_height(lines, rows, bool(preview))
    if follow: total += 7*S + 37*S
    prior_h = 0
    if prior:
        prior_h = 37*S + 7*S + bot_height(prior[1], []) + 14*S
        total += prior_h
    bottom = H-52*S-9*S
    y = bottom-total
    date_pill(im, y-26*S) if y>175*S else None
    if prior:
        py = draw_command(im, prior[0], time, y)
        bw_p = measure(prior[1], extra=230*S)
        draw_bot(im, py+7*S, prior[1], time, [], bw_p)
        y += prior_h
    y = draw_command(im, cmd, time, y)
    y = draw_bot(im, y+7*S, lines, time, rows, bw, link_rows, preview)
    if follow:
        d = ImageDraw.Draw(im); f = fa(15)
        fw = d.textlength(follow, font=f)+58*S
        x1 = W-9*S; box = [x1-fw, y+7*S, x1, y+44*S]
        d = shadowed(im, box, 'right', IN_BUB)
        tr(d, x1-11*S, y+14*S, follow, f)
        tl(d, box[0]+10*S, y+27*S, time, en(11), TIME_IN)
    return im

def save(im, name):
    im = im.convert('RGB'); p = os.path.join(OUT, name+'.png')
    im.save(p, optimize=True)
    buf = io.BytesIO(); im.save(buf, format='PNG', optimize=True)
    b64 = base64.b64encode(buf.getvalue()).decode()
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="360" height="720" '
           f'viewBox="0 0 360 720"><image width="360" height="720" '
           f'href="data:image/png;base64,{b64}"/></svg>')
    open(os.path.join(OUT, name+'.svg'), 'w').write(svg)
    print(name, im.size, os.path.getsize(p))

save(compose('/start', '14:36', [
    ('سلام!', 'title'),
    ('من دستیار نمونه‌کارهای امیر مهدی', 'fa'),
    ('زینالی هستم، برنامه‌نویس پایتون و', 'fa'),
    ('هوش مصنوعی از تبریز.', 'fa'),
    ('', 'blank'),
    ('از منوی زیر انتخاب کنید:', 'fa'),
], [['درباره من', 'مهارت‌ها'], ['نمونه‌کارها', 'ارتباط']],
    follow='آماده همکاری، تبریز یا دورکاری', prior=('سلام', [('سلام! برای شروع، منوی اصلی', 'fa'), ('را با دستور زیر باز کنید:', 'fa')])), 'demo-start')

save(compose('/skills', '14:37', [
    ('مهارت‌ها', 'title'),
    ('Python • Django • FastAPI', 'en'),
    ('Machine Learning • Deep Learning', 'en'),
    ('Computer Vision • OpenCV • NLP', 'en'),
    ('TensorFlow • scikit-learn', 'en'),
    ('XGBoost • LightGBM • SHAP', 'en'),
    ('React • Next.js • TypeScript', 'en'),
    ('Power BI • Plotly Dash • Docker', 'en'),
], [['نمونه‌کارها', 'ارتباط'], ['بازگشت به منو']],
    follow='همه پروژه‌ها در گیت‌هاب موجودند', prior=('/start', [('از منوی زیر یک بخش را', 'fa'), ('انتخاب کنید:', 'fa')])), 'demo-skills')

save(compose('/projects', '14:37', [
    ('نمونه‌کارها', 'title'),
    ('پورتفولیوی یادگیری ماشین', 'fa'),
    ('آزمایشگاه بینایی ماشین', 'fa'),
    ('داشبورد مسکن، تایتانیک و فوتبال', 'fa'),
    ('داشبورد فروشگاهی پاور بی‌آی', 'fa'),
    ('فروشگاه آوا مارکت', 'fa'),
    ('رستوران زرّین و املاک آشیان‌یار', 'fa'),
    ('سایت روانشناسی بالینی', 'fa'),
], [['مشاهده پورتفولیو'], ['وب‌سایت‌ها', 'بازگشت']], link_rows=(0,),
    follow='۹ نمونه‌کار زنده در گیت‌هاب', prior=('/skills', [('مهارت‌های اصلی در پیام', 'fa'), ('بعدی نمایش داده می‌شوند.', 'fa')])), 'demo-projects')

save(compose('/contact', '14:38', [
    ('ارتباط با امیر مهدی', 'title'),
    ('برنامه‌نویس پایتون و هوش مصنوعی', 'fa'),
    ('تبریز، دورکاری هم ممکن است', 'gold'),
    ('github.com/amirmzvj', 'link'),
    ('linkedin.com/in/amir-mahdi-zeynali', 'link'),
], [['GitHub', 'LinkedIn'], ['بازگشت به منو']], link_rows=(0,),
    preview=('پورتفولیوی گیت‌هاب', 'پروژه‌های هوش مصنوعی، بینایی ماشین و وب'),
    follow='برای همکاری یا مصاحبه پیام بدهید', prior=('/projects', [('لینک همه نمونه‌کارها در', 'fa'), ('پیام بعدی آمده است.', 'fa')])), 'demo-contact')

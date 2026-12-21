#!/usr/bin/env python3
"""Pixel-close Telegram Android (dark, RTL) demo mockups.

Canvas 1080x2160 = 360x720dp @3x, matching a typical Android phone.
Telegram metrics used: status bar 24dp, app bar 56dp, avatar 42dp,
message text 16sp, bubble corner 18dp with 6dp tail corner, inline
button height 40dp, input bar 52dp.
"""
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import base64, io, math, os, random

S = 3                      # px per dp
W, H = 360*S, 720*S
OUT = os.path.expanduser('~/workspace/github/telegram-portfolio-bot/docs')

FB = '/usr/share/fonts/truetype/noto/NotoSansArabic-Bold.ttf'
FM = '/usr/share/fonts/truetype/noto/NotoSansArabic-Medium.ttf'
FR = '/usr/share/fonts/truetype/noto/NotoSansArabic-Regular.ttf'
LB = '/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf'
LR = '/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf'

BG       = (14, 22, 33)      # #0e1621 chat background
BAR      = (23, 33, 43)      # #17212b app/input bar
IN_BUB   = (24, 37, 51)      # #182533 incoming
OUT_BUB  = (43, 82, 120)     # #2b5278 outgoing
BTN      = (46, 74, 98)      # inline button
WHITE    = (255, 255, 255)
SUB      = (126, 145, 164)   # secondary text
TIME_IN  = (110, 134, 156)
TIME_OUT = (170, 205, 235)
LINK     = (106, 183, 236)
GOLD     = (255, 214, 130)
DATE_BG  = (30, 44, 58)

def F(path, dp): return ImageFont.truetype(path, int(dp*S))
def fa_font(dp, bold=False, medium=False):
    return F(FB if bold else FM if medium else FR, dp)
def en_font(dp, bold=False): return F(LB if bold else LR, dp)

def rr(d, box, r, fill=None, outline=None, width=1):
    d.rounded_rectangle(box, radius=r, fill=fill, outline=outline, width=width)

def bubble_path(d, box, r, tail_side, fill):
    """Rounded bubble; bottom corner on tail_side gets a small radius + tail nub."""
    x0, y0, x1, y1 = box
    rr(d, box, r, fill)
    # square off tail corner then draw nub
    if tail_side == 'right':
        d.rectangle([x1-r, y1-r, x1, y1], fill=fill)
        d.polygon([(x1-2*S, y1-10*S), (x1+5*S, y1), (x1-14*S, y1)], fill=fill)
    else:
        d.rectangle([x0, y1-r, x0+r, y1], fill=fill)
        d.polygon([(x0+2*S, y1-10*S), (x0-5*S, y1), (x0+14*S, y1)], fill=fill)

def shadowed(base, box, r, tail_side, fill):
    sh = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    sd = ImageDraw.Draw(sh)
    bubble_path(sd, [box[0], box[1]+2*S, box[2], box[3]+2*S], r, tail_side, (0, 0, 0, 90))
    base.alpha_composite(sh.filter(ImageFilter.GaussianBlur(3*S)))
    d = ImageDraw.Draw(base)
    bubble_path(d, box, r, tail_side, fill)
    return d

def text_r(d, x, y, s, f, fill=WHITE):
    w = d.textlength(s, font=f); d.text((x-w, y), s, font=f, fill=fill); return w
def text_l(d, x, y, s, f, fill=WHITE):
    d.text((x, y), s, font=f, fill=fill); return d.textlength(s, font=f)
def text_c(d, cx, y, s, f, fill=WHITE):
    w = d.textlength(s, font=f); d.text((cx-w/2, y), s, font=f, fill=fill)

def doodle(im):
    """Faint Telegram-style doodle pattern: stars, circles, planes, hearts outlines."""
    ov = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(ov)
    rnd = random.Random(42)
    col = (255, 255, 255, 13)
    for _ in range(90):
        x, y = rnd.uniform(0, W), rnd.uniform(84*S, H-60*S)
        k, r = rnd.randrange(5), rnd.uniform(4, 11)*S
        if k == 0:
            d.ellipse([x-r, y-r, x+r, y+r], outline=col, width=2)
        elif k == 1:  # 4-point sparkle
            d.polygon([(x, y-r), (x+r*.28, y-r*.28), (x+r, y), (x+r*.28, y+r*.28),
                       (x, y+r), (x-r*.28, y+r*.28), (x-r, y), (x-r*.28, y-r*.28)], outline=col)
        elif k == 2:  # paper plane outline
            d.polygon([(x-r, y+r*.6), (x+r, y-r*.7), (x+r*.2, y+r*.8), (x-r*.1, y+r*.15)], outline=col)
            d.line([(x-r, y+r*.6), (x+r*.2, y+r*.8)], fill=col, width=2)
        elif k == 3:  # plus
            d.line([(x-r*.6, y), (x+r*.6, y)], fill=col, width=3)
            d.line([(x, y-r*.6), (x, y+r*.6)], fill=col, width=3)
        else:         # dot cluster
            for dx, dy in [(0, 0), (r, r*.4), (r*.3, r)]:
                d.ellipse([x+dx-2, y+dy-2, x+dx+2, y+dy+2], fill=col)
    im.alpha_composite(ov)

def avatar(im, cx, cy, r):
    """Telegram-like blue gradient avatar with subtle top light."""
    av = Image.new('RGBA', (2*r, 2*r), (0, 0, 0, 0))
    px = av.load()
    top, bot = (122, 184, 245), (45, 110, 210)
    for j in range(2*r):
        t = j/(2*r-1)
        c = tuple(int(top[i]+(bot[i]-top[i])*t) for i in range(3))
        for i in range(2*r):
            if (i-r+.5)**2 + (j-r+.5)**2 <= r*r:
                px[i, j] = c + (255,)
    im.alpha_composite(av, (cx-r, cy-r))
    d = ImageDraw.Draw(im)
    text_c(d, cx, cy-13*S, 'AZ', en_font(19, bold=True))

def status_bar(d):
    d.rectangle([0, 0, W, 24*S], fill=BAR)
    text_l(d, 14*S, 4*S, '14:38', en_font(13, bold=True))
    # signal bars
    bx = W - 92*S
    for i, h in enumerate([5, 8, 11, 14]):
        rr(d, [bx+i*7*S, 19*S-h*S//1, bx+i*7*S+4*S, 19*S], 1*S, WHITE)
    # wifi arcs
    wx, wy = W-58*S, 17*S
    for r in (10*S, 7*S, 4*S):
        d.arc([wx-r, wy-r, wx+r, wy+r], 215, 325, fill=WHITE, width=2*S)
    d.ellipse([wx-2*S, wy-2*S, wx+2*S, wy+2*S], fill=WHITE)
    # battery
    rr(d, [W-40*S, 7*S, W-14*S, 18*S], 3*S, outline=WHITE, width=2)
    rr(d, [W-38*S, 9*S, W-20*S, 16*S], 2*S, WHITE)
    d.rectangle([W-13*S, 10*S, W-11*S, 15*S], fill=WHITE)

def header(im):
    d = ImageDraw.Draw(im)
    d.rectangle([0, 24*S, W, 80*S], fill=BAR)
    d.line([(0, 80*S), (W, 80*S)], fill=(0, 0, 0), width=1)
    cy = 52*S
    # back chevron (RTL: points right, at right edge)
    d.line([(W-27*S, cy-9*S), (W-17*S, cy), (W-27*S, cy+9*S)], fill=WHITE, width=int(2.4*S), joint='curve')
    avatar(im, W-58*S, cy, 21*S)
    d = ImageDraw.Draw(im)
    text_r(d, W-88*S, 33*S, 'ربات نمونه‌کار امیر مهدی', fa_font(16, medium=True))
    text_r(d, W-88*S, 57*S, 'bot', en_font(13), SUB)
    # search + overflow at left
    sx, sy = 62*S, cy-3*S
    d.ellipse([sx-9*S, sy-9*S, sx+9*S, sy+9*S], outline=WHITE, width=int(2.2*S))
    d.line([(sx+7*S, sy+7*S), (sx+13*S, sy+13*S)], fill=WHITE, width=int(2.4*S))
    for dy in (-10, 0, 10):
        d.ellipse([18*S, cy+dy*S-2*S, 22*S, cy+dy*S+2*S], fill=WHITE)
    return d

def input_bar(im):
    d = ImageDraw.Draw(im)
    y0 = H - 52*S
    d.rectangle([0, y0, W, H], fill=BAR)
    # mic/send circle at left (RTL)
    cx, cy, r = 26*S, y0+26*S, 21*S
    d.ellipse([cx-r, cy-r, cx+r, cy+r], fill=(47, 157, 244))
    rr(d, [cx-4*S, cy-11*S, cx+4*S, cy+3*S], 4*S, WHITE)               # mic body
    d.arc([cx-8*S, cy-6*S, cx+8*S, cy+9*S], 0, 180, fill=WHITE, width=int(2.2*S))
    d.line([(cx, cy+9*S), (cx, cy+13*S)], fill=WHITE, width=int(2.2*S))
    # text field
    rr(d, [54*S, y0+6*S, W-8*S, H-6*S], 20*S, (15, 27, 40))
    # emoji icon right inside field
    ex, ey = W-30*S, cy
    d.ellipse([ex-11*S, ey-11*S, ex+11*S, ey+11*S], outline=SUB, width=int(1.8*S))
    d.ellipse([ex-5*S, ey-4*S, ex-2*S, ey-1*S], fill=SUB)
    d.ellipse([ex+2*S, ey-4*S, ex+5*S, ey-1*S], fill=SUB)
    d.arc([ex-6*S, ey-3*S, ex+6*S, ey+7*S], 20, 160, fill=SUB, width=int(1.8*S))
    text_r(d, W-50*S, cy-11*S, 'پیام', fa_font(15), SUB)
    # attach paperclip left inside field
    ax, ay = 76*S, cy
    d.arc([ax-9*S, ay-12*S, ax+9*S, ay+12*S], 300, 210, fill=SUB, width=int(2*S))
    d.line([(ax+6*S, ay-9*S), (ax-5*S, ay+7*S)], fill=SUB, width=int(2*S))
    d.arc([ax-8*S, ay-5*S, ax+6*S, ay+10*S], 120, 330, fill=SUB, width=int(2*S))
    return d

def base():
    im = Image.new('RGBA', (W, H), BG + (255,))
    doodle(im)
    d = ImageDraw.Draw(im)
    status_bar(d)
    header(im)
    # pinned message bar (Telegram feature)
    d.rectangle([0, 80*S, W, 128*S], fill=(20, 30, 41))
    d.rectangle([W-4*S, 87*S, W-2*S, 121*S], fill=(47, 157, 244))
    text_r(d, W-14*S, 84*S, 'پیام سنجاق‌شده', fa_font(13, medium=True), LINK)
    text_r(d, W-14*S, 102*S, 'نمونه‌کارهای هوش مصنوعی و وب', fa_font(13), SUB)
    d.line([(14*S, 94*S), (24*S, 104*S)], fill=SUB, width=int(2*S))
    d.line([(24*S, 94*S), (14*S, 104*S)], fill=SUB, width=int(2*S))
    # date pill
    f = fa_font(13, medium=True)
    w = d.textlength('امروز', font=f) + 24*S
    rr(d, [(W-w)/2, 138*S, (W+w)/2, 164*S], 13*S, DATE_BG)
    text_c(d, W/2, 141*S, 'امروز', f)
    input_bar(im)
    return im

def checks(d, x, y, color=(140, 210, 250)):
    for off in (0, 7*S):
        d.line([(x+off, y), (x+off+4*S, y+4*S), (x+off+11*S, y-6*S)],
               fill=color, width=int(1.8*S), joint='curve')

def command(im, cmd, time, y=174*S):
    d = ImageDraw.Draw(im)
    f, tf = en_font(16), en_font(11)
    tw = d.textlength(cmd, font=f)
    bw = tw + 74*S
    box = [10*S, y, 10*S+bw, y+40*S]           # outgoing: left in RTL
    d = shadowed(im, box, 15*S, 'left', OUT_BUB)
    text_l(d, box[0]+12*S, y+8*S, cmd, f)
    text_l(d, box[2]-58*S, y+19*S, time, tf, TIME_OUT)
    checks(d, box[2]-24*S, y+27*S)
    return y + 40*S

def buttons(im, x1, y, rows, link_rows=()):
    """Inline keyboard attached under bubble, right-aligned to bubble edge x1."""
    d = ImageDraw.Draw(im)
    bw_total = 300*S
    x0 = x1 - bw_total
    for ri, row in enumerate(rows):
        n = len(row)
        gap = 4*S
        bw = (bw_total - gap*(n-1)) / n
        for ci, label in enumerate(row):
            # RTL: first button at right
            bx1 = x1 - ci*(bw+gap)
            bx0 = bx1 - bw
            rr(d, [bx0, y, bx1, y+40*S], 9*S, BTN)
            is_en = not any('\u0600' <= c <= '\u06ff' for c in label)
            f = en_font(15, bold=True) if is_en else fa_font(15, medium=True)
            text_c(d, (bx0+bx1)/2, y+8*S, label, f)
            if ri in link_rows:  # external-link arrow top-left of button
                ax, ay = bx0+10*S, y+9*S
                d.line([(ax, ay+7*S), (ax+7*S, ay)], fill=(180, 215, 245), width=int(1.6*S))
                d.line([(ax+2*S, ay), (ax+7*S, ay), (ax+7*S, ay+5*S)], fill=(180, 215, 245), width=int(1.6*S))
        y += 44*S
    return y

def bot_bubble(im, y, lines, time, rows, link_rows=(), follow=None):
    """lines: list of (text, kind) kind in title/fa/gold/en/link/blank"""
    lh = 25*S
    bh = 16*S + lh*len(lines) + 8*S
    x1 = W - 10*S
    x0 = x1 - 300*S
    box = [x0, y, x1, y+bh]
    d = shadowed(im, box, 15*S, 'right', IN_BUB)
    ty = y + 9*S
    for text, kind in lines:
        if kind == 'blank':
            ty += lh//2; continue
        if kind == 'title':
            text_r(d, x1-13*S, ty-2*S, text, fa_font(17, bold=True))
        elif kind == 'gold':
            text_r(d, x1-13*S, ty, text, fa_font(16, medium=True), GOLD)
        elif kind == 'en':
            text_r(d, x1-13*S, ty+1*S, text, en_font(15, bold=True))
        elif kind == 'link':
            text_r(d, x1-13*S, ty+1*S, text, en_font(14), LINK)
        else:
            text_r(d, x1-13*S, ty, text, fa_font(16))
        ty += lh
    text_l(d, x0+12*S, y+bh-19*S, time, en_font(11), TIME_IN)
    y2 = buttons(im, x1, y+bh+4*S, rows, link_rows)
    if follow:
        d = ImageDraw.Draw(im)
        f = en_font(14, bold=True)
        tw = d.textlength(follow, font=f)
        bw = tw + 64*S
        box = [x1-bw, y2+6*S, x1, y2+44*S]
        d = shadowed(im, box, 15*S, 'right', IN_BUB)
        text_r(d, x1-13*S, y2+15*S, follow, f, LINK)
        text_l(d, box[0]+11*S, y2+26*S, time, en_font(11), TIME_IN)
    return y2

def save(im, name):
    im = im.convert('RGB')
    p = os.path.join(OUT, name+'.png')
    im.save(p, optimize=True)
    buf = io.BytesIO(); im.save(buf, format='PNG', optimize=True)
    b64 = base64.b64encode(buf.getvalue()).decode()
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="360" height="720" '
           f'viewBox="0 0 360 720"><image width="360" height="720" '
           f'href="data:image/png;base64,{b64}"/></svg>')
    open(os.path.join(OUT, name+'.svg'), 'w').write(svg)
    print(name, im.size, os.path.getsize(p))

# ---- START ----
im = base(); y = command(im, '/start', '14:36')
bot_bubble(im, y+8*S, [
    ('سلام!', 'title'),
    ('من دستیار نمونه‌کارهای امیر مهدی', 'fa'),
    ('زینالی هستم.', 'fa'),
    ('برنامه‌نویس پایتون و هوش مصنوعی', 'gold'),
    ('از منوی زیر انتخاب کنید:', 'fa'),
], '14:36', [['درباره من', 'مهارت‌ها'], ['نمونه‌کارها', 'ارتباط']], follow='Python • AI • Computer Vision')
save(im, 'demo-start')

# ---- SKILLS ----
im = base(); y = command(im, '/skills', '14:37')
bot_bubble(im, y+8*S, [
    ('مهارت‌ها', 'title'),
    ('Python • Django • FastAPI', 'en'),
    ('Machine Learning', 'en'),
    ('Deep Learning • NLP', 'en'),
    ('Computer Vision • OpenCV', 'en'),
    ('TensorFlow • scikit-learn', 'en'),
    ('XGBoost • LightGBM', 'en'),
    ('React • Next.js', 'en'),
    ('Power BI • Plotly Dash', 'en'),
    ('Docker • GitHub Actions', 'en'),
], '14:37', [['نمونه‌کارها', 'ارتباط'], ['بازگشت به منو']], follow='Open to work — Tabriz / Remote')
save(im, 'demo-skills')

# ---- PROJECTS ----
im = base(); y = command(im, '/projects', '14:37')
bot_bubble(im, y+8*S, [
    ('نمونه‌کارها', 'title'),
    ('پورتفولیوی یادگیری ماشین', 'fa'),
    ('آزمایشگاه بینایی ماشین', 'fa'),
    ('داشبورد مسکن و تایتانیک', 'fa'),
    ('داشبورد فروشگاهی و فوتبال', 'fa'),
    ('فروشگاه اینترنتی آوا مارکت', 'fa'),
    ('وب‌سایت رستوران زرّین', 'fa'),
    ('پلتفرم املاک آشیان‌یار', 'fa'),
    ('سایت روانشناسی بالینی', 'fa'),
], '14:37', [['مشاهده پورتفولیو'], ['وب‌سایت‌ها', 'بازگشت']], link_rows=(0,), follow='9 live demos on GitHub Pages')
save(im, 'demo-projects')

# ---- CONTACT ----
im = base(); y = command(im, '/contact', '14:38')
bot_bubble(im, y+8*S, [
    ('ارتباط با امیر مهدی', 'title'),
    ('برنامه‌نویس پایتون و هوش مصنوعی', 'fa'),
    ('تبریز؛ دورکاری هم ممکن است', 'gold'),
    ('github.com/amirmzvj', 'link'),
    ('linkedin.com/in/amir-mahdi-zeynali', 'link'),
    ('برای همکاری یا مصاحبه پیام بدهید.', 'fa'),
], '14:38', [['GitHub', 'LinkedIn'], ['بازگشت به منو']], link_rows=(0,), follow='Reply here to get in touch')
save(im, 'demo-contact')

import random, math
random.seed(11)
W, H = 2400, 1700
o = []
A = o.append

def mtn(x, y, s=1.0, fill='#CDB68A', ink='#6B5236', snow=False):
    h = 44*s; w = 28*s
    A(f'<path d="M{x-w:.0f} {y:.0f} L{x:.0f} {y-h:.0f} L{x+w:.0f} {y:.0f} Z" fill="{fill}" stroke="{ink}" stroke-width="2" stroke-linejoin="round"/>')
    A(f'<path d="M{x:.0f} {y-h:.0f} L{x+w*0.35:.0f} {y:.0f}" stroke="{ink}" stroke-width="1.5" fill="none"/>')
    if snow:
        A(f'<path d="M{x-w*0.33:.0f} {y-h*0.66:.0f} L{x:.0f} {y-h:.0f} L{x+w*0.33:.0f} {y-h*0.66:.0f} L{x+w*0.1:.0f} {y-h*0.58:.0f} L{x-w*0.1:.0f} {y-h*0.7:.0f} Z" fill="#FFFFFF" stroke="{ink}" stroke-width="1"/>')

def pine(x, y, s=1.0):
    A(f'<path d="M{x:.0f} {y-26*s:.0f} L{x+9*s:.0f} {y-8*s:.0f} L{x+5*s:.0f} {y-8*s:.0f} L{x+11*s:.0f} {y:.0f} L{x-11*s:.0f} {y:.0f} L{x-5*s:.0f} {y-8*s:.0f} L{x-9*s:.0f} {y-8*s:.0f} Z" fill="#4F6B4A" stroke="#2C3F2A" stroke-width="1"/>')

def tree(x, y, s=1.0, f='#7E9659', d='#4E6136'):
    A(f'<circle cx="{x:.0f}" cy="{y-12*s:.0f}" r="{11*s:.1f}" fill="{f}" stroke="{d}" stroke-width="1.2"/>')

def bigtree(x, y, s=1.0):
    A(f'<rect x="{x-4*s:.0f}" y="{y-14*s:.0f}" width="{8*s:.0f}" height="{18*s:.0f}" fill="#5A4026"/>')
    A(f'<circle cx="{x:.0f}" cy="{y-34*s:.0f}" r="{24*s:.0f}" fill="#557A3E" stroke="#2F4A1E" stroke-width="1.5"/>')
    A(f'<circle cx="{x-10*s:.0f}" cy="{y-54*s:.0f}" r="{15*s:.0f}" fill="#6A8F4C" stroke="#2F4A1E" stroke-width="1.2"/>')
    A(f'<circle cx="{x+12*s:.0f}" cy="{y-48*s:.0f}" r="{12*s:.0f}" fill="#6A8F4C" stroke="#2F4A1E" stroke-width="1.2"/>')

def cluster(cx, cy, r, n, kind='tree', s=1.0):
    pts = []
    for _ in range(n):
        a = random.uniform(0, 6.283); d = r*math.sqrt(random.random())
        pts.append((cx+d*math.cos(a), cy+d*math.sin(a)*0.7))
    for x, y in sorted(pts, key=lambda p: p[1]):
        if kind == 'pine': pine(x, y, s)
        elif kind == 'big': bigtree(x, y, s)
        elif kind == 'palm': tree(x, y, s, '#6E8F3A', '#3E5A1E')
        else: tree(x, y, s)

def waves(x0, y0, x1, y1, n, col):
    for _ in range(n):
        x = random.uniform(x0, x1); y = random.uniform(y0, y1)
        A(f'<path d="M{x:.0f} {y:.0f} q8 -6 16 0 t16 0" fill="none" stroke="{col}" stroke-width="1.5" opacity="0.7"/>')

def dunes(x0, y0, x1, y1, n):
    for _ in range(n):
        x = random.uniform(x0, x1); y = random.uniform(y0, y1)
        A(f'<path d="M{x:.0f} {y:.0f} q14 -10 28 0" fill="none" stroke="#B8954E" stroke-width="1.6"/>')

def shield(x, y, c1, c2, s=1.7):
    a, b, c, d = 11*s, 13*s, 12*s, 17*s
    A(f'<path d="M{x-a:.0f} {y-b:.0f} L{x+a:.0f} {y-b:.0f} L{x+a:.0f} {y+s:.0f} Q{x+a:.0f} {y+c:.0f} {x:.0f} {y+d:.0f} Q{x-a:.0f} {y+c:.0f} {x-a:.0f} {y+s:.0f} Z" fill="{c1}" stroke="#2A2018" stroke-width="2"/>')
    A(f'<path d="M{x:.0f} {y-b:.0f} L{x+a:.0f} {y-b:.0f} L{x+a:.0f} {y+s:.0f} Q{x+a:.0f} {y+c:.0f} {x:.0f} {y+d:.0f} Z" fill="{c2}"/>')
    A(f'<path d="M{x-a:.0f} {y-b:.0f} L{x+a:.0f} {y-b:.0f} L{x+a:.0f} {y+s:.0f} Q{x+a:.0f} {y+c:.0f} {x:.0f} {y+d:.0f} Q{x-a:.0f} {y+c:.0f} {x-a:.0f} {y+s:.0f} Z" fill="none" stroke="#2A2018" stroke-width="2"/>')

def lab(x, y, t, sz=22, w=700, serif=False, col='#2E2418', ls=0, halo='#EDE0C4'):
    f = "'Frank Ruhl Libre', serif" if serif else "Heebo, sans-serif"
    A(f'<text x="{x}" y="{y}" font-family="{f}" font-size="{sz}" font-weight="{w}" fill="{col}" text-anchor="middle" letter-spacing="{ls}" stroke="{halo}" stroke-width="5" stroke-linejoin="round" paint-order="stroke">{t}</text>')

# ---------- seas ----------
A(f'<rect width="{W}" height="{H}" fill="#A9C1C6"/>')
waves(0, 780, 420, 1700, 40, '#6F8F98')
waves(450, 1560, 2150, 1700, 50, '#6F8F98')

LAND = ("M350 0 L2250 0 L2270 200 L2230 420 L2260 640 L2220 860 L2280 980 L2400 1000 L2400 1700 "
        "L2150 1700 L2050 1610 L1850 1570 L1650 1545 L1450 1565 L1250 1535 L1050 1555 L900 1525 "
        "L760 1505 L640 1450 L520 1385 L430 1250 L340 1080 L270 900 L300 770 L360 650 L420 520 "
        "L380 400 L420 280 L370 150 Z")
A(f'<path d="{LAND}" fill="#D9D3A2" stroke="#7D6644" stroke-width="4"/>')

# black sea (NW) and red sea (E)
A('<path d="M0 0 L350 0 L370 150 L420 280 L380 400 L420 520 L360 650 L300 770 L0 770 Z" fill="#37424C"/>')
waves(15, 20, 320, 740, 45, '#7C8A96')
A('<path d="M2250 0 L2400 0 L2400 1000 L2280 980 L2220 860 L2260 640 L2230 420 L2270 200 Z" fill="#8E3F37"/>')
waves(2275, 20, 2390, 960, 30, '#C47A6E')

# ---------- climate zones ----------
# cold north
A('<path d="M350 0 L1800 0 L1760 160 L1640 330 L1300 400 L900 390 L560 380 L420 330 L420 280 L370 150 Z" fill="#F2F3EF"/>')
for _ in range(70):
    x = random.uniform(450, 1650); y = random.uniform(30, 360)
    A(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="2" fill="#B9C6CE"/>')
# green heartland
A('<path d="M430 360 C700 420 1100 430 1500 420 C1650 440 1700 600 1640 760 C1500 900 1350 960 1200 1010 C1100 1150 1000 1330 900 1510 L760 1505 L640 1450 L520 1385 L430 1250 L340 1080 L270 900 L300 770 L360 650 L420 520 Z" fill="#CFD9A6" opacity="0.85"/>')
# hot desert (south-east)
A('<path d="M1480 990 C1600 940 1780 940 1880 990 C1960 1060 1950 1250 1900 1400 C1820 1520 1640 1540 1520 1500 C1450 1420 1440 1250 1460 1100 Z" fill="#ECC572"/>')
dunes(1510, 1010, 1870, 1460, 40)
# stag oasis
A('<ellipse cx="1820" cy="1410" rx="70" ry="42" fill="#A9C27A" stroke="#5E7A3A" stroke-width="2"/>')
A('<ellipse cx="1820" cy="1415" rx="20" ry="10" fill="#7FB0BD"/>')
cluster(1820, 1400, 55, 9, 'palm', 1.0)
# lion savanna (warm, upper right)
A('<path d="M1700 340 C1850 300 2100 300 2230 420 L2260 640 C2150 700 1950 700 1800 640 C1700 580 1680 430 1700 340 Z" fill="#E2C77F" opacity="0.9"/>')
# sky forests (east of dragon)
A('<path d="M2150 980 L2400 1000 L2400 1700 L2150 1700 L2080 1560 L2140 1300 Z" fill="#8FAE6E"/>')
for x, y, s in [(2200, 1080, 1.5), (2320, 1110, 1.8), (2240, 1220, 1.7), (2360, 1260, 2.0), (2200, 1360, 1.6),
                (2330, 1420, 1.9), (2230, 1520, 1.7), (2350, 1600, 2.0), (2180, 1650, 1.5)]:
    bigtree(x, y, s)

# ---------- relief ----------
for x, y, s in [(880, 150, 1.3), (950, 120, 1.5), (1030, 150, 1.3), (1110, 120, 1.4), (1190, 160, 1.2),
                (820, 200, 1.1), (1240, 210, 1.1)]:
    mtn(x, y, s, '#D9DCDA', '#5E6770', True)
for x, y, s in [(470, 250, 1.2), (520, 210, 1.3), (500, 320, 1.1), (560, 290, 1.0)]:
    mtn(x, y, s, '#B8B3A8', '#3E3A34', True)
for x, y, s in [(1260, 1050, 1.1), (1320, 1010, 1.3), (1390, 1060, 1.2), (1280, 1150, 1.0), (1420, 1150, 1.1),
                (1300, 1250, 1.1), (1410, 1260, 1.0)]:
    mtn(x, y, s)
# Orka's collapsed mountain
A('<path d="M1300 1190 L1345 1120 L1362 1140 L1380 1110 L1420 1190 Z" fill="#6E5E4E" stroke="#2A2018" stroke-width="2.5"/>')
A('<path d="M1322 1170 L1345 1158 L1362 1175 L1388 1160 L1405 1178" fill="none" stroke="#2A2018" stroke-width="2"/>')
# volcano + foot villages, paths, caves
A('<path d="M1880 880 L1975 720 L2005 720 L2100 880 Z" fill="#8A4A2E" stroke="#4E2414" stroke-width="3"/>')
A('<path d="M1972 724 L1990 680 L2008 724" fill="none" stroke="#E57A2C" stroke-width="7"/>')
A('<path d="M1990 676 q-20 -34 6 -62 q22 -24 2 -56" fill="none" stroke="#7C7066" stroke-width="4" opacity="0.6"/>')
for x, y in [(1860, 900), (2120, 900), (1920, 935), (2060, 940), (1990, 960)]:
    A(f'<rect x="{x-8}" y="{y-9}" width="16" height="12" fill="#9A7A52" stroke="#3B2F22" stroke-width="1.2"/>')
    A(f'<path d="M{x-10} {y-9} L{x} {y-18} L{x+10} {y-9}" fill="#7A5A3A" stroke="#3B2F22" stroke-width="1.2"/>')
for x, y in [(1935, 860), (2040, 860)]:
    A(f'<path d="M{x-9} {y} Q{x} {y-16} {x+9} {y} Z" fill="#2A2018"/>')
A('<path d="M1860 900 Q1930 850 1990 960 Q2050 850 2120 900" fill="none" stroke="#7D6644" stroke-width="2" stroke-dasharray="6 5"/>')

# ---------- forests ----------
for cx, cy, r, n in [(560, 520, 90, 16), (720, 560, 70, 10), (1050, 620, 110, 18), (1250, 560, 90, 14),
                     (560, 1000, 90, 14), (1100, 900, 90, 12), (450, 1050, 70, 10), (1450, 700, 80, 12)]:
    cluster(cx, cy, r, n, 'tree', 1.3)
for cx, cy, r, n in [(700, 290, 90, 14), (1330, 340, 80, 12), (1650, 250, 60, 8)]:
    cluster(cx, cy, r, n, 'pine', 1.2)

# ---------- rivers ----------
A('<path d="M1150 760 C1000 740 920 700 820 640 C720 580 640 520 560 440 C500 380 460 330 410 300" fill="none" stroke="#4E8BA0" stroke-width="18" stroke-linecap="round"/>')
A('<path d="M2230 1260 C2120 1180 2060 1060 1960 1000 C1880 950 1780 880 1640 860 C1480 840 1300 800 1150 760" fill="none" stroke="#4E8BA0" stroke-width="11" stroke-linecap="round"/>')
A('<path d="M2010 530 C1930 600 1850 720 1790 905" fill="none" stroke="#4E8BA0" stroke-width="7" stroke-linecap="round"/>')
A('<path d="M980 960 C990 1060 960 1160 970 1260 C980 1360 920 1440 900 1520" fill="none" stroke="#4E8BA0" stroke-width="9" stroke-linecap="round"/>')
A('<path d="M1350 900 C1360 980 1345 1040 1355 1100" fill="none" stroke="#4E8BA0" stroke-width="5" stroke-linecap="round"/>')
A('<path d="M1355 1100 L1360 1150" fill="none" stroke="#4E8BA0" stroke-width="5" stroke-dasharray="6 5"/>')
# mirror lake
A('<ellipse cx="1720" cy="330" rx="95" ry="46" fill="#E4F3F6" stroke="#5E8C99" stroke-width="3"/>')
A('<path d="M1665 322 L1775 322 M1685 340 L1755 340" stroke="#FFFFFF" stroke-width="3"/>')

# ---------- Gyopsa island + strip ----------
A('<path d="M70 1700 C50 1560 160 1440 330 1440 C470 1440 560 1520 540 1700 Z" fill="#9DB27C" stroke="#4E6136" stroke-width="3"/>')
cluster(290, 1570, 160, 30, 'palm', 1.4)
A('<path d="M510 1470 C570 1450 640 1448 710 1480" fill="none" stroke="#DDC995" stroke-width="16" stroke-linecap="round"/>')
A('<path d="M510 1470 C570 1450 640 1448 710 1480" fill="none" stroke="#3B2F22" stroke-width="2" stroke-dasharray="4 5"/>')
for x in [760, 1300, 1900]:
    A(f'<path d="M{x} 1600 L{x} 1665 M{x-10} 1650 L{x} 1668 L{x+10} 1650" fill="none" stroke="#2F5E70" stroke-width="3.5"/>')

# ---------- capital ----------

# ---------- region labels ----------
lab(170, 380, 'הים השחור', 44, 700, True, '#E8E2D4', 6, '#37424C')
lab(2335, 520, 'הים', 30, 700, True, '#F3DCD5', 4, '#8E3F37')
lab(2335, 560, 'האדום', 30, 700, True, '#F3DCD5', 4, '#8E3F37')
lab(1600, 1650, 'הים הדרומי', 44, 700, True, '#2F5E70', 8, '#A9C1C6')
lab(1690, 1215, 'המדבר', 46, 700, True, '#7A5A1E', 8, '#E8CB84')
lab(680, 110, 'הצפון הקפוא', 30, 700, True, '#5E6770', 6, '#F2F3EF')
lab(900, 470, 'הממלכה', 54, 700, True, '#5C4A36', 12, '#CFD9A6')
lab(2275, 1460, 'יערות', 32, 700, True, '#1F3312', 4, '#8FAE6E')
lab(2275, 1500, 'השמיים', 32, 700, True, '#1F3312', 4, '#8FAE6E')
lab(1350, 1370, 'הרי המזרח', 24, 700, True, '#4A3826', 4)

# ---------- houses ----------
houses = [
    (440, 360, '#4B2A6B', '#141414', 'מצודת הרעם', 'צוקים מעל הים השחור · השבטים למרגלות'),
    (1000, 230, '#F2F2EE', '#9AA4AC', 'בית הזאב', 'שער הקרח'),
    (1500, 200, '#2B3A5C', '#C0C6CC', 'בית העורב', ''),
    (2030, 420, '#C99A2E', '#8A8A80', 'בית האריה', ''),
    (2050, 1180, '#B32626', '#E0B21E', 'בית הדרקון', 'הארץ העשירה בממלכה'),
    (800, 880, '#1E1E1E', '#C9A646', 'הבירה', 'בית הנחש · בית היתומים'),
    (560, 610, '#6E8F50', '#3B3B2B', 'ארץ האמזונות', 'יער · הצוק'),
    (1820, 1240, '#7FA35A', '#F2F2EE', 'בית האייל', 'נווה מעבר למדבר · נפל'),
    (770, 1340, '#6B4B2E', '#3E6B3A', 'מעוז הסלע', 'בית הדוב'),
    (1240, 1440, '#6E1A22', '#E3D8C2', 'העקרב?', 'הצעה: חוף חם'),
    (300, 1500, '#E07A2E', '#F2F2EE', 'גיופסה', 'בית הטיגריס · ג\'ונגל · כפר הפנתר'),
]
for x, y, c1, c2, n, s in houses:
    shield(x, y, c1, c2)
    big = n == 'הבירה'
    lab(x, y+62, n, 34 if big else 27, 700, big)
    if s: lab(x, y+88, s, 17, 500)

# ---------- small places ----------
A('<circle cx="905" cy="1470" r="11" fill="#4E8BA0" stroke="#2A2018" stroke-width="2.5"/>')
lab(1010, 1470, 'כפר הלוטרות', 22); lab(1010, 1494, 'בית איליין · המעגן', 16, 500)
A('<rect x="957" y="1222" width="22" height="22" fill="#8C7550" stroke="#2A2018" stroke-width="2.5"/>')
lab(1060, 1242, 'המחצבה', 21)
lab(1360, 1298, 'ההר של אורקה', 21); lab(1360, 1320, 'המכרות · קרס בפרק 12', 15, 500)
lab(1720, 410, 'אגם המראה', 24, 700, True, '#2F5E70')
lab(2150, 760, 'הר הגעש', 24); lab(2150, 785, 'כפרים · מערות · שבטים', 15, 500)
lab(620, 1410, 'גבול הצל', 22)
lab(760, 640, 'הנהר הגדול', 18, 700, False, '#2F5E70')
lab(1060, 1100, 'נהר הלוטרה', 17, 700, False, '#2F5E70')
lab(1600, 830, 'נהר המזרח', 17, 700, False, '#2F5E70')
lab(2335, 780, 'כפר הדייגים', 15, 500, False, '#F3DCD5', 0, '#8E3F37')
lab(2335, 800, 'של סוקי', 15, 500, False, '#F3DCD5', 0, '#8E3F37')
lab(790, 1230, '4 ימים', 16, 500, False, '#5C4A36')
A('<path d="M800 990 C820 1100 860 1300 900 1450" fill="none" stroke="#5C4A36" stroke-width="2" stroke-dasharray="8 7"/>')

# compass
A('<g transform="translate(140 1000)"><circle r="62" fill="#EDE0C4" stroke="#5C4A36" stroke-width="2.5"/><circle r="48" fill="none" stroke="#A08A62" stroke-width="1"/><path d="M0 -56 L13 0 L0 56 L-13 0 Z" fill="#5C4A36"/><path d="M-56 0 L0 10 L56 0 L0 -10 Z" fill="#A08A62"/><text y="-70" font-size="24" font-weight="700" text-anchor="middle" fill="#2E2418" font-family="Heebo, sans-serif">צ</text></g>')

svg = (f'<svg viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="מפת העולם של ריקוד בין האור לצל" style="display:block">'
       + '\n'.join(o) + '</svg>')

legend = [('ציפור הרעם', '#4B2A6B', '#141414'), ('הזאב', '#F2F2EE', '#9AA4AC'), ('העורב', '#2B3A5C', '#C0C6CC'),
          ('הנחש', '#1E1E1E', '#C9A646'), ('האריה', '#C99A2E', '#8A8A80'), ('הדרקון', '#B32626', '#E0B21E'),
          ('האייל', '#7FA35A', '#F2F2EE'), ('הדוב', '#6B4B2E', '#3E6B3A'), ('העקרב', '#6E1A22', '#E3D8C2'),
          ('הטיגריס', '#E07A2E', '#F2F2EE')]
leg = ''.join(f'<div style="display: flex; align-items: center; gap: 8px"><div style="width: 28px; height: 20px; border: 1px solid #2A2018; background: linear-gradient(90deg,{a} 50%,{b} 50%)"></div><span>{n}</span></div>' for n, a, b in legend)

html = f'''<!doctype html>
<html lang="he" dir="rtl">
<head>
<meta charset="utf-8">
<title>מפת העולם</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Frank+Ruhl+Libre:wght@500;700&amp;family=Heebo:wght@400;500;700&amp;display=swap" rel="stylesheet">
<style>
body{{margin:0}}
</style>
</helmet>
<div dir="rtl" style="width: 2400px; height: 1840px; box-sizing: border-box; background: #EDE0C4; font-family: Heebo, sans-serif; color: #2E2418; display: flex; flex-direction: column">
<div style="height: 140px; box-sizing: border-box; padding: 0 48px; display: flex; align-items: center; justify-content: space-between; border-bottom: 3px solid #7D6644">
<div style="display: flex; align-items: baseline; gap: 20px">
<h1 style="margin: 0; font-family: 'Frank Ruhl Libre', serif; font-size: 64px; font-weight: 700; letter-spacing: 3px">ריקוד בין האור לצל</h1>
<span style="font-size: 26px; color: #5C4A36">מפת העולם · טיוטה 4</span>
</div>
<div style="display: flex; flex-wrap: wrap; gap: 10px 22px; max-width: 1100px; font-size: 20px; font-weight: 500">{leg}</div>
</div>
{svg}
</div>
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{{"$preview":{{"width":2400,"height":1840}}}}'>
class Component extends DCLogic {{
renderVals() {{
return {{}};
}}
}}
</script>
</body>
</html>
'''
open('/home/claude/mapcanvas/project/Main.dc.html', 'w', encoding='utf-8').write(html)
print(len(html))

#!/usr/bin/env python3
"""News image: Saturday 28 November 2026 — THE WORLD IN ONE DAY.

Original PIL drawing. 1024x1024 JPEG front page: masthead, 4 lead cards
with hand-drawn scenes, world map with labelled pins, BY THE NUMBERS,
a 45-item story grid (49 stories total, 11 regions), UTC timeline,
DATE CHECK box, footer. All facts verified against wire reporting of
28 Nov 2026 (AP, Reuters, AFP, Adobe Analytics, national wires).
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 243, 232)
INK = (26, 26, 26)
RED = (176, 42, 32)
NAVY = (22, 50, 79)
TEAL = (15, 107, 92)
GOLD = (201, 162, 39)
CREAM = (255, 252, 244)
LINE = (216, 210, 192)
SEA = (207, 227, 242)
LAND = (222, 210, 168)
LANDLINE = (170, 155, 110)

FDIR = "/usr/share/fonts/truetype/dejavu"
def font(name, size):
    return ImageFont.truetype(os.path.join(FDIR, name), size)

F_SERIF_B = lambda s: font("DejaVuSerif-Bold.ttf", s)
F_B = lambda s: font("DejaVuSans-Bold.ttf", s)
F_R = lambda s: font("DejaVuSans.ttf", s)
F_OB = lambda s: font("DejaVuSans-BoldOblique.ttf", s) if os.path.exists(
    os.path.join(FDIR, "DejaVuSans-BoldOblique.ttf")) else font("DejaVuSans-Bold.ttf", s)

def wrap(draw, text, fnt, maxw):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=fnt) <= maxw:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines

def text(d, x, y, s, fnt, fill=INK, anchor="la"):
    d.text((x, y), s, font=fnt, fill=fill, anchor=anchor)

# ------------------------------------------------------------------ data
# (headline, detail, icon, region)
LEADS = [
    ("KUNAR SCHOOL BLAST",
     "Blast beside a middle school in Asadabad kills 10, hurts 110",
     "blast", "CENTRAL ASIA"),
    ("MYANMAR SCHOOL STRIKE",
     "Airstrike on a Magway school kills at least 30; wedding strike kills 17",
     "jet", "SOUTH-EAST ASIA"),
    ("DRONE WAR RECORD",
     "Russia says it downed 1,246 Ukrainian drones overnight; Kyiv offers Black Sea truce",
     "drones", "RUSSIA"),
    ("TAIWAN VOTES",
     "Local polls and a nuclear vote as China sends 33 warplanes and 8 warships",
     "ballot", "EAST ASIA"),
]

# 45 grid stories: (headline, detail, icon, region)
GRID = [
    ("BLACK FRIDAY $13.1BN", "US online sales +11%, Adobe", "cart", "N AMERICA"),
    ("VICTORIA LANDSLIDE", "Conservatives end 12 yrs of Labor", "ballot", "OCEANIA"),
    ("GERMANY E556BN BUDGET", "Passes 317-260; €210bn borrowing", "dome", "EUROPE"),
    ("ALBANIA RIOTS", "Tirana clashes, 35 hurt, Rama out", "crowd", "EUROPE"),
    ("NETANYAHU PM OFFER", "Rotating premiership to Eisenkot", "star", "MID EAST"),
    ("ZELENSKYY TO US", "Pressure Russia; Putin 'friend' row", "flag", "EUROPE"),
    ("OPENAI SUES APPLE", "Countersuit: secrets, suppliers", "phone", "N AMERICA"),
    ("HOUTHI MISSILE DOWN", "Saudi intercepts strike on Riyadh", "rocket", "MID EAST"),
    ("MSF STAFF KILLED", "2 dead in Gaza strike; toll 17", "cross", "MID EAST"),
    ("PERU COPTER DOWN", "8 dead in VRAEM; pilot survives", "heli", "S AMERICA"),
    ("KENYA CULT VERDICT", "Mackenzie guilty, 123 fasted", "gavel", "AFRICA"),
    ("KAMCHATKA QUAKE 6.7", "Tremors near Yelizovo", "wave", "RUSSIA"),
    ("SPAIN VOTES SUNDAY", "Snap poll; PP ahead of Sanchez", "ballot", "EUROPE"),
    ("EU BUDGET NO DEAL", "Summit ends in deadlock", "eustars", "EUROPE"),
    ("FRANCE OUTLOOK CUT", "S&P to negative; A+ kept", "chart", "EUROPE"),
    ("US BANK COLLAPSES", "United Fidelity fails; FDIC $1.83bn", "bank", "N AMERICA"),
    ("BIRTHRIGHT BLOCKED", "US judge halts Trump push again", "gavel", "N AMERICA"),
    ("INDIA SEAT ROW", "Rahul: 850-seat plan 'escape plan'", "dome", "S ASIA"),
    ("DMK BACKS BILL", "Stalin: delimitation win for TN", "flag", "S ASIA"),
    ("ARGENTINA MONEY BAN", "Congress bars central-bank printing", "note", "S AMERICA"),
    ("FALKLANDS OIL BID OUT", "UN tribunal rejects Argentina", "rig", "S AMERICA"),
    ("UN LEAVES LEBANON", "Peacekeepers prepare exit", "helmet", "MID EAST"),
    ("HUNGER WARNING", "UN: Middle East hunger to deepen", "wheat", "MID EAST"),
    ("HAMAS ACCUSES ISRAEL", "Bid to kill al-Hayya's son", "target", "MID EAST"),
    ("QUEBEC BILL 21 UPHELD", "Canada top court backs ban", "scales", "N AMERICA"),
    ("JETS CLIP WINGS", "Two AA 737s taxiing at Reagan", "plane", "N AMERICA"),
    ("UK PENSIONS HACKED", "DWP confirms cyber attack", "lock", "EUROPE"),
    ("MALAYSIA PM DELAYS", "Dhaka visit postponed", "plane", "S-E ASIA"),
    ("GREEK ISLANDS RESCUE", "2 die as 1,100+ arrive in 2 days", "boat", "EUROPE"),
    ("AMAZON STRIKE", "Workers rally in 20 countries", "mega", "EUROPE"),
    ("MARQUEZ RETIRES", "MotoGP legend ends career", "bike", "EUROPE"),
    ("AKASH DEEP 5/99", "NZ 356; India 116/6, Christchurch", "ball", "OCEANIA"),
    ("ITALY DAVIS CUP FINAL", "Musetti sends Italy to 4th straight", "tennis", "EUROPE"),
    ("MATILDAS 3-1", "Australia beat Colombia, Canberra", "soccer", "OCEANIA"),
    ("USWNT 8-0", "Qualify for Women's World Cup", "soccer", "N AMERICA"),
    ("FOREST 3-2 CHELSEA", "Gibbs-White brace, thriller", "soccer", "EUROPE"),
    ("ROHIT BACK AS CAPTAIN", "Mumbai Indians, IPL 2027", "ball", "S ASIA"),
    ("INDIA HOCKEY FINAL", "Women reach Asian Champions final", "hockey", "S ASIA"),
    ("BRANDS QUIT DHAKA", "Zara, H&M shift 10% of orders", "shirt", "S ASIA"),
    ("27 DEPORTED", "Bangladeshis sent back, Gurugram", "plane", "S ASIA"),
    ("BISLERI FAILS TEST", "FSSAI finds coliform, 2nd sample", "bottle", "S ASIA"),
    ("BRONSON REED DIES", "WWE star Jermaine Haley, 38", "star", "N AMERICA"),
    ("IRAQ FORTIFIES", "Works on Hawizeh Marshes border", "shield", "MID EAST"),
    ("CHENNAIYIN 2-0", "Beat Mumbai City in ISL", "soccer", "S ASIA"),
    ("TANVI IN FINAL", "Syed Modi badminton, Lucknow", "shuttle", "S ASIA"),
]

NUMBERS = [
    ("1,246", "drones Russia says it downed"),
    ("$13.1bn", "Black Friday online sales, US"),
    ("110", "hurt in Kunar school blast"),
    ("30+", "killed in Myanmar school strike"),
    ("€556bn", "Germany's record 2027 budget"),
    ("33", "Chinese warplanes around Taiwan"),
    ("6.7", "Kamchatka quake magnitude"),
    ("8", "killed in Peru helicopter crash"),
    ("123", "cult victims in Kenya verdict"),
    ("1,100+", "migrants reach Greek islands"),
]

TIMELINE = [
    ("~02:00", "OpenAI countersuit reported"),
    ("~05:00", "Blast beside Kunar school"),
    ("~08:00", "Taiwan polls open; jets circle"),
    ("~12:00", "Victoria landslide called"),
    ("~15:00", "Germany passes €556bn budget"),
    ("~18:00", "Albania clashes erupt, Tirana"),
    ("~20:00", "Adobe: Black Friday $13.1bn"),
]

DATECHECK = [
    "Taiwan votes 28 Nov",
    "Victoria election 28 Nov",
    "Germany budget 28 Nov",
    "Albania protest 28 Nov",
    "Kamchatka quake 6.7",
    "Kunar blast Sat morning",
    "Myanmar toll confirmed",
    "Black Friday $13.1bn",
    "Peru crash reported",
    "Spain votes Sun 29 Nov",
]

REGIONS = ["CENTRAL ASIA", "SOUTH ASIA", "SOUTH-EAST ASIA", "EAST ASIA",
           "RUSSIA", "MIDDLE EAST", "EUROPE", "AFRICA",
           "NORTH AMERICA", "SOUTH AMERICA", "OCEANIA"]

# ------------------------------------------------------------------ icons
# Each draws a small pictogram inside a 24x24 box at (x, y), colour c.
def icon(d, name, x, y, c):
    if name == "cart":
        d.rectangle([x+2, y+9, x+20, y+11], fill=c)
        d.polygon([(x+2, y+9), (x+5, y+19), (x+18, y+19), (x+21, y+9)], outline=c)
        d.ellipse([x+6, y+20, x+9, y+23], fill=c)
        d.ellipse([x+15, y+20, x+18, y+23], fill=c)
    elif name == "ballot":
        d.rectangle([x+4, y+3, x+20, y+10], outline=c, width=2)
        d.rectangle([x+7, y+10, x+17, y+21], fill=c)
        d.line([x+8, y+6, x+11, y+9, x+17, y+2], fill=RED, width=2)
    elif name == "dome":
        d.rectangle([x+3, y+18, x+21, y+21], fill=c)
        d.arc([x+6, y+5, x+18, y+19], 180, 360, fill=c, width=2)
        d.rectangle([x+11, y+2, x+13, y+6], fill=c)
        for bx in (5, 10, 15):
            d.rectangle([x+bx, y+13, x+bx+2, y+18], fill=c)
    elif name == "crowd":
        for cx, cy, r in ((7, 8, 4), (16, 7, 4), (11, 14, 4)):
            d.ellipse([x+cx-r, y+cy-r, x+cx+r, y+cy+r], outline=c, width=2)
        d.rectangle([x+3, y+19, x+21, y+21], fill=c)
    elif name == "star":
        cx, cy, r = x+12, y+11, 9
        pts = []
        import math
        for i in range(10):
            a = -math.pi/2 + i*math.pi/5
            rr = r if i % 2 == 0 else r*0.45
            pts.append((cx+rr*math.cos(a), cy+rr*math.sin(a)))
        d.polygon(pts, fill=c)
    elif name == "flag":
        d.rectangle([x+5, y+3, x+7, y+21], fill=c)
        d.polygon([(x+7, y+3), (x+21, y+3), (x+21, y+12), (x+7, y+12)], outline=c, width=2)
        d.line([x+7, y+7, x+21, y+7], fill=c, width=2)
    elif name == "phone":
        d.rounded_rectangle([x+7, y+2, x+17, y+22], 2, outline=c, width=2)
        d.line([x+10, y+19, x+14, y+19], fill=c, width=2)
    elif name == "rocket":
        d.polygon([(x+12, y+2), (x+16, y+12), (x+12, y+18), (x+8, y+12)], fill=c)
        d.polygon([(x+8, y+12), (x+4, y+18), (x+9, y+15)], fill=c)
        d.polygon([(x+16, y+12), (x+20, y+18), (x+15, y+15)], fill=c)
        d.polygon([(x+10, y+18), (x+14, y+18), (x+12, y+23)], fill=(230, 120, 40))
    elif name == "cross":
        d.rectangle([x+10, y+3, x+14, y+21], fill=c)
        d.rectangle([x+3, y+8, x+21, y+12], fill=c)
    elif name == "heli":
        d.ellipse([x+4, y+10, x+18, y+17], outline=c, width=2)
        d.line([x+18, y+13, x+22, y+13], fill=c, width=2)
        d.line([x+2, y+6, x+22, y+6], fill=c, width=2)
        d.line([x+11, y+17, x+11, y+21], fill=c, width=2)
        d.line([x+7, y+21, x+15, y+21], fill=c, width=2)
    elif name == "gavel":
        d.line([x+4, y+20, x+20, y+4], fill=c, width=3)
        d.rectangle([x+14, y+2, x+21, y+8], fill=c)
        d.rectangle([x+3, y+13, x+10, y+19], fill=c)
        d.rectangle([x+3, y+21, x+13, y+23], fill=c)
    elif name == "wave":
        d.line([x+2, y+12, x+7, y+12, x+9, y+5, x+12, y+19, x+14, y+8, x+16, y+12, x+22, y+12], fill=c, width=2)
    elif name == "eustars":
        import math
        for i in range(8):
            a = i*math.pi/4
            d.ellipse([x+12+7*math.cos(a)-1, y+12+7*math.sin(a)-1,
                       x+12+7*math.cos(a)+1, y+12+7*math.sin(a)+1], fill=c)
        d.ellipse([x+10, y+10, x+14, y+14], fill=c)
    elif name == "chart":
        d.line([x+3, y+21, x+21, y+21], fill=c, width=2)
        d.line([x+5, y+18, x+10, y+12, x+14, y+15, x+20, y+5], fill=c, width=2)
        d.polygon([(x+20, y+5), (x+16, y+5), (x+20, y+9)], fill=c)
    elif name == "bank":
        d.polygon([(x+12, y+2), (x+22, y+9), (x+2, y+9)], fill=c)
        for bx in (4, 10, 16):
            d.rectangle([x+bx, y+12, x+bx+2, y+19], fill=c)
        d.rectangle([x+2, y+19, x+22, y+22], fill=c)
    elif name == "note":
        d.rectangle([x+4, y+5, x+20, y+19], outline=c, width=2)
        d.ellipse([x+10, y+9, x+14, y+15], outline=c, width=2)
    elif name == "rig":
        d.line([x+6, y+21, x+10, y+5, x+14, y+5, x+18, y+21], fill=c, width=2)
        d.line([x+4, y+14, x+20, y+14], fill=c, width=2)
        d.line([x+12, y+5, x+12, y+2], fill=c, width=2)
    elif name == "helmet":
        d.arc([x+4, y+5, x+20, y+19], 180, 360, fill=c, width=2)
        d.rectangle([x+2, y+17, x+22, y+20], fill=c)
    elif name == "wheat":
        d.line([x+12, y+5, x+12, y+22], fill=c, width=2)
        for yy in (6, 10, 14):
            d.ellipse([x+7, y+yy, x+11, y+yy+4], fill=c)
            d.ellipse([x+13, y+yy, x+17, y+yy+4], fill=c)
    elif name == "target":
        d.ellipse([x+3, y+3, x+21, y+21], outline=c, width=2)
        d.ellipse([x+8, y+8, x+16, y+16], outline=c, width=2)
        d.ellipse([x+11, y+11, x+13, y+13], fill=c)
    elif name == "scales":
        d.line([x+12, y+3, x+12, y+19], fill=c, width=2)
        d.line([x+4, y+6, x+20, y+6], fill=c, width=2)
        d.polygon([(x+4, y+6), (x+1, y+14), (x+7, y+14)], outline=c)
        d.polygon([(x+20, y+6), (x+17, y+14), (x+23, y+14)], outline=c)
        d.rectangle([x+8, y+19, x+16, y+22], fill=c)
    elif name == "plane":
        d.polygon([(x+3, y+13), (x+13, y+10), (x+21, y+4), (x+19, y+11),
                   (x+15, y+14), (x+13, y+20), (x+10, y+15), (x+4, y+16)], fill=c)
    elif name == "lock":
        d.rectangle([x+5, y+10, x+19, y+21], outline=c, width=2)
        d.arc([x+8, y+3, x+16, y+12], 180, 360, fill=c, width=2)
        d.ellipse([x+11, y+13, x+13, y+16], fill=c)
    elif name == "boat":
        d.polygon([(x+3, y+14), (x+21, y+14), (x+17, y+21), (x+7, y+21)], fill=c)
        d.line([x+12, y+3, x+12, y+14], fill=c, width=2)
        d.polygon([(x+12, y+4), (x+19, y+13), (x+12, y+13)], fill=c)
    elif name == "mega":
        d.polygon([(x+3, y+9), (x+17, y+4), (x+17, y+18), (x+3, y+14)], fill=c)
        d.rectangle([x+17, y+8, x+21, y+14], fill=c)
        d.arc([x+19, y+5, x+23, y+18], 270, 90, fill=c, width=2)
    elif name == "bike":
        d.ellipse([x+2, y+14, x+9, y+21], outline=c, width=2)
        d.ellipse([x+15, y+14, x+22, y+21], outline=c, width=2)
        d.line([x+5, y+17, x+12, y+8, x+18, y+17], fill=c, width=2)
        d.line([x+12, y+8, x+16, y+8], fill=c, width=2)
    elif name == "ball":
        d.ellipse([x+4, y+4, x+20, y+20], outline=c, width=2)
        d.arc([x+7, y+6, x+13, y+18], 270, 90, fill=c, width=2)
        d.arc([x+11, y+6, x+17, y+18], 90, 270, fill=c, width=2)
    elif name == "tennis":
        d.ellipse([x+4, y+4, x+20, y+20], outline=c, width=2)
        d.arc([x+4, y+4, x+14, y+20], 270, 90, fill=c, width=2)
        d.arc([x+10, y+4, x+20, y+20], 90, 270, fill=c, width=2)
    elif name == "soccer":
        d.ellipse([x+4, y+4, x+20, y+20], outline=c, width=2)
        d.polygon([(x+12, y+9), (x+15, y+12), (x+13, y+15), (x+11, y+15), (x+9, y+12)], fill=c)
    elif name == "hockey":
        d.line([x+6, y+4, x+18, y+18], fill=c, width=2)
        d.line([x+18, y+18, x+21, y+18], fill=c, width=2)
        d.ellipse([x+4, y+18, x+8, y+22], fill=c)
    elif name == "shirt":
        d.polygon([(x+6, y+4), (x+10, y+4), (x+14, y+4), (x+18, y+4), (x+21, y+9),
                   (x+18, y+11), (x+17, y+21), (x+7, y+21), (x+6, y+11), (x+3, y+9)], fill=c)
    elif name == "bottle":
        d.rectangle([x+10, y+2, x+14, y+6], fill=c)
        d.rectangle([x+8, y+6, x+16, y+21], outline=c, width=2)
        d.line([x+8, y+12, x+16, y+12], fill=c, width=2)
    elif name == "shield":
        d.polygon([(x+5, y+3), (x+19, y+3), (x+19, y+12), (x+12, y+21), (x+5, y+12)], outline=c, width=2)
        d.text((x+12, y+10), "!", font=F_B(10), fill=c, anchor="mm")
    elif name == "shuttle":
        d.polygon([(x+7, y+3), (x+17, y+3), (x+14, y+12), (x+10, y+12)], fill=c)
        d.ellipse([x+9, y+12, x+15, y+18], outline=c, width=2)
        d.line([x+12, y+18, x+12, y+22], fill=c, width=2)
    else:
        d.ellipse([x+5, y+5, x+19, y+19], outline=c, width=2)

def icon_scaled(img, name, x, y, c, size=27):
    """Draw one of the icon() pictograms at an arbitrary pixel size.

    Renders the 24x24 pictogram onto a transparent tile, rescales it,
    and pastes it onto img, so the pictogram code itself stays untouched.
    """
    tile = Image.new("RGBA", (24, 24), (0, 0, 0, 0))
    icon(ImageDraw.Draw(tile), name, 0, 0, c)
    if size != 24:
        tile = tile.resize((size, size), Image.LANCZOS)
    img.paste(tile, (int(x), int(y)), tile)

# second pictogram for the first 10 grid stories (headline order)
SECOND_ICONS = ["chart", "flag", "bank", "mega", "flag",
                "plane", "scales", "shield", "helmet", "cross"]
# small pictogram beside each BY THE NUMBERS figure
NUM_ICONS = ["target", "cart", "cross", "helmet", "chart",
             "plane", "wave", "heli", "gavel", "boat"]

# ------------------------------------------------------------------ lead scenes
def scene_blast(d, x, y, w, h):
    # dusk sky over Asadabad; school at left, blast cloud at right
    d.rectangle([x, y, x+w, y+h], fill=(38, 48, 66))
    d.rectangle([x, y+h-6, x+w, y+h], fill=(74, 84, 70))
    # tree at far left
    d.rectangle([x+6, y+h-18, x+9, y+h-6], fill=(90, 60, 30))
    d.ellipse([x+1, y+h-28, x+15, y+h-14], fill=(50, 110, 60))
    # school building with red roof
    d.rectangle([x+16, y+h-36, x+w-112, y+h-6], fill=(232, 222, 190))
    d.polygon([(x+12, y+h-36), (x+w-108, y+h-36), (x+w-120, y+h-48), (x+24, y+h-48)], fill=(176, 42, 32))
    for wx in range(5):
        wx0 = x+24+wx*20
        d.rectangle([wx0, y+h-30, wx0+10, y+h-20], fill=(250, 220, 90))
        if wx in (1, 3):  # cracked windows
            d.line([wx0, y+h-30, wx0+10, y+h-20], fill=(60, 60, 60), width=1)
            d.line([wx0+10, y+h-30, wx0, y+h-20], fill=(60, 60, 60), width=1)
    # door, set in the gap between two windows
    d.rectangle([x+w-149, y+h-22, x+w-139, y+h-6], fill=(90, 60, 40))
    # smoke plumes rising above the blast
    for sx, sy, r in ((w-92, 8, 8), (w-72, 9, 8), (w-52, 7, 7), (w-34, 12, 6)):
        d.ellipse([x+sx-r, y+sy-r, x+sx+r, y+sy+r], fill=(150, 150, 150))
    # big explosion cloud: layered fireballs
    for cx, cy, r, col in ((w-84, 24, 16, (250, 200, 90)), (w-64, 20, 17, (250, 180, 60)),
                           (w-44, 24, 16, (240, 110, 40)), (w-70, 34, 15, (230, 90, 30)),
                           (w-50, 36, 13, (250, 160, 50)), (w-90, 34, 11, (240, 140, 60))):
        d.ellipse([x+cx-r, y+cy-r, x+cx+r, y+cy+r], fill=col)
    # flame tongues licking up from the cloud
    d.polygon([(x+w-74, y+2), (x+w-66, y+14), (x+w-58, y+2)], fill=(255, 220, 80))
    d.polygon([(x+w-52, y+4), (x+w-46, y+14), (x+w-40, y+4)], fill=(255, 200, 60))
    # debris flying out of the blast
    for dx, dy in ((w-104, 14), (w-24, 44), (w-112, 30), (w-30, 10)):
        d.rectangle([x+dx, y+dy, x+dx+4, y+dy+2], fill=(40, 40, 40))
    # smoke column hugging the ground, right side
    d.ellipse([x+w-42, y+32, x+w-14, y+h-6], fill=(120, 120, 120))
    # ambulance arriving at bottom right
    ax0, ay0 = x+w-88, y+h-20
    d.rectangle([ax0, ay0, ax0+34, ay0+12], fill=(245, 245, 245))
    d.rectangle([ax0+34, ay0+4, ax0+46, ay0+12], fill=(245, 245, 245))
    d.rectangle([ax0+12, ay0+2, ax0+14, ay0+10], fill=(200, 40, 30))
    d.rectangle([ax0+8, ay0+5, ax0+18, ay0+7], fill=(200, 40, 30))
    d.ellipse([ax0+6, ay0+10, ax0+12, ay0+16], fill=(30, 30, 30))
    d.ellipse([ax0+34, ay0+10, ax0+40, ay0+16], fill=(30, 30, 30))

def scene_jet(d, x, y, w, h):
    # pale sky; school and trees at left, three jets in formation
    d.rectangle([x, y, x+w, y+h], fill=(214, 226, 232))
    d.rectangle([x, y+h-14, x+w, y+h], fill=(120, 140, 110))
    # school with door and a flag on the roof
    d.rectangle([x+14, y+h-42, x+92, y+h-14], fill=(240, 230, 200))
    d.polygon([(x+10, y+h-42), (x+96, y+h-42), (x+84, y+h-52), (x+22, y+h-52)], fill=(90, 90, 110))
    for wx in range(4):
        wx0 = x+22+wx*18
        d.rectangle([wx0, y+h-36, wx0+10, y+h-26], fill=(60, 60, 80))
    d.rectangle([x+50, y+h-24, x+60, y+h-14], fill=(140, 40, 40))
    d.line([x+52, y+h-62, x+52, y+h-52], fill=(60, 60, 60), width=2)
    d.polygon([(x+52, y+h-62), (x+64, y+h-59), (x+52, y+h-56)], fill=(176, 42, 32))
    # trees
    for tx in (x+104, x+122):
        d.rectangle([tx, y+h-28, tx+3, y+h-14], fill=(90, 60, 30))
        d.ellipse([tx-6, y+h-38, tx+10, y+h-24], fill=(70, 120, 70))
    # jets in formation with contrails
    def jet(jx, jy, s, col=(40, 50, 70)):
        pts = [(0, 8), (52, 0), (58, 4), (20, 10), (52, 12), (58, 14), (0, 10)]
        d.polygon([(jx+px*s, jy+py*s) for px, py in pts], fill=col)
        d.line([jx-26*s, jy+6*s, jx, jy+7*s], fill=(255, 255, 255), width=2)
    jet(x+w-118, y+12, 0.9)
    jet(x+w-168, y+26, 0.55, (70, 80, 100))
    jet(x+w-66, y+30, 0.55, (70, 80, 100))
    # smoke columns rising from the ground
    for sx, sh in ((138, 30), (160, 38), (184, 26), (206, 34)):
        d.ellipse([x+sx, y+h-14-sh, x+sx+22, y+h-8], fill=(150, 150, 150))
        d.ellipse([x+sx+5, y+h-14-sh-8, x+sx+19, y+h-14-sh+4], fill=(170, 170, 170))
    # birds in the far sky
    for bx, by in ((30, 10), (44, 16)):
        d.line([x+bx-4, y+by, x+bx, y+by-3, x+bx+4, y+by], fill=(60, 60, 60), width=1)

def scene_drones(d, x, y, w, h):
    # night sky over the front: stars, moon glow, drone swarm, flak
    d.rectangle([x, y, x+w, y+h], fill=(16, 28, 52))
    import random
    rnd = random.Random(28)
    for _ in range(36):
        sx = x + rnd.randint(6, w-6)
        sy = y + rnd.randint(4, h//2)
        d.ellipse([sx-1, sy-1, sx+1, sy+1], fill=(255, 255, 220))
    # moon with glow, top right
    mx, my = x+w-34, y+26
    d.ellipse([mx-26, my-26, mx+26, my+26], fill=(52, 62, 96))
    d.ellipse([mx-18, my-18, mx+18, my+18], fill=(200, 200, 180))
    d.ellipse([mx-12, my-12, mx+12, my+12], fill=(240, 240, 210))
    # dark ground silhouette
    d.polygon([(x, y+h), (x, y+h-8), (x+80, y+h-12), (x+160, y+h-7), (x+w, y+h-10), (x+w, y+h)], fill=(10, 16, 30))
    # drone swarm in two staggered rows, with light trails
    for row, (dy, count) in enumerate(((22, 8), (40, 6))):
        for i in range(count):
            dx = x + 28 + i*18 + (9 if row else 0)
            d.line([dx-14, y+dy+1, dx-5, y+dy+1], fill=(150, 120, 50), width=1)
            d.ellipse([dx-3, y+dy-3, dx+3, y+dy+3], fill=(255, 210, 80))
            d.ellipse([dx-1, y+dy-1, dx+1, y+dy+1], fill=RED)
    # anti-air burst stars
    import math
    for bx, by, r in ((x+58, y+52, 6), (x+138, y+46, 7), (x+198, y+54, 5)):
        pts = []
        for k in range(8):
            a = k*math.pi/4
            rr = r if k % 2 == 0 else r*0.4
            pts.append((bx+rr*math.cos(a), by+rr*math.sin(a)))
        d.polygon(pts, fill=(255, 170, 60))
    # searchlight beams from the ground
    d.line([x+20, y+h, x+70, y+10], fill=(120, 140, 180), width=3)
    d.line([x+w-16, y+h, x+w-70, y+14], fill=(120, 140, 180), width=3)
    # tracer fire from the ground
    for tx in (x+40, x+110, x+180, x+215):
        d.line([tx, y+h, tx+14, y+18], fill=(255, 180, 60), width=2)
        d.ellipse([tx-2, y+h-8, tx+2, y+h-4], fill=(255, 220, 100))

def scene_ballot(d, x, y, w, h):
    # polling station: big ballot box, papers, voter queue, jets overhead
    d.rectangle([x, y, x+w, y+h], fill=(232, 240, 246))
    d.rectangle([x, y+h-6, x+w, y+h], fill=(200, 210, 200))
    # ballot box, larger, with a white check on its front
    d.rectangle([x+14, y+h-36, x+104, y+h-6], fill=(22, 50, 79))
    d.rectangle([x+8, y+h-44, x+110, y+h-36], fill=(176, 42, 32))
    d.rectangle([x+52, y+h-48, x+66, y+h-44], fill=(22, 50, 79))
    d.line([x+28, y+h-22, x+36, y+h-14, x+52, y+h-28], fill=(255, 255, 255), width=3)
    # paper sliding into the slot
    d.polygon([(x+56, y+8), (x+76, y+8), (x+70, y+h-44), (x+60, y+h-44)], fill=(255, 255, 255))
    d.line([x+60, y+16, x+72, y+16], fill=RED, width=2)
    d.line([x+60, y+22, x+72, y+22], fill=INK, width=2)
    # two more ballots floating in
    d.polygon([(x+94, y+2), (x+110, y+5), (x+106, y+20), (x+90, y+17)], fill=(255, 255, 255))
    d.line([x+96, y+9, x+103, y+14], fill=RED, width=2)
    d.polygon([(x+116, y+4), (x+132, y+8), (x+128, y+24), (x+112, y+20)], fill=(255, 255, 255))
    d.line([x+118, y+11, x+126, y+17], fill=TEAL, width=2)
    # jets overhead with contrails
    for jx, jy, s in ((x+168, y+8, 0.7), (x+204, y+16, 0.55)):
        d.polygon([(jx, jy+8*s), (jx+52*s, jy), (jx+58*s, jy+4*s), (jx+20*s, jy+10*s),
                   (jx+52*s, jy+12*s), (jx+58*s, jy+14*s), (jx, jy+10*s)], fill=(60, 70, 90))
        d.line([jx-20*s, jy+6*s, jx, jy+7*s], fill=(255, 255, 255), width=2)
    # voter queue: three simple figures
    for qx, qy, col in ((132, h-32, TEAL), (152, h-36, (176, 42, 32)), (170, h-30, NAVY)):
        d.ellipse([x+qx-5, y+qy-12, x+qx+5, y+qy-2], fill=(240, 200, 160))
        d.polygon([(x+qx-7, y+qy), (x+qx+7, y+qy), (x+qx+9, y+h-6), (x+qx-9, y+h-6)], fill=col)
    # VOTE sign board between box and queue
    d.rectangle([x+107, y+h-26, x+125, y+h-10], fill=(255, 252, 244), outline=NAVY, width=1)
    d.text((x+116, y+h-22), "VOTE", font=F_B(7), fill=NAVY, anchor="ma")
    # flag stripes at right
    for i, col in enumerate(((176, 42, 32), (255, 255, 255), (22, 50, 79))):
        d.rectangle([x+w-58, y+34+i*7, x+w-14, y+41+i*7], fill=col)

SCENES = {"blast": scene_blast, "jet": scene_jet, "drones": scene_drones, "ballot": scene_ballot}

# ------------------------------------------------------------------ map
NA = [(-168,66),(-140,70),(-125,72),(-110,73),(-95,80),(-85,70),(-80,73),(-65,60),(-55,52),(-60,45),(-70,42),(-75,35),(-80,32),(-85,30),(-90,21),(-95,19),(-97,16),(-105,20),(-110,23),(-115,28),(-125,40),(-125,49),(-140,60),(-155,58),(-165,60)]
SA = [(-80,10),(-75,10),(-70,12),(-60,8),(-52,5),(-50,0),(-40,-5),(-35,-8),(-40,-20),(-48,-28),(-55,-35),(-65,-40),(-70,-52),(-73,-50),(-73,-40),(-72,-20),(-80,-5),(-81,0)]
AF = [(-17,15),(-10,30),(-5,35),(10,37),(20,32),(30,31),(35,28),(43,12),(51,11),(48,0),(40,-10),(35,-20),(30,-30),(20,-35),(15,-30),(12,-18),(9,-5),(9,4),(-8,5),(-15,11)]
EU = [(-10,36),(-9,43),(-2,48),(-5,50),(0,51),(5,53),(8,57),(10,59),(18,56),(21,55),(24,59),(28,60),(30,70),(40,68),(45,60),(40,55),(35,50),(30,46),(28,45),(23,40),(19,42),(12,44),(8,44),(3,42),(0,39),(-2,37),(-9,37)]
AS = [(30,70),(45,68),(60,69),(75,73),(90,75),(110,76),(130,72),(160,70),(178,66),(170,60),(162,56),(158,52),(142,50),(140,40),(130,35),(127,35),(122,30),(120,25),(110,20),(105,10),(100,8),(98,12),(95,16),(90,22),(85,20),(80,15),(75,8),(72,20),(68,23),(62,25),(57,26),(52,28),(48,30),(44,30),(40,35),(36,36),(30,36),(28,41),(30,45),(30,60)]
AU = [(113,-22),(114,-30),(115,-35),(120,-34),(129,-32),(132,-32),(137,-35),(140,-38),(145,-38),(150,-37),(153,-32),(153,-27),(150,-23),(146,-19),(142,-15),(142,-11),(137,-12),(135,-15),(132,-12),(130,-13),(126,-14),(122,-17),(118,-20)]
CONTINENTS = [NA, SA, AF, EU, AS, AU]

# (lon, lat, label, dx, dy) label offset from pin
PINS = [
    (69, 35, "KUNAR", -6, -14),
    (94, 20, "MAGWAY", -10, 13),
    (121, 25, "TAIPEI", -8, -14),
    (37, 56, "MOSCOW", -14, -14),
    (31, 50, "KYIV", -26, 10),
    (47, 25, "RIYADH", -12, 13),
    (34, 31, "GAZA", -30, -2),
    (-75, -9, "LIMA", -28, -2),
    (37, -1, "NAIROBI", -12, 13),
    (149, -35, "CANBERRA", -52, -2),
    (13, 52, "BERLIN", -8, -14),
    (20, 41, "TIRANA", -10, 13),
    (0, 51, "LONDON", -40, -2),
    (2, 49, "PARIS", -34, 10),
    (-77, 39, "WASHINGTON", -58, -14),
    (158, 53, "KAMCHATKA", -64, 10),
    (77, 28, "DELHI", -8, -14),
    (-4, 40, "MADRID", -44, 10),
]

def draw_map(d, img, x, y, w, h):
    d.rectangle([x, y, x+w, y+h], fill=SEA)
    def proj(lon, lat):
        px = x + (lon + 170) / 360.0 * w
        py = y + (75 - lat) / 130.0 * h
        return (px, py)
    for cont in CONTINENTS:
        pts = [proj(lon, lat) for lon, lat in cont]
        d.polygon(pts, fill=LAND, outline=LANDLINE)
    # graticule
    for lon in range(-150, 181, 30):
        px = x + (lon + 170) / 360.0 * w
        d.line([px, y, px, y+h], fill=(255, 255, 255), width=1)
    f = F_B(8)
    for lon, lat, label, dx, dy in PINS:
        px, py = proj(lon, lat)
        d.ellipse([px-3, py-3, px+3, py+3], fill=RED, outline=(255, 255, 255))
        d.text((px+dx, py+dy), label, font=f, fill=NAVY,
               stroke_width=2, stroke_fill=(255, 255, 255))
    # drawn icons: blast star over Kunar, plane over Kyiv, boat at Hormuz
    kx, ky = proj(69, 35)
    icon_scaled(img, "star", kx-26, ky-36, (230, 90, 30), 20)
    vx, vy = proj(31, 50)
    icon_scaled(img, "plane", vx+10, vy+12, (250, 200, 60), 20)
    hx, hy = proj(60, 23)
    icon_scaled(img, "boat", hx-9, hy-24, TEAL, 18)

# ------------------------------------------------------------------ layout
def build():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    M = 10  # margin

    # ---- masthead (y 0..84)
    d.rectangle([0, 0, W, 84], fill=NAVY)
    text(d, 14, 6, "THE WORLD IN ONE DAY", F_SERIF_B(38), fill=(255, 252, 244))
    text(d, 14, 52, "Saturday 28 November 2026", F_B(19), fill=(250, 210, 90))
    text(d, W-14, 12, "49 STORIES", F_B(17), fill=(255, 252, 244), anchor="ra")
    text(d, W-14, 34, "11 REGIONS  •  10 FIELDS", F_B(12), fill=(200, 220, 235), anchor="ra")
    text(d, W-14, 54, "ALL EVENTS OF SATURDAY 28 NOVEMBER", F_B(11), fill=(250, 210, 90), anchor="ra")
    d.rectangle([0, 84, W, 88], fill=RED)

    # ---- lead cards (y 94..270)
    ly, lh = 94, 176
    cw = (W - 2*M - 3*8) // 4
    for i, (head, sub, scene, region) in enumerate(LEADS):
        x = M + i * (cw + 8)
        d.rectangle([x, ly, x+cw, ly+lh], fill=CREAM, outline=LINE, width=1)
        d.rectangle([x, ly, x+cw, ly+5], fill=RED)
        SCENES[scene](d, x+1, ly+6, cw-2, 62)
        d.rectangle([x, ly+68, x+cw, ly+69], fill=LINE)
        text(d, x+8, ly+74, region, F_B(8), fill=RED)
        for j, ln in enumerate(wrap(d, head, F_B(13), cw-16)):
            text(d, x+8, ly+88+j*16, ln, F_B(13), fill=INK)
        nlines = len(wrap(d, head, F_B(13), cw-16))
        for j, ln in enumerate(wrap(d, sub, F_R(10), cw-16)):
            text(d, x+8, ly+88+nlines*16+2+j*13, ln, F_R(10), fill=(60, 60, 60))

    # ---- map + numbers (y 276..452)
    my, mh = 276, 176
    mw = 636
    d.rectangle([M, my, M+mw, my+mh], fill=SEA, outline=LINE, width=1)
    text(d, M+8, my+5, "WHERE IT HAPPENED", F_B(10), fill=NAVY)
    draw_map(d, img, M+2, my+20, mw-4, mh-22)
    nx = M + mw + 8
    nw = W - M - nx
    d.rectangle([nx, my, nx+nw, my+mh], fill=CREAM, outline=LINE, width=1)
    text(d, nx+8, my+5, "BY THE NUMBERS", F_B(10), fill=RED)
    colw = (nw - 16) // 2
    for i, (num, label) in enumerate(NUMBERS):
        cx = nx + 8 + (i % 2) * colw
        cy = my + 24 + (i // 2) * 29
        text(d, cx, cy, num, F_B(15), fill=NAVY)
        for j, ln in enumerate(wrap(d, label, F_R(8), colw-6)):
            text(d, cx, cy+17+j*10, ln, F_R(8), fill=(70, 70, 70))
        icon_scaled(img, NUM_ICONS[i], cx+colw-22, cy+1, TEAL, 14)
        if i % 2 == 0:
            d.line([nx+8+colw-4, cy+2, nx+8+colw-4, cy+26], fill=LINE, width=1)

    # ---- story grid (y 458..898): 5 rows x 9 cols = 45 cells
    gy, gh = 458, 440
    second_count = [0]
    cols, rows = 9, 5
    cellw = (W - 2*M - (cols-1)*6) // cols
    cellh = (gh - (rows-1)*6) // rows
    for i, (head, detail, ic, region) in enumerate(GRID):
        r, c = divmod(i, cols)
        x = M + c * (cellw + 6)
        y = gy + r * (cellh + 6)
        d.rectangle([x, y, x+cellw, y+cellh], fill=CREAM, outline=LINE, width=1)
        icon_scaled(img, ic, x+4, y+4, NAVY, 27)
        text(d, x+30, y+6, region, F_B(7), fill=RED)
        hl = wrap(d, head, F_B(9), cellw-10)
        for j, ln in enumerate(hl[:2]):
            text(d, x+5, y+26+j*12, ln, F_B(9), fill=INK)
        dl = wrap(d, detail, F_R(8), cellw-10)
        for j, ln in enumerate(dl[:2]):
            text(d, x+5, y+26+len(hl[:2])*12+1+j*10, ln, F_R(8), fill=(70, 70, 70))
        # second tiny pictogram on the top-10 stories, where it fits
        if i < 10:
            if dl and d.textlength(dl[-1], font=F_R(8)) < 68:
                icon_scaled(img, SECOND_ICONS[i], x+cellw-16, y+cellh-15, TEAL, 12)
                second_count[0] += 1
            elif d.textlength(region, font=F_B(7)) < 45:
                icon_scaled(img, SECOND_ICONS[i], x+cellw-16, y+4, TEAL, 12)
                second_count[0] += 1

    # ---- UTC timeline (y 904..950)
    ty, th = 904, 46
    d.rectangle([M, ty, W-M, ty+th], fill=NAVY)
    text(d, M+8, ty+5, "THE DAY IN UTC  (approx.)", F_B(10), fill=(250, 210, 90))
    seg = (W - 2*M - 16) // len(TIMELINE)
    for i, (t, label) in enumerate(TIMELINE):
        cx = M + 8 + i * seg + seg // 2
        text(d, cx, ty+20, t, F_B(10), fill=(255, 252, 244), anchor="ma")
        text(d, cx, ty+33, label, F_R(8), fill=(200, 220, 235), anchor="ma")
        d.ellipse([cx-2, ty+16, cx+2, ty+20], fill=(250, 210, 90))
        if i < len(TIMELINE) - 1:
            d.line([cx+2, ty+18, cx+seg-2, ty+18], fill=(120, 150, 180), width=1)

    # ---- date check (y 956..1000)
    dy, dh = 956, 44
    d.rectangle([M, dy, W-M, dy+dh], fill=(255, 252, 244), outline=RED, width=2)
    text(d, M+8, dy+4, "DATE CHECK  —  SATURDAY 28 NOVEMBER 2026", F_B(10), fill=RED)
    cwid = (W - 2*M - 16) // 5
    for i, item in enumerate(DATECHECK):
        cx = M + 8 + (i % 5) * cwid
        cy = dy + 20 + (i // 5) * 12
        text(d, cx, cy, "✓ " + item, F_R(8), fill=TEAL)

    # ---- footer
    text(d, W//2, 1006, "All 49 stories happened or were first reported on Saturday 28 November 2026  •  Sources: AP, Reuters, AFP, Adobe Analytics",
         F_R(9), fill=(90, 90, 90), anchor="ma")
    print("second pictograms placed:", second_count[0])
    return img

if __name__ == "__main__":
    out = os.environ.get("OUT", "entry.png")
    img = build()
    img.save(out, "JPEG", quality=88, optimize=True)
    print(out, os.path.getsize(out), "bytes")

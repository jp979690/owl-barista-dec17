import zlib, struct, math, random, os
# Revision: composition re-checked at 1024x1024 before submission.
W = H = 1024
buf = bytearray(W * H * 3)
def setpx(x, y, c):
    if 0 <= x < W and 0 <= y < H:
        i = (y * W + x) * 3; buf[i:i+3] = bytes(c)
def rect(x, y, w, h, c):
    x, y = int(x), int(y)
    for yy in range(max(0, y), min(H, y + int(h))):
        i = (yy * W + max(0, x)) * 3
        n = min(W, x + int(w)) - max(0, x)
        if n > 0: buf[i:i+n*3] = bytes(c) * n
def ell(cx, cy, rx, ry, c):
    for yy in range(int(cy-ry), int(cy+ry)+1):
        if 0 <= yy < H:
            t = (yy-cy)/ry
            if abs(t) <= 1:
                dx = rx * math.sqrt(1-t*t)
                rect(cx-dx, yy, 2*dx, 1, c)
def circ(cx, cy, r, c): ell(cx, cy, r, r, c)
def rrect(x, y, w, h, r, c):
    for yy in range(int(y), int(y+h)):
        for xx in range(int(x), int(x+w)):
            qx = max(x+r-xx, 0, xx-(x+w-r)); qy = max(y+r-yy, 0, yy-(y+h-r))
            if qx*qx+qy*qy <= r*r: setpx(xx, yy, c)
def poly(pts, c):
    ys = [p[1] for p in pts]
    for yy in range(int(min(ys)), int(max(ys))+1):
        xs = []
        for i in range(len(pts)):
            x1, y1 = pts[i]; x2, y2 = pts[(i+1) % len(pts)]
            if (y1 <= yy < y2) or (y2 <= yy < y1):
                xs.append(x1 + (yy-y1)*(x2-x1)/(y2-y1))
        xs.sort()
        for i in range(0, len(xs)-1, 2): rect(xs[i], yy, xs[i+1]-xs[i], 1, c)
def line(x1, y1, x2, y2, w, c):
    steps = max(1, int(math.hypot(x2-x1, y2-y1)))
    for i in range(steps+1):
        t = i/steps; circ(x1+(x2-x1)*t, y1+(y2-y1)*t, w/2, c)
def arc(cx, cy, rx, ry, a0, a1, w, c):
    steps = 90; prev = None
    for i in range(steps+1):
        a = math.radians(a0 + (a1-a0)*i/steps)
        p = (cx+rx*math.cos(a), cy+ry*math.sin(a))
        if prev: line(prev[0], prev[1], p[0], p[1], w, c)
        prev = p
def save(path):
    raw = b''.join(b'\x00' + bytes(buf[y*W*3:(y+1)*W*3]) for y in range(H))
    def chunk(t, d): return struct.pack('>I', len(d)) + t + d + struct.pack('>I', zlib.crc32(t+d) & 0xffffffff)
    png = b'\x89PNG\r\n\x1a\n' + chunk(b'IHDR', struct.pack('>IIBBBBB', W, H, 8, 2, 0, 0, 0))
    png += chunk(b'IDAT', zlib.compress(raw, 9)) + chunk(b'IEND', b'')
    os.makedirs(os.path.dirname(path), exist_ok=True)
    open(path, 'wb').write(png)

INK=(66,42,34); CREAM=(255,243,214); WALL=(246,222,184); BROWN=(146,96,58)
DBROWN=(104,66,40); TAN=(222,184,138); TEAL=(52,128,124); RED=(196,74,60)
GOLD=(232,168,76); WHITE=(255,252,244); COFFEE=(112,66,38); WOOD=(150,94,54)

# cozy morning cafe wall
rect(0,0,W,H,WALL)
rect(0,0,W,120,(238,204,158))
# window with sunrise (left)
rrect(44,70,250,330,26,INK); rrect(62,88,214,294,18,(255,224,158))
circ(140,190,54,GOLD); circ(140,190,40,(255,204,104))
ell(222,150,54,26,WHITE); ell(112,322,84,36,(240,178,116)); ell(228,348,58,28,(222,150,96))
rect(162,88,10,294,INK); rect(62,226,214,10,INK)
# hanging lamps
for x in (430,640,850):
    line(x,0,x,86,6,INK); poly([(x-52,140),(x+52,140),(x+24,84),(x-24,84)],TEAL)
    circ(x,152,20,(255,214,120)); circ(x,152,34,(255,232,170))
    poly([(x-52,140),(x+52,140),(x+24,84),(x-24,84)],TEAL); circ(x,146,14,(255,220,130))
# menu board (blank chalk squiggles, no text)
rrect(760,196,224,252,16,INK); rrect(776,212,192,220,10,(58,74,70))
for i in range(5):
    y=248+i*38; line(800,y,800+ (120 if i%2 else 150),y,7,CREAM); circ(936,y,8,GOLD)
# shelf of cups (left-mid)
rect(52,478,240,16,(120,76,44))
for x,col in [(78,RED),(140,TEAL),(202,GOLD)]:
    rrect(x,436,46,42,8,col); arc(x+52,457,14,13,-80,80,7,col)
# counter
rect(0,812,W,212,WOOD); rect(0,812,W,24,(186,122,70))
for y in (884,946): rect(0,y,W,5,(120,74,42))
# croissant plate (left on counter)
ell(150,872,104,30,WHITE); ell(150,864,88,24,CREAM)
ell(150,846,74,34,(214,142,66)); ell(104,852,34,24,(196,118,50)); ell(196,852,34,24,(196,118,50))
for x in (120,150,180): arc(x,838,16,18,200,340,6,(160,92,38))
# scattered coffee beans
rnd = random.Random(11)
for _ in range(26):
    x,y = rnd.randint(320,980), rnd.randint(850,990)
    ell(x,y,13,9,(96,56,34)); line(x-8,y,x+8,y,3,(60,34,20))

# --- sleepy owl (centre-left, big) ---
# ear tufts (ruffled)
poly([(268,300),(306,168),(372,262)],DBROWN); poly([(540,262),(606,168),(644,300)],DBROWN)
poly([(292,278),(314,208),(356,262)],BROWN); poly([(556,262),(598,208),(620,278)],BROWN)
# body
ell(456,548,216,272,INK); ell(456,540,204,260,BROWN)
# ruffled feather scallops on sides
for i in range(6):
    y=430+i*62
    arc(292,y,34,26,90,270,10,DBROWN); arc(620,y,34,26,-90,90,10,DBROWN)
# belly
ell(456,640,132,168,TAN)
for r in range(4):
    for cx in (392,456,520):
        arc(cx,560+r*58,30,22,20,160,7,(196,150,102))
# face disc
ell(456,382,168,142,INK); ell(456,378,156,132,CREAM)
ell(382,382,84,96,(255,248,228)); ell(530,382,84,96,(255,248,228))
# eyes: left wide & bleary, right half-shut
ell(382,382,52,58,WHITE); circ(388,396,26,INK); circ(380,386,9,WHITE)
arc(382,322,52,30,195,345,11,DBROWN)                      # droopy brow
ell(530,382,52,58,WHITE); circ(524,402,24,INK); circ(517,394,8,WHITE)
poly([(474,322),(586,322),(586,392),(474,404)],CREAM)    # heavy eyelid over right eye
line(478,398,582,388,10,INK)                              # eyelid edge
arc(530,322,52,30,195,345,11,DBROWN)
# sleepy bags + cheeks
arc(382,452,36,16,15,165,6,(214,170,128)); arc(530,452,36,16,15,165,6,(214,170,128))
ell(322,452,30,17,(244,158,140)); ell(590,452,30,17,(244,158,140))
# beak, slightly open yawn
poly([(428,428),(484,428),(456,478)],GOLD); ell(456,462,15,12,(150,70,50))
# tiny nightcap drooping (still half asleep)
poly([(372,268),(540,268),(620,150),(560,138),(500,214),(412,214)],RED)
circ(626,146,26,WHITE); rrect(362,252,188,34,16,WHITE)
# apron
poly([(356,560),(556,560),(586,812),(326,812)],TEAL)
poly([(356,560),(556,560),(566,622),(346,622)],(72,156,148))
line(386,560,410,478,16,TEAL); line(526,560,502,478,16,TEAL)   # neck straps
rrect(404,700,104,78,14,(40,104,100)); line(404,700,508,700,6,CREAM)
circ(456,662,20,WHITE); ell(456,662,12,8,COFFEE)               # coffee badge
# left wing holding a towel
ell(272,650,62,120,DBROWN); ell(280,646,48,104,BROWN)
poly([(238,700),(316,700),(300,812),(252,812)],WHITE)
for y in (732,762): line(246,y,308,y,6,RED)
# right wing reaching to the jug
line(600,620,706,540,66,DBROWN); line(600,620,706,540,50,BROWN)
for i in range(3): arc(640+i*26,596-i*22,24,18,-60,120,7,DBROWN)

# --- steamed-milk jug, tilted, pouring ---
poly([(676,470),(788,430),(812,540),(700,586)],INK)
poly([(686,478),(780,442),(800,532),(706,574)],(196,204,210))
poly([(780,442),(838,470),(800,532)],(170,180,188))       # spout
arc(688,520,42,52,90,270,13,INK); arc(688,520,42,52,90,270,7,(196,204,210))  # handle
ell(736,452,52,16,WHITE)                                   # milk surface
circ(712,548,26,BROWN)                                      # wing tip gripping jug
# milk stream curving down into the mug
prev=None
for i in range(41):
    t=i/40; x=826-70*t*t-10*t; y=478+252*t
    if prev: line(prev[0],prev[1],x,y,11,WHITE)
    prev=(x,y)
for x,y in [(790,560),(772,620),(758,676)]: circ(x,y,7,WHITE)

# --- big ceramic mug in foreground, crooked heart on the coffee ---
ell(700,972,238,40,(120,74,42))                            # shadow
ell(700,948,224,42,WHITE); ell(700,940,190,34,CREAM)       # saucer
poly([(528,742),(872,742),(842,934),(558,934)],INK)
poly([(540,750),(860,750),(832,922),(568,922)],RED)
arc(872,838,62,72,-80,80,26,INK); arc(872,838,62,72,-80,80,15,RED)  # handle
ell(700,746,172,56,WHITE)                                  # rim
ell(700,746,152,46,COFFEE)                                 # coffee surface
ell(700,746,152,46,COFFEE)
# crooked heart: big left lobe, small right lobe, point kicked sideways
ell(656,732,42,24,CREAM); ell(722,726,26,16,CREAM)
poly([(620,738),(748,730),(724,776)],CREAM)
poly([(620,738),(748,730),(724,776)],CREAM)
ell(664,730,30,15,WHITE)
# a stray milk blob + drip escaping the heart
circ(778,756,11,CREAM); line(752,748,772,754,7,CREAM)
# steam curls
for x in (622,700,778):
    arc(x,664,24,32,90,300,9,WHITE); arc(x+6,606,18,24,270,110,8,WHITE)
# feet peeking under apron on counter edge
ell(386,824,44,18,GOLD); ell(526,824,44,18,GOLD)
save('/output/entry.png')

#!/usr/bin/env python3
import zlib, struct, os, math
W=H=1024
buf=bytearray(W*H*3)
def px(x,y,c):
    x=int(x);y=int(y)
    if 0<=x<W and 0<=y<H:
        i=(y*W+x)*3;buf[i:i+3]=bytes(c)
def rect(x0,y0,x1,y1,c):
    for y in range(int(y0),int(y1)):
        for x in range(int(x0),int(x1)):px(x,y,c)
def ell(cx,cy,rx,ry,c):
    for y in range(int(cy-ry),int(cy+ry+1)):
        for x in range(int(cx-rx),int(cx+rx+1)):
            if ((x-cx)/rx)**2+((y-cy)/ry)**2<=1:px(x,y,c)
def circ(cx,cy,r,c):ell(cx,cy,r,r,c)
def oell(cx,cy,rx,ry,c,oc,w=7):
    ell(cx,cy,rx,ry,oc);ell(cx,cy,rx-w,ry-w,c)
def rrect(x0,y0,x1,y1,r,c):
    rect(x0+r,y0,x1-r,y1,c);rect(x0,y0+r,x1,y1-r,c)
    for cx,cy in [(x0+r,y0+r),(x1-r,y0+r),(x0+r,y1-r),(x1-r,y1-r)]:circ(cx,cy,r,c)
def orrect(x0,y0,x1,y1,r,c,oc,w=7):
    rrect(x0,y0,x1,y1,r,oc);rrect(x0+w,y0+w,x1-w,y1-w,max(4,r-w),c)
def poly(pts,c):
    ys=[p[1] for p in pts]
    for y in range(int(min(ys)),int(max(ys))+1):
        xs=[]
        n=len(pts)
        for i in range(n):
            x1,y1=pts[i];x2,y2=pts[(i+1)%n]
            if (y1<=y<y2) or (y2<=y<y1):
                xs.append(x1+(y-y1)*(x2-x1)/(y2-y1))
        xs.sort()
        for i in range(0,len(xs)-1,2):
            for x in range(int(xs[i]),int(xs[i+1])+1):px(x,y,c)
def line(x1,y1,x2,y2,w,c):
    d=max(abs(x2-x1),abs(y2-y1),1);steps=int(d*2)
    for i in range(steps+1):
        t=i/steps;circ(x1+(x2-x1)*t,y1+(y2-y1)*t,w/2,c)
def curve(pts,w,c):
    for i in range(len(pts)-1):line(pts[i][0],pts[i][1],pts[i+1][0],pts[i+1][1],w,c)

INK=(58,38,32);CREAM=(246,226,188);WALL=(250,235,205);FLOOR=(190,128,78)
TEAL=(28,132,138);TEALD=(18,96,104);TEALL=(62,168,170);ORANGE=(244,143,44)
ORANGED=(205,102,28);WHITE=(255,252,244);PINK=(244,150,158);RED=(214,70,62)

# room
rect(0,0,W,700,WALL);rect(0,700,W,H,FLOOR)
for i in range(7):line(0,730+i*44,W,712+i*44,4,(160,100,58))
for x in range(80,W,170):line(x,700,x-50,H,4,(160,100,58))
# window and picture, everyday detail
orrect(62,62,300,330,18,(178,220,228),INK,7)
line(181,70,181,322,8,INK);line(70,196,292,196,8,INK)
circ(128,128,34,(255,205,72));ell(238,132,48,24,WHITE);ell(238,268,44,16,WHITE)
orrect(742,58,952,238,14,(255,244,214),INK,7)
circ(847,128,48,(244,143,44));poly([(812,102),(826,62),(848,96)],ORANGE);poly([(882,102),(868,62),(846,96)],ORANGE)
circ(830,124,7,INK);circ(864,124,7,INK);curve([(832,150),(847,160),(862,150)],5,INK)
# rug
oell(560,902,470,112,(238,116,92),INK,7);ell(560,902,410,86,(248,178,112));ell(560,902,330,62,(238,116,92))

# sofa shadow, legs
ell(660,800,350,42,(120,72,44))
rect(382,742,420,812,INK);rect(892,742,930,812,INK)
# sofa back and arms
orrect(342,292,972,650,54,TEAL,INK,8)
orrect(318,452,452,778,52,TEALD,INK,8)
orrect(862,452,986,778,52,TEALD,INK,8)
# back cushions
orrect(452,330,656,560,36,TEALL,INK,6)
orrect(664,330,868,560,36,TEALL,INK,6)
# seat cushions
orrect(442,548,660,716,34,(42,150,154),INK,7)
orrect(660,548,878,716,34,(42,150,154),INK,7)
# cat shaped dent on right seat: darker cat silhouette pressed in
ell(770,632,82,42,(20,104,112));circ(842,600,34,(20,104,112))
poly([(818,582),(826,548),(846,576)],(20,104,112));poly([(862,582),(854,548),(836,576)],(20,104,112))
curve([(700,650),(660,626),(646,590)],20,(20,104,112))
# shredded left seat: white stuffing bursting, torn flaps
for cx,cy,r in [(500,600,42),(548,580,50),(598,606,44),(532,642,46),(590,650,38),(472,642,34)]:
    oell(cx,cy,r,r*0.72,WHITE,INK,5)
for pts in [[(452,566),(540,548),(500,620)],[(620,560),(656,640),(574,620)],[(470,700),(560,660),(610,712)]]:
    poly(pts,TEALD);curve(pts+[pts[0]],5,INK)
# claw marks everywhere: back, arm, seat edge
for base in [(500,400),(716,406),(902,552)]:
    x,y=base
    for k in range(3):
        curve([(x+k*30,y+k*8),(x+k*30-12,y+44+k*6),(x+k*30-26,y+84+k*4)],10,(240,250,246))
        curve([(x+k*30+6,y+k*8),(x+k*30-6,y+46+k*6),(x+k*30-19,y+84+k*4)],4,INK)
# orange fur tufts on sofa
for cx,cy in [(540,524),(782,486),(416,700),(640,438)]:
    for dx,dy in [(-30,-14),(-16,-6),(-2,-16),(12,-6),(26,-14),(-22,8),(-6,2),(10,8),(24,2)]:
        line(cx+dx,cy+dy,cx+dx+20,cy+dy+10,5,ORANGE)
# toppled cushion on floor front right
poly([(700,952),(962,902),(962,936),(700,986)],TEALD);curve([(700,952),(962,902),(962,936),(700,986),(700,952)],7,INK)
poly([(650,800),(910,760),(962,902),(700,952)],TEALL);curve([(650,800),(910,760),(962,902),(700,952),(650,800)],9,INK)
for k in range(3):curve([(740+k*48,828),(724+k*48,868),(714+k*48,904)],8,WHITE)
for cx,cy,r in [(700,790,30),(930,790,34),(820,940,30)]:oell(cx,cy,r,r*0.7,WHITE,INK,5)
# stuffing trail toward cat
for cx,cy,r in [(430,830,26),(360,872,22),(300,838,18),(500,900,20),(590,856,24)]:
    oell(cx,cy,r,r*0.7,WHITE,INK,4)

# CAT foreground left, huge, innocent
# tail curling around with white stuffing stuck
curve([(250,900),(120,920),(62,850),(96,782)],54,INK)
curve([(250,900),(120,920),(62,850),(96,782)],40,ORANGE)
for x,y in [(96,850),(128,900),(76,800)]:line(x,y,x+34,y-12,10,ORANGED)
oell(92,782,30,22,WHITE,INK,4)
# body sitting pear
oell(238,760,150,190,ORANGE,INK,8)
oell(238,800,92,128,(255,214,160),INK,5)
# haunches and front legs paws together primly
oell(128,888,72,58,ORANGE,INK,7);oell(348,888,72,58,ORANGE,INK,7)
orrect(188,742,232,928,22,ORANGE,INK,6);orrect(244,742,288,928,22,ORANGE,INK,6)
oell(210,934,48,30,WHITE,INK,6);oell(266,934,48,30,WHITE,INK,6)
for x in (192,210,228,248,266,284):line(x,922,x,946,4,INK)
# a single incriminating white puff on paw
oell(306,916,28,20,WHITE,INK,4)
# stripes body
for y in (650,700,750):
    curve([(120,y),(170,y+18),(150,y+44)],11,ORANGED);curve([(356,y),(306,y+18),(326,y+44)],11,ORANGED)
# head huge
# ears
poly([(116,430),(142,286),(238,386)],INK);poly([(130,414),(152,316),(220,384)],ORANGE);poly([(152,398),(164,344),(204,382)],PINK)
poly([(360,430),(334,286),(238,386)],INK);poly([(346,414),(324,316),(256,384)],ORANGE);poly([(324,398),(312,344),(272,382)],PINK)
oell(238,500,168,148,ORANGE,INK,8)
# forehead stripes
for x in (190,238,286):curve([(x,372),(x,414),(x-8,442)],11,ORANGED)
# muzzle white
oell(238,566,92,62,WHITE,INK,5)
# huge innocent eyes looking up at viewer, highlights
for cx in (172,304):
    oell(cx,492,44,54,WHITE,INK,6);circ(cx,478,30,(70,160,90));circ(cx,478,17,INK)
    circ(cx-10,464,9,WHITE);circ(cx+12,492,5,WHITE)
# raised brows of innocence
curve([(130,430),(150,418),(172,414),(194,418),(214,428)],7,INK);curve([(262,428),(282,418),(304,414),(326,418),(346,430)],7,INK)
# nose mouth tiny o of surprise, blush
poly([(222,548),(254,548),(238,568)],PINK);curve([(222,548),(254,548),(238,568),(222,548)],4,INK)
oell(238,594,17,22,(150,60,60),INK,5)
ell(112,556,34,20,(250,170,150));ell(364,556,34,20,(250,170,150))
# whiskers
for s in (-1,1):
    for dy in (-18,0,18):line(238+s*70,560+dy,238+s*176,548+dy*2,5,INK)
# halo of innocence, comic contrast
ell(238,252,104,30,(255,214,72));ell(238,252,78,18,WALL)
curve([(120,930),(64,902),(70,842)],44,INK);curve([(120,930),(64,902),(70,842)],32,ORANGE);line(62,876,96,862,9,ORANGED);oell(72,838,26,19,WHITE,INK,4)
# small toy mouse ignored nearby
oell(452,956,42,26,(150,150,170),INK,5);circ(492,946,18,(150,150,170));curve([(412,956),(376,976),(348,962)],6,PINK)

def chunk(t,d):return struct.pack(">I",len(d))+t+d+struct.pack(">I",zlib.crc32(t+d)&0xffffffff)
raw=b"".join(b"\x00"+bytes(buf[y*W*3:(y+1)*W*3]) for y in range(H))
png=b"\x89PNG\r\n\x1a\n"+chunk(b"IHDR",struct.pack(">IIBBBBB",W,H,8,2,0,0,0))+chunk(b"IDAT",zlib.compress(raw,9))+chunk(b"IEND",b"")
out="/output/entry.png" if os.path.isdir("/output") else "entry.png"
with open(out,"wb") as f:f.write(png)
print(out,len(png))

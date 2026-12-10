"""Draws the 34 original Ruins Run creatures (32x32 pixel art) and the app icons.
Usage: python3 tools/make_creatures.py   (needs Pillow)"""
from PIL import Image, ImageDraw
import colorsys, json, math, pathlib
ROOT=pathlib.Path(__file__).resolve().parent.parent/'outputs'/'assets'
OUT=ROOT/'creatures'; OUT.mkdir(parents=True,exist_ok=True)
N=32
def rgb(h): return tuple(int(h[i:i+2],16) for i in (1,3,5))
def tone(c,f):
    h,l,s=colorsys.rgb_to_hls(*[v/255 for v in c]); l=max(0,min(1,l*f))
    h=(h+(.02 if f<1 else -.015))%1
    return tuple(round(v*255) for v in colorsys.hls_to_rgb(h,l,s))
def tone_hex(h,f): return '#%02x%02x%02x'%tone(rgb(h),f)
class Art:
    def __init__(s): s.im=Image.new('RGBA',(N,N),(0,0,0,0))
    def _lay(s,fn,col,shade=True,edge=True):
        m=Image.new('1',(N,N),0); fn(ImageDraw.Draw(m)); M=m.load(); P=s.im.load(); c=rgb(col)
        on=lambda x,y:0<=x<N and 0<=y<N and M[x,y]
        pts=[(x,y) for y in range(N) for x in range(N) if M[x,y]]
        if not pts: return
        if edge:  # dark seam where a new part overlaps an older one
            for x,y in pts:
                for dx,dy in((1,0),(-1,0),(0,1),(0,-1)):
                    a,b=x+dx,y+dy
                    if 0<=a<N and 0<=b<N and not M[a,b] and P[a,b][3]: P[a,b]=tone(c,.5)+(255,)
        for x,y in pts:
            f=1
            if shade:
                if not on(x,y+1) or not on(x,y+2): f=.76
                elif not on(x,y-1) or (not on(x,y-2) and (x+y)%2==0): f=1.22
            P[x,y]=tone(c,f)+(255,)
    def e(s,cx,cy,rx,ry,col,**k): s._lay(lambda d:d.ellipse((cx-rx,cy-ry,cx+rx,cy+ry),fill=1),col,**k)
    def p(s,pts,col,**k): s._lay(lambda d:d.polygon(pts,fill=1),col,**k)
    def l(s,pts,col,w=1): s._lay(lambda d:d.line(pts,fill=1,width=w),col,shade=False,edge=False)
    def d(s,pts,col):
        for x,y in pts: s.im.putpixel((x,y),rgb(col)+(255,))
    def eye(s,x,y,big=True,iris='#20252b'):
        if big:
            s.d([(x+i,y+j) for i in range(3) for j in range(4)],'#fff8e2'); s.d([(x+i,y+j) for i in(1,2) for j in(1,2,3)],iris); s.d([(x+1,y+1)],'#ffffff')
        else: s.d([(x,y),(x+1,y),(x,y+1),(x+1,y+1)],iris); s.d([(x,y)],'#ffffff')
    def done(s,line='#23232f'):
        P=s.im.load(); o=s.im.copy(); Q=o.load()
        for y in range(N):
            for x in range(N):
                if not P[x,y][3] and any(0<=x+a<N and 0<=y+b<N and P[x+a,y+b][3] for a,b in((1,0),(-1,0),(0,1),(0,-1))): Q[x,y]=rgb(line)+(255,)
        return o
# All creatures face right (flight direction). t = stage 0,1,2
def moth(t,elder=False):
    a=Art(); w,w2,b=('#a7bf5a','#e3cf7a','#f0e3bb') if not elder else ('#d9a83e','#5c8f5a','#f6ecd0')
    k=t
    # far wing, near forewing, hindwing: broad, swept up and back
    a.p([(19,16),(17,5-k),(22,2),(24,7),(22,15)],tone_hex(w,.8))
    a.p([(17,18),(13,8-k),(7,3-k),(2,3-k),(1,8-k),(4,14),(10,18)],w)
    a.p([(16,19),(8,18),(3,21),(3,26+k),(8,28+k),(13,25)],w2)
    a.l([(15,17),(4,6)],tone_hex(w,.68)); a.l([(15,17),(9,7)],tone_hex(w,.68))
    if t: a.e(7,9,2.3,2.3,'#c9584a'); a.d([(7,9),(6,9),(7,8)],'#fff0c0'); a.d([(6,23),(7,23),(6,24),(7,24)],'#c9584a')
    if t==2: a.d([(3,6),(5,4),(9,5),(5,26),(8,26)],'#fff3b8')
    a.p([(20,16),(22,20),(16,27),(12,28),(13,24)],b); a.l([(14,24),(16,26)],'#c8ab72'); a.l([(16,21),(19,23)],'#c8ab72')
    a.e(21,17,3.6,3.6,'#fff6da'); a.e(24.5,14.5,3.8,3.6,b)
    a.l([(24,10),(25,6),(28,4)],'#7b5b3a'); a.l([(26,11),(28,8),(30,8)],'#7b5b3a')
    if t: a.d([(28,3),(29,4),(30,7),(30,9)],'#e8b94c')
    a.eye(25,13)
    if elder: a.p([(21,11),(20,5),(23,8),(25,4),(27,8),(30,6),(28,12)],'#f3cf58'); a.d([(25,9)],'#d1493f')
    return a.done()
def beetle(t):
    a=Art(); a.e(8,21,3.5+t,3+t*.8,'#ffe27a'); a.d([(7,20),(8,20)],'#fffbe0')
    if t: a.p([(13,14),(3,4),(9,3),(17,12)],'#bfe3dd')
    a.p([(15,14),(8,3),(15,2),(20,12)],'#d8f1ea')
    a.e(15,18,6+t*.8,5+t*.7,'#b0463f'); a.l([(10,17),(20,17)],'#7c2b31')
    if t: a.d([(13,15),(14,15),(17,20),(13,20),(14,20)],'#f2c14e')
    a.e(23,18,4,4,'#3d4459'); a.eye(23,16)
    if t==0: a.l([(23,13),(25,10)],'#3d4459')
    if t==1: a.p([(24,14),(26,8),(27,15)],'#3d4459')
    if t==2: a.p([(22,14),(23,6),(28,4),(26,8),(28,15)],'#3d4459'); a.p([(26,20),(30,18),(30,13),(28,16)],'#3d4459')
    a.l([(14,24),(13,27)],'#3d4459'); a.l([(18,24),(19,27)],'#3d4459')
    return a.done()
def owl(t):
    a=Art(); s,m='#8e978f','#6d8f52'; r=[7,8,9][t]
    a.p([(12,14),(2,8-t),(1,15),(5,22),(13,20)],'#737d78')
    if t: a.l([(4,12),(9,16)],'#5a645f'); a.l([(4,16),(9,19)],'#5a645f')
    a.e(16,18,r,r,s); a.e(17,22,r*.6,r*.45,'#c3c6b2')
    a.p([(11,12),(11,5),(16,10)],s); a.p([(19,10),(24,5),(24,13)],s)
    for x in(16,22): a.e(x,15,3,3,'#e6dfbf'); a.d([(x,14),(x+1,14),(x,15),(x+1,15),(x,16),(x+1,16)],'#2d3b3a'); a.d([(x,14)],'#ffffff')
    a.p([(19,17),(21,17),(20,20)],'#e0a23c',shade=False)
    a.d([(10,20),(11,21),(10,22),(12,24),(13,24)],m)
    if t: a.p([(9,12),(16,8),(23,11),(17,11),(12,14)],m)
    if t==2: a.l([(15,23),(19,23)],'#4fb3a5'); a.l([(17,21),(17,25)],'#4fb3a5'); a.p([(14,8),(17,2),(20,8)],'#4fb3a5')
    return a.done()
def bat(t):
    a=Art(); w='#5b3f63'
    a.p([(14,16),(8,5-t),(5,10),(1,8),(2,16),(1,21),(7,19),(9,23),(14,21)],w)
    if t: a.l([(8,6),(12,17)],'#8a6390'); a.l([(3,10),(12,18)],'#8a6390')
    a.e(18,18,6+t*.6,6+t*.5,'#f0993a'); a.e(20,20,4,3.5,'#f9cf63',edge=False)
    a.p([(13,13),(12,6-t),(18,11)],'#c9662f'); a.p([(19,11),(23,5-t),(24,13)],'#c9662f')
    a.eye(20,15); a.d([(23,21),(22,22)],'#fff8e2')
    if t: a.p([(17,11),(16,6),(21,8)],'#6faa4b')
    if t==2: a.p([(19,25),(17,30),(21,28)],'#6faa4b'); a.d([(12,18),(13,20),(14,22)],'#d1493f')
    return a.done()
def fish(t):
    a=Art(); c='#3f8fb5'
    a.p([(9,17),(1,10-t),(4,17),(1,25),(8,20)],'#e8775a')
    a.p([(17,15),(8,4-t),(5,9),(12,17)],'#a6dfe0')
    if t: a.p([(13,21),(7,29),(14,27),(18,22)],'#a6dfe0')
    a.e(17,18,9+t*.5,4.5+t*.8,c); a.e(19,20.5,7,2.4+t*.4,'#f2ead0',edge=False)
    a.eye(21,15); a.d([(26,19),(25,20)],'#1e4c66')
    a.p([(18,18),(12,24),(11,20)],'#7cc7d1')
    if t: a.d([(13,15),(15,14),(16,16),(14,17)],'#e9c352')
    if t==2: a.p([(14,13),(17,5),(21,8),(23,13)],'#e8775a'); a.l([(25,21),(27,25)],'#e9c352')
    return a.done()
def hummer(t):
    a=Art(); g=['#b65fb0','#8a5cc4','#5a64cf'][t]
    a.p([(10,19),(1,23),(3,27),(8,25),(13,22)],['#e592c4','#c48be6','#79b7f0'][t])
    if t: a.p([(9,22),(5,30),(11,27),(13,23)],['','#e592c4','#e592c4'][t])
    a.p([(15,16),(6,3),(12,3-min(t,1)),(19,13)],'#bff0e6'); 
    if t==2: a.p([(13,17),(2,9),(6,5),(16,14)],'#8fdcd6')
    a.e(15,19,5.5+t*.4,4.5+t*.3,g); a.e(21,14,4.3,4,g); a.p([(17,19),(22,18),(20,22),(16,23)],'#f2c14e')
    a.p([(24,13),(31,15),(24,16)],'#3b3f52'); a.eye(21,12,False,'#20252b')
    if t: a.p([(18,11),(17,5),(21,8),(22,11)],'#f2c14e')
    return a.done()
def snail(t):
    a=Art(); b='#e9c9a0'
    a.p([(13,11),(5,2),(10,1),(17,10)],'#cdeee6'); a.p([(15,10),(13,1),(19,1),(19,10)],'#e4f8f1')
    a.p([(3,26),(8,22),(22,22),(22,13),(28,13),(28,24),(25,27),(3,27)],b)
    a.l([(23,13),(22,8)],b,1); a.l([(27,13),(28,8)],b,1); a.d([(22,7),(28,7),(21,7),(29,7)],'#20252b')
    r=6+t; cy=18-t*.4; a.e(13,cy,r,r,['#c77b4a','#5aa39b','#c1526a'][t]); a.e(13,cy,r*.6,r*.6,['#e8a868','#8ccfc2','#ea8a8f'][t]); a.e(13.5,cy,r*.25,r*.25,'#fff0c8')
    if t: a.d([(7,15),(8,20),(17,22)],'#f2c14e')
    if t==2: a.p([(9,11),(8,6),(13,10)],'#f2c14e'); a.p([(14,10),(18,6),(18,12)],'#f2c14e')
    a.d([(27,19),(26,20)],'#8c5b43'); a.d([(24,18)],'#e08a78')
    return a.done()
def frog(t):
    a=Art(); g=['#58a886','#3f9a9c','#3c7fa6'][t]
    a.p([(2,10),(8,3-min(t,1)),(17,1 if t else 3),(26,5),(30,11),(16,8)],'#d98a3a')
    a.l([(5,9),(16,4),(27,9)],'#f3c066'); a.l([(6,10),(12,19)],'#8a5b34'); a.l([(27,10),(21,18)],'#8a5b34')
    a.e(16,21,7+t*.5,5.5,g); a.e(17,23.5,5,3,'#f4ecc6',edge=False)
    a.e(14,15.5,2.7,2.7,g); a.e(21,15.5,2.7,2.7,g)
    for x in(14,21): a.d([(x,15),(x+1,15),(x,16),(x+1,16)],'#20252b'); a.d([(x,15)],'#ffffff')
    a.l([(14,21),(17,22),(21,21)],'#23504a'); a.l([(10,25),(6,29)],g,2); a.l([(21,26),(23,29)],g,2)
    if t: a.d([(10,19),(11,21),(9,21)],'#f2c14e')
    if t==2: a.p([(16,14),(18,10),(19,14)],'#e0604f')
    return a.done()
def rune(t):
    a=Art(); c=['#8f9c94','#7f9196','#77869c'][t]; g=['#58d6a6','#ffc857','#8fd3ff'][t]; f=['#6d8f52','#4fa36b','#3f8f7a'][t]
    # leaf wing behind a floating, moss-topped stone block with one glowing rune eye
    a.p([(11,17),(5,7-t),(1,5),(1,12),(5,18)],f); a.l([(10,16),(3,8)],'#b5cf7a')
    if t: a.p([(11,20),(4,19),(1,22),(5,25),(11,23)],f)
    a.p([(11,11),(14,8),(25,8),(28,11),(28,21),(25,24),(14,24),(11,21)],c)
    a.p([(11,12),(13,7),(26,7),(28,11),(25,11),(23,13),(20,11),(16,13),(14,11)],'#7da257')
    a.e(21,17,4,3.6,'#2b3440',shade=False,edge=False)
    a.d([(21,15),(20,16),(21,16),(22,16),(20,17),(21,17),(22,17),(21,18),(23,17),(19,17)],g); a.d([(21,16)],'#ffffff')
    a.d([(13,16),(14,17),(13,18),(14,20)],'#5a645f')
    for x in([16,22],[14,19,24],[13,17,21,25])[t]: a.p([(x,26+x%2),(x+2,26+x%2),(x+2,28+x%2),(x,28+x%2)],c,shade=False)
    if t: a.p([(18,7),(17,3),(20,1),(22,3),(21,7)],g)
    if t==2: a.p([(13,8),(12,4),(15,5),(16,8)],g); a.p([(24,8),(24,5),(27,4),(27,8)],g)
    return a.done()
def serpent(t):
    a=Art(); c=['#e3b23c','#e07a3a','#cf4a4a'][t]; b=['#fff0b8','#ffd9a0','#f7c08a'][t]
    a.p([(13,19),(7,5),(12,4-t),(18,17)],'#4fa36b'); a.p([(16,19),(14,5-t),(19,4),(21,17)],'#7cc7a0')
    if t==2: a.p([(12,20),(2,10),(6,6),(15,18)],'#4f8fc0')
    pts=[(3+i*.25,22-math.sin((i-4)*.135)*(3.4+t*.3)-i*.035) for i in range(0,82)]
    def body(d):
        for i,(x,y) in enumerate(pts):
            r=min(2.1+t*.35,.8+i*.045); d.ellipse((x-r,y-r,x+r,y+r),fill=1)
    a._lay(body,c)
    for i in range(14,74,9): a.im.putpixel((round(pts[i][0]),round(pts[i][1])+1),rgb(b)+(255,))
    a.p([(3,21),(0,17),(1,24)],'#4f8fc0'); a.p([(4,22),(1,28),(6,25)],'#4fa36b')
    a.p([(22,13),(17,8),(23,9)],'#4f8fc0')
    if t: a.p([(23,12),(21,4),(26,10)],'#e0604f')
    a.e(25,14.5,4,3.5,c); a.p([(26,13),(31,15),(30,18),(25,18)],c); a.eye(25,13,False); a.l([(27,17),(30,17)],'#6b2b2b')
    return a.done()
def toucan(t):
    a=Art(); c='#2f4858'
    a.p([(9,19),(1,21),(2,26),(11,23)],['#e0604f','#e0604f','#f2c14e'][t])
    a.p([(15,16),(4,5-t),(9,4-min(t,1)),(19,14)],['#48687a','#3f8fb5','#4fa36b'][t]); 
    if t: a.p([(14,18),(2,12),(4,9),(16,15)],'#7cc7d1')
    a.e(15,19,6.5,5.5,c); a.e(20,14,5,5,c); a.e(21,17,3.4,3.6,'#f6ecd0',edge=False)
    a.p([(23,11),(28,10),(31,13),(30,18),(28,15),(23,16)],['#f0993a','#e8775a','#f2c14e'][t]); a.d([(30,16),(30,17),(30,15)],'#a23b3b' if t else '#2f4858')
    if t==2: a.l([(24,13),(29,13)],'#58a886')
    a.eye(20,12,False); a.d([(19,12),(19,13),(22,12),(22,13)],'#7cc7d1'); a.l([(14,24),(13,27)],'#e8775a'); a.l([(17,24),(17,27)],'#e8775a')
    if t: a.p([(18,10),(14,5),(20,7),(21,9)],c)
    return a.done()
FAM=[(moth,['Mossflit','Fernwhirl','Canopelle']),(beetle,['Glimbug','Lampelytra','Pharolith']),(owl,['Pebblehoot','Statuowl','Obeliskowl']),(bat,['Mangobit','Pulpwing','Orchardusk']),(fish,['Skipfin','Rillglider','Cascadrift']),(hummer,['Thrumlet','Gemwhirr','Sapphum']),(snail,['Whirlshell','Spirocopt','Helixara']),(frog,['Paraleap','Driftoad','Canopond']),(rune,['Runebble','Glyphloat','Keystorm']),(serpent,['Ribbonix','Plumecoil','Quetzaline']),(toucan,['Tikibeak','Bananook','Maracaw'])]
if __name__=='__main__':
    roster=[];k=0
    for fn,names in FAM:
        for t,n in enumerate(names):
            k+=1; f=f'{k:03d}_{n.lower()}.png'; fn(t).save(OUT/f)
            roster.append({'name':n,'file':f,**({'unlock':100} if k in(2,3) else {})})
    moth(2,True).save(OUT/'034_elder-canopelle.png'); roster.append({'name':'Elder Canopelle','file':'034_elder-canopelle.png','unlock':500})
    (pathlib.Path(__file__).parent/'roster.json').write_text(json.dumps(roster,indent=1))
    bg=Image.open(ROOT/'ruins-bg.png').convert('RGB').crop((312,380,812,880))
    hero=moth(1); hero=hero.crop(hero.getbbox())
    def icon(sz,frac,back=True):
        im=bg.resize((sz,sz),Image.LANCZOS).convert('RGBA') if back else Image.new('RGBA',(sz,sz),(0,0,0,0))
        s=max(1,int(sz*frac/max(hero.size))); h=hero.resize((hero.width*s,hero.height*s),Image.NEAREST); im.alpha_composite(h,((sz-h.width)//2,(sz-h.height)//2)); return im
    I=ROOT/'icons'; I.mkdir(exist_ok=True)
    for s in(180,192,512,1024): icon(s,.74).convert('RGB').save(I/f'icon-{s}.png')
    icon(512,.56).convert('RGB').save(I/'icon-maskable-512.png')
    icon(432,.5,False).save(I/'android-foreground.png'); bg.resize((432,432),Image.LANCZOS).save(I/'android-background.png')

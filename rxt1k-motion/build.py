import re,datetime,urllib.request
h=urllib.request.urlopen('https://github.com/users/rxt1k/contributions',timeout=30).read().decode()
ids={}
for tag in re.findall(r'<td[^>]*data-date[^>]*>',h):
    a=dict(re.findall(r'([\w-]+)="([^"]*)"',tag)); ids[a['id']]=(a['data-date'],int(a['data-level']))
cnt={}
for i,t in re.findall(r'<tool-tip[^>]*for="([^"]+)"[^>]*>([^<]*)<',h):
    m=re.match(r'\s*(\d+)',t); cnt[i]=int(m[1]) if m else 0
days=sorted((d,l,cnt.get(i,0)) for i,(d,l) in ids.items())
if not days: raise SystemExit('no data, keeping old images')
total=sum(c for *_,c in days); run=best=0
for *_,c in days: run=run+1 if c else 0; best=max(best,run)
active=sum(c>0 for *_,c in days); top=max(c for *_,c in days)

T=16; SANS='-apple-system,BlinkMacSystemFont,Segoe UI,Helvetica,Arial,sans-serif'; MONO='Consolas,Menlo,monospace'
INK,FACE,HI,SH,TITLE,DESK='#111111','#c6c3bd','#ffffff','#6d6a66','#1f3a6e','#3d7a74'
def tx(x,y,s,sz=14,f=INK,w=400,an='start',font=SANS):
    s=str(s).replace('&','&amp;').replace('<','&lt;')
    return f'<text x="{x}" y="{y}" font-family="{font}" font-size="{sz}" font-weight="{w}" fill="{f}" text-anchor="{an}">{s}</text>'
def box(x,y,w,h,f=FACE,sunk=False):
    a,b=(SH,HI) if sunk else (HI,SH)
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{f}"/><path d="M{x} {y+h}V{y}H{x+w}" fill="none" stroke="{a}" stroke-width="2"/><path d="M{x+w} {y}V{y+h}H{x}" fill="none" stroke="{b}" stroke-width="2"/>'
def win(x,y,w,h,title):
    g=box(x,y,w,h)+f'<rect x="{x+4}" y="{y+4}" width="{w-8}" height="24" fill="{TITLE}"/>'+tx(x+12,y+21,title,13,HI,700)
    for i,c in enumerate('×□_'): g+=box(x+w-26-i*20,y+7,18,18)+tx(x+w-17-i*20,y+21,c,13,INK,700,'middle')
    return g
class S:
    def __init__(s,h,w=900): s.w,s.h,s.css,s.b,s.c,s.n=w,h,[],[],[],0
    def kf(s,fr):
        s.n+=1; n=f'k{s.n}'
        s.css.append(f'@keyframes {n}{{'+''.join(f'{t/T*100:.2f}%{{{v}}}' for t,v in fr)+f'}}.{n}{{animation:{n} {T}s ease-in-out infinite}}'); return n
    def pop(s,svg,t):
        k=s.kf([(0,'opacity:0'),(t,'opacity:0'),(t+.01,'opacity:1'),(15.4,'opacity:1'),(15.8,'opacity:0'),(T,'opacity:0')]); s.b.append(f'<g class="{k}">{svg}</g>')
    def drag(s,svg,t,x,y,dx,dy,who):
        a=t-1; off=f'transform:translate({dx}px,{dy}px)'; on='transform:translate(0px,0px)'
        k=s.kf([(0,off+';opacity:0'),(a,off+';opacity:0'),(a+.05,off+';opacity:1'),(t,on+';opacity:1'),(15.4,on+';opacity:1'),(15.8,on+';opacity:0'),(T,off+';opacity:0')])
        s.b.append(f'<g class="{k}">{svg}</g>')
        c=s.kf([(0,off+';opacity:0'),(a,off+';opacity:0'),(a+.05,off+';opacity:1'),(t,on+';opacity:1'),(t+.4,on+';opacity:1'),(t+.9,'transform:translate(30px,40px);opacity:0'),(T,off+';opacity:0')])
        lw=len(who)*7+14
        s.c.append(f'<g class="cur {c}" opacity="0"><g transform="translate({x},{y})"><path d="M0 0V18L4.500 14L8 22L11.500 20.500L8 13H14Z" fill="#fff" stroke="#000" stroke-width="1.300"/>'+f'<rect x="12" y="21" width="{lw}" height="18" fill="#ffffe1" stroke="#000"/>'+tx(12+lw/2,34,who,11,INK,400,'middle')+'</g></g>')
    def save(s,n,bg='#f5f5f7'):
        css=''.join(s.css)+'@media (prefers-reduced-motion:reduce){*{animation:none!important}.cur{display:none}}'
        open(f'assets/{n}.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" width="{s.w}" height="{s.h}" viewBox="0 0 {s.w} {s.h}"><style>{css}</style><rect width="{s.w}" height="{s.h}" rx="28" fill="{bg}"/>'+''.join(s.b+s.c)+'</svg>')


import math
INK,DIM,BLUE='#1d1d1f','#6e6e73','#0066cc'
def card(x,y,w,h,f='#ffffff'): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="24" fill="{f}"/>'
def mix(c,k): return '#%02x%02x%02x'%tuple(min(255,int(int(c[i:i+2],16)*k)) for i in (1,3,5))
def cube(cx,cy,r,base,dur,tilt=.55,ph=0):
    V=[(x,y,z) for x in(-1,1) for y in(-1,1) for z in(-1,1)]
    F=[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)]
    N=[(-1,0,0),(1,0,0),(0,-1,0),(0,1,0),(0,0,-1),(0,0,1)]
    def rot(p,a):
        x,y,z=p; x,z=x*math.cos(a)+z*math.sin(a), -x*math.sin(a)+z*math.cos(a)
        return x, y*math.cos(tilt)-z*math.sin(tilt), y*math.sin(tilt)+z*math.cos(tilt)
    out=''
    for f,n in zip(F,N):
        D,C,O=[],[],[]
        for k in range(37):
            a=k/36*2*math.pi+ph+.65
            P=[rot(V[i],a) for i in f]; nx,ny,nz=rot(n,a)
            D.append('M'+'L'.join(f'{cx+x*r:.1f} {cy+y*r:.1f}' for x,y,z in P)+'Z')
            C.append(mix(base,.62+.5*max(0,-.4*nx-.6*ny+.7*nz))); O.append('1' if nz>0 else '0')
        an=lambda at,v,extra='': f'<animate attributeName="{at}" values="{";".join(v)}" dur="{dur}s" repeatCount="indefinite" {extra}/>'
        out+=f'<path d="{D[0]}" fill="{C[0]}" opacity="{O[0]}" stroke-linejoin="round">'+an('d',D)+an('fill',C)+an('opacity',O,'calcMode="discrete"')+'</path>'
    return out
def shadow(x,y,rx): return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{rx/6}" fill="#000" opacity=".08"/>'

s=S(520)
s.drag(tx(450,120,'Ritik.',104,INK,700,'middle'),1.4,560,85,-500,0,'ritik')
s.drag(tx(450,166,'Full-stack. In three dimensions.',28,DIM,600,'middle'),2.4,660,160,400,100,'guest')
s.drag(shadow(450,478,120)+cube(450,335,72,'#5e8fd6',12),3.4,520,335,0,260,'you')
s.drag(shadow(190,440,60)+cube(190,330,38,'#d9dadd',9,.6,.5),4.2,220,330,-300,0,'friend')
s.drag(shadow(710,440,60)+cube(710,330,38,'#4a4a50',10,-.5,1),4.8,740,330,300,0,'ritik')
s.save('hero')

s=S(330)
for i,(x,w,v,l,bg,fg) in enumerate([(20,420,total,'contributions this year','#000000','#f5f5f7'),(460,200,active,'active days','#ffffff',INK),(680,200,best,'day best streak','#ffffff',BLUE)]):
    s.drag(card(x,20,w,180,bg)+tx(x+28,128,v,88 if i==0 else 72,fg,700)+tx(x+30,168,l,18,fg,600),1+i*.6,x+w-60,120,0,-260,['ritik','guest','you'][i])
s.drag(card(20,220,420,90)+tx(48,273,f'{top} in a single day',28,INK,700),2.8,330,265,-500,0,'friend')
s.drag(card(460,220,420,90)+tx(488,273,'Based in Indore, India',28,INK,700),3.4,780,265,500,0,'ritik')
s.save('bento')

s=S(520); first=datetime.date.fromisoformat(days[0][0]); off=(first.weekday()+1)%7
s.b.append(tx(40,66,'A year, built.',40,INK,700)+tx(40,96,'Every column is a day of commits.',17,DIM))
W={}
for d,l,c in days:
    n=(datetime.date.fromisoformat(d)-first).days+off; W.setdefault(n//7,[]).append((n%7,l,c))
a,b=13,6.2
for w,v in sorted(W.items()):
    g=''
    for r,l,c in sorted(v):
        x=110+(w-r)*a; y=150+(w+r)*b; z=3+(c/top)**.6*80 if c else 3
        col=['#dedee3','#b9d3f5','#80aeea','#3f86db','#0058b8'][l]
        g+=f'<path d="M{x-a} {y-z}L{x} {y+b-z}V{y+b}L{x-a} {y}Z" fill="{mix(col,.75)}"/><path d="M{x} {y+b-z}L{x+a} {y-z}V{y}L{x} {y+b}Z" fill="{mix(col,.88)}"/><path d="M{x} {y-b-z}L{x+a} {y-z}L{x} {y+b-z}L{x-a} {y-z}Z" fill="{col}"/>'
    t=.8+w*.08
    k=s.kf([(0,'opacity:0;transform:translateY(-60px)'),(t,'opacity:0;transform:translateY(-60px)'),(t+.6,'opacity:1;transform:translateY(0px)'),(15.4,'opacity:1;transform:translateY(0px)'),(T,'opacity:0;transform:translateY(0px)')])
    s.b.append(f'<g class="{k}">{g}</g>')
s.save('skyline')

# orbiting stack
s=S(520); s.b.append(tx(450,66,'Tools in orbit.',40,INK,700,'middle'))
items='React Next.js TypeScript Three.js Node.js Express Python C++ MongoDB MySQL Firebase Supabase Docker Git Figma Rust GLSL WebGL'.split()
s.b.append(shadow(450,460,150)+cube(450,290,62,'#4a4a50',14))
for ring,(lst,ry,cy,dur) in enumerate([(items[:9],80,200,26),(items[9:],80,370,32)]):
    for i,n in enumerate(lst):
        P,O=[],[]
        for k in range(49):
            q=2*math.pi*(k/48+i/len(lst))*(1 if ring==0 else -1)
            P.append(f'{450+360*math.cos(q):.1f} {cy+ry*math.sin(q)*.6:.1f}'); O.append(f'{.65+.35*math.sin(q):.2f}')
        w=len(n)*9+30
        s.b.append(f'<g><animateTransform attributeName="transform" type="translate" values="{";".join(P)}" dur="{dur}s" repeatCount="indefinite"/><animate attributeName="opacity" values="{";".join(O)}" dur="{dur}s" repeatCount="indefinite"/><rect x="{-w/2}" y="-20" width="{w}" height="40" rx="20" fill="#fff" stroke="#d2d2d7"/>'+tx(0,5,n,15,INK,600,'middle')+'</g>')
s.save('orbit')

s=S(380)
for i,(n,d,c) in enumerate([('musick','Music project','#d9dadd'),('cafesys','Cafe system','#c9a27e'),('spiderman-multi','Multiplayer web game','#c8544d'),('indore-sim-2d','2D Indore simulation','#6fa984'),('Ritmator','On my GitHub','#8f86c9'),('ritikql','On my GitHub','#5e8fd6')]):
    x=20+(i%3)*292; y=20+(i//3)*180
    s.drag(card(x,y,276,160)+cube(x+224,y+48,20,c,8+i)+tx(x+22,y+108,n,23,INK,700)+tx(x+22,y+136,d,15,DIM),1+i*.5,x+170,y+90,0,300,['ritik','guest','you','friend','ritik','guest'][i])
s.save('projects')
print('ok',total)

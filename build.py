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
        open(f'assets/{n}.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" width="{s.w}" height="{s.h}" viewBox="0 0 {s.w} {s.h}"><style>{css}</style><rect width="{s.w}" height="{s.h}" fill="{bg}"/>'+''.join(s.b+s.c)+'</svg>')



C,R,B,K,Y='#f2ead8','#e8442e','#2341c4','#141414','#f2b41c'
F="'Arial Black','Helvetica Neue',Arial,sans-serif"
def big(x,y,s,sz,f,an='start',w=0):
    g=tx(x,y,s,sz,f,900,an,F)
    return g.replace('<text ',f'<text textLength="{w}" lengthAdjust="spacingAndGlyphs" ') if w else g
def rect(x,y,w,h,f): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{f}"/>'
def band(s,y,h,bg,fg,words,dur,rev=False):
    g=''.join(big(i*900,y+h*.76,words,int(h*.68),fg,w=880) for i in range(2))
    a,b=('-900 0','0 0') if rev else ('0 0','-900 0')
    s.b.append(rect(0,y,900,h,bg)+f'<g><animateTransform attributeName="transform" type="translate" from="{a}" to="{b}" dur="{dur}s" repeatCount="indefinite"/>{g}</g>')
who=['ritik','guest','friend','you']
cur=0
for *_,c in (days if days[-1][2] else days[:-1])[::-1]:
    if not c: break
    cur+=1

s=S(560)
for i,(l,bg,fg,dx) in enumerate([('R',R,C,-600),('I',Y,K,0),('T',B,C,0),('I',K,C,0),('K',C,R,600)]):
    x=i*180
    s.drag(rect(x,0,180,420,bg)+big(x+90,290,l,200,fg,'middle'),1+i*.5,x+90,200,dx,0 if dx else (-500 if i%2 else 500),who[i%4])
band(s,420,70,K,C,'FULL-STACK  ●  3D WEB  ●  REAL-TIME  ●',12)
band(s,490,70,C,K,'BCA STUDENT  ●  INDORE, INDIA  ●',15,True)
s.save('poster',C)

s=S(520)
for i,(x,y,w,h,v,l,bg,fg) in enumerate([(0,0,540,320,total,'contributions in a year',B,C),(540,0,360,160,cur,'day current streak',Y,K),(540,160,360,160,best,'day best streak',R,C),(0,320,300,200,active,'active days',K,C),(300,320,300,200,top,'best single day',C,K),(600,320,300,200,round(total/max(active,1),1),'per active day',B,C)]):
    sz=190 if i==0 else (86 if i<3 else 100)
    s.drag(rect(x,y,w,h,bg)+big(x+28,y+h-62,v,sz,fg)+tx(x+30,y+h-24,l,20,fg,700),.8+i*.55,x+w-90,y+60,-700 if i%2==0 else 700,0,who[i%4])
s.save('numbers',C)

s=S(430); s.b.append(big(30,62,'EVERY SINGLE DAY',38,K))
first=datetime.date.fromisoformat(days[0][0]); off=(first.weekday()+1)%7
for d,l,c in days:
    n=(datetime.date.fromisoformat(d)-first).days+off; w,r=n//7,n%7
    x,y=30+w*15.9,115+r*22; rad=2+(min(c/top,1)**.5)*8 if c else 2
    col=[K,B,B,R,R][l] if c else '#b9b09c'
    beg=w*.07
    s.b.append(f'<circle cx="{x}" cy="{y}" r="{rad:.1f}" fill="{col}"><animate attributeName="r" values="{rad:.1f};{rad*1.7:.1f};{rad:.1f};{rad:.1f}" keyTimes="0;.08;.16;1" dur="6s" begin="{beg:.2f}s" repeatCount="indefinite"/></circle>')
M={}
for d,l,c in days: M[d[:7]]=M.get(d[:7],0)+c
keys=sorted(M)[-12:]; mx=max(M[k] for k in keys) or 1
for i,k in enumerate(keys):
    x=30+i*71; h=max(3,M[k]/mx*100); t=1.5+i*.25
    a=s.kf([(0,'transform:scaleY(0)'),(t,'transform:scaleY(0)'),(t+.6,'transform:scaleY(1)'),(15.4,'transform:scaleY(1)'),(T,'transform:scaleY(0)')])
    s.css.append(f'.m{i}{{transform-origin:0 380px}}')
    s.b.append(f'<g class="m{i}"><g class="{a}" style="transform-origin:0 380px">'+rect(x,380-h,58,h,R if M[k]==mx else K)+'</g></g>'+tx(x+29,375-h,M[k],13,K,700,'middle')+tx(x+29,402,datetime.date.fromisoformat(k+'-01').strftime('%b'),13,K,700,'middle'))
s.save('days',C)

P=[('musick','Music project',R,C),('cafesys','Cafe system',Y,K),('spiderman-multi','Multiplayer web game',B,C),('indore-sim-2d','2D simulation',K,C),('Ritmator','On my GitHub',C,K),('ritikql','On my GitHub',R,C)]
for i,(n,d,bg,fg) in enumerate(P):
    s=S(220,450)
    g=rect(0,0,450,220,bg)+big(24,124,n.upper(),38,fg,w=min(402,len(n)*34))+tx(26,162,d,18,fg,700)+big(426,56,'↗',38,fg,'end')+f'<rect x="24" y="186" height="8" width="60" fill="{fg}"><animate attributeName="width" values="60;400;60" dur="{5+i*.4}s" repeatCount="indefinite"/></rect>'
    s.drag(g,1+i*.4,330,90,-500 if i%2==0 else 500,0,who[i%4]); s.save('p-'+n,C)

s=S(360)
for i,(words,bg,fg) in enumerate([('REACT  ●  NEXT.JS  ●  TYPESCRIPT  ●  TAILWIND  ●',R,C),('NODE  ●  EXPRESS  ●  PYTHON  ●  C++  ●  VITE  ●',Y,K),('MONGODB  ●  MYSQL  ●  FIREBASE  ●  SUPABASE  ●',B,C),('GIT  ●  DOCKER  ●  LINUX  ●  FIGMA  ●  POSTMAN  ●',C,K),('THREE.JS  ●  WEBGL  ●  GLSL  ●  RUST  ●',K,C)]):
    band(s,i*72,72,bg,fg,words,14+i*2,i%2==1)
s.save('tools',C)
print(total,cur,best)

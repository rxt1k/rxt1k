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

T=16; SANS='Tahoma,Verdana,Geneva,sans-serif'; MONO='Consolas,Menlo,monospace'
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
    def save(s,n,bg=DESK):
        css=''.join(s.css)+'@media (prefers-reduced-motion:reduce){*{animation:none!important}.cur{display:none}}'
        open(f'assets/{n}.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" width="{s.w}" height="{s.h}" viewBox="0 0 {s.w} {s.h}"><style>{css}</style><rect width="{s.w}" height="{s.h}" fill="{bg}"/>'+''.join(s.b+s.c)+'</svg>')

# 1 desktop
s=S(470)
for i,n in enumerate(['My Projects','Music','Cafe','Bin']):
    y=30+i*92
    s.pop(f'<path d="M36 {y+8}h18l6 7h24v35H36Z" fill="#e8c766" stroke="#000"/>'+tx(60,y+68,n,12,HI,400,'middle'),.2+i*.2)
g=win(150,34,520,230,'ritik.exe')+box(166,72,488,176,HI,True)+tx(410,166,'RITIK',104,TITLE,700,'middle',"Georgia,'Times New Roman',serif")+tx(410,206,'full-stack developer, 3D web and real-time apps',16,INK,400,'middle')+tx(410,230,'BCA student in Indore, India',13,SH,400,'middle')
s.drag(g,1.8,620,45,-520,120,'ritik')
g=win(470,250,400,160,'Terminal')+box(482,284,376,114,'#000000',True)
for i,l in enumerate(['C:\\> whoami','ritik','C:\\> type now.txt','shaders, WebGL, Rust']): g+=tx(494,308+i*24,l,14,'#d8d8d8',400,'start',MONO)
s.drag(g,3.2,800,262,200,200,'guest')
g=win(120,290,310,110,'Message')+tx(140,348,'Thanks for visiting my profile.',14)+box(230,362,90,26)+tx(275,380,'OK',13,INK,700,'middle')
s.drag(g,4.6,275,375,-300,90,'friend')
s.pop(box(0,434,900,36)+box(6,440,78,24)+tx(45,457,'Start',13,INK,700,'middle')+box(92,440,120,24,FACE,True)+tx(102,457,'ritik.exe',12)+box(818,440,74,24,FACE,True)+tx(855,457,'IST',12,INK,400,'middle'),.1)
s.save('desktop')

# 2 shield crests
s=S(270)
for i,(v,l,c) in enumerate([(total,'contributions','#7a2e2e'),(active,'active days',TITLE),(best,'day best streak','#2f5d3a'),(top,'in one day','#8a6418')]):
    x=40+i*215; d=f'M{x} 36H{x+175}V130Q{x+175} 205 {x+87.5} 244Q{x} 205 {x} 130Z'
    g=f'<path d="{d}" fill="{c}" stroke="#e8d9a8" stroke-width="7"/><path d="{d}" fill="none" stroke="#000" stroke-width="1.500"/>'+tx(x+87.5,132,v,56,'#fff4cf',700,'middle','Georgia,serif')+tx(x+87.5,166,l,14,'#fff4cf',400,'middle')+tx(x+87.5,80,'★ ★ ★',15,'#e8d9a8',400,'middle')
    s.drag(g,1.2+i*.6,x+140,60,0,-300,['ritik','guest','friend','you'][i])
s.save('shields')

# 3 minesweeper calendar
s=S(250); first=datetime.date.fromisoformat(days[0][0]); off=(first.weekday()+1)%7
s.pop(win(10,10,880,230,'Contribution Minesweeper')+box(24,46,852,42,FACE,True)+box(34,52,70,30,'#000000')+tx(69,75,total,22,'#ff4a3d',700,'middle',MONO)+tx(450,75,'☺',28,INK,400,'middle')+box(796,52,70,30,'#000000')+tx(831,75,best,22,'#ff4a3d',700,'middle',MONO),.2)
cols={}
for d,l,c in days:
    n=(datetime.date.fromisoformat(d)-first).days+off; x=26+(n//7)*16; y=100+(n%7)*18
    g=box(x,y,14,16,FACE) if not l else box(x,y,14,16,['','#dce8d4','#a9cf9b','#6faa62','#3b7a34'][l],True)+tx(x+7,y+12,l,11,INK,700,'middle')
    cols[n//7]=cols.get(n//7,'')+g
for w,g in cols.items(): s.pop(g,.8+w*.07)
s.save('minesweeper')

# 4 task manager graph
s=S(300); wk=[sum(c for *_,c in days[i:i+7]) for i in range(0,len(days),7)]; m=max(wk) or 1
s.pop(win(10,10,880,280,'Task Manager - commit usage')+box(28,48,844,206,'#000000',True)+''.join(f'<path d="M28 {y}H872" stroke="#1f4d2b"/>' for y in range(82,254,34))+tx(28,276,f'weekly contributions, peak {m}, {days[0][0]} to {days[-1][0]}',12),.2)
pts=' '.join(f'{36+i*828/(len(wk)-1):.1f},{244-v/m*180:.1f}' for i,v in enumerate(wk))
k=s.kf([(0,'stroke-dashoffset:4000'),(1,'stroke-dashoffset:4000'),(7,'stroke-dashoffset:0'),(T,'stroke-dashoffset:0')])
s.b.append(f'<polyline class="{k}" points="{pts}" fill="none" stroke="#6fdc6f" stroke-width="2" stroke-dasharray="4000"/>')
s.save('taskmanager')

# 5 control panel
s=S(330); s.pop(win(10,10,880,310,'Control Panel - installed skills'),.2)
for r,(n,items) in enumerate([('Frontend','HTML CSS JavaScript TypeScript React Next.js Tailwind Three.js Vite'),('Backend','Node.js Express Python C++'),('Data','MySQL MongoDB Firebase Supabase Vercel Netlify'),('Tools','Git GitHub Docker Linux Postman VSCode Figma'),('Learning','GLSL WebGL Rust')]):
    y=52+r*52; g=tx(30,y+22,n,14,INK,700); x=130
    for it in items.split(): w=len(it)*8+16; g+=box(x,y,w,34)+tx(x+w/2,y+22,it,12,INK,400,'middle'); x+=w+6
    s.drag(g,1.2+r*.7,min(x,830),y+16,900 if r%2 else -900,0,['ritik','guest','friend','you','ritik'][r])
s.save('controlpanel')
print(total,active,best,top)

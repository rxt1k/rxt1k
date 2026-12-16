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



import math,json,os
W_,D,G,V,A,P='#ffffff','#b9bfd9','#7ee0c3','#a99bff','#ffc93c','#ff9bbd'
def api(path,key,fb):
    try:
        q=urllib.request.Request('https://api.github.com/'+path,headers={'Authorization':'Bearer '+os.environ['GITHUB_TOKEN'],'Accept':'application/vnd.github+json'})
        r=json.load(urllib.request.urlopen(q,timeout=30)); return r[key] if key else r
    except Exception: return fb
commits=api('search/commits?q=author:rxt1k&per_page=1','total_count',364)
issues=api('search/issues?q=author:rxt1k+type:issue&per_page=1','total_count',2)
prs=api('search/issues?q=author:rxt1k+type:pr&per_page=1','total_count',9)
reviews=api('search/issues?q=reviewed-by:rxt1k+type:pr&per_page=1','total_count',1)
repos=api('users/rxt1k/repos?per_page=100&type=owner',None,None)
if repos:
    own=[r for r in repos if not r['fork']]; nrepo=len(own); langs={}
    for r in own:
        if r['language']: langs[r['language']]=langs.get(r['language'],0)+1
else:
    nrepo=22; langs={'HTML':7,'JavaScript':4,'TypeScript':3,'Python':3,'C++':2,'CSS':1}
cur=0
for *_,c in (days if days[-1][2] else days[:-1])[::-1]:
    if not c: break
    cur+=1
def panel(x,y,w,h): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="22" fill="url(#glass)" stroke="url(#edge)" stroke-width="1.500"/>'
class Glass(S):
    def save(s,n):
        defs=('<defs><linearGradient id="glass" x1="0" y1="0" x2="1" y2="1"><stop stop-color="#fff" stop-opacity=".17"/><stop offset="1" stop-color="#fff" stop-opacity=".05"/></linearGradient>'
          '<linearGradient id="edge" x1="0" y1="0" x2="1" y2="1"><stop stop-color="#fff" stop-opacity=".65"/><stop offset=".5" stop-color="#fff" stop-opacity=".08"/><stop offset="1" stop-color="#fff" stop-opacity=".3"/></linearGradient>'
          '<filter id="bl" x="-100%" y="-100%" width="300%" height="300%"><feGaussianBlur stdDeviation="45"/></filter></defs>')
        blobs=''
        for i,(fx,fy,c) in enumerate([(.12,.2,'#6d4bd8'),(.85,.35,'#1f9d8f'),(.5,.95,'#c2527e')]):
            x,y=s.w*fx,s.h*fy
            blobs+=f'<circle cx="{x}" cy="{y}" r="{min(s.w,s.h)*.32+30}" fill="{c}" opacity=".75" filter="url(#bl)"><animate attributeName="cx" values="{x};{x+90 if i%2 else x-90};{x}" dur="{11+i*3}s" repeatCount="indefinite"/></circle>'
        css=''.join(s.css)+'@media (prefers-reduced-motion:reduce){*{animation:none!important}.cur{display:none}}'
        open(f'assets/{n}.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" width="{s.w}" height="{s.h}" viewBox="0 0 {s.w} {s.h}"><style>{css}</style>{defs}<clipPath id="r"><rect width="{s.w}" height="{s.h}" rx="26"/></clipPath><g clip-path="url(#r)"><rect width="{s.w}" height="{s.h}" fill="#0b0d1f"/>{blobs}'+''.join(s.b+s.c)+'</g></svg>')
who=['ritik','guest','friend','you']
def T_(x,y,t): return tx(x,y,t,19,W_,700)

s=Glass(320)
s.drag(panel(40,36,820,248)+tx(450,150,'Ritik',92,W_,800,'middle')+tx(450,196,'Full-stack developer, 3D web and real-time apps',21,W_,400,'middle')+tx(450,238,'BCA student in Indore, India  |  exploring shaders, WebGL and Rust',15,D,400,'middle'),1.6,700,80,0,-300,'ritik')
s.save('hero')

s=Glass(380)
g=panel(20,20,420,340)+T_(44,56,'Activity radar'); cx,cy=230,218
def pt(i,r): a=-math.pi/2+i*2*math.pi/5; return f'{cx+r*math.cos(a):.1f},{cy+r*math.sin(a):.1f}'
for k in range(1,6): g+=f'<polygon points="{" ".join(pt(i,k*23) for i in range(5))}" fill="none" stroke="#fff" stroke-opacity=".3" stroke-dasharray="3 4"/>'
for k,l in enumerate(['1','10','100','1K','10K']): g+=tx(cx+5,cy-(k+1)*23+11,l,10,D)
vals=[commits,issues,prs,reviews,nrepo]
rs=[23*min(5,1+math.log10(max(v,1))) if v else 0 for v in vals]
for i,(n,v) in enumerate(zip(['Commit','Issue','PullReq','Review','Repo'],vals)):
    x,y=map(float,pt(i,138).split(',')); g+=f'<line x1="{cx}" y1="{cy}" x2="{pt(i,115).split(",")[0]}" y2="{pt(i,115).split(",")[1]}" stroke="#fff" stroke-opacity=".25"/>'+tx(x,y+2,f'{n} {v}',13,W_,600,'middle')
s.drag(g,1.2,330,190,-460,0,'ritik')
poly=" ".join(pt(i,r) for i,r in enumerate(rs)); zero=" ".join([f'{cx},{cy}']*5)
s.pop(f'<polygon points="{poly}" fill="{A}" fill-opacity=".45" stroke="{A}" stroke-width="3" stroke-linejoin="round"><animate attributeName="points" values="{zero};{poly};{poly}" keyTimes="0;.2;1" dur="16s" repeatCount="indefinite"/></polygon>',1.2)
g=panel(460,20,420,340)+T_(484,56,'Languages by repo'); tot=sum(langs.values()) or 1; C_=2*math.pi*80; acc=0
for i,(n,v) in enumerate(sorted(langs.items(),key=lambda q:-q[1])[:6]):
    c=[A,V,G,P,'#6ec6ff','#e8e9f5'][i]; L=v/tot*C_
    g+=f'<circle cx="580" cy="215" r="80" fill="none" stroke="{c}" stroke-width="34" stroke-dasharray="{L-3:.1f} {C_-L+3:.1f}" stroke-dashoffset="{-acc:.1f}" transform="rotate(-90 580 215)"/>'; acc+=L
    g+=f'<circle cx="712" cy="{140+i*30}" r="6" fill="{c}"/>'+tx(726,145+i*30,f'{n} {v/tot*100:.0f}%',14,W_)
s.drag(g+tx(580,221,nrepo,30,W_,800,'middle')+tx(580,241,'repos',12,D,400,'middle'),2.2,780,190,460,0,'guest')
s.save('radar')

s=Glass(360)
for i,(v,l,c) in enumerate([(total,'contributions this year',A),(cur,'day current streak',G),(best,'day longest streak',P),(active,'active days',V)]):
    x=20+i*218
    s.drag(panel(x,20,206,130)+tx(x+103,90,v,48,c,800,'middle')+tx(x+103,126,l,13,W_,400,'middle'),.8+i*.4,x+150,70,0,-200,who[i])
wk=[sum(c for *_,c in days[i:i+7]) for i in range(0,len(days),7)]; m=max(wk) or 1
pts=' '.join(f'{46+i*808/(len(wk)-1):.1f},{320-v/m*105:.1f}' for i,v in enumerate(wk))
s.drag(panel(20,166,860,176)+T_(44,200,'Contribution activity')+tx(856,200,f'peak week: {m}',13,D,400,'end')+f'<polygon points="46,320 {pts} 854,320" fill="{V}" fill-opacity=".25"/><polyline points="{pts}" fill="none" stroke="{V}" stroke-width="3" stroke-linejoin="round"/>',2.8,700,240,0,230,'ritik')
s.save('streak')

s=Glass(540); s.b.append(panel(20,20,860,500)+T_(44,58,'3D contribution calendar'))
first=datetime.date.fromisoformat(days[0][0]); off=(first.weekday()+1)%7; wks={}
for d,l,c in days:
    n=(datetime.date.fromisoformat(d)-first).days+off; wks.setdefault(n//7,[]).append((n%7,l,c))
a,b=12.6,6
for w,v in sorted(wks.items()):
    g=''
    for r,l,c in sorted(v):
        x=130+(w-r)*a; y=165+(w+r)*b; z=4+(c/top)**.6*85 if c else 3
        col=['#ffffff','#3fa89a','#5fd0b4','#a99bff','#ffc93c'][l]; o=.14 if not c else .95
        g+=f'<g fill="{col}" stroke="#fff" stroke-opacity=".25" stroke-width=".6"><path d="M{x-a} {y-z}L{x} {y+b-z}V{y+b}L{x-a} {y}Z" fill-opacity="{o*.55:.2f}"/><path d="M{x} {y+b-z}L{x+a} {y-z}V{y}L{x} {y+b}Z" fill-opacity="{o*.75:.2f}"/><path d="M{x} {y-b-z}L{x+a} {y-z}L{x} {y+b-z}L{x-a} {y-z}Z" fill-opacity="{o:.2f}"/></g>'
    s.pop(g,.5+w*.08)
s.save('calendar')

s=Glass(210)
def rank(v,a_,b_,c_): return 'S' if v>=a_ else 'A' if v>=b_ else 'B' if v>=c_ else 'C'
for i,(n,v,t) in enumerate([('Commits',commits,(1000,300,50)),('Pull requests',prs,(50,10,3)),('Issues',issues,(50,10,3)),('Reviews',reviews,(50,10,3)),('Repos',nrepo,(50,20,8)),('Streak',best,(30,14,7))]):
    x=20+i*145; k=rank(v,*t)
    s.drag(panel(x,20,135,170)+f'<circle cx="{x+67}" cy="78" r="34" fill="{A}" fill-opacity=".2" stroke="{A}" stroke-width="3"/>'+tx(x+67,91,k,36,A,800,'middle')+tx(x+67,142,n,14,W_,700,'middle')+tx(x+67,166,v,13,D,400,'middle'),.8+i*.35,x+100,60,0,260,who[i%4])
s.save('trophies')

R=[('formula-insights-api','Python','F1 data API (fork)'),('musick','TypeScript','Music project'),('cafesys','TypeScript','Cafe system'),('spiderman-multi','HTML','Multiplayer web game'),('indore-sim-2d','HTML','2D simulation'),('Ritmator','HTML','On my GitHub'),('ritikql','JavaScript','On my GitHub'),('vidcall','JavaScript','Video calling project'),('JOCKY_lang','C++','Language project')]
for i,(n,l,d) in enumerate(R[1:]):
    s=Glass(160,440)
    s.drag(panel(14,14,412,132)+tx(36,56,n,23,W_,800)+tx(36,88,d,14,D)+f'<circle cx="42" cy="119" r="6" fill="{A}"/>'+tx(56,124,l,13,W_),.8+i*.3,340,60,-460 if i%2==0 else 460,0,who[i%4]); s.save('repo-'+n)

s=Glass(330); s.b.append(panel(20,20,860,290)+T_(44,58,'Tech stack'))
for r,items in enumerate(['HTML CSS JavaScript TypeScript React Next.js Tailwind Three.js Vite','Node.js Express Python C++ MySQL MongoDB','Firebase Supabase Vercel Netlify Docker Linux','Git GitHub Postman VSCode Figma GLSL WebGL Rust']):
    x=44; g=''
    for it in items.split(): w=len(it)*8+20; g+=f'<rect x="{x}" y="{80+r*54}" width="{w}" height="40" rx="20" fill="url(#glass)" stroke="url(#edge)"/>'+tx(x+w/2,105+r*54,it,13,W_,600,'middle'); x+=w+6
    s.drag(g,1+r*.6,min(x,820),100+r*54,800 if r%2 else -800,0,who[r])
s.save('stack')
print(commits,issues,prs,reviews,nrepo,total,cur,best)

# Regenerates every SVG in assets/. Edit the text below and run: python3 gen.py
W=900; T=14
BG,PANEL,LINE,INK,DIM='#0d1022','#171b36','#2c3263','#f4f6ff','#9aa3cf'
CY,PK,YE,GR,VI='#22d3ee','#ff5fa2','#ffd23f','#3ee6a0','#9d7bff'
SANS="-apple-system,Segoe UI,Helvetica,Arial,sans-serif"; MONO="ui-monospace,SFMono-Regular,Menlo,Consolas,monospace"

def text(x,y,s,size,fill=INK,w=400,font=SANS,anchor='start'):
    s=s.replace('&','&amp;').replace('<','&lt;')
    return f'<text x="{x}" y="{y}" font-family="{font}" font-size="{size}" font-weight="{w}" fill="{fill}" text-anchor="{anchor}">{s}</text>'
def pct(t): return f'{t/T*100:.2f}%'

class S:
    def __init__(s,h,w=W): s.w,s.h,s.css,s.body,s.cur,s.n=w,h,[],[],[],0
    def key(s,frames):
        s.n+=1; n=f'k{s.n}'
        s.css.append(f'@keyframes {n}{{'+''.join(f'{pct(t)}{{{v}}}' for t,v in frames)+f'}}.{n}{{animation:{n} {T}s ease-in-out infinite}}')
        return n
    def drop(s,svg,t,x,y,dx,dy,name,color):
        """A cursor drags svg in from (dx,dy) away, lets go at time t, then leaves."""
        a=max(t-1.1,0.05); off=f'transform:translate({dx}px,{dy}px)'; on='transform:translate(0px,0px)'
        k=s.key([(0,off+';opacity:0'),(a,off+';opacity:0'),(a+.15,off+';opacity:1'),(t,on+';opacity:1'),(13.3,on+';opacity:1'),(13.8,on+';opacity:0'),(T,off+';opacity:0')])
        s.body.append(f'<g class="{k}">{svg}</g>')
        away=f'transform:translate({dx*.5+40}px,{dy*.5+50}px)'
        c=s.key([(0,off+';opacity:0'),(a,off+';opacity:0'),(a+.15,off+';opacity:1'),(t,on+';opacity:1'),(t+.3,on+';opacity:1'),(t+1,away+';opacity:0'),(T,away+';opacity:0')])
        tw=len(name)*7+14
        s.cur.append(f'<g class="cur {c}" opacity="0"><g transform="translate({x},{y})"><path d="M0 0L0 19L5 14.5L8.5 22L12 20.500L8.500 13L15 13Z" fill="{color}" stroke="#fff" stroke-width="1.200"/>'
            f'<rect x="12" y="21" width="{tw}" height="20" rx="10" fill="{color}"/>'+text(12+tw/2,35,name,11,'#0d1022',700,anchor='middle')+'</g></g>')
    def save(s,file):
        dots=f'<pattern id="d" width="22" height="22" patternUnits="userSpaceOnUse"><circle cx="2" cy="2" r="1" fill="{LINE}"/></pattern>'
        css=''.join(s.css)+'@media (prefers-reduced-motion:reduce){*{animation:none!important}.cur{display:none}}'
        open('assets/'+file,'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" width="{s.w}" height="{s.h}" viewBox="0 0 {s.w} {s.h}"><style>{css}</style><defs>{dots}</defs>'
          f'<rect width="{s.w}" height="{s.h}" rx="16" fill="{BG}"/><rect width="{s.w}" height="{s.h}" rx="16" fill="url(#d)"/>'+''.join(s.body+s.cur)+'</svg>')

def pill(x,y,label,color,w):
    return f'<rect x="{x}" y="{y}" width="{w}" height="34" rx="17" fill="{PANEL}" stroke="{color}" stroke-width="1.500"/>'+text(x+w/2,y+22,label,14,INK,600,anchor='middle')

# Hero: four cursors build the name, one letter each
h=S(330)
for i,(ch,col,nm,dx,dy) in enumerate(zip('RITIK',[CY,VI,PK,YE,GR],['design','react','three.js','node','rust'],[-300,-80,0,120,300],[120,-190,200,-190,110])):
    x=[250,350,430,520,610][i]
    h.drop(text(x,170,ch,130,INK,900,anchor='middle'),1.2+i*.5,x+10,125,dx,dy,nm,col)
h.drop(text(450,218,'Full-stack developer building 3D and real-time things for the web',19,DIM,500,anchor='middle'),4.3,700,205,160,100,'ritik',CY)
for i,(l,c,w) in enumerate([('Indore, India',CY,140),('BCA student',VI,135),('Open to collabs',PK,160)]):
    x=[217,369,516][i]
    h.drop(pill(x,252,l,c,w),5+i*.45,x+w-25,268,[-260,0,260][i],110,['guest','you','friend'][i],c)
h.save('hero.svg')

# About: a window dropped on the canvas, lines typed in
a=S(300)
win=f'<rect x="90" y="24" width="720" height="252" rx="14" fill="{PANEL}" stroke="{LINE}"/>'+''.join(f'<circle cx="{114+i*20}" cy="46" r="6" fill="{c}"/>' for i,c in enumerate([PK,YE,GR]))+text(450,51,'about-ritik',13,DIM,500,MONO,'middle')
a.drop(win,1.2,760,40,0,-130,'ritik',CY)
for i,(l,c) in enumerate([('$ whoami',GR),('Ritik, full-stack developer and BCA student',INK),('$ cat now.txt',GR),('shaders, WebGL and Rust',INK),('$ status',GR),('shipping from Indore, open to freelance and open source',INK)]):
    y=95+i*31; t=2+i*.8
    k=a.key([(0,'transform:scaleX(0)'),(t,'transform:scaleX(0)'),(t+.7,'transform:scaleX(1)'),(13.3,'transform:scaleX(1)'),(T,'transform:scaleX(0)')])
    a.css.append(f'#c{i} rect{{transform-origin:120px 0}}')
    a.body.append(f'<clipPath id="c{i}"><rect class="{k}" x="120" y="{y-18}" width="660" height="26"/></clipPath><g clip-path="url(#c{i})">'+text(120,y,l,16,c,500,MONO)+'</g>')
a.save('about.svg')

# Stack
st=S(330)
rows=[('Frontend',CY,['HTML','CSS','JavaScript','TypeScript','React','Next.js','Tailwind','Three.js','Vite']),
 ('Backend',VI,['Node.js','Express','Python','C++']),('Data and cloud',PK,['MySQL','MongoDB','Firebase','Supabase','Vercel','Netlify']),
 ('Tooling',YE,['Git','GitHub','Docker','Linux','Postman','VS Code','Figma']),('Exploring',GR,['GLSL','WebGL','Rust'])]
for r,(title,c,items) in enumerate(rows):
    y=30+r*58; st.body.append(text(28,y+22,title,15,c,700))
    x=170; g=''
    for it in items:
        w=len(it)*7+20; g+=pill(x,y,it,c,w); x+=w+6
    st.drop(g,1.2+r*.9,min(x,820),y+14,500 if r%2 else -500,0,['pixel','server','data','ops','curious'][r],c)
st.save('stack.svg')

# Project cards, one file each so each can link to its repo
P=[('musick','Music project',CY),('cafesys','Cafe system',YE),('spiderman-multi','Multiplayer web game',PK),
   ('indore-sim-2d','2D Indore simulation',GR),('Ritmator','View the repository',VI),('ritikql','View the repository',CY)]
for i,(n,d,c) in enumerate(P):
    s=S(150,440)
    card=f'<rect x="16" y="16" width="408" height="118" rx="14" fill="{PANEL}" stroke="{c}" stroke-width="1.500"/><rect x="36" y="38" width="34" height="6" rx="3" fill="{c}"/>'+text(36,83,n,27,INK,800)+text(36,112,d,15,DIM)
    s.drop(card,1.2+i*.45,345,70,-460 if i%2==0 else 460,0,'ritik' if i%2==0 else 'guest',c)
    s.save(f'project-{n}.svg')

# Section titles: selected like a layer on a design canvas
for n,label,c in [('about','About me',CY),('stack','My stack',VI),('activity','Activity',PK),('projects','Projects',YE),('connect','Say hello',GR)]:
    s=S(80); w=len(label)*16+40; x=(W-w)//2
    g=text(450,50,label,28,INK,800,anchor='middle')+f'<rect x="{x}" y="16" width="{w}" height="48" fill="none" stroke="{c}" stroke-width="1.500"/>'
    g+=''.join(f'<rect x="{px-4}" y="{py-4}" width="8" height="8" fill="#fff" stroke="{c}"/>' for px in (x,x+w) for py in (16,64))
    s.drop(g,1.3,x+w-8,48,-340,0,'ritik',c); s.save(f'title-{n}.svg')

# What a company can hire you for
s=S(330)
for i,(t,a,b,c) in enumerate([('Web apps, end to end','React, Next.js, Node and Express,','with MySQL, MongoDB or Supabase',CY),
  ('3D on the web','Three.js scenes and browser games,','now learning GLSL shaders',VI),
  ('Real-time features','Multiplayer and live-updating','experiences in the browser',PK),
  ('Ship and maintain','Git, Docker and Linux, deployed','on Vercel or Netlify',GR)]):
    x=28+(i%2)*430; y=28+(i//2)*142
    s.drop(f'<rect x="{x}" y="{y}" width="414" height="128" rx="14" fill="{PANEL}" stroke="{LINE}"/><rect x="{x+24}" y="{y+22}" width="34" height="6" rx="3" fill="{c}"/>'+text(x+24,y+62,t,22,INK,800)+text(x+24,y+89,a,15,DIM)+text(x+24,y+110,b,15,DIM),1.2+i*.6,x+340,y+80,-420 if i%2==0 else 420,0,'ritik' if i%2==0 else 'guest',c)
s.save('services.svg')
s=S(80); w=216; x=(W-w)//2
s.drop(text(450,50,'What I build',28,INK,800,anchor='middle')+f'<rect x="{x}" y="16" width="{w}" height="48" fill="none" stroke="{CY}" stroke-width="1.500"/>',1.3,x+w-8,48,-340,0,'ritik',CY)
s.save('title-services.svg')

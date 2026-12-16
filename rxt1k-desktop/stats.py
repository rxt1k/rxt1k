# Refresh: python3 stats.py  (reads your public contribution page)
import re,urllib.request,datetime
exec(open('gen.py').read().split('# Hero')[0])
h=urllib.request.urlopen('https://github.com/users/rxt1k/contributions',timeout=30).read().decode()
ids={}
for tag in re.findall(r'<td[^>]*data-date[^>]*>',h):
    a=dict(re.findall(r'([\w-]+)="([^"]*)"',tag)); ids[a['id']]=(a['data-date'],int(a['data-level']))
cnt={}
for i,t in re.findall(r'<tool-tip[^>]*for="([^"]+)"[^>]*>([^<]*)<',h):
    if i in ids: m=re.match(r'\s*(\d+)',t); cnt[i]=int(m[1]) if m else 0
days=sorted((d,l,cnt[i]) for i,(d,l) in ids.items())
total=sum(c for *_,c in days); run=best=0
for *_,c in days: run=run+1 if c else 0; best=max(best,run)
cur=0
for *_,c in (days if days[-1][2] else days[:-1])[::-1]:
    if not c: break
    cur+=1
top=max(c for *_,c in days); active=sum(c>0 for *_,c in days)
print(total,cur,best,top,active,len(days),days[0][0],days[-1][0])

s=S(550)
s.drop(text(36,58,str(total),48,CY,900)+text(36,84,'contributions in the past year',15,DIM),1.2,190,60,-260,0,'ritik',CY)
g=''
for i,(v,l,c) in enumerate([(active,'active days',GR),(best,'best streak',PK),(top,'best day',YE)]):
    x=530+i*114; g+=f'<rect x="{x}" y="24" width="104" height="72" rx="12" fill="{PANEL}" stroke="{c}"/>'+text(x+52,60,str(v),28,c,800,anchor='middle')+text(x+52,83,l,12,DIM,anchor='middle')
s.drop(g,2,800,82,240,0,'guest',PK)
first=datetime.date.fromisoformat(days[0][0]); off=(first.weekday()+1)%7
cells=[]
for d,l,c in days:
    n=(datetime.date.fromisoformat(d)-first).days+off; cells.append((n//7,n%7,l,c))
a,b=13,6.2; groups=[[] for _ in range(6)]; last=max(w for w,*_ in cells)
for w,r,l,c in sorted(cells,key=lambda q:(q[0]+q[1],q[0])):
    x=110+(w-r)*a; y=160+(w+r)*b; z=3+(c/top)**.6*80 if c else 3
    T3=['#242a55','#155e75','#0e93b0','#22d3ee','#a5f3fc'][l]
    L=['#171b38','#0c3b4a','#095d70','#1593a6','#6bb9c4'][l]
    R=['#1c2144','#104c60','#0b788f','#1bb3ca','#85d6e0'][l]
    p=f'<path d="M{x-a} {y-z}L{x} {y+b-z}L{x} {y+b}L{x-a} {y}Z" fill="{L}"/><path d="M{x} {y+b-z}L{x+a} {y-z}L{x+a} {y}L{x} {y+b}Z" fill="{R}"/><path d="M{x} {y-b-z}L{x+a} {y-z}L{x} {y+b-z}L{x-a} {y-z}Z" fill="{T3}"/>'
    groups[0].append(p)
s.drop(''.join(groups[0]),3.2,520,330,0,120,'you',YE)
s.save('metrics.svg')

# Weekly activity graph
wk=[sum(c for *_,c in days[i:i+7]) for i in range(0,len(days),7)]
m=max(wk) or 1; step=820/(len(wk)-1)
pts=' '.join(f'{40+i*step:.1f},{240-v/m*170:.1f}' for i,v in enumerate(wk))
s=S(280)
g=text(40,40,'Contributions per week, past year',17,INK,700)+text(860,40,f'peak {m}',14,DIM,anchor='end')
g+=''.join(f'<path d="M40 {y}H860" stroke="{LINE}"/>' for y in (70,155,240))
g+=f'<polygon points="40,240 {pts} 860,240" fill="{CY}" fill-opacity=".18"/><polyline points="{pts}" fill="none" stroke="{CY}" stroke-width="3" stroke-linejoin="round"/>'
g+=text(40,264,days[0][0],12,DIM)+text(860,264,days[-1][0],12,DIM,anchor='end')
s.drop(g,1.4,700,150,-200,90,'ritik',CY)
s.save('activity.svg')

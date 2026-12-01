import math, random
random.seed(7)
BLUE="#1197F0"
def topo():
    paths=[]
    for cx,cy,n,base in [(1040,140,9,40),(120,760,7,50)]:
        for i in range(n):
            r=base+i*34; pts=[]
            ph=[random.uniform(0,6.28) for _ in range(3)]
            for k in range(73):
                a=k/72*2*math.pi
                rr=r*(1+0.10*math.sin(3*a+ph[0])+0.06*math.sin(5*a+ph[1])+0.04*math.sin(2*a+ph[2]))
                pts.append(f"{cx+rr*math.cos(a)*1.25:.1f},{cy+rr*math.sin(a):.1f}")
            paths.append(f'<polyline points="{" ".join(pts)}"/>')
    return f'<svg class="topo" viewBox="0 0 1200 800" preserveAspectRatio="none"><g fill="none" stroke="rgba(255,255,255,.055)" stroke-width="1.2">{"".join(paths)}</g></svg>'

CSS=f"""
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1200px;height:800px;font-family:Inter,'Helvetica Neue',Arial,sans-serif;color:#fff;
 background:radial-gradient(120% 90% at 30% 20%,#3a3a3e 0%,#1d1d20 55%,#121214 100%);position:relative;overflow:hidden}}
.topo{{position:absolute;inset:0;width:100%;height:100%}}
.wrap{{position:relative;padding:64px 72px;height:100%;display:flex;flex-direction:column;justify-content:center}}
.sec{{font-size:14px;font-weight:600;letter-spacing:.14em;text-transform:uppercase;color:rgba(255,255,255,.45);margin:44px 0 14px}}
.eyebrow{{font-size:15px;font-weight:600;letter-spacing:.18em;text-transform:uppercase;color:{BLUE}}}
h1{{font-size:54px;font-weight:800;font-style:italic;letter-spacing:-.02em;line-height:1;margin-top:14px}}
.sub{{font-size:19px;color:rgba(255,255,255,.62);margin-top:12px;font-style:italic}}
.people{{display:grid;grid-template-columns:repeat(3,1fr);gap:22px}}
.card{{background:rgba(40,40,43,.92);border-radius:18px;padding:24px 24px 22px;display:flex;gap:18px;align-items:center;
 box-shadow:0 1px 0 rgba(255,255,255,.06) inset}}
.av{{width:64px;height:64px;border-radius:50%;border:2.5px solid {BLUE};display:grid;place-items:center;
 font-size:26px;font-weight:800;font-style:italic;flex:none}}
.nm{{font-size:26px;font-weight:800;font-style:italic;letter-spacing:-.01em}}
.age{{font-size:16px;color:rgba(255,255,255,.6);margin-top:3px}}
.pill{{display:inline-block;margin-top:10px;font-size:13px;font-weight:600;padding:5px 11px;border-radius:99px;background:{BLUE};color:#fff}}
.pill.o{{background:transparent;border:1.5px solid rgba(255,255,255,.35);color:rgba(255,255,255,.85)}}
.tasks{{display:grid;grid-template-columns:1fr 1fr;gap:22px}}
.task{{background:rgba(40,40,43,.92);border-radius:18px;padding:26px 28px}}
.tl{{font-size:14px;font-weight:600;letter-spacing:.14em;text-transform:uppercase;color:rgba(255,255,255,.55)}}
.td{{font-size:20px;font-weight:700;font-style:italic;margin-top:6px}}
.tv{{font-size:64px;font-weight:800;font-style:italic;letter-spacing:-.03em;margin-top:14px;line-height:1}}
.tv small{{font-size:18px;font-weight:600;font-style:normal;color:rgba(255,255,255,.55);letter-spacing:0;margin-left:8px}}
.bar{{height:8px;border-radius:9px;background:rgba(255,255,255,.1);margin-top:18px;overflow:hidden}}
.bar i{{display:block;height:100%;background:{BLUE};border-radius:9px}}
.rows{{margin-top:52px;display:flex;flex-direction:column;gap:30px}}
.row{{background:rgba(40,40,43,.92);border-radius:18px;padding:28px 32px}}
.rh{{display:flex;justify-content:space-between;align-items:baseline}}
.big{{font-size:40px;font-weight:800;font-style:italic;color:{BLUE};letter-spacing:-.02em}}
.cmp{{display:grid;grid-template-columns:92px 1fr 90px;align-items:center;gap:16px;margin-top:16px;font-size:16px}}
.cmp .k{{color:rgba(255,255,255,.6)}}
.cmp .v{{font-weight:800;font-style:italic;font-size:22px;text-align:right}}
.track{{height:14px;border-radius:9px;background:rgba(255,255,255,.08);overflow:hidden}}
.track i{{display:block;height:100%;border-radius:9px;background:rgba(255,255,255,.35)}}
.track.a i{{background:{BLUE}}}
.foot{{margin-top:28px;font-size:15px;color:rgba(255,255,255,.5);font-style:italic}}
"""
def initials(n): return n[0]
def card(n,a,u,hl=False):
    return f'<div class="card"><div class="av">{initials(n)}</div><div><div class="nm">{n}</div><div class="age">Age {a}</div><span class="pill o">{u}</span></div></div>'
def task(num,desc,val,unit,sec):
    return f'<div class="task"><div class="tl">Task {num}</div><div class="td">{desc}</div><div class="tv">{val}<small>{unit}</small></div><div class="bar"><i style="width:{sec/120*100:.1f}%"></i></div></div>'
def page(body): return f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>{topo()}<div class="wrap">{body}</div></body></html>'

T1="Find a specific climb"; T2="Locate a climb with advanced search"
r1=page(f'''<div class="eyebrow">User Testing · Round 1</div><h1>Testing the current app</h1>
<div class="sub">Three climbers timed on two everyday tasks in the existing MTN Project app.</div>
<div class="sec">Participants</div><div class="people">{card("Patrick",23,"Occasional user")}{card("Torstein",22,"Daily user",True)}{card("Gary",58,"Rare user")}</div>
<div class="sec" style="margin-top:34px">Average time</div><div class="tasks">{task(1,T1,"23","sec avg",23)}{task(2,T2,"2","min avg",120)}</div>''')
r2=page(f'''<div class="eyebrow">User Testing · Round 2</div><h1>Testing the redesign</h1>
<div class="sub">After low-fi wireframing, three new climbers ran the same two tasks on our prototype.</div>
<div class="sec">Participants</div><div class="people">{card("Reid",21,"Occasional user")}{card("Addie",21,"One-time user",True)}{card("Alex",20,"Occasional user")}</div>
<div class="sec" style="margin-top:34px">Average time</div><div class="tasks">{task(1,T1,"16","sec avg",16)}{task(2,T2,"18","sec avg",18)}</div>''')
def row(num,desc,b,bs,a,as_,pct):
    return f'''<div class="row"><div class="rh"><div><div class="tl">Task {num}</div><div class="td">{desc}</div></div><div class="big">{pct}% faster</div></div>
<div class="cmp"><span class="k">Current</span><div class="track"><i style="width:{bs/120*100:.1f}%"></i></div><span class="v">{b}</span></div>
<div class="cmp"><span class="k">Redesign</span><div class="track a"><i style="width:{as_/120*100:.1f}%"></i></div><span class="v">{a}</span></div></div>'''
r3=page(f'''<div class="eyebrow">Results</div><h1>Faster on both tasks</h1>
<div class="sub">Average task times, current app vs. redesign.</div>
<div class="rows">{row(1,T1,"23s",23,"16s",16,30)}{row(2,T2,"2 min",120,"18s",18,85)}</div>
<div class="foot">Round 1: Patrick, Torstein, Gary · Round 2: Reid, Addie, Alex</div>''')
for i,h in enumerate([r1,r2,r3],start=1): open(f"g{i}.html","w").write(h)

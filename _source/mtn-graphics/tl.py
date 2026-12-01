exec(open("make.py").read().split("T1=")[0])
steps=["Start","Competitive analysis","Defining user personas","User testing + persona building",
       "Low-fi wireframing and UI ideation","Mid-fi prototyping","Round 2 user testing","Final product"]
n=len(steps); x0,x1=85,971; y=300
nodes=""
for i,t in enumerate(steps):
    x=x0+(x1-x0)*i/(n-1); up=i%2==1
    filled = i in (0,n-1)
    nodes+=f'<div class="nd{" f" if filled else ""}" style="left:{x}px;top:{y}px"></div>'
    nodes+=f'<div class="lb {"up" if up else "dn"}" style="left:{x}px;top:{y}px"><span class="num">{i+1:02d}</span>{t}</div>'
extra=f"""
.tline{{position:relative;height:560px;margin-top:10px}}
.line{{position:absolute;left:{x0}px;width:{x1-x0}px;top:{y}px;height:3px;margin-top:-1.5px;background:{BLUE};border-radius:3px}}
.nd{{position:absolute;width:24px;height:24px;margin:-12px 0 0 -12px;border-radius:50%;background:#1d1d20;border:3px solid {BLUE}}}
.nd.f{{background:{BLUE}}}
.lb{{position:absolute;width:170px;margin-left:-85px;text-align:center;font-size:19px;font-weight:700;font-style:italic;line-height:1.2}}
.lb.up{{transform:translateY(calc(-100% - 30px))}}
.lb.dn{{transform:translateY(30px)}}
.num{{display:block;font-size:13px;font-weight:600;font-style:normal;letter-spacing:.14em;color:{BLUE};margin-bottom:6px}}
"""
html=f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}{extra}</style></head><body>{topo()}<div class="wrap" style="justify-content:flex-start"><div class="eyebrow">Process</div><h1>Redesign timeline</h1><div class="tline"><div class="line"></div>{nodes}</div></div></body></html>'
open("g4.html","w").write(html)

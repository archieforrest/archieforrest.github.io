exec(open("make.py").read().split("T1=")[0])
ok='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg>'
no='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round"><path d="M7 7l10 10M17 7L7 17"/></svg>'
extra=f"""
.cgrid{{display:grid;grid-template-columns:1fr 1fr;gap:24px;margin-top:40px}}
.cc{{background:rgba(40,40,43,.92);border-radius:20px;padding:32px 36px 34px}}
.cn{{font-size:38px;font-weight:800;font-style:italic;letter-spacing:-.02em;margin-top:8px}}
.items{{margin-top:24px;display:flex;flex-direction:column;gap:16px}}
.it{{display:flex;align-items:center;gap:16px;font-size:21px;font-weight:600}}
.mk{{width:34px;height:34px;border-radius:50%;display:grid;place-items:center;flex:none}}
.mk svg{{width:18px;height:18px}}
.mk.y{{background:{BLUE};color:#fff}}
.mk.n{{border:2px solid rgba(255,255,255,.35);color:rgba(255,255,255,.8)}}
.take{{margin-top:24px;border-left:4px solid {BLUE};background:rgba(17,151,240,.10);border-radius:0 16px 16px 0;padding:22px 28px;font-size:21px;font-weight:600;font-style:italic}}
.take b{{color:{BLUE};font-style:normal;font-size:14px;letter-spacing:.14em;text-transform:uppercase;display:block;margin-bottom:6px}}
"""
def item(good,t): return f'<div class="it"><span class="mk {"y" if good else "n"}">{ok if good else no}</span>{t}</div>'
def cc(num,name,items): return f'<div class="cc"><div class="tl">Competitor {num}</div><div class="cn">{name}</div><div class="items">{"".join(item(g,t) for g,t in items)}</div></div>'
body=f'''<div class="eyebrow">Research</div><h1>Competitive analysis</h1>
<div class="cgrid">
{cc(1,"Kaya Climbing",[(True,"Well-designed, good experience"),(False,"Limited to bouldering")])}
{cc(2,"Rock Garden",[(False,"Underdeveloped"),(False,"Lacks climbing data")])}
</div>'''
open("g6.html","w").write(f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}{extra}</style></head><body>{topo()}<div class="wrap">{body}</div></body></html>')

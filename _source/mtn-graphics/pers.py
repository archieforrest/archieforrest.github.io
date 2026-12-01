exec(open("make.py").read().split("T1=")[0])
carab='<svg viewBox="0 0 64 64" fill="none" stroke="currentColor" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round"><path d="M32 54V30"/><path d="M32 36c-10 0-18-6-18-16 10 0 18 6 18 16z"/><path d="M32 30c0-10 8-17 18-17 0 10-8 17-18 17z"/><path d="M20 54h24"/></svg>'
book='<svg viewBox="0 0 64 64" fill="none" stroke="currentColor" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round"><path d="M32 18c-6-4-15-5-23-4v34c8-1 17 0 23 4 6-4 15-5 23-4V14c-8-1-17 0-23 4z"/><path d="M32 18v34"/><path d="M15 23c4 0 8 1 11 2.5M15 30c4 0 8 1 11 2.5M38 25.5c3-1.5 7-2.5 11-2.5M38 32.5c3-1.5 7-2.5 11-2.5"/></svg>'
extra=f"""
.pgrid{{display:grid;grid-template-columns:1fr 1fr;gap:24px;margin-top:40px}}
.pc{{background:rgba(40,40,43,.92);border-radius:20px;padding:34px 36px 36px}}
.ic{{width:96px;height:96px;border-radius:50%;border:2.5px solid {BLUE};display:grid;place-items:center;color:{BLUE}}}
.ic svg{{width:52px;height:52px}}
.pn{{font-size:36px;font-weight:800;font-style:italic;letter-spacing:-.02em;margin-top:26px}}
.tags{{display:flex;gap:8px;margin-top:14px;flex-wrap:wrap}}
.pd{{font-size:19px;line-height:1.5;color:rgba(255,255,255,.75);margin-top:20px}}
"""
def pc(icon,name,tags,desc):
    t="".join(f'<span class="pill o" style="margin-top:0">{x}</span>' for x in tags)
    return f'<div class="pc"><div class="ic">{icon}</div><div class="pn">{name}</div><div class="tags">{t}</div><div class="pd">{desc}</div></div>'
body=f'''<div class="eyebrow">Research</div><h1>User personas</h1>
<div class="pgrid">
{pc(carab,"The first-time climber",["Never climbed","Never used the app"],"Someone who has never climbed before. Because they're new to the sport, they have never used the Mountain Project app.")}
{pc(book,"The trad dad",["Decades of experience","New to the app"],"An experienced climber who has been at it for decades. He has relied on printed guidebooks his whole life and only recently started using Mountain Project, and he's still getting used to it.")}
</div>'''
open("g5.html","w").write(f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}{extra}</style></head><body>{topo()}<div class="wrap">{body}</div></body></html>')

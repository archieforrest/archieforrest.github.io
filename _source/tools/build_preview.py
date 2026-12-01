import re,base64,sys
src,out,css=sys.argv[1],sys.argv[2],sys.argv[3] if len(sys.argv)>3 else None
s=open(src).read()
if css: s=re.sub(r'<link[^>]*project\.css[^>]*>','<style>'+open(css).read()+'</style>',s)
def rep(m):
    path=m.group(2).replace("../","")
    mime={"svg":"image/svg+xml","png":"image/png"}.get(path.rsplit(".",1)[-1].lower(),"image/jpeg")
    try: return f'{m.group(1)}="data:{mime};base64,'+base64.b64encode(open(path,"rb").read()).decode()+'"'
    except FileNotFoundError: return m.group(0)
s=re.sub(r'(src|poster)="((?:\.\./)?images/[^"]+)"',rep,s)
if not css:
    for js in ["js/jspdf.umd.min.js","js/resume-pdf.js"]:
        s=s.replace(f'<script src="{js}"></script>','<script>'+open(js).read()+'</script>')
open(out,"w").write(s)

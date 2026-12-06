import os, re, base64, io, json
from PIL import Image
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); OUT=os.path.join(ROOT,"standalone")
import shutil; shutil.rmtree(OUT,ignore_errors=True); os.makedirs(OUT)
def datauri(path, maxw=None):
    im=Image.open(path)
    if maxw and im.width>maxw: im=im.resize((maxw,int(im.height*maxw/im.width)),Image.LANCZOS)
    b=io.BytesIO(); jpg=path.endswith(".jpg")
    (im.convert("RGB").save(b,"JPEG",quality=82,optimize=True) if jpg else im.save(b,"PNG",optimize=True))
    return f"data:image/{'jpeg' if jpg else 'png'};base64,"+base64.b64encode(b.getvalue()).decode()
logo=datauri(f"{ROOT}/assets/logo-dark.png",440); logoL=datauri(f"{ROOT}/assets/logo-light.png",440); mark=datauri(f"{ROOT}/assets/logo-mark.png",96); photo=datauri(f"{ROOT}/assets/matin-shahin.jpg",220)
css=open(f"{ROOT}/assets/common.css").read(); js=open(f"{ROOT}/assets/common.js").read()
tools=sorted(os.listdir(f"{ROOT}/tools"))
def tool_src(t): return open(f"{ROOT}/tools/{t}/index.html").read()
# 1) individual single-file tools (no hub link)
for t in tools:
    s=tool_src(t)
    a=f'<script>window.SVL_ASSETS={{logo:"{logo}",logoLight:"{logoL}",mark:"{mark}",photo:"{photo}",hub:"#",noHub:true}};</script>'
    s=s.replace('<link rel="stylesheet" href="../../assets/common.css">',f"<style>\n{css}\n</style>").replace('<script src="../../assets/common.js"></script>',a+f"\n<script>\n{js}\n</script>")
    assert "../../assets" not in s
    open(f"{OUT}/{t}.html","w").write(s)
# 2) all-in-one: hub + every tool inside one file
TD={}
for t in tools:
    s=tool_src(t)
    s=s.replace('<link rel="stylesheet" href="../../assets/common.css">','<style>%%CSS%%</style>').replace('<script src="../../assets/common.js"></script>','<script>%%ASSETS%%</script><script>%%JS%%</script>')
    TD[t]=s
pack={"css":css,"js":js,"assets":f'window.SVL_ASSETS={{logo:"{logo}",logoLight:"{logoL}",mark:"{mark}",photo:"{photo}",hub:"#tools",embedded:true}};',"tools":TD}
payload=json.dumps(pack).replace("</","<\\/")
h=open(f"{ROOT}/index.html").read()
h=h.replace('<link rel="stylesheet" href="assets/common.css">',f"<style>\n{css}\n</style>")
h=h.replace('<script src="assets/common.js"></script>',f"<script>\n{js}\n</script>")
h=h.replace('src="assets/logo-dark.png"',f'src="{logo}"').replace('href="assets/logo-mark.png"',f'href="{mark}"').replace('src="assets/matin-shahin.jpg"',f'src="{photo}"').replace('src="assets/logo-light.png"',f'src="{logoL}"')
h=re.sub(r'href:"tools/([^/]+)/index.html"',lambda m:f'href:"#{m.group(1)}"',h)
router='''<script id="svl-pack" type="application/json">'''+payload+'''</script>
<script>
(function(){
  const PK=JSON.parse(document.getElementById("svl-pack").textContent);
  let cur=null;
  function assemble(id){ return PK.tools[id].replace("%%CSS%%",()=>PK.css).replace("%%ASSETS%%",()=>PK.assets+'window.SVL_ASSETS.theme="'+(window.SVL&&SVL.theme||"dark")+'";').replace("%%JS%%",()=>PK.js); }
  function openTool(id){ let f=document.getElementById("svl-frame"); if(!f){ f=document.createElement("iframe"); f.id="svl-frame"; f.title="Simulator"; f.style.cssText="position:fixed;inset:0;width:100%;height:100%;border:0;z-index:1000;background:"+(window.SVL&&SVL.light?"#eef2f8":"#050914"); document.body.appendChild(f); } cur=id; f.srcdoc=assemble(id); document.body.style.overflow="hidden"; document.title=id.replace(/^\\d+-/,"").replace(/-/g," ")+" · Subsurface Visual Lab"; }
  function closeTool(){ const f=document.getElementById("svl-frame"); if(f) f.remove(); cur=null; document.body.style.overflow=""; document.title="Subsurface Visual Lab"; }
  function route(){ const h=decodeURIComponent(location.hash.slice(1)); if(PK.tools[h]) openTool(h); else { closeTool(); const el=h&&document.getElementById(h); if(el) setTimeout(()=>el.scrollIntoView(),30); } }
  window.addEventListener("hashchange",route);
  window.addEventListener("message",e=>{ const d=e.data||{}; if(d.svl==="home") location.hash="#tools"; else if(d.svl==="founder") location.hash="#founder"; else if(d.svl==="reload" && cur) openTool(cur); else if(d.svl==="theme" && window.SVL) SVL.setTheme(d.v, true); });
  route();
})();
</script>
</body>'''
h=h.replace("</body>",router,1) if h.count("</body>")==1 else h[::-1].replace(">ydob/<",router[::-1],1)[::-1]
open(f"{OUT}/Subsurface-Visual-Lab-All-in-One.html","w").write(h)
for f in sorted(os.listdir(OUT)): print(f, os.path.getsize(f"{OUT}/{f}")//1024,"KB")

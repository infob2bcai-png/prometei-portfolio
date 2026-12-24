from pathlib import Path
from html.parser import HTMLParser
import json,re,subprocess
from urllib.parse import urlparse
ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/"dist"
checks=[]
def check(name,condition):
    checks.append({"test":name,"status":"PASS" if condition else "FAIL"})
class Audit(HTMLParser):
    def __init__(self):super().__init__(convert_charrefs=True);self.tags=[];self.ids=[];self.links=[];self.images=[];self.h1=0;self.external=[]
    def handle_starttag(self,tag,attrs):
        a=dict(attrs);self.tags.append((tag,a))
        if "id" in a:self.ids.append(a["id"])
        if tag=="h1":self.h1+=1
        if tag in ["a","link","script","img"]:
            u=a.get("href") or a.get("src")
            if u and u.startswith("/"):self.links.append(urlparse(u).path)
            elif u and u.startswith("http"):self.external.append((tag,u))
        if tag=="img":self.images.append(a)
for file in sorted(OUT.rglob("*.html")):
    source = file.read_text(encoding="utf-8")
    p=Audit();p.feed(source);name=file.relative_to(OUT).as_posix()
    check(name+": shared typography and contact", "data-prometei-compact" in source and 'mailto:petrovalex0182@gmail.com' in source)
    check(name+": exactly one main heading",p.h1==1)
    check(name+": unique IDs",len(set(p.ids))==len(p.ids))
    check(name+": all local paths resolve",all((OUT/u.split("?")[0].lstrip("/")).exists() and (not (OUT/u.lstrip("/")).is_dir() or (OUT/u.lstrip("/")/"index.html").exists()) for u in p.links))
    check(name+": all image alt text",all(x.get("alt") for x in p.images))
    check(name+": no external scripts/images",not any(t in ["script","img"] for t,_ in p.external))
    check(name+": consent UI", "consent" in p.ids)
    check(name+": language switch",sum(1 for tag,a in p.tags if "data-lang-choice" in a)==2)
    if any(x in name for x in ("b2b/","design/","healthcare/","beauty/","real-estate/")):
        check(name+": module architecture and demo", "architecture" in p.ids and "demo" in p.ids)
check("16 HTML documents",len(list(OUT.rglob("*.html")))==16)
check("Russian portfolio stylesheet is present", (OUT/"assets/css/portfolio-r03.css").is_file())
check("no deployment token in default config",'"analyticsToken": ""' in (OUT/"assets/js/config.js").read_text())
for file in (OUT/"assets/js").glob("*.js"):
    res=subprocess.run(["node","--check",str(file)],capture_output=True)
    check(file.name+": JavaScript syntax",res.returncode==0)
check("Pages Function present",(ROOT/"functions/api/locale.js").is_file())
check("static archive assets present",len(list((OUT/"assets/images").glob("*.webp")))==4)
dest=ROOT/"qa";dest.mkdir(exist_ok=True)
(dest/"static_audit.json").write_text(json.dumps(checks,indent=2),encoding="utf-8")
failed=[x for x in checks if x["status"]=="FAIL"]
print("Static checks:",len(checks)-len(failed),"PASS",len(failed),"FAIL")
for x in failed:print(x)
raise SystemExit(bool(failed))

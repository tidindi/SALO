# -*- coding: utf-8 -*-
import os, re, base64, posixpath, json

ROT = "/home/claude/nettsted"
UT = "/home/claude/salo-forhandsvisning.html"

sider = {}
for root, dirs, files in os.walk(ROT):
    if "index.html" not in files: continue
    relmappe = os.path.relpath(root, ROT).replace("\\", "/")
    sider["/" if relmappe == "." else "/" + relmappe + "/"] = os.path.join(root, "index.html")

KILDE = "/home/claude/bilder-lett" if os.path.isdir("/home/claude/bilder-lett") else os.path.join(ROT, "assets/img")
bilder = {}
for f in os.listdir(KILDE):
    p = os.path.join(KILDE, f)
    mime = "image/png" if f.endswith(".png") else "image/jpeg"
    bilder[f] = f"data:{mime};base64," + base64.b64encode(open(p,"rb").read()).decode()

css = open(os.path.join(ROT, "assets/salo.css"), encoding="utf-8").read()
# bak fontene inn i CSS-en
for navn in ("courier-prime-400.woff2", "courier-prime-700.woff2", "newsreader.woff2", "plex-mono-400.woff2", "plex-mono-700.woff2"):
    d = base64.b64encode(open(os.path.join(ROT, "assets/fonter", navn), "rb").read()).decode()
    css = css.replace(f'url("fonter/{navn}")', f'url("data:font/woff2;base64,{d}")')

def rute_fra(bane, mappe):
    t = posixpath.normpath(posixpath.join(mappe, bane))
    return "#/" if t in (".", "") else "#/" + t.strip("./") + "/"

deler, topp_ruter = [], {}
for rute, filbane in sorted(sider.items()):
    s = open(filbane, encoding="utf-8").read()
    main = re.search(r"<main id=\"innhold\">(.*)</main>", s, re.S).group(1)
    over = re.search(r"</main>\s*(<div class=\"ticker.*?</div>\s*</div>)", s, re.S)
    if over: topp_ruter[rute] = over.group(1)
    mappe = "." if rute == "/" else rute.strip("/")
    tittel = re.search(r"<title>(.*?)</title>", s).group(1)
    def bytt(m):
        attr, verdi = m.group(1), m.group(2)
        if verdi.startswith(("http","mailto:","tel:","#","data:")) or verdi == "": return m.group(0)
        if "assets/img/" in verdi:
            return f'{attr}="{bilder.get(verdi.split("assets/img/")[-1], "")}"'
        if verdi.endswith((".css",".js",".woff2")): return m.group(0)
        return f'{attr}="{rute_fra(verdi, mappe)}"'
    main = re.sub(r'(href|src)="([^"]*)"', bytt, main)
    deler.append(f'<div class="side" data-rute="{rute}" data-tittel="{tittel}" hidden>\n{main}\n</div>')

nav = "".join(f'<a href="#/{u}" data-nav="/{u}">{n}</a>' for n,u in
  [("Tjenester","tjenester/"),("Arbeid","arbeid/"),("Perspektiver","perspektiver/"),
   ("Om SALO","om-salo/"),("English","pr-agency-norway/")])

html = f"""<!DOCTYPE html>
<html lang="nb"><head><meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>SALO Kommunikasjon — forhåndsvisning</title>
<style>
{css}
.varsel{{position:fixed;left:0;right:0;bottom:0;z-index:60;background:#0d0d0d;color:rgba(255,255,255,.72);
 padding:9px var(--pad);display:flex;justify-content:space-between;gap:16px;flex-wrap:wrap;
 font-family:"JetBrains Mono",monospace;font-size:10.5px;letter-spacing:.09em;text-transform:uppercase}}
.varsel button{{background:none;border:1px solid rgba(255,255,255,.4);color:#fff;cursor:pointer;font:inherit;padding:3px 9px}}
body{{padding-bottom:82px}}
.ticker{{bottom:44px !important}}
</style></head><body>
<a class="skip mono" href="#innhold">Til hovedinnhold</a>
<header class="masthead">
  <a class="merke" href="#/" aria-label="SALO Kommunikasjon – forside"><img src="{bilder['salo-logo.png']}" alt="SALO Kommunikasjon"></a>
</header>
<div class="menylinje mono">
  <span class="dim venstre"><span class="klokke" id="klokke">CET 00:00</span></span>
  <nav>{nav}</nav>
  <span class="dim hoyre"><a href="#/kontakt/">Kontakt</a></span>
</div>
<main id="innhold">
{chr(10).join(deler)}
</main>
{list(topp_ruter.values())[0] if topp_ruter else ""}
<div class="varsel">
  <span>Forhåndsvisning · {len(sider)} sider · Courier Prime + Newsreader</span>
  <span><span id="naavaerende">/</span> &nbsp; <button id="oversikt">Sidekart</button></span>
</div>
<script>
var sider = Array.prototype.slice.call(document.querySelectorAll('.side'));
var medTicker = {json.dumps(sorted(topp_ruter.keys()))};
function tid(){{var k=document.getElementById('klokke');
 if(k) k.textContent='CET '+new Date().toLocaleTimeString('nb-NO',{{timeZone:'Europe/Oslo',hour:'2-digit',minute:'2-digit'}});}}
tid(); setInterval(tid,20000);
function init(el){{
  var rute=el.querySelector('#rutenett'), liste=el.querySelector('#liste'),
      bR=el.querySelector('#btnRute'), bL=el.querySelector('#btnListe');
  if(bR&&bL){{bR.onclick=function(){{rute.classList.remove('skjult');liste.classList.remove('aktiv');
    bR.setAttribute('aria-pressed','true');bL.setAttribute('aria-pressed','false');}};
   bL.onclick=function(){{rute.classList.add('skjult');liste.classList.add('aktiv');
    bR.setAttribute('aria-pressed','false');bL.setAttribute('aria-pressed','true');}};}}
  var filtre=el.querySelectorAll('[data-filter]');
  Array.prototype.forEach.call(filtre,function(b){{b.onclick=function(){{
    var f=b.dataset.filter;
    Array.prototype.forEach.call(filtre,function(x){{x.setAttribute('aria-pressed',x===b?'true':'false');}});
    Array.prototype.forEach.call(el.querySelectorAll('[data-tags]'),function(k){{
      k.style.display=(f==='alle'||k.dataset.tags.indexOf('|'+f+'|')>-1)?'':'none';}});}};}});
}}
function vis(){{
  var r=location.hash.replace(/^#/,'')||'/';
  if(r.charAt(0)!=='/') r='/'+r;
  var funnet=false;
  sider.forEach(function(el){{var t=el.dataset.rute===r; el.hidden=!t;
    if(t){{funnet=true; document.title=el.dataset.tittel; init(el);}}}});
  if(!funnet){{sider[0].hidden=false; r=sider[0].dataset.rute;}}
  document.getElementById('naavaerende').textContent=r;
  Array.prototype.forEach.call(document.querySelectorAll('[data-nav]'),function(a){{
    if(r.indexOf(a.dataset.nav)===0) a.setAttribute('aria-current','page'); else a.removeAttribute('aria-current');}});
  window.scrollTo(0,0);
}}
window.addEventListener('hashchange',vis); vis();
document.getElementById('oversikt').onclick=function(){{
  alert('Alle sider:\\n\\n'+sider.map(function(el){{return el.dataset.rute;}}).sort().join('\\n'));}};
</script></body></html>
"""
open(UT,"w",encoding="utf-8").write(html)
print("Skrevet", round(os.path.getsize(UT)/1024), "KB,", len(sider), "sider")

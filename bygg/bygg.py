# -*- coding: utf-8 -*-
"""Genererer hele salokommunikasjon.no fra innhold.py + malene i denne filen.
Kjør: python3 bygg.py   →  skriver til /home/claude/nettsted"""
import os, re, json, shutil, html
from innhold import *
from artikler import ARTIKLER

# Casene vises i den rekkefølgen nummeret angir
CASER = sorted(CASER, key=lambda c: c["nr"])

HER = os.path.dirname(os.path.abspath(__file__))
UT = "/home/claude/nettsted"
DOMENE = "https://salokommunikasjon.no"

def finn_kilde(*kandidater):
    """Finner første mappe som finnes. Gjør bygget uavhengig av ett fast oppsett."""
    for k in kandidater:
        if os.path.isdir(k) and os.listdir(k):
            return k
    return None

BILDEKILDE = finn_kilde(os.path.join(HER, "bilder"), "/home/claude/bilder",
                        os.path.join(UT, "assets/img"))
FONTKILDE = finn_kilde(os.path.join(HER, "fonter"), "/home/claude/fonter",
                       os.path.join(UT, "assets/fonter"))

def rel(d): return "../" * d if d else ""

_MAL = {}
def dim(filnavn):
    """Leser bildets faktiske dimensjoner, slik at width/height kan settes."""
    if filnavn not in _MAL:
        try:
            from PIL import Image
            with Image.open(os.path.join(BILDEKILDE, filnavn)) as im:
                _MAL[filnavn] = im.size
        except Exception:
            _MAL[filnavn] = None
    return _MAL[filnavn]

def bildemal(filnavn):
    """Returnerer ' width="..." height="..."' eller tom streng."""
    d = dim(filnavn)
    return f' width="{d[0]}" height="{d[1]}"' if d else ""


def e(s): return html.escape(s, quote=False)

CSS = open(os.path.join(HER, "salo.css"), encoding="utf-8").read()
JS  = open(os.path.join(HER, "salo.js"),  encoding="utf-8").read()

# Versjonsmerke fra innholdet. Endres filene, endres adressen,
# og nettlesere henter ny versjon i stedet for den mellomlagrede.
import hashlib
V_CSS = hashlib.md5(CSS.encode("utf-8")).hexdigest()[:8]
V_JS  = hashlib.md5(JS.encode("utf-8")).hexdigest()[:8]

# ---------------------------------------------------------------- schema
ORG_LD = {
  "@context":"https://schema.org","@type":"Organization","name":"SALO Kommunikasjon",
  "url":DOMENE+"/","logo":DOMENE+"/assets/img/salo-logo.png","foundingDate":"2006",
  "email":"post@salokommunikasjon.no","telephone":"+4793232589",
  "description":"SALO er et erfarent PR- og kommunikasjonsmiljø som kombinerer strategisk rådgivning med full gjennomføringsevne.",
  "address":{"@type":"PostalAddress","addressLocality":"Trondheim","addressCountry":"NO"},
  "areaServed":[{"@type":"Country","name":"Norge"},{"@type":"City","name":"Oslo"},{"@type":"City","name":"Trondheim"}],
  "sameAs":["https://www.linkedin.com/company/salokommunikasjon"],
  "employee":[
    {"@type":"Person","name":"Ole Winther","jobTitle":"PR-rådgiver og daglig leder"},
    {"@type":"Person","name":"Linn Onarheim Winther","jobTitle":"Grafisk designer og kreativ leder"}]
}

def faq_ld(par):
    return {"@context":"https://schema.org","@type":"FAQPage",
      "mainEntity":[{"@type":"Question","name":s,"acceptedAnswer":{"@type":"Answer","text":a}} for s,a in par]}

def brodsmule_ld(ledd):
    return {"@context":"https://schema.org","@type":"BreadcrumbList",
      "itemListElement":[{"@type":"ListItem","position":i+1,"name":n,"item":DOMENE+"/"+u}
                         for i,(n,u) in enumerate(ledd)]}

# ---------------------------------------------------------------- byggeklosser
def hodesnutt(tittel, desc, dybde, kanonisk, jsonld, aktiv=None, delebilde="del-generell.jpg", sprak="nb", hreflang=None):
    r = rel(dybde)
    if sprak == "en":
        # Den engelske siden står alene. Menyen viser bare språkvalg.
        nav = f'<a href="{r}" hreflang="nb">Norwegian</a><a href="{r}{EN_STI}" aria-current=page>English</a>'
        hoyre = f'<a href="mailto:post@salokommunikasjon.no">Contact</a>'
    else:
        nav = "".join(f'<a href="{r}{u}"{" aria-current=page" if aktiv==u else ""}>{n}</a>' for n, u in NAV)
        nav += f'<a href="{r}{EN_STI}" hreflang="en" lang="en">English</a>'
        hoyre = f'<a href="{r}kontakt/">Kontakt</a>' 
    ld = "".join(f'<script type="application/ld+json">{json.dumps(o, ensure_ascii=False)}</script>\n' for o in jsonld)
    return f"""<!DOCTYPE html>
<html lang="{sprak}">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{e(tittel)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{DOMENE}{kanonisk}">
{hreflang or ""}
<meta property="og:type" content="website">
<meta property="og:locale" content="{"nb_NO" if sprak=="nb" else "en"}">
<meta property="og:site_name" content="SALO Kommunikasjon">
<meta property="og:title" content="{e(tittel)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{DOMENE}{kanonisk}">
<meta name="theme-color" content="#0d0d0d">
<link rel="icon" href="{r}favicon.ico" sizes="any">
<link rel="icon" type="image/png" sizes="32x32" href="{r}assets/img/favicon-32.png">
<link rel="icon" type="image/png" sizes="16x16" href="{r}assets/img/favicon-16.png">
<link rel="apple-touch-icon" href="{r}assets/img/apple-touch-icon.png">
<link rel="manifest" href="{r}site.webmanifest">
<meta property="og:image" content="{DOMENE}/assets/img/{delebilde}">\n<meta property="og:image:width" content="1200">\n<meta property="og:image:height" content="630">\n<meta name="twitter:card" content="summary_large_image">\n<meta name="twitter:title" content="{e(tittel)}">\n<meta name="twitter:description" content="{e(desc)}">\n<meta name="twitter:image" content="{DOMENE}/assets/img/{delebilde}">
<link rel="stylesheet" href="{r}assets/salo.css?v={V_CSS}">
<script defer src="https://plausible.io/js/pa-q5nb7_PLm4B3_nHkbGlip.js"></script>
<script>window.plausible=window.plausible||function(){{(plausible.q=plausible.q||[]).push(arguments)}},plausible.init=plausible.init||function(i){{plausible.o=i||{{}}}};plausible.init()</script>
{ld}</head>
<body>
<a class="skip mono" href="#innhold">Til hovedinnhold</a>
<header class="masthead">
  <a class="merke" href="{r}" aria-label="SALO Kommunikasjon – forside"><img src="{r}assets/img/salo-logo.png" alt="SALO Kommunikasjon"{bildemal("salo-logo.png")} fetchpriority="high"></a>
</header>
<div class="menylinje mono">
  <span class="dim venstre" aria-hidden="true"><span class="klokke" id="klokke">CET 00:00</span></span>
  <nav>{nav}</nav>
  <span class="dim hoyre">{hoyre}</span>
</div>
<main id="innhold">
"""

def ticker_html():
    rekke = "".join(f"<span>{e(t)}</span><span>·</span>" for t in TICKER)
    return f'<div class="ticker mono" aria-hidden="true"><div>{rekke}{rekke}</div></div>\n'

def bunn(dybde):
    r = rel(dybde)
    return f"""
<section class="kontakt" id="kontakt">
  <div class="meta mono">
    <span class="dim">Kontakt</span>
    <span class="dim">Basert i Trondheim</span>
    <span class="dim">Fast tilgjengelig i Oslo</span>
  </div>
  <h2>{e(KONTAKT_H2)}</h2>
  <p class="undertekst">{e(KONTAKT_LEAD)}</p>
  <a class="epost" href="mailto:post@salokommunikasjon.no">post@salokommunikasjon.no</a>
  <div class="rader mono">
    <div><span>Ole Winther</span><a href="tel:+4793232589">+47 93 23 25 89</a></div>
    <div><span>Linn Onarheim Winther</span><a href="tel:+4793815214">+47 93 81 52 14</a></div>
    <div><span>Sosialt</span><a href="https://www.linkedin.com/company/salokommunikasjon" rel="noopener">LinkedIn ↗</a></div>
  </div>
  <footer class="mono">
    <span>SALO Kommunikasjon · PR og kommunikasjon · Strategisk rådgivning, mediearbeid, innhold, tekst og design</span>
    <nav>
      <a href="{r}tjenester/">Tjenester</a>
      <a href="{r}arbeid/">Arbeid</a>
      <a href="{r}perspektiver/">Perspektiver</a>
      <a href="{r}om-salo/">Om SALO</a>
      <a href="{r}kontakt/">Kontakt</a>
      <a href="{r}personvern/">Personvern</a>
      <a href="{r}{EN_STI}" hreflang="en" lang="en">PR and communications in Norway</a>
    </nav>
    <span>Etablert 2006 · Trondheim / Oslo · © 2026</span>
  </footer>
</section>
</main>
""" + ticker_html() + f"""<script src="{r}assets/salo.js?v={V_JS}"></script>
</body>
</html>
"""

def sti(dybde, ledd):
    r = rel(dybde)
    d = ['<a href="%s">Hjem</a>' % (r or "./")]
    for navn, url in ledd[:-1]:
        d.append('<span class="dim">/</span>')
        d.append(f'<a href="{r}{url}">{e(navn)}</a>')
    d.append('<span class="dim">/</span>')
    d.append(f'<span class="dim">{e(ledd[-1][0])}</span>')
    return '<div class="sti mono">' + "".join(d) + "</div>"

def faq_html(par, start=1):
    ut = ['<section class="faq">']
    for i, (sp, sv) in enumerate(par, start):
        ut.append(f'<details><summary><span class="mono dim">{i:02d}</span><span>{e(sp)}</span><span class="tegn">+</span></summary><p>{e(sv)}</p></details>')
    ut.append("</section>")
    return "".join(ut)



def bildebaand(bilder, sti_prefiks):
    """Galleri med fast rutenett. Cellens format settes av casens egne bilder,
    slik at oppslag ikke tvinges inn i et stående format og omvendt.
    Bilder som avviker sterkt fra formatet vises hele mot en lys flate."""
    n = len(bilder)
    forhold = []
    for b in bilder:
        d = dim(b[0])
        forhold.append((d[0]/d[1]) if d else 1.5)
    sortert = sorted(forhold)
    median = sortert[len(sortert)//2]
    median = max(0.9, min(2.2, median))

    def figur(b, eget, klasse=""):
        avvik = abs(eget - median) / max(eget, median)
        k = [klasse] if klasse else []
        if avvik > 0.28:
            k.append("hel")
        pos = f' style="object-position:{b[2]}"' if len(b) > 2 else ""
        kl = f' class="{" ".join(k)}"' if k else ""
        return (f'<figure{kl}><img src="{sti_prefiks}{b[0]}" alt="{e(b[1])}"'
                f'{bildemal(b[0])}{pos} loading="lazy"></figure>')

    if n == 1:
        return f'<section class="galleri ett">{figur(bilder[0], forhold[0])}</section>'
    h = f'<section class="galleri" style="--celle:{median:.3f}">'
    antall = n - 1 if n % 2 else n
    for i in range(antall):
        h += figur(bilder[i], forhold[i])
    if n % 2:
        h += figur(bilder[-1], forhold[-1], "bred")
    return h + "</section>"

def video_html(v, dybde):
    """Klikk-for-å-laste. Vimeo kontaktes først når besøkende trykker avspill."""
    r = rel(dybde)
    return f"""
<section class="video">
  <div class="ramme" data-vimeo="{v['vimeo']}">
    <img src="{r}assets/img/{v['plakat']}" alt="{e(v['tittel'])}"{bildemal(v['plakat'])} loading="lazy">
    <button type="button" class="spill" aria-label="Spill av: {e(v['tittel'])}">
      <span class="trekant" aria-hidden="true"></span>
      <span class="mono">Spill av film</span>
    </button>
  </div>
  <p class="videotekst mono">{e(v['beskrivelse'])} Filmen ligger hos Vimeo og lastes først når du trykker avspill.</p>
</section>"""

def case_kort(c, dybde):
    r = rel(dybde)
    tags = "|" + "|".join(c["filtre"]) + "|"
    if c["bilder"]:
        b0 = c["bilder"][0]
        pos = f' style="object-position:{b0[2]}"' if len(b0) > 2 else ""
        ramme = (f'<div class="ramme"><img src="{r}assets/img/{b0[0]}" alt="{e(b0[1])}"'
                 f'{bildemal(b0[0])}{pos} loading="lazy"></div>')
    else:
        ramme = '<div class="ramme tom"></div>'
    return f"""<a class="kort" href="{r}arbeid/{c['slug']}/" data-tags="{e(tags)}">
  {ramme}
  <div class="rad"><div class="navn">{e(c['kort'])}</div><div class="mono dim">{c['nr']}</div></div>
  <div class="mono dim fag">{e(c['bransje'])} — {e(', '.join(c['filtre'][:3]))}</div>
</a>"""

def case_linje(c, dybde):
    r = rel(dybde)
    tags = "|" + "|".join(c["filtre"]) + "|"
    return f"""<a class="linje" href="{r}arbeid/{c['slug']}/" data-tags="{e(tags)}"><span class="mono dim">{c['nr']}</span><span class="navn">{e(c['kort'])}</span><span class="mono dim bransje">{e(c['bransje'])}</span><span class="mono dim fag">{e(', '.join(c['filtre'][:3]))}</span><span class="mono dim pil">↗</span></a>"""

def skriv(banesti, innhold):
    full = os.path.join(UT, banesti)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    open(full, "w", encoding="utf-8").write(innhold)

SIDER = []
def reg(url, prio, endret="2026-07-20"):
    SIDER.append((url, prio, endret))

EN_STI = ENGELSK["slug"] + "/"
HREFLANG = ('<link rel="alternate" hreflang="nb" href="' + DOMENE + '/">\n'
            '<link rel="alternate" hreflang="en" href="' + DOMENE + '/' + EN_STI + '">\n'
            '<link rel="alternate" hreflang="x-default" href="' + DOMENE + '/">')

# ---------------------------------------------------------------- FORSIDE
def bygg_forside():
    d = 0
    website_ld = {"@context":"https://schema.org","@type":"WebSite",
        "name":"SALO Kommunikasjon","url":DOMENE+"/","inLanguage":"nb-NO",
        "publisher":{"@type":"Organization","name":"SALO Kommunikasjon","url":DOMENE+"/"}}
    ld = [ORG_LD, website_ld, faq_ld(FAQ_FORSIDE)]
    h = hodesnutt(FORSIDE["title"], FORSIDE["desc"], d, "/", ld, hreflang=HREFLANG)
    h += f"""
<section class="hero">
  <h1>{chr(10).join('    <span>%s</span>' % e(l) for l in FORSIDE['hero'])}</h1>
  <div class="under">
    <div>
      <span class="mono dim">01 — Hvem vi er</span>
      <p style="margin-top:12px">{e(FORSIDE['ingress'])}</p>
      <div class="knapper mono"><a class="knapp" href="tjenester/">Se tjenestene</a><a class="knapp sek" href="kontakt/">Ta kontakt</a></div>
    </div>
    <div>
      <span class="mono dim">02 — Hvordan vi jobber</span>
      <p style="margin-top:12px">{e(FORSIDE['kjerne'][0])}</p>
      <p>{e(FORSIDE['kjerne'][1])}</p>
    </div>
  </div>
</section>
<div class="hode" id="tjenester"><div class="tittel">Tre hovedområder</div><div class="mono dim">Slik er tjenestene organisert</div></div>
<section class="blokker">"""
    for i, (navn, tekst, lenketekst, url) in enumerate(HOVEDOMRADER, 1):
        h += f"""
  <div><span class="mono dim">{i:02d}</span><h3>{e(navn)}</h3><p>{e(tekst)}</p><a class="lenke mono" href="{url}">{e(lenketekst)} ↗</a></div>"""
    h += """
</section>
<div class="hode"><div class="tittel">Hvorfor SALO</div><div class="mono dim">04 punkter</div></div>
<section class="fire">"""
    for i, (t, p) in enumerate(HVORFOR, 1):
        h += f'\n  <div><span class="mono dim">{i:02d}</span><h3>{e(t)}</h3><p>{e(p)}</p></div>'
    h += f"""
</section>
<div class="hode" id="arbeid">
  <div class="tittel">Utvalgt arbeid</div>
  <div class="verktoy"><button id="btnRute" aria-pressed="true">Rutenett</button><button id="btnListe" aria-pressed="false">Liste</button></div>
</div>
<div class="tekst">
  <div class="venstre"><span class="mono dim">Referanser</span></div>
  <div class="hoyre"><p>{e(FORSIDE['arbeid_lead'][0])}</p><p>{e(FORSIDE['arbeid_lead'][1])}</p><a class="lenke mono" href="arbeid/">Se utvalgt arbeid ↗</a></div>
</div>
<section class="arbeid">
  <div class="rutenett" id="rutenett">
""" + "\n".join(case_kort(c, 0) for c in CASER) + """
  </div>
  <div class="liste" id="liste" hidden>
""" + "\n".join(case_linje(c, 0) for c in CASER) + """
  </div>
</section>
<div class="hode"><div class="tittel">Kort om SALO</div><div class="mono dim">Trondheim / Oslo</div></div>
<section class="to">
""" + f"""  <div><span class="mono dim">Menneskene</span><h3>{e(FORSIDE['om_h3'])}</h3><p>{e(FORSIDE['om'])}</p><a class="lenke mono" href="om-salo/">Les mer om SALO ↗</a></div>
  <div><span class="mono dim">Perspektiver</span><h3>{e(FORSIDE['perspektiver_h3'])}</h3><p>{e(FORSIDE['perspektiver'])}</p><a class="lenke mono" href="perspektiver/">Les Perspektiver ↗</a></div>
</section>
<div class="hode" id="sporsmal"><div class="tittel">Spørsmål og svar</div><div class="mono dim">08 spørsmål</div></div>
{faq_html(FAQ_FORSIDE)}
"""
    h += bunn(0)
    skriv("index.html", h)
    reg("/", "1.0")

# ---------------------------------------------------------------- TJENESTER
def bygg_tjenester():
    d = 1
    t = TJENESTER_SAMLESIDE
    ledd = [("Hjem",""),("Tjenester","tjenester/")]
    ld = [ORG_LD, brodsmule_ld(ledd)]
    h = hodesnutt(t["title"], t["desc"], d, "/tjenester/", ld, aktiv="tjenester/")
    h += f"""
<section class="sidehode">
  {sti(d, [("Tjenester","tjenester/")])}
  <h1 class="sidetittel">{e(t['hero'])}</h1>
  <p class="lead">{e(t['lead'])}</p>
</section>
<div class="hode"><div class="tittel">Tre hovedområder</div><div class="mono dim">Slik er tjenestene organisert</div></div>
<section class="blokker">"""
    for i, (navn, tekst) in enumerate(t["grupper"], 1):
        h += f'\n  <div><span class="mono dim">{i:02d}</span><h3>{e(navn)}</h3><p>{e(tekst)}</p></div>'
    h += """
</section>
<div class="hode"><div class="tittel">Alle tjenester</div><div class="mono dim">07 tjenester</div></div>
<section class="arbeid">
  <div class="rutenett">"""
    for tj in TJENESTER:
        h += f"""
    <a class="kort" href="../tjenester/{tj['slug']}/">
      <div class="rad"><div class="navn">{e(tj['navn'])}</div><div class="mono dim">{tj['nr']}</div></div>
      <div class="mono dim fag">{e(tj['gruppe'])}{' · Prioritert' if tj['prioritert'] else ''}</div>
      <p style="margin-top:14px;max-width:44ch;color:#333">{e(tj['lead'])}</p>
      <span class="lenke mono">Se tjenesten ↗</span>
    </a>"""
    h += """
  </div>
</section>
"""
    h += bunn(d)
    skriv("tjenester/index.html", h)
    reg("/tjenester/", "0.9")

def bygg_tjenesteside(tj):
    d = 2
    ledd = [("Hjem",""),("Tjenester","tjenester/"),(tj["navn"], f"tjenester/{tj['slug']}/")]
    service_ld = {"@context":"https://schema.org","@type":"Service","name":tj["navn"],
        "serviceType":tj["navn"],"description":tj["lead"],
        "provider":{"@type":"Organization","name":"SALO Kommunikasjon","url":DOMENE+"/"},
        "areaServed":{"@type":"Country","name":"Norge"},
        "url":f"{DOMENE}/tjenester/{tj['slug']}/"}
    ld = [service_ld, faq_ld(tj["faq"]), brodsmule_ld(ledd)]
    h = hodesnutt(tj["title"], tj["desc"], d, f"/tjenester/{tj['slug']}/", ld, aktiv="tjenester/")
    h += f"""
<section class="sidehode">
  {sti(d, [("Tjenester","tjenester/"),(tj['navn'], '')])}
  <h1 class="sidetittel">{e(tj['navn'])}</h1>
  <p class="lead">{e(tj['lead'])}</p>
</section>
<div class="tekst">
  <div class="venstre"><span class="mono dim">{tj['nr']} — {e(tj['gruppe'])}</span></div>
  <div class="hoyre">{''.join('<p>%s</p>' % e(p) for p in tj['brod'])}</div>
</div>
<div class="hode"><div class="tittel">Verdien for kunden</div><div class="mono dim">{len(tj['verdi']):02d} punkter</div></div>
<section class="punkter"><ul>"""
    for i, v in enumerate(tj["verdi"], 1):
        h += f'<li><span>{i:02d}</span><span style="color:#222">{e(v)}</span></li>'
    h += f"""</ul></section>
<div class="tekst">
  <div class="venstre"><span class="mono dim">Når du trenger oss</span></div>
  <div class="hoyre"><p>{e(tj['nar'])}</p></div>
</div>
<div class="hode"><div class="tittel">Eksempler på leveranser</div><div class="mono dim">{len(tj['leveranser']):02d} leveranser</div></div>
<section class="punkter"><ul>"""
    for i, v in enumerate(tj["leveranser"], 1):
        h += f'<li><span>{i:02d}</span><span style="color:#222">{e(v)}</span></li>'
    h += "</ul></section>"
    if tj["caser"]:
        h += '<div class="hode"><div class="tittel">Relatert arbeid</div><div class="mono dim">Fra arkivet</div></div><section class="videre">'
        for s in tj["caser"]:
            c = next(x for x in CASER if x["slug"] == s)
            h += f'<a href="../../arbeid/{c["slug"]}/"><span class="mono dim">Case {c["nr"]}</span><div class="navn">{e(c["kort"])}</div><p class="mono dim" style="margin-top:8px">{e(c["bransje"])}</p></a>'
        h += "</section>"
    h += f'<div class="hode"><div class="tittel">Spørsmål og svar</div><div class="mono dim">{len(tj["faq"]):02d} spørsmål</div></div>'
    h += faq_html(tj["faq"])
    andre = [x for x in TJENESTER if x["slug"] != tj["slug"]][:3]
    h += '<div class="hode"><div class="tittel">Andre tjenester</div><div class="mono dim">Se også</div></div><section class="videre">'
    for a in andre:
        h += f'<a href="../{a["slug"]}/"><span class="mono dim">{a["nr"]} — {e(a["gruppe"])}</span><div class="navn">{e(a["navn"])}</div><p class="mono dim" style="margin-top:8px">Se tjenesten ↗</p></a>'
    h += "</section>"
    h += bunn(d)
    skriv(f"tjenester/{tj['slug']}/index.html", h)
    reg(f"/tjenester/{tj['slug']}/", "0.8")

# ---------------------------------------------------------------- ARBEID
def bygg_arbeid():
    d = 1
    a = ARBEID_SIDE
    ledd = [("Hjem",""),("Arbeid","arbeid/")]
    ld = [ORG_LD, brodsmule_ld(ledd)]
    h = hodesnutt(a["title"], a["desc"], d, "/arbeid/", ld, aktiv="arbeid/")
    filterknapper = '<button data-filter="alle" aria-pressed="true">Alle</button>' + "".join(
        f'<button data-filter="{e(f)}" aria-pressed="false">{e(f)}</button>' for f in a["filtre"])
    h += f"""
<section class="sidehode">
  {sti(d, [("Arbeid","arbeid/")])}
  <h1 class="sidetittel">{e(a['hero'])}</h1>
  <p class="lead">{e(a['lead'])}</p>
</section>
<div class="hode">
  <div class="tittel">Arkivet</div>
  <div class="verktoy"><button id="btnRute" aria-pressed="true">Rutenett</button><button id="btnListe" aria-pressed="false">Liste</button></div>
</div>
<div class="hode" style="margin:0 0 22px">
  <div class="mono dim">Filtrer</div>
  <div class="verktoy">{filterknapper}</div>
</div>
<section class="arbeid">
  <div class="rutenett" id="rutenett">
""" + "\n".join(case_kort(c, 1) for c in CASER) + """
  </div>
  <div class="liste" id="liste" hidden>
""" + "\n".join(case_linje(c, 1) for c in CASER) + """
  </div>
</section>
"""
    h += bunn(d)
    skriv("arbeid/index.html", h)
    reg("/arbeid/", "0.9")

def bygg_caseside(c):
    d = 2
    ledd = [("Hjem",""),("Arbeid","arbeid/"),(c["kort"], f"arbeid/{c['slug']}/")]
    art = {"@context":"https://schema.org","@type":"CreativeWork","name":c["tittel"],
           "description":c["lead"],"about":c["kunde"],"temporalCoverage":c["periode"],
           "creator":{"@type":"Organization","name":"SALO Kommunikasjon","url":DOMENE+"/"},
           "url":f"{DOMENE}/arbeid/{c['slug']}/"}
    if c.get("video"):
        art["video"] = {"@type":"VideoObject","name":c["video"]["tittel"],
                        "description":c["video"]["beskrivelse"],
                        "thumbnailUrl":f"{DOMENE}/assets/img/{c['video']['plakat']}",
                        "embedUrl":f"https://player.vimeo.com/video/{c['video']['vimeo']}",
                        "uploadDate":c["periode"][:4] + "-01-01"}
    if c.get("saker"):
        art["workExample"] = [{"@type":"Article","headline":a["tittel"],
                               "publisher":{"@type":"Organization","name":a["kilde"]},
                               "url":a["url"]} for a in c["saker"]]
    if c.get("omtale"):
        art["subjectOf"] = [{"@type":"NewsArticle","headline":o["tittel"],
                             "publisher":{"@type":"Organization","name":o["publisert"]},
                             "datePublished":o["iso"],"url":o["url"]} for o in c["omtale"]]
    ld = [art, brodsmule_ld(ledd)]
    _del = {"coca-cola-fifa-world-cup-trophy-tour":"del-coca-cola-fifa.jpg",
        "coca-cola-norsk-relevans":"del-coca-cola.jpg",
        "finn-no-redaksjonelt-innhold":"del-finn.jpg",
        "allente-lokal-pr-ressurs":"del-allente.jpg",
        "norgesgruppen-handle":"del-handle.jpg",
        "hvrmnnsn-merkevareutvikling":"del-hvrmnnsn.jpg",
        "mcdonalds-redaksjonell-totalproduksjon":"del-mcdonalds.jpg",
        "tigerstaden-magasin":"del-tigerstaden.jpg"}.get(c["slug"], "del-generell.jpg")
    h = hodesnutt(f"{c['tittel']} | SALO", c["lead"][:155], d, f"/arbeid/{c['slug']}/", ld, aktiv="arbeid/", delebilde=_del)
    h += f"""
<section class="sidehode">
  {sti(d, [("Arbeid","arbeid/"),(c['kort'], '')])}
  <h1 class="sidetittel">{e(c['tittel'])}</h1>
  <p class="lead">{e(c['lead'])}</p>
</section>
<section class="faktafelt mono">
  <div><span>Kunde</span>{e(c['kunde'])}</div>
  <div><span>Periode</span>{e(c['periode'])}</div>
  <div><span>Tjenester</span>{e(c['tjenester'])}</div>
</section>
"""
    if c["bilder"]:
        h += bildebaand(c["bilder"], "../../assets/img/")
    for tittel, avsnitt in c["seksjoner"]:
        h += f"""
<div class="tekst">
  <div class="venstre"><span class="mono dim">{e(tittel)}</span></div>
  <div class="hoyre">{''.join('<p>%s</p>' % e(p) for p in avsnitt)}</div>
</div>"""
    if c.get("video"):
        h += video_html(c["video"], d)
    if c.get("saker"):
        h += (f'<div class="hode"><div class="tittel">{e(c["saker_tittel"])}</div></div>'
              '<section class="arbeid"><div class="liste aktiv">')
        for i, a in enumerate(c["saker"], 1):
            h += (f'<a class="linje ekstern" href="{a["url"]}" rel="noopener">'
                  f'<span class="mono dim">{i:02d}</span><span class="navn">{e(a["tittel"])}</span>'
                  f'<span class="inngang"></span>'
                  f'<span class="mono dim kilde">{e(a["kilde"])}</span>'
                  f'<span class="mono dim pil">↗</span></a>')
        h += "</div></section>"
    if c.get("omtale"):
        h += '<div class="hode"><div class="tittel">Omtalt i</div><div class="mono dim">Bransjepressen</div></div><section class="arbeid"><div class="liste aktiv">'
        for i, o in enumerate(c["omtale"], 1):
            h += (f'<a class="linje ekstern" href="{o["url"]}" rel="noopener">'
                  f'<span class="mono dim">{i:02d}</span><span class="navn">{e(o["tittel"])}</span>'
                  f'<span class="inngang"></span>'
                  f'<span class="mono dim kilde">{e(o["publisert"])} · {e(o["dato"])}</span>'
                  f'<span class="mono dim pil">↗</span></a>')
        h += "</div></section>"
    h += '<div class="hode"><div class="tittel">Tjenester brukt i oppgaven</div><div class="mono dim">Les mer</div></div><section class="videre">'
    for s in c["brukte"]:
        tj = next(x for x in TJENESTER if x["slug"] == s)
        h += f'<a href="../../tjenester/{tj["slug"]}/"><span class="mono dim">{tj["nr"]} — {e(tj["gruppe"])}</span><div class="navn">{e(tj["navn"])}</div><p class="mono dim" style="margin-top:8px">Se tjenesten ↗</p></a>'
    h += "</section>"
    idx = CASER.index(c)
    naboer = [CASER[(idx+1) % len(CASER)], CASER[(idx+2) % len(CASER)], CASER[(idx+3) % len(CASER)]]
    h += '<div class="hode"><div class="tittel">Mer arbeid</div><div class="mono dim">Fra arkivet</div></div><section class="videre">'
    for n in naboer:
        h += f'<a href="../{n["slug"]}/"><span class="mono dim">Case {n["nr"]}</span><div class="navn">{e(n["kort"])}</div><p class="mono dim" style="margin-top:8px">{e(n["bransje"])}</p></a>'
    h += "</section>"
    h += bunn(d)
    skriv(f"arbeid/{c['slug']}/index.html", h)
    reg(f"/arbeid/{c['slug']}/", "0.7")

# ---------------------------------------------------------------- OM SALO
def bygg_om():
    d = 1
    ledd = [("Hjem",""),("Om SALO","om-salo/")]
    ole = {"@context":"https://schema.org","@type":"Person","name":"Ole Winther",
      "jobTitle":"PR-rådgiver og daglig leder","worksFor":{"@type":"Organization","name":"SALO Kommunikasjon","url":DOMENE+"/"},
      "knowsAbout":["PR","Merkevare-PR","Mediearbeid","Omdømme","Strategisk kommunikasjon"],
      "image":f"{DOMENE}/assets/img/"+OM["portrett"][0],
      "url":f"{DOMENE}/om-salo/"}
    linn = {"@context":"https://schema.org","@type":"Person","name":"Linn Onarheim Winther",
      "jobTitle":"Grafisk designer og kreativ leder","worksFor":{"@type":"Organization","name":"SALO Kommunikasjon","url":DOMENE+"/"},
      "knowsAbout":["Grafisk design","Visuell kommunikasjon","Innholdsproduksjon","Redaksjonell design"],
      "image":f"{DOMENE}/assets/img/"+OM["portrett"][0],
      "url":f"{DOMENE}/om-salo/"}
    org_omtalt = dict(ORG_LD)
    org_omtalt["subjectOf"] = [
        {"@type":"NewsArticle","headline":b["tittel"],
         "publisher":{"@type":"Organization","name":pub},
         "datePublished":dato,"url":url}
        for b in OM["byravalg"] for pub, dato, url in b["kilder"]]
    ld = [org_omtalt, ole, linn, faq_ld(OM["faq"]), brodsmule_ld(ledd)]
    h = hodesnutt(OM["title"], OM["desc"], d, "/om-salo/", ld, aktiv="om-salo/")
    h += f"""
<section class="sidehode">
  {sti(d, [("Om SALO","om-salo/")])}
  <h1 class="sidetittel">{e(OM['hero'])}</h1>
  <p class="lead">{e(OM['lead'])}</p>
</section>
<section class="portrett">
  <figure>
    <img src="../assets/img/{OM['portrett'][0]}" alt="{e(OM['portrett'][1])}"{bildemal(OM["portrett"][0])}>
  </figure>
</section>
"""
    for i, (tittel, avsnitt) in enumerate(OM["seksjoner"], 1):
        h += f"""
<div class="tekst">
  <div class="venstre"><span class="mono dim">{i:02d}</span><h3 style="margin-top:10px">{e(tittel)}</h3></div>
  <div class="hoyre">{''.join('<p>%s</p>' % e(p) for p in avsnitt)}</div>
</div>"""
    h += f'<div class="hode"><div class="tittel">{e(OM["byravalg_tittel"])}</div><div class="mono dim">{len(OM["byravalg"]):02d} oppføringer</div></div>'
    if OM.get("byravalg_ingress"):
        h += (f'<div class="tekst">\n  <div class="venstre"><span class="mono dim">Omtalt utenfra</span></div>\n'
              f'  <div class="hoyre"><p>{e(OM["byravalg_ingress"])}</p></div>\n</div>')
    h += '<section class="byravalg">'
    for b in OM["byravalg"]:
        lenker = " · ".join(f'<a href="{u}" rel="noopener">{e(n)} ↗</a>' for n, _, u in b["kilder"])
        h += '<div class="post">'
        if b.get("bilde"):
            fil, alt = b["bilde"]
            h += (f'<figure><img src="../assets/img/{fil}" alt="{e(alt)}"'
                  f'{bildemal(fil)} loading="lazy"></figure>')
        h += (f'<div class="innhold"><div class="navn">{e(b["navn"])}</div>'
              f'<p class="inngang">{e(b["tittel"])}</p>'
              f'<p class="mono dim kilde">{lenker}<br>{e(b["dato"])}</p></div></div>')
    h += "</section>"
    h += f'<div class="hode"><div class="tittel">Spørsmål og svar</div><div class="mono dim">{len(OM["faq"]):02d} spørsmål</div></div>'
    h += faq_html(OM["faq"])
    h += bunn(d)
    skriv("om-salo/index.html", h)
    reg("/om-salo/", "0.8")

# ---------------------------------------------------------------- PERSPEKTIVER
def bygg_perspektiver():
    d = 1
    p = PERSPEKTIVER
    ledd = [("Hjem",""),("Perspektiver","perspektiver/")]
    OLE_LD = {"@type":"Person","name":"Ole Winther",
              "jobTitle":"PR-rådgiver og daglig leder",
              "worksFor":{"@type":"Organization","name":"SALO Kommunikasjon","url":DOMENE+"/"}}
    def artikkel_ld(a):
        felles = {"headline":a["tittel"],
                  "publisher":{"@type":"Organization","name":a["publisert"]},
                  "datePublished":a["iso"], "url":a["url"]}
        if a["type"] == "Kommentar":
            return dict({"@type":"OpinionNewsArticle","author":OLE_LD}, **felles)
        return dict({"@type":"NewsArticle","mentions":OLE_LD}, **felles)
    liste_ld = {"@context":"https://schema.org","@type":"ItemList",
        "name":p["eksternt_tittel"],
        "itemListElement":[{"@type":"ListItem","position":i+1,"item":artikkel_ld(a)}
            for i, a in enumerate(p["eksternt"])]}
    ld = [ORG_LD, liste_ld, brodsmule_ld(ledd)]
    h = hodesnutt(p["title"], p["desc"], d, "/perspektiver/", ld, aktiv="perspektiver/")
    _eks = (f'<div class="tekst">\n  <div class="venstre"><span class="mono dim">Publisert utenfor SALO</span></div>\n'
            f'  <div class="hoyre"><p>{e(p["eksternt_ingress"])}</p></div>\n</div>'
            ) if p.get("eksternt_ingress") else ""
    h += f"""
<section class="sidehode">
  {sti(d, [("Perspektiver","perspektiver/")])}
  <h1 class="sidetittel">{e(p['hero'])}</h1>
  <p class="lead">{e(p['lead'])}</p>
</section>
<div class="hode"><div class="tittel">{e(p['egne_tittel'])}</div><div class="mono dim">{len(ARTIKLER):02d} tekster</div></div>
<div class="tekst">
  <div class="venstre"><span class="mono dim">Fagstoff</span></div>
  <div class="hoyre"><p>{e(p['egne_ingress'])}</p></div>
</div>
<section class="arbeid">
  <div class="liste aktiv">""" + "".join(
    f'<a class="linje ekstern" href="{a["slug"]}/"><span class="mono dim">{i:02d}</span>'
    f'<span class="navn">{e(a["tittel"])}</span>'
    f'<span class="inngang">{e(a["ingress"][:150])}{"…" if len(a["ingress"])>150 else ""}</span>'
    f'<span class="mono dim kilde">{e(a["dato"])}<br>{e(a["kategori"])}</span>'
    f'<span class="mono dim pil">→</span></a>'
    for i, a in enumerate(sorted(ARTIKLER, key=lambda x: x["iso"], reverse=True), 1)) + f"""
  </div>
</section>
<div class="hode"><div class="tittel">{e(p['eksternt_tittel'])}</div><div class="mono dim">{len(p['eksternt']):02d} oppføringer</div></div>
{_eks}
<section class="arbeid">
  <div class="liste aktiv">""" + "".join(
    f'\n    <a class="linje ekstern" href="{a["url"]}" rel="noopener"><span class="mono dim">{i:02d}</span><span class="navn">{e(a["tittel"])}</span><span class="inngang">{e(a["inngang"])}</span><span class="mono dim kilde">{e(a["publisert"])} · {e(a["dato"])}<br>{e(a["type"])}</span><span class="mono dim pil">↗</span></a>'
    for i, a in enumerate(sorted(p["eksternt"], key=lambda x: x["iso"], reverse=True), 1)) + """
  </div>
</section>
"""
    h += bunn(d)
    skriv("perspektiver/index.html", h)
    reg("/perspektiver/", "0.6")

# ---------------------------------------------------------------- KONTAKT
def bygg_kontakt():
    d = 1
    k = KONTAKT
    ledd = [("Hjem",""),("Kontakt","kontakt/")]
    ld = [ORG_LD, brodsmule_ld(ledd)]
    h = hodesnutt(k["title"], k["desc"], d, "/kontakt/", ld)
    felt = k["skjema"]
    h += f"""
<section class="sidehode">
  {sti(d, [("Kontakt","kontakt/")])}
  <h1 class="sidetittel">{e(k['hero'])}</h1>
  <p class="lead">{e(k['lead'])}<br><br>{e(k['geo'])}</p>
</section>
<div class="hode"><div class="tittel">Hva kan vi hjelpe med?</div><div class="mono dim">Kontaktskjema</div></div>
<form class="skjema" id="kontaktskjema" method="POST" action="https://formspree.io/f/xqpzzpql">
  <label><span class="mono dim">{e(felt[0])}</span><input type="text" name="Navn" autocomplete="name" required></label>
  <label><span class="mono dim">{e(felt[1])}</span><input type="text" name="Virksomhet" autocomplete="organization"></label>
  <label><span class="mono dim">{e(felt[2])}</span><input type="email" name="email" autocomplete="email" required></label>
  <label><span class="mono dim">{e(felt[3])}</span><textarea name="Behov" rows="5" required></textarea></label>
  <input type="text" name="_gotcha" tabindex="-1" autocomplete="off" aria-hidden="true" class="felle">
  <input type="hidden" name="_subject" value="Ny henvendelse fra salokommunikasjon.no">
  <button type="submit">Send henvendelse</button>
  <p class="status mono" id="skjemastatus" role="status" aria-live="polite"></p>
  <p class="mono dim" style="margin-top:18px">{e(k['notis'])}</p>
</form>
<div class="hode"><div class="tittel">Direkte kontakt</div><div class="mono dim">03 kanaler</div></div>
<section class="videre">
  <a href="mailto:post@salokommunikasjon.no"><span class="mono dim">E-post</span><div class="navn">post@salokommunikasjon.no</div></a>
  <a href="tel:+4793232589"><span class="mono dim">Ole Winther</span><div class="navn">+47 93 23 25 89</div></a>
  <a href="tel:+4793815214"><span class="mono dim">Linn Onarheim Winther</span><div class="navn">+47 93 81 52 14</div></a>
</section>
"""
    h += bunn(d)
    skriv("kontakt/index.html", h)
    reg("/kontakt/", "0.8")


# ---------------------------------------------------------------- PERSONVERN
def bygg_personvern():
    d = 1
    pv = PERSONVERN
    ledd = [("Hjem",""),("Personvern","personvern/")]
    ld = [ORG_LD, brodsmule_ld(ledd)]
    h = hodesnutt(pv["title"], pv["desc"], d, "/personvern/", ld)
    lead = "".join(f"<p>{e(x)}</p>" for x in pv["lead"])
    h += f"""
<section class="sidehode">
  {sti(d, [("Personvern","personvern/")])}
  <h1 class="sidetittel">{e(pv['hero'])}</h1>
  <div class="lead">{lead}</div>
</section>
"""
    kontaktblokk = (
        f'<p class="kontaktkort">Organisasjonsnummer: {e(pv["orgnr"])}<br>'
        'E-post: <a href="mailto:post@salokommunikasjon.no">post@salokommunikasjon.no</a><br>'
        'Telefon: <a href="tel:+4793232589">+47 93 23 25 89</a></p>')
    for i, (tittel, blokker) in enumerate(pv["seksjoner"], 1):
        kropp = ""
        for typ, inn in blokker:
            if typ == "p":
                kropp += f"<p>{e(inn)}</p>"
            elif typ == "kontakt":
                kropp += kontaktblokk
            elif typ == "liste":
                kropp += "<ul class=\"punktliste\">" + "".join(f"<li>{e(x)}</li>" for x in inn) + "</ul>"
        h += f"""
<div class="tekst">
  <div class="venstre"><span class="mono dim">{i:02d}</span><h3 style="margin-top:10px">{e(tittel)}</h3></div>
  <div class="hoyre">{kropp}</div>
</div>"""
    h += f'<div class="tekst"><div class="venstre"></div><div class="hoyre"><p class="oppdatert mono">{e(pv["oppdatert"])}</p></div></div>'
    h += bunn(d)
    skriv("personvern/index.html", h)
    reg("/personvern/", "0.3")

# ---------------------------------------------------------------- ARTIKLER
def artikkelblokker(a):
    """Setter artikkelens innhold. Tekst kan inneholde <strong> og <em>."""
    h = ""
    for typ, inn in a["blokker"]:
        if typ == "p":
            h += f"<p>{inn}</p>"
        elif typ == "h3":
            h += f"<h3>{e(inn)}</h3>"
        elif typ == "liste":
            h += '<ul class="punktliste">' + "".join(f"<li>{x}</li>" for x in inn) + "</ul>"
        elif typ == "nummerert":
            h += '<ol class="nummerliste">' + "".join(f"<li>{x}</li>" for x in inn) + "</ol>"
    return h

def bygg_artikkel(a, naboer):
    d = 2
    ledd = [("Hjem",""),("Perspektiver","perspektiver/"),(a["tittel"], f"perspektiver/{a['slug']}/")]
    kanonisk_url = a.get("kanonisk") or f"{DOMENE}/perspektiver/{a['slug']}/"
    art = {"@context":"https://schema.org","@type":"Article",
           "headline": a["tittel"], "description": a["ingress"],
           "datePublished": a["iso"],
           "author":{"@type":"Person","name":"Ole Winther",
                     "jobTitle":"PR-rådgiver og daglig leder",
                     "url":f"{DOMENE}/om-salo/"},
           "publisher":{"@type":"Organization","name":"SALO Kommunikasjon","url":DOMENE+"/",
                        "logo":{"@type":"ImageObject","url":DOMENE+"/assets/img/salo-logo.png"}},
           "inLanguage":"nb-NO",
           "articleSection": a["kategori"],
           "mainEntityOfPage": kanonisk_url,
           "url": f"{DOMENE}/perspektiver/{a['slug']}/"}
    if a.get("endret"): art["dateModified"] = a["endret"]
    _ld_bilder = a.get("bilder") or ([a["bilde"]] if a.get("bilde") else [])
    if _ld_bilder:
        art["image"] = [f"{DOMENE}/assets/img/{b[0]}" for b in _ld_bilder]
    ld = [art, brodsmule_ld(ledd)]
    tittel = f"{a['tittel']} | Perspektiver | SALO"
    h = hodesnutt(tittel, a["ingress"][:155], d, f"/perspektiver/{a['slug']}/", ld,
                  aktiv="perspektiver/", delebilde=a.get("delebilde","del-generell.jpg"))
    if a.get("kanonisk"):
        h = h.replace(f'<link rel="canonical" href="{DOMENE}/perspektiver/{a["slug"]}/">',
                      f'<link rel="canonical" href="{a["kanonisk"]}">')
    h += f"""
<article class="sidehode">
  {sti(d, [("Perspektiver","perspektiver/"),(a['kategori'], '')])}
  <h1 class="sidetittel">{e(a['tittel'])}</h1>
  <p class="lead">{e(a['ingress'])}</p>
</article>
<div class="artikkelmeta mono">
  <span>Ole Winther</span>
  <span class="dim"><time datetime="{a['iso']}">{e(a['dato'])}</time></span>
  <span class="dim">{e(a['kategori'])}</span>
</div>
"""
    _bilder = a.get("bilder") or ([a["bilde"]] if a.get("bilde") else [])
    if _bilder:
        h += bildebaand(_bilder, "../../assets/img/")
    kropp = artikkelblokker(a)
    if kropp:
        h += f'<section class="artikkel">{kropp}</section>'
    if a.get("forstpublisert"):
        h += (f'<section class="artikkel"><p class="opphav mono">{e(a["forstpublisert"])} '
              f'<a href="{a["kanonisk"]}" rel="noopener">Les hos Kampanje ↗</a></p></section>')
    h += '<div class="hode"><div class="tittel">Flere perspektiver</div><div class="mono dim">Fra arkivet</div></div><section class="videre">'
    for n in naboer:
        h += (f'<a href="../{n["slug"]}/"><span class="mono dim">{e(n["kategori"])}</span>'
              f'<div class="navn">{e(n["tittel"])}</div>'
              f'<p class="mono dim" style="margin-top:8px">{e(n["dato"])}</p></a>')
    h += "</section>"
    h += bunn(d)
    skriv(f"perspektiver/{a['slug']}/index.html", h)
    reg(f"/perspektiver/{a['slug']}/", "0.6", a["iso"])

# ---------------------------------------------------------------- ENGELSK SIDE

def bygg_engelsk():
    d = 1
    en = ENGELSK
    org_en = dict(ORG_LD)
    org_en["description"] = ("SALO is a senior communications practice in Norway, "
                             "advising international brands on reaching Norwegian audiences.")
    org_en["knowsLanguage"] = ["nb-NO", "en"]
    org_en["areaServed"] = [{"@type":"Country","name":"Norway"},
                            {"@type":"City","name":"Oslo"},
                            {"@type":"City","name":"Trondheim"}]
    ld = [org_en, brodsmule_ld([("Home",""),("PR and communications in Norway", EN_STI)])]
    h = hodesnutt(en["title"], en["desc"], d, "/" + EN_STI, ld,
                  delebilde="del-generell.jpg", sprak="en", hreflang=HREFLANG)
    h += f"""
<section class="sidehode">
  <h1 class="sidetittel">{e(en['hero'])}</h1>
  <p class="lead">{e(en['lead'])}</p>
</section>
"""
    for i, (tittel, blokker) in enumerate(en["seksjoner"], 1):
        kropp = ""
        for typ, inn in blokker:
            if typ == "p":
                kropp += f"<p>{e(inn)}</p>"
            elif typ == "liste":
                kropp += '<ul class="punktliste">' + "".join(f"<li>{e(x)}</li>" for x in inn) + "</ul>"
            elif typ == "kunder":
                kropp += ('<p class="kundeliste">'
                          + " <span class=\"dim\">·</span> ".join(e(x) for x in inn) + "</p>")
        h += f"""
<div class="tekst">
  <div class="venstre"><span class="mono dim">{i:02d}</span><h3 style="margin-top:10px">{e(tittel)}</h3></div>
  <div class="hoyre">{kropp}</div>
</div>"""
    h += f"""
<section class="kontakt">
  <div class="meta mono">
    <span class="dim">Contact</span>
    <span class="dim">Based in Trondheim</span>
    <span class="dim">Regularly in Oslo</span>
  </div>
  <h2>{e(en['kontakt_tittel'])}</h2>
  <p class="undertekst">{e(en['kontakt_tekst'])}</p>
  <a class="epost" href="mailto:post@salokommunikasjon.no">post@salokommunikasjon.no</a>
  <div class="rader mono">
    <div><span>Ole Winther</span><a href="tel:+4793232589">+47 93 23 25 89</a></div>
    <div><span>Linn Onarheim Winther</span><a href="tel:+4793815214">+47 93 81 52 14</a></div>
    <div><span>Social</span><a href="https://www.linkedin.com/company/salokommunikasjon" rel="noopener">LinkedIn ↗</a></div>
  </div>
  <footer class="mono">
    <span>SALO Kommunikasjon · Established 2006 · Trondheim / Oslo</span>
    <nav><a href="../" hreflang="nb">Norwegian</a><a href="../personvern/">Privacy</a></nav>
    <span>© 2026</span>
  </footer>
</section>
</main>
<script src="../assets/salo.js?v={V_JS}"></script>
</body>
</html>
"""
    skriv(EN_STI + "index.html", h)
    reg("/" + EN_STI, "0.7")

# ---------------------------------------------------------------- 404
def bygg_404():
    d = 0
    k = IKKEFUNNET
    h = hodesnutt(k["title"], k["desc"], d, "/404", [])
    h = h.replace('<link rel="canonical"', '<meta name="robots" content="noindex">\n<link rel="canonical"')
    h += f"""
<section class="sidehode">
  <div class="sti mono"><span class="dim">Feil 404</span></div>
  <h1 class="sidetittel">{e(k['hero'])}</h1>
  <p class="lead">{e(k['lead'])}</p>
</section>
<div class="hode"><div class="tittel">Prøv heller</div><div class="mono dim">04 veier videre</div></div>
<section class="videre">"""
    for navn, url, undertekst in k["veier"]:
        h += f'<a href="{url or "./"}"><span class="mono dim">{e(undertekst)}</span><div class="navn">{e(navn)}</div></a>'
    h += "</section>"
    h += bunn(d)
    # Registrer feilsiden som egen hendelse i Plausible (målet «404»),
    # med adressen som ble forsøkt.
    h = h.replace("</body>", "<script>plausible('404',{props:{path:document.location.pathname}})</script>\n</body>", 1)
    # 404 kan vises på en hvilken som helst adresse, så alle stier må være
    # absolutte. Relative stier ville pekt inn i den ukjente mappen.
    h = re.sub(r'(href|src)="(?!https?:|mailto:|tel:|#|/|data:)([^"]*)"',
               lambda m: f'{m.group(1)}="/{m.group(2)}"', h)
    h = h.replace('href="/./"', 'href="/"').replace('href=""', 'href="/"')
    skriv("404.html", h)

# ---------------------------------------------------------------- KJØR
if __name__ == "__main__":
    import tempfile
    # Hvis bildene/fontene ligger i utdatamappen, tas de vare på først
    midl = tempfile.mkdtemp()
    for navn, kilde in (("img", BILDEKILDE), ("fonter", FONTKILDE)):
        if kilde and os.path.abspath(kilde).startswith(os.path.abspath(UT)):
            shutil.copytree(kilde, os.path.join(midl, navn))
            if navn == "img": BILDEKILDE = os.path.join(midl, navn)
            else: FONTKILDE = os.path.join(midl, navn)

    if os.path.exists(UT):
        shutil.rmtree(UT)
    os.makedirs(UT)
    os.makedirs(UT + "/assets/img")
    os.makedirs(UT + "/assets/fonter")

    skriv("assets/salo.css", CSS)
    skriv("assets/salo.js", JS)
    shutil.copy(os.path.join(BILDEKILDE, "favicon.ico"), os.path.join(UT, "favicon.ico"))
    skriv("site.webmanifest", json.dumps({
        "name": "SALO Kommunikasjon", "short_name": "SALO",
        "icons": [
            {"src": "/assets/img/icon-192.png", "sizes": "192x192", "type": "image/png"},
            {"src": "/assets/img/icon-512.png", "sizes": "512x512", "type": "image/png"}],
        "theme_color": "#0d0d0d", "background_color": "#ffffff", "display": "standalone"
    }, ensure_ascii=False, indent=1))

    if not BILDEKILDE or not FONTKILDE:
        raise SystemExit("Fant ikke bilder eller fonter. Legg dem i bygg/bilder og bygg/fonter.")
    for f in os.listdir(BILDEKILDE):
        if f.endswith((".jpg", ".png")):
            shutil.copy(os.path.join(BILDEKILDE, f), os.path.join(UT, "assets/img", f))
    for f in os.listdir(FONTKILDE):
        if f.endswith(".woff2"):
            shutil.copy(os.path.join(FONTKILDE, f), os.path.join(UT, "assets/fonter", f))

    bygg_forside()
    bygg_tjenester()
    for t in TJENESTER: bygg_tjenesteside(t)
    bygg_arbeid()
    for c in CASER: bygg_caseside(c)
    bygg_om()
    bygg_perspektiver()
    _sortert = sorted(ARTIKLER, key=lambda x: x["iso"], reverse=True)
    for i, _a in enumerate(_sortert):
        _naboer = [_sortert[(i+k) % len(_sortert)] for k in (1,2,3)]
        bygg_artikkel(_a, _naboer)
    bygg_kontakt()
    bygg_personvern()
    bygg_engelsk()
    bygg_404()

    sm = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for url, prio, dato in SIDER:
        sm.append(f"  <url><loc>{DOMENE}{url}</loc><lastmod>{dato}</lastmod><priority>{prio}</priority></url>")
    sm.append("</urlset>")
    skriv("sitemap.xml", "\n".join(sm) + "\n")
    from redirects import bygg_regler
    skriv("vercel.json", json.dumps({
        "trailingSlash": True,
        "redirects": bygg_regler(),
        "headers": [{
            "source": "/(.*)",
            "headers": [
                {"key": "X-Content-Type-Options", "value": "nosniff"},
                {"key": "X-Frame-Options", "value": "SAMEORIGIN"},
                {"key": "Referrer-Policy", "value": "strict-origin-when-cross-origin"},
                {"key": "Permissions-Policy", "value": "camera=(), microphone=(), geolocation=()"},
                {"key": "Strict-Transport-Security", "value": "max-age=63072000; includeSubDomains"}]
        }, {
            "source": "/assets/salo.(css|js)",
            "headers": [{"key": "Cache-Control", "value": "public, max-age=31536000, immutable"}]
        }, {
            "source": "/assets/fonter/(.*)",
            "headers": [{"key": "Cache-Control", "value": "public, max-age=31536000, immutable"}]
        }, {
            "source": "/assets/img/(.*)",
            "headers": [{"key": "Cache-Control", "value": "public, max-age=31536000, immutable"}]
        }]
    }, ensure_ascii=False, indent=2) + "\n")

    skriv("robots.txt", f"""User-agent: *
Allow: /

User-agent: OAI-SearchBot
Allow: /

User-agent: Bingbot
Allow: /

Sitemap: {DOMENE}/sitemap.xml
""")
    print(f"Bygget {len(SIDER)} sider")

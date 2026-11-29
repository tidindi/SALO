# -*- coding: utf-8 -*-
"""Kart fra gamle URL-er (Wix og eldre nettsted) til nye adresser.
Genererer vercel.json. Endres her, ikke i den genererte filen."""

# (gammel sti, ny sti, kommentar)
KART = [
    # ---- Hovedsider, Wix
    ("/omsalokommunikasjon",              "/om-salo/",   "Om oss"),
    ("/kontaktsalokommunikasjon",         "/kontakt/",   "Kontakt"),
    ("/arkivet",                          "/arbeid/",    "Arkivet"),
    ("/blog",                             "/perspektiver/", "Blogg"),
    ("/blog/hashtags/tipsfrasalo",        "/perspektiver/", "Emneknagg"),
    ("/blog/hashtags/hybridathletes",     "/perspektiver/", "Emneknagg"),
    ("/personvernerklæring",              "/personvern/",   "Personvern"),
    ("/personvernerkl%C3%A6ring",         "/personvern/",   "Personvern, kodet"),
    ("/book-online",                      "/kontakt/",   "Bookingside"),

    # ---- Tjenestesider og duplikater
    ("/kopi-av-tjenester",                "/tjenester/design-og-visuell-kommunikasjon/", "Designtjenester"),
    ("/kopi-av-tjenester-1",              "/tjenester/", "Duplikat"),
    ("/kopi-av-designtjenester",          "/tjenester/pr-og-mediearbeid/", "PR og mediehåndtering"),
    ("/kopi-av-designtjenester-1",        "/tjenester/design-og-visuell-kommunikasjon/", "Duplikat"),
    ("/kopi-av-designtjenester-til-fastpris", "/tjenester/design-og-visuell-kommunikasjon/", "Fastpris"),
    ("/kopi-av-design",                   "/tjenester/design-og-visuell-kommunikasjon/", "Design"),
    ("/kopi-av-innholdsproduksjon",       "/tjenester/innholdsproduksjon/", "Innholdsproduksjon"),
    ("/designavannonse",                  "/tjenester/design-og-visuell-kommunikasjon/", "Annonsedesign"),
    ("/logodesign",                       "/tjenester/design-og-visuell-kommunikasjon/", "Logodesign"),
    ("/viagraannonse",                    "/tjenester/design-og-visuell-kommunikasjon/", "Annonseeksempel"),
    ("/branddevelopment",                 "/tjenester/design-og-visuell-kommunikasjon/", "Merkevareutvikling"),
    ("/merkevarelansering",               "/arbeid/hvrmnnsn-merkevareutvikling/", "Merkevarelansering"),

    # ---- Caser
    ("/prforfifa-trofeet",                "/arbeid/coca-cola-fifa-world-cup-trophy-tour/", "FIFA"),
    ("/merkevareprkarllagerfeld",         "/arbeid/coca-cola-norsk-relevans/", "Lagerfeld"),
    ("/gorkene",                          "/arbeid/coca-cola-norsk-relevans/", "Gorkene"),
    ("/coca-cola-2013",                   "/arbeid/coca-cola-norsk-relevans/", "Coca-Cola"),
    ("/avtalealpinlandslaget",            "/arbeid/coca-cola-norsk-relevans/", "Alpinlandslaget"),
    ("/åretssportsbar2024",               "/arbeid/allente-lokal-pr-ressurs/", "Årets sportsbar"),
    ("/%C3%A5retssportsbar2024",          "/arbeid/allente-lokal-pr-ressurs/", "Årets sportsbar, kodet"),
    ("/handle",                           "/arbeid/norgesgruppen-handle/", "HANDLE"),
    ("/produksjonavinternmagasin",        "/arbeid/mcdonalds-redaksjonell-totalproduksjon/", "McNytt"),
    ("/kopi-av-mcdonalds-2019",           "/arbeid/mcdonalds-redaksjonell-totalproduksjon/", "McDonald's"),
    ("/bærekraftrapportmcd",              "/arbeid/mcdonalds-redaksjonell-totalproduksjon/", "Bærekraftsrapport"),
    ("/b%C3%A6rekraftrapportmcd",         "/arbeid/mcdonalds-redaksjonell-totalproduksjon/", "Bærekraftsrapport, kodet"),
    ("/bærekraftrapporttotalproduksjon",  "/arbeid/mcdonalds-redaksjonell-totalproduksjon/", "Bærekraftsrapport"),
    ("/b%C3%A6rekraftrapporttotalproduksjon", "/arbeid/mcdonalds-redaksjonell-totalproduksjon/", "Bærekraftsrapport, kodet"),
    ("/tigerstadentotalproduksjon",       "/arbeid/tigerstaden-magasin/", "TIGERSTADEN"),

    # ---- Stillinger og profiler
    ("/jobs",                             "/kontakt/",   "Stillinger"),

    # ---- Eldre nettsted, før Wix
    ("/index.htm",                        "/",           "Gammel forside"),
    ("/index_start.htm",                  "/",           "Gammel forside"),
    ("/imagescroll.htm",                  "/",           "Gammel ressurs"),
    ("/vare-tjenester",                   "/tjenester/", "Gamle tjenester"),
    ("/merkevarer",                       "/tjenester/", "Merkevarer"),
    ("/pages/velkommen_innhold.htm",      "/",           "Velkommen"),
    ("/pages/om_oss_innhold.htm",         "/om-salo/",   "Om oss"),
    ("/pages/kontakt_innhold.htm",        "/kontakt/",   "Kontakt"),
    ("/pages/produkter_innhold.htm",      "/tjenester/", "Produkter"),
    ("/pages/metodikk_innhold.htm",       "/tjenester/", "Metodikk"),
    ("/pages/jobber_prosjekter_innhold.htm", "/arbeid/", "Jobber og prosjekter"),
    ("/pages/venner_innhold.htm",         "/om-salo/",   "Venner"),
]


# Gamle Wix-blogginnlegg → nye artikkelsider. Hver får sin egen destinasjon.
POST_KART = [
 ("king-of-entertainment-strømme-og-tv-leverandøren-allente-velger-salo", "king-of-entertainment-allente-velger-salo"),
 ("king-of-entertainment-str%C3%B8mme-og-tv-leverand%C3%B8ren-allente-velger-salo", "king-of-entertainment-allente-velger-salo"),
 ("vi-knytter-til-oss-isak-ramsvik-som-innholdsprodusent", "isak-ramsvik-innholdsprodusent"),
 ("ikke-spar-det-til-arendalsuka", "ikke-spar-det-til-arendalsuka"),
 ("influerer-influenseren", "influerer-influenseren"),
 ("verktøyene-endrer-seg-menneskene-er-de-samme", "verktoyene-endrer-seg-menneskene-er-de-samme"),
 ("verkt%C3%B8yene-endrer-seg-menneskene-er-de-samme", "verktoyene-endrer-seg-menneskene-er-de-samme"),
 ("bildets-makt", "bildets-makt"),
 ("det-rører-seg-rundt-pollen", "det-rorer-seg-rundt-pollen"),
 ("det-r%C3%B8rer-seg-rundt-pollen", "det-rorer-seg-rundt-pollen"),
 ("flere-kvinner-enn-menn-ai-mikrobrikker-og-slankemedisiner", "flere-kvinner-enn-menn-ai-mikrobrikker-slankemedisiner"),
 ("finn-ditt-budskap-og-dine-tiltak", "finn-ditt-budskap-og-dine-tiltak"),
 ("weng-bør-slippe-å-være-very-demure", "weng-bor-slippe-a-vaere-very-demure"),
 ("weng-b%C3%B8r-slippe-%C3%A5-v%C3%A6re-very-demure", "weng-bor-slippe-a-vaere-very-demure"),
 ("går-norske-medier-i-ai-fella", "gar-norske-medier-i-ai-fella"),
 ("g%C3%A5r-norske-medier-i-ai-fella", "gar-norske-medier-i-ai-fella"),
 ("kommunikasjonsdirektøren-i-konsernledelsen", "kommunikasjonsdirektoren-i-konsernledelsen"),
 ("kommunikasjonsdirekt%C3%B8ren-i-konsernledelsen", "kommunikasjonsdirektoren-i-konsernledelsen"),
 ("er-svulstige-støtteerklæringer-løsningen", "redaksjonelle-medier-svulstige-stotteerklaeringer"),
 ("er-svulstige-st%C3%B8tteerkl%C3%A6ringer-l%C3%B8sningen", "redaksjonelle-medier-svulstige-stotteerklaeringer"),
 ("ikke-glem-rekkefølgen", "ikke-glem-rekkefolgen"),
 ("ikke-glem-rekkef%C3%B8lgen", "ikke-glem-rekkefolgen"),
 ("3e129a41", "gi-deg-selv-og-historiefortellingen-din-en-dytt"),
 ("kanskje-var-det-sånn-hun-så-ut", "streisand-effekten"),
 ("kanskje-var-det-s%C3%A5nn-hun-s%C3%A5-ut", "streisand-effekten"),
 ("fra-tv2-voldstiltalte-gjert-ingebrigtsen-59-mener-at-pressen-ikke-tar-menneskelige-hensyn-i-sitt", "tar-pressen-menneskelige-hensyn"),
 ("med-god-grunn", "med-god-grunn"),
 ("det-summer-godt-rundt-pollen-i-året-også", "det-summer-godt-rundt-pollen"),
 ("det-summer-godt-rundt-pollen-i-%C3%A5r-ogs%C3%A5", "det-summer-godt-rundt-pollen"),
 ("hvorfor-er-det-så-morsomt-å-jobbe-med-kommunikasjon", "hvorfor-er-det-sa-morsomt-a-jobbe-med-kommunikasjon"),
 ("hvorfor-er-det-s%C3%A5-morsomt-%C3%A5-jobbe-med-kommunikasjon", "hvorfor-er-det-sa-morsomt-a-jobbe-med-kommunikasjon"),
]

# Mønsterregler. Rekkefølgen betyr noe: de kommer etter de eksakte over.
MONSTRE = [
    ("/post/:sti(.*)",    "/perspektiver/", "Alle øvrige blogginnlegg"),
    ("/jobs/:sti(.*)",    "/kontakt/",      "Alle stillingsutlysninger"),
    ("/profile/:sti(.*)", "/",              "Wix-medlemsprofiler"),
    ("/sv/:sti(.*)",      "/",              "Svensk versjon"),
    ("/zh/:sti(.*)",      "/",              "Kinesisk versjon"),
    ("/de/:sti(.*)",      "/",              "Tysk versjon"),
    ("/fr/:sti(.*)",      "/",              "Fransk versjon"),
    ("/es/:sti(.*)",      "/",              "Spansk versjon"),
    ("/da/:sti(.*)",      "/",              "Dansk versjon"),
    ("/sv",             "/",              "Svensk forside"),
]

def _legg(regler, kilde, mal):
    """Legger inn regelen både med og uten avsluttende skråstrek.
    Nødvendig fordi trailingSlash normaliserer adressen før reglene evalueres.
    Mønsterregler (* eller regex) får bare én variant – en påhengt skråstrek
    ville gitt et ugyldig uttrykk."""
    monster = kilde.endswith("*") or "(" in kilde or ":" in kilde
    # Fast rekkefølge (liste, ikke mengde), slik at vercel.json blir lik fra bygg til bygg.
    for k in ([kilde] if monster else list(dict.fromkeys([kilde, kilde.rstrip("/") + "/"]))):
        regler.append({"source": k, "destination": mal, "permanent": True})

def bygg_regler():
    """Returnerer liste av Vercel-redirects. Engelske sider speiler de norske."""
    regler = []
    for gammel, ny, _ in KART:
        _legg(regler, gammel, ny)
    for gammel, ny in POST_KART:
        _legg(regler, "/post/" + gammel, "/perspektiver/" + ny + "/")
        _legg(regler, "/en/post/" + gammel, "/perspektiver/" + ny + "/")
    # Artikler åpnet uten /perspektiver/ (avkortede lenker, f.eks. fra
    # AI-svar eller kopierte adresser) sendes til riktig artikkel.
    # Genereres fra artikkellisten, så nye artikler dekkes automatisk.
    from artikler import ARTIKLER
    for _a in ARTIKLER:
        _legg(regler, "/" + _a["slug"], "/perspektiver/" + _a["slug"] + "/")
    # engelsk versjon: /en/<sti> peker samme sted som den norske
    for gammel, ny, _ in KART:
        if gammel.startswith("/pages/") or gammel.endswith(".htm"):
            continue
        _legg(regler, "/en" + gammel, ny)
    # /en og ukjente /en/-adresser går til den engelske presentasjonssiden
    for gammel, ny, _ in MONSTRE:
        regler.append({"source": gammel, "destination": ny, "permanent": True})
        if not gammel.startswith("/sv"):
            _legg(regler, "/en" + gammel, ny)
    # Gamle bloggadresser uten egen målside.
    # De tre første er verifisert indeksert i Search Console og legges inn
    # eksplisitt, både i rå og prosentkodet form. Mønsteret under bruker
    # regex-formen :sti(.*) – :slug* viste seg å ikke treffe hos Vercel.
    import urllib.parse as _up
    for _s in ("denne-saken-blir-perfekt-for-arendalsuka",
               "elefanten-i-rommet",
               "hvordan-forstår-du-dette-skiltet"):
        for _v in dict.fromkeys([_s, _up.quote(_s, safe="-")]):
            _legg(regler, "/post/" + _v, "/perspektiver/")
            _legg(regler, "/en/post/" + _v, "/perspektiver/")
    _legg(regler, "/post", "/perspektiver/")
    for _sprak in ("sv","zh","de","fr","es","da"):
        _legg(regler, "/" + _sprak, "/")
    _legg(regler, "/en/:sti(.*)", "/pr-agency-norway/")
    _legg(regler, "/en", "/pr-agency-norway/")
    return regler

if __name__ == "__main__":
    import json, os
    regler = bygg_regler()
    ut = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "nettsted", "vercel.json")
    with open(ut, "w", encoding="utf-8") as f:
        json.dump({"redirects": regler}, f, ensure_ascii=False, indent=2)
        f.write("\n")
    print(f"Skrev {len(regler)} omdirigeringer til vercel.json")

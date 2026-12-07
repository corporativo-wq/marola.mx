"""Genera index.html (es), en/index.html y ja/index.html desde src/index.html.
Uso: python3 tools/build.py   (desde la raíz del repo)"""
import re, json, datetime, html
S=open('src/index.html',encoding='utf-8').read()
DOM='https://marolasushi.mx'
SEO={
 'es':dict(path='/',title='Sushi y raw bar en Playa del Carmen | Marola Sushi',
   desc='Marola Sushi: crudos, crispy rice flameado, hand rolls y cocteles con yuzu en Calle 38, Playa del Carmen. Jueves a lunes de 17:00 a 24:00.'),
 'en':dict(path='/en/',title='Sushi & raw bar in Playa del Carmen | Marola Sushi',
   desc='Marola Sushi: raw bar, torched crispy rice, hand rolls and yuzu cocktails on Calle 38, Playa del Carmen. Thursday to Monday, 5 pm to midnight.'),
 'ja':dict(path='/ja/',title='プラヤ・デル・カルメンの寿司とローバー | Marola Sushi',
   desc='マロラ：カジェ38の寿司とローバー。炙りクリスピーライス、手巻き、柚子のカクテル。木曜〜月曜 17:00〜24:00。')}
def menu_ld(src):
    m=re.search(r'const MENU=(\[.*?\n\]);',src,re.S)
    return None
def build(lang):
    s=S
    p=SEO[lang]; pre='' if lang=='es' else '../'
    # rutas relativas a img/ desde subcarpeta
    if pre: s=re.sub(r'(?<=[\'"\s(,])img/',pre+'img/',s)
    s=s.replace('<html lang="es">',f'<html lang="{lang}">',1)
    s=s.replace('<div class="proto">PROTOTIPO · NO PUBLICADO</div>','')
    s=s.replace('<meta name="robots" content="noindex">\n','')
    s=s.replace(f'<link rel="icon" href="{pre}img/ola_green.png">',f'<link rel="icon" href="{pre}favicon.png">')
    alt=''.join(f'<link rel="alternate" hreflang="{l}" href="{DOM}{SEO[l]["path"]}">\n' for l in SEO)+f'<link rel="alternate" hreflang="x-default" href="{DOM}/">\n'
    ld={"@context":"https://schema.org","@type":"Restaurant","name":"Marola Sushi","slogan":"Sushi & Raw Bar","url":DOM+"/",
        "image":DOM+"/og.jpg","servesCuisine":["Sushi","Japanese","Seafood"],"priceRange":"$$",
        "address":{"@type":"PostalAddress","streetAddress":"Calle 38 entre 5ta Avenida y Calle Flamingos, Zazil-Ha","addressLocality":"Playa del Carmen","addressRegion":"Q.R.","postalCode":"77720","addressCountry":"MX"},
        "openingHoursSpecification":[{"@type":"OpeningHoursSpecification","dayOfWeek":["Thursday","Friday","Saturday","Sunday","Monday"],"opens":"17:00","closes":"23:59"}],
        "hasMenu":DOM+"/?mesa","acceptsReservations":"True","sameAs":["https://www.instagram.com/marola.raw/"]}
    head=(f'<title>{html.escape(p["title"])}</title>\n<meta name="description" content="{html.escape(p["desc"])}">\n'
      f'<link rel="canonical" href="{DOM}{p["path"]}">\n{alt}'
      f'<meta property="og:type" content="restaurant"><meta property="og:site_name" content="Marola Sushi"><meta property="og:title" content="{html.escape(p["title"])}">'
      f'<meta property="og:description" content="{html.escape(p["desc"])}"><meta property="og:url" content="{DOM}{p["path"]}">'
      f'<meta property="og:image" content="{DOM}/og.jpg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">'
      f'<meta name="twitter:card" content="summary_large_image">\n'
      f'<script type="application/ld+json">{json.dumps(ld,ensure_ascii=False)}</script>\n')
    s=re.sub(r'<title>.*?</title>\n',head,s,count=1)
    # idioma fijo por URL
    s=re.sub(r"const LANG=\(\(\)=>\{.*?\}\)\(\);",f"const LANG='{lang}';",s,count=1,flags=re.S)
    s=re.sub(r"b\.onclick=\(\)=>\{if\(l===LANG\)return;.*?location\.href=u\.toString\(\)\}",
      "b.onclick=()=>{if(l===LANG)return;const t={es:'"+(pre or './')+"',en:'"+pre+"en/',ja:'"+pre+"ja/'}[l];location.href=t+location.search+location.hash}",s,count=1,flags=re.S)
    assert "const LANG='" in s and "const t={es:" in s, 'patrón de idioma no encontrado'
    return s
import os
for l in SEO:
    out='index.html' if l=='es' else f'{l}/index.html'
    os.makedirs(os.path.dirname(out) or '.',exist_ok=True)
    open(out,'w',encoding='utf-8').write(build(l))
today=datetime.date.today().isoformat()
sm=''.join(f'<url><loc>{DOM}{SEO[l]["path"]}</loc><lastmod>{today}</lastmod>'+''.join(f'<xhtml:link rel="alternate" hreflang="{k}" href="{DOM}{SEO[k]["path"]}"/>' for k in SEO)+'</url>\n' for l in SEO)
open('sitemap.xml','w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n'+sm+'</urlset>\n')
print('ok')

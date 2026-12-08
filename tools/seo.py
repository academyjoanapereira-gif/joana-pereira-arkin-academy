"""Gera as etiquetas de SEO de cada página, o sitemap.xml e o robots.txt.
Para mudar de endereço (ex.: quando joanapereira.pt estiver ativo), altere BASE e corra:
    python3 tools/seo.py
"""
import json, re, datetime

BASE = "https://academyjoanapereira-gif.github.io/joana-pereira-arkin-academy/"
NAME = "Joana Pereira ArtSkin Clinic"
ACADEMY = "Joana Pereira Academy"
PHONE = "+351968202794"
ADDRESS = {"@type": "PostalAddress", "streetAddress": "Rua do Carvalho, n.º 11 B", "postalCode": "8500-631",
           "addressLocality": "Portimão", "addressRegion": "Faro", "addressCountry": "PT"}
IG = "https://www.instagram.com/joanaartskin/"

def url(page): return BASE + ("" if page == "index.html" else page)

BUSINESS = {"@type": "BeautySalon", "@id": BASE + "#negocio", "name": NAME, "url": BASE,
            "image": BASE + "assets/img/joana-pereira-1200.jpg", "logo": BASE + "assets/logos/joana-pereira-artskin-clinic.png",
            "telephone": PHONE, "address": ADDRESS, "areaServed": ["Portimão", "Algarve", "Portugal"],
            "founder": {"@type": "Person", "name": "Joana Pereira"}, "sameAs": [IG],
            "description": "Micropigmentação de sobrancelhas e lábios, remoção de micropigmentação e tatuagem, e formação profissional em Portimão, Algarve."}

def course(page, name, desc, offers):
    return {"@type": "Course", "name": name, "description": desc, "url": url(page), "inLanguage": "pt-PT",
            "provider": {"@type": "EducationalOrganization", "name": ACADEMY, "url": BASE},
            "offers": [{"@type": "Offer", "name": n, "price": p, "priceCurrency": "EUR", "category": "Paid",
                        "availability": "https://schema.org/InStock", "url": url(page)} for n, p in offers],
            "hasCourseInstance": {"@type": "CourseInstance", "courseMode": "onsite",
                                  "location": {"@type": "Place", "name": NAME, "address": ADDRESS}}}

PAGES = {
 "index.html": dict(
   title="Micropigmentação em Portimão, Algarve | Joana Pereira ArtSkin",
   desc="Micropigmentação de sobrancelhas e lábios, remoção de micropigmentação e tatuagem, e formações profissionais em Portimão, Algarve. Mais de 22 anos e 8.500 procedimentos.",
   image="assets/img/joana-pereira-1200.jpg", ld=[BUSINESS]),
 "clientes.html": dict(
   title="Micropigmentação de Sobrancelhas e Lábios em Portimão | Joana Pereira",
   desc="Natural Brows, ArteBrows fio a fio, Beauty Lips e remoção de micropigmentação em Portimão, Algarve. Avaliação online gratuita por foto. Pagamento em 3x com Klarna.",
   image="assets/img/trabalhos/natural-brows-antes-depois.jpg",
   ld=[{"@type": "ItemList", "name": "Tratamentos", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "item": {"@type": "Service", "name": n, "serviceType": "Micropigmentação",
         "provider": {"@id": BASE + "#negocio"}, "areaServed": "Algarve",
         "offers": {"@type": "Offer", "price": p, "priceCurrency": "EUR"}}}
        for i, (n, p) in enumerate([("Natural Brows – micropigmentação de sobrancelhas", "290"),
                                    ("ArteBrows – sobrancelhas fio a fio", "350"),
                                    ("Beauty Lips – micropigmentação de lábios", "290"),
                                    ("Remoção de micropigmentação e tatuagem (por sessão)", "80"),
                                    ("Pack da Bonita – sobrancelhas + lábios", "555")])]}]),
 "academia.html": dict(
   title="Formação em Micropigmentação no Algarve | Joana Pereira Academy",
   desc="Cursos de micropigmentação em Portimão, Algarve: Natural Brows, Beauty Lips e Método Pigment (remoção a laser). Do zero ao profissional, com certificado SIGO.",
   image="assets/img/formacao/joana-retrato.jpg", ld=[]),
 "formacao-natural-brows.html": dict(
   title="Curso de Micropigmentação de Sobrancelhas – Natural Brows | Portimão",
   desc="Curso de micropigmentação de sobrancelhas em Portimão: 3 dias, kit com dermógrafo, prática em modelo real, certificado da Academia e SIGO. Pagamento em 3x com Klarna.",
   image="assets/img/formacao/resultado-natural-brows.jpg",
   ld=[course("formacao-natural-brows.html", "Formação Natural Brows – Micropigmentação de Sobrancelhas",
              "Curso de micropigmentação de sobrancelhas, do zero ao primeiro procedimento em modelo real, em 3 dias presenciais.",
              [("Formação em grupo – iniciantes", "1290"), ("Formação individual – iniciantes", "1590"), ("Masterclass profissionais", "600")])]),
 "formacao-beauty-lips.html": dict(
   title="Curso de Micropigmentação de Lábios – Beauty Lips | Portimão",
   desc="Curso de micropigmentação labial em Portimão: 3 dias, kit com dermógrafo, prática em modelo, certificado da Academia e SIGO. Grupo, VIP ou Masterclass. Klarna em 3x.",
   image="assets/img/trabalhos/labios-1.jpg",
   ld=[course("formacao-beauty-lips.html", "Formação Beauty Lips – Micropigmentação Labial",
              "Curso de micropigmentação labial com o método Beauty Lips: teoria, treino em látex e prática em modelo.",
              [("Formação em grupo", "1290"), ("Curso VIP individual", "1590"), ("Masterclass aperfeiçoamento profissional", "850")])]),
 "formacao-metodo-pigment.html": dict(
   title="Curso de Remoção de Micropigmentação a Laser – Método Pigment | Portimão",
   desc="Curso de remoção de micropigmentação e tatuagem com laser ND YAG em Portimão: Peeling de Hollywood e reparo tecidual. Certificado SIGO. Grupo ou VIP, 590€.",
   image="assets/img/formacao/pigment-laser.jpg",
   ld=[course("formacao-metodo-pigment.html", "Formação Método Pigment – Remoção a Laser ND YAG",
              "Curso de remoção de micropigmentação e tatuagem com laser ND YAG, Peeling de Hollywood e reparo tecidual.",
              [("Formação em grupo (2 dias)", "590"), ("Curso VIP individual (1 dia)", "590")])]),
}

def faq_ld(html):
    qa = re.findall(r'<details><summary>(.*?)</summary><p>(.*?)</p></details>', html, re.S)
    clean = lambda s: re.sub(r'<[^>]+>', '', s).strip()
    if not qa: return None
    return {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": clean(q),
            "acceptedAnswer": {"@type": "Answer", "text": clean(a)}} for q, a in qa]}

START, END = "<!-- SEO:INICIO -->", "<!-- SEO:FIM -->"
for page, d in PAGES.items():
    html = open(page, encoding="utf-8").read()
    # remove etiquetas antigas
    html = re.sub(re.escape(START) + r".*?" + re.escape(END) + r"\n?", "", html, flags=re.S)
    html = re.sub(r'\s*<title>.*?</title>', '', html, flags=re.S)
    html = re.sub(r'\s*<meta (name="description"|property="og:[^"]*"|name="twitter:[^"]*") [^>]*>', '', html)
    html = re.sub(r'\s*<link rel="canonical"[^>]*>', '', html)
    html = re.sub(r'\s*<script type="application/ld\+json">.*?</script>', '', html, flags=re.S)
    graph = list(d["ld"])
    faq = faq_ld(html)
    if faq: graph.append(faq)
    graph.append({"@type": "WebPage", "url": url(page), "name": d["title"], "inLanguage": "pt-PT",
                  "isPartOf": {"@type": "WebSite", "name": NAME, "url": BASE}})
    ld = json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False, indent=1)
    img = BASE + d["image"]
    block = f'''  {START}
  <title>{d["title"]}</title>
  <meta name="description" content="{d["desc"]}">
  <link rel="canonical" href="{url(page)}">
  <meta property="og:type" content="website">
  <meta property="og:locale" content="pt_PT">
  <meta property="og:site_name" content="{NAME}">
  <meta property="og:title" content="{d["title"]}">
  <meta property="og:description" content="{d["desc"]}">
  <meta property="og:url" content="{url(page)}">
  <meta property="og:image" content="{img}">
  <meta name="twitter:card" content="summary_large_image">
  <script type="application/ld+json">
{ld}
  </script>
  {END}
'''
    html = html.replace('  <link rel="icon"', block + '  <link rel="icon"', 1)
    assert START in html, page
    open(page, "w", encoding="utf-8").write(html)

today = datetime.date.today().isoformat()
prio = {"index.html": "1.0", "clientes.html": "0.9", "academia.html": "0.9"}
sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
for page in PAGES:
    sm += f'  <url><loc>{url(page)}</loc><lastmod>{today}</lastmod><priority>{prio.get(page, "0.8")}</priority></url>\n'
open("sitemap.xml", "w").write(sm + "</urlset>\n")
open("robots.txt", "w").write(f"User-agent: *\nAllow: /\n\nSitemap: {BASE}sitemap.xml\n")
print("ok")

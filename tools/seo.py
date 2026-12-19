"""Writes SEO and AI-agent metadata into every page's <head>. Re-run after editing titles, descriptions or FAQs:
python3 tools/seo.py  (idempotent: replaces the block between the SEO markers)"""
import re, json, html
BASE='https://asemjon.github.io/store-tamers/'
CONTACT_URL=BASE+'#contact'
ORG_ID=BASE+'#org'
PAGES={
 'index.html':('Shopify Agency in Calgary for Canada & US · Store Tamers',
   'Shopify and Shopify Plus agency in Calgary. We build, fix, maintain and grow Shopify stores for brands across Canada and the US, at prices you approve first.',''),
 'build.html':('Shopify Store Development & Migration · Store Tamers',
   'Custom Shopify and Shopify Plus stores and migrations from WooCommerce, Magento or BigCommerce. Fixed price from $8,000 CAD, live in 3–12 weeks.','build.html'),
 'fix.html':('Shopify Bug Fixes & Technical Support · Store Tamers',
   'Broken checkout, app conflicts or a slow Shopify store? Senior Shopify developers find the cause and fix it, quoted first at $175 CAD per hour-long credit.','fix.html'),
 'care.html':('Shopify Maintenance & Support Plans · Store Tamers',
   'Monthly Shopify maintenance and support plans from $1,500 CAD: theme and app updates, monitoring, bug fixes and a monthly report. Month to month.','care.html'),
 'grow.html':('Shopify CRO & Speed Optimization · Store Tamers',
   'Shopify conversion rate optimization, speed optimization and A/B testing. More revenue from the traffic you already have, measured and reported monthly.','grow.html'),
 'pricing.html':('Shopify Agency Pricing: Builds, Care & Fixes · Store Tamers',
   'Shopify agency pricing in CAD: store builds from $8,000, maintenance plans from $1,500 a month, fixes at $175 per hour-long credit. Approved before work starts.','pricing.html'),
 'work.html':('Shopify & Shopify Plus Portfolio · Store Tamers',
   'Shopify and Shopify Plus stores our team has built and supported, for Delta, Figma, Chick-fil-A, Diageo, G/FORE, Peter Millar and other brands.','work.html'),
 'privacy.html':('Privacy Policy · Store Tamers','How Store Tamers collects, uses and protects personal information, under Alberta’s PIPA and Canada’s PIPEDA.','privacy.html'),
 'terms.html':('Terms of Service · Store Tamers','The terms for Store Tamers’ Shopify services: credits, plans, fixed-price projects, payment, ownership and confidentiality.','terms.html'),
}
AREA=[{"@type":"Country","name":"Canada"},{"@type":"Country","name":"United States"}]
ORG={"@type":["Organization","ProfessionalService"],"@id":ORG_ID,"name":"Store Tamers","url":BASE,
 "logo":BASE+"img/apple-touch-icon.png","image":BASE+"img/og-store-tamers.jpg",
 "description":"Shopify and Shopify Plus agency in Calgary, Alberta. Store design and development, migrations, bug fixes, monthly maintenance and support, and conversion rate optimization for brands in Canada and the US.",
 "address":{"@type":"PostalAddress","addressLocality":"Calgary","addressRegion":"AB","addressCountry":"CA"},
 "areaServed":AREA,"currenciesAccepted":"CAD","priceRange":"$$",
 "knowsAbout":["Shopify","Shopify Plus","Shopify theme development","Shopify migration","Shopify maintenance","Shopify checkout","Klaviyo","Recharge","Conversion rate optimization","Page speed optimization","A/B testing","Headless commerce"],
 "contactPoint":{"@type":"ContactPoint","contactType":"sales","url":CONTACT_URL,"areaServed":["CA","US"],"availableLanguage":"English"}}
def offer(name,price,unit=None,desc=None):
    o={"@type":"Offer","name":name,"priceCurrency":"CAD","price":price}
    if unit: o["priceSpecification"]={"@type":"UnitPriceSpecification","price":price,"priceCurrency":"CAD","unitText":unit}
    if desc: o["description"]=desc
    return o
SERVICES={
 'build.html':("Shopify store design and development","Custom Shopify and Shopify Plus store design, development and migration from WooCommerce, Magento or BigCommerce, at a fixed price agreed after discovery.",
   [offer("Launch: premium theme, customized",8000,desc="Starting price. Live in 3–5 weeks."),offer("Custom: theme designed and built from scratch",25000,desc="Starting price. Live in 8–12 weeks."),offer("Plus & Headless: complex Shopify Plus stores",50000,desc="Starting price. Live in 12–20 weeks.")]),
 'fix.html':("Shopify bug fixes and technical support","Fixes for Shopify checkout, app conflicts, theme bugs, slow pages and store takeovers, quoted in credits before work starts.",
   [offer("Pay as you go",175,"per credit (about one hour of senior work)"),offer("Prepaid block of 20 credits",3150),offer("Prepaid block of 40 credits",5950)]),
 'care.html':("Shopify maintenance and support plans","Monthly Shopify maintenance: theme and app updates, monitoring, bug fixes, small improvements and a monthly report. Month to month.",
   [offer("Care plan",1500,"per month, 10 credits"),offer("Growth plan",3500,"per month, 25 credits"),offer("Partner plan",6500,"per month, 50 credits")]),
 'grow.html':("Shopify conversion rate optimization and speed optimization","Shopify CRO, page speed optimization, A/B testing, integrations and analytics, measured before and after and reported monthly.",
   [offer("Growth or Partner plan",3500,"per month and up"),offer("Project",175,"per credit (about one hour of senior work)")]),
}
def faq_ld(s):
    qs=re.findall(r'<details><summary>(.*?)</summary><p>(.*?)</p></details>',s,re.S)
    if not qs: return None
    clean=lambda t: html.unescape(re.sub(r'<[^>]+>','',t)).strip()
    return {"@type":"FAQPage","mainEntity":[{"@type":"Question","name":clean(q),"acceptedAnswer":{"@type":"Answer","text":clean(a)}} for q,a in qs]}
for fn,(title,desc,path) in PAGES.items():
    s=open(fn).read(); url=BASE+path
    s=re.sub(r'<title>.*?</title>',f'<title>{html.escape(title,quote=False)}</title>',s,count=1)
    graph=[]
    graph.append(ORG if fn=='index.html' else {"@type":"Organization","@id":ORG_ID,"name":"Store Tamers","url":BASE})
    graph.append({"@type":"WebSite","@id":BASE+"#site","url":BASE,"name":"Store Tamers","publisher":{"@id":ORG_ID}} if fn=='index.html' else None)
    graph.append({"@type":"WebPage","@id":url+"#page","url":url,"name":title,"description":desc,"isPartOf":{"@id":BASE+"#site"},"about":{"@id":ORG_ID},"inLanguage":"en"})
    if fn in SERVICES:
        n,d,offers=SERVICES[fn]
        graph.append({"@type":"Service","name":n,"serviceType":n,"description":d,"provider":{"@id":ORG_ID},"areaServed":AREA,"url":url,"offers":offers})
    if fn=='pricing.html':
        cat=[]
        for k in ('build.html','care.html','fix.html'):
            n,d,offers=SERVICES[k]; cat.append({"@type":"OfferCatalog","name":n,"itemListElement":offers})
        graph.append({"@type":"OfferCatalog","name":"Store Tamers pricing (CAD)","itemListElement":cat})
    fq=faq_ld(s)
    if fq: graph.append(fq)
    graph=[g for g in graph if g]
    ld=json.dumps({"@context":"https://schema.org","@graph":graph},ensure_ascii=False,separators=(',',':'))
    block=f'''<!-- SEO:start (generated by tools/seo.py) -->
<meta name="description" content="{html.escape(desc)}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Store Tamers">
<meta property="og:title" content="{html.escape(title)}">
<meta property="og:description" content="{html.escape(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{BASE}img/og-store-tamers.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:locale" content="en_CA">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="favicon.svg" type="image/svg+xml">
<link rel="icon" href="img/favicon-32.png" sizes="32x32" type="image/png">
<link rel="apple-touch-icon" href="img/apple-touch-icon.png">
<script type="application/ld+json">{ld}</script>
<!-- SEO:end -->'''
    if '<!-- SEO:start' in s: s=re.sub(r'<!-- SEO:start[\s\S]*?<!-- SEO:end -->',block,s)
    else: s=s.replace('<meta name="viewport" content="width=device-width, initial-scale=1">','<meta name="viewport" content="width=device-width, initial-scale=1">\n'+block,1)
    assert '<!-- SEO:start' in s, fn
    open(fn,'w').write(s)
print('heads written')

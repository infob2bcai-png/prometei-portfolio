#!/usr/bin/env python3
"""Build a static, bilingual public showcase. No external build dependencies."""
from pathlib import Path
import sys, shutil, html, os, json
from urllib.parse import urlparse
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/"src"))
from content import SITES
OUT=ROOT/"dist"
if OUT.exists(): shutil.rmtree(OUT)
OUT.mkdir()
shutil.copytree(ROOT/"src/assets",OUT/"assets")
BASE=os.getenv("SITE_URL","").rstrip("/")
PREFIX=urlparse(BASE).path.rstrip("/")
REPO=os.getenv("PUBLIC_REPO_URL","").rstrip("/")
CONTACT=os.getenv("PUBLIC_CONTACT_URL","").rstrip("/")
TOKEN=os.getenv("CF_ANALYTICS_TOKEN","")
for key,val in [("SITE_URL",BASE),("PUBLIC_REPO_URL",REPO),("PUBLIC_CONTACT_URL",CONTACT)]:
    if val and (urlparse(val).scheme != "https" or not urlparse(val).netloc):
        raise SystemExit(f"{key} must be an absolute https URL")
(OUT/"assets/js/config.js").write_text("window.PORTFOLIO_CONFIG = Object.freeze("+json.dumps({"prefix":PREFIX,"siteUrl":BASE,"repositoryUrl":REPO,"contactUrl":CONTACT,"analyticsToken":TOKEN},ensure_ascii=False)+");\n",encoding="utf-8")
def e(s): return html.escape(str(s),quote=True)
def txt(d,l): return e(d[l])
def tr(l,en,ru): return en if l=="en" else ru
def link(p,l): return "/"+l+"/"+(p+"/" if p else "")
def write(path,s):
    p=OUT/path
    p.parent.mkdir(parents=True,exist_ok=True)
    if PREFIX and p.suffix == ".html":
        for attr in ("href", "src"):
            s=s.replace(f'{attr}="/', f'{attr}="{PREFIX}/')
    p.write_text(s,encoding="utf-8")
def button(l, name, ru, typ="submit", cls="button", extra=""):
    return f'<button type="{typ}" class="{cls}" {extra}>{e(tr(l,name,ru))}</button>'
def option(value,label): return f'<option value="{e(value)}">{e(label)}</option>'
def select(name,label,options,extra=""):
    return f'<label class="field"><span>{e(label)}</span><select name="{name}" {extra}>{"".join(option(v,t) for v,t in options)}</select></label>'
def head(l,slug,title,desc,theme,root=False):
    route="/" if root else link(slug,l)
    alt=link(slug,"ru" if l=="en" else "en")
    return f'''<!doctype html><html lang="{l}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="description" content="{e(desc)}"><meta name="theme-color" content="#142031"><title>{e(title)} | Prometei</title><link rel="icon" href="/assets/favicon.svg" type="image/svg+xml">
<link rel="alternate" hreflang="{l}" href="{e(BASE+route)}"><link rel="alternate" hreflang="{'ru' if l=='en' else 'en'}" href="{e(BASE+alt)}">{"<link rel='canonical' href='"+e(BASE+route)+"'>" if BASE else ""}
<meta property="og:title" content="{e(title)} | Prometei"><meta property="og:description" content="{e(desc)}"><meta property="og:type" content="website">
<link rel="stylesheet" href="/assets/css/core.css"><link rel="stylesheet" href="/assets/css/{theme}.css"><script defer src="/assets/js/config.js"></script><script defer src="/assets/js/logic.js"></script><script defer src="/assets/js/core.js"></script><script defer src="/assets/js/demos.js"></script></head><body data-lang="{l}" data-page="{e(slug or 'home')}" class="theme-{theme}"><a class="skip" href="#main">{tr(l,"Skip to content","К содержанию")}</a>'''
def header(l,slug,brand=None):
    if slug and slug not in ("privacy",):
        nav=f'<a href="#demo">{tr(l,"Live demo","Демонстрация")}</a><a href="#architecture">{tr(l,"Architecture","Архитектура")}</a>'
    elif not slug: nav=f'<a href="#work">{tr(l,"Selected work","Проекты")}</a>'
    else: nav=f'<a href="{link("",l)}">{tr(l,"Portfolio","Портфолио")}</a>'
    return f'''<header class="site-header"><div class="shell header-inner">
<a class="brand" href="{link("",l)}" aria-label="Prometei portfolio"><b>PROMETEI<span>.</span></b><small>{e(brand or tr(l,"PORTFOLIO","ПОРТФОЛИО"))}</small></a>
<nav aria-label="{tr(l,"Main navigation","Навигация")}">{nav}<a class="portfolio-link" href="{link("",l)}#demos">{tr(l,"All demos","Все демо")}</a></nav>
<div class="language" aria-label="{tr(l,"Language","Язык")}"><a href="{link(slug,'en')}" data-lang-choice="en" {'aria-current="page"' if l=='en' else ''}>EN</a><a href="{link(slug,'ru')}" data-lang-choice="ru" {'aria-current="page"' if l=='ru' else ''}>RU</a></div>
</div></header><aside id="locale-suggestion" class="locale-suggestion" hidden aria-live="polite"><span id="locale-msg"></span><a id="locale-go" class="textlink" href="{link(slug,'ru' if l=='en' else 'en')}"></a><button type="button" class="plain" id="locale-dismiss" aria-label="{tr(l,"Dismiss suggestion","Закрыть предложение")}">×</button></aside>'''
def footer(l):
    return f'''<footer class="site-footer"><div class="shell footer-inner"><div><a class="brand" href="{link("",l)}"><b>PROMETEI<span>.</span></b></a><p>{tr(l,"Public technology showcase. Original demos and module architecture.","Публичное портфолио технологий. Оригинальные демо и архитектура модулей.")}</p></div><div class="foot-links"><a href="{link("",l)}#demos">{tr(l,"All demos","Все демо")}</a><a href="{link("privacy",l)}">{tr(l,"Privacy & consent","Конфиденциальность")}</a><button class="plain" type="button" data-consent-open>{tr(l,"Cookie settings","Настройки cookies")}</button><a data-source-link hidden rel="noopener noreferrer" target="_blank">{tr(l,"Source code","Исходный код")}</a><a data-contact-link hidden rel="noopener noreferrer" target="_blank">{tr(l,"Contact Prometei","Связаться с Prometei")}</a></div></div></footer>
<section id="consent" class="consent" aria-label="{tr(l,'Privacy preferences','Настройки конфиденциальности')}" hidden><div class="consent-inner"><div><h2>{tr(l,"Your privacy choices","Ваши настройки конфиденциальности")}</h2><p>{tr(l,"Necessary storage remembers language and consent. Optional analytics is off unless you allow it.","Необходимое хранение запоминает язык и согласие. Аналитика отключена, пока вы её не разрешите.")}</p><label class="consent-choice" id="consent-detail" hidden><input type="checkbox" id="allow-analytics"> {tr(l,"Allow optional analytics","Разрешить аналитику")}</label></div><div class="consent-actions">{button(l,"Reject optional","Отклонить необязательные","button","button secondary",'id="consent-reject"')}{button(l,"Settings","Настроить","button","button secondary",'id="consent-settings"')}{button(l,"Accept analytics","Разрешить аналитику","button","button",'id="consent-accept"')}{button(l,"Save choices","Сохранить выбор","button","button",'id="consent-save" hidden')}<button class="plain" type="button" id="consent-close" hidden aria-label="{tr(l,'Close preferences','Закрыть настройки')}">×</button></div></div></section><div class="toast" id="toast" role="status" hidden></div></body></html>'''
def demo_b2b(l):
    return f'''<form id="b2b-form" class="demo-form" autocomplete="off">
    {select("objective",tr(l,"Business objective","Бизнес-цель"),[("website",tr(l,"New website","Новый сайт")),("modernize",tr(l,"Modernization","Модернизация")),("automation",tr(l,"Business automation","Автоматизация бизнеса"))])}
    {select("partner",tr(l,"Collaboration","Сотрудничество"),[("agency",tr(l,"White Label agency","White Label агентство")),("business",tr(l,"Direct business project","Проект бизнеса")),("ongoing",tr(l,"Ongoing development","Долгосрочная разработка"))])}
    <fieldset><legend>{tr(l,"Scope","Объём работ")}</legend><div class="check-grid">
    {"".join(f'<label class="check"><input type="checkbox" name="scope" value="{e(v)}" {"checked" if i==0 else ""}><span>{e(v)}</span></label>' for i,v in enumerate([tr(l,"UX & design","UX и дизайн"),tr(l,"Frontend","Фронтенд"),tr(l,"API / CRM","API / CRM"),tr(l,"QA & maintenance","QA и сопровождение")]))}</div></fieldset>
    {button(l,"Create project brief","Сформировать бриф")}
    </form><div class="result" id="b2b-result" aria-live="polite" hidden></div>'''
def demo_design(l):
    return f'''<div class="design-workbench"><div role="group" class="variant-tabs" aria-label="{tr(l,"Concept variants","Варианты концепций")}">
<button class="variant active" type="button" data-variant="a" aria-pressed="true"><span>A</span><strong>Editorial</strong></button>
<button class="variant" type="button" data-variant="b" aria-pressed="false"><span>B</span><strong>Minimal</strong></button>
<button class="variant" type="button" data-variant="c" aria-pressed="false"><span>C</span><strong>Digital</strong></button></div>
<div class="concept concept-a" id="concept" aria-label="{tr(l,"Interactive visual concept","Интерактивная концепция")}"><div class="concept-top"><span>STUDIO / TEST 1</span><span>{tr(l,"Selected work","Проекты")}</span></div><div class="concept-layout"><div><p>{tr(l,"DESIGN THAT WORKS","ДИЗАЙН, КОТОРЫЙ РАБОТАЕТ")}</p><h3>{tr(l,"Make ideas real.","Воплощаем идеи.")}</h3><span class="concept-cta">{tr(l,"Discuss a project","Обсудить проект")}</span></div><div class="concept-art"><i></i><i></i><i></i></div></div><div class="concept-bottom"><span>01 / STRATEGY</span><span>02 / DESIGN</span><span>03 / BUILD</span></div></div>
<div class="concept-meta"><div><h3 id="variant-name">Editorial</h3><p id="variant-description"></p></div><div class="swatches" id="swatches" aria-label="{tr(l,"Color palette","Цветовая палитра")}"></div></div>
{button(l,"Save selected concept","Сохранить выбранную концепцию","button","button",'id="save-concept"')}<div class="result" id="design-result" aria-live="polite" hidden></div></div>'''
def demo_booking(l,beauty=False):
    services=[("hair",tr(l,"Hair styling","Укладка волос")),("skin",tr(l,"Facial treatment","Уход за лицом")),("nails",tr(l,"Manicure","Маникюр"))] if beauty else [("consult",tr(l,"General consultation","Общая консультация")),("checkup",tr(l,"Routine appointment","Плановый приём")),("lab",tr(l,"Lab appointment","Запись на анализы"))]
    currency=f'<label class="field currency-field"><span>{tr(l,"Currency (demo prices)","Валюта (тестовые цены)")}</span><select name="currency" data-currency><option value="USD">USD</option><option value="EUR">EUR</option><option value="RUB">RUB</option></select></label><p class="price-preview" id="booking-price"></p>' if beauty else ""
    return f'''<form id="booking-form" class="demo-form" data-booking="{'beauty' if beauty else 'clinic'}" autocomplete="off"><div class="form-pair">{select("service",tr(l,"Service","Услуга"),services)}{select("provider",tr(l,"Specialist","Специалист"),[("TEST 1","TEST 1"),("TEST 2","TEST 2")])}</div><label class="field"><span>{tr(l,"Date (demo schedule)","Дата (тестовое расписание)")}</span><input type="date" name="date" required></label>
    <fieldset><legend>{tr(l,"Available time","Доступное время")}</legend><div id="slot-grid" class="slot-grid" role="group" aria-label="{tr(l,"Available time slots","Доступное время")}"></div></fieldset>{currency}<p class="notice">{tr(l,"Synthetic schedule · no live booking","Тестовое расписание · реальной записи нет")}</p>{button(l,"Preview booking","Предпросмотр записи")}</form><div class="result" id="booking-result" aria-live="polite" hidden></div>'''
def demo_estate(l):
    return f'''<form class="estate-filters" id="property-filter" autocomplete="off">{select("kind",tr(l,"Property type","Тип объекта"),[("all",tr(l,"All","Все")),("villa",tr(l,"Villa","Вилла")),("apartment",tr(l,"Apartment","Квартира"))])}
    {select("currency",tr(l,"Currency (demo)","Валюта (демо)"),[("USD","USD"),("EUR","EUR"),("RUB","RUB")],'data-currency')}
    <label class="field price-range"><span>{tr(l,"Maximum price","Максимальная цена")} <output id="budget-label"></output></span><input type="range" min="0" max="3" value="3" step="1" name="budget" aria-label="{tr(l,"Maximum price","Максимальная цена")}"></label></form><div id="property-count" aria-live="polite" class="small"></div><div id="listing-grid" class="listing-grid"></div><div class="result" id="property-result" aria-live="polite" hidden></div>'''
def demo_html(slug,l):
    return {"b2b":demo_b2b,"design":demo_design,"healthcare":lambda l:demo_booking(l),"beauty":lambda l:demo_booking(l,True),"real-estate":demo_estate}[slug](l)
def page(slug,l):
    s=SITES[slug]; title=s["title"][l]; desc=s["desc"][l]; theme=s["theme"]
    image=f'<figure class="hero-image"><img src="/assets/images/{s["image"]}" alt="{txt(s["alt"],l)}" width="1440" height="960" fetchpriority="high"></figure>' if s.get("image") else '<div class="design-hero-art" aria-hidden="true"><div class="art-a">A<span>EDITORIAL</span></div><div class="art-b">B<span>MINIMAL</span></div><div class="art-c">C<span>DIGITAL</span></div></div>'
    hero=f'<section class="hero shell"><div class="hero-copy"><p class="eyebrow">{txt(s["eyebrow"],l)}</p><h1>{e(title).replace(chr(10),"<br>")}</h1><p class="hero-desc">{e(desc)}</p><div class="hero-actions"><a class="button" href="#demo">{txt(s["cta"],l)} <span aria-hidden="true">↗</span></a><a class="textlink" href="#architecture">{tr(l,"View architecture","Смотреть архитектуру")}</a></div></div>{image}</section>'
    benefits=f'<section class="benefits shell" aria-label="{tr(l,"Business solution","Бизнес-решение")}">'+''.join(f'<article><h3>{txt(h,l)}</h3><p>{txt(d,l)}</p></article>' for h,d in s["benefits"])+'</section>'
    demo=f'<section id="demo" class="demo-section"><div class="shell demo-grid"><div class="section-intro"><p class="eyebrow">{tr(l,"INTERACTIVE DEMO","ИНТЕРАКТИВНОЕ ДЕМО")}</p><h2>{txt(s["demo_title"],l)}</h2><p>{txt(s["demo_desc"],l)}</p></div><div class="demo-panel">{demo_html(slug,l)}</div></div></section>'
    arch=f'<section id="architecture" class="architecture shell"><div class="section-intro"><p class="eyebrow">PROMETEI PLATFORM</p><h2>{tr(l,"The architecture behind the experience.","Архитектура решения.")}</h2><p>{tr(l,"How this demonstration maps to the existing platform modules. This public sample is not connected to the operational platform.","Как демонстрация соотносится с действующими модулями. Публичный образец не подключён к рабочей платформе.")}</p></div><ol class="flow">'+''.join(f'<li>{e(x)}</li>' for x in s["flow"][l])+'</ol><div class="module-grid">'+''.join(f'<article class="module"><h3>{e(n)}</h3><p>{txt(d,l)}</p></article>' for n,d in s["modules"])+f'</div><p class="boundary">{txt(s["evidence"],l)}</p><p class="technical-note">{tr(l,"This demo runs in your browser using sample data.","Демо работает в браузере на тестовых данных.")}</p><div class="architecture-links"><a class="button secondary" data-source-link hidden target="_blank" rel="noopener noreferrer">{tr(l,"View source","Открыть исходники")}</a><a class="button secondary" data-contact-link hidden target="_blank" rel="noopener noreferrer">{tr(l,"Contact Prometei","Связаться с Prometei")}</a></div></section>'
    return head(l,slug,s["name"][l],desc,theme)+header(l,slug,s["name"][l])+f'<main id="main">{hero}{benefits}{demo}{arch}</main>'+footer(l)
def showcase(l):
    def t(en,ru): return tr(l,en,ru)
    studio="https://prometeidesign.pages.dev/?lang="+l
    work=json.loads((ROOT/"src/work.json").read_text(encoding="utf-8"))
    cards=[]
    for image,site,title,ru,copy,translation,path in work:
        url="https://"+site+".pages.dev"+(path if l=="en" or path.startswith("/#") else "/")
        cards.append(f'''<a class="published" href="{url}">
          <img src="/assets/work/{image}.jpg" width="1360" height="830" loading="lazy" alt="{e(t(title,ru))}">
          <h3>{e(t(title,ru))} ↗</h3><p>{e(t(copy,translation))}</p></a>''')
    return f'''<section class="feature shell">
      <div><p class="eyebrow">{t("FEATURED PROJECT · 14 LANGUAGES","ГЛАВНЫЙ ПРОЕКТ · 14 ЯЗЫКОВ")}</p>
      <h1>Prometei<br>Design Studio</h1>
      <p>{t("I build web tools for residential design. Explore the C0 house, compare interior concepts and estimate design fees in your currency.","Я создаю веб-инструменты для проектирования жилья. Посмотрите дом C0, сравните интерьеры и рассчитайте стоимость проекта в своей валюте.")}</p>
      <div class="work-actions"><a class="button" href="{studio}">{t("Open the studio","Открыть студию")} ↗</a>
      <a href="{studio}#project">{t("C0 drawings","Чертежи C0")} ↗</a></div>
      <a class="work-sub" href="{link("real-estate",l)}">{t("Try the property search demo","Попробовать поиск недвижимости")} →</a></div>
      <a href="{studio}" class="studio-shot"><img src="/assets/work/studio-kitchen.jpg" alt="{t('C0 house kitchen and living room in the studio website','Кухня и гостиная дома C0 на сайте студии')}"></a>
    </section>
    <section class="shell collection" id="work"><h2>{t("Sites & presentations","Сайты и презентации")}</h2>
      <p>{t("Selected work on Cloudflare Pages. WebIUS and GeoRazum are partnership proposals, shown here as design studies.","Работы на Cloudflare Pages. WebIUS и ГеоРазум — примеры оформления предложений о сотрудничестве.")}</p>
      <div class="work-grid">{''.join(cards)}</div></section>
    <section class="shell collection" id="demos"><h2>{t("Five interactive demos","Пять интерактивных демо")}</h2>
      <p>{t("Try the English and Russian interfaces with sample data. Each demo runs in your browser.","Попробуйте интерфейсы на русском и английском языках. Все демо работают в браузере на тестовых данных.")}</p></section>'''


def hub(l,root=False):
    if l=="en":
        from catalog import homepage
        title="Web Development, Software, AI, Architecture and Digital Design"
        desc="Explore Prometei projects and request a website, CRM integration, AI assistant, interior design or interactive presentation."
        nav=header(l,"").replace('<b>PROMETEI', '<img src="/assets/mark.svg" alt="Prometei flame"><b>PROMETEI').replace('<small>PORTFOLIO</small>','').replace('<a href="#work">Selected work</a>', '<a href="#services">Services</a><a href="#work">Projects</a>').replace('href="/en/#demos">All demos','href="#assistant">AI demo')
        work=json.loads((ROOT/"src/work.json").read_text(encoding="utf-8"))
        return head(l,"",title,desc,"hub",root)+nav+homepage(work)+footer(l)
    title=tr(l,"Web development and interior design","Веб-разработка и дизайн интерьеров")
    desc=tr(l,"Original showcases. Interactive demos. Clear module architecture. Explore the work of Prometei.","Оригинальные решения. Интерактивные демо. Понятная архитектура модулей. Изучите работу Prometei.")
    cards=[]
    for slug,s in SITES.items():
        art=f'<img src="/assets/images/{s["image"]}" alt="{txt(s["alt"],l)}" loading="lazy" width="1440" height="960">' if s.get("image") else '<div class="hub-design-art" aria-hidden="true"><span>A</span><span>B</span><span>C</span></div>'
        cards.append(f'<a href="{link(slug,l)}" class="hub-card"><div class="hub-card-image">{art}</div><div class="hub-card-info"><h2>{txt(s["name"],l)}</h2><p>{txt(s["desc"],l)}</p><span class="textlink">{tr(l,"Open demo","Открыть демо")} ↗</span></div></a>')
    return head(l,"",title,desc,"hub",root)+header(l,"")+f'<main id="main">{showcase(l)}<section class="hub-grid shell">{"".join(cards)}</section></main>'+footer(l)
def privacy(l):
    title=tr(l,"Privacy & consent","Конфиденциальность и согласие")
    paragraphs=[
      (tr(l,"Essential preferences","Необходимые настройки"),tr(l,"Language, currency and consent choices are stored in your browser. You can clear them using browser settings. Demo selections remain local and are not submitted to an operational system.","Язык, валюта и согласия хранятся в браузере. Их можно удалить в настройках браузера. Выбор в демо остаётся локальным и не передаётся рабочей системе.")),
      (tr(l,"Optional analytics","Необязательная аналитика"),tr(l,"Optional analytics is disabled by default. If configured and expressly accepted, the site may load Cloudflare Web Analytics. You can withdraw consent in Cookie settings; the page reloads without the analytics code.","Аналитика по умолчанию отключена. Если она настроена и явно разрешена, сайт может загрузить Cloudflare Web Analytics. Отозвать согласие можно в настройках cookies; страница перезагрузится без аналитического кода.")),
      (tr(l,"Language suggestion","Предложение языка"),tr(l,"A country-level hint may be derived by the hosting service. The page uses that hint and browser language only to offer a translation; your choice has priority. The demo does not store raw IP addresses or precise location.","Хостинг может предоставить подсказку на уровне страны. Страница использует её и язык браузера только для предложения перевода; ваш выбор приоритетен. Демо не хранит исходные IP-адреса или точную геолокацию.")),
      (tr(l,"Hosting","Хостинг"),tr(l,"The public portfolio is hosted on GitHub Pages. GitHub handles web requests under its privacy statement. For questions about the demos, open an issue in the project repository. Please omit personal data.","Портфолио размещено на GitHub Pages. Запросы обрабатывает GitHub в соответствии со своей политикой конфиденциальности. Вопросы о демо можно задать в разделе Issues репозитория без указания персональных данных."))
    ]
    return head(l,"privacy",title,title,"hub")+header(l,"privacy")+f'<main id="main" class="shell legal"><h1>{e(title)}</h1>'+''.join(f'<section><h2>{e(h)}</h2><p>{e(p)}</p></section>' for h,p in paragraphs)+f'<button type="button" data-consent-open class="button">{tr(l,"Manage consent","Управление согласием")}</button></main>'+footer(l)
for l in ("en","ru"):
    write(f"{l}/index.html",hub(l))
    write(f"{l}/privacy/index.html",privacy(l))
    for slug in SITES: write(f"{l}/{slug}/index.html",page(slug,l))
write("index.html",hub("en",True))
write("404.html",head("en","","Page not found","Page not found","hub")+header("en","")+'<main id="main" class="shell legal"><h1>Page not found</h1><a class="button" href="/en/">Return to portfolio</a></main>'+footer("en"))
write("_headers",'''/*
  X-Content-Type-Options: nosniff
  Referrer-Policy: strict-origin-when-cross-origin
  X-Frame-Options: DENY
  Permissions-Policy: camera=(), microphone=(), geolocation=()
  Content-Security-Policy: default-src 'self'; script-src 'self' https://static.cloudflareinsights.com; style-src 'self' 'unsafe-inline'; img-src 'self' data:; connect-src 'self' https://cloudflareinsights.com https://static.cloudflareinsights.com; object-src 'none'; base-uri 'self'; frame-ancestors 'none'; form-action 'self'
/assets/*
  Cache-Control: public, max-age=3600
''')
write("robots.txt","User-agent: *\nAllow: /\n"+(f"Sitemap: {BASE}/sitemap.xml\n" if BASE else ""))
if BASE:
    urls=[link(slug,l) for l in ("en","ru") for slug in ("",*SITES,"privacy")]
    write("sitemap.xml",'<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+''.join('<url><loc>'+e(BASE+u)+'</loc></url>' for u in urls)+'</urlset>')
print("Built",len(list(OUT.rglob("*.html"))),"HTML pages; SITE_URL",BASE or "not configured")

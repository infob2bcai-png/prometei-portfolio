"""English portfolio. Public samples and design proposals only."""
from html import escape as esc

BASE = 'https://github.com/infob2bcai-png/'
CODE = BASE+'prometei-portfolio/blob/main/src/assets/js/'
SERVICES = {
    'web': ('Web Development', 'Websites, landing pages, web apps and client portals.', 'M2 4H22V20H2Z M2 9H22 M6 6.5H7 M9 6.5H10 M8 13L6 15L8 17 M16 13L18 15L16 17'),
    'software': ('Software & Automation', 'Custom CRM systems, APIs, integrations and workflow automation.', 'M2 3H10V9H2Z M14 15H22V21H14Z M6 9V18H14 M10 6H18V15 M15 12L18 15L21 12'),
    'ai': ('AI Solutions', 'AI assistants, searchable knowledge bases and intelligent document search.', 'M10 2Q10 11 2 12Q10 13 10 22Q11 13 19 12Q11 11 10 2Z M19 2V8 M16 5H22 M19 17V21 M17 19H21'),
    'architecture': ('Architecture & Interior Design', 'Technical drawings, floor plans, interiors and 3D visualization.', 'M2 21V10L12 2L22 10V21H2Z M9 21V12H15V21 M2 10H7 M17 10H22'),
    'digital': ('Digital Design & Presentations', 'UI/UX design, pitch decks and interactive business proposals.', 'M2 4H22V17H2Z M12 17V22 M8 22H16 M6 13L10 9L13 12L18 7'),
}
# Service, challenge, solution, technology, deliverable
CASES = {
 'studio': ('architecture','How can homeowners abroad evaluate a design before committing to a remote project?', 'We paired drawings and interior views of the same C0 house with a fee calculator in 14 languages. Visitors can switch currencies and compare square metres with square feet.', 'JavaScript, SVG floor plans, WebP, Cloudflare Pages', 'Remote interior design, a floor plan package or a multilingual quoting website.'),
 'real-estate': ('web','Buyers need a shortlist before they arrange a viewing.', 'Filter sample homes and export a viewing request with the selected property.', 'JavaScript, JSON, CSS Grid', 'A searchable property website with a viewing request form.'),
 'b2b': ('software','Sales teams receive inconsistent project descriptions.', 'A guided form turns scope choices into a structured brief that a team can reuse.', 'JavaScript, JSON export, Python', 'A project intake tool with CRM handoff and API integration.'),
 'assistant': ('ai','Support staff need a quick answer they can check against written policy.', 'A small classifier matches a question to a sample policy, displays the source and flags uncertain matches.', 'JavaScript, multinomial Naive Bayes, in-browser inference', 'A knowledge assistant with document search, citations and fallback to a person.'),
 'en-garage': ('architecture','A flat drawing can make a building frame hard to understand.', 'Explore the 3D frame, drawings and construction calculator together. Select English in the toolbar.', '3D web graphics, JavaScript, Cloudflare Pages', 'A drawing viewer, interactive 3D model or materials calculator.'),
 'en-webius-motion-lab': ('digital','Which story will resonate with a potential partner?', 'Compare three approaches to the same proposal, from a business summary to a network of services.', 'HTML, CSS motion, JavaScript', 'A motion study or interactive pitch with alternative visual directions.'),
 'finder': ('ai','Visitors know what they need but may use different words from the project team.', 'Search the portfolio by task. A local index ranks matching examples and expands terms such as flat, chatbot and pitch.', 'JavaScript, TF-IDF ranking, synonym expansion', 'Intelligent search for a catalog, support library or internal documents.'),
 'healthcare': ('web','Patients need an easy way to check appointment options.', 'A clinic prototype lets visitors explore synthetic schedules and select a time without sharing patient data.', 'HTML forms, JavaScript, CSS', 'A clinic website with a scheduling interface and patient portal.'),
 'slotdock-platform': ('software','How can a small business decide which modules fit its process?', 'A Russian-language guide connects a workflow map to a catalog of modules and AI tools.', 'HTML, CSS, Cloudflare Pages', 'A process map, software integration plan or custom business dashboard.'),
 'design': ('digital','A client needs to agree on a visual style before development.', 'Switch between three interface concepts for the same portfolio brief and compare the hierarchy.', 'CSS themes, JavaScript, responsive layouts', 'UI/UX concepts, a prototype or a reusable interface system.'),
 'beauty': ('web','Salon clients want to compare services before choosing a time.', 'A booking prototype combines service, specialist and time selection with sample prices.', 'JavaScript, HTML forms, CSS', 'A mobile salon site with booking and a customer account.'),
 'solar-year': ('software','People want to see seasonal changes alongside personal plans.', 'A Russian-language site introduces a web and Android calendar that combines daylight, weather and journal entries.', 'Web and Android, Cloudflare Pages', 'A calendar app, journal or custom data dashboard.'),
 'georazum-prometei': ('digital','Potential partners need to see how land research informs property decisions.', 'A map-led proposal in Russian illustrates the path from site research to planning.', 'HTML, CSS, interactive maps', 'An interactive property report or map-based pitch.'),
 'webius-dsgn-lnd': ('web','A prospective partner needs to understand the offer in one visit.', 'A Russian-language landing page connects the campaign pitch to product screens and market examples.', 'HTML, CSS, Cloudflare Pages', 'A campaign landing page with a product walkthrough.'),
 'en-webius-uipro-prometei': ('digital','Executives need a concise overview of a proposed integration.', 'A high-contrast presentation pairs a market map with a summary of business benefits.', 'HTML, CSS, responsive typography', 'An executive presentation or investor pitch.'),
 'en-webius-dsgn-prometei': ('digital','Product teams need to see the steps between an advertisement and an order.', 'A light, map-led walkthrough traces the proposed customer journey.', 'HTML, CSS, visual storytelling', 'A product demo, onboarding flow or customer journey map.'),
 'en-webius-prometei': ('software','Business and technical teams need a shared view of an integration proposal.', 'A structured guide with persistent navigation lets readers move between the platform, markets and expected effects.', 'HTML, CSS, anchor navigation', 'An integration specification, API guide or technical microsite.'),
}
DEMOS = {'real-estate':'Property search','healthcare':'Clinic appointments','beauty':'Salon booking','design':'UI direction explorer','b2b':'Project brief builder'}

def homepage(work):
    published = {image:(title,'https://'+site+'.pages.dev'+path) for image,site,title,_,_,_,path in work}
    studio = 'https://prometeidesign.pages.dev/?lang=en'
    def order(service, key=''):
        return f'<a class="order" href="?service={service}&amp;project={key}#request" data-service="{service}" data-example="{key}">Request a Project ↗</a>'
    def facts(key):
        service,challenge,solution,tech,offer = CASES[key]
        source = CODE+'demos.js' if key in DEMOS else CODE+'assistant.js' if key=='assistant' else CODE+'finder.js' if key=='finder' else BASE+'solar-year' if key=='solar-year' else ''
        code = f'<a href="{source}">Source Code ↗</a>' if source else '<span>Source Code · Private</span>'
        return f"""<dl><dt>Client Challenge</dt><dd>{challenge}</dd><dt>Our Solution</dt><dd>{solution}</dd>
        <dt>Technologies</dt><dd>{tech}</dd><dt>What You Can Order</dt><dd>{offer}</dd></dl><div class="code">{code}</div>"""
    services = ''
    options = ''
    filters = '<button type="button" data-filter="all" aria-pressed="true">All work</button>'
    for slug,(name,desc,path) in SERVICES.items():
        name=esc(name)
        services+=f"""<article><svg viewBox="0 0 24 24" aria-hidden="true"><path d="{path}"/></svg>
        <h2>{name}</h2><p>{desc}</p><a href="#work" data-show="{slug}">View projects ↓</a>{order(slug)}</article>"""
        options+=f'<option value="{slug}">{name}</option>'
        filters+=f'<button type="button" data-filter="{slug}" aria-pressed="false">{name}</button>'
    cards=''
    for key,(service,_,solution,_,_) in CASES.items():
        if key=='studio': continue
        if key in DEMOS:
            name,url,kind=DEMOS[key],'/en/'+key+'/','hub-card'
        elif key=='finder':
            name,url,kind='Portfolio search engine','#finder','try'
        elif key=='assistant':
            name,url,kind='Policy search assistant','#assistant','try'
        else:
            name,url=published[key]
            kind='published'
        preview=f'<img src="/assets/work/{key}.jpg" loading="lazy" alt="{esc(name)} preview">' if key!='assistant' else """<div class="sample"><span>Can I return an item?</span><b>Yes, within 30 days of delivery.</b><small>↳ Returns policy · § 01</small></div>"""
        if key=='finder':
            preview='<div class="sample find-sample"><span>Find a property portal</span><b>01 &nbsp; Property search</b><small>↳ Web Development</small></div>'
        genre='Proposal' if 'webius' in key or 'georazum' in key else 'Prototype' if key in DEMOS or key=='assistant' else 'Published'
        cards+=f"""<article id="case-{key}" data-group="{service}" data-title="{esc(name)}">
        <a class="{kind}" href="{url}" aria-label="Live Demo · {esc(name)}">{preview}</a>
        <div class="case-body"><small>{esc(SERVICES[service][0])} / {genre}</small><h3>{esc(name)}</h3>
        <p>{solution}</p><details><summary>Case study &amp; source</summary>{facts(key)}</details>
        <div class="actions"><a href="{url}">Live Demo ↗</a>{order(service,key)}</div></div></article>"""
    return f"""<main id="main" class="shell catalog">
    <section class="lead"><div><small>Prometei / Remote services worldwide</small>
    <h1>Web, software, AI <em>&amp;</em> design.</h1></div>
    <a class="button" href="#request">Request a Project ↗</a></section>
    <section id="services" aria-label="Services">{services}</section>
    <section class="flag" id="studio" data-title="Prometei Design Studio">
    <a class="studio-shot" href="{studio}"><img src="/assets/work/kitchen.webp" fetchpriority="high" alt="Kitchen and living space in the C0 house"></a>
    <div><small>Flagship project / 14 languages</small><h2>Prometei<br>Design Studio</h2>
    <p>Walk through the C0 house, compare interiors with technical plans and estimate design fees in your currency.</p>
    <details><summary>Case study &amp; source</summary>{facts('studio')}<a href="{studio}#project">C0 drawings ↗</a> · <a href="https://prometeidesign.pages.dev/c0-smart-home/floor-1.svg">Floor plan ↗</a></details>
    <div class="actions"><a href="{studio}">Live Demo ↗</a>{order('architecture','studio')}</div></div></section>
    <section id="work"><small id="demos">Portfolio / 17 projects</small><h2>Selected projects</h2>
    <p>Explore working prototypes and published sites. WebIUS and GeoRazum are partnership proposals.</p>
    <div id="finder"><label for="query">Find a project by task</label>
    <input id="query" type="search" maxlength="160" placeholder="Try “book an appointment” or “property portal”">
    <div id="matches" aria-live="polite"></div></div>
    <div class="filters">{filters}</div><a id="studio-ref" href="#studio" hidden>Explore our flagship · Prometei Design Studio ↑</a>
    <div class="projects">{cards}</div></section>
    <section class="panel" id="assistant"><div><small>AI Solutions / Live demo</small><h2>Ask the policy assistant</h2>
    <p>Try a question about returns, delivery or billing. This small classifier searches sample store policies locally. It only quotes matching passages.</p>
    {order('ai','assistant')}</div>
    <div><form id="search"><label for="question">Your question</label><input id="question" maxlength="240" required value="Can I return an item?">
    <button class="button">Find answer</button></form>
    <div class="examples"><button>Where is my parcel?</button><button>How do I get an invoice?</button></div>
    <p id="answer" role="status"></p><details><summary>Sample knowledge base</summary><div id="sources"></div></details></div></section>
    <section class="panel" id="request"><div><small>Work with Prometei</small><h2>Request a Project</h2>
    <p>Choose a service and describe what you need. Copy the brief, then paste it into a private message on Freelancer and send it there. Your draft stays in this browser.</p>
    <a href="{studio}#request" id="direct" hidden>Use the Design Studio request form ↗</a></div>
    <div><label>Service<select id="service">{options}</select></label>
    <p id="reference"></p><label>Project brief<textarea id="brief" rows="5" maxlength="3000" placeholder="What should we build? Include your goals, timeline and budget if known."></textarea></label>
    <div class="actions"><button type="button" class="button" id="copy">1. Copy brief</button>
    <a href="https://www.freelancer.com/u/b2bc4" target="_blank" rel="noopener noreferrer">2. Open Freelancer ↗</a></div>
    <p role="status" id="status"></p><textarea id="manual" readonly hidden aria-label="Copy this complete message"></textarea></div></section>
    </main><script defer src="/assets/js/finder.js"></script><script defer src="/assets/js/assistant.js"></script><script defer src="/assets/js/orders.js"></script>"""

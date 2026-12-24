"""Russian public portfolio in the Prometei design system."""
from html import escape

AUDIT = "https://prometei-casebook.info-b2bcai.workers.dev/#audit"
BOOK = "https://prometei-casebook.info-b2bcai.workers.dev/"
STUDIO = "https://prometeidesign.pages.dev/?lang=ru#calculator"
CRM = "https://prometei-portfolio.pages.dev/cases/assistant-crm360/"
GEO = "https://georazum-prometei.pages.dev/market-cycle-matrix"
CONTACT = "https://kwork.ru/user/infob2bcai"

# Each direction describes one public example and its available actions.
CASES = (
    ("audit", "Аудит ИИ", "mint", "Бесплатный аудит ИИ с юнит-экономикой", None,
     "Понять, окупится ли автоматизация одного процесса.",
     "Сравниваем затраты на одну операцию до и после. Считаем расходы на запуск и работу ИИ.",
     "Вы получаете оценку окупаемости и понимаете, что измерить на пилоте.",
     ("Открыть калькулятор", AUDIT), ("Изучить каталог внедрений", BOOK)),
    ("websites", "Сайты и калькуляторы", "blue", "Студия проектирования",
     ("kitchen.webp", "Визуализация кухни и гостиной дома C0"),
     "Дать клиенту возможность изучить проект дома и оценить стоимость.",
     "Связали сайт на 14 языках, планы, калькулятор и PDF.",
     "Посетитель выбирает разделы проекта и получает расчёт для обсуждения.",
     ("Рассчитать стоимость на сайте", STUDIO), ("Попробовать каталог недвижимости", "/ru/real-estate/")),
    ("analytics", "Аналитика и исследования", "sand", "ГеоРазум",
     ("georazum-prometei.jpg", "Исследовательский сайт ГеоРазума"),
     "Сравнить сервисы анализа участков и недвижимости.",
     "Исследовали 25 решений. В отдельной матрице собрали 26 функций.",
     "Можно выбрать сервисы и сопоставить их по нужным критериям.",
     ("Открыть матрицу", GEO), ("Читать исследование", "https://georazum-prometei.pages.dev/research/")),
    ("assistant", "ИИ и работа с клиентами", "mint", "Консультант и CRM360", None,
     "Ответить клиенту и сохранить контекст при передаче сотруднику.",
     "Связали ответ с источником, уточнение и передачу обращения в CRM.",
     "В демонстрации номер дела сохраняется в исходном диалоге.",
     ("Попробовать три сценария", CRM), ("Посмотреть пример поиска", "/en/#finder")),
    ("automation", "Заявки и автоматизация", "blue", "Конструктор брифа",
     ("b2b.jpg", "Интерфейс конструктора брифа"),
     "Свести заявки из разных источников к понятному формату.",
     "Объединили выбор цели, состав работ, предпросмотр и экспорт.",
     "Из ответов собирается структурированный бриф, который можно скачать.",
     ("Собрать бриф", "/ru/b2b/#demo"), ("Посмотреть прайс и расчёт", "https://prometei-price.pages.dev/")),
    ("booking", "Онлайн-запись", "mint", "Запись в клинику и салон",
     ("healthcare.jpg", "Интерфейс записи в клинику"),
     "Сделать выбор специалиста и свободного времени понятным.",
     "Подготовили два интерфейса с выбором услуги и времени приёма.",
     "Посетитель проходит пример записи с условным расписанием.",
     ("Попробовать запись в клинику", "/ru/healthcare/#demo"), ("Посмотреть запись в салон", "/ru/beauty/#demo")),
    ("interfaces", "Дизайн и доработка", "blue", "Три концепции одного сайта",
     ("design.jpg", "Переключение вариантов дизайна"),
     "Выбрать оформление до разработки всех страниц.",
     "Подготовили три варианта композиции и подачи по одному брифу.",
     "Варианты можно переключать и сравнивать в одном окне.",
     ("Сравнить три варианта", "/ru/design/#demo"), ("Посмотреть замеры скорости сайта студии", "https://prometei-portfolio.pages.dev/cases/prometei-design/#quality")),
    ("engineering", "Инженерные проекты", "sand", "Портал проекта дома C0",
     ("en-garage.jpg", "Чертежи и пространственная модель C0"),
     "Собрать материалы проекта дома в одном месте.",
     "Объединили разделы проекта, календарь и пространственную модель.",
     "Из карточки можно открыть нужный этап, чертёж или 3D-модель.",
     ("Открыть проект", "https://garage-calc-v10.pages.dev/#house"), ("Посмотреть 3D-модель", "https://garage-calc-v10.pages.dev/#model-3d")),
    ("learning", "Учебные продукты", "blue", "Инженерные программы", None,
     "Помочь человеку понять, как устроено обучение.",
     "Подготовили две двуязычные витрины с программами и учебными маршрутами.",
     "Можно посмотреть структуру обучения и выбрать язык просмотра.",
     ("Посмотреть инженерную программу", "https://prometei-pel.pages.dev/"), ("Открыть «Белую шляпу»", "https://prometei-whitehat.pages.dev/")),
)

PRODUCTS = (
    ("Консультант", "Отвечает по материалам компании и показывает источник.", "#assistant", "Посмотреть работу"),
    ("База знаний", "Помогает находить ответы и связанные документы.", "/en/#finder", "Попробовать поиск"),
    ("CRM360", "Хранит обращение, его историю и следующий шаг сотрудника.", CRM, "Посмотреть передачу обращения"),
    ("СайтЗавод", "Помогает пройти путь от брифа к сайту услуг.", "/ru/b2b/", "Посмотреть начало проекта"),
    ("Запись на услуги", "Связывает услугу, расписание и подтверждение.", "#booking", "Открыть примеры записи"),
    ("Расчёт услуг", "Собирает стоимость выбранных работ в одном расчёте.", "https://prometei-price.pages.dev/", "Посчитать стоимость"),
)

STEPS = (
    ("Клиент обращается", "Выбирает услугу, описывает задачу или заполняет форму.", "/ru/b2b/#demo", "Собрать бриф"),
    ("ИИ помогает", "Подбирает фрагмент документа и предлагает уточнение, если данных мало.", CRM, "Посмотреть ответ"),
    ("Сотрудник продолжает", "Получает обращение с контекстом и утверждает ответ в CRM.", CRM, "Посмотреть передачу"),
    ("Клиент получает результат", "Ответ возвращается в исходный диалог, номер обращения сохраняется.", CRM, "Посмотреть итог"),
)


def link(label, url, style="r03-action"):
    return f'<a class="{style}" href="{escape(url, quote=True)}">{escape(label)}</a>'


def picture(asset, loading="lazy"):
    file, alt = asset
    return f'<img src="/assets/work/{file}" alt="{escape(alt)}" width="1360" height="830" loading="{loading}">'


def overview():
    highlights = []
    for key, name, _, title, asset, goal, *_ in CASES[1:3]:
        highlights.append(f'''<a href="#{key}" class="r03-preview" aria-label="{title}: смотреть пример">
            {picture(asset, "eager")}<div><p>{name}</p><h3>{title}</h3><span>{goal}</span></div></a>''')
    return f"""
    <section id="overview" data-panel class="r03-panel" aria-labelledby="r03-title">
      <div class="r03-titlebar"><div><h1 id="r03-title">Портфолио «Прометея»</h1>
        <p>Сайты, ИИ-помощники и рабочие сервисы для бизнеса.</p></div>
        {link("Платформа и продукты", "#products")}</div>
      <article class="r03-feature" aria-labelledby="r03-feature-title">
        <div class="r03-feature-copy"><h2 id="r03-feature-title">Бесплатный аудит внедрения ИИ</h2>
          <p>Сравните затраты на интеграцию ИИ и замену системы. Проверьте стоимость операции и окупаемость.</p>
          {link("Сравнить сценарии", "#audit", "r03-action primary")}</div>
        <div class="r03-estimate" data-tco-preview>
          <div class="r03-estimate-head"><h3>Стоимость одной операции</h3><span>Пример расчёта</span></div>
          <label class="r03-volume" data-enhanced hidden>Операций в месяц
            <select id="r03-volume"><option value="500">500</option><option value="1000" selected>1 000</option><option value="2000">2 000</option></select>
          </label>
          <dl class="r03-numbers" aria-live="polite">
            <div><dt>Сейчас</dt><dd data-preview="baseline">103,33 ₽</dd></div>
            <div><dt>Интеграция</dt><dd data-preview="integration">50 ₽</dd></div>
            <div><dt>Замена</dt><dd data-preview="replacement">36,33 ₽</dd></div>
          </dl>
          {link("Открыть полный расчёт", "#audit", "r03-text-link")}
        </div>
      </article>
      <section class="r03-overview-cases" aria-label="Проекты">{''.join(highlights)}</section>
      <section class="r03-flow-summary" aria-labelledby="r03-flow-title">
        <div><h2 id="r03-flow-title">Как продукты работают вместе</h2>
          <p>От запроса клиента до результата в одном диалоге.</p></div>
        <ol><li>Обращение</li><li>Помощь ИИ</li><li>Работа сотрудника</li><li>Результат</li></ol>
        {link("Пройти сценарий", "#products")}
      </section>
    </section>"""


def directions():
    cards = []
    for key, name, tone, title, _, goal, *_ in CASES:
        cards.append(f'''<a class="r03-index-card tone-{tone}" href="#{key}">
          <h3>{name}</h3><p>{goal}</p><span>{title} <span aria-hidden="true">→</span></span></a>''')
    demos = "".join(link(label, path) for label, path in (
        ("Конструктор брифа", "/ru/b2b/"), ("Три дизайна", "/ru/design/"), ("Клиника", "/ru/healthcare/"),
        ("Салон", "/ru/beauty/"), ("Недвижимость", "/ru/real-estate/"),
    ))
    return f"""
    <section id="work" class="r03-panel" data-panel aria-labelledby="r03-work-title">
      <div class="r03-titlebar"><div><h2 id="r03-work-title">Направления работы</h2><p>Выберите задачу и посмотрите, как мы её решали.</p></div></div>
      <div class="r03-index">{''.join(cards)}</div>
      <div id="demos" class="r03-demo-links"><h3>Попробовать интерфейсы</h3>{demos}</div>
    </section>"""


def direction_panel(case):
    key, name, tone, title, asset, goal, made, result, *links = case
    details = "".join(f"<div><dt>{label}</dt><dd>{escape(value)}</dd></div>"
                      for label, value in (("Задача", goal), ("Что сделали", made), ("Результат", result)))
    primary, secondary = links
    media = f'<figure class="r03-case-media">{picture(asset)}</figure>' if asset else ""
    if key == "audit":
        return f"""
        <section id="audit" class="r03-panel" data-panel aria-labelledby="r03-title-audit">
          <div class="r03-titlebar"><div><h2 id="r03-title-audit">{title}</h2>
            <p>Интеграция и замена в сравнении с текущим процессом. В полях пример.</p></div>
            {link("Все направления", "#work")}</div>
          <div data-tco-full><noscript>Для расчёта включите JavaScript.</noscript></div>
          <div class="r03-actions">{link("Обсудить аудит", CONTACT)}{link(*secondary)}</div>
        </section>"""
    if key == "assistant":
        media = f"""<div class="r03-case-visual tone-mint"><h3>Путь обращения</h3>
          <ol><li>Вопрос клиента</li><li>Ответ со ссылкой на источник</li><li>Передача сотруднику при необходимости</li></ol>
          {link("Открыть сценарий", CRM)}</div>"""
    return f"""
    <section id="{key}" class="r03-panel" data-panel aria-labelledby="r03-title-{key}">
      <div class="r03-titlebar"><div><p>{name}</p><h2 id="r03-title-{key}">{title}</h2></div>
        {link("Все направления", "#work")}</div>
      <div class="r03-case-layout{' has-media' if media else ''}">
        <article class="r03-case-card"><dl>{details}</dl>
          <div class="r03-actions">{link(*primary, "r03-action primary")}{link(*secondary)}</div></article>{media}
      </div>
    </section>"""


def platform():
    choices = "".join(link(name, f"#step-{number}", "r03-step-link") for number, (name, *_) in enumerate(STEPS, 1))
    steps = "".join(
        f'<article class="r03-step" id="step-{number}"><h4>{name}</h4><p>{desc}</p>{link(action, url, "r03-text-link")}</article>'
        for number, (name, desc, url, action) in enumerate(STEPS, 1)
    )
    modules = "".join(f'<article class="r03-product"><h3>{name}</h3><p>{desc}</p>{link(action, url)}</article>'
                      for name, desc, url, action in PRODUCTS)
    return f"""
    <section id="products" class="r03-panel" data-panel aria-labelledby="r03-products-title">
      <div class="r03-titlebar"><div><h2 id="r03-products-title">Платформа и продукты «Прометея»</h2>
        <p>Показываем, как сайт, Консультант и CRM работают вместе на примере одного обращения.</p></div></div>
      <section class="r03-flow-card" aria-labelledby="r03-path-title">
        <h3 id="r03-path-title">Один запрос от начала до результата</h3>
        <nav class="r03-steps" aria-label="Этапы обращения">{choices}</nav>{steps}
      </section>
      <div class="r03-products-grid">{modules}</div>
    </section>"""


def russian_showcase(head, footer):
    header = """
    <header class="r03-header">
      <a class="r03-brand" href="#overview"><img src="/assets/mark.svg" width="24" height="24" alt="Знак Прометея" aria-hidden="true">Прометей</a>
      <div class="r03-header-actions">
        <button type="button" class="r03-action r03-menu" id="r03-menu" data-enhanced hidden aria-controls="r03-sidebar" aria-expanded="false">Разделы</button>
        <button type="button" class="r03-action r03-search" id="r03-search" data-enhanced hidden>Найти проект <kbd>Ctrl K</kbd></button>
        <button type="button" class="r03-action r03-theme" id="r03-theme" data-enhanced hidden aria-pressed="false">Тёмная тема</button>
        <div class="r03-language" aria-label="Язык"><a href="/ru/" data-lang-choice="ru" aria-current="page">RU</a><a href="/en/" data-lang-choice="en" lang="en" aria-label="English">EN</a></div>
      </div>
    </header>"""
    start = (("Обзор", "#overview"), ("Платформа и продукты", "#products"), ("Все направления", "#work"))
    primary = "".join(link(*entry, "r03-nav-link") for entry in start)
    category = "".join(link(name, "#" + key, "r03-nav-link") for key, name, *_ in CASES)
    navigation = f"""<aside class="r03-sidebar" id="r03-sidebar"><nav aria-label="Разделы портфолио">
      <div class="r03-nav-group">{primary}</div><div class="r03-nav-group"><p>Направления</p>{category}</div>
      </nav></aside>"""
    dialog = """
    <dialog class="r03-dialog" id="r03-dialog" aria-labelledby="r03-search-title">
      <div class="r03-dialog-head"><h2 id="r03-search-title">Найти проект</h2><form method="dialog"><button class="r03-action">Закрыть</button></form></div>
      <label for="r03-query">Название, задача или продукт</label>
      <input id="r03-query" type="search" autocomplete="off">
      <p class="r03-search-status" id="r03-search-status" role="status"></p><ul id="r03-search-results"></ul>
    </dialog>"""
    html_head = head("ru", "", "Портфолио «Прометея»",
                     "Интерактивные примеры сайтов, ИИ, автоматизации, аналитики и продуктов платформы.", "portfolio-r03")
    html_head = html_head.replace('content="#142031"', 'content="#f5f7f7"').replace(
        '</head>', '<link rel="stylesheet" href="/assets/css/audit-tco.css">'
        '<script defer src="/assets/js/audit-tco.js"></script>'
        '<script defer src="/assets/js/portfolio-r03.js"></script></head>')
    inherited_footer = footer("ru")
    inherited_footer = inherited_footer[inherited_footer.index('<section id="consent"'):]
    page_footer = f"""<footer class="r03-footer" aria-label="Связь и настройки">
      {link("Обсудить задачу", CONTACT)}{link("Конфиденциальность", "/ru/privacy/")}
      <button class="r03-action" type="button" data-consent-open>Настройки cookies</button>
    </footer>"""
    panels = overview() + directions() + platform() + ''.join(direction_panel(item) for item in CASES)
    return (html_head + header + '<div class="r03-layout">' + navigation + '<main id="main">'
            + panels + page_footer + '</main></div>' + dialog + inherited_footer)

# Public-facing, synthetic demonstration content. No production service endpoints.
SITES = {
    "b2b": {
        "name": {"en":"Business / B2B", "ru":"Бизнес / B2B"},
        "theme":"b2b", "image":"b2b.webp",
        "alt":{"en":"Product team collaborating in a modern meeting room", "ru":"Команда разработки обсуждает проект в современном офисе"},
        "eyebrow":{"en":"WHITE LABEL DEVELOPMENT", "ru":"WHITE LABEL РАЗРАБОТКА"},
        "title":{"en":"Build the next\nthing with us.", "ru":"Создадим следующий\nпродукт вместе."},
        "desc":{"en":"From a first brief to a maintainable digital product. A development partner for agencies and ambitious businesses.", "ru":"От первого брифа до поддерживаемого цифрового продукта. Технологическое партнёрство для агентств и бизнеса."},
        "cta":{"en":"Build a project brief", "ru":"Собрать бриф проекта"},
        "demo_title":{"en":"Define your project.", "ru":"Определите свой проект."},
        "demo_desc":{"en":"Choose the objective and scope. The demo builds a brief you can copy; it does not transmit a request.", "ru":"Выберите задачу и объём. Демо сформирует бриф, который можно скопировать; данные не отправляются."},
        "benefits":[
            ({"en":"Product discovery","ru":"Исследование продукта"},{"en":"Requirements, scenarios and acceptance criteria before implementation.","ru":"Требования, сценарии и критерии приёмки до реализации."}),
            ({"en":"Build & integrate","ru":"Разработка и интеграции"},{"en":"Responsive websites, APIs and reusable business components.","ru":"Адаптивные сайты, API и переиспользуемые бизнес-компоненты."}),
            ({"en":"Operate & improve","ru":"Эксплуатация и развитие"},{"en":"Testing, controlled releases, maintenance and documentation.","ru":"Тестирование, управляемые релизы, поддержка и документация."})
        ],
        "modules":[
            ("SiteZavod",{"en":"Turns a website brief and reusable site recipe into a visitor-facing page.","ru":"Преобразует бриф и рецепт сайта в страницу для посетителя."}),
            ("CRM360",{"en":"Connects an agreed lead and the history of the client relationship.","ru":"Связывает согласованную заявку и историю отношений с клиентом."}),
            ("DesignLab",{"en":"Compares visual variants and preserves an approved design decision.","ru":"Сравнивает визуальные варианты и сохраняет согласованную редакцию."}),
            ("DocProve",{"en":"Tracks requirements, implementation evidence and release acceptance.","ru":"Хранит требования, доказательства реализации и приёмку."})
        ],
        "flow":{"en":["Brief","Design decision","Implementation","Acceptance"],"ru":["Бриф","Редакция дизайна","Реализация","Приёмка"]},
        "evidence":{"en":"Service A01 — B2B website. This public sample demonstrates the brief interface, not a completed paid client engagement.", "ru":"Услуга A01 — B2B-сайт. Публичный образец демонстрирует интерфейс брифа, а не завершённый оплаченный клиентский заказ."}
    },
    "design": {
        "name":{"en":"Design Studio","ru":"Дизайн-студия"}, "theme":"design", "image":None,
        "eyebrow":{"en":"DESIGNLAB / A02", "ru":"DESIGNLAB / A02"},
        "title":{"en":"One brief.\nThree different ideas.", "ru":"Один бриф.\nТри разных идеи."},
        "desc":{"en":"Same business goal, three visual languages. Compare the composition, hierarchy and atmosphere before committing to a design.", "ru":"Одна бизнес-задача, три визуальных языка. Сравните композицию, иерархию и атмосферу до выбора дизайна."},
        "cta":{"en":"Explore concept A / B / C","ru":"Изучить концепции A / B / C"},
        "demo_title":{"en":"The design decision","ru":"Выбор дизайн-решения"},
        "demo_desc":{"en":"The sample client needs a portfolio website with a clear contact action. Switch concepts without changing the underlying scenario.", "ru":"Условному клиенту нужен сайт-портфолио с понятным контактом. Переключайте концепции без изменения исходного сценария."},
        "benefits":[
            ({"en":"A — Editorial","ru":"A — Editorial"},{"en":"Expressive type, asymmetric composition, warm editorial accents.","ru":"Выразительная типографика, асимметрия, тёплые акценты."}),
            ({"en":"B — Minimal","ru":"B — Minimal"},{"en":"Whitespace, restrained imagery and precise hierarchy.","ru":"Воздух, сдержанные образы и точная иерархия."}),
            ({"en":"C — Digital","ru":"C — Digital"},{"en":"Dark surface, modular grid and high-contrast accent.","ru":"Тёмная поверхность, модульная сетка и контрастный акцент."})
        ],
        "modules":[
            ("DesignLab",{"en":"Maintains alternative compositions and the exact selected design revision.","ru":"Ведёт альтернативные композиции и конкретную выбранную редакцию."}),
            ("Style Atlas",{"en":"Curates visual references, design patterns and their provenance.","ru":"Каталогизирует визуальные референсы, паттерны и их происхождение."}),
            ("SiteZavod",{"en":"Produces a site using approved content, recipe and components.","ru":"Собирает сайт из утверждённого контента, рецепта и компонентов."}),
            ("DocProve",{"en":"Records the brief, approval and visual acceptance evidence.","ru":"Фиксирует бриф, согласование и доказательства визуальной приёмки."})
        ],
        "flow":{"en":["Single scenario","A / B / C","Select a revision","Implement"],"ru":["Единый сценарий","A / B / C","Выбор редакции","Реализация"]},
        "evidence":{"en":"Service A02 — three design concepts. All three are original interactive samples of the same brief.", "ru":"Услуга A02 — три варианта дизайна. Все три — оригинальные интерактивные образцы одного брифа."}
    },
    "healthcare": {
        "name":{"en":"Healthcare","ru":"Медицина"}, "theme":"healthcare","image":"healthcare.webp",
        "alt":{"en":"Friendly clinician in a light modern consultation room", "ru":"Врач в светлом современном кабинете"},
        "eyebrow":{"en":"PATIENT EXPERIENCE / DEMO", "ru":"ПУТЬ ПАЦИЕНТА / ДЕМО"},
        "title":{"en":"Care starts with\na simple step.", "ru":"Забота начинается\nс простого шага."},
        "desc":{"en":"A clear digital patient journey: discover services, choose an appointment and preview the confirmation.", "ru":"Понятный цифровой путь пациента: выбрать услугу, время и посмотреть подтверждение записи."},
        "cta":{"en":"Find an appointment", "ru":"Выбрать время"},
        "demo_title":{"en":"Book a demo appointment", "ru":"Демонстрационная запись"},
        "demo_desc":{"en":"All schedules and clinician labels are synthetic. No patient information is collected and no appointment is made.", "ru":"Расписание и обозначения специалистов тестовые. Данные пациентов не собираются, реальная запись не создаётся."},
        "benefits":[
            ({"en":"Service selection","ru":"Выбор услуги"},{"en":"Separate specialty, service and provider context.","ru":"Отдельный контекст специальности, услуги и специалиста."}),
            ({"en":"Time availability","ru":"Доступное время"},{"en":"Transparent schedule for appointments, with clear unavailable slots.","ru":"Понятное расписание с обозначением недоступного времени."}),
            ({"en":"Patient confirmation","ru":"Подтверждение записи"},{"en":"A predictable booking summary and next step.","ru":"Предсказуемое подтверждение и следующий шаг."})
        ],
        "modules":[
            ("SlotWidget · Clinic",{"en":"Owns the appointment scenario, services and medical scheduling.","ru":"Предметный владелец маршрута записи, услуг и медицинского расписания."}),
            ("CRM360",{"en":"Projects approved customer and interaction events into the client history.","ru":"Отражает разрешённые события клиента и взаимодействия в истории."}),
            ("Consultant 2",{"en":"Guides the user to the existing booking workflow without substituting medical advice.","ru":"Сопровождает пользователя в действующем сценарии записи, не заменяя медицинскую консультацию."}),
            ("Platform Control",{"en":"Provides scoped access, identity and role boundaries for customer and staff.","ru":"Обеспечивает контекст доступа, идентификацию и границы ролей клиента и сотрудника."})
        ],
        "flow":{"en":["Service","Provider","Slot","Confirmation"],"ru":["Услуга","Специалист","Время","Подтверждение"]},
        "evidence":{"en":"Public synthetic interface preview. It is not a real medical service, diagnosis, or live booking endpoint.","ru":"Публичный тестовый интерфейс. Не является медицинской услугой, диагностикой или действующей записью."}
    },
    "beauty": {
        "name":{"en":"Beauty & Wellness","ru":"Красота и уход"}, "theme":"beauty","image":"beauty.webp",
        "alt":{"en":"Editorial beauty portrait in warm, natural studio light","ru":"Портрет в бьюти-студии при естественном тёплом освещении"},
        "eyebrow":{"en":"BEAUTY EXPERIENCE / DEMO","ru":"BEAUTY EXPERIENCE / ДЕМО"},
        "title":{"en":"Time for\nyourself.", "ru":"Время\nдля себя."},
        "desc":{"en":"A thoughtful booking experience: services, specialists, availability and an elegant confirmation in one journey.", "ru":"Продуманная запись: услуги, специалисты, доступное время и элегантное подтверждение в одном сценарии."},
        "cta":{"en":"Explore services","ru":"Выбрать услугу"},
        "demo_title":{"en":"Make time for you.","ru":"Выберите своё время."},
        "demo_desc":{"en":"Select a service, specialist and time. Prices are illustrative test fixtures, not live quotes or conversions.", "ru":"Выберите услугу, специалиста и время. Цены тестовые, не являются офертой или конвертацией по текущему курсу."},
        "benefits":[
            ({"en":"Service menu","ru":"Каталог услуг"},{"en":"An expressive, easy-to-navigate service menu.","ru":"Выразительный каталог с удобной навигацией."}),
            ({"en":"Personal choice","ru":"Личный выбор"},{"en":"Choose a specialist and time independently.","ru":"Выбирайте специалиста и время независимо."}),
            ({"en":"Repeat visit","ru":"Повторный визит"},{"en":"A consistent journey suitable for repeat bookings and consent-based promotions.","ru":"Единый путь повторных записей и акций при наличии согласия."})
        ],
        "modules":[
            ("SlotWidget · Beauty",{"en":"Owns salon services, scheduling and booking lifecycle.","ru":"Владеет услугами салона, расписанием и жизненным циклом записи."}),
            ("CRM360",{"en":"Supports client interactions and repeat-visit history within authorized access.","ru":"Поддерживает взаимодействия и историю визитов в пределах доступа."}),
            ("PromoCalendar",{"en":"Manages campaign planning and consent-based customer engagement.","ru":"Управляет кампаниями и взаимодействием при разрешённом согласии."}),
            ("Payment",{"en":"Defines the separate payment integration boundary; no real charge in this demo.","ru":"Определяет отдельную границу платёжной интеграции; списаний в демо нет."})
        ],
        "flow":{"en":["Service","Specialist","Time","Visit preview"],"ru":["Услуга","Специалист","Время","Предпросмотр визита"]},
        "evidence":{"en":"Synthetic salon booking preview. No real appointment, payment, promotion or customer data is created.","ru":"Тестовый предпросмотр записи в салон. Не создаёт реальные визиты, платежи, акции и данные клиентов."}
    },
    "real-estate": {
        "name":{"en":"Real Estate","ru":"Недвижимость"}, "theme":"estate","image":"realestate.webp",
        "alt":{"en":"Contemporary hillside villa at dusk, generated illustrative architecture","ru":"Современная вилла на склоне в сумерках, иллюстрация"},
        "eyebrow":{"en":"PROPERTY EXPERIENCE / DEMO","ru":"PROPERTY EXPERIENCE / ДЕМО"},
        "title":{"en":"Find a place\nthat feels right.", "ru":"Найдите место,\nкоторое подходит."},
        "desc":{"en":"A property journey built around discovery, clear filters and the next step: requesting a viewing.", "ru":"Путь выбора недвижимости: поиск, понятные фильтры и следующий шаг — запрос на просмотр."},
        "cta":{"en":"Explore properties","ru":"Посмотреть объекты"},
        "demo_title":{"en":"Explore two sample listings","ru":"Два тестовых объекта"},
        "demo_desc":{"en":"Filter synthetic listings and prepare a viewing request. Images and prices are illustrative; no real properties are offered.", "ru":"Отфильтруйте тестовые объекты и подготовьте запрос на просмотр. Изображения и цены условные; реальные объекты не предлагаются."},
        "benefits":[
            ({"en":"Discover","ru":"Поиск"},{"en":"Property cards with relevant type, area and price filters.","ru":"Карточки объектов с фильтрами типа, площади и цены."}),
            ({"en":"Compare","ru":"Сравнение"},{"en":"Consistent facts without a cluttered interface.","ru":"Сопоставимые параметры без перегруженного интерфейса."}),
            ({"en":"Request a viewing","ru":"Запрос просмотра"},{"en":"A structured next action for a chosen listing.","ru":"Структурированное следующее действие по выбранному объекту."})
        ],
        "modules":[
            ("SlotWidget · Property",{"en":"Owns the property service, listing context and viewing workflow.","ru":"Предметный владелец контекста объекта и сценария просмотра."}),
            ("CRM360",{"en":"Connects a permitted viewing inquiry with the corresponding client history.","ru":"Связывает разрешённый запрос просмотра с историей клиента."}),
            ("Public Map",{"en":"Supports structured discovery and navigation to a property/service card in the platform.","ru":"Поддерживает поиск и переход к карточке объекта или услуги на платформе."}),
            ("SiteZavod",{"en":"Provides the visitor-facing presentation and connects it to the relevant service scenario.","ru":"Создаёт посетительское представление и связывает его с нужным сценарием услуги."})
        ],
        "flow":{"en":["Filter","Listing","Viewing request","Confirmation"],"ru":["Фильтр","Объект","Запрос просмотра","Подтверждение"]},
        "evidence":{"en":"Synthetic listings TEST 1 / TEST 2. Images are generated. No listing, availability or price represents a real offer.","ru":"Тестовые объекты TEST 1 / TEST 2. Изображения сгенерированы. Ни один объект, доступность или цена не является реальным предложением."}
    }
}

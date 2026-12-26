# Bilingual lead-generation tools with no new prices, automatic messaging or mandatory lead capture.
bundles=[
('launch',['Business Launch','Business Launch'],['For new businesses: get a recognisable brand, a website and a clear written plan for improving Google visibility.','Для нового бізнесу: отримаєте впізнаваний бренд, сайт і зрозумілий письмовий план покращення видимості в Google.'],[('branding',1),('web-design',1),('local-seo',0)]),
('growth',['Business Growth','Business Growth'],['For established businesses: get a new website and local search improvements, then regular social content each month.','Для чинного бізнесу: створимо сайт, покращимо сторінки для локального пошуку та регулярно готуватимемо контент для соцмереж.'],[('web-design',1),('local-seo',1),('social-media-management',1)]),
('premium',['Business Premium','Business Premium'],['For businesses ready for a full brand, larger website, a 90-day plan and ongoing monthly search and social media work.','Для бізнесу, якому потрібні повний візуальний стиль, більший сайт, план на 90 днів та щомісячна робота з пошуком і соцмережами.'],[('branding',2),('web-design',2),('marketing-strategy',1),('local-seo',1),('local-seo',2),('social-media-management',2)])
]
def bundle_parts(bundle):
    return [(next(s for s in services if s['slug']==slug),idx) for slug,idx in bundle[3]]
def bundle_totals(bundle):
    once=month=0
    for s,i in bundle_parts(bundle):
        p=s['packages'][i]; price=round(p['base']*.8,2)
        if p.get('monthly',s.get('monthly',False)):month+=price
        else:once+=price
    return once,month
def pounds(n):
    return ('£'+format(n,',.2f')).rstrip('0').rstrip('.') if n%1 else '£'+format(int(n),',')
def bundle_messages(lang,bundle):
    t=lambda a,b:trans(a,b)[lang]
    sub=t('Business package enquiry','Запит щодо бізнес-пакета')+' — '+bundle[1][lang]
    once,month=bundle_totals(bundle)
    body=enquiry(lang)+f'\n{bundle[1][lang]}\n'+t('One-off estimate: ','Разова оцінка: ')+pounds(once)+'\n'+t('Monthly estimate: ','Щомісячна оцінка: ')+pounds(month)+'\n'+t('Please confirm the scope and final price.','Підтвердьте, будь ласка, обсяг та остаточну ціну.')
    return 'https://wa.me/'+PHONE+'?text='+urllib.parse.quote(body,safe=''),'mailto:'+EMAIL+'?'+urllib.parse.urlencode({'subject':sub,'body':body},quote_via=urllib.parse.quote)
def bundle_cards(lang):
    t=lambda a,b:trans(a,b)[lang]
    cards=[]
    for b in bundles:
        once,month=bundle_totals(b)
        w,m=bundle_messages(lang,b)
        parts=[]
        for s,i in bundle_parts(b):
            p=s['packages'][i];mon=p.get('monthly',s.get('monthly',False))
            parts.append(f'<li><a class="textlink" href="{path(lang,s["slug"])}">{esc(s["name"][lang])}</a> · {esc(p["name"])} <span class="gold">({money(p["base"])}{t("/mo","/міс.") if mon else ""})</span><p class="bundle-scope">{esc(package_plain(s,p,lang))}</p></li>')
        cards.append(f'<article class="package bundle-card"><h3>{b[1][lang]}</h3><p>{b[2][lang]}</p><div class="bundle-price"><strong>{pounds(once)}</strong><span>{t("one-off estimate","разова оцінка")}</span></div><div class="bundle-price monthly"><strong>{pounds(month)}</strong><span>{t("estimated monthly","орієнтовно щомісяця")}</span></div><ul class="checks">{"".join(parts)}</ul><div class="actions">{btn("WhatsApp",w)}{btn("Email",m,True)}</div></article>')
    return '<div class="package-grid bundle-grid">'+''.join(cards)+'</div><p class="pricing-note">'+t('Totals are the sum of current introductory service rates, with no additional bundle discount. Final scope, any overlap, applicable taxes and recurring commitments are agreed in writing before work starts.','Підсумки — сума чинних стартових тарифів без додаткової знижки на пакет. Остаточний обсяг, можливі дублювання, податки та регулярні зобов’язання погоджуються письмово до початку роботи.')+'</p>'
def bundle_compare(lang):
    t=lambda a,b:trans(a,b)[lang]
    rows=[]
    for slug in ['branding','web-design','local-seo','social-media-management','marketing-strategy']:
        s=next(x for x in services if x['slug']==slug)
        cells=[]
        for b in bundles:
            packages=[]
            for ss,i in bundle_parts(b):
                if ss['slug']==slug:
                    p=ss['packages'][i]
                    packages.append(esc(p['name'])+(' ('+t('monthly','щомісяця')+')' if p.get('monthly',ss.get('monthly',False)) else ''))
            cells.append('<td>'+('<br>'.join(packages) if packages else '—')+'</td>')
        rows.append(f'<tr><th scope="row">{s["name"][lang]}</th>{"".join(cells)}</tr>')
    for label,i in [(t('One-off estimate','Разова оцінка'),0),(t('Monthly estimate','Щомісячна оцінка'),1)]:
        rows.append(f'<tr><th scope="row">{label}</th>'+''.join(f'<td class="gold"><strong>{pounds(bundle_totals(b)[i])}</strong></td>' for b in bundles)+'</tr>')
    return f'<div class="comparison-wrap" tabindex="0" role="region" aria-label="{t("Business package comparison","Порівняння бізнес-пакетів")}"><table class="comparison"><caption>{t("Included service packages and estimated costs","Включені послуги та орієнтовна вартість")}</caption><thead><tr><th scope="col">{t("Service","Послуга")}</th>{"".join(f"<th scope='col'>{b[1][lang]}</th>" for b in bundles)}</tr></thead><tbody>{"".join(rows)}</tbody></table></div>'
def brief(lang):
    t=lambda a,b:trans(a,b)[lang]
    def field(key,label,opt=False,kind='input',length=160):
        label=label+(' '+t('(optional)','(необов’язково)') if opt else '')
        required='' if opt else ' required'
        attrs=f'name="{key}" maxlength="{length}"{required} data-brief-label="{esc(label)}"'
        element=f'<textarea {attrs} rows="3"></textarea>' if kind=='textarea' else f'<input {attrs}>'
        return f'<label>{esc(label)}{element}</label>'
    return f'''<form class="lead-form" data-brief data-kind="{t("New client brief","Анкета нового клієнта")}" data-wa="{esc(wa(lang).split("?")[0])}" data-mail="{esc(mail(lang).split("?")[0])}">
    <div class="form-grid">{field('name',t('Your name','Ваше ім’я'))}{field('business',t('Business name','Назва бізнесу'))}{field('industry',t('Industry or service','Галузь або послуга'))}{field('website',t('Current website or social profile','Ваш сайт або соцмережа'),True)}{field('audience',t('Ideal customers and location','Цільові клієнти та район'))}{field('competitors',t('Competitors or examples you like','Конкуренти або приклади, що подобаються'),True)}{field('budget',t('Budget or range in GBP','Бюджет або діапазон у фунтах'),True)}{field('timing',t('Preferred deadline','Бажаний термін'),True)}</div>
    {field('problems',t('Current challenges','Поточні проблеми'),False,'textarea',360)}{field('goals',t('Desired result','Бажаний результат'),False,'textarea',360)}{field('needs',t('Services you are interested in','Послуги, які вас цікавлять'),True,'textarea',180)}
    <p class="pricing-note">{t("Your answers stay in the form until you choose a channel. A draft opens in WhatsApp or email for you to send. Please do not include passwords, payment card or sensitive personal data.","Відповіді залишаються у формі, поки ви не оберете канал. Відкриється чернетка у WhatsApp або пошті, яку ви надсилаєте самостійно. Не вводьте паролі, банківські картки або чутливі персональні дані.")} <a class="textlink" href="{path(lang,'privacy')}">{t("Privacy Policy","Політика конфіденційності")}</a></p>
    <div class="actions"><button type="submit" name="channel" value="wa" class="button">WhatsApp</button><button type="submit" name="channel" value="email" class="button secondary">Email</button></div></form>'''
quiz_questions=[
('web-design',['My website clearly explains what I offer and how to enquire.','Мій сайт зрозуміло пояснює послуги та спосіб звернення.'],['Improve the mobile site, service descriptions and enquiry route.','Покращте мобільний сайт, описи послуг та шлях до заявки.']),
('local-seo',['Customers can find my business for relevant searches in the areas I serve.','Клієнти знаходять мій бізнес за релевантними запитами у моїх районах.'],['Review indexing, local service pages and search visibility.','Перевірте індексування, локальні сторінки й видимість у пошуку.']),
('social-media-management',['I publish consistent, purposeful social content for my audience.','Я регулярно публікую змістовний контент для своєї аудиторії.'],['Plan content around customer questions and track enquiry actions.','Плануйте контент на основі запитань клієнтів і відстежуйте шлях до заявки.']),
('branding',['My brand looks and sounds consistent across my channels.','Мій бренд виглядає та звучить узгоджено в різних каналах.'],['Review visual identity, messaging and the presentation of services.','Перевірте візуальний стиль, повідомлення та презентацію послуг.']),
('market-research',['I understand my ideal customers and relevant competitors.','Я розумію свою цільову аудиторію та конкурентів.'],['Research comparable offers and clarify whom you want to attract.','Дослідіть схожі пропозиції та уточніть цільових клієнтів.']),
('marketing-strategy',['I have clear marketing goals and measure actual enquiries.','У мене є маркетингові цілі, і я вимірюю реальні заявки.'],['Set a practical marketing plan and meaningful metrics.','Сформуйте практичний маркетинговий план та показники.'])]
def quiz(lang):
    t=lambda a,b:trans(a,b)[lang]
    parts=[]
    for i,q in enumerate(quiz_questions,1):
        service=next(s for s in services if s['slug']==q[0])
        options=''.join(f'<label class="choice"><input type="radio" name="q{i}" value="{v}" required>{text}</label>' for v,text in [('yes',t('Yes','Так')),('partial',t('Partly / unsure','Частково / не впевнені')),('no',t('No','Ні'))])
        parts.append(f'<fieldset data-question data-service="{esc(service["name"][lang])}" data-advice="{esc(q[2][lang])}" data-link="{path(lang,q[0])}"><legend>{i}. {q[1][lang]}</legend><div class="choices">{options}</div></fieldset>')
    return f'''<form class="lead-form check-form" data-business-check data-wa="{esc(wa(lang).split("?")[0])}" data-mail="{esc(mail(lang).split("?")[0])}">{"".join(parts)}
    <p class="pricing-note">{t("This is a self-assessment, not a professional audit or prediction of business results. Answers are processed in your browser and not saved by the website.","Це самооцінка, а не професійний аудит чи прогноз результатів бізнесу. Відповіді обробляються у браузері й не зберігаються сайтом.")}</p>
    <button type="submit" class="button">{t("See my results","Показати результат")}</button>
    <div class="check-result" data-result hidden tabindex="-1"><h2 data-result-title></h2><p data-result-score class="result-score" role="status"></p><progress max="100" value="0" data-progress aria-label="{t("Self-assessment score","Бал самооцінки")}"></progress><p data-summary></p><div data-recommendations class="recommendations"></div><div class="actions"><button type="button" class="button" data-share="wa">WhatsApp</button><button type="button" class="button secondary" data-share="email">Email</button><a class="textlink" href="{path(lang,"free-audit")}">{t("Request a free mini audit","Замовити експрес-аудит")}</a></div></div>
    </form>'''
faq_items=[
(['What do SEO and social media management mean?','Що таке SEO та ведення соцмереж?'],['SEO means improving your website so search engines can understand it and customers can find relevant services. Social media management means planning, creating and publishing content on your business profiles. Neither guarantees sales.','SEO — це покращення сайту, щоб пошукові системи розуміли його, а клієнти могли знайти потрібні послуги. Ведення соцмереж — це планування, створення та публікація контенту на бізнес-сторінках. Продажі не гарантуються.'],'services'),
(['Do packages include paid advertising?','Чи включають пакети платну рекламу?'],['The stated packages focus on website development, organic search, content and strategy. Paid ad budgets and advertising management are not included unless agreed in a separate written scope.','Пакети орієнтовані на сайти, органічний пошук, контент і стратегію. Бюджет платної реклами та її ведення не входять, якщо це не погоджено окремо письмово.'],'business-packages'),
(['How long does a website take?','Скільки часу займає створення сайту?'],['Timing depends on the number of pages, content, integrations and approval. Each service page describes an indicative timeline; the project schedule is confirmed in writing.','Термін залежить від кількості сторінок, контенту, інтеграцій та погодження. Орієнтовні строки вказані на сторінці послуги, а графік підтверджується письмово.'],'web-design'),
(['Can I pay in stages?','Чи можна оплачувати роботу частинами?'],['We can discuss a suitable payment schedule before work starts. Any deposit, milestones and cancellation arrangements will be specified in your written agreement.','Можемо обговорити зручний графік оплати до початку роботи. Депозит, етапи та умови скасування визначаються письмовою угодою.'],'terms'),
(['Who owns the finished website?','Кому належатиме готовий сайт?'],['Ownership, licences, hosting and handover are agreed in your project contract. Third-party tools, fonts, assets and subscriptions are subject to their individual terms.','Права, ліцензії, хостинг та передача визначаються договором. Сторонні інструменти, шрифти, матеріали й підписки мають власні умови.'],'terms'),
(['Can I request SEO without a new website?','Чи можна замовити SEO без нового сайту?'],['Yes. We can assess your existing website and recommend a defined SEO scope, subject to access and feasibility.','Так. Можемо оцінити чинний сайт та запропонувати обсяг SEO з урахуванням доступу й можливостей.'],'local-seo'),
(['Do you work with Ukrainian entrepreneurs?','Чи працюєте ви з українськими підприємцями?'],['Yes. Work can be discussed in English or Ukrainian, and we can plan a single-language or bilingual online presence according to your market.','Так. Співпрацю обговорюємо англійською або українською. Можемо спланувати одномовну або двомовну онлайн-присутність.'],'ukrainian-businesses'),
(['Do you offer support after launch?','Чи пропонуєте підтримку після запуску?'],['Ongoing SEO, social media and project support are available where agreed. The scope, recurring fee and response arrangements are confirmed separately.','Можливі SEO, ведення соцмереж і підтримка проєкту за домовленістю. Обсяг, регулярна плата та порядок звернення погоджуються окремо.'],'services'),
(['Can you guarantee Google rankings or more sales?','Чи гарантуєте позиції в Google або продажі?'],['No. We agree specific work and reporting measures, but outcomes depend on competition, platform changes, demand and other factors.','Ні. Погоджуємо конкретні роботи та показники звітності, але результат залежить від конкуренції, змін платформ, попиту й інших чинників.'],'local-seo'),
(['Is the initial consultation really free?','Чи справді первинна консультація безкоштовна?'],['Yes. An initial discussion or mini review is free and has no obligation to buy. A detailed audit or professional strategy is a separate paid service.','Так. Первинна розмова або експрес-оцінка безкоштовна й не зобов’язує купувати. Повноцінний аудит чи стратегія є окремою платною послугою.'],'consultation')
]
def faq_block(lang,limit=None):
    return '<div class="faqs">'+''.join(f'<details><summary>{q[lang]}</summary><p>{a[lang]} <a class="textlink" href="{path(lang,p)}">{trans("Find out more","Детальніше")[lang]}</a></p></details>' for q,a,p in faq_items[:limit])+'</div>'
def conversion_links(lang):
    t=lambda a,b:trans(a,b)[lang]
    links=[
('business-check',t('Check your digital presence','Перевірте онлайн-присутність'),t('Six questions and tailored next steps.','Шість запитань і практичні наступні кроки.')),
('business-packages',t('Compare business packages','Порівняйте бізнес-пакети'),t('See one-off and monthly estimates.','Разові та щомісячні оцінки.')),
('client-brief',t('Prepare your project brief','Заповніть анкету проєкту'),t('Tell us what your business needs.','Розкажіть, що потрібно вашому бізнесу.')),
('free-guide',t('Download the free guide','Завантажте посібник'),t('Ten reasons your website may not generate enquiries.','Десять причин браку онлайн-заявок.'))]
    return '<div class="growth-grid">'+''.join(f'<a class="service-card" href="{path(lang,slug)}"><h3>{title}</h3><p>{desc}</p><span class="gold">{t("Explore","Переглянути")}</span></a>' for slug,title,desc in links)+'</div>'
def conversion_pages(lang):
    t=lambda a,b:trans(a,b)[lang]
    def page(slug,title,desc,body):
        save(lang,slug,title+' | MM Digital Studio',desc,pagehero(lang,slug,title,desc)+f'<section class="section"><div class="wrap">{body}</div></section>')
    page('client-brief',t('New Client Brief','Анкета нового клієнта'),t('Prepare your project requirements, audience, budget and goals before our initial conversation.','Підготуйте вимоги до проєкту, аудиторію, бюджет та цілі перед первинною розмовою.'),brief(lang))
    page('business-check',t('Digital Business Check','Цифрова самооцінка бізнесу'),t('Answer six questions about your online presence and receive practical recommendations.','Дайте відповіді на шість запитань про онлайн-присутність і отримайте практичні рекомендації.'),quiz(lang))
    page('business-packages',t('Business Marketing Packages','Комплексні маркетингові пакети'),t('Compare integrated business launch, growth and premium marketing packages, with separate one-off and monthly estimates.','Порівняйте комплексні бізнес-пакети для запуску та розвитку з окремими разовими та щомісячними оцінками.'),f'<p><a class="textlink" href="#compare-packages">{t("Jump to package comparison","Перейти до порівняння пакетів")}</a></p>'+bundle_cards(lang)+f'<h2 class="comparison-title" id="compare-packages">{t("Compare packages","Порівняння пакетів")}</h2>'+bundle_compare(lang)+'<div class="actions">'+btn(t('Build an individual package','Створити індивідуальний пакет'),path(lang,'calculator'),True)+btn(t('Prepare your brief','Заповнити анкету'),path(lang,'client-brief'))+'</div>')
    page('faq',t('Frequently Asked Questions','Поширені запитання'),t('Find answers about project timelines, pricing, website ownership, SEO, support and how to start.','Відповіді про строки, ціни, права на сайт, SEO, підтримку та початок співпраці.'),faq_block(lang))
    guide='/assets/guides/digital-business-guide-'+('uk' if lang else 'en')+'.pdf'
    page('free-guide',t('Free Guide: 10 Reasons Your Business May Not Get Clients Online','Безкоштовний посібник: 10 причин браку клієнтів онлайн'),t('Download a practical digital marketing guide with ten common issues and suggested next steps.','Завантажте практичний маркетинговий посібник із десятьма поширеними проблемами та наступними кроками.'),f'<div class="guide-panel"><img src="/assets/logo.webp" width="1000" height="1000" loading="lazy" alt="MM Digital Studio"><div><h2>{t("Take the first step towards better online visibility","Зробіть перший крок до кращої онлайн-видимості")}</h2><p>{t("A free four-page PDF covering website clarity, local search, social media, trust and measurement. No sign-up is required.","Безкоштовний PDF на чотири сторінки: сайт, локальний пошук, соцмережі, довіра та аналітика. Реєстрація не потрібна.")}</p><div class="actions"><a class="button" href="{guide}" download>{t("Download free PDF","Завантажити PDF")}</a>{btn(t("Discuss a free mini audit","Обговорити експрес-аудит"),path(lang,"free-audit"),True)}</div></div></div>')

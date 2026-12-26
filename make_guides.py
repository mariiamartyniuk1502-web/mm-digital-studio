from pathlib import Path
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import Paragraph
from reportlab.lib.utils import ImageReader
from xml.sax.saxutils import escape
import re, urllib.parse
root=Path('../website/assets')
out=root/'guides';out.mkdir(exist_ok=True)
pdfmetrics.registerFont(TTFont('Montserrat',str(root/'montserrat.ttf')))
pdfmetrics.registerFont(TTFont('MontserratBold',str(root/'montserrat-bold.ttf')))
brand_source=Path('build.py').read_text()
phone=re.search(r"PHONE='([^']+)'",brand_source).group(1)
email=re.search(r"EMAIL='([^']+)'",brand_source).group(1)
INK='#171614';CREAM='#F8F4EA';GOLD='#A68046';LIGHT='#DFC18B';MUTED='#5F5547'
issues=[
('Your offer is unclear','Незрозуміла пропозиція','A visitor should understand what you do, who it is for and the next step within the first screen. Ask someone unfamiliar with your business to explain your offer.','Відвідувач має зрозуміти, що ви пропонуєте, для кого й який наступний крок, з першого екрана. Попросіть людину, яка не знає ваш бізнес, пояснити пропозицію.','Rewrite the main heading in plain language and add one clear enquiry button.','Перепишіть головний заголовок простою мовою та додайте одну зрозумілу кнопку заявки.'),
('Mobile friction blocks enquiries','Мобільний сайт заважає звернутися','Open your site on a phone and try to find prices, book or send an enquiry. Watch for slow images, tiny buttons and horizontal scrolling.','Відкрийте сайт на телефоні й спробуйте знайти ціни, записатися або надіслати заявку. Перевірте повільні зображення, дрібні кнопки та горизонтальну прокрутку.','Simplify the mobile navigation and test every booking and contact link.','Спростіть мобільну навігацію та перевірте всі посилання запису й контакту.'),
('Customers cannot find you in search','Клієнти не знаходять вас у пошуку','Check which pages receive search impressions and whether their headings reflect the services people actually need. A website alone does not guarantee visibility.','Перевірте, які сторінки отримують покази та чи відображають заголовки потрібні клієнтам послуги. Сам сайт не гарантує видимості.','Create one useful page per core service and verify indexing in Search Console after launch.','Створіть корисну сторінку для кожної основної послуги й перевірте індексування після запуску.'),
('Your local information is inconsistent','Локальна інформація неузгоджена','Compare service names, actual areas served and booking information on your website and public profiles. Do not claim offices that do not exist.','Порівняйте назви послуг, реальні райони роботи й запис на сайті та в публічних профілях. Не вигадуйте офісів.','Update your real service area and keep your owned listings accurate.','Оновіть реальний район роботи й підтримуйте актуальність власних профілів.'),
('There is not enough evidence of trust','Бракує підтверджень довіри','A new visitor may need examples, an explanation of your process and genuine feedback before contacting you. Do not invent testimonials or performance results.','Новому відвідувачу можуть знадобитися приклади, пояснення процесу та справжні відгуки перед зверненням. Не вигадуйте відгуків або показників.','Publish a permitted case study with the task, delivered work and evidenced outcome.','Опублікуйте погоджений кейс із завданням, виконаною роботою та підтвердженим результатом.'),
('Social content lacks purpose','Контент у соцмережах без мети','If every post simply promotes your service, your audience may not learn why it matters. Look at which topics actually start conversations.','Якщо кожен допис лише рекламує послугу, аудиторія може не зрозуміти її користь. Перевірте, які теми справді починають розмови.','Plan content around customer questions, examples and a relevant next step.','Плануйте контент навколо запитань клієнтів, прикладів та доречного наступного кроку.'),
('Your brand feels inconsistent','Бренд виглядає неузгоджено','Different logos, visual styles and messages can make it harder to recognise your business across channels.','Різні логотипи, візуальні стилі й повідомлення можуть ускладнити впізнавання бізнесу в різних каналах.','Use a consistent palette, typography and tone, with authentic project or team imagery.','Використовуйте єдині кольори, шрифти й тон спілкування та справжні фото робіт або команди.'),
('The enquiry path is too complicated','Занадто складний шлях до заявки','Try the contact journey as a new customer, including messages and forms. Make sure visitors know what happens after they enquire.','Пройдіть шлях контакту як новий клієнт, зокрема повідомлення та форми. Відвідувач має знати, що станеться після звернення.','Remove unnecessary fields and provide a clear WhatsApp or email option.','Приберіть зайві поля та надайте зрозумілий варіант WhatsApp або email.'),
('You measure attention, not results','Вимірюєте увагу, а не результат','Likes and visits are useful signals, but not necessarily qualified enquiries or completed projects. Keep the stages separate.','Лайки й відвідування є сигналами, але не обов’язково якісними заявками чи завершеними проєктами. Розрізняйте ці етапи.','Record enquiries, qualified prospects and agreed projects alongside traffic metrics.','Записуйте заявки, потенційних клієнтів і погоджені проєкти поруч із показниками трафіку.'),
('You have no consistent improvement plan','Немає послідовного плану покращень','Random changes make it difficult to see what helps. Start with the most important customer problem, then change one thing at a time.','Випадкові зміни ускладнюють розуміння користі. Почніть із найважливішої проблеми клієнтів, а потім змінюйте по одному елементу.','Choose three realistic priorities for the next month and review results before expanding scope.','Оберіть три реалістичні пріоритети на місяць і перевірте результати перед розширенням робіт.')]
W,H=A4
def block(c,text,x,top,width,size=11,leading=15,color=INK,font='Montserrat'):
    p=Paragraph(escape(text),ParagraphStyle('local',fontName=font,fontSize=size,leading=leading,textColor=colors.HexColor(color),spaceBefore=0,spaceAfter=0))
    _,height=p.wrap(width,999);p.drawOn(c,x,top-height);return top-height
def rect(c,x,y,w,h,color):
    c.setFillColor(colors.HexColor(color));c.rect(x,y,w,h,fill=1,stroke=0)
def line(c,x1,y,x2,color):
    c.setStrokeColor(colors.HexColor(color));c.setLineWidth(.7);c.line(x1,y,x2,y)
def footer(c,num,uk,dark=False):
    clr=LIGHT if dark else MUTED
    line(c,42,43,W-42,'#8D754F' if dark else '#C8B797')
    block(c,'MM DIGITAL STUDIO  •  Where creativity meets analytics',42,34,W-120,8,10,clr)
    block(c,f'{num} / 4',W-80,34,40,8,10,clr,'MontserratBold')
for uk in [False,True]:
    lang='uk' if uk else 'en'
    file=out/f'digital-business-guide-{lang}.pdf'
    c=canvas.Canvas(str(file),pagesize=A4,pageCompression=1)
    c.setTitle('10 причин браку клієнтів онлайн' if uk else '10 Reasons Your Business May Not Get Clients Online');c.setAuthor('MM Digital Studio')
    rect(c,0,0,W,H,'#090909')
    logo=ImageReader(str(root/'logo.webp'));size=270;c.drawImage(logo,(W-size)/2,H-size-43,width=size,height=size,mask='auto')
    block(c,'БЕЗКОШТОВНИЙ МАРКЕТИНГОВИЙ ПОСІБНИК' if uk else 'FREE DIGITAL MARKETING GUIDE',45,H-330,W-90,11,14,LIGHT,'MontserratBold')
    title='10 причин, чому бізнес може не отримувати клієнтів онлайн' if uk else '10 reasons your business may not get clients online'
    y=block(c,title,45,H-365,W-90,31 if uk else 34,39,CREAM,'MontserratBold')
    y=block(c,'Практичний список для малого бізнесу: що перевірити, що покращити та як вимірювати заявки.' if uk else 'A practical guide for small businesses: what to check, what to improve and how to measure enquiries.',45,y-21,W-90,14,21,'#E0D7C7')
    y=block(c,'Від першого кліку до реальної заявки.' if uk else 'From the first click to a real enquiry.',45,y-23,W-90,12,17,LIGHT)
    assert y>65
    footer(c,1,uk,True);c.showPage()
    groups=[(0,4,('Make your business easy to find','Зробіть бізнес доступним для пошуку')),(4,7,('Build confidence before the enquiry','Побудуйте довіру перед заявкою')),(7,10,('Turn interest into enquiries','Перетворіть інтерес на заявки'))]
    for page,(start,end,heading) in enumerate(groups,2):
        rect(c,0,0,W,H,CREAM);rect(c,0,H-119,W,119,'#11100E')
        block(c,'MM DIGITAL STUDIO',42,H-32,W-84,10,13,LIGHT,'MontserratBold')
        block(c,heading[1 if uk else 0],42,H-57,W-84,22,27,CREAM,'MontserratBold')
        y=H-145
        for idx in range(start,end):
            issue=issues[idx]
            block(c,f'{idx+1:02d}',42,y,34,17,20,GOLD,'MontserratBold')
            y=block(c,issue[1 if uk else 0],85,y,W-127,15,19,INK,'MontserratBold')
            y=block(c,issue[3 if uk else 2],85,y-9,W-127,10.5,15,MUTED)
            y=block(c,('Дія: ' if uk else 'Action: ')+issue[5 if uk else 4],85,y-6,W-127,10.5,15,INK,'MontserratBold')
            y-=18;line(c,85,y,W-42,'#D4C6AB');y-=18
        if page==4:
            y-=7
            if y<165: raise RuntimeError(f'Final CTA insufficient room: {y}')
            rect(c,42,y-98,W-84,98,'#17130E')
            top=block(c,'Потрібна допомога з пріоритетами?' if uk else 'Need help choosing your priorities?',55,y-13,W-110,14,18,LIGHT,'MontserratBold')
            block(c,'Запросіть безкоштовний експрес-аудит. Це початкова оцінка, а не гарантія результату.' if uk else 'Request a free mini audit: an initial review, not a guarantee of results.',55,top-6,W-110,10,14,CREAM)
            yb=y-86
            msg='Вітаю, Маріє! Мене цікавить співпраця з MM Digital Studio. Я прочитав(ла) посібник і хочу обговорити експрес-аудит.' if uk else 'Hi Mariia! I am interested in working with MM Digital Studio. I have read the guide and would like to discuss a free mini audit.'
            for label,x,url in [('WhatsApp',55,'https://wa.me/'+phone+'?text='+urllib.parse.quote(msg,safe='')),('Email',190,'mailto:'+email+'?'+urllib.parse.urlencode({'subject':'MM Digital Studio — '+('експрес-аудит' if uk else 'mini audit'),'body':msg},quote_via=urllib.parse.quote))]:
                block(c,label,x,yb+13,110,11,14,LIGHT,'MontserratBold');c.linkURL(url,(x,yb-2,x+110,yb+17),relative=0)
            assert y-98>55
        elif page==3:
            block(c,'Порада: оберіть одну реалістичну зміну та перевірте, як вона впливає на шлях клієнта.' if uk else 'Tip: choose one practical improvement and check how it affects the customer journey.',85,y-5,W-127,11,15,GOLD,'MontserratBold')
        assert y>58,(lang,page,y)
        footer(c,page,uk);c.showPage()
    c.save()
    print(file, file.stat().st_size,'bytes')

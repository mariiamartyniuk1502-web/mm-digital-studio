"""Generate a private, editable keyword research register. No guessed search volumes."""
import csv
from pathlib import Path
groups=[
('web-design','Commercial','P1',
['web design Colindale','website designer North London','small business website design London','website redesign London','affordable business website London','landing page design London','mobile friendly website design London','website design for local businesses UK','website design and SEO London','business website packages London'],
['розробка сайтів Лондон','створення сайту для бізнесу Лондон','вебдизайнер Лондон','сайт для малого бізнесу Великобританія','створення лендінгу Лондон','редизайн сайту Лондон','вартість сайту для бізнесу Лондон','двомовний сайт для бізнесу']),
('local-seo','Commercial','P1',
['local SEO Colindale','local SEO services North London','SEO for small business London','local search optimisation London','Google Business Profile setup London','local SEO consultant London','organic SEO services London','local SEO packages London','local search visibility for service businesses','local SEO support London'],
['локальне SEO Лондон','SEO для малого бізнесу Лондон','просування сайту в Google Лондон','SEO оптимізація сайту Великобританія','локальне просування бізнесу Лондон','оптимізація Google Business Profile Лондон','SEO послуги українською UK','SEO супровід сайту Лондон']),
('social-media-management','Commercial','P1',
['social media management Colindale','social media manager North London','Instagram management London small business','Facebook page management London','social media content management London','monthly social media packages UK','social media marketing for local businesses','LinkedIn content management London','Instagram business marketing London','social media management prices London'],
['ведення соціальних мереж Лондон','ведення Instagram Лондон','SMM для малого бізнесу Великобританія','SMM українською Лондон','ведення бізнес сторінки Facebook Лондон','контент план Instagram для бізнесу','вартість ведення соцмереж Лондон','просування бізнесу в соцмережах UK']),
('branding','Commercial','P1',
['logo design Colindale','branding services North London','brand identity design London','small business branding UK','logo and brand package London','visual identity design London','brand refresh London','professional logo for small business'],
['створення логотипу Лондон','брендинг для бізнесу Лондон','фірмовий стиль Лондон','айдентика для малого бізнесу UK','дизайн логотипу українською','дизайн бренду Лондон']),
('marketing-strategy','Commercial','P1',
['marketing consultant North London','small business marketing strategy London','digital marketing strategy London','marketing plan for local business','marketing consultation London','business launch marketing plan UK','marketing roadmap for small business','marketing strategy and analytics London'],
['маркетингова стратегія Лондон','маркетолог для малого бізнесу Лондон','консультація маркетолога Лондон','маркетинговий план для бізнесу UK','стратегія запуску бізнесу Великобританія','аналіз маркетингу бізнесу Лондон']),
('market-research','Commercial','P2',
['market research North London','competitor analysis London','local market research London','small business market research UK','customer research London','competitive research for small businesses','marketing analytics consultant London'],
['аналіз конкурентів Лондон','дослідження ринку Великобританія','маркетингові дослідження Лондон','аналіз цільової аудиторії бізнесу','дослідження локального ринку UK','аналітика маркетингу Лондон']),
('content-design','Commercial','P2',
['social media content creation North London','graphic design Colindale','content design for small businesses London','Instagram content design London','Reels editing London','social media visual branding London','digital marketing materials London'],
['створення контенту Лондон','дизайн для Instagram Лондон','графічний дизайн Лондон','дизайн контенту для бізнесу UK','монтаж Reels Лондон','маркетингові матеріали для бізнесу']),
('digital-audit','Commercial','P1',
['website audit Colindale','digital marketing audit North London','SEO audit London small business','Instagram audit London','website performance review London','digital presence audit London','website conversion audit small business'],
['аудит сайту Лондон','SEO аудит сайту Лондон','аудит Instagram Лондон','аудит цифрового маркетингу UK','аналіз вебсайту для бізнесу','аудит онлайн присутності Лондон']),
('','Commercial','P1',
['digital marketing studio Colindale','digital marketing agency North London','digital marketing for small businesses North London','small business marketing studio London','website SEO and social media agency London','digital marketing studio NW9'],
['студія цифрового маркетингу Лондон','digital маркетинг для малого бізнесу Лондон','маркетингова студія Лондон','послуги цифрового маркетингу Великобританія']),
('areas','Commercial','P1',
['digital marketing North London','web design and SEO North London','marketing for local businesses North London','digital marketing services Barnet borough'],
['маркетинг Північний Лондон','просування малого бізнесу Північний Лондон','сайти та SEO Північний Лондон']),
('ukrainian-businesses','Commercial','P1',
['digital marketing for Ukrainian businesses UK','Ukrainian speaking marketing consultant London','Ukrainian web designer London','bilingual website design UK','English Ukrainian website design London','Ukrainian business marketing London'],
['маркетинг для українського бізнесу у Великій Британії','просування українського бізнесу в Лондоні','український маркетолог Лондон','маркетинг українською Великобританія','двомовний сайт англійською українською Лондон','розробка сайтів для українського бізнесу UK','локальне SEO для українців Лондон','ведення соцмереж українського бізнесу UK']),
('free-audit','Transactional','P1',
['free mini website audit London','free digital presence review London','free initial marketing review North London'],
['безкоштовний експрес аудит сайту Лондон','безкоштовна первинна оцінка маркетингу Лондон']),
('consultation','Transactional','P1',
['free initial marketing consultation London','digital marketing consultation North London'],
['безкоштовна первинна консультація маркетолога Лондон']),
('calculator','Transactional','P2',
['digital marketing package calculator','website and SEO package quote London','small business digital marketing package pricing'],
['калькулятор вартості маркетингових послуг','розрахунок пакета маркетингу Лондон']),
('industries/beauty-salons','Commercial','P1',
['web design for beauty salons London','hair salon website design London','marketing for nail salons London','SEO for hairdressers London','social media management for beauty salons','digital marketing for beauty businesses UK'],
['сайт для салону краси Лондон','маркетинг для майстрів манікюру UK','SEO для перукарні Лондон','просування салону краси Лондон']),
('industries/aesthetic-clinics','Commercial','P1',
['aesthetic clinic website design London','digital marketing for skin clinics UK','local SEO for aesthetic clinics London','website redesign for aesthetics clinic','digital marketing for cosmetic clinics London'],
['сайт для естетичної клініки Лондон','SEO для косметологічної клініки UK','маркетинг для косметологів Лондон']),
('industries/fitness','Commercial','P1',
['personal trainer website design London','marketing for personal trainers North London','social media for fitness coaches UK','branding for personal trainers London','fitness business website design London'],
['сайт для персонального тренера Лондон','маркетинг для фітнес тренера UK','просування персонального тренера Лондон']),
('industries/local-businesses','Commercial','P1',
['digital marketing for independent businesses London','website for local service businesses London','local business marketing services North London'],
['маркетинг локального бізнесу Лондон','сайт для локальних послуг Великобританія']),
('industries/independent-professionals','Commercial','P2',
['website design for consultants London','personal branding for independent professionals UK','marketing for self employed professionals London'],
['сайт для незалежного фахівця Лондон','персональний бренд для фахівця UK']),
('blog/website-not-bringing-customers','Informational','P2',
['why is my website not generating leads','how to get more enquiries from website','why website has traffic but no enquiries'],
['чому сайт не приносить клієнтів','як отримувати заявки через сайт']),
('blog/website-cost-london','Informational','P1',
['how much does a website cost in London','small business website cost UK','landing page cost London','business website pricing London'],
['скільки коштує сайт у Лондоні','ціна сайту для бізнесу UK']),
('blog/beauty-salon-clients','Informational','P2',
['how to attract more beauty salon clients','how to market a hair salon London','how to get more beauty bookings'],
['як залучити клієнтів у салон краси','як збільшити запис на манікюр Лондон']),
('blog/local-seo-small-business','Informational','P1',
['local SEO tips for small businesses London','how to improve Google visibility local business','local search marketing for small businesses'],
['як покращити локальне SEO бізнесу','як з’явитися в Google локальний бізнес']),
('blog/instagram-vs-website','Informational','P2',
['Instagram vs website for small business','does a small business need a website','website or social media for business'],
['Instagram чи сайт для бізнесу','чи потрібен сайт малому бізнесу'])
]
local=[
('colindale','Colindale NW9','Colindale','Коліндейл',['digital marketing Colindale NW9','marketing services NW9','website design for Colindale businesses','small business marketing Colindale','local SEO and web design Colindale','marketing studio near Colindale']),
('hendon','Hendon NW4','Hendon','Гендон',['digital marketing Hendon','website design Hendon NW4','marketing services Hendon','web designer for Hendon small businesses','business website Hendon','marketing for appointment businesses Hendon']),
('barnet','Barnet','Barnet','Барнет',['digital marketing Barnet','marketing consultant Barnet','business marketing strategy Barnet','local marketing for Barnet businesses','website and SEO Barnet','market research Barnet small business']),
('mill-hill','Mill Hill NW7','Mill Hill','Мілл Гілл',['digital marketing Mill Hill','web design Mill Hill NW7','branding for Mill Hill businesses','website designer Mill Hill','personal brand marketing Mill Hill','small business marketing Mill Hill']),
('edgware','Edgware HA8','Edgware','Еджвер',['digital marketing Edgware','local SEO Edgware HA8','social media marketing Edgware','website designer Edgware','marketing for Edgware businesses','web and SEO services Edgware'])
]
for slug,area,en,ua,phrases in local:
    groups.append(('areas/'+slug,'Local commercial','P1',phrases,[f'цифровий маркетинг {en}',f'розробка сайтів {en}',f'локальний маркетинг {ua}',f'просування бізнесу {area}']))
rows=[]
for path,intent,priority,en,uk in groups:
    for lang,phrases in [('en-GB',en),('uk',uk)]:
        for i,p in enumerate(phrases):
            rows.append({'keyword':p,'language':lang,'intent':intent,'priority':priority,'target_url':('/uk/' if lang=='uk' else '/')+(path+'/' if path else ''),'role':'primary candidate' if i==0 else 'supporting candidate','monthly_searches':'','volume_status':'Not measured','evidence':'competitor service language + audience intent; candidate wording, not measured query'})
seen=set();dedup=[]
for row in rows:
    k=row['keyword'].casefold()
    if k not in seen:dedup.append(row);seen.add(k)
with Path('KEYWORD-MAP.csv').open('w',newline='',encoding='utf-8-sig') as f:
    w=csv.DictWriter(f,fieldnames=dedup[0].keys());w.writeheader();w.writerows(dedup)
print('Keyword candidates:',len(dedup),'target page-language pairs:',len({r['target_url'] for r in dedup}))

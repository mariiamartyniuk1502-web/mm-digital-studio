(() => {
const uk=document.documentElement.lang.startsWith('uk'), tr=(en,ua)=>uk?ua:en;
const cfg=window.MM_CONFIG||{};
const money=n=>new Intl.NumberFormat('en-GB',{style:'currency',currency:'GBP',maximumFractionDigits:2}).format(n);
function openDraft(form,channel,subject,body){
  const link=channel==='email'?form.dataset.mail+'?subject='+encodeURIComponent(subject)+'&body='+encodeURIComponent(body):form.dataset.wa+'?text='+encodeURIComponent(body);
  window.location.href=link;
}
document.querySelectorAll('[data-inquiry]').forEach(form=>form.addEventListener('submit',e=>{
  e.preventDefault();const fields=new FormData(form);
  const labels={name:tr('Name','Ім’я'),business:tr('Business','Бізнес'),website:tr('Website/social','Сайт/соцмережі'),service:tr('Service','Послуга'),budget:tr('Budget','Бюджет'),timeline:tr('Timing','Терміни'),message:tr('Goals','Цілі')};
  const body=tr('Hi Mariia! I am interested in working with MM Digital Studio.','Вітаю, Маріє! Мене цікавить співпраця з MM Digital Studio.')+'\n'+form.dataset.kind+'\n'+Object.entries(labels).map(([key,label])=>fields.get(key)?label+': '+fields.get(key):'').filter(Boolean).join('\n');
  openDraft(form,e.submitter?.value,form.dataset.kind,body);
}));
document.querySelectorAll('[data-calculator]').forEach(form=>{
  const selected=()=>Array.from(form.querySelectorAll('[data-package]')).filter(s=>s.value).map(s=>({service:s.dataset.service,package:s.value,price:Number(s.selectedOptions[0].dataset.price),monthly:s.selectedOptions[0].dataset.monthly==='1'}));
  const totals=items=>items.reduce((a,p)=>(a[p.monthly?'month':'once']+=p.price,a),{once:0,month:0});
  const update=()=>{const items=selected(),t=totals(items);form.querySelector('[data-once]').textContent=money(t.once);form.querySelector('[data-month]').textContent=money(t.month);form.querySelectorAll('button[type=submit]').forEach(b=>b.disabled=!items.length)};
  form.addEventListener('change',update);update();
  form.addEventListener('submit',e=>{e.preventDefault();const items=selected();if(!items.length)return;const t=totals(items);
    const subject=tr('Digital package enquiry','Запит щодо пакета послуг');
    const body=tr('Hi Mariia! I am interested in working with MM Digital Studio. Here is my estimated package:','Вітаю, Маріє! Мене цікавить співпраця з MM Digital Studio. Ось мій орієнтовний пакет:')+'\n'+items.map(i=>i.service+' — '+i.package+' ('+money(i.price)+(i.monthly?tr('/month','/міс.'):'')+')').join('\n')+'\n'+tr('One-off: ','Разово: ')+money(t.once)+'\n'+tr('Monthly: ','Щомісяця: ')+money(t.month)+'\n'+tr('Please confirm the scope and final quotation. Thank you!','Підтвердьте, будь ласка, обсяг і остаточну ціну. Дякую!');
    openDraft(form,e.submitter?.value,subject,body);
  });
});
const reviews=document.querySelector('[data-reviews]'),reviewForm=document.querySelector('[data-review-form]');
function reviewText(message){reviews.replaceChildren(Object.assign(document.createElement('p'),{textContent:message}));}
async function loadReviews(){
  if(!reviews)return;
  if(!cfg.reviewApi){reviewText(tr('Online reviews are not available yet. Please contact us to share your feedback.','Онлайн-відгуки ще недоступні. Напишіть нам, щоб поділитися враженнями.'));return;}
  try{
    const response=await fetch(cfg.reviewApi.replace(/\/$/,'')+'/reviews');if(!response.ok)throw Error();
    const data=await response.json();reviews.replaceChildren();
    if(!data.length){reviewText(tr('No published reviews yet. Be the first to share your experience.','Поки немає опублікованих відгуків. Поділіться своїм досвідом першими.'));}
    for(const r of data){
      const card=document.createElement('article');card.className='review-card';
      const h=document.createElement('h3');h.textContent=r.name;
      const rating=document.createElement('p');rating.className='gold';rating.textContent='★'.repeat(Math.max(1,Math.min(5,Number(r.rating))))+' ('+r.rating+'/5)';
      const service=document.createElement('p');service.textContent=r.service;
      const body=document.createElement('p');body.textContent=r.review;
      card.append(h,rating,service,body);reviews.append(card);
    }
    if(reviewForm)reviewForm.querySelector("button[type=submit]").disabled=false;
  }catch{reviewText(tr('Reviews could not be loaded. Please try again later.','Не вдалося завантажити відгуки. Спробуйте пізніше.'));}
}
if(reviewForm)reviewForm.addEventListener('submit',async e=>{
  e.preventDefault(); if(!cfg.reviewApi)return; const button=reviewForm.querySelector('button[type=submit]'),status=reviewForm.querySelector('[data-review-status]');button.disabled=true;
  try{
    const fields=Object.fromEntries(new FormData(reviewForm));fields.consent=fields.consent==='on';
    const response=await fetch(cfg.reviewApi.replace(/\/$/,'')+'/reviews',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(fields)});
    if(!response.ok)throw Error(); const data=await response.json();if(!data.saved)throw Error();
    reviewForm.reset();status.textContent=tr('Thank you! Your review has been saved and is awaiting moderation.','Дякуємо! Відгук збережено й очікує модерації.');
  }catch{status.textContent=tr('Your review could not be saved. Please try again later.','Не вдалося зберегти відгук. Спробуйте пізніше.');}finally{button.disabled=false;}
});
loadReviews();
// Analytics is off until an ID is installed and the visitor explicitly opts in.
if(/^G-[A-Z0-9]+$/.test(cfg.analyticsId||'')){
 const start=()=>{window['ga-disable-'+cfg.analyticsId]=false;if(window.gtag)return;const script=document.createElement('script');script.async=true;script.src='https://www.googletagmanager.com/gtag/js?id='+encodeURIComponent(cfg.analyticsId);document.head.append(script);window.dataLayer=window.dataLayer||[];window.gtag=function(){window.dataLayer.push(arguments)};window.gtag('js',new Date());window.gtag('config',cfg.analyticsId,{allow_google_signals:false,allow_ad_personalization_signals:false,cookie_expires:15552000,cookie_update:false});};
 const consent=document.createElement('div');consent.className='consent-banner';consent.setAttribute('aria-label',tr('Analytics preferences','Налаштування аналітики'));
 const description=document.createElement('p');description.textContent=tr('Allow optional analytics to help improve this website? You can change your choice at any time.','Дозволити необов’язкову аналітику для покращення сайту? Ви можете змінити рішення будь-коли.');
 const policy=document.createElement('a');policy.href=uk?'/uk/cookies/':'/cookies/';policy.className='textlink';policy.textContent=tr('Cookie Policy','Політика cookies');description.append(' ',policy);consent.append(description);
 const accept=document.createElement('button'),reject=document.createElement('button');accept.className='button secondary';reject.className='button secondary';accept.textContent=tr('Allow analytics','Дозволити');reject.textContent=tr('Decline','Відмовитися');consent.append(accept,reject);
 const key='mm-analytics-consent', duration=180*24*60*60*1000;
 const clearAnalyticsCookies=()=>{const parts=location.hostname.split('.');const domains=['',...parts.map((_,i)=>parts.slice(i).join('.')).filter(d=>d.includes('.'))];for(const entry of document.cookie.split(';')){const name=entry.trim().split('=')[0];if(!/^_ga(?:_|$)/.test(name))continue;for(const domain of domains){document.cookie=name+'=; Max-Age=0; path=/'+(domain?'; domain='+domain:'');}}};
 const choose=v=>{let persisted=false;try{localStorage.setItem(key,JSON.stringify({choice:v,expires:Date.now()+duration}));persisted=true}catch{};consent.remove();if(v==='yes')start();else{window['ga-disable-'+cfg.analyticsId]=true;clearAnalyticsCookies();if(window.gtag&&persisted)location.reload();}};
 accept.onclick=()=>choose('yes');reject.onclick=()=>choose('no');
 let saved;try{const parsed=JSON.parse(localStorage.getItem(key)||'null');if(parsed&&parsed.expires>Date.now())saved=parsed.choice;}catch{};if(saved==='yes')start();else if(saved!=='no')document.body.append(consent);
 const change=document.createElement('button');change.type='button';change.className='textlink consent-settings';change.textContent=tr('Analytics preferences','Налаштування аналітики');change.onclick=()=>document.body.append(consent);document.querySelector('.footer-bottom')?.append(change);
 document.addEventListener('click',e=>{const a=e.target.closest('a[href]'),share=e.target.closest('[data-share]');if(!window.gtag||window['ga-disable-'+cfg.analyticsId])return;if(share){window.gtag('event',share.dataset.share==='email'?'email_click':'whatsapp_click');return;}if(!a)return;const href=a.getAttribute('href');if(href.startsWith('https://wa.me/'))window.gtag('event','whatsapp_click');else if(href.startsWith('mailto:'))window.gtag('event','email_click');else if(href.startsWith('/assets/guides/'))window.gtag('event','guide_download_click');});
 document.addEventListener('submit',e=>{if(!window.gtag||window['ga-disable-'+cfg.analyticsId]||!e.target.matches('[data-inquiry],[data-calculator],[data-brief]'))return;window.gtag('event',e.submitter?.value==='email'?'email_click':'whatsapp_click');});
}
})();

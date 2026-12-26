(()=>{
const uk=document.documentElement.lang.startsWith('uk'),tr=(en,ua)=>uk?ua:en;
const intro=tr('Hi Mariia! I am interested in working with MM Digital Studio.','Вітаю, Маріє! Мене цікавить співпраця з MM Digital Studio.');
function draft(form,channel,subject,body){window.location.href=channel==='email'?form.dataset.mail+'?subject='+encodeURIComponent(subject)+'&body='+encodeURIComponent(body):form.dataset.wa+'?text='+encodeURIComponent(body);}
document.querySelectorAll('[data-brief]').forEach(form=>{
 form.addEventListener('submit',e=>{
  e.preventDefault();const fields=Array.from(form.querySelectorAll('[data-brief-label]')).filter(f=>f.value.trim()).map(f=>f.dataset.briefLabel+': '+f.value.trim());
  draft(form,e.submitter?.value,form.dataset.kind,intro+'\n'+form.dataset.kind+'\n'+fields.join('\n'));
 });
});
document.querySelectorAll('[data-business-check]').forEach(form=>{
 const result=form.querySelector('[data-result]'),recommendations=form.querySelector('[data-recommendations]');
 let last=null;
 const evaluate=()=>{
  const qs=Array.from(form.querySelectorAll('[data-question]'));
  const answers=qs.map(q=>({value:q.querySelector('input:checked')?.value,service:q.dataset.service,advice:q.dataset.advice,link:q.dataset.link}));
  if(answers.some(a=>!a.value))return null;
  const total=answers.reduce((sum,a)=>sum+(a.value==='yes'?1:a.value==='partial'?.5:0),0),score=Math.round(total/answers.length*100);
  return {score,weak:answers.filter(a=>a.value!=='yes'),total,max:answers.length};
 };
 form.addEventListener('change',()=>{if(last){result.hidden=true;last=null;}});
 form.addEventListener('submit',e=>{
  e.preventDefault();const evaluation=evaluate();if(!evaluation)return;
  last=evaluation;const {score,weak,total,max}=evaluation;
  form.querySelector('[data-result-title]').textContent=tr('Your digital readiness','Ваша цифрова готовність');
  form.querySelector('[data-result-score]').textContent=score+'% · '+total+'/'+max;
  form.querySelector('[data-progress]').value=score;
  form.querySelector('[data-summary]').textContent=score>=85?tr('Your answers suggest a strong foundation. Review actual enquiries and test opportunities for improvement.','Ваші відповіді свідчать про хорошу основу. Перевірте реальні заявки та можливості покращення.'):score>=50?tr('You have a useful starting point. Focus first on the areas below.','Ви маєте хорошу відправну точку. Спочатку зосередьтеся на напрямах нижче.'):tr('Start with the basics and prioritise the improvements that matter to your customers.','Почніть з основ і визначте покращення, важливі для ваших клієнтів.');
  recommendations.replaceChildren();
  for(const item of weak){
   const article=document.createElement('article'),h=document.createElement('h3'),p=document.createElement('p'),a=document.createElement('a');
   h.textContent=item.service;p.textContent=item.advice;a.textContent=tr('Explore this service','Переглянути послугу');a.href=item.link;a.className='textlink';
   article.append(h,p,a);recommendations.append(article);
  }
  if(!weak.length){const p=document.createElement('p');p.textContent=tr('Next step: compare these self-reported answers with real enquiry, search and conversion data.','Наступний крок: порівняйте самооцінку з реальними даними заявок, пошуку та конверсій.');recommendations.append(p);}
  result.hidden=false;result.focus();
 });
 form.querySelectorAll('[data-share]').forEach(b=>b.addEventListener('click',()=>{
  if(!last)return;
  const subject=tr('Digital business check enquiry','Запит після цифрової самооцінки');
  const text=intro+'\n'+tr('My self-assessment score: ','Моя самооцінка: ')+last.score+'%\n'+tr('Areas I would like to discuss: ','Напрями, які хочу обговорити: ')+(last.weak.length?last.weak.map(a=>a.service).join(', '):tr('Measuring and improving my current performance','Вимірювання та покращення чинних результатів'))+'.';
  draft(form,b.dataset.share,subject,text);
 }));
});
})();

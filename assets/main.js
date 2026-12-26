const toggle=document.querySelector('.nav-toggle');
const nav=document.querySelector('.nav');
if(toggle&&nav){
  toggle.addEventListener('click',()=>{
    const open=nav.classList.toggle('open');
    toggle.setAttribute('aria-expanded',String(open));
  });
  nav.querySelectorAll('a').forEach(a=>a.addEventListener('click',()=>{
    nav.classList.remove('open');
    toggle.setAttribute('aria-expanded','false');
  }));
}
(() => {
  const controls=Array.from(document.querySelectorAll('.motion-toggle'));
  if(!controls.length)return;
  const root=document.documentElement;
  const reduced=window.matchMedia ? window.matchMedia('(prefers-reduced-motion: reduce)') : {matches:false};
  let stopped=false;
  function readPreference(){try{stopped=localStorage.getItem('mm-motion')==='off'}catch{}}
  function apply(){
    const disabled=!!reduced.matches,off=stopped||disabled;
    root.classList.toggle('no-motion',off);
    controls.forEach(control=>{
      control.setAttribute('aria-pressed',String(off));
      control.disabled=disabled;
      control.textContent=disabled?control.dataset.reduced:off?control.dataset.resume:control.dataset.pause;
    });
  }
  readPreference();apply();
  controls.forEach(control=>control.addEventListener('click',()=>{
    if(reduced.matches)return;
    stopped=!stopped;
    try{localStorage.setItem('mm-motion',stopped?'off':'on')}catch{}
    apply();
  }));
  if(reduced.addEventListener)reduced.addEventListener('change',apply);
  else if(reduced.addListener)reduced.addListener(apply);
  window.addEventListener('storage',event=>{if(event.key==='mm-motion'||event.key===null){readPreference();apply()}});
  // A document restored from browser history can replay the one-shot animation.
  window.addEventListener('pageshow',event=>{
    if(!event.persisted)return;
    readPreference();apply();
    if(stopped||reduced.matches)return;
    root.classList.add('restart-bloom');
    void root.offsetWidth;
    root.classList.remove('restart-bloom');
  });
})();

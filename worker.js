const json=(payload,status=200,headers={})=>new Response(JSON.stringify(payload),{status,headers:{'Content-Type':'application/json; charset=utf-8','Cache-Control':'no-store',...headers}});
export default {
 async fetch(request,env){
  const origin=request.headers.get('Origin')||'', allowed=(env.ALLOWED_ORIGINS||'').split(',').map(s=>s.trim()).filter(Boolean);
  const cors=allowed.includes(origin)?{'Access-Control-Allow-Origin':origin,'Vary':'Origin','Access-Control-Allow-Methods':'GET, POST, OPTIONS','Access-Control-Allow-Headers':'Content-Type, Authorization'}:{};
  const url=new URL(request.url);
  if(request.method==='OPTIONS') return new Response(null,{status:allowed.includes(origin)?204:403,headers:cors});
  if(origin&&!allowed.includes(origin))return json({error:'Forbidden origin'},403);
  const response=(data,status=200)=>json(data,status,cors);
  try{
   if(url.pathname==='/reviews'&&request.method==='GET'){
    const {results}=await env.DB.prepare('SELECT name,service,rating,review,created_at FROM reviews WHERE approved=1 ORDER BY created_at DESC LIMIT 100').all();
    return response(results);
   }
   if(url.pathname==='/reviews'&&request.method==='POST'){
    if(!allowed.includes(origin))return response({error:'Forbidden origin'},403);
    const raw=await request.text();if(raw.length>12000)return response({error:'Too long'},413);
    let body;try{body=JSON.parse(raw)}catch{return response({error:'Invalid data'},400)}
    if(!body||typeof body!=='object')return response({error:'Invalid data'},400);
    const {name,service,review,consent,website}=body, rating=Number(body.rating);
    if(website||consent!==true||typeof name!=='string'||typeof service!=='string'||typeof review!=='string'||!name.trim()||name.length>80||!service.trim()||service.length>100||review.trim().length<10||review.length>2000||!Number.isInteger(rating)||rating<1||rating>5)return response({error:'Invalid review'},400);
    if(!env.RATE_SALT)return response({error:'Not configured'},503);
    const now=Math.floor(Date.now()/1000), window=Math.floor(now/3600);const ip=request.headers.get('CF-Connecting-IP')||'unknown';
    const digest=await crypto.subtle.digest('SHA-256',new TextEncoder().encode(env.RATE_SALT+'|'+window+'|'+ip));
    const key=Array.from(new Uint8Array(digest),x=>x.toString(16).padStart(2,'0')).join('');
    const counter=await env.DB.prepare('INSERT INTO rate_limits(key,hits,expires) VALUES(?,1,?) ON CONFLICT(key) DO UPDATE SET hits=hits+1 RETURNING hits').bind(key,(window+1)*3600).first();
    if(counter.hits>5)return response({error:'Try later'},429);
    await env.DB.prepare('DELETE FROM rate_limits WHERE expires < ?').bind(now).run();
    await env.DB.prepare('INSERT INTO reviews(id,name,service,rating,review) VALUES(?,?,?,?,?)').bind(crypto.randomUUID(),name.trim(),service.trim(),rating,review.trim()).run();
    return response({saved:true},201);
   }
   return response({error:'Not found'},404);
  }catch{return response({error:'Unavailable'},503);}
 }
};

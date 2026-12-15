// Guide download signup: stores email + guide + consent time in D1 (table guide_leads), returns the download links.
const GUIDES={
  'ki-agent':{pdf:'/guides/tilksweb-guide-01-ki-agent.pdf',template:'/guides/tilksweb-ki-agent-vorlage.json'}
};
export async function onRequestPost({request,env}){
  const json=(d,s=200)=>Response.json(d,{status:s,headers:{'Cache-Control':'no-store'}});
  try{
    const origin=request.headers.get('origin');
    if(origin&&origin!==new URL(request.url).origin)return json({error:'Invalid origin.'},403);
    const body=await request.json();
    const email=typeof body.email==='string'?body.email.trim().toLowerCase():'';
    const g=GUIDES[body.guide];
    if(body.website)return json({ok:true,...(g||{})}); // honeypot: bots get no write
    if(!g)return json({error:'Unbekannter Guide.'},400);
    if(email.length>254||!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email))return json({error:'Bitte gib eine gültige E-Mail-Adresse ein.'},400);
    if(body.consent!==true)return json({error:'Bitte bestätige die Einwilligung.'},400);
    if(!env.DB)return json({error:'Speicher nicht konfiguriert.'},503);
    await env.DB.prepare('INSERT OR IGNORE INTO guide_leads(email,guide,consented_at) VALUES (?,?,?)').bind(email,body.guide,new Date().toISOString()).run();
    return json({ok:true,...g});
  }catch{return json({error:'Etwas ist schiefgelaufen. Bitte versuche es nochmal.'},500)}
}

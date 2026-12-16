(() => {
  "use strict";
  const config = window.PORTFOLIO_CONFIG || {};
  const logic=window.PortfolioLogic;
  const lang = document.documentElement.lang === "ru" ? "ru":"en";
  const T=(en,ru)=>lang==="ru"?ru:en;
  let storage = null;
  try { storage=window.localStorage; storage.getItem("test"); } catch {}
  const prefs = { get(k){try{return storage?.getItem("prometei_portfolio_"+k)||null}catch{return null}}, set(k,v){try{storage?.setItem("prometei_portfolio_"+k,v)}catch{}} };
  const ctx=window.PrometeiDemo={lang,T,prefs,formatCurrency(value,code){return new Intl.NumberFormat(lang,{style:"currency",currency:code,maximumFractionDigits:0}).format(value)},toast(message){const el=document.querySelector("#toast");if(!el)return;el.textContent=message;el.hidden=false;clearTimeout(this.toastTimer);this.toastTimer=setTimeout(()=>{el.hidden=true;},2800);},download(data,name){const blob=new Blob([JSON.stringify(data,null,2)],{type:"application/json"}),url=URL.createObjectURL(blob),a=document.createElement("a");a.href=url;a.download=name;document.body.appendChild(a);a.click();a.remove();setTimeout(()=>URL.revokeObjectURL(url),2000)}};
  // Public links only appear after the owner has configured verified URLs in the build.
  const attachLinks=(key,selector)=>{
    if(!config[key])return;
    try{const u=new URL(config[key]);if(u.protocol!=="https:")return;document.querySelectorAll(selector).forEach(a=>{a.href=u.href;a.hidden=false});}catch{}
  };
  attachLinks("repositoryUrl","[data-source-link]");attachLinks("contactUrl","[data-contact-link]");
  if(config.repositoryUrl&&config.contactUrl)document.querySelectorAll(".technical-note").forEach(x=>x.hidden=true);
  // Respect explicit language paths, saved choice, browser preference; country is a suggestion, not a redirect.
  document.querySelectorAll("[data-lang-choice]").forEach(a=>a.addEventListener("click",()=>prefs.set("lang",a.dataset.langChoice)));
  const suggestLanguage=async()=>{
    if(prefs.get("locale_dismissed"))return;
    const saved=prefs.get("lang");
    const browser=(navigator.languages||[navigator.language||"en"])[0]?.toLowerCase().split("-")[0];
    let country="";
    if(!saved && !config.prefix){
      try{const r=await fetch("/api/locale",{cache:"no-store",credentials:"omit",signal:AbortSignal.timeout(1800)});if(r.ok){const j=await r.json();country=typeof j.country==="string"?j.country:""}}catch{}
    }
    const suggested=logic.suggestLanguage(saved,browser,country);
    if(suggested===lang||!["en","ru"].includes(suggested))return;
    const box=document.querySelector("#locale-suggestion"),msg=document.querySelector("#locale-msg"),go=document.querySelector("#locale-go");
    if(!box||!go||!msg)return;
    msg.textContent=suggested==="ru"?"Предпочитаете русский? / Prefer Russian?":"Prefer English? / Предпочитаете английский?";
    go.textContent=suggested==="ru"?"Русский":"English";
    go.addEventListener("click",()=>prefs.set("lang",suggested),{once:true});
    document.querySelector("#locale-dismiss")?.addEventListener("click",()=>{box.hidden=true;prefs.set("locale_dismissed","1")},{once:true});
    box.hidden=false;
  };
  suggestLanguage();
  // Necessary preference record. Optional tracking never loads before consent.
  const consentKey="consent_v1";
  const consentEl=document.querySelector("#consent"),allow=document.querySelector("#allow-analytics"),detail=document.querySelector("#consent-detail");
  let analyticsLoaded=false;
  function getConsent(){
    let raw=prefs.get(consentKey);
    if(!raw){try{const cookie=document.cookie.split("; ").find(x=>x.startsWith("prometei_consent_v1="));if(cookie)raw=decodeURIComponent(cookie.split("=")[1]);}catch{}}
    return logic.validConsent(raw);
  }
  function loadAnalytics(){
    if(analyticsLoaded||!logic.canLoadAnalytics(getConsent(),config.analyticsToken))return;
    const script=document.createElement("script");script.defer=true;script.src="https://static.cloudflareinsights.com/beacon.min.js";script.setAttribute("data-cf-beacon",JSON.stringify({token:config.analyticsToken}));script.id="prometei-analytics";document.head.appendChild(script);analyticsLoaded=true;
  }
  function closeConsent(){if(consentEl)consentEl.hidden=true}
  function showConsent(settings=false){
    if(!consentEl)return;
    consentEl.hidden=false;detail.hidden=!settings;allow.checked=getConsent()==="allow";
    document.querySelector("#consent-save").hidden=!settings;
    document.querySelector("#consent-settings").hidden=settings;
    document.querySelector("#consent-close").hidden=!getConsent();
  }
  function saveConsent(value){
    const changed=getConsent()!==value;prefs.set(consentKey,value);
    try{document.cookie="prometei_consent_v1="+encodeURIComponent(value)+"; Path="+(config.prefix||"")+"/; Max-Age=15552000; SameSite=Lax"+(location.protocol==="https:"?"; Secure":"")}catch{}
    closeConsent();
    if(value==="allow")loadAnalytics();
    else if(changed&&analyticsLoaded)location.reload();
  }
  document.querySelectorAll("[data-consent-open]").forEach(b=>b.addEventListener("click",()=>showConsent(true)));
  document.querySelector("#consent-reject")?.addEventListener("click",()=>saveConsent("reject"));
  document.querySelector("#consent-settings")?.addEventListener("click",()=>showConsent(true));
  document.querySelector("#consent-accept")?.addEventListener("click",()=>saveConsent("allow"));
  document.querySelector("#consent-save")?.addEventListener("click",()=>saveConsent(allow.checked?"allow":"reject"));
  document.querySelector("#consent-close")?.addEventListener("click",closeConsent);
  if(!getConsent())showConsent(false);else loadAnalytics();
  // Independent currency preference. Demo data use fixed, labeled fixtures, not a market FX rate.
  document.querySelectorAll("[data-currency]").forEach(s=>{const current=prefs.get("currency");if(["USD","EUR","RUB"].includes(current))s.value=current;s.addEventListener("change",()=>prefs.set("currency",s.value));});
})();

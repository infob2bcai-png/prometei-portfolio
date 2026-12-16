/* Side-effect-free domain helpers shared by browser interactions and local tests. */
(function(root,factory){
  const api=factory();
  if(typeof module==="object"&&module.exports)module.exports=api;
  else root.PortfolioLogic=api;
})(typeof globalThis!=="undefined"?globalThis:this,()=>Object.freeze({
  suggestLanguage(saved,browser,country){
    if(["ru","en"].includes(saved))return saved;
    if(browser==="ru"||browser==="en")return browser;
    return ["RU","BY"].includes(country)?"ru":"en";
  },
  validConsent(value){return value==="allow"||value==="reject"?value:null;},
  slotsFor(provider){
    const slots=provider==="TEST 1"?["09:00","10:30","12:00","14:30","16:00","17:30"]:["09:30","11:00","12:30","15:00","16:30","18:00"];
    return slots.map((time,i)=>({time,available:i!==2}));
  },
  filterListings(list,kind,code,max){
    return list.filter(x=>(kind==="all"||kind===x.kind)&&typeof x.prices?.[code]==="number"&&x.prices[code]<=max);
  },
  canLoadAnalytics(value,token){return value==="allow"&&typeof token==="string"&&token.length>0;}
}));

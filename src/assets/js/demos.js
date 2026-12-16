(() => {
  "use strict";
  const ctx=window.PrometeiDemo;if(!ctx)return;
  const {T,lang}=ctx;
  const logic=window.PortfolioLogic;
  const byId=id=>document.getElementById(id);
  const titleOf=(select)=>select.options[select.selectedIndex]?.textContent||"";
  function showResult(el,heading,details,downloadName,data){
    if(!el)return;
    el.replaceChildren();
    const h=document.createElement("h3");h.textContent=heading;el.append(h);
    const p=document.createElement("div");p.textContent=details;el.append(p);
    if(downloadName){const b=document.createElement("button");b.type="button";b.className="button secondary";b.style.marginTop="12px";b.textContent=T("Download demo result","Скачать результат демо");b.addEventListener("click",()=>ctx.download(data,downloadName));el.append(document.createElement("br"),b)}
    el.hidden=false;
  }
  const b2b=byId("b2b-form");
  if(b2b){
    b2b.addEventListener("submit",event=>{
      event.preventDefault();
      const f=new FormData(b2b);
      const scopes=f.getAll("scope");
      if(!scopes.length){ctx.toast(T("Choose at least one workstream.","Выберите хотя бы одно направление."));return;}
      const o=titleOf(b2b.elements.objective),p=titleOf(b2b.elements.partner);
      const data={status:"DEMO_ONLY",objective:f.get("objective"),collaboration:f.get("partner"),scope:scopes,lang};
      showResult(byId("b2b-result"),T("Your project brief","Ваш бриф проекта"),T("Objective: ","Цель: ")+o+"\n"+T("Collaboration: ","Сотрудничество: ")+p+"\n"+T("Scope: ","Объём: ")+scopes.join(", ")+"\n"+T("Local preview — nothing was sent.","Локальный предпросмотр — ничего не отправлено."),"prometei-project-brief.json",data);
    });
  }
  if(byId("concept")){
    const concepts={
      a:{name:"Editorial",desc:T("Warm palette, expressive lettering and asymmetric composition.","Тёплая палитра, выразительный шрифт и асимметричная композиция."),palette:["#efe2ca","#ab3821","#d7ad65","#353b2a"]},
      b:{name:"Minimal",desc:T("Precise typography, whitespace and restrained monochrome forms.","Точная типографика, воздух и сдержанные монохромные формы."),palette:["#f8f8f6","#252525","#d5d5cf","#efefeb"]},
      c:{name:"Digital",desc:T("High-contrast dark theme, modular grid and luminous accents.","Контрастная тёмная тема, модульная сетка и яркие акценты."),palette:["#1b263b","#c4f873","#4b6a99","#7f67d5"]}
    };
    let current="a";
    function selectConcept(k){
      if(!concepts[k])return;current=k;
      const concept=concepts[k];byId("concept").className="concept concept-"+k;
      document.querySelectorAll("[data-variant]").forEach(b=>{const active=b.dataset.variant===k;b.classList.toggle("active",active);b.setAttribute("aria-pressed",String(active));});
      byId("variant-name").textContent=concept.name;byId("variant-description").textContent=concept.desc;
      byId("swatches").replaceChildren(...concept.palette.map(c=>{const i=document.createElement("i");i.style.background=c;i.title=c;return i}));
      byId("design-result").hidden=true;
    }
    document.querySelectorAll("[data-variant]").forEach(b=>b.addEventListener("click",()=>selectConcept(b.dataset.variant)));
    byId("save-concept").addEventListener("click",()=>{
      const v=concepts[current];showResult(byId("design-result"),T("Concept selected","Концепция выбрана"),current.toUpperCase()+" — "+v.name+"\n"+v.desc+"\n"+T("This is an isolated design decision draft.","Это изолированный черновик дизайн-решения."),"prometei-design-decision.json",{status:"DRAFT_DEMO",variant:current,name:v.name,palette:v.palette});
    });
    selectConcept("a");
  }
  const form=byId("booking-form");
  if(form){
    const date=form.elements.date;
    const tomorrow=new Date();tomorrow.setDate(tomorrow.getDate()+1);
    const localDate=d=>[d.getFullYear(),String(d.getMonth()+1).padStart(2,"0"),String(d.getDate()).padStart(2,"0")].join("-");
    date.min=localDate(new Date());date.value=localDate(tomorrow);
    let time=null;
    const isBeauty=form.dataset.booking==="beauty";
    const prices={hair:{USD:42,EUR:39,RUB:3900},skin:{USD:68,EUR:62,RUB:6200},nails:{USD:30,EUR:28,RUB:2800}};
    function updatePrice(){
      if(!isBeauty)return;
      const code=form.elements.currency.value;
      const fixture=prices[form.elements.service.value];
      byId("booking-price").textContent=T("Sample price: ","Тестовая цена: ")+ctx.formatCurrency(fixture[code],code);
    }
    function renderSlots(){
      time=null;byId("booking-result").hidden=true;const grid=byId("slot-grid");grid.replaceChildren();
      const slots=logic.slotsFor(form.elements.provider.value);
      slots.forEach(({time:s,available})=>{const b=document.createElement("button");b.type="button";b.textContent=s;b.className="slot";b.dataset.slot=s;b.setAttribute("aria-pressed","false");
        if(!available){b.disabled=true;b.setAttribute("aria-label",s+" "+T("unavailable","недоступно"));}
        b.addEventListener("click",()=>{time=s;grid.querySelectorAll(".slot").forEach(x=>x.setAttribute("aria-pressed",String(x===b)));byId("booking-result").hidden=true;});grid.append(b);});
      updatePrice();
    }
    [form.elements.provider,form.elements.service,date].forEach(el=>el.addEventListener("change",renderSlots));
    if(isBeauty)form.elements.currency.addEventListener("change",()=>{updatePrice();byId("booking-result").hidden=true;});
    form.addEventListener("submit",ev=>{
      ev.preventDefault();if(!time){ctx.toast(T("Choose an available time.","Выберите доступное время."));return;}
      const f=new FormData(form);
      const d={status:"DEMO_ONLY",service:f.get("service"),provider:f.get("provider"),date:f.get("date"),time};
      let details=titleOf(form.elements.service)+" • "+d.provider+"\n"+d.date+" / "+d.time;
      if(isBeauty){d.currency=form.elements.currency.value;d.samplePrice=prices[d.service][d.currency];details+="\n"+ctx.formatCurrency(d.samplePrice,d.currency);}
      details+="\n"+T("No real booking was made.","Реальная запись не создана.");
      showResult(byId("booking-result"),T("Booking preview ready","Предпросмотр записи готов"),details,"prometei-booking-preview.json",d);
    });
    renderSlots();
  }
  const filter=byId("property-filter");
  if(filter){
    const list=[{id:"TEST 1",kind:"villa",title:T("Hillside residence","Дом на склоне"),area:190,rooms:4,prices:{USD:420000,EUR:390000,RUB:39000000}},{id:"TEST 2",kind:"apartment",title:T("Modern apartment","Современная квартира"),area:86,rooms:3,prices:{USD:180000,EUR:165000,RUB:16500000}}];
    const bands={USD:[100000,200000,350000,500000],EUR:[100000,180000,320000,450000],RUB:[10000000,18000000,32000000,45000000]};
    function renderListings(){
      const code=filter.elements.currency.value, max=bands[code][Number(filter.elements.budget.value)],kind=filter.elements.kind.value;
      byId("budget-label").textContent=ctx.formatCurrency(max,code);
      filter.elements.budget.setAttribute("aria-valuetext",ctx.formatCurrency(max,code));
      const arr=logic.filterListings(list,kind,code,max);
      byId("property-count").textContent=arr.length+" / 2 "+T("sample properties","тестовых объекта");
      const grid=byId("listing-grid");grid.replaceChildren();byId("property-result").hidden=true;
      if(!arr.length){const p=document.createElement("p");p.textContent=T("No matching sample listings. Change the filters.","Нет подходящих тестовых объектов. Измените фильтры.");grid.append(p);}
      arr.forEach(x=>{
        const item=document.createElement("article");item.className="listing";
        const photo=document.createElement("div");photo.className="listing-photo";
        if(x.kind==="villa"){const img=document.createElement("img");img.src=(window.PORTFOLIO_CONFIG?.prefix||"")+"/assets/images/realestate.webp";img.alt=T("Illustrative generated residence","Условная сгенерированная иллюстрация дома");img.loading="lazy";photo.append(img)}
        else{const diagram=document.createElement("div");diagram.className="listing-diagram";diagram.setAttribute("aria-label",T("Conceptual floor plan","Условная схема планировки"));const plan=document.createElement("div");plan.className="floorplan";for(let i=0;i<4;i++)plan.append(document.createElement("i"));diagram.append(plan);photo.append(diagram)}
        const detail=document.createElement("div");detail.className="listing-detail";
        const id=document.createElement("p");id.className="eyebrow";id.textContent=x.id+" / DEMO";
        const title=document.createElement("h3");title.textContent=x.title;
        const facts=document.createElement("div");facts.className="listing-facts";facts.textContent=x.area+" m²  •  "+x.rooms+" "+T("rooms","комн.");
        const price=document.createElement("p");price.className="listing-price";price.textContent=ctx.formatCurrency(x.prices[code],code);
        const b=document.createElement("button");b.type="button";b.className="button secondary";b.textContent=T("Prepare viewing request","Подготовить запрос просмотра");
        b.addEventListener("click",()=>showResult(byId("property-result"),T("Viewing request preview","Предпросмотр запроса просмотра"),x.id+" — "+x.title+"\n"+ctx.formatCurrency(x.prices[code],code)+"\n"+T("Local preview; no real inquiry was sent.","Локальный предпросмотр; реальный запрос не отправлен."),"prometei-property-viewing.json",{status:"DEMO_ONLY",listing:x.id,currency:code,samplePrice:x.prices[code]}));
        detail.append(id,title,facts,price,b);item.append(photo,detail);grid.append(item);
      });
    }
    filter.addEventListener("input",renderListings);filter.addEventListener("change",renderListings);renderListings();
  }
})();

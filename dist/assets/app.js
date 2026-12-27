(()=>{const $=i=>document.getElementById(i),B="https://global-term-health-insurance-hub.onrender.com",admin=new URLSearchParams(location.search).get("admin")==="1";
const get=k=>{try{return localStorage.getItem(k)}catch(e){return null}},set=(k,v)=>{try{localStorage.setItem(k,v)}catch(e){}};
let C=Object.assign({"brand": "Term & Health Insurance Hub", "primaryLink": "https://www.policybazaar.com/", "secondaryLink": "https://joinditto.in/", "whatsapp": "919827060887", "promo": "VIP2026INSURE", "adHtml": ""},window.SITE_CONFIG||{});if(admin){try{Object.assign(C,JSON.parse(get("studio")||"{}"))}catch(e){}}
const safe=u=>/^https:\/\//i.test(u)?u:"#",inr=n=>"₹"+Math.round(n).toLocaleString("en-IN");
function brand(){$("brand").textContent=C.brand;$("ad").innerHTML=C.adHtml||"";
document.querySelectorAll("[data-link]").forEach(a=>a.href=safe(C[a.dataset.link]))}
brand();
$("today").textContent="Today is "+new Date().toLocaleDateString("en-IN",{dateStyle:"long"})+". Page data last built 2026-12-27.";
const tips=["Compare exclusions, not just the premium","Disclose smoking and health history honestly","Check the latest IRDAI claim data for the insurer","Confirm the final premium on the insurer's quote"];let t=0;
const tick=()=>$("tick").textContent="Quote checklist: "+tips[t++%tips.length];tick();setInterval(tick,5000);
$("theme").onclick=()=>{const d=document.documentElement,n=d.dataset.theme==="dark"?"light":"dark";d.dataset.theme=n;set("theme",n)};
const box=$("calc");if(box){const d=box.dataset,health=d.health==="1",bc=+d.cover,ba=+d.age,bp=+d.premium;let text="",wa="";
const run=()=>{const c=+$("cover").value,a=+$("age").value,y=+$("tenure").value,s=$("smoker").checked;
const m=bp*Math.pow(c/bc,health?0.6:1)*Math.pow(health?1.03:1.05,a-ba)*(s?1.5:1)*(health?1:1+0.008*(y-20)),yr=m*12;
const cap=health?25000:150000,tax=Math.min(yr,cap)*+$("slab").value*1.04;
$("cv").textContent=inr(c);$("av").textContent=a;$("tv").textContent=y;$("m").textContent=inr(m);$("y").textContent=inr(yr);$("tax").textContent=inr(tax);
text=`${d.city}: cover ${inr(c)}, age ${a}, ${s?"smoker":"non-smoker"}, about ${inr(m)}/month (illustrative estimate)`;
wa=`Please send a quote. City: ${d.city}, cover: ${inr(c)}, age: ${a}, code: ${C.promo}`;
$("wa").href="https://wa.me/"+C.whatsapp.replace(/\D/g,"")+"?text="+encodeURIComponent(wa)};
box.addEventListener("input",run);run();
$("copy").onclick=()=>navigator.clipboard.writeText(text).then(()=>$("copy").textContent="Copied",()=>prompt("Copy:",text));
$("unlock").onclick=()=>$("pmsg").textContent=$("code").value.trim().toUpperCase()===C.promo.toUpperCase()?"Code noted. Quote it on WhatsApp. Any discount or benefit depends on the insurer's written terms.":"Code not recognised."}
const dlg=$("studio"),F=["brand","primaryLink","secondaryLink","whatsapp","promo","adHtml"];
const read=()=>Object.fromEntries(F.map(k=>[k,$("s_"+k).value]));
const open=()=>{F.forEach(k=>$("s_"+k).value=C[k]||"");dlg.showModal()};
$("gear").onclick=open;$("close").onclick=()=>dlg.close();
$("preview").onclick=()=>{C=Object.assign(C,read());set("studio",JSON.stringify(C));brand();$("calc")&&$("calc").dispatchEvent(new Event("input"))};
$("dl").onclick=()=>{const a=document.createElement("a");a.href=URL.createObjectURL(new Blob(["window.SITE_CONFIG="+JSON.stringify(Object.assign(read(),{baseUrl:B}),null,2)+";"],{type:"text/javascript"}));a.download="config.js";a.click()};
if(admin)open();
document.querySelectorAll("a[data-local]").forEach(a=>a.href=a.getAttribute("href"));
})();
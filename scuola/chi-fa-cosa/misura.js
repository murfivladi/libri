// Quanto spazio vuoto resta in fondo a ogni pagina (mm). Uso: node misura.js capitolo-01/capitolo.html
const path=require('path'); const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch(); const p=await b.newPage();
await p.goto('file://'+path.resolve(__dirname,process.argv[2]),{waitUntil:'networkidle'});
const r=await p.evaluate(()=>[...document.querySelectorAll('.pagina')].map(pg=>{const piede=pg.querySelector('.piede');const lim=piede.getBoundingClientRect().top;
let max=pg.getBoundingClientRect().top; pg.querySelectorAll(':scope > *:not(.piede):not(.angolo):not(.lato-esercizi):not(.virgola-angolo):not(.nuvola)').forEach(e=>{max=Math.max(max,e.getBoundingClientRect().bottom)});
return [piede.querySelector('.num').textContent, Math.round((lim-max)/3.78)]}));
console.log(r.map(x=>x.join(':')+'mm').join('  ')); await b.close();})();

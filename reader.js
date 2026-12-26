const $=s=>document.querySelector(s),all=s=>Array.from(document.querySelectorAll(s));
let at=0;
function step(n){
 const frames=all('.frame');
 at=Math.max(0,Math.min(n,frames.length-1));
 frames.forEach((e,i)=>e.hidden=i!==at);
 all('.dot').forEach((e,i)=>e.setAttribute('aria-pressed',at===i));
 $('#prev').disabled=!at;
 $('#next').disabled=at===frames.length-1;
}
if($('.stage')){
 step(0);
 $('#prev').onclick=()=>step(at-1);
 $('#next').onclick=()=>step(at+1);
 all('.dot').forEach((e,i)=>e.onclick=()=>step(i));
}
all('button.copy').forEach(btn=>btn.onclick=async()=>{
 const src=btn.closest('.ref').querySelector('code');
 try{await navigator.clipboard.writeText(src.textContent);btn.textContent='已复制'}
 catch{const r=document.createRange();r.selectNodeContents(src);const s=getSelection();s.removeAllRanges();s.addRange(r);btn.textContent=document.execCommand('copy')?'已复制':'请手动复制'}
 setTimeout(()=>btn.textContent='复制代码',1800);
});
const navs=all('nav a');
function mark(){
 let current=navs[0];
 for(const a of navs){const e=$(a.hash);if(e&&!e.hidden&&e.getBoundingClientRect().top<=130)current=a}
 if(scrollY+innerHeight>=document.documentElement.scrollHeight-4)current=navs.at(-1);
 navs.forEach(a=>a.classList.toggle('active',a===current));
}
if(navs.length){window.addEventListener('scroll',mark,{passive:true});mark()}
if($('#search')){
 const filter=()=>{
 let count=0,query=$('#search').value.trim().toLowerCase().replace(/^#/,'');
 all('.topic').forEach((section,i)=>{
 let n=0;
 section.querySelectorAll('.entry').forEach(a=>{
 let hit=(!query||(/^\d+$/.test(query)?+query===+a.dataset.id:a.textContent.toLowerCase().includes(query)||a.title.toLowerCase().includes(query)))&&(!$('#level').value||a.dataset.level===$('#level').value)&&(!$('#subject').value||$('#subject').value===section.id);
 a.hidden=!hit;if(hit)n++;
 });
 section.hidden=!n;navs[i].hidden=!n;section.querySelector('.row small').textContent=n+' 题';count+=n;
 });
 $('output').textContent=count+' / 100';$('#empty').hidden=count>0;
 };
 all('.filters input,.filters select').forEach(x=>x.oninput=filter);
 $('#clear').onclick=()=>{$('#subject').value=$('#level').value=$('#search').value='';filter()};
 filter();
}

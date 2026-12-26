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
 const visible=navs.filter(a=>!a.hidden);
 let current=visible[0];
 for(const a of navs){const e=$(a.hash);if(e&&!e.hidden&&e.getBoundingClientRect().top<=130)current=a}
 if(scrollY+innerHeight>=document.documentElement.scrollHeight-4)current=visible.at(-1);
 navs.forEach(a=>a.classList.toggle('active',a===current));
}
if(navs.length){window.addEventListener('scroll',mark,{passive:true});mark()}

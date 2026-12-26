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

// Keep every row in the document so printing always expands a paused walkthrough.
for (const heading of all('.walktitle')) {
 const walk = heading.nextElementSibling;
 const rows = [...walk.querySelectorAll('.walkstep')];
 const controls = document.createElement('div');
 controls.className = 'walk-tools web';
 controls.innerHTML = '<button type="button" aria-pressed="false">单步查看</button><button type="button" hidden>上一步</button><output hidden></output><button type="button" hidden>下一步</button>';
 const [toggle, back, count, forward] = controls.children;
 let current = 0;
 function update(index) {
  current = index;
  rows.forEach((row, i) => row.classList.toggle('current', i === index));
  count.value = (index + 1) + ' / ' + rows.length;
  back.disabled = index === 0;
  forward.disabled = index === rows.length - 1;
 }
 toggle.onclick = () => {
  const single = walk.classList.toggle('single');
  toggle.setAttribute('aria-pressed', single);
  toggle.textContent = single ? '展开全部' : '单步查看';
  back.hidden = count.hidden = forward.hidden = !single;
  update(0);
 };
 back.onclick = () => update(current - 1);
 forward.onclick = () => update(current + 1);
 walk.setAttribute('aria-live', 'polite');
 heading.after(controls);
}

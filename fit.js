function fit(){
 const ss=[...document.querySelectorAll('.sheet')].filter(el=>el.querySelector('.content'));
 const jobs=ss.map(s=>({s,c:s.querySelector('.content'),f:s.querySelector('.pfoot'),pt:11.4}));
 for(const j of jobs){j.s.querySelector('.lines')?.remove();j.s.querySelector('.guide')?.classList.remove('show');j.c.style.setProperty('--fs',j.pt+'pt')}
 for(let i=0;i<22;i++){
   const bad=jobs.filter(j=>j.c.getBoundingClientRect().bottom>j.f.getBoundingClientRect().top-18);
   if(!bad.length)break;
   for(const j of bad){j.pt-=.18;j.c.style.setProperty('--fs',j.pt+'pt')}
 }
 const extra=jobs.filter(j=>j.s.querySelector('.guide')&&j.f.getBoundingClientRect().top-j.c.getBoundingClientRect().bottom>155);
 extra.forEach(j=>j.s.querySelector('.guide').classList.add('show'));
 extra.filter(j=>j.c.getBoundingClientRect().bottom>j.f.getBoundingClientRect().top-22).forEach(j=>j.s.querySelector('.guide').classList.remove('show'));
 const metrics=jobs.map(j=>({id:j.s.id,pt:+j.pt.toFixed(1),gap:j.f.getBoundingClientRect().top-j.c.getBoundingClientRect().bottom,wide:[...j.c.querySelectorAll('pre,.grid,table,.example')].some(x=>x.scrollWidth>x.clientWidth+2)}));
 jobs.forEach((j,i)=>{
  const rows=Math.floor((metrics[i].gap-34)/30.24);
  if(rows>=2&&j.s.id){let e=document.createElement('div');e.className='lines';e.style.height=rows*8+'mm';e.textContent='手算与笔记';j.s.appendChild(e)}
 });
 return metrics
}
window.addEventListener('beforeprint',fit)

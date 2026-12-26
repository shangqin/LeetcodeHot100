const {chromium}=require('playwright'),fs=require('fs'),assert=require('assert'),{pathToFileURL}=require('url');
const url=x=>pathToFileURL(process.cwd()+'/output/'+x).href;
(async()=>{
const browser=await chromium.launch({channel:'chrome',headless:true});
try{
const src=JSON.parse(fs.readFileSync('tmp/expect.json'));
let errs=[],steps=0;
let p=await browser.newPage({viewport:{width:375,height:820}});
p.on('pageerror',e=>errs.push(String(e)));
for(const file of ['index.html','001-two-sum.html',...Object.keys(src)]){
 await p.goto(url(file),{waitUntil:'domcontentloaded'});
 let r=await p.evaluate(()=>{
 const all=s=>Array.from(document.querySelectorAll(s));
 const wide=()=>document.documentElement.scrollWidth>innerWidth;
 let issues=[];
 if(wide())issues.push('start');
 for(const [i,dot] of all('.dot').entries()){
   dot.click();if(!all('.frame')[i]||all('.frame')[i].hidden||wide())issues.push(i);
 }
 for(const det of all('details'))det.open=true;
 if(wide())issues.push('quiz');
 const links=all('a').map(a=>a.getAttribute('href'));
 const snippets=all('pre code').map(x=>x.textContent);
 return {issues,links,snippets,steps:all('.dot').length};
 });
 steps+=r.steps;
 if(r.issues.length)errs.push([file,r.issues]);
 for(const l of r.links)if(l&&!l.startsWith('#')&&!l.startsWith('https:')&&!l.includes('.pdf')&&!fs.existsSync('output/'+l.split('#')[0]))errs.push([file,l]);
 if(src[file]&&JSON.stringify(src[file])!==JSON.stringify(r.snippets))errs.push([file,'source mismatch']);
 if(file.startsWith('042-')||file.startsWith('543-'))await p.screenshot({path:'tmp/'+file+'.png'});
}
console.log(steps,errs);assert.equal(errs.length,0);fs.writeFileSync('tmp/checkweb.json',JSON.stringify(errs));
}finally{await browser.close()}
})()

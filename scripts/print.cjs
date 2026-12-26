const {chromium}=require('playwright'),fs=require('fs'),assert=require('assert'),{pathToFileURL}=require('url');
const url=x=>pathToFileURL(process.cwd()+'/'+x).href;
(async()=>{
const browser=await chromium.launch({channel:'chrome',headless:true});
try{
let p=await browser.newPage({viewport:{width:1300,height:900}});
p.on('pageerror',console.error);
await p.goto(url('output/index.html'));
await p.screenshot({path:'tmp/home.png'});
assert.equal(await p.locator('.entry:visible').count(),100);
await p.fill('#search','42');assert.equal(await p.locator('.entry:visible').count(),1);
await p.click('#clear');await p.selectOption('#subject','c14');assert.equal(await p.locator('.entry:visible').count(),9);
await p.goto(url('output/042-trapping-rain-water.html'));await p.screenshot({path:'tmp/rain.png'});
await p.emulateMedia({media:'print'});
await p.goto(url('tmp/numbered.html'));
await p.pdf({path:'tmp/sample.pdf',printBackground:true,preferCSSPageSize:true,tagged:false});
const metrics=[];
for(const path of JSON.parse(fs.readFileSync("tmp/paths.json"))){
 await p.goto(url(path+'.html'));
 await p.evaluate(()=>document.fonts.ready);
 const current=await p.evaluate(()=>fit());
 if(path.endsWith('00'))fs.writeFileSync('tmp/rect.json',JSON.stringify(await p.evaluate(()=>Array.from(document.querySelectorAll('.coverlist a,.tocrow'),a=>{const r=a.getBoundingClientRect(),b=a.closest('.sheet').getBoundingClientRect();return [r.x/b.width,1-(r.bottom-b.y)/b.height,r.right/b.width,1-(r.top-b.y)/b.height]}))));metrics.push(...current);
 console.log(path,current.length,'min',Math.min(...current.map(j=>j.pt)));
 fs.writeFileSync('tmp/metrics.json',JSON.stringify(metrics));
 await p.pdf({path:path+'.pdf',printBackground:true,preferCSSPageSize:true,tagged:false,timeout:100000});
}
assert.deepStrictEqual(metrics.filter(x=>x.gap<12||x.wide||x.pt<9),[]);
}finally{await browser.close()}
})()

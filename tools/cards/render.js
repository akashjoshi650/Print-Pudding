const {chromium}=require('playwright');
const keys=process.argv.slice(2);
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:600,height:800}});
for(const k of keys){
 await p.goto('http://localhost:8765/gen.html#'+k);await p.waitForFunction(()=>document.title==='done');
 await p.pdf({path:`out/${k}.pdf`,preferCSSPageSize:true,printBackground:true});
 await p.goto('about:blank');
 await p.goto('http://localhost:8765/gen.html#'+k+',prev');await p.waitForFunction(()=>document.title==='done');
 await (await p.$('canvas')).screenshot({path:`out/${k}.png`});
 await p.goto('about:blank');
}
await b.close();})();

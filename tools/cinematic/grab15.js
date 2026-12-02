const {chromium}=require('playwright');(async()=>{
 const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
 const p=await b.newPage({viewport:{width:720,height:1280}});p.on('console',m=>console.log('page:',m.text()));p.on('pageerror',e=>console.log('ERR',e.message));
 await p.goto('http://127.0.0.1:8765/index15.html');await p.evaluate(()=>window.ready);await p.evaluate(()=>document.fonts.ready);
 const [a,z,step]=process.argv.slice(2).map(Number);require('fs').mkdirSync('frames15',{recursive:true});
 for(let f=a;f<z;f+=step){await p.evaluate(t=>window.renderAt(t),f/30);await p.screenshot({path:`frames15/f${String(f).padStart(4,'0')}.png`});}
 await b.close();})();

// node stills.js [names...]   needs NM=<node_modules with three + @fontsource/montserrat>
const {chromium}=require('playwright'),http=require('http'),fs=require('fs'),path=require('path');const NM=process.env.NM;
const T={'.js':'text/javascript','.html':'text/html','.woff2':'font/woff2'};
const sv=http.createServer((q,s)=>{const u=decodeURIComponent(q.url.split('?')[0]);const f=u.startsWith('/nm/')?path.join(NM,u.slice(4)):path.join(__dirname,u);fs.readFile(f,(e,d)=>{s.writeHead(e?404:200,{'content-type':T[path.extname(f)]||'application/octet-stream'});s.end(d)})}).listen(0,'127.0.0.1',async()=>{
 const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});const p=await b.newPage();p.on('pageerror',e=>console.log('ERR',e.message));p.on('console',m=>m.type()=='error'&&console.log(m.text()));
 await p.goto(`http://127.0.0.1:${sv.address().port}/stills.html`);await p.waitForFunction('window.ready',{timeout:20000});
 const all=['village','village_tall','lineup','max','fight','family','grandpa','neighbors'];for(const n of process.argv.length>2?process.argv.slice(2):all){const [W,H]=['lineup','village'].includes(n)?[1920,1080]:[1080,1920];await p.setViewportSize({width:W,height:H});await p.evaluate(a=>shot(...a),[n,W,H]);await p.screenshot({path:`${__dirname}/frames/${n}.png`});console.log(n)}
 await b.close();sv.close()});

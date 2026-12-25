// node render.js <outdir> t1,t2,...          → single frames
// node render.js <outdir> range fps i n      → every n-th chunk of the film (skips frames that exist)
const {chromium}=require('playwright'),http=require('http'),fs=require('fs'),path=require('path');const NM=process.env.NM,[out,what,fps,I,NN]=process.argv.slice(2);fs.mkdirSync(out,{recursive:true});
const T={'.js':'text/javascript','.html':'text/html','.woff2':'font/woff2'};
const sv=http.createServer((q,s)=>{const u=decodeURIComponent(q.url.split('?')[0]);const f=u.startsWith('/nm/')?path.join(NM,u.slice(4)):path.join(__dirname,u);fs.readFile(f,(e,d)=>{s.writeHead(e?404:200,{'content-type':T[path.extname(f)]||'application/octet-stream'});s.end(d)})}).listen(0,'127.0.0.1',async()=>{
 const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});const p=await b.newPage();let bad=0;p.on('pageerror',e=>{bad=1;console.log('ERR',e.stack)});p.on('console',m=>['error','warning'].includes(m.type())&&console.log(m.text().slice(0,600)));
 await p.goto(`http://127.0.0.1:${sv.address().port}/${process.env.PAGE||'film'}.html?hair=${process.env.HAIR||''}&q=${process.env.Q||1}`);await p.waitForFunction('window.ready',{timeout:120000}).catch(()=>{});if(bad){process.exit(1)}
 const save=async(t,f)=>{const a=Date.now();const d=await p.evaluate(t=>String(t).startsWith('cover')?cover(t):String(t).startsWith('dp')?dp(t):shoot1(t),t);fs.writeFileSync(f+'.tmp',Buffer.from(d.split(',')[1],'base64'));fs.renameSync(f+'.tmp',f);return Date.now()-a};
 if(what!='range'){for(const t of what.split(',')){if(t.startsWith('cover')||t.startsWith('dp')){console.log(t,await save(t,`${out}/${t}.jpg`));continue}console.log(t,await save(+t,`${out}/t${(+t).toFixed(2).padStart(5,'0')}.jpg`),'ms')}}
 else{const n=Math.round((process.env.DUR||47.5)*fps),C=24;let k=0,s=Date.now();for(let i=0;i<n;i++){if(Math.floor(i/C)%NN!=I)continue;const f=`${out}/${String(i).padStart(5,'0')}.jpg`;if(fs.existsSync(f))continue;await save(i/fps,f);if(++k%50==0)console.log(I,i,((Date.now()-s)/k|0)+'ms/f')}}
 await b.close();sv.close()});

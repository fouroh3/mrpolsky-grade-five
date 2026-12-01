// node tools/stories/shot.js <name> <w> <h> [query] [outfile]
const {chromium}=require('playwright');
(async()=>{const [name,w,h,q='',out]=process.argv.slice(2);
const b=await chromium.launch();const pg=await b.newPage({viewport:{width:+w,height:+h}});const errs=[];
pg.on('pageerror',e=>errs.push(String(e)));pg.on('console',m=>{if(m.type()==='error')errs.push(m.text())});
await pg.goto(`file:///home/user/mrpolsky-grade-five/site/interactives/${name}/index.html${q}`);await pg.waitForTimeout(1200);
const ov=await pg.evaluate('document.documentElement.scrollWidth>innerWidth||document.body.scrollHeight>innerHeight');
await pg.screenshot({path:out||`/tmp/${name}-${w}.png`});console.log('errors',errs.filter(e=>!/fonts|ERR_/.test(e)),'overflow',ov);await b.close()})();

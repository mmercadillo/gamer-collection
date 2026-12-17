const assert = require('node:assert/strict');
const fs = require('node:fs');
const vm = require('node:vm');
const html = fs.readFileSync('servicios/index.html', 'utf8');
const parts = [...html.matchAll(/<script>([\s\S]*?)<\/script>/g)].map(m=>m[1]);
const setup = parts.find(s=>s.includes('data-services-game-title'));
const all = parts.find(s=>s.includes("gtag('event','servicios_email_click'"));
assert(setup && all);
const start = all.indexOf("document.addEventListener('click',function(e){\n  var btn=");
const end = all.indexOf("\nif(typeof gtag", start);
assert(start>=0 && end>start);
const handlerScript = all.slice(start,end);
const slug='gabriel-knight-3-blood-of-the-sacred-blood-of-the-damned-bigbox';
function scene(query, analytics=true) {
  const events=[], timers=[];
  const data={};
  const context={hidden:true, setAttribute:(a,v)=>data[a]=v,getAttribute:a=>data[a]||null};
  const title={textContent:''}, mail={href:'mailto:contacto@pcgamearchive.org'};
  const doc={
    querySelector(selector){return {'[data-services-context]':context,'[data-services-game-title]':title,'[data-services-email]':mail}[selector]||null},
    addEventListener(type, cb){if(type==='click') this.click=cb;}
  };
  const ctx=vm.createContext({document:doc,window:{PCGA_ANALYTICS_ENABLED:analytics,PCGA_SEARCH_INDEX:[{url:'/juegos/'+slug+'/',titulo:'Gabriel Knight 3'}],setTimeout:cb=>timers.push(cb)},location:{pathname:'/servicios/',search:query,href:''},URLSearchParams,encodeURIComponent,gtag:(...x)=>events.push(x)});
  vm.runInContext(setup,ctx); vm.runInContext(handlerScript,ctx);
  function click(attrs){
    const link={getAttribute:a=>attrs[a]||null,matches:()=>false};
    let prevented=false;
    doc.click({target:{closest:s=>s==='a'?link:null},preventDefault:()=>{prevented=true;}});
    return prevented;
  }
  return {events,timers,context,title,mail,ctx,click};
}
let s=scene('?juego='+slug);
assert.equal(s.context.hidden,false);
assert.equal(s.title.textContent,'Gabriel Knight 3');
assert.match(s.mail.href,/Gabriel%20Knight%203/);
assert.equal(s.click({href:s.mail.href,'data-services-channel':'email'}),true);
assert.equal(s.events.length,1);
assert.equal(s.events[0][1],'servicios_email_click');
assert.equal(s.events[0][2].game_slug,slug);
s.events[0][2].event_callback(); s.timers[0]();
assert.equal(s.ctx.location.href,s.mail.href);
assert.equal(s.click({href:'https://www.threads.com/@pc_game_archive','data-services-channel':'threads'}),false);
assert.equal(s.events.length,2);
assert.equal(s.events[1][1],'servicios_social_click');
assert.equal(s.events[1][2].channel,'threads');
s.click({href:'/servicios/?juego='+slug,'data-services-game':'1','data-game-slug':slug,'data-game-title':'Gabriel Knight 3'});
assert.equal(s.events[2][1],'servicios_game_click');
assert.equal(s.events.length,3);
s=scene('?juego=no-existe');
assert.equal(s.context.hidden,true);
assert.equal(s.title.textContent,'');
s=scene('?juego=%3Cimg%3E');
assert.equal(s.context.hidden,true);
s=scene('?juego='+slug,false);
assert.equal(s.click({href:s.mail.href,'data-services-channel':'email'}),false);
assert.equal(s.events.length,0);
console.log('OK: contexto válido/incorrecto, enlaces, los tres eventos GA4, navegación correo y modo local sin medición.');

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

// El formulario genera un borrador local: no envía datos ni guarda consultas.
const formScript=parts.find(s=>s.includes('servicios_consulta_preparada'));
assert(formScript);
function simulatedForm(analytics=true, clipboard=true) {
  const events=[], copied=[], listeners={};
  function element(value='') {
    return {value,hidden:true,textContent:'',href:'',validation:'',focused:false,selected:false,
      setCustomValidity(msg){this.validation=msg},focus(){this.focused=true},select(){this.selected=true},scrollIntoView(){},
      addEventListener(type, cb){this[type]=cb;}};
  }
  const form=element(), type=element('general'), title=element(), media=element(), os=element(), problem=element(), draft=element(), preview=element(), email=element(), copy=element(), status=element();
  form.reportValidity=()=>!title.validation && !problem.validation;
  const context={hidden:false,getAttribute:()=>slug};
  const nodes={'[data-services-form]':form,'[data-services-form-type]':type,'[data-services-form-title]':title,'[data-services-form-media]':media,'[data-services-form-os]':os,'[data-services-form-problem]':problem,'[data-services-draft]':draft,'[data-services-preview]':preview,'[data-services-draft-email]':email,'[data-services-copy]':copy,'[data-services-copy-status]':status,'[data-services-context]':context};
  const choice={getAttribute:()=> 'compatibilidad',addEventListener:(type,cb)=>listeners[type]=cb};
  const ctx=vm.createContext({document:{querySelector:s=>nodes[s],querySelectorAll:()=>[choice]},window:{PCGA_ANALYTICS_ENABLED:analytics},location:{pathname:'/servicios/'},navigator:{clipboard:clipboard?{writeText:txt=>{copied.push(txt);return Promise.resolve()}}:undefined},gtag:(...x)=>events.push(x),encodeURIComponent});
  vm.runInContext(formScript,ctx);
  return {form,type,title,media,os,problem,draft,preview,email,copy,status,events,copied,choose:()=>listeners.click(),submit:()=>form.submit({preventDefault(){}})};
}
(async()=>{
  let f=simulatedForm();assert.equal(f.form.hidden,false);assert.equal(f.draft.hidden,true);
  f.choose();assert.equal(f.type.value,'compatibilidad');
  f.title.value='   ';f.problem.value='   ';f.submit();assert.equal(f.draft.hidden,true);assert(f.title.validation);assert(f.problem.validation);assert.equal(f.events.length,0);
  f.title.value='Sam & Max — edición';f.problem.value='Prueba privada\nError & texto';f.media.value='Disquetes';f.os.value='Windows 11';f.submit();
  assert.equal(f.draft.hidden,false);assert.equal(f.events.length,1);assert.equal(f.events[0][1],'servicios_consulta_preparada');assert.equal(f.events[0][2].service_type,'compatibilidad');
  const params=new URLSearchParams(f.email.href.split('?')[1]);
  assert.equal(params.get('subject'),'Consulta PCGA: Sam & Max — edición');assert.equal(params.get('body'),f.preview.value);assert.match(params.get('body'),/Prueba privada\nError & texto/);
  assert(!JSON.stringify(f.events).includes('Prueba privada'));assert(!JSON.stringify(f.events).includes('Sam & Max'));
  assert.equal(f.email.href.startsWith('mailto:contacto@pcgamearchive.org?'),true);
  f.copy.click();await Promise.resolve();assert.equal(f.copied.length,1);assert.match(f.copied[0],/Asunto: Consulta PCGA/);assert.match(f.status.textContent,/copiada/);assert.equal(f.events[1][1],'servicios_consulta_copiada');
  f.title.value='Otro juego';f.form.input({target:f.title});assert.equal(f.draft.hidden,true);assert.equal(f.preview.value,'');assert.equal(f.email.href,'mailto:contacto@pcgamearchive.org');
  f=simulatedForm(false,false);f.title.value='Otro';f.problem.value='Problema';f.submit();assert.equal(f.events.length,0);f.copy.click();assert.equal(f.preview.selected,true);assert.equal(f.events.length,0);
  console.log('OK: formulario local, selección de servicio, validación, privacidad, borrador mailto, copia y GA4 opcional.');
})().catch(err=>{console.error(err);process.exitCode=1;});

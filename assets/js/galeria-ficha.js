
/* Mejora progresiva: sin JS todos los enlaces conservan su fotografía original. */
(function(){
  'use strict';
  const gallery=document.querySelector('.piece-detail .piece-gallery');
  if(!gallery)return;
  const hero=gallery.querySelector('.hero-img');
  const open=gallery.querySelector('[data-gallery-open]');
  const caption=gallery.querySelector('[data-gallery-caption]');
  const thumbs=Array.from(gallery.querySelectorAll('[data-gallery-thumb]'));
  if(!open||!thumbs.length)return;
  const originalCaption=caption.textContent;
  const originalAlt=hero.alt;
  let index=0;
  let trigger=null;
  const dialog=document.createElement('dialog');
  if(typeof dialog.showModal!=='function')return;
  dialog.className='piece-lightbox';
  dialog.setAttribute('aria-label','Fotografía documental ampliada');
  dialog.innerHTML='<div class="piece-lightbox-bar"><strong aria-live="polite" data-count></strong><button type="button" data-close autofocus>Cerrar ×</button></div><img alt=""><div class="piece-lightbox-nav"><button type="button" data-prev>‹ Anterior</button><a target="_blank" rel="noopener">Abrir original ↗</a><button type="button" data-next>Siguiente ›</button></div>';
  document.body.appendChild(dialog);
  const expanded=dialog.querySelector('img');
  const original=dialog.querySelector('a');
  const prev=dialog.querySelector('[data-prev]');
  const next=dialog.querySelector('[data-next]');
  const count=dialog.querySelector('[data-count]');
  const close=dialog.querySelector('[data-close]');
  function select(i,scroll){
    if(i<0||i>=thumbs.length)return;
    const thumb=thumbs[i];
    index=i;
    const img=thumb.querySelector('img');
    // La ruta de cada foto ya está inventariada por el generador.
    hero.onerror=null;
    hero.classList.remove('missing');
    hero.src=thumb.href;
    hero.alt=i===0?originalAlt:img.alt;
    open.href=thumb.href;
    caption.textContent=i===0?originalCaption:thumb.getAttribute('aria-label');
    thumbs.forEach((a,n)=>{if(n===i)a.setAttribute('aria-current','true');else a.removeAttribute('aria-current');});
    if(scroll){
      const strip=thumb.parentElement.parentElement;
      const item=thumb.parentElement.getBoundingClientRect(), viewport=strip.getBoundingClientRect();
      if(item.left<viewport.left)strip.scrollLeft+=item.left-viewport.left;
      else if(item.right>viewport.right)strip.scrollLeft+=item.right-viewport.right;
      if(item.top<viewport.top)strip.scrollTop+=item.top-viewport.top;
      else if(item.bottom>viewport.bottom)strip.scrollTop+=item.bottom-viewport.bottom;
    }
    if(dialog.open)render();
  }
  function render(){
    expanded.src=thumbs[index].href;
    expanded.alt=thumbs[index].querySelector('img').alt;
    original.href=thumbs[index].href;
    count.textContent='Fotografía '+(index+1)+' de '+thumbs.length;
    prev.disabled=index===0;
    next.disabled=index===thumbs.length-1;
  }
  function plainClick(e){return e.button===0&&!e.metaKey&&!e.ctrlKey&&!e.shiftKey&&!e.altKey;}
  thumbs.forEach((a,i)=>a.addEventListener('click',e=>{
    if(!plainClick(e))return;
    if(a.querySelector('img').complete&&!a.querySelector('img').naturalWidth)return;
    e.preventDefault();select(i,false);
  }));
  open.addEventListener('click',e=>{
    if(!plainClick(e)||hero.classList.contains('missing'))return;
    e.preventDefault();trigger=open;dialog.showModal();render();close.focus();
  });
  close.addEventListener('click',()=>dialog.close());
  dialog.addEventListener('click',e=>{if(e.target===dialog)dialog.close();});
  dialog.addEventListener('close',()=>{if(trigger)trigger.focus();});
  prev.addEventListener('click',()=>select(index-1,true));
  next.addEventListener('click',()=>select(index+1,true));
  dialog.addEventListener('keydown',e=>{
    if(e.key==='ArrowLeft'){e.preventDefault();select(index-1,true);}
    if(e.key==='ArrowRight'){e.preventDefault();select(index+1,true);}
  });
  let touch=null;
  function swipe(el){
    el.addEventListener('touchstart',e=>{const t=e.changedTouches[0];touch={x:t.clientX,y:t.clientY};},{passive:true});
    el.addEventListener('touchend',e=>{
      if(!touch)return;
      const t=e.changedTouches[0], dx=t.clientX-touch.x,dy=t.clientY-touch.y;
      touch=null;
      if(Math.abs(dx)>45&&Math.abs(dx)>Math.abs(dy)*1.5)select(index+(dx<0?1:-1),true);
    },{passive:true});
  }
  swipe(expanded);
  swipe(hero);
})();

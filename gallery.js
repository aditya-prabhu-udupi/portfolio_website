(() => {
 const kn = document.documentElement.lang === 'kn';
 const labels = kn ? {close:'ಮುಚ್ಚಿ',prev:'ಹಿಂದಿನ ಚಿತ್ರ',next:'ಮುಂದಿನ ಚಿತ್ರ',view:'ಚಿತ್ರ ವೀಕ್ಷಿಸಿ',photos:'ಚಿತ್ರಗಳು'} : {close:'Close',prev:'Previous photo',next:'Next photo',view:'View photo',photos:'Photos'};
 const viewer = document.createElement('dialog'); viewer.id='photoViewer'; viewer.setAttribute('aria-label',labels.photos);
 viewer.innerHTML = `<div class="viewer-bar"><span id="viewerCount" aria-live="polite"></span><button type="button" data-close aria-label="${labels.close}">×</button></div><div class="viewer-stage"><button type="button" data-prev aria-label="${labels.prev}">‹</button><img alt=""><button type="button" data-next aria-label="${labels.next}">›</button></div><p class="viewer-caption"></p>`;
 document.body.append(viewer);
 let photos=[], index=0, opener;
 const image=viewer.querySelector('img'), prev=viewer.querySelector('[data-prev]'), next=viewer.querySelector('[data-next]');
 function render(){const photo=photos[index]; image.removeAttribute('data-fallback'); if(photo.dataset.fallback) image.dataset.fallback=photo.dataset.fallback; image.src=photo.currentSrc||photo.src; image.alt=photo.alt; viewer.querySelector('#viewerCount').textContent=`${index+1} / ${photos.length}`; viewer.querySelector('.viewer-caption').textContent=photo.alt; prev.disabled=index===0; next.disabled=index===photos.length-1;}
 function move(n){index=Math.max(0,Math.min(photos.length-1,index+n));render();}
 viewer.querySelector('[data-close]').onclick=()=>viewer.close(); prev.onclick=()=>move(-1); next.onclick=()=>move(1);
 viewer.addEventListener('keydown',e=>{if(e.key==='Escape'){e.stopPropagation();e.preventDefault();viewer.close();} if(e.key==='ArrowLeft')move(-1); if(e.key==='ArrowRight')move(1);});
 viewer.addEventListener('close',()=>opener?.focus({preventScroll:true}));
 let start; viewer.addEventListener('touchstart',e=>{start=e.changedTouches[0].clientX},{passive:true}); viewer.addEventListener('touchend',e=>{if(start==null)return;const delta=e.changedTouches[0].clientX-start;if(Math.abs(delta)>55)move(delta<0?1:-1);start=null},{passive:true});
 window.preparePhotoGallery = root => {
   const all=[...root.querySelectorAll('img.modal-image')]; if(!all.length)return;
   root.classList.toggle('has-photos',true);
   for(const parent of new Set(all.map(img=>img.parentElement))){
     const children=[...parent.children]; let run=[];
     const flush=()=>{if(!run.length)return;const grid=document.createElement('div');grid.className='photo-grid'+(run.length===1?' single-photo':'');run[0].before(grid);for(const img of run){const button=document.createElement('button');button.type='button';button.className='photo-thumb';button.setAttribute('aria-label',`${labels.view}: ${img.alt}`);img.loading='lazy';img.decoding='async';button.append(img);grid.append(button);button.onclick=()=>{photos=all;index=all.indexOf(img);opener=button;render();viewer.showModal();};}run=[];};
     for(const child of children){if(all.includes(child))run.push(child);else flush();}flush();
   }
 };
})();

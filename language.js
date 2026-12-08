(() => {
 const params = new URLSearchParams(location.search);
 let saved; try { saved = localStorage.getItem('portfolio-language'); } catch {}
 const lang = params.get('lang') === 'kn' || params.get('lang') === 'en' ? params.get('lang') : saved === 'kn' ? 'kn' : 'en';
 const template = document.getElementById('kannadaContent');
 if (lang === 'kn' && template) {
   const content = template.content.cloneNode(true);
   for (const node of [...document.body.children]) { if (node !== template && node.tagName !== 'SCRIPT') node.remove(); }
   document.body.insertBefore(content, template);
 }
 template?.remove(); document.documentElement.lang = lang;
 if (lang === 'kn') {
   const fonts = document.createElement('link');
   fonts.rel = 'stylesheet';
   fonts.href = 'https://fonts.googleapis.com/css2?family=Noto+Sans+Kannada:wght@400;500;600;700&family=Tiro+Kannada&display=swap';
   document.head.appendChild(fonts);
 }
 document.title = lang === 'kn' ? 'ಆದಿತ್ಯ ಪ್ರಭು' : 'Aditya Prabhu';
 try { localStorage.setItem('portfolio-language', lang); } catch {}
 document.getElementById('translateBtn')?.addEventListener('click', () => {
   const next = lang === 'en' ? 'kn' : 'en';
   const sections = [...document.querySelectorAll('main > [id]')];
   const current = sections.filter(s => s.getBoundingClientRect().top <= 110).pop() || sections[0];
   const url = new URL(location.href); url.searchParams.set('lang', next); url.hash = current?.id || 'intro';
   location.assign(url.href);
 });
})();

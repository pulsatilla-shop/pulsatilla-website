(function () {
  var doc = document, root = doc.documentElement;

  /* every page opens at its top, never at the previous scroll position */
  try { if ('scrollRestoration' in history) history.scrollRestoration = 'manual'; } catch (e) {}
  function toTop() { if (!location.hash) window.scrollTo(0, 0); }
  toTop();
  window.addEventListener('DOMContentLoaded', toTop);
  window.addEventListener('load', toTop);
  window.addEventListener('pageshow', toTop);

  root.classList.add('js');

  /* Berlin date + time, live */
  function berlin(opts) {
    try { return new Intl.DateTimeFormat('en-GB', Object.assign({ timeZone: 'Europe/Berlin' }, opts)).format(new Date()); }
    catch (e) { return ''; }
  }
  function tick() {
    var d = doc.getElementById('date');
    if (d) d.textContent = berlin({ weekday: 'long', day: 'numeric', month: 'long', year: 'numeric' });
    var c = doc.getElementById('clock');
    if (c) c.textContent = berlin({ hour: 'numeric', minute: '2-digit', hour12: true }).toUpperCase() + ' ' + (berlin({ timeZoneName: 'short' }).split(' ').pop() || 'CET');
    var i = doc.getElementById('infotime');
    if (i) i.textContent = berlin({ hour: 'numeric', minute: '2-digit', hour12: true }).toUpperCase();
  }
  tick(); setInterval(tick, 20000);

  /* Menu */
  var btn = doc.querySelector('.menu-btn'), menu = doc.getElementById('menu'),
      scrim = doc.querySelector('.scrim'), close = doc.querySelector('.menu-close');
  function openMenu() {
    menu.classList.add('open'); menu.setAttribute('aria-hidden', 'false'); btn.setAttribute('aria-expanded', 'true');
    scrim.hidden = false; requestAnimationFrame(function () { scrim.classList.add('on'); });
    close.focus();
  }
  function closeMenu() {
    menu.classList.remove('open'); menu.setAttribute('aria-hidden', 'true'); btn.setAttribute('aria-expanded', 'false');
    scrim.classList.remove('on'); setTimeout(function () { scrim.hidden = true; }, 400); btn.focus();
  }
  if (btn) {
    btn.addEventListener('click', openMenu);
    close.addEventListener('click', closeMenu);
    scrim.addEventListener('click', closeMenu);
    doc.addEventListener('keydown', function (e) { if (e.key === 'Escape' && menu.classList.contains('open')) closeMenu(); });
  }

  /* Header: white over the home hero, cream after */
  var header = doc.querySelector('.site-header'), hero = doc.querySelector('.hero');
  function headerState() {
    if (!hero || !header) return;
    var past = window.scrollY > hero.offsetHeight - 90;
    header.classList.toggle('solid', past);
  }
  headerState(); window.addEventListener('scroll', headerState, { passive: true });

  /* Copy email */
  doc.querySelectorAll('.copy-email').forEach(function (b) {
    b.addEventListener('click', function () {
      var email = b.getAttribute('data-email'), old = b.textContent;
      function done() { b.textContent = 'Copied'; setTimeout(function () { b.textContent = old; }, 1600); }
      if (navigator.clipboard && navigator.clipboard.writeText) { navigator.clipboard.writeText(email).then(done, function () { location.href = 'mailto:' + email; }); }
      else { location.href = 'mailto:' + email; }
    });
  });

  /* Library filter */
  var chips = doc.querySelectorAll('.chip');
  chips.forEach(function (c) {
    c.addEventListener('click', function () {
      chips.forEach(function (x) { x.classList.remove('on'); });
      c.classList.add('on');
      var f = c.getAttribute('data-f');
      doc.querySelectorAll('.lrow').forEach(function (r) { r.hidden = !(f === 'All' || r.getAttribute('data-k') === f); });
    });
  });

  /* One gentle fade as sections arrive */
  var items = doc.querySelectorAll('.reveal');
  if ('IntersectionObserver' in window) {
    var io = new IntersectionObserver(function (es) {
      es.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); } });
    }, { rootMargin: '0px 0px -8% 0px' });
    items.forEach(function (n) { io.observe(n); });
  } else { items.forEach(function (n) { n.classList.add('in'); }); }

  /* Newsletter form: honest until a real sign-up service is connected */
  var nl = doc.querySelector('.nl-form');
  if (nl) {
    nl.addEventListener('submit', function (e) {
      var status = doc.querySelector('.nl-status'), input = nl.querySelector('input');
      if (!input.value || !input.checkValidity()) { e.preventDefault(); status.textContent = 'Please enter a valid email address.'; input.focus(); return; }
      if (nl.getAttribute('data-live') !== '1') {
        e.preventDefault();
        status.textContent = 'Sign-up is not open yet. Write to ' + nl.getAttribute('data-email') + ' and I will add you.';
      }
    });
  }

  /* Image viewer for Gallery and Sketches */
  var thumbs = [].slice.call(doc.querySelectorAll('.masonry .lb-open'));
  if (thumbs.length && typeof HTMLDialogElement === 'function') {
    var dlg = doc.createElement('dialog'), idx = 0, opener = null;
    dlg.className = 'lightbox'; dlg.setAttribute('aria-label', 'Image viewer');
    dlg.innerHTML = '<button class="lb-close" aria-label="Close">Close</button>' +
      '<button class="lb-prev" aria-label="Previous image">&#8249;</button>' +
      '<figure><img alt=""></figure>' +
      '<button class="lb-next" aria-label="Next image">&#8250;</button><p class="lb-count"></p>';
    doc.body.appendChild(dlg);
    var big = dlg.querySelector('img'), count = dlg.querySelector('.lb-count');
    function show(i) {
      idx = (i + thumbs.length) % thumbs.length;
      var t = thumbs[idx].querySelector('img');
      big.src = t.currentSrc || t.src; big.alt = t.alt;
      count.textContent = (idx + 1) + ' / ' + thumbs.length;
    }
    thumbs.forEach(function (b, i) { b.addEventListener('click', function () { opener = b; show(i); dlg.showModal(); }); });
    dlg.querySelector('.lb-close').addEventListener('click', function () { dlg.close(); });
    dlg.querySelector('.lb-prev').addEventListener('click', function () { show(idx - 1); });
    dlg.querySelector('.lb-next').addEventListener('click', function () { show(idx + 1); });
    dlg.addEventListener('click', function (e) { if (e.target === dlg) dlg.close(); });
    dlg.addEventListener('keydown', function (e) {
      if (e.key === 'ArrowLeft') show(idx - 1);
      if (e.key === 'ArrowRight') show(idx + 1);
    });
    dlg.addEventListener('close', function () { if (opener) opener.focus(); });
  }
})();

/* journal: wind-blown page riffle */
(function(){
  var book=document.getElementById('book'); if(!book) return;
  var L=document.getElementById('pgL'),R=document.getElementById('pgR'),leaves=document.getElementById('leaves');
  var idx=R.innerHTML,state='index',busy=false;
  var mq=window.matchMedia('(max-width:760px)'),rm=window.matchMedia('(prefers-reduced-motion:reduce)');
  var N=7,DUR=640,STAG=70;
  function tpl(id){var t=document.getElementById(id);return t?t.innerHTML:''}
  function content(s){return s==='index'?{l:'',r:idx}:{l:tpl('t-a'+s+'-l'),r:tpl('t-a'+s+'-r')}}
  function focusIt(){
    var h=L.querySelector('h2');
    if(h){h.setAttribute('tabindex','-1');h.focus({preventScroll:true})}
    else{var b=R.querySelector('.toc-item');if(b)b.focus({preventScroll:true})}
  }
  function face(cls,html){var d=document.createElement('div');d.className='face '+cls;if(html)d.innerHTML=html;return d}
  function makeLeaf(i,dir,front,back){
    var el=document.createElement('div');el.className='leaf';
    el.style.setProperty('--dur',DUR+'ms');el.style.setProperty('--delay',(i*STAG)+'ms');
    el.style.setProperty('--tilt',((Math.random()*5-2.5)).toFixed(2)+'deg');
    el.style.zIndex=50-i;
    el.style.animation=(dir==='fwd'?'turnF':'turnB')+' '+DUR+'ms cubic-bezier(.42,.04,.35,1) '+(i*STAG)+'ms both';
    el.appendChild(front);el.appendChild(back);
    setTimeout(function(){el.style.zIndex=60+i},i*STAG+DUR*0.5);
    return el;
  }
  function go(to){
    if(busy||to===state)return;
    var n=content(to),fwd=(state==='index');
    if(mq.matches||rm.matches){
      book.setAttribute('data-state',to);L.innerHTML=n.l;R.innerHTML=n.r;R.scrollTop=0;state=to;
      book.classList.remove('fade');void book.offsetWidth;book.classList.add('fade');
      if(mq.matches)book.scrollIntoView({block:'start',behavior:rm.matches?'auto':'smooth'});
      focusIt();return;
    }
    busy=true;leaves.innerHTML='';
    var oldL=L.innerHTML,oldR=R.innerHTML,oldTocBg=(state==='index');
    for(var i=0;i<N;i++){
      var first=(i===0),last=(i===N-1),f,b;
      if(fwd){
        f=face('front'+(first?' toc-bg':''),first?oldR:'');
        b=face('back'+(last?' wc-bg':''),last?n.l:'');
      }else{
        f=face('front'+(last?' toc-bg':''),last?n.r:'');
        b=face('back'+(first?' wc-bg':''),first?oldL:'');
      }
      leaves.appendChild(makeLeaf(i,fwd?'fwd':'back',f,b));
    }
    if(fwd){book.setAttribute('data-state',to);R.innerHTML=n.r;R.scrollTop=0}
    else{L.innerHTML=n.l}
    setTimeout(function(){
      L.innerHTML=n.l;R.innerHTML=n.r;R.scrollTop=0;
      book.setAttribute('data-state',to);leaves.innerHTML='';state=to;busy=false;focusIt();
    },(N-1)*STAG+DUR+60);
  }
  book.addEventListener('click',function(e){
    var b=e.target.closest('[data-open]');if(!b)return;go(b.getAttribute('data-open'));
  });
  document.addEventListener('keydown',function(e){if(e.key==='Escape'&&state!=='index'&&!document.querySelector('.menu.open'))go('index')});
})();

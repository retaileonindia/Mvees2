{
const $ = (s, r = document) => r.querySelector(s), $$ = (s, r = document) => [...r.querySelectorAll(s)];
const RM = matchMedia('(prefers-reduced-motion: reduce)').matches;
const root = document.documentElement;

/* intro: once per visit */
const intro = $('#intro');
const ready = () => document.body.classList.add('ready');
if (intro) {
  let seen = false; try { seen = sessionStorage.getItem('mv-intro') === '1'; sessionStorage.setItem('mv-intro', '1'); } catch (e) {}
  if (seen || RM) { intro.classList.add('done'); ready(); }
  else setTimeout(() => { intro.classList.add('done'); setTimeout(ready, 250); }, 1500);
} else ready();

/* page transitions */
const veil = $('#veil');
addEventListener('pageshow', () => veil && veil.classList.remove('on'));
document.addEventListener('click', (e) => {
  const a = e.target.closest('a[href]');
  if (!a || !veil || RM || e.defaultPrevented || e.metaKey || e.ctrlKey || e.shiftKey || a.target) return;
  const u = new URL(a.href, location.href);
  if (u.origin !== location.origin || u.hash && u.pathname === location.pathname) return;
  e.preventDefault(); veil.classList.add('on'); setTimeout(() => { location.href = u.href; }, 380);
});

/* pointer parallax on hero */
const hero = $('.xhero');
if (hero && !RM) {
  hero.addEventListener('pointermove', (e) => {
    const r = hero.getBoundingClientRect();
    hero.style.setProperty('--mx', ((e.clientX - r.left) / r.width - .5).toFixed(3));
    hero.style.setProperty('--my', ((e.clientY - r.top) / r.height - .5).toFixed(3));
  });
}

/* drag to turn */
const xb = $('#xb');
if (xb) {
  let sx = 0, on = false;
  xb.addEventListener('pointerdown', (e) => { on = true; sx = e.clientX; xb.classList.add('drag'); xb.setPointerCapture(e.pointerId); });
  xb.addEventListener('pointermove', (e) => { if (on) xb.style.setProperty('--rot', Math.max(-18, Math.min(18, (e.clientX - sx) * .1)).toFixed(1) + 'deg'); });
  const end = () => { if (!on) return; on = false; xb.classList.remove('drag'); xb.style.setProperty('--rot', '0deg'); };
  xb.addEventListener('pointerup', end); xb.addEventListener('pointercancel', end);
}

/* dust motes in the light */
const cv = $('.motes');
if (cv && !RM) {
  const cx = cv.getContext('2d'); let W, H, dpr, motes = [], vis = true;
  const size = () => { dpr = Math.min(devicePixelRatio || 1, 2); W = cv.clientWidth; H = cv.clientHeight; cv.width = W * dpr; cv.height = H * dpr; cx.setTransform(dpr, 0, 0, dpr, 0, 0); };
  size(); addEventListener('resize', size);
  const N = innerWidth < 700 ? 40 : 90;
  for (let i = 0; i < N; i++) motes.push({ x: Math.random(), y: Math.random(), r: Math.random() * 1.4 + .3, s: Math.random() * .00025 + .00008, p: Math.random() * 6.28, a: Math.random() * .5 + .15 });
  new IntersectionObserver((es) => { vis = es[0].isIntersecting; }).observe(cv);
  const tick = (t) => {
    if (vis) {
      cx.clearRect(0, 0, W, H);
      for (const m of motes) {
        m.y -= m.s; m.x += Math.sin(t / 3000 + m.p) * .00012;
        if (m.y < -.02) { m.y = 1.02; m.x = Math.random(); }
        const lx = m.x * W, ly = m.y * H;
        const d = Math.hypot(lx - W * .7, ly - H * .45) / (W * .5); // brighter near the light
        cx.globalAlpha = Math.max(0, m.a * (1.2 - d)) * (.6 + .4 * Math.sin(t / 900 + m.p));
        cx.fillStyle = '#F1E6D2'; cx.beginPath(); cx.arc(lx, ly, m.r, 0, 6.283); cx.fill();
      }
    }
    requestAnimationFrame(tick);
  };
  requestAnimationFrame(tick);
}

/* pinned story */
const story = $('#story');
if (story) {
  const chs = $$('.ch', story), rails = $$('.rail i', story);
  const upd = () => {
    const r = story.getBoundingClientRect(), span = story.offsetHeight - innerHeight;
    const t = Math.max(0, Math.min(1, -r.top / span));
    story.style.setProperty('--t', t.toFixed(4));
    story.style.setProperty('--warm', Math.max(0, Math.min(1, (t - .25) / .6)).toFixed(3));
    const k = Math.min(chs.length - 1, Math.floor(t * chs.length * .999));
    chs.forEach((c, i) => c.classList.toggle('on', i === k && r.top < innerHeight * .5 && r.bottom > innerHeight * .5));
    rails.forEach((x, i) => x.classList.toggle('on', i <= k));
  };
  addEventListener('scroll', upd, { passive: true }); addEventListener('resize', upd); upd();
}

/* horizontal gallery */
const hr = $('#hrail');
if (hr) {
  const items = $$('.gc', hr), ct = $('#gct'), n = items.length - 1;
  const step = () => items[0].getBoundingClientRect().width + parseFloat(getComputedStyle(hr).columnGap || 20);
  const idx = () => Math.min(n - 1, Math.round(hr.scrollLeft / step()));
  hr.addEventListener('scroll', () => { ct.textContent = String(idx() + 1).padStart(2, '0') + ' / ' + String(n).padStart(2, '0'); }, { passive: true });
  $$('[data-g]').forEach((b) => b.addEventListener('click', () => hr.scrollBy({ left: step() * Number(b.dataset.g), behavior: RM ? 'auto' : 'smooth' })));
  let down = false, sx = 0, sl = 0, moved = 0;
  hr.addEventListener('pointerdown', (e) => { if (e.pointerType !== 'mouse') return; down = true; moved = 0; sx = e.clientX; sl = hr.scrollLeft; });
  addEventListener('pointermove', (e) => { if (!down) return; const dx = e.clientX - sx; moved = Math.abs(dx); if (moved > 4) hr.classList.add('grabbing'); hr.scrollLeft = sl - dx; });
  addEventListener('pointerup', () => { if (!down) return; down = false; hr.classList.remove('grabbing'); hr.scrollBy({ left: 0 }); });
  hr.addEventListener('click', (e) => { if (moved > 6) { e.preventDefault(); e.stopPropagation(); moved = 0; } }, true);
}

/* liquid ingredient panels */
$$('[data-liquids]').forEach((g) => {
  const ps = $$('.lq', g);
  const open = (p) => ps.forEach((x) => { x.classList.toggle('on', x === p); x.setAttribute('aria-expanded', x === p); });
  ps.forEach((p) => { p.addEventListener('click', () => open(p)); if (matchMedia('(hover:hover)').matches) p.addEventListener('mouseenter', () => open(p)); });
});

/* ritual: dawn and night */
const rit = $('.rit2');
if (rit) $$('[data-tab]', rit).forEach((b) => b.addEventListener('click', () => {
  rit.dataset.mode = b.dataset.tab; $('#rclock').textContent = b.dataset.tab === 'am' ? '7:00' : '22:00';
  $$('[data-panel]', rit).forEach((p) => { if (!p.hidden) { p.querySelectorAll('.step').forEach((s) => { s.style.animation = 'none'; s.offsetHeight; s.style.animation = ''; }); } });
}));

/* image reveals */
if ('IntersectionObserver' in window) {
  const io = new IntersectionObserver((es) => es.forEach((x) => { if (x.isIntersecting) { $$(':scope > .reveal-img', x.target).forEach((r) => r.classList.add('in')); io.unobserve(x.target); } }), { threshold: .15 });
  [...new Set($$('.reveal-img').map((el) => el.parentElement))].forEach((el) => io.observe(el));
} else $$('.reveal-img').forEach((el) => el.classList.add('in'));
}

{
const P = window.MV_PRODUCTS || {};
const FREE = 999;
const $ = (s, r = document) => r.querySelector(s);
const $$ = (s, r = document) => [...r.querySelectorAll(s)];
const inr = (n) => '₹' + n.toLocaleString('en-IN');
const esc = (s) => String(s).replace(/[&<>"']/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
const thumb = (p) => p.img ? `<img src="${p.img}" alt="" loading="lazy">` : `<div class="ph" style="height:100%"><span>${esc(p.name)}</span></div>`;

/* ---------- bag (kept in this browser) ---------- */
const load = () => { try { return JSON.parse(localStorage.getItem('mvees-bag') || '{}') || {}; } catch (e) { return {}; } };
const save = (b) => { try { localStorage.setItem('mvees-bag', JSON.stringify(b)); } catch (e) {} };
let bag = load();
const lines = () => Object.keys(bag).filter((id) => P[id]).map((id) => ({ ...P[id], q: bag[id], total: P[id].price * bag[id] }));
const subtotal = () => lines().reduce((a, l) => a + l.total, 0);
const count = () => lines().reduce((a, l) => a + l.q, 0);
function setQty(id, q) { if (q <= 0) delete bag[id]; else bag[id] = q; save(bag); renderAll(); }
function add(id, n = 1, open = true) { bag[id] = (bag[id] || 0) + n; save(bag); renderAll(); if (open) openDrawer(); }
window.mvAdd = add;

function shipHtml(sub) {
  const left = Math.max(0, FREE - sub), pct = Math.min(100, Math.round(sub / FREE * 100));
  return `<div class="ship">${left ? `Add ${inr(left)} more for complimentary shipping` : 'Complimentary shipping on this order'}<div class="bar"><i style="width:${pct}%"></i></div></div>`;
}
function lineHtml(l) {
  return `<div class="line"><a class="th" href="/products/${l.slug}">${thumb(l)}</a><div><b>${esc(l.name)}</b><span class="sm">${inr(l.price)}${l.size ? ' · ' + esc(l.size) : ''}</span></div>
  <div class="qty" data-id="${l.id}"><button type="button" data-d="-1" aria-label="One less">−</button><span>${l.q}</span><button type="button" data-d="1" aria-label="One more">+</button></div></div>`;
}
function renderDrawer() {
  const d = $('#drawer'); if (!d) return;
  const ls = lines(), sub = subtotal();
  $('.bd', d).innerHTML = ls.length ? shipHtml(sub) + ls.map(lineHtml).join('') :
    `<div style="padding:40px 0"><h3 style="margin-bottom:10px">Your bag is empty</h3><p class="small">A good place to begin is the Hybrid Sunscreen.</p><a class="btn ghost" href="/shop">Explore the collection</a></div>`;
  $('.ft', d).hidden = !ls.length;
  $('.ft .sub', d).textContent = inr(sub);
}
function renderCount() { $$('.count').forEach((c) => { c.textContent = count() || ''; }); }
function renderAll() { renderCount(); renderDrawer(); if (window.mvRenderBag) window.mvRenderBag(); }
document.addEventListener('click', (e) => {
  const q = e.target.closest('.qty[data-id] button');
  if (q) { const id = q.parentElement.dataset.id; setQty(id, (bag[id] || 0) + Number(q.dataset.d)); return; }
  const a = e.target.closest('[data-add]');
  if (a) { e.preventDefault(); add(a.dataset.add, Number(a.dataset.n || 1)); const t = a.textContent; a.textContent = 'Added'; setTimeout(() => { a.textContent = t; }, 1400); }
});

/* ---------- drawer, search, menu ---------- */
const scrim = $('#scrim');
function openDrawer() { $('#drawer').classList.add('on'); scrim.classList.add('on'); $('#drawer').setAttribute('aria-hidden', 'false'); $('#drawer .hd button').focus(); }
function closeAll() { $$('.drawer,.search,.scrim').forEach((x) => x.classList.remove('on')); $('#drawer') && $('#drawer').setAttribute('aria-hidden', 'true'); }
$$('[data-open=bag]').forEach((b) => b.addEventListener('click', openDrawer));
$$('[data-close]').forEach((b) => b.addEventListener('click', closeAll));
scrim && scrim.addEventListener('click', closeAll);
document.addEventListener('keydown', (e) => { if (e.key === 'Escape') closeAll(); });
const sbox = $('#search');
$$('[data-open=search]').forEach((b) => b.addEventListener('click', () => { sbox.classList.add('on'); scrim.classList.add('on'); setTimeout(() => $('input', sbox).focus(), 200); }));
if (sbox) {
  const inp = $('input', sbox), res = $('.results', sbox);
  const draw = () => {
    const t = inp.value.trim().toLowerCase();
    const hits = Object.values(P).filter((p) => !t || (p.name + ' ' + p.one + ' ' + p.cat + ' ' + p.key).toLowerCase().includes(t));
    res.innerHTML = hits.length ? hits.map((p) => `<a href="/products/${p.slug}">${esc(p.name)}<span>${inr(p.price)}</span></a>`).join('') : '<p class="small" style="padding:12px 0">Nothing found. Try “serum” or “rose”.</p>';
  };
  inp.addEventListener('input', draw); draw();
}
const mb = $('.menu-btn');
mb && mb.addEventListener('click', () => { const m = $('.mnav'); const o = m.classList.toggle('open'); mb.setAttribute('aria-expanded', o); });

/* ---------- header + reveal ---------- */
const hdr = $('.hdr');
const onScroll = () => hdr.classList.toggle('solid', scrollY > 30 || document.body.dataset.solid === '1');
addEventListener('scroll', onScroll, { passive: true }); onScroll();
if ('IntersectionObserver' in window) {
  const io = new IntersectionObserver((es) => es.forEach((x) => { if (x.isIntersecting) { x.target.classList.add('in'); io.unobserve(x.target); } }), { threshold: .12 });
  $$('.rv').forEach((el) => io.observe(el));
} else $$('.rv').forEach((el) => el.classList.add('in'));

/* ---------- hero bottle: drag to turn ---------- */
const bot = $('.bottle');
if (bot) {
  let sx = 0, on = false;
  bot.addEventListener('pointerdown', (e) => { on = true; sx = e.clientX; bot.classList.add('drag'); bot.setPointerCapture(e.pointerId); });
  bot.addEventListener('pointermove', (e) => { if (!on) return; const dx = e.clientX - sx; bot.style.transform = `rotate(${(dx * .12).toFixed(1)}deg) translateX(${(dx * .15).toFixed(1)}px)`; });
  const end = () => { if (!on) return; on = false; bot.classList.remove('drag'); bot.style.transform = ''; };
  bot.addEventListener('pointerup', end); bot.addEventListener('pointercancel', end);
}

/* ---------- ritual tabs ---------- */
$$('[data-tabs]').forEach((t) => {
  const btns = $$('button', t);
  btns.forEach((b) => b.addEventListener('click', () => {
    btns.forEach((x) => x.setAttribute('aria-selected', x === b));
    $$('[data-panel]').forEach((p) => { p.hidden = p.dataset.panel !== b.dataset.tab; });
  }));
});

/* ---------- quiz ---------- */
const qz = $('#quiz-box');
if (qz) {
  const Q = [
    { q: 'By midday, your skin feels…', k: 'type', o: [['Oily, especially the T-zone', 'oily'], ['Tight or a little dry', 'dry'], ['Oily in places, dry in others', 'combo'], ['Easily irritated', 'sens']] },
    { q: 'What would you most like to change?', k: 'goal', o: [['Dullness and uneven tone', 'glow'], ['Redness and stress', 'calm'], ['Sun exposure', 'sun'], ['Texture and pores', 'tex']] },
    { q: 'How much time do your mornings allow?', k: 'time', o: [['Two minutes', 'quick'], ['Around five minutes', 'mid'], ['I enjoy a full ritual', 'full'], ['It varies', 'mid']] }
  ];
  let i = 0; const a = {};
  const draw = () => {
    if (i < Q.length) {
      qz.innerHTML = `<div class="dots" aria-hidden="true">${Q.map((_, j) => `<i class="${j <= i ? 'on' : ''}"></i>`).join('')}</div><p class="small" style="margin-top:18px">Question ${i + 1} of ${Q.length}</p><p class="q">${Q[i].q}</p><div class="opts">${Q[i].o.map((o) => `<button type="button" class="opt" data-v="${o[1]}">${o[0]}</button>`).join('')}</div>`;
      $$('.opt', qz).forEach((b) => b.addEventListener('click', () => { a[Q[i].k] = b.dataset.v; i++; draw(); }));
    } else {
      const serum = a.goal === 'glow' ? 'gl' : 'ni';
      let ids = ['cl', serum, 'su'];
      if (a.time === 'quick') ids = ['cl', 'su'];
      if (a.time === 'full') ids = ['cl', 'ni', 'gl', 'su'];
      const title = { glow: 'A routine for brightness', calm: 'A routine to calm and balance', sun: 'A routine built around protection', tex: 'A routine for smoother texture' }[a.goal] || 'Your routine';
      const tot = ids.reduce((s, id) => s + P[id].price, 0);
      qz.innerHTML = `<p class="small">Our suggestion</p><p class="q">${title}</p><div class="grid result">${ids.map((id) => `<a class="card" href="/products/${P[id].slug}"><div class="pic">${thumb(P[id])}</div><h3>${esc(P[id].name)}</h3><span class="price">${inr(P[id].price)}</span></a>`).join('')}</div>
      <div style="display:flex;gap:16px;justify-content:center;flex-wrap:wrap;align-items:center"><button class="btn" type="button" id="qadd">Add the routine · ${inr(tot)}</button><button class="link" type="button" id="qre">Start again</button></div>`;
      $('#qadd').addEventListener('click', () => { ids.forEach((id) => add(id, 1, false)); openDrawer(); });
      $('#qre').addEventListener('click', () => { i = 0; draw(); });
    }
  };
  draw();
}

/* ---------- shop filters ---------- */
const sg = $('#shop-grid');
if (sg) {
  let cat = 'all', sort = 'ours';
  const order = Object.keys(P);
  const draw = () => {
    let items = Object.values(P).filter((p) => cat === 'all' || p.cat === cat);
    if (sort === 'low') items.sort((x, y) => x.price - y.price);
    if (sort === 'high') items.sort((x, y) => y.price - x.price);
    if (sort === 'ours') items.sort((x, y) => order.indexOf(x.id) - order.indexOf(y.id));
    $$('.card', sg).forEach((c) => { c.style.display = 'none'; });
    items.forEach((p) => { const c = sg.querySelector(`[data-id="${p.id}"]`); c.style.display = ''; sg.appendChild(c); });
    $('#shop-count').textContent = items.length + (items.length === 1 ? ' product' : ' products');
  };
  $$('[data-cat]').forEach((b) => b.addEventListener('click', () => { cat = b.dataset.cat; $$('[data-cat]').forEach((x) => x.setAttribute('aria-pressed', x === b)); draw(); }));
  $('#sort').addEventListener('change', (e) => { sort = e.target.value; draw(); });
  const want = new URLSearchParams(location.search).get('c');
  if (want) { const b = $(`[data-cat="${want}"]`); b && b.click(); } else draw();
}

/* ---------- product page ---------- */
const gal = $('.gallery');
if (gal) {
  $$('.thumbs button', gal).forEach((b) => b.addEventListener('click', () => {
    $$('.thumbs button', gal).forEach((x) => x.setAttribute('aria-pressed', x === b));
    $('.main', gal).innerHTML = b.innerHTML;
  }));
  const qn = $('#pqty'), ab = $('#padd');
  if (qn && ab) {
    let q = 1;
    $$('[data-pq]').forEach((b) => b.addEventListener('click', () => { q = Math.max(1, Math.min(9, q + Number(b.dataset.pq))); qn.textContent = q; ab.dataset.n = q; }));
  }
}

/* ---------- bag page ---------- */
const bp = $('#bag-page');
if (bp) {
  let step = 0, promo = false, order = null;
  const totals = () => { const sub = subtotal(), disc = promo ? Math.round(sub * .1) : 0, ship = sub === 0 || sub >= FREE ? 0 : 49; return { sub, disc, ship, total: sub - disc + ship }; };
  const sumHtml = (t, ls) => `<aside class="summary" aria-label="Order summary"><h2>Summary</h2>${ls.map((l) => `<div class="row small"><span>${l.q} × ${esc(l.name)}</span><span>${inr(l.total)}</span></div>`).join('')}
    <hr class="rule" style="margin:12px 0"><div class="row"><span>Subtotal</span><span>${inr(t.sub)}</span></div>${t.disc ? `<div class="row"><span>Welcome offer</span><span>−${inr(t.disc)}</span></div>` : ''}<div class="row"><span>Shipping</span><span>${t.ship ? inr(t.ship) : 'Complimentary'}</span></div>
    <div class="row total"><span>Total</span><span>${inr(t.total)}</span></div><p class="small" style="margin:6px 0 0">Prices include taxes.</p></aside>`;
  window.mvRenderBag = () => {
    const ls = lines(), t = totals();
    if (step === 3) {
      bp.innerHTML = `<div class="split"><div><h1>Thank you.</h1><p class="lede" style="margin-top:20px">Order ${order.no} is confirmed. We'll message you on WhatsApp and email as it's packed and sent.</p><p class="notice">This is a preview of the checkout. No payment was taken and no order was placed.</p><a class="btn ghost" href="/">Return home</a></div>${sumHtml(order.t, order.ls)}</div>`;
      return;
    }
    if (!ls.length) { bp.innerHTML = `<h1>Your bag is empty</h1><p class="lede" style="margin:20px 0 30px">Begin with the Hybrid Sunscreen, or explore the full collection.</p><a class="btn" href="/shop">Explore the collection</a>`; return; }
    let main = '';
    if (step === 0) main = `<h1 style="margin-bottom:30px">Your bag</h1>${shipHtml(t.sub)}${ls.map(lineHtml).join('')}
      <form id="promo" class="news" style="grid-template-columns:1fr;margin-top:30px"><label class="small" for="pc">Have a code?</label><div style="display:flex;border-bottom:1px solid var(--bone2)"><input id="pc" name="pc" placeholder="Enter code" style="flex:1;background:none;border:0;color:var(--bone);font-size:17px;padding:14px 0"><button class="link" type="submit">Apply</button></div><p class="small" id="pmsg" aria-live="polite" style="margin:8px 0 0">${promo ? 'Welcome offer applied: 10% off.' : ''}</p></form>
      <div style="margin-top:34px"><button class="btn" type="button" id="go1">Continue to delivery</button></div>`;
    if (step === 1) main = `<h1 style="margin-bottom:30px">Delivery</h1><form id="f1">
      <div class="two"><div class="field"><label for="n">Full name</label><input id="n" required autocomplete="name"></div><div class="field"><label for="ph">Mobile (for WhatsApp updates)</label><input id="ph" type="tel" required autocomplete="tel" inputmode="tel"></div></div>
      <div class="field"><label for="em">Email</label><input id="em" type="email" required autocomplete="email"></div>
      <div class="field"><label for="ad">Address</label><input id="ad" required autocomplete="street-address"></div>
      <div class="two"><div class="field"><label for="ci">City</label><input id="ci" required autocomplete="address-level2"></div><div class="field"><label for="pin">PIN code</label><input id="pin" required inputmode="numeric" autocomplete="postal-code"></div></div>
      <label class="check"><input type="checkbox" id="gift"> This is a gift: wrap it and include a note</label>
      <div class="field" id="giftnote" hidden><label for="gn">Your note</label><textarea id="gn" rows="3"></textarea></div>
      <p class="small">Estimated delivery: 3 to 5 working days.</p>
      <div style="display:flex;gap:16px;align-items:center;flex-wrap:wrap;margin-top:24px"><button class="btn" type="submit">Continue to payment</button><button class="link" type="button" id="b1">Back to bag</button></div></form>`;
    if (step === 2) main = `<h1 style="margin-bottom:30px">Payment</h1><fieldset class="pay" style="border:0;padding:0"><legend class="sr">Payment method</legend>
      <label><input type="radio" name="pm" value="upi" checked><span>UPI<small>Google Pay, PhonePe, Paytm and others</small></span></label>
      <label><input type="radio" name="pm" value="card"><span>Credit or debit card</span></label>
      <label><input type="radio" name="pm" value="nb"><span>Net banking</span></label>
      <label><input type="radio" name="pm" value="cod"><span>Pay on delivery</span></label></fieldset>
      <p class="notice">Preview only: payments are not connected yet.</p>
      <div style="display:flex;gap:16px;align-items:center;flex-wrap:wrap"><button class="btn" type="button" id="place">Place order · ${inr(t.total)}</button><button class="link" type="button" id="b2">Back to delivery</button></div>`;
    bp.innerHTML = `<p class="crumb">${['Bag', 'Delivery', 'Payment'].map((s, j) => j === step ? `<b style="color:var(--bone)">${s}</b>` : s).join('  ·  ')}</p><div class="co"><div>${main}</div>${sumHtml(t, ls)}</div>`;
    const top = () => scrollTo({ top: 0, behavior: 'smooth' });
    $('#go1') && $('#go1').addEventListener('click', () => { step = 1; window.mvRenderBag(); top(); });
    $('#promo') && $('#promo').addEventListener('submit', (e) => { e.preventDefault(); const v = $('#pc').value.trim().toUpperCase(); if (v === 'MVEES10') { promo = true; window.mvRenderBag(); } else $('#pmsg').textContent = v ? 'That code is not valid.' : ''; });
    $('#f1') && $('#f1').addEventListener('submit', (e) => { e.preventDefault(); step = 2; window.mvRenderBag(); top(); });
    $('#gift') && $('#gift').addEventListener('change', (e) => { $('#giftnote').hidden = !e.target.checked; });
    $('#b1') && $('#b1').addEventListener('click', () => { step = 0; window.mvRenderBag(); });
    $('#b2') && $('#b2').addEventListener('click', () => { step = 1; window.mvRenderBag(); });
    $('#place') && $('#place').addEventListener('click', () => { order = { no: 'MV' + String(Date.now()).slice(-6), t, ls }; bag = {}; save(bag); step = 3; renderAll(); top(); });
  };
}

/* ---------- newsletter ---------- */
$$('form[data-news]').forEach((f) => f.addEventListener('submit', (e) => { e.preventDefault(); f.outerHTML = '<p class="lede">Thank you. Your welcome code is on its way.</p>'; }));

renderAll();
}

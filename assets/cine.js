(() => {
  const $$ = (s) => [...document.querySelectorAll(s)];
  // split the big paragraph into words
  $$('[data-words] p').forEach((p) => { const hl = /^(one|calm|page,|Aurel)$/i; p.innerHTML = p.textContent.split(/\s+/).map((w) => `<span class="w${hl.test(w) ? ' hl' : ''}">${w}</span>`).join(' '); });
  const prog = (el) => { const r = el.getBoundingClientRect(), h = el.offsetHeight - innerHeight; return Math.max(0, Math.min(1, -r.top / (h || 1))); };
  const rise = $$('[data-rise]'), words = $$('[data-words]'), homes = $$('[data-homes]'), gal = $$('[data-gal]');
  let ticking = false;
  const frame = () => {
    ticking = false;
    rise.forEach((s) => { const p = prog(s); s.style.setProperty('--p', Math.min(1, p * 1.6).toFixed(3)); s.style.setProperty('--t', Math.max(0, 1 - p * 2.2).toFixed(3)); });
    words.forEach((s) => { const r = s.getBoundingClientRect(), p = Math.max(0, Math.min(1, (innerHeight * .75 - r.top) / (r.height * .8))), ws = s.querySelectorAll('.w'), n = Math.round(p * ws.length); ws.forEach((w, i) => w.classList.toggle('on', i < n)); });
    homes.forEach((s) => { const p = prog(s), steps = s.querySelectorAll('.cn-step'), i = Math.min(steps.length - 1, Math.floor(p * steps.length * .999));
      steps.forEach((x, k) => x.classList.toggle('on', k === i)); const sc = s.querySelector('.sc-focus'); if (sc) sc.dataset.step = i; s.querySelectorAll('.cn-dots i').forEach((x, k) => x.classList.toggle('on', k === i)); });
    gal.forEach((s) => { const t = s.querySelector('.cn-gtrack'); s.style.setProperty('--max', Math.max(0, t.scrollWidth - innerWidth) + 'px'); s.style.setProperty('--p', prog(s).toFixed(4)); });
  };
  const onScroll = () => { if (!ticking) { ticking = true; requestAnimationFrame(frame); } };
  addEventListener('scroll', onScroll, { passive: true }); addEventListener('resize', onScroll); frame();
  // compare slider
  $$('[data-cmp]').forEach((c) => { let drag = false; const set = (x) => { const r = c.getBoundingClientRect(); c.style.setProperty('--x', Math.max(2, Math.min(98, ((x - r.left) / r.width) * 100)) + '%'); };
    c.addEventListener('pointerdown', (e) => { drag = true; c.setPointerCapture(e.pointerId); set(e.clientX); }); c.addEventListener('pointermove', (e) => { if (drag || e.pointerType === 'mouse') set(e.clientX); }); c.addEventListener('pointerup', () => { drag = false; }); });
  // cursor glow on cards
  $$('[data-glow], .card').forEach((b) => b.addEventListener('pointermove', (e) => { const r = b.getBoundingClientRect(); b.style.setProperty('--mx', e.clientX - r.left + 'px'); b.style.setProperty('--my', e.clientY - r.top + 'px'); }));
  // reveals and counters
  const io = new IntersectionObserver((es) => es.forEach((e) => { if (!e.isIntersecting) return; e.target.classList.add('in'); io.unobserve(e.target);
    e.target.querySelectorAll && e.target.querySelectorAll('[data-to]').forEach((b) => { const to = +b.dataset.to, pre = b.dataset.pre || '', suf = b.dataset.suf || '', t0 = performance.now(); const step = (t) => { const k = Math.min(1, (t - t0) / 1600), v = Math.round(to * (1 - Math.pow(1 - k, 3))); b.textContent = pre + v + suf; if (k < 1) requestAnimationFrame(step); }; requestAnimationFrame(step); }); }), { threshold: .2 });
  $$('.cn-ch, .cn-b, .cn-cmp, .cn-sgrid > div, .cn-end .wrap > *, .cn-faq .sec').forEach((el, i) => { el.classList.add('cn-rv'); el.style.transitionDelay = (i % 4) * 0.08 + 's'; io.observe(el); });
  $$('[data-cncount]').forEach((el) => io.observe(el));
})();

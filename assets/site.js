/* ---------- waitlist ---------- */
// Signups go to the Aurel Google Form (responses land in its Google Sheet).
const FORM_ACTION = 'https://docs.google.com/forms/d/e/1FAIpQLSeiIXtE1IwFSqgSmrNwBXLkZsk2fEFBSgmYeBMOTJrQp6QZHg/formResponse';
const FORM_EMAIL_ENTRY = 'entry.950030382';
document.querySelectorAll('[data-form]').forEach((f) => {
  const msg = f.nextElementSibling;
  if (localStorage.getItem('aurelJoined') === '1' && msg) { msg.textContent = 'You’re already on the list. We’ll email you when Aurel is ready.'; msg.classList.add('ok'); }
  f.addEventListener('submit', async (e) => {
    e.preventDefault();
    const email = f.email.value.trim();
    if (f.website.value) return; // bot trap
    if (!/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(email)) { msg.className = 'signup-note err'; msg.textContent = 'That email doesn’t look quite right.'; return; }
    const btn = f.querySelector('button'); btn.disabled = true; btn.textContent = 'Joining…';
    try {
      await fetch(FORM_ACTION, { method: 'POST', mode: 'no-cors', body: new URLSearchParams({ [FORM_EMAIL_ENTRY]: email }) });
      try { localStorage.setItem('aurelJoined', '1'); } catch {}
      msg.className = 'signup-note ok'; msg.textContent = 'You’re on the list. One email when Aurel is ready.';
      f.reset(); btn.textContent = 'You’re in';
    } catch (err) {
      msg.className = 'signup-note err'; msg.textContent = 'That didn’t go through. Please try again in a moment.';
      btn.disabled = false; btn.textContent = 'Get early access';
    }
  });
});
document.querySelectorAll('[data-privacy]').forEach((a) => a.addEventListener('click', (e) => { e.preventDefault(); document.getElementById('pdlg').showModal(); }));

/* ---------- nav ---------- */
const nav = document.querySelector('.nav');
const onScroll = () => nav.classList.toggle('scrolled', scrollY > 8);
addEventListener('scroll', onScroll, { passive: true }); onScroll();
const cur = document.querySelector('.tabs [aria-current=page]');
if (cur && innerWidth < 980) cur.scrollIntoView({ inline: 'center', block: 'nearest' });

/* ---------- reveal ---------- */
const io = new IntersectionObserver((es) => es.forEach((e) => { if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); } }), { threshold: .12 });
document.querySelectorAll('.rv').forEach((el) => io.observe(el));

const still = matchMedia('(prefers-reduced-motion: reduce)').matches;
const fmtTime = (d) => d.toLocaleTimeString('en-US', { hour: 'numeric', minute: '2-digit' }).replace(/\s?[AP]M/i, '');
document.querySelectorAll('[data-clock]').forEach((el) => { const t = () => el.textContent = fmtTime(new Date()); t(); setInterval(t, 15000); });
document.querySelectorAll('[data-day]').forEach((el) => el.textContent = new Date().toLocaleDateString('en-US', { weekday: 'long', month: 'long', day: 'numeric' }));
document.querySelectorAll('[data-greet]').forEach((el) => { const h = new Date().getHours(); el.textContent = (h < 12 ? 'Good morning' : h < 18 ? 'Good afternoon' : 'Good evening') + ', Alex.'; });

/* ---------- home mock: address bar demo ---------- */
const omni = document.querySelector('[data-omni]');
if (omni) {
  const ty = omni.querySelector('b'), an = document.querySelector('[data-answer]');
  const ex = [['what’s due this week', 'Lab report · tomorrow   Calc quiz · Fri   Essay draft · Mon'], ['5 km to miles', '5 km = 3.11 miles'], ['next class', 'Chemistry at 9:30 · Room 214'], ['todo email ms. rivera fri', 'Added to your to-dos for Friday'], ['plan my week', '6 study blocks booked. Done the night before.']];
  let i = 0;
  const loop = () => {
    const [q, a] = ex[i++ % ex.length]; let c = 0; an.classList.remove('on'); ty.textContent = '';
    const step = () => { if (c <= q.length) { ty.textContent = q.slice(0, c++); setTimeout(step, 50 + Math.random() * 40); } else { an.textContent = a; an.classList.add('on'); setTimeout(loop, 2600); } };
    setTimeout(step, 600);
  };
  if (!still) setTimeout(loop, 1400); else { ty.textContent = ex[0][0]; an.textContent = ex[0][1]; an.classList.add('on'); }
  const sp = document.querySelector('[data-space]'), names = ['School', 'Business', 'Life']; let k = 0;
  if (sp && !still) setInterval(() => { sp.querySelector('span').textContent = names[++k % 3]; }, 3200);
  const chk = document.querySelector('[data-tick]');
  if (chk) setTimeout(() => chk.classList.add('done'), still ? 0 : 3200);
}

/* ---------- TV snow ---------- */
document.querySelectorAll('.tv .snow').forEach((s) => {
  if (still) return;
  for (let i = 0; i < 46; i++) { const f = document.createElement('i'); f.style.left = Math.random() * 100 + '%'; f.style.animationDuration = 7 + Math.random() * 9 + 's'; f.style.animationDelay = -Math.random() * 16 + 's'; f.style.opacity = .3 + Math.random() * .6; s.appendChild(f); }
});

/* ---------- focus ring ---------- */
document.querySelectorAll('[data-focus]').forEach((el) => {
  const c = el.querySelector('.prg'), tm = el.querySelector('.tm'), L = 2 * Math.PI * 90; c.style.strokeDasharray = L;
  let s = 25 * 60 - 7 * 60 - 12;
  const draw = () => { c.style.strokeDashoffset = L * (s / (25 * 60)); tm.textContent = Math.floor(s / 60) + ':' + String(s % 60).padStart(2, '0'); };
  draw(); if (!still) setInterval(() => { s = s > 0 ? s - 1 : 25 * 60; draw(); }, 1000);
});

/* ===================== Motion ===================== */
{
  const RM = still;
  // scroll progress bar
  const pb = document.createElement('div'); pb.className = 'progress'; document.body.appendChild(pb);

  // split headlines into words (keeps <em> and the dot)
  document.querySelectorAll('[data-split]').forEach((h) => {
    let i = 0;
    const walk = (node) => {
      [...node.childNodes].forEach((n) => {
        if (n.nodeType === 3) {
          const frag = document.createDocumentFragment();
          n.textContent.split(/(\s+)/).forEach((part) => {
            if (!part) return;
            if (/^\s+$/.test(part)) { frag.appendChild(document.createTextNode(part)); return; }
            const w = document.createElement('span'); w.className = 'w';
            const inner = document.createElement('i'); inner.textContent = part; inner.style.setProperty('--i', i++);
            w.appendChild(inner); frag.appendChild(w);
          });
          n.replaceWith(frag);
        } else if (n.nodeType === 1 && !n.classList.contains('dot')) walk(n);
        else if (n.nodeType === 1) { n.style.transition = 'opacity .6s ' + (i * 70 + 400) + 'ms'; }
      });
    };
    walk(h);
    const io2 = new IntersectionObserver((es) => es.forEach((e) => { if (e.isIntersecting) { h.classList.add('in'); io2.disconnect(); } }), { threshold: .2 });
    io2.observe(h);
  });

  // scrubbed statements: wrap words
  const scrubs = [...document.querySelectorAll('[data-scrub]')].map((el) => {
    const words = [];
    const walk = (node, em) => {
      [...node.childNodes].forEach((n) => {
        if (n.nodeType === 3) {
          const frag = document.createDocumentFragment();
          n.textContent.split(/(\s+)/).forEach((part) => {
            if (!part) return;
            if (/^\s+$/.test(part)) { frag.appendChild(document.createTextNode(part)); return; }
            const s = document.createElement('span'); s.className = 'sw' + (em ? ' em' : ''); s.textContent = part; words.push(s); frag.appendChild(s);
          });
          n.replaceWith(frag);
        } else if (n.nodeType === 1) walk(n, em || n.tagName === 'EM');
      });
    };
    walk(el, false);
    return { el, words };
  });

  // stagger reveals inside grids
  document.querySelectorAll('.grid, .rows, .beliefs').forEach((g) => [...g.children].forEach((c, i) => c.style.setProperty('--d', (i % 6) * 90 + 'ms')));

  // card spotlight
  document.querySelectorAll('.card').forEach((el) => el.addEventListener('pointermove', (e) => { const r = el.getBoundingClientRect(); el.style.setProperty('--mx', (e.clientX - r.left) + 'px'); el.style.setProperty('--my', (e.clientY - r.top) + 'px'); }));

  // compare + week + counters on view
  const once = (sel, fn, th = .3) => document.querySelectorAll(sel).forEach((el) => { const o = new IntersectionObserver((es) => { if (es[0].isIntersecting) { fn(el); o.disconnect(); } }, { threshold: th }); o.observe(el); });
  once('.compare', (el) => el.classList.add('in'));
  once('.week', (el) => el.classList.add('in'), .2);
  once('[data-count]', (el) => {
    const to = +el.dataset.count, pre = el.dataset.pre || '', dec = +(el.dataset.dec || 0), t0 = performance.now(), dur = 1600;
    const f = (t) => { const p = Math.min(1, (t - t0) / dur), v = to * (1 - Math.pow(1 - p, 3)); el.textContent = pre + v.toLocaleString('en-US', { minimumFractionDigits: dec, maximumFractionDigits: dec }); if (p < 1) requestAnimationFrame(f); };
    if (RM) el.textContent = pre + to.toLocaleString('en-US', { minimumFractionDigits: dec }); else requestAnimationFrame(f);
  });

  // pinned stories
  document.querySelectorAll('.story').forEach((st) => {
    const steps = [...st.querySelectorAll('.step')], scenes = [...st.querySelectorAll('[data-scene]')];
    const set = (k) => { steps.forEach((s, i) => s.classList.toggle('on', i === k)); scenes.forEach((s) => s.classList.toggle('on', +s.dataset.scene === k)); st.querySelectorAll('[data-tvs]').forEach((s) => s.classList.toggle('on', +s.dataset.tvs === k)); };
    set(0);
    const o = new IntersectionObserver((es) => es.forEach((e) => { if (e.isIntersecting) set(steps.indexOf(e.target)); }), { rootMargin: innerWidth < 900 ? '-62% 0px -30% 0px' : '-45% 0px -45% 0px' });
    steps.forEach((s) => o.observe(s));
    st._meter = st.querySelector('.meter i');
  });

  // drift rows + tilt + scrub + progress, on scroll
  const drifts = [...document.querySelectorAll('[data-drift]')];
  const tilts = [...document.querySelectorAll('[data-tilt]')];
  const stories = [...document.querySelectorAll('.story')];
  let ticking = false;
  const frame = () => {
    ticking = false;
    const vh = innerHeight, sy = scrollY, H = document.documentElement.scrollHeight - vh;
    pb.style.transform = `scaleX(${H > 0 ? sy / H : 0})`;
    if (RM) return;
    tilts.forEach((el) => { const r = el.parentElement.getBoundingClientRect(); const p = Math.max(0, Math.min(1, (vh - r.top) / (vh * .9))); el.style.transform = `rotateX(${(1 - p) * 16}deg) scale(${.9 + p * .1}) translateY(${(1 - p) * 30}px)`; });
    drifts.forEach((el) => { const r = el.parentElement.getBoundingClientRect(); const p = (vh - r.top) / (vh + r.height); el.style.transform = `translateX(${(p - .5) * +el.dataset.drift}px)`; });
    scrubs.forEach(({ el, words }) => { const r = el.getBoundingClientRect(); const p = Math.max(0, Math.min(1, (vh * .85 - r.top) / (r.height + vh * .35))); const n = Math.round(p * words.length); words.forEach((w, i) => w.classList.toggle('on', i < n)); });
    stories.forEach((st) => { if (!st._meter) return; const r = st.getBoundingClientRect(); const p = Math.max(0, Math.min(1, (vh * .5 - r.top) / r.height)); st._meter.style.height = p * 100 + '%'; });
  };
  addEventListener('scroll', () => { if (!ticking) { ticking = true; requestAnimationFrame(frame); } }, { passive: true });
  addEventListener('resize', frame); frame();
  if (RM) scrubs.forEach(({ words }) => words.forEach((w) => w.classList.add('on')));

  // TV focus ring inside story
  document.querySelectorAll('[data-tvring]').forEach((el) => {
    const c = el.querySelector('.prg'), b = el.querySelector('b'), L = 2 * Math.PI * 46; c.style.strokeDasharray = L; let s = 25 * 60 - 4 * 60;
    const d = () => { c.style.strokeDashoffset = L * (s / 1500); b.textContent = Math.floor(s / 60) + ':' + String(s % 60).padStart(2, '0'); };
    d(); if (!RM) setInterval(() => { s = s > 0 ? s - 1 : 1500; d(); }, 1000);
  });
}

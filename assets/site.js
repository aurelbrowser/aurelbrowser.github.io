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

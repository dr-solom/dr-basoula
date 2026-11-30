import { basoulaSVG, basoulaBubble } from './basoula.js';

/* ---------- tiny helpers ---------- */
export const $ = (s, r = document) => r.querySelector(s);
export const $$ = (s, r = document) => [...r.querySelectorAll(s)];
export const esc = (s = '') => String(s).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
export const qp = k => new URLSearchParams(location.search).get(k);

let toastTimer;
export function toast(msg) {
  let t = $('.toast');
  if (!t) { t = document.createElement('div'); t.className = 'toast'; document.body.appendChild(t); }
  t.textContent = msg; t.classList.add('on');
  clearTimeout(toastTimer); toastTimer = setTimeout(() => t.classList.remove('on'), 2200);
}

export function zoomable(root = document) {
  let z = $('.zoom');
  if (!z) {
    z = document.createElement('div'); z.className = 'zoom';
    z.innerHTML = '<img alt=""><button class="x">إغلاق</button>';
    document.body.appendChild(z);
    z.addEventListener('click', () => z.classList.remove('on'));
  }
  $$('.fig img', root).forEach(img => img.addEventListener('click', () => {
    $('img', z).src = img.src; z.classList.add('on');
  }));
}

/* ---------- progress store ---------- */
const KEY = 'basoula.progress.v1';
const blank = () => ({ v: 1, seen: {}, exams: {}, last: null, streak: { days: [], last: null }, settings: { lang: 'ar' }, created: Date.now() });

export const Store = {
  data: null,
  load() {
    if (this.data) return this.data;
    try { this.data = JSON.parse(localStorage.getItem(KEY)) || blank(); }
    catch (e) { this.data = blank(); }
    this.data.seen ||= {}; this.data.exams ||= {}; this.data.streak ||= { days: [], last: null };
    this.data.settings ||= { lang: 'ar' };
    return this.data;
  },
  save() { try { localStorage.setItem(KEY, JSON.stringify(this.data)); } catch (e) { /* private mode */ } },
  lang() { return this.load().settings.lang; },
  setLang(l) { this.load().settings.lang = l; this.save(); document.body.classList.toggle('lang-en', l === 'en'); },
  touchStreak() {
    const d = this.load(), today = new Date().toISOString().slice(0, 10);
    if (!d.streak.days.includes(today)) d.streak.days.push(today);
    d.streak.last = today;
    d.streak.days = d.streak.days.slice(-400);
    this.save();
  },
  ch(book, ch) {
    const d = this.load();
    d.seen[book] ||= {}; d.seen[book][ch] ||= { s: [], q: 0, t: 0 };
    return d.seen[book][ch];
  },
  markSection(book, ch, idx, on) {
    const c = this.ch(book, ch);
    const s = new Set(c.s);
    on ? s.add(idx) : s.delete(idx);
    c.s = [...s].sort((a, b) => a - b); c.t = Date.now();
    this.touchStreak(); this.save();
  },
  setQuiz(book, ch, pct) {
    const c = this.ch(book, ch);
    c.q = Math.max(c.q || 0, Math.round(pct)); c.t = Date.now();
    this.touchStreak(); this.save();
  },
  setExam(book, examId, pct, total) {
    const d = this.load();
    d.exams[book] ||= {};
    const e = d.exams[book][examId] || { best: 0, attempts: 0, history: [] };
    e.attempts++; e.best = Math.max(e.best, Math.round(pct)); e.total = total; e.t = Date.now();
    e.history.push({ t: Date.now(), pct: Math.round(pct) }); e.history = e.history.slice(-12);
    d.exams[book][examId] = e;
    this.touchStreak(); this.save();
  },
  theme() { try { return localStorage.getItem('basoula.theme') || 'light'; } catch (e) { return 'light'; } },
  setTheme(t) { try { localStorage.setItem('basoula.theme', t); } catch (e) {} document.documentElement.dataset.theme = t; },
  setLast(book, ch) { this.load().last = { book, ch, t: Date.now() }; this.save(); },
  chapterPct(book, chapter) {
    const c = this.ch(book, chapter.id);
    const n = chapter.sections.length || 1;
    const read = Math.min(c.s.length / n, 1);
    const quiz = chapter.quiz && chapter.quiz.length ? (c.q || 0) / 100 : 1;
    return Math.round((read * 0.85 + quiz * 0.15) * 100);
  },
  bookPctMeta(bookId, chapters) {
    if (!chapters || !chapters.length) return 0;
    const sum = chapters.reduce((a, c) => {
      const rec = this.ch(bookId, c.id);
      const read = Math.min((rec.s || []).length / (c.nsec || 1), 1);
      const quiz = c.nq ? (rec.q || 0) / 100 : 1;
      return a + (read * 0.85 + quiz * 0.15) * 100;
    }, 0);
    return Math.round(sum / chapters.length);
  },
  bookPct(book) {
    if (!book.chapters.length) return 0;
    const sum = book.chapters.reduce((a, c) => a + this.chapterPct(book.id, c), 0);
    return Math.round(sum / book.chapters.length);
  },
  exportCode() {
    const raw = JSON.stringify(this.load());
    return 'BSL1-' + btoa(unescape(encodeURIComponent(raw))).replace(/=+$/, '');
  },
  importCode(code) {
    try {
      const raw = decodeURIComponent(escape(atob(code.replace(/^BSL1-/, '').replace(/\s/g, ''))));
      const obj = JSON.parse(raw);
      if (!obj || typeof obj !== 'object') throw 0;
      this.data = obj; this.save(); return true;
    } catch (e) { return false; }
  },
  reset() { this.data = blank(); this.save(); }
};

/* ---------- data ---------- */
export async function loadBooks() {
  const r = await fetch('data/books.json', { cache: 'no-cache' });
  return r.json();
}
export async function loadBook(id) {
  const r = await fetch('data/' + id + '.json', { cache: 'no-cache' });
  return r.json();
}

/* ---------- shared chrome ---------- */
export function applyLangParam() {
  try {
    const q = new URLSearchParams(location.search).get('lang');
    if (q === 'en' || q === 'ar') { const d = Store.load(); d.settings.lang = q; Store.save(); }
  } catch (e) { /* ignore */ }
}

export function mountTop(opts = {}) {
  applyLangParam();
  const el = document.createElement('div');
  el.className = 'top';
  el.innerHTML = '<div class="top-in">' +
    (opts.back ? '<button class="back-btn" id="backBtn"><span class="ar-only">→ رجوع</span><span class="i18n">← Back</span></button>' : '') +
    '<a class="brand" href="index.html">' +
      '<span class="bs-avatar">' + basoulaSVG(38) + '</span>' +
      '<span class="brand-txt"><b>' + (opts.title || 'الطب في الجيب') + '</b><span>' + (opts.sub || 'مع د/بسوله') + '</span></span>' +
    '</a>' +
    '<span class="top-sp"></span>' + (opts.extra || '') +
    '<button class="icon-btn" id="themeBtn" title="فاتح / غامق">' + (Store.theme() === 'dark' ? '<svg viewBox="0 0 24 24" width="17" height="17" aria-hidden="true"><circle cx="12" cy="12" r="4.2" fill="none" stroke="currentColor" stroke-width="1.9"/><path d="M12 2.6v2.2M12 19.2v2.2M2.6 12h2.2M19.2 12h2.2M5.2 5.2l1.6 1.6M17.2 17.2l1.6 1.6M18.8 5.2l-1.6 1.6M6.8 17.2l-1.6 1.6" stroke="currentColor" stroke-width="1.7" stroke-linecap="round"/></svg>' : '<svg viewBox="0 0 24 24" width="17" height="17" aria-hidden="true"><path d="M20 14.5A8.5 8.5 0 1 1 9.5 4a6.8 6.8 0 0 0 10.5 10.5z" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linejoin="round"/></svg>') + '</button>' +
    '<button class="icon-btn" id="langBtn" title="عربي / English">' + (Store.lang() === 'en' ? 'ع' : 'EN') + '</button>' +
  '</div>';
  document.body.prepend(el);
  const bb = $('#backBtn');
  if (bb) bb.onclick = () => { if (history.length > 1) history.back(); else location.href = 'index.html'; };
  $('#themeBtn').onclick = () => {
    const next = Store.theme() === 'dark' ? 'light' : 'dark';
    Store.setTheme(next);
    $('#themeBtn').innerHTML = next === 'dark' ? '<svg viewBox="0 0 24 24" width="17" height="17" aria-hidden="true"><circle cx="12" cy="12" r="4.2" fill="none" stroke="currentColor" stroke-width="1.9"/><path d="M12 2.6v2.2M12 19.2v2.2M2.6 12h2.2M19.2 12h2.2M5.2 5.2l1.6 1.6M17.2 17.2l1.6 1.6M18.8 5.2l-1.6 1.6M6.8 17.2l-1.6 1.6" stroke="currentColor" stroke-width="1.7" stroke-linecap="round"/></svg>' : '<svg viewBox="0 0 24 24" width="17" height="17" aria-hidden="true"><path d="M20 14.5A8.5 8.5 0 1 1 9.5 4a6.8 6.8 0 0 0 10.5 10.5z" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linejoin="round"/></svg>';
  };
  $('#langBtn').onclick = () => {
    const next = Store.lang() === 'ar' ? 'en' : 'ar';
    Store.setLang(next);
    $('#langBtn').textContent = next === 'en' ? 'ع' : 'EN';
    toast(next === 'ar' ? 'الشرح بالعربي' : 'Explanation in English');
    document.dispatchEvent(new CustomEvent('langchange'));
  };
  document.body.classList.toggle('lang-en', Store.lang() === 'en');
}

export function mountNav(active) {
  const n = document.createElement('nav');
  n.className = 'nav';
  n.innerHTML = '<div class="nav-in">' +
    '<a href="index.html" class="' + (active === 'home' ? 'on' : '') + '"><span class="ic">🏠</span><span class="ar-only">الرئيسية</span><span class="i18n">Home</span></a>' +
    '<a href="progress.html" class="' + (active === 'prog' ? 'on' : '') + '"><span class="ic">📈</span><span class="ar-only">تقدمي</span><span class="i18n">Progress</span></a>' +
  '</div>';
  document.body.appendChild(n);
}

/* ---------- speech (device TTS, chunked for long Arabic text) ---------- */
let voices = [];
export function initSpeech() {
  if (!('speechSynthesis' in window)) return;
  const pick = () => { voices = speechSynthesis.getVoices(); };
  pick(); speechSynthesis.onvoiceschanged = pick;
}

function pickVoice(lang) {
  const want = (lang || 'ar-EG').toLowerCase();
  const base = want.slice(0, 2);
  const all = voices.length ? voices : (window.speechSynthesis ? speechSynthesis.getVoices() : []);
  const score = v => {
    const l = (v.lang || '').toLowerCase().replace('_', '-');
    let n = 0;
    if (l === want) n += 100;
    else if (l.startsWith(base)) n += 60;
    else return -1;
    if (/^ar-(eg|sa|ae|eg)/.test(l)) n += 10;
    if (v.localService) n += 5;
    if (/natural|neural|premium|enhanced/i.test(v.name || '')) n += 20;
    return n;
  };
  return all.map(v => [score(v), v]).filter(x => x[0] > 0).sort((a, b) => b[0] - a[0]).map(x => x[1])[0] || null;
}

function cleanForSpeech(text, lang) {
  let t = String(text || '')
    .replace(/<[^>]+>/g, ' ')
    .replace(/[\u2022\u25aa\u2756\u27a2\u25a0\u25cf]/g, '، ')
    .replace(/[«»"“”()\[\]{}]/g, ' ')
    .replace(/[▸▾►▶✓✔✗✘←→↩️🔊📈🏠✚]/g, ' ')
    .replace(/\s*[·•|/\\]\s*/g, '، ')
    .replace(/([a-zA-Z])\1{2,}/g, '$1');
  if ((lang || '').startsWith('ar')) t = t.replace(/[A-Za-z][A-Za-z0-9.\-']{2,}/g, ' ');
  else t = t.replace(/[\u0600-\u06FF]+/g, ' ');
  t = t.replace(/\s*([،,;:])\s*/g, '$1 ').replace(/\s+/g, ' ').trim();
  return t;
}

function chunkForSpeech(text, max = 170) {
  const parts = text.split(/(?<=[.!?؟،;:])\s+/);
  const out = [];
  let cur = '';
  for (const p of parts) {
    if (!p) continue;
    if ((cur + ' ' + p).trim().length > max && cur) { out.push(cur.trim()); cur = p; }
    else cur = (cur ? cur + ' ' : '') + p;
  }
  if (cur.trim()) out.push(cur.trim());
  return out.filter(x => x.length > 1);
}

export function stopSpeech() {
  if ('speechSynthesis' in window) { try { speechSynthesis.cancel(); } catch (e) {} }
}

export function speak(text, lang = 'ar-EG') {
  if (!('speechSynthesis' in window)) { toast('المتصفح ده مش بيدعم القراءة الصوتية'); return; }
  stopSpeech();
  const v = pickVoice(lang);
  const clean = cleanForSpeech(text, lang);
  const chunks = chunkForSpeech(clean);
  if (!chunks.length) { toast('مفيش نص يتقري هنا'); return; }
  const isAr = (lang || '').startsWith('ar');
  if (isAr && !v) { toast('جهازك مفيش فيه صوت عربي. نزّل صوت عربي من إعدادات الجهاز وجرب تاني'); return; }
  if (!isAr && !v) { toast('No English voice found on this device'); return; }

  // Chrome on Android stops a long utterance after ~15s; short chunks + a resume keep-alive fix that.
  let i = 0;
  const next = () => {
    if (i >= chunks.length) return;
    const u = new SpeechSynthesisUtterance(chunks[i++]);
    if (v) u.voice = v;
    u.lang = v ? v.lang : lang;
    u.rate = isAr ? 0.98 : 1.0;
    u.pitch = 1;
    u.onend = () => setTimeout(next, 60);
    u.onerror = () => setTimeout(next, 60);
    try { speechSynthesis.speak(u); } catch (e) { /* ignore */ }
    if (i === 1) {
      // keep-alive: nudge the engine so Chrome doesn't cut the queue
      clearInterval(window.__bsTtsKeep);
      window.__bsTtsKeep = setInterval(() => {
        try {
          if (speechSynthesis.speaking && speechSynthesis.paused) speechSynthesis.resume();
          if (!speechSynthesis.speaking) clearInterval(window.__bsTtsKeep);
        } catch (e) { clearInterval(window.__bsTtsKeep); }
      }, 5000);
    }
  };
  next();
}


/* ---------- pre-generated section audio (mp3 in audio/<lang>/) ---------- */
export function audioUrl(book, ci, si, lang, part) {
  return '../audio/' + (lang === 'en' ? 'en' : 'ar') + '/' + book + '_c' + ci + '_s' + si + '_p' + part + '.mp3';
}

export async function hasAudio(book, ci, si, lang) {
  try {
    const r = await fetch(audioUrl(book, ci, si, lang, 1), { method: 'HEAD', cache: 'no-cache' });
    return r.ok;
  } catch (e) { return false; }
}

export function mountPlayer(host, opts) {
  const { book, ci, si, lang } = opts;
  let part = 1, playing = false, raf = 0;
  const audio = new Audio();
  audio.preload = 'metadata';
  const el = document.createElement('div');
  el.className = 'apl';
  el.innerHTML =
    '<button class="apl-btn" type="button" aria-label="play">▶</button>' +
    '<div class="apl-track" role="slider" tabindex="0" aria-label="progress"><i></i></div>' +
    '<span class="apl-time">0:00</span>' +
    '<select class="apl-rate" aria-label="speed">' +
      '<option value="0.75">0.75x</option><option value="1" selected>1x</option>' +
      '<option value="1.25">1.25x</option><option value="1.5">1.5x</option></select>';
  host.innerHTML = '';
  host.appendChild(el);
  const btn = el.querySelector('.apl-btn'), track = el.querySelector('.apl-track'),
        fill = el.querySelector('.apl-track i'), time = el.querySelector('.apl-time'),
        rate = el.querySelector('.apl-rate');

  const fmt = t => {
    if (!isFinite(t)) return '0:00';
    const m = Math.floor(t / 60), sec = Math.floor(t % 60);
    return m + ':' + (sec < 10 ? '0' : '') + sec;
  };
  const paint = () => {
    const d = audio.duration || 0;
    fill.style.width = d ? (audio.currentTime / d * 100) + '%' : '0%';
    time.textContent = fmt(audio.currentTime) + (d ? ' / ' + fmt(d) : '');
  };
  const tick = () => { paint(); if (playing) raf = requestAnimationFrame(tick); };

  const load = (p) => { part = p; audio.src = audioUrl(book, ci, si, lang, p); };

  audio.addEventListener('play', () => { playing = true; btn.textContent = '❚❚'; tick(); });
  audio.addEventListener('pause', () => { playing = false; btn.textContent = '▶'; cancelAnimationFrame(raf); paint(); });
  audio.addEventListener('timeupdate', paint);
  audio.addEventListener('ended', async () => {
    const next = audioUrl(book, ci, si, lang, part + 1);
    try {
      const r = await fetch(next, { method: 'HEAD', cache: 'no-cache' });
      if (r.ok) { load(part + 1); audio.play(); return; }
    } catch (e) { /* fall through */ }
    playing = false; btn.textContent = '▶'; fill.style.width = '0%';
    time.textContent = '0:00'; audio.currentTime = 0;
  });
  audio.addEventListener('error', () => { playing = false; btn.textContent = '▶'; });

  btn.onclick = () => {
    if (!audio.src) load(1);
    if (audio.paused) audio.play(); else audio.pause();
  };
  track.onclick = (ev) => {
    const r = track.getBoundingClientRect();
    if (audio.duration) audio.currentTime = ((ev.clientX - r.left) / r.width) * audio.duration;
  };
  rate.onchange = () => { audio.playbackRate = +rate.value; };
  load(1);
  paint();
  return { audio, el };
}

export function pctRing(pct, size = 52, color = 'var(--green)') {
  const r = (size - 8) / 2, c = 2 * Math.PI * r;
  return '<div class="ring"><svg width="' + size + '" height="' + size + '">' +
    '<circle cx="' + size / 2 + '" cy="' + size / 2 + '" r="' + r + '" fill="none" stroke="var(--paper2)" stroke-width="6"/>' +
    '<circle cx="' + size / 2 + '" cy="' + size / 2 + '" r="' + r + '" fill="none" stroke="' + color + '" stroke-width="6" stroke-linecap="round" stroke-dasharray="' + c + '" stroke-dashoffset="' + (c * (1 - pct / 100)) + '"/>' +
    '</svg><span>' + pct + '%</span></div>';
}

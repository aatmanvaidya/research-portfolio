// @ts-nocheck
/*
 * Charts and interactions for the India story, ported from the standalone betting-apps blog
 * (betting-apps-blog/dist/index.html). The code is the blog's own, wrapped so that it runs inside a
 * SvelteKit page: data and the media folder come in as arguments, and everything it hooks onto the
 * window or document is removed again when the page unmounts.
 */
import * as d3 from 'd3';

/**
 * @param {{ MAN: any, IG: any, DER: any, A: string }} opts  A is the media folder, ending in "/".
 * @returns {() => void} cleanup
 */
export function mount({ MAN, IG, DER, A }) {
const ac = new AbortController();
let alive = true;
const observers = [];
const addEventListener = (type, fn, opts) => window.addEventListener(type, fn, { ...(typeof opts === 'object' ? opts : {}), signal: ac.signal });
const docOn = (type, fn) => document.addEventListener(type, fn, { signal: ac.signal });
const requestAnimationFrame = (fn) => (alive ? window.requestAnimationFrame(fn) : 0);
const setTimeout = (fn, ms) => (alive ? window.setTimeout(fn, ms) : 0);
class IntersectionObserver extends window.IntersectionObserver {
	constructor(...args) {
		super(...args);
		observers.push(this);
	}
}
const $ = (s, r = document) => r.querySelector(s);
const $$ = (s, r = document) => [...r.querySelectorAll(s)];
const C = { ink: '#231E1A', ink2: '#5B5148', ink3: '#8D8173', rule: '#CDBDA3', red: '#BE3226', blue: '#2C3F94', marigold: '#D8860A', card: '#FFFBF2' };
const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
const esc = s => String(s ?? '').replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
const nf = new Intl.NumberFormat('en-IN');
const nfi = new Intl.NumberFormat('en-US');
const pct = (v, d = 1) => (v < 0.1 && v > 0 ? v.toFixed(2) : v.toFixed(d)) + '%';
const redraws = [];
const onResize = fn => { redraws.push(fn); let t, w = innerWidth; addEventListener('resize', () => { clearTimeout(t); t = setTimeout(() => { if (innerWidth !== w) { w = innerWidth; fn(); } }, 150); }); };

/* ---------------- media helpers ---------------- */
const imgOf = name => { const m = MAN.ads[name]; return m.video ? `${A}video/${name}.webp` : `${A}${m.dir || 'ads'}/${name}.webp`; };
function ranLabel(m) {
  if (!m.start) return '';
  const mon = new Date(m.start + 'T00:00:00').toLocaleString('en-GB', { month: 'short', year: 'numeric' });
  return m.days ? `Ran ${m.days} day${m.days > 1 ? 's' : ''} · ${mon}` : `Started ${mon}`;
}
const hostOf = c => (c || '').replace(/^https?:\/\//, '').replace(/\/$/, '').split('/')[0];
const platName = { facebook: 'Facebook', instagram: 'Instagram', messenger: 'Messenger', audience_network: 'Audience Network', threads: 'Threads' };

function adCard(name, { cap = '', poster = '', badge = '' } = {}) {
  const m = MAN.ads[name];
  const fig = document.createElement('figure');
  fig.className = 'ad';
  const txt = [m.title, m.body].filter(Boolean).join(' · ');
  const initial = m.masked ? '·' : esc((m.page || '?').replace(/[^A-Za-z0-9]/g, '').slice(0, 1).toUpperCase());
  const media = m.video
    ? `<button class="ad-media vid" type="button" data-vid="${name}" aria-label="Play video ad">${badge}<img src="${A}video/${name}${poster}.webp" width="${m.w}" height="${m.h}" alt="" loading="lazy">${poster ? `<img class="orig" src="${A}video/${name}.webp" alt="" loading="lazy"><span class="hint">hover: original</span>` : ''}<span class="play">Play</span></button>`
    : `<button class="ad-media" type="button" data-zoom="${name}" aria-label="Enlarge ad">${badge}<img src="${imgOf(name)}" width="${m.w}" height="${m.h}" alt="Ad creative" loading="lazy"></button>`;
  fig.innerHTML = `<div class="ad-head"><span class="ad-av">${initial}</span><div style="min-width:0"><div class="ad-page${m.masked ? ' masked' : ''}">${esc(m.page)}</div><div class="ad-sub">Sponsored · ${esc(ranLabel(m))}</div></div></div>
    ${txt ? `<p class="ad-text">${esc(txt)}</p>` : ''}${media}
    <div class="ad-foot"><span>${esc(hostOf(m.cap) || 'no link shown')}</span><span>↗</span></div>
    ${cap ? `<figcaption>${cap}</figcaption>` : ''}`;
  return fig;
}
const IGX = {};
Object.entries(IG).forEach(([k, arr]) => arr.forEach(p => { IGX[p.f] = { ...p, tag: p.tag || k }; }));
function postCard(f, cap = '') {
  const p = IGX[f];
  const fig = document.createElement('figure');
  fig.className = 'post';
  fig.innerHTML = `<div class="tag">#${esc(p.tag)}</div>
    <button class="ad-media" type="button" data-zoom="ig:${f}" aria-label="Enlarge post" style="margin-top:.4rem">${p.ai ? '<span class="badge"><span class="stamp-s">AI-generated</span></span>' : ''}<img src="${A}ig/${f}.webp" alt="Instagram post" loading="lazy"></button>
    <figcaption>${p.n && p.n.length ? `<div class="stamps">${p.n.slice(0, 3).map(n => `<span class="stamp-s">${esc(n)}</span>`).join('')}</div>` : ''}${cap}</figcaption>`;
  return fig;
}

docOn('click', e => {
  const v = e.target.closest('[data-vid]');
  if (v) {
    const name = v.dataset.vid, m = MAN.ads[name];
    const vid = document.createElement('video');
    vid.src = `${A}video/${name}.mp4`; vid.controls = true; vid.playsInline = true; vid.autoplay = true;
    vid.setAttribute('width', m.w); vid.setAttribute('height', m.h);
    const wrap = document.createElement('div'); wrap.className = 'ad-media'; wrap.style.cursor = 'default';
    const badge = v.querySelector('.badge'); if (badge) wrap.appendChild(badge);
    wrap.appendChild(vid); v.replaceWith(wrap); vid.play().catch(() => {});
    return;
  }
  const z = e.target.closest('[data-zoom]');
  if (z) openLB(z.dataset.zoom);
});

const lb = $('#lb');
function openLB(key) {
  let media, text;
  if (key.startsWith('ig:')) {
    const f = key.slice(3), p = IGX[f];
    media = `<img src="${A}ig/${f}.webp" alt="">`;
    text = `<h5>Instagram · #${esc(p.tag)}</h5>${p.n && p.n.length ? `<div class="stamps">${p.n.map(n => `<span class="stamp-s">${esc(n)}</span>`).join('')}${p.ai ? '<span class="stamp-s">AI-generated</span>' : ''}</div>` : ''}<p>${esc(p.t)}</p><p class="src">Annotation note written by Gemini 2.5 Pro using the study’s codebook.</p>`;
  } else {
    const m = MAN.ads[key];
    media = m.video ? `<video src="${A}video/${key}.mp4" controls playsinline autoplay></video>` : `<img src="${imgOf(key)}" alt="">`;
    const plat = (m.plat || []).map(p => platName[p] || p).join(' · ');
    text = `<h5>Meta ad</h5><p><b>${esc(m.page)}</b><br><span class="src">${esc(ranLabel(m))}</span></p>${m.title || m.body ? `<p style="white-space:pre-line">${esc([m.title, m.body].filter(Boolean).join('\n'))}</p>` : ''}<p class="src">Links to ${esc(hostOf(m.cap) || '—')}<br>Ran on ${esc(plat)}</p>`;
  }
  $('#lbm').innerHTML = media; $('#lbt').innerHTML = text;
  lb.showModal ? lb.showModal() : lb.setAttribute('open', '');
}
$('#lbx').addEventListener('click', () => lb.close());
lb.addEventListener('click', e => { if (e.target === lb) lb.close(); });
lb.addEventListener('close', () => { $('#lbm').innerHTML = ''; });

/* ---------------- html bars ---------------- */
function hbars(el, rows, { max, fmt = v => pct(v), hot = () => false, sub = () => '', button = false, onPick } = {}) {
  const M = max ?? Math.max(...rows.map(r => r.v));
  el.innerHTML = '';
  rows.forEach((r, i) => {
    const node = document.createElement(button ? 'button' : 'div');
    node.className = 'hbar' + (hot(r, i) ? ' hot' : '');
    if (button) { node.type = 'button'; node.setAttribute('aria-pressed', 'false'); node.addEventListener('click', () => onPick(r, node)); }
    const s = sub(r, i);
    node.innerHTML = `<div class="lab"><span>${esc(r.k)}</span><b class="num">${fmt(r.v, r)}</b></div><div class="track"><div class="fill" style="width:0%;${r.color ? `background:${r.color}` : ''}"></div></div>${s ? `<div class="sub">${s}</div>` : ''}`;
    el.appendChild(node);
  });
  const go = () => $$('.fill', el).forEach((f, i) => f.style.width = (100 * rows[i].v / M) + '%');
  reduce ? go() : requestAnimationFrame(() => requestAnimationFrame(go));
}

/* ---------------- top bar ---------------- */
const chapters = $$('[data-chap]');
function onScroll() {
  const y = scrollY, h = document.documentElement.scrollHeight - innerHeight;
  $('#topbar').classList.toggle('on', y > innerHeight * 0.7);
  $('#topbar').inert = y <= innerHeight * 0.7;
  $('#pbar').style.width = (100 * y / h) + '%';
  let cur = '';
  for (const c of chapters) if (c.getBoundingClientRect().top < innerHeight * 0.35) cur = c.dataset.chap;
  $('#chap').textContent = cur;
}
addEventListener('scroll', onScroll, { passive: true }); onScroll();

/* ---------------- NARRATIVES ---------------- */
const NARR = [
  { id: 'easy', label: 'Easy money', paid: 99.39, org: 79.33, def: 'Small stakes shown turning into large, quick wins.', ex: [
    { a: 'invest200', cap: 'In Hindi: <b>“India’s first Aviator app. Invest ₹200 and earn ₹20,000 today.”</b> The ad’s own text describes a clicker app.' },
    { a: 'ipl_1win', cap: 'Text: <b>“Oye bhai, IPL 2025 is ON! … Kohli ke runs, Bumrah ke wickets! 500% bonus up to ₹80,400!”</b>' },
    { a: 'bc_deposit300', cap: 'One of <b>1,108 ads</b> pointing to bcgame-freespin.com.' } ] },
  { id: 'risk', label: 'Risk minimization', paid: 98.40, org: 78.24, def: 'Outcomes framed as safe, knowable, predictable or verified.', ex: [
    { a: 'aviator_89_hi', cap: 'In Hindi: <b>“₹10,000 bonus for all new players! India’s biggest hit. 89% chance of winning!”</b> The link caption reads google.play.com, which is not Google Play’s address.' },
    { a: 'tips_verified', cap: '<b>“VERIFIED · WE DELIVER”</b> stamped over a winning slip, with an invite to a Telegram group.' },
    { ig: 'fairplayfantasy_1', cap: '<b>“Apki freeze money ko 100% guaranty hamari.”</b> If your money gets frozen with us, we pay double. The pitch admits withdrawals freeze.' } ] },
  { id: 'income', label: 'Income source framing', paid: 23.40, org: 8.59, def: 'Betting presented as a livelihood or a daily income rather than leisure.', ex: [
    { a: 'plane_income', cap: 'A table converting an <b>“investment amount” into “daily income.”</b>' },
    { a: 'daily_profit', cap: '<b>“Daily profit up to 62.5%.”</b> Minimum deposit 8 USDT.' },
    { a: 'telegram_member_service', cap: 'The supply chain advertises too: an agency selling Telegram members for <b>colour trading and cricket prediction</b> channels.' } ] },
  { id: 'success', label: 'Success story manipulation', paid: 1.85, org: 11.43, def: 'Winners’ stories and testimonials used as proof that anyone can win.', ex: [
    { a: 'testimonial_350', cap: 'In Hindi: <b>“Ajit got a ₹350 bonus and won ₹6,00,000.”</b> A “total profit” counter climbs past ₹1 lakh.' },
    { ig: 'n_success_16', cap: '<b>“₹8,00,000. Win of the week.”</b>' },
    { ig: 'n_success_30', cap: '<b>“Multiply your wealth every time you play.”</b>' } ] },
  { id: 'addict', label: 'Addiction normalization', paid: 0.33, org: 9.74, def: 'Constant or compulsive play framed as normal, fun, or part of being a fan.', ex: [
    { ig: 'n_time_24', cap: '<b>“Cash out before you pass out!”</b>' },
    { ig: 'n_addict_34', cap: 'Free bets offered <b>“when you ran out of cash.”</b>' },
    { ig: 'n_addict_4', cap: '<b>“Simple to play but packed with strategy and real-money thrills.”</b>' } ] },
  { id: 'debt', label: 'Debt solution marketing', paid: 1.85, org: 0.42, def: 'Betting, or a “service”, pitched as the way to recover losses.', ex: [
    { a: 'loss_cover_hi', cap: 'In Hindi: <b>“Want to cover your losses with 10 minutes of hacking? Get in touch.”</b> You pay 30% of the winnings after withdrawal.' },
    { ig: 'colortrading_0', cap: '<b>“Saara loss recover ho jaega.”</b> All your losses will be recovered. “100% winning trick.”' },
    { ig: 'colortrading_5', cap: 'A “client review” screenshot: <b>“Loss recover gurrented.”</b>' } ] },
  { id: 'time', label: 'Time pressure', paid: 0.05, org: 3.49, def: 'Countdowns and limited-time offers that rush the decision.', ex: [
    { a: 'bc_72h', cap: '<b>“72H only. Get 1000%.”</b>' },
    { ig: 'n_time_5', cap: '<b>“Last chance!”</b>' },
    { ig: 'n_time_22', cap: '<b>“GT vs SRH live. Place your bets now!”</b>' } ] },
];
(function explorer() {
  const list = $('#nlist'), panel = $('#npanel');
  NARR.forEach((n, i) => {
    const b = document.createElement('button');
    b.className = 'nbtn'; b.type = 'button'; b.setAttribute('role', 'tab'); b.id = 'nt-' + n.id; b.setAttribute('aria-controls', 'npanel');
    b.innerHTML = `<span class="nl">${n.label}</span><span class="np num">${pct(n.paid)}</span><span class="mini"><i style="width:${n.paid}%"></i><i class="o" style="width:${n.org}%"></i></span>`;
    b.addEventListener('click', () => pick(i));
    b.addEventListener('keydown', e => {
      if (['ArrowDown', 'ArrowRight'].includes(e.key)) { e.preventDefault(); pick((i + 1) % NARR.length, true); }
      if (['ArrowUp', 'ArrowLeft'].includes(e.key)) { e.preventDefault(); pick((i - 1 + NARR.length) % NARR.length, true); }
    });
    list.appendChild(b);
  });
  function pick(i, focus) {
    const n = NARR[i];
    $$('.nbtn', list).forEach((b, j) => { b.setAttribute('aria-selected', j === i); b.tabIndex = j === i ? 0 : -1; });
    if (focus) $$('.nbtn', list)[i].focus();
    panel.setAttribute('aria-labelledby', 'nt-' + n.id);
    panel.innerHTML = `<h3>${n.label}</h3><p class="def">${n.def}</p><div class="pair"><div class="p"><b class="num">${pct(n.paid)}</b><span>of paid ads</span></div><div class="o"><b class="num">${pct(n.org)}</b><span>of Instagram posts</span></div></div><div class="grid-ex"></div>`;
    const g = $('.grid-ex', panel);
    n.ex.forEach(x => g.appendChild(x.a ? adCard(x.a, { cap: x.cap }) : postCard(x.ig, x.cap)));
  }
  pick(0);
})();

/* ---------------- CATEGORY WALL ---------------- */
(function wall() {
  const CATS = [
    ['casino', 'Casino games', 49.45, 'Slots, roulette, jackpots'],
    ['sports', 'Sports betting', 26.61, 'Winning slips, “sure” tips, IPL bonuses'],
    ['trading', 'Trading / crypto', 20.05, 'Bots, signals, “daily income” tables'],
    ['lottery', 'Lottery / jackpots', 18.90, 'Giveaways, prize pools, bingo'],
    ['prediction', 'Prediction games', 17.43, 'Aviator and colour prediction'],
    ['cards', 'Card games', 4.19, 'Blackjack, baccarat'],
    ['fantasy', 'Fantasy sports', 0.49, 'Fantasy cricket teams'],
  ];
  const el = $('#wall');
  const rot = i => ((i * 37) % 7 - 3) * 0.8;
  CATS.forEach(([k, label, v, sub], ci) => {
    const names = MAN.cat[k] || [];
    const one = (hidden) => names.map((n, i) => `<button class="poster" type="button" data-zoom="${n}" ${hidden ? 'tabindex="-1" aria-hidden="true"' : `aria-label="Open ${esc(label)} example ${i + 1}"`} style="transform:rotate(${rot(i + ci)}deg)"><img src="${A}cat/${n}.webp" alt="" loading="lazy"></button>`).join('');
    const reps = names.length < 5 ? 2 : 1;
    let first = '', second = '';
    for (let r = 0; r < reps; r++) { first += one(r > 0); second += one(true); }
    const row = document.createElement('div');
    row.className = 'wrow' + (k === 'trading' ? ' hot' : '');
    row.innerHTML = `<div><div class="lab">${label}<small>${sub}</small></div><div class="pc"><b class="num">${pct(v)}</b><span class="tr"><i style="width:${v / 50 * 100}%"></i></span></div></div>
      <div class="strip"><div class="trk" style="--dur:${Math.max(36, names.length * reps * 7)}s">${first}${second}</div></div>`;
    el.appendChild(row);
  });
})();

/* ---------------- FACES ---------------- */
(function faces() {
  const w = $('#vwall');
  const badge = t => `<span class="badge"><span class="stamp-s">${t}</span></span>`;
  [['df_kohli_news', 'Deepfake', 'A fake <b>Aaj Tak</b> segment. In Hindi, an AI-voiced Virat Kohli says the app lets you “spend less and earn the most,” and that “your money will automatically multiply.”'],
   ['df_ambani_news', 'Deepfake', 'A fake <b>India Today</b> banner: “Mukesh Ambani has launched his app with ₹80,000 bonus for everyone! Virat Kohli also gave his official commentary.”'],
   ['df_autoclicker', 'AI-manipulated', 'A public figure under an India Today logo. The video ends on a Google Play listing for <b>“Auto Clicker – Smart Auto Tap.”</b>'],
   ['df_kohli_slots', 'AI-manipulated', 'Kohli’s likeness composited over slot-machine footage: <b>“Super win,” “Total win.”</b>'],
  ].forEach(([n, t, c]) => w.appendChild(adCard(n, { cap: c, poster: '_duo', badge: badge(t) })));

})();

(function gantt() {
  const rows = [
    ['Kohli', '2024-12-16', '2024-12-17', 'Auto Click 3'], ['Kohli', '2025-03-27', '2025-03-29', 'File recovery V5 1002'],
    ['Kohli', '2025-03-27', '2025-04-18', 'File recovery V5 1002'], ['Kohli', '2025-03-31', '2025-04-12', 'Auto clicker 3103v4'],
    ['Kohli', '2025-04-04', '2025-04-11', 'File recovery V5 1002'],
    ['Ambani', '2024-12-17', '2024-12-18', 'Auto click v4 TDT'], ['Ambani', '2024-12-18', '2025-01-17', 'Auto click 1712'],
    ['Ambani', '2025-03-27', '2025-03-29', 'File recovery V5 1002'],
  ];
  const el = $('#gantt'), P = d3.timeParse('%Y-%m-%d');
  const render = () => {
    const W = el.clientWidth; if (!W) return; const narrow = W < 640, lw = narrow ? 0 : 250, rh = 28, top = 8;
    const H = top + rows.length * rh + 6 + (narrow ? rows.length * 15 : 0) + 30;
    const x = d3.scaleTime([P('2024-12-01'), P('2025-04-30')], [lw + 10, W - 10]);
    el.innerHTML = '';
    const svg = d3.select(el).append('svg').attr('class', 'b-chart').attr('viewBox', `0 0 ${W} ${H}`).attr('width', W).attr('height', H);
    x.ticks(d3.timeMonth.every(1)).forEach(t => {
      svg.append('line').attr('x1', x(t)).attr('x2', x(t)).attr('y1', top - 4).attr('y2', H - 24).attr('stroke', C.rule).attr('stroke-dasharray', '2 4');
      svg.append('text').attr('x', x(t) + 4).attr('y', H - 8).attr('font-size', 14).text(d3.timeFormat(t.getMonth() === 0 || t.getMonth() === 11 ? '%b %Y' : '%b')(t));
    });
    let y = top;
    rows.forEach((r, i) => {
      if (i === 5) { svg.append('line').attr('x1', 0).attr('x2', W).attr('y1', y + 2).attr('y2', y + 2).attr('stroke', C.ink3); y += 6; }
      const lab = `${r[0]} clip · ${r[3]}`;
      if (narrow) { svg.append('text').attr('x', 0).attr('y', y + 12).attr('font-size', 14).attr('fill', C.ink2).text(lab); y += 15; }
      else svg.append('text').attr('x', 0).attr('y', y + rh / 2 + 5).attr('font-size', 15).attr('fill', C.ink2).text(lab);
      const x0 = x(P(r[1])), x1 = Math.max(x0 + 5, x(d3.timeDay.offset(P(r[2]), 1)));
      svg.append('rect').attr('x', x0).attr('y', y + 6).attr('width', x1 - x0).attr('height', rh - 12).attr('rx', 2).attr('fill', r[0] === 'Kohli' ? C.red : C.marigold).attr('stroke', C.ink).attr('stroke-width', 1);
      y += rh;
    });
  };
  render(); onResize(render);
})();

/* ---------------- CRASH ---------------- */
const EDGE = 0.03;
const drawCrash = () => { const u = Math.random(); const c = (1 - EDGE) / (1 - u); return c < 1 ? 1 : Math.floor(c * 100) / 100; };
(function crashDemo() {
  const cv = $('#crashCanvas'), ctx = cv.getContext('2d'), hist = $('#hist'), rn = $('#roundNo');
  let W, H, dpr, round = 0;
  const pill = c => `<span class="${c >= 10 ? 'h' : c >= 2 ? 'm' : ''}">${c.toFixed(2)}x</span>`;
  const past = []; for (let i = 0; i < 18; i++) past.push(drawCrash());
  hist.innerHTML = past.map(pill).join('');
  const size = () => { dpr = devicePixelRatio || 1; W = cv.clientWidth; H = cv.clientHeight; cv.width = W * dpr; cv.height = H * dpr; };
  const R = Math.log(2) / 3.2;
  function plane(x, y) {
    ctx.save(); ctx.translate(x, y); ctx.rotate(-0.4); ctx.scale(1.3, 1.3);
    ctx.fillStyle = C.red; ctx.strokeStyle = C.ink; ctx.lineWidth = 1;
    ctx.beginPath(); ctx.moveTo(14, 0); ctx.lineTo(-10, -4); ctx.lineTo(-14, -10); ctx.lineTo(-16, -9); ctx.lineTo(-13, -2); ctx.lineTo(-16, 3); ctx.lineTo(-6, 3); ctx.lineTo(-2, 11); ctx.lineTo(2, 11); ctx.lineTo(0, 3); ctx.closePath(); ctx.fill(); ctx.stroke();
    ctx.restore();
  }
  function frame(t, crash, crashed) {
    ctx.setTransform(dpr, 0, 0, dpr, 0, 0); ctx.clearRect(0, 0, W, H);
    const pad = { l: 18, r: 34, t: 26, b: 24 };
    const tMax = Math.max(6, t * 1.15), mMax = Math.max(2, Math.exp(R * t) * 1.2);
    const X = s => pad.l + (W - pad.l - pad.r) * s / tMax;
    const Y = m => H - pad.b - (H - pad.t - pad.b) * (m - 1) / (mMax - 1);
    const steps = 80, ex = X(t), ey = Y(Math.exp(R * t));
    ctx.beginPath(); ctx.moveTo(X(0), Y(1)); for (let i = 1; i <= steps; i++) { const s = t * i / steps; ctx.lineTo(X(s), Y(Math.exp(R * s))); }
    ctx.lineTo(ex, H - pad.b); ctx.lineTo(X(0), H - pad.b); ctx.closePath();
    ctx.fillStyle = crashed ? 'rgba(141,129,115,.16)' : 'rgba(190,50,38,.16)'; ctx.fill();
    ctx.beginPath(); ctx.moveTo(X(0), Y(1)); for (let i = 1; i <= steps; i++) { const s = t * i / steps; ctx.lineTo(X(s), Y(Math.exp(R * s))); }
    ctx.strokeStyle = crashed ? C.ink3 : C.red; ctx.lineWidth = 3; ctx.lineCap = 'round'; ctx.stroke();
    if (!crashed) plane(ex, ey);
    const m = crashed ? crash : Math.exp(R * t);
    ctx.textAlign = 'center'; ctx.fillStyle = crashed ? C.red : C.ink;
    ctx.font = `700 ${Math.min(76, W / 6)}px Teko, Khand, "Arial Narrow", sans-serif`;
    ctx.fillText(m.toFixed(2) + 'x', W / 2, H / 2 + 20);
    if (crashed) { ctx.font = '700 22px Kalam, cursive'; ctx.fillStyle = C.red; ctx.save(); ctx.translate(W / 2, H / 2 - 38); ctx.rotate(-0.05); ctx.fillText('flew away!', 0, 0); ctx.restore(); }
  }
  let visible = false, idle = true, paused = reduce; const pauseButton = $("#crashPause"); pauseButton.disabled = reduce; if (reduce) pauseButton.textContent = "Animation off · reduced motion"; pauseButton.addEventListener("click", () => { paused=!paused; pauseButton.setAttribute("aria-pressed",String(paused)); pauseButton.textContent=paused?"Resume animation":"Pause animation"; if(!paused && visible && idle){idle=false;playRound();} });
  function playRound() {
    const crash = drawCrash(); round++; rn.textContent = 'Round ' + nf.format(round);
    const tc = Math.log(crash) / R, t0 = performance.now();
    const tick = now => {
      if (paused || !visible) { idle=true; return; }
      const t = Math.min(tc, (now - t0) / 1000 * 1.6);
      frame(t, crash, false);
      if (t < tc) requestAnimationFrame(tick);
      else {
        frame(tc, crash, true);
        past.unshift(crash); past.length = 18; hist.innerHTML = past.map(pill).join('');
        setTimeout(() => { if (visible && !paused) playRound(); else idle = true; }, 1700);
      }
    };
    requestAnimationFrame(tick);
  }
  size(); frame(Math.log(past[0]) / R, past[0], true);
  document.fonts?.ready.then(() => { if (idle) frame(Math.log(past[0]) / R, past[0], true); });
  onResize(() => { size(); frame(Math.log(past[0]) / R, past[0], true); });
  if (reduce) return;
  new IntersectionObserver(es => es.forEach(e => { visible = e.isIntersecting; if (visible && idle && !paused) { idle = false; playRound(); } })).observe(cv);
})();

(function sim() {
  const sl = $('#target'), cv = $('#simCanvas'), ctx = cv.getContext('2d');
  const toT = v => Math.round(Math.exp(Math.log(1.1) + (Math.log(20) - Math.log(1.1)) * v / 1000) * 100) / 100;
  const P = 1000, ROUNDS = 200, BET = 100, START = 10000, SHOW = 70;
  let paths = [], avg = [];
  function run() {
    const t = toT(+sl.value);
    $('#tval').textContent = t.toFixed(2) + 'x';
    sl.setAttribute('aria-valuetext', t.toFixed(2) + ' times the stake');
    $('#tprob').textContent = `wins ${((1 - EDGE) / t * 100).toFixed(1)}% of rounds`;
    paths = []; const finals = new Float64Array(P);
    const sums = new Float64Array(ROUNDS + 1); let wagers = 0;
    for (let p = 0; p < P; p++) {
      let b = START; const path = p < SHOW ? [b] : null; sums[0] += b;
      for (let r = 1; r <= ROUNDS; r++) {
        if (b >= BET) { wagers++; b -= BET; if (drawCrash() >= t) b += BET * t; }
        sums[r] += b; if (path) path.push(b);
      }
      finals[p] = b; if (path) paths.push(path);
    }
    avg = Array.from(sums, s => s / P);
    const ahead = finals.filter(v => v > START).length, busted = finals.filter(v => v < BET).length;
    const med = d3.median(finals) - START, total = d3.sum(finals) - START * P;
    $('#simstats').innerHTML = `
      <div><b class="num">${(100 * ahead / P).toFixed(1)}%</b><span>of players ended ahead by round 200${busted ? ` · ${(100 * busted / P).toFixed(1)}% went broke` : ''}</span></div>
      <div><b class="num" style="color:var(--red)">${med < 0 ? '−' : '+'}₹${nf.format(Math.abs(Math.round(med)))}</b><span>result for the median player</span></div>
      <div><b class="num">₹${nf.format(Math.round(-total))}</b><span>net house result from 1,000 players (expected loss over actual wagers ₹${nf.format(Math.round(wagers * BET * EDGE))})</span></div>`;
    draw();
  }
  function draw() {
    const dpr = devicePixelRatio || 1, W = cv.clientWidth, H = cv.clientHeight; if (!W || !H) return;
    cv.width = W * dpr; cv.height = H * dpr; ctx.setTransform(dpr, 0, 0, dpr, 0, 0); ctx.clearRect(0, 0, W, H);
    const pad = { l: 66, r: 14, t: 14, b: 30 };
    const all = paths.flat().sort(d3.ascending);
    const lo = Math.min(d3.quantile(all, .005), START * .8), hi = Math.max(all[all.length - 1], START * 1.2);
    const x = d3.scaleLinear([0, ROUNDS], [pad.l, W - pad.r]), y = d3.scaleLinear([lo, hi], [H - pad.b, pad.t]).nice();
    ctx.font = '600 13px Khand, "Arial Narrow", sans-serif'; ctx.fillStyle = C.ink2; ctx.textAlign = 'right'; ctx.textBaseline = 'middle';
    y.ticks(5).forEach(v => ctx.fillText('₹' + nf.format(v), pad.l - 8, y(v)));
    ctx.textAlign = 'center'; ctx.textBaseline = 'top';
    [0, 50, 100, 150, 200].forEach(v => ctx.fillText(v === 0 ? 'round 0' : v, x(v), H - pad.b + 8));
    ctx.save(); ctx.beginPath(); ctx.rect(pad.l, pad.t, W - pad.l - pad.r, H - pad.t - pad.b); ctx.clip();
    ctx.lineWidth = 1; ctx.globalAlpha = .22; ctx.strokeStyle = C.blue;
    paths.forEach(p => { ctx.beginPath(); p.forEach((v, i) => i ? ctx.lineTo(x(i), y(v)) : ctx.moveTo(x(i), y(v))); ctx.stroke(); });
    ctx.globalAlpha = 1; ctx.setLineDash([5, 5]); ctx.strokeStyle = C.ink; ctx.lineWidth = 1.2;
    ctx.beginPath(); ctx.moveTo(pad.l, y(START)); ctx.lineTo(W - pad.r, y(START)); ctx.stroke(); ctx.setLineDash([]);
    ctx.strokeStyle = C.red; ctx.lineWidth = 3.2; ctx.beginPath(); avg.forEach((v, i) => i ? ctx.lineTo(x(i), y(v)) : ctx.moveTo(x(i), y(v))); ctx.stroke();
    ctx.restore();
    const halo = (t, x0, y0, c) => { ctx.lineWidth = 5; ctx.strokeStyle = '#FCFAF4'; ctx.lineJoin = 'round'; ctx.strokeText(t, x0, y0); ctx.fillStyle = c; ctx.fillText(t, x0, y0); };
    ctx.font = '700 17px Kalam, cursive'; ctx.textBaseline = 'bottom';
    ctx.textAlign = 'right'; halo('average player', W - pad.r - 4, y(avg[ROUNDS]) + 24, C.red);
    ctx.textAlign = 'left'; halo('where everyone started', pad.l + 6, y(START) - 6, C.ink);
  }
  let t; sl.addEventListener('input', () => { clearTimeout(t); t = setTimeout(run, 60); });
  $('#rerun').addEventListener('click', run);
  onResize(draw);
  document.fonts?.ready.then(draw);
  run();
})();
$('#ad97').appendChild(adCard('aviator_97', { cap: 'Linked to <b>aviator-gamepride.online</b>. Ran for two days in May 2025.' }));

/* ---------------- CHURN ---------------- */
function colChart(el, data, { hiFn = () => false, annot, allLabels = false } = {}) {
  const render = () => {
    const W = el.clientWidth; if (!W) return; const H = Math.max(240, Math.min(300, W * .56));
    const m = { t: 28, r: 8, b: 34, l: 46 };
    const x = d3.scaleBand(data.map(d => d[0]), [m.l, W - m.r]).padding(.2);
    const y = d3.scaleLinear([0, d3.max(data, d => d[1])], [H - m.b, m.t]).nice();
    el.innerHTML = '';
    const svg = d3.select(el).append('svg').attr('class', 'b-chart').attr('viewBox', `0 0 ${W} ${H}`).attr('width', W).attr('height', H);
    svg.append('defs').append('marker').attr('id', 'arr').attr('viewBox', '0 0 10 10').attr('refX', 7).attr('refY', 5).attr('markerWidth', 7).attr('markerHeight', 7).attr('orient', 'auto').append('path').attr('d', 'M0,0 L10,5 L0,10').attr('fill', 'none').attr('stroke', C.red).attr('stroke-width', 1.6);
    svg.append('g').selectAll('line').data(y.ticks(4)).join('line').attr('x1', m.l).attr('x2', W - m.r).attr('y1', y).attr('y2', y).attr('stroke', C.rule).attr('stroke-dasharray', d => d ? '2 4' : null);
    svg.append('g').selectAll('text').data(y.ticks(4)).join('text').attr('x', m.l - 6).attr('y', d => y(d) + 5).attr('text-anchor', 'end').text(d => nfi.format(d));
    svg.append('g').selectAll('rect').data(data).join('rect')
      .attr('x', d => x(d[0])).attr('width', x.bandwidth()).attr('y', d => y(d[1])).attr('height', d => y(0) - y(d[1]))
      .attr('fill', (d, i) => hiFn(d, i) ? C.red : C.ink).attr('fill-opacity', (d, i) => hiFn(d, i) ? 1 : .82);
    const every = allLabels ? 1 : Math.ceil(data.length / Math.max(4, Math.floor(W / 52)));
    svg.append('g').selectAll('text').data(data).join('text').attr('x', d => x(d[0]) + x.bandwidth() / 2).attr('y', H - m.b + 18)
      .attr('text-anchor', 'middle').attr('font-size', allLabels && W < 520 ? 12 : 14).text((d, i) => i % every === 0 || i === data.length - 1 ? d[2] || d[0] : '');
    if (annot) annot(svg, { x, y, W, H, m });
  };
  render(); onResize(render);
}
(function churn() {
  const h = DER.hist, tot = DER.n_dur;
  colChart($('#lifeChart'), h.map(d => [d[0], d[1], d[0]]), { hiFn: (d, i) => i < 3, allLabels: true, annot: (svg, { x, y, W }) => {
    const c3 = h.slice(0, 3).reduce((a, d) => a + d[1], 0), c7 = h.slice(0, 7).reduce((a, d) => a + d[1], 0);
    const bx = x('4'), by = y(d3.max(h, d => d[1])), narrow = W < 520;
    const tx = narrow ? W - 6 : bx + 30, anchor = narrow ? 'end' : 'start';
    svg.append('text').attr('x', tx).attr('y', by + 4).attr('text-anchor', anchor).attr('font-family', 'Kalam, cursive').attr('font-size', narrow ? 15 : 18).attr('fill', C.red).text(`${Math.round(100 * c3 / tot)}% ended within 3 days`);
    svg.append('text').attr('x', tx).attr('y', by + 24).attr('text-anchor', anchor).attr('font-family', 'Kalam, cursive').attr('font-size', narrow ? 14 : 16).attr('fill', C.ink2).text(`${Math.round(100 * c7 / tot)}% within a week`);
    if (!narrow) svg.append('path').attr('d', `M${bx + 24},${by - 2} C ${bx + 4},${by - 10} ${x('3') + x.bandwidth()},${by + 6} ${x('3') + x.bandwidth() * .6},${y(h.find(d => d[0] === '3')[1]) - 8}`).attr('fill', 'none').attr('stroke', C.red).attr('stroke-width', 1.6).attr('marker-end', 'url(#arr)');
    svg.append('text').attr('x', x('91+') + x.bandwidth()).attr('y', y(0) + 32).attr('text-anchor', 'end').attr('font-size', 13).attr('fill', C.ink3).text('days running →');
  } });
  const mlab = s => { const [Y, M] = s.split('-'); const n = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'][+M - 1]; return M === '01' ? `${n} ${Y.slice(2)}` : n; };
  const months = [], map = Object.fromEntries(DER.series);
  for (let yv = 2024; yv <= 2025; yv++) for (let mo = 1; mo <= 12; mo++) { const k = `${yv}-${String(mo).padStart(2, '0')}`; if (k > '2025-07') break; months.push([k, map[k] || 0, mlab(k)]); }
  colChart($('#monthChart'), months, { hiFn: d => d[0] === '2025-05', annot: (svg, { x, y }) => {
    svg.append('text').attr('x', x('2025-05') - 8).attr('y', y(1821) - 8).attr('text-anchor', 'end').attr('font-family', 'Kalam, cursive').attr('font-size', 16).attr('fill', C.red).text('May 2025: 1,821 new ads');
  } });
  hbars($('#platBars'), DER.plat.map(([k, v]) => ({ k: platName[k] || k, v: 100 * v / DER.n_ads })), { max: 100, fmt: v => Math.round(v) + '%', hot: r => r.k === 'Facebook' || r.k === 'Instagram' });
  const FEEDS = [
    ['Facebook', ['rummy_instant', 'casino_0', 'tradingview_lookalike', 'ipl_1win', 'daily_profit', 'bc_deposit300'], 'ran on Facebook'],
    ['Instagram', ['odds_100safe', 'prediction_4', 'aviator_flew_away', 'sports_0', 'loss_cover_hi', 'all_hit'], 'ran only on Instagram'],
  ];
  FEEDS.forEach(([name, ads, cap], i) => {
    const item = (a, hidden) => { const m = MAN.ads[a]; return `<button class="fitem" type="button" data-zoom="${a}" ${hidden ? 'tabindex="-1" aria-hidden="true"' : 'aria-label="Open ad"'}><div class="fh"><i></i><span>${esc(m.page)}</span><em>Sponsored</em></div><img src="${imgOf(a)}" alt="" loading="lazy"></button>`; };
    const d = document.createElement('div'); d.className = 'phone';
    d.innerHTML = `<div class="ph">${name}<small>feed</small></div><div class="feed"><div class="trk" style="--dur:${46 + i * 8}s">${ads.map(a => item(a)).join('')}${ads.map(a => item(a, true)).join('')}</div></div><div class="pcap">${ads.length} ads that ${cap}</div>`;
    $('#phones').appendChild(d);
  });
})();

/* ---------------- ORGANIC ---------------- */
const TAGS = [
  ['dafabetcricket', 486, 'Match-day templates for betting exchanges. One layout repeats with new fixtures: 10% welcome bonus, 24x7 withdrawal, a WhatsApp number.'],
  ['aviatorgame', 400, 'Crash-game promos: big multipliers, “predictor” apps, cashback, promo codes and the red plane.'],
  ['jeetwin', 378, 'Bonuses timed to IPL matches and festivals, fronted by film-star brand ambassadors.'],
  ['iplbetting', 343, 'Fixtures, odds and “get your betting ID” offers from online books.'],
  ['parimatch', 315, 'An international brand’s tag, reused by local books advertising 24x7 “customer service” on WhatsApp and Telegram.'],
  ['colortrading', 294, 'Colour-prediction games sold as “trading”, with hacks, signal groups, money piles and loss recovery.'],
  ['1xbet', 216, 'Promo codes, deposit bonuses and football tips, in several languages.'],
  ['fairplayfantasy', 160, 'Fantasy and exchange promos with Bollywood faces and promises of “genuine bank withdrawal.”'],
  ['rajabets', 53, 'Cashback, wheel-of-fortune and welcome-bonus graphics.'],
  ['stake', 50, 'A mix of exchange IDs, fixtures and “sure” tips.'],
];
(function hashtags() {
  const tabs = $('#tagTabs'), grid = $('#igGrid'), note = $('#tagNote'), head = $('#igHead');
  TAGS.forEach(([t, n], i) => {
    const b = document.createElement('button'); b.className = 'tab'; b.type = 'button'; b.setAttribute('role', 'tab'); b.id = 'tt-' + t;
    b.innerHTML = `<span class="h">#</span>${t}<small class="num">${nfi.format(n)}</small>`; b.addEventListener('click', () => pick(i)); tabs.appendChild(b);
  });
  function pick(i) {
    const [t, n, desc] = TAGS[i];
    $$('.tab', tabs).forEach((b, j) => b.setAttribute('aria-selected', j === i));
    grid.setAttribute('aria-labelledby', 'tt-' + t);
    head.innerHTML = `<span><span class="h">#</span>${t}</span><small class="num">${nfi.format(n)} posts</small>`;
    grid.innerHTML = (IG[t] || []).map(p => `<button type="button" data-zoom="ig:${p.f}" aria-label="Open post">${p.ai ? '<span class="ai"><span class="stamp-s">AI</span></span>' : ''}<img src="${A}ig/${p.f}.webp" alt="Instagram post from #${t}" loading="lazy"></button>`).join('');
    note.innerHTML = `<h4>#${t}</h4><div class="tn num">${nfi.format(n)}</div><div class="tl">posts collected</div><p style="margin-top:1rem">${desc}</p>`;
  }
  pick(0);
})();
hbars($('#brandBars'), DER.ig_apps.slice(0, 10).map(([k, v]) => ({ k, v })), { fmt: v => nfi.format(v), hot: r => /Exch|Book|Exchange/.test(r.k) });

/* ---------------- DUMBBELL ---------------- */
const DB = {
  'Category': [['Sports betting', 26.61, 71.93], ['Casino games', 49.45, 32.22], ['Prediction games', 17.43, 24.28], ['Trading / crypto', 20.05, 2.42], ['Lottery / jackpots', 18.90, 9.13], ['Fantasy sports', 0.49, 5.76], ['Card games', 4.19, 3.99]],
  'Messaging': [['User acquisition', 99.77, 95.06], ['Promoting a new feature', 85.90, 0.96], ['Misleading or deceptive', 67.38, 14.08], ['Social proof / testimonials', 59.09, 7.79], ['General promotion', 3.50, 95.67], ['Celebrity endorsement', 1.62, 9.94], ['Emotional appeal', 0.56, 9.63]],
  'Narratives': [['Easy money', 99.39, 79.33], ['Risk minimization', 98.40, 78.24], ['Income source framing', 23.40, 8.59], ['Success story manipulation', 1.85, 11.43], ['Addiction normalization', 0.33, 9.74], ['Time pressure', 0.05, 3.49], ['Debt solution marketing', 1.85, 0.42]],
  'Media': [['AI-generated media', 14.84, 4.38], ['Sexual content', 1.0, 1.2]],
};
(function dumbbell() {
  const tabs = $('#dbTabs'), box = $('#db');
  const tx = v => v < 6 ? 'translateX(-4px)' : v > 94 ? 'translateX(calc(-100% + 4px))' : 'translateX(-50%)';
  Object.keys(DB).forEach(k => { const b = document.createElement('button'); b.type = 'button'; b.setAttribute('role', 'tab'); b.textContent = k; b.addEventListener('click', () => pick(k)); tabs.appendChild(b); });
  function pick(k) {
    $$('button', tabs).forEach(b => b.setAttribute('aria-selected', b.textContent === k));
    box.innerHTML = DB[k].map(([l, p, o]) => {
      const a = Math.min(p, o), b = Math.max(p, o), close = Math.abs(p - o) < 9;
      return `<div class="r"><div class="l">${l}</div><div class="tr"><div class="base"></div><div class="ln" style="left:${a}%;width:${b - a}%"></div>
        <div class="dot p" style="left:${p}%"></div><div class="dot o" style="left:${o}%"></div>
        <div class="v p num" style="left:${p}%;transform:${tx(p)}">${pct(p)}</div><div class="v o num" style="left:${o}%;transform:${tx(o)};${close ? 'top:-8px' : ''}">${pct(o)}</div></div></div>`;
    }).join('') + `<div class="axis" style="margin-top:.5rem"><div></div><div><span>0%</span><span>50%</span><span>100%</span></div></div>`;
  }
  pick('Narratives');
})();

/* ---------------- LINK DIAGRAM ---------------- */
(function linkDiagram() {
  const svg = d3.select('#linkSvg'), info = $('#linkInfo');
  const ICON = {
    insta: g => { g.append('rect').attr('x', -12).attr('y', -12).attr('width', 24).attr('height', 24).attr('rx', 7); g.append('circle').attr('r', 6); g.append('circle').attr('cx', 7).attr('cy', -7).attr('r', 1.4).attr('fill', C.ink); },
    meta: g => { g.append('path').attr('d', 'M-13 -4 L-4 -4 L9 -12 L9 12 L-4 4 L-13 4 Z'); g.append('path').attr('d', 'M-8 4 L-5 13 L0 13 L-2 4'); },
    wa: g => { g.append('path').attr('d', 'M0 -12 A12 12 0 1 1 -9 8 L-13 13 L-11 6 A12 12 0 0 1 0 -12 Z'); g.append('text').attr('y', 5).attr('text-anchor', 'middle').attr('font-size', 12).attr('font-weight', 700).attr('stroke', 'none').attr('fill', C.ink).text('ID'); },
    tg: g => { g.append('path').attr('d', 'M-13 -1 L12 -11 L6 12 L-1 4 Z'); g.append('path').attr('d', 'M-1 4 L12 -11'); },
    yt: g => { g.append('rect').attr('x', -13).attr('y', -9).attr('width', 26).attr('height', 18).attr('rx', 5); g.append('path').attr('d', 'M-3 -5 L5 0 L-3 5 Z').attr('fill', C.ink); },
    web: g => { g.append('circle').attr('r', 12); g.append('ellipse').attr('rx', 5).attr('ry', 12); g.append('path').attr('d', 'M-12 0 H12 M-10 -6 H10 M-10 6 H10'); },
    apk: g => { g.append('rect').attr('x', -12).attr('y', -9).attr('width', 24).attr('height', 21).attr('rx', 2); g.append('path').attr('d', 'M-12 -9 L-8 -14 H8 L12 -9'); g.append('text').attr('y', 6).attr('text-anchor', 'middle').attr('font-size', 9).attr('font-weight', 700).attr('stroke', 'none').attr('fill', C.ink).text('APK'); },
    play: g => { g.append('path').attr('d', 'M-11 -8 H11 L9 13 H-9 Z'); g.append('path').attr('d', 'M-5 -8 C -5 -16, 5 -16, 5 -8'); g.append('path').attr('d', 'M-3 -2 L5 3 L-3 8 Z').attr('fill', C.ink); },
    rupee: g => { g.append('text').attr('y', 10).attr('text-anchor', 'middle').attr('font-size', 28).attr('font-weight', 700).attr('stroke', 'none').attr('fill', '#fff').text('₹'); },
  };
  const N = {
    ig: { label: 'Instagram posts', sub: 'promo accounts', icon: 'insta', col: 0, row: 0.6, text: 'Promotion accounts post fixtures, bonuses and wins, then push followers to WhatsApp numbers, Telegram groups and “get your ID” links.', ex: 'ig:dafabetcricket_0' },
    meta: { label: 'Meta ads', sub: 'paid, short-lived', icon: 'meta', col: 0, row: 2.4, text: 'Paid ads link out directly. Of the distinct betting ads, 53.6% pointed to websites, 20.5% to app-store listings and 8.1% to Telegram.', ex: 'ipl_1win' },
    wa: { label: 'WhatsApp', sub: 'agents, betting IDs', icon: 'wa', col: 1, row: 0, text: 'Instagram posts end with a phone number: “WhatsApp now to get your ID.” An agent issues an account on a betting book or exchange.', ex: 'lotus_ipl_id' },
    tg: { label: 'Telegram', sub: 'tips, “VIP” groups', icon: 'tg', col: 1, row: 1.25, text: 'Tip channels present picks as near-certain and pass users on to websites and apps. The examples document invitations and links; they do not measure whether users joined or deposited.', ex: 'tips_verified' },
    yt: { label: 'YouTube · Discord', sub: 'streams, servers', icon: 'yt', col: 1, row: 2.5, text: 'Some Instagram posts point to video channels and chat servers, where betting is a content genre of its own.', ex: null },
    web: { label: 'Websites', sub: 'look-alikes, throwaways', icon: 'web', col: 2, row: 0.2, text: 'Casino and “free spin” sites, look-alikes and throwaway domains. 1,108 ads pointed to one of them, bcgame-freespin.com.', ex: 'bc_deposit300' },
    apk: { label: 'Third-party apps', sub: 'APKs, “predictors”', icon: 'apk', col: 2, row: 1.35, text: 'Apps installed from outside the app stores, often sold as Aviator “predictors” or hacks through Telegram.', ex: 'aviator_predictor' },
    play: { label: 'Google Play listings', sub: 'some disguised', icon: 'play', col: 2, row: 2.5, text: 'Some listings pretend to be utilities. The Kohli and Ambani deepfakes linked to an auto-clicker app on Google Play.', ex: 'df_autoclicker' },
    dep: { label: 'Deposit', sub: 'rupees or crypto', icon: 'rupee', col: 3, row: 1.35, text: 'An illustrative transaction endpoint. The study did not track deposits, conversion rates or individual user journeys.', ex: null },
  };
  const E = [['ig', 'wa'], ['ig', 'tg'], ['ig', 'yt'], ['ig', 'web'], ['meta', 'tg'], ['meta', 'web'], ['meta', 'play'], ['tg', 'web'], ['web', 'tg'], ['tg', 'apk'], ['wa', 'web'], ['web', 'dep'], ['apk', 'dep'], ['play', 'dep']];
  let sel = null;
  function render() {
    const W = svg.node().clientWidth || 900, vertical = W < 640;
    const VW = vertical ? 440 : 960, VH = vertical ? 980 : 500;
    svg.attr('viewBox', `0 0 ${VW} ${VH}`).html('');
    const pos = k => { const n = N[k]; return vertical ? [70 + n.row * 120, 100 + n.col * 262] : [90 + n.col * 262, 96 + n.row * 130]; };
    const pts = Object.keys(N).map(k => [k, pos(k)]);
    svg.append('defs').append('marker').attr('id', 'lh').attr('viewBox', '0 0 10 10').attr('refX', 8).attr('refY', 5).attr('markerWidth', 7).attr('markerHeight', 7).attr('orient', 'auto').append('path').attr('d', 'M0,0 L10,5 L0,10 Z').attr('fill', C.ink3);
    const R = 30, eg = svg.append('g');
    E.forEach(([a, b]) => {
      const [x1, y1] = pos(a), [x2, y2] = pos(b);
      const back = E.some(([c, d]) => c === b && d === a);
      const dx = x2 - x1, dy = y2 - y1, len = Math.hypot(dx, dy), ux = dx / len, uy = dy / len;
      const sx = x1 + ux * (R + 4), sy = y1 + uy * (R + 4), ex = x2 - ux * (R + 10), ey = y2 - uy * (R + 10);
      const clear = bd => { // smallest distance from the curve to any other node
        const qx = (sx + ex) / 2 - uy * bd, qy = (sy + ey) / 2 + ux * bd; let best = 1e9;
        for (let t = 0; t <= 1; t += .05) { const px = (1 - t) ** 2 * sx + 2 * (1 - t) * t * qx + t * t * ex, py = (1 - t) ** 2 * sy + 2 * (1 - t) * t * qy + t * t * ey;
          for (const [k2, [nx, ny]] of pts) if (k2 !== a && k2 !== b) best = Math.min(best, Math.hypot(px - nx, py - ny)); }
        return best;
      };
      const tries = back ? [26, 60, 90] : [10, -10, 50, -50, 90, -90, 130, -130];
      const bend = tries.find(bd => clear(bd) > R + 18) ?? tries[0];
      const mx = (sx + ex) / 2 - uy * bend, my = (sy + ey) / 2 + ux * bend;
      eg.append('path').attr('class', 'edge' + (a === 'meta' && ['tg', 'web', 'play'].includes(b) ? ' counted' : '')).attr('data-a', a).attr('data-b', b).attr('d', `M${sx},${sy} Q${mx},${my} ${ex},${ey}`).attr('marker-end', 'url(#lh)');
    });
    const ng = svg.append('g');
    Object.entries(N).forEach(([k, n]) => {
      const [x, y] = pos(k);
      const g = ng.append('g').attr('class', 'node' + (k === 'dep' ? ' dep' : '')).attr('data-k', k).attr('transform', `translate(${x},${y})`).attr('tabindex', 0).attr('role', 'button').attr('aria-label', `${n.label}: show details`);
      g.append('circle').attr('class', 'ring').attr('r', R);
      const ig = g.append('g').attr('fill', 'none').attr('stroke', C.ink).attr('stroke-width', 2).attr('stroke-linejoin', 'round');
      ICON[n.icon](ig);
      g.append('text').attr('y', R + 22).attr('text-anchor', 'middle').attr('font-size', 18).attr('font-weight', 700).attr('fill', C.ink).text(n.label);
      g.append('text').attr('y', R + 40).attr('text-anchor', 'middle').attr('font-size', 15).attr('font-family', 'Kalam, cursive').attr('fill', C.ink2).text(n.sub);
      g.on('click', () => select(k)).on('keydown', e => { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); select(k); } })
       .on('mouseenter', () => highlight(k)).on('mouseleave', () => highlight(sel));
    });
    const zone = vertical
      ? [[VW / 2, 22, 'seen by the platforms'], [VW / 2, 222, '↓ destinations and further pathways']]
      : [[90, 26, 'seen by the platforms'], [90 + 262 * 1.5, 26, 'destinations and further pathways →']];
    zone.forEach(([zx, zy, t], i) => svg.append('text').attr('x', zx).attr('y', zy).attr('text-anchor', 'middle').attr('font-family', 'Kalam, cursive').attr('font-size', 18).attr('fill', i ? C.red : C.ink2).text(t));
    if (vertical) svg.append('line').attr('x1', 10).attr('x2', VW - 10).attr('y1', 200).attr('y2', 200).attr('stroke', C.ink3).attr('stroke-dasharray', '4 5');
    else svg.append('line').attr('x1', 221).attr('x2', 221).attr('y1', 10).attr('y2', VH - 10).attr('stroke', C.ink3).attr('stroke-dasharray', '4 5');
    highlight(sel);
  }
  function highlight(k) {
    const on = function () { return !!k && (this.dataset.a === k || this.dataset.b === k); };
    svg.selectAll('.edge').classed('on', on).classed('off', function () { return !!k && !on.call(this); });
    const linked = new Set(k ? [k, ...E.filter(e => e.includes(k)).flat()] : []);
    svg.selectAll('.node').classed('on', function () { return this.dataset.k === k; }).classed('off', function () { return !!k && !linked.has(this.dataset.k); });
  }
  function select(k) {
    sel = k; highlight(k);
    const n = N[k];
    let thumb = '';
    if (n.ex) {
      const src = n.ex.startsWith('ig:') ? `${A}ig/${n.ex.slice(3)}.webp` : imgOf(n.ex);
      thumb = `<button class="thumb" type="button" data-zoom="${n.ex}" aria-label="Open example"><img src="${src}" alt="Example"></button>`;
    }
    info.innerHTML = `<div><h4>${n.label}</h4><p>${n.text}</p></div>${thumb}`;
  }
  render(); select('meta'); onResize(render);
})();
const DEST = [
  { k: 'Websites outside the app stores', v: 4544, sub: 'Casino and “free spin” sites, look-alikes, throwaway .online, .site and .top domains' },
  { k: 'Google Play or Apple App Store listings', v: 1740, sub: 'Including listings that present as utilities or games' },
  { k: 'Back to Facebook or Instagram', v: 708, sub: 'Profiles, accounts and instant games' },
  { k: 'Telegram', v: 689, sub: 't.me invite links and “Telegram ads” landing pages', hot: 1 },
  { k: 'Crypto exchanges and trading sites', v: 621, sub: 'Exchanges, trading “academies” and signal sellers' },
  { k: 'WhatsApp', v: 29, sub: 'Rare in paid ads; Instagram posts use WhatsApp numbers far more', hot: 1 },
];
hbars($('#destBars'), DEST.map(d => ({ ...d, v: 100 * d.v / DER.n_ads, n: d.v })), { max: 60, fmt: (v, r) => `${pct(v)} <span style="font-weight:500;color:var(--ink-3)">· ${nfi.format(r.n)}</span>`, hot: r => r.hot, sub: r => r.sub });

/* ---------------- REVIEWS ---------------- */
const THEMES = [
  { k: 'Financial loss and scam', v: 95158, p: 28.88, q: [
    ['Total Scam! Don’t Waste Your Money. I deposited ₹300 and it’s been 5 days, still no money in my wallet. No response from customer service.', 202, '4rabet'],
    ['I won money but i can’t withdraw why? Seems it’s a total waste of time and data… after playing games i won and couldn’t see withdraw options', 795, 'a sports-betting game app'],
    ['deposit amount and withdrawal amount not credited fastly and are you win some big amount definitely he is blocked you account please don’t use the app. i lost so much money', 251, 'a WinGo lottery-results app'],
    ['The referral link to friends to join is a scam… fancy writing, “Win up to 1 CRORE for inviting friends”. What a false advertisement.', 351, 'Teen Patti Gold'] ] },
  { k: 'Miscellaneous negative reactions', v: 59626, p: 18.10, q: [
    ['Very depressing and negatively designed app. The system will never let you win games irrespective of any game you play under the app.', 615, 'Teen Patti Gold'],
    ['Faltu game hai. Please don’t play this game and take money loss and mental disturb', 33, 'Teen Patti Gold'] ] },
  { k: 'Technical problems and reliability', v: 42044, p: 12.76, q: [
    ['when you are winnining they game will freeze and all your chips lost and the opponent (probably the bots) also see your chips', 187, 'Teen Patti Gold'],
    ['For some reason it doesn’t respond to my raise or check sometimes. I would have won 2 hands in the 30k and it made me fold.', null, 'quoted in the paper'] ] },
  { k: 'User experience and usability', v: 39331, p: 11.94, q: [
    ['Pathetic app. Why should it force me give my phone number. There’s no data privacy these days. Without giving phone number it’s not allowing me to play.', 547, 'Teen Patti Gold'] ] },
  { k: 'Gameplay fairness and bots', v: 38846, p: 11.79, q: [
    ['It is verry addictive game. they first let you win then you got addicted, after that you automatically purchase their coins and all. After purchasing coins they again let you win 2/3 rounds after that again you loosen all your coins.', 1021, 'Teen Patti Gold'],
    ['Bots will win mostly and the games ur about to win u will see players dropping just before SHOW call. Whole idea is to make you buy coins and earn money.', 901, 'Teen Patti Gold'],
    ['Don’t spend any money. As soon as you make a purchase you will always lose.', null, 'quoted in the paper'] ] },
  { k: 'Miscellaneous positive reactions', v: 15226, p: 4.62, q: [] },
  { k: 'Advertising and app permissions', v: 13805, p: 4.19, q: [
    ['Why are the people so happy over fake coins in the ads?? But the ad shows money being “deposited” to a Visa card on file?? Wouldn’t that constitute false advertising?', 104, 'a social casino app'] ] },
  { k: 'Customer service', v: 12630, p: 3.83, q: [
    ['when you reach out to their support team for any major problem. They will be like, “we can’t do anything from our end”. Really poor customer support.', 1446, 'Teen Patti Gold'],
    ['fake fake fake app I deposit 341 and 500 rupees but money not credit my wallet and I send msg mail around 30 times but no response', 63, '4rabet'] ] },
  { k: 'App updates and versions', v: 9591, p: 2.91, q: [] },
  { k: 'Social and multiplayer features', v: 3244, p: 0.98, q: [] },
];
(function reviews() {
  const qbox = $('#themeQuotes');
  const show = r => {
    qbox.innerHTML = `<p class="kicker" style="margin-bottom:.2rem">${esc(r.k)}</p><p class="caption" style="margin:0 0 .6rem"><b class="num">${nfi.format(r.n)}</b> reviews · ${pct(r.p, 2)} of all one-star reviews</p>` +
      (r.q.length ? r.q.map(([t, n, app]) => `<blockquote class="q"><div class="stars" aria-label="One star">★<span style="opacity:.25">★★★★</span></div><p>${esc(t)}</p><footer><span>${esc(app)}</span>${n ? `<b class="num">${nfi.format(n)} found this helpful</b>` : ''}</footer></blockquote>`).join('') : `<p class="note">We did not pull quotes for this theme.</p>`);
  };
  hbars($('#themeBars'), THEMES.map(t => ({ ...t, n: t.v, v: t.p })), { max: 30, button: true,
    fmt: (v, r) => `${nfi.format(r.n)} <span style="font-weight:500;color:var(--ink-3)">· ${pct(v)}</span>`, hot: (r, i) => i === 0 || i === 4,
    onPick: (r, node) => { $$('#themeBars .hbar').forEach(b => b.setAttribute('aria-pressed', b === node)); show(r); } });
  $('#themeBars .hbar').setAttribute('aria-pressed', 'true'); show({ ...THEMES[0], n: THEMES[0].v });
})();
(function hook() {
  const s = d3.select('#hookSvg'), W = 520, H = 300, m = { l: 34, r: 16, t: 34, b: 34 };
  const pts = [[0, 40], [8, 52], [14, 61], [20, 70], [26, 78], [30, 84], [31, 84], [34, 70], [37, 52], [40, 38], [43, 22], [45, 14], [46, 14], [46, 60], [48, 58], [51, 44], [54, 28], [57, 14], [60, 6], [61, 6], [61, 50], [64, 36], [67, 20], [70, 6], [72, 2]];
  const x = d3.scaleLinear([0, 72], [m.l, W - m.r]), y = d3.scaleLinear([0, 100], [H - m.b, m.t]);
  s.append('line').attr('x1', m.l).attr('x2', W - m.r).attr('y1', y(0)).attr('y2', y(0)).attr('stroke', C.ink).attr('stroke-width', 1.5);
  s.append('line').attr('x1', m.l).attr('x2', m.l).attr('y1', y(0)).attr('y2', m.t - 14).attr('stroke', C.ink).attr('stroke-width', 1.5);
  s.append('text').attr('x', m.l + 6).attr('y', m.t - 14).attr('font-family', 'Kalam, cursive').attr('font-size', 15).attr('fill', C.ink2).text('chips in the account');
  s.append('text').attr('x', W - m.r).attr('y', H - 10).attr('text-anchor', 'end').attr('font-family', 'Kalam, cursive').attr('font-size', 15).attr('fill', C.ink2).text('time playing →');
  s.append('rect').attr('x', x(0) + 1).attr('y', m.t).attr('width', x(30) - x(0)).attr('height', y(0) - m.t).attr('fill', C.marigold).attr('fill-opacity', .14);
  s.append('text').attr('x', x(15)).attr('y', m.t + 20).attr('text-anchor', 'middle').attr('font-family', 'Kalam, cursive').attr('font-size', 17).attr('font-weight', 700).attr('fill', C.marigold).text('the hook: free play, early wins');
  s.append('path').attr('d', d3.line().x(d => x(d[0])).y(d => y(d[1])).curve(d3.curveMonotoneX)(pts.slice(0, 7))).attr('fill', 'none').attr('stroke', C.ink).attr('stroke-width', 3).attr('filter', 'url(#wob)');
  s.append('path').attr('d', d3.line().x(d => x(d[0])).y(d => y(d[1]))(pts.slice(6))).attr('fill', 'none').attr('stroke', C.red).attr('stroke-width', 3).attr('filter', 'url(#wob)');
  [[31, 84, 'deposit'], [46, 60, 'buy chips'], [61, 50, 'buy again']].forEach(([a, b, t]) => {
    s.append('circle').attr('cx', x(a)).attr('cy', y(b)).attr('r', 5.5).attr('fill', C.red).attr('stroke', C.ink);
    s.append('text').attr('x', x(a) + 9).attr('y', y(b) - 9).attr('font-family', 'Kalam, cursive').attr('font-size', 16).attr('font-weight', 700).attr('fill', C.red).text('₹ ' + t);
  });
  s.append('text').attr('x', x(0) + 8).attr('y', y(0) - 10).attr('font-family', 'Kalam, cursive').attr('font-size', 15).attr('fill', C.ink2).text('“As soon as you make a purchase you will always lose.”');
})();
const PV = [
  ['rummy_instant', 'Rummy Passion delivers instant withdrawals up to ₹10 Lakhs daily!', 'I won money but i can’t withdraw why?', '795 people found this helpful'],
  ['promise_guaranteed', 'WINNING IS GUARANTEED 💵 ✅', 'There is no “random”… only “rigged.”', '594 found this helpful'],
  ['invest200', 'Invest ₹200 and earn ₹20,000 today (translated from Hindi)', 'I deposited ₹300 and it’s been 5 days, still no money in my wallet.', '202 found this helpful'],
  ['aviator_97', '97% PLAYERS WIN EVERY DAY', 'they first let you win then you got addicted, after that you automatically purchase their coins', '1,021 found this helpful'],
  ['promise_withdraw', '✅ Withdraw anytime', 'They take deposit but do not withdraw. So be careful.', '118 found this helpful'],
  ['tez888_influencer', 'Play with confidence. Unmatched security and fairness guaranteed!', 'when you reach out to their support team … They will be like, “we can’t do anything from our end”.', '1,446 found this helpful'],
];
$('#pvList').innerHTML = PV.filter((_,i) => [0,2,3].includes(i)).map(([img, a, b, c]) => `<div class="pv"><button class="pimg" type="button" data-zoom="${img}" aria-label="Open the ad"><img src="${imgOf(img)}" alt="The ad" loading="lazy"></button><div class="pr">${esc(a)}</div><svg class="ar" viewBox="0 0 40 20" aria-hidden="true"><path d="M2 10 C 12 4, 24 16, 36 10 M30 5 L37 10 L30 15" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"/></svg><div class="re">${esc(b)}<small>${esc(c)}</small><small class="pair-source">Different apps · thematic pairing. Review source: ${img === "invest200" ? "4rabet" : img === "aviator_97" ? "Teen Patti Gold" : "a sports-betting game app"}.</small></div></div>`).join('');

/* Editorial reading path and accessible disclosure controls. */
const chapterToggle = $('.chapter-toggle'), chapterMenu = $('#chapterMenu');
function closeMenu() { chapterMenu.hidden = true; chapterToggle.setAttribute('aria-expanded', 'false'); }
chapterToggle.addEventListener('click', () => { const open = chapterMenu.hidden; chapterMenu.hidden = !open; chapterToggle.setAttribute('aria-expanded', String(open)); });
chapterMenu.addEventListener('click', e => { if (e.target.closest('a')) closeMenu(); });
docOn('keydown', e => { if (e.key === 'Escape' && !chapterMenu.hidden) { closeMenu(); chapterToggle.focus(); } });
function openAncestors(target) { for (let p = target?.parentElement; p; p = p.parentElement) if (p.tagName === 'DETAILS') p.open = true; if (target?.tagName === 'DETAILS') target.open = true; }
docOn('click', e => { const a=e.target.closest('a[href^="#"]'); if (!a) return; const target=document.getElementById(a.getAttribute('href').slice(1)); if (target) openAncestors(target); });
function revealHash() { const target=document.getElementById(location.hash.slice(1)); if (target) { openAncestors(target); requestAnimationFrame(() => target.scrollIntoView()); } }
addEventListener('hashchange', revealHash);
$$('details.extra').forEach(d => d.addEventListener('toggle', () => { if (d.open) requestAnimationFrame(() => redraws.forEach(fn => fn())); else $$('video', d).forEach(v=>v.pause()); }));
$$('[data-motion]').forEach(b => b.addEventListener('click', () => { const target=document.getElementById(b.dataset.motion); const paused=target.classList.toggle('motion-paused'); b.setAttribute('aria-pressed', String(paused)); b.textContent=paused?'Resume gallery motion':'Pause gallery motion'; }));
const cases = [
  { title: 'The words describe a phone utility.', note: 'The page is called “File recovery V5 1002”. Its copy reads “Auto click x10000 · Easy to use”. Read on its own, this text contains no betting pitch.', media: '<div class="case-text"><span class="case-label">Ad text · as recorded</span><p>Auto click x10000.</p><p>Easy to use.</p><span class="caption">File recovery V5 1002<br>27–29 March 2025</span></div>' },
  { title: 'The video fabricates an endorsement.', note: 'Under an Aaj Tak-style news banner, a manipulated depiction of Virat Kohli promotes Aviator and claims that money will multiply. The identity in the video supplies credibility that the utility copy does not.', media: '<div class="case-video"><span class="stamp-s">Deepfake · fabricated endorsement</span><video controls playsinline preload="none" poster="' + A + 'video/df_kohli_news.webp" src="' + A + 'video/df_kohli_news.mp4" aria-label="Research specimen: fabricated Kohli betting endorsement"></video></div>' },
  { title: 'The recorded destination is Google Play.', note: 'The ad’s link caption points to play.google.com. In a related manipulated clip, the final screen names “Auto Clicker – Smart Auto Tap”. The mismatch is visible across the creative, its copy and its destination. This does not establish what a person experienced after installing.', media: '<div class="case-text destination"><span class="case-label">Recorded link caption</span><p>play.google.com</p><span class="caption">An app-store address lends familiarity.<br>The ad record does not verify the app’s behaviour.</span></div>' }
];
function showCase(i) { $$('#caseMedia video').forEach(v=>v.pause()); $('#caseMedia').innerHTML=cases[i].media; $('#caseNote').innerHTML=`<p class="kicker">Layer ${i+1} of 3</p><h3>${cases[i].title}</h3><p>${cases[i].note}</p>`; $$('[data-case]').forEach(b=>b.setAttribute('aria-pressed',String(+b.dataset.case===i))); }
$$('[data-case]').forEach(b=>b.addEventListener('click',()=>showCase(+b.dataset.case))); showCase(0);
const routes={
 paid:{steps:[['Paid Meta ad','A creative promises easy money.'],['Recorded destination','53.6% of distinct ad IDs point to external websites; 20.5% to app stores; 8.1% to Telegram.'],['Further invitation','Qualitative examples invite people to obtain tips, install an app or deposit. No conversion rate is measured.']],note:'The first link is counted from ad metadata. Later steps describe observed promotional practices, not tracked movements of users.'},
 organic:{steps:[['Instagram post','A fixture, famous players, a welcome bonus.'],['“Get your betting ID”','A phone number or messaging invitation offers access through an agent.'],['Book or exchange','The promotion directs readers towards a betting account or service. The number who proceed is unknown.']],note:'A qualitative route from the review of public posts and profiles. It is not a measured traffic funnel.'}
};
function showRoute(k) { $('#routeSteps').innerHTML=routes[k].steps.map(([title,body],i)=>`<li><span class="step-no">0${i+1}</span><h3>${title}</h3><p>${body}</p></li>`).join(''); $('#routeNote').textContent=routes[k].note; $$('[data-route]').forEach(b=>b.setAttribute('aria-pressed',String(b.dataset.route===k))); }
$$('[data-route]').forEach(b=>b.addEventListener('click',()=>showRoute(b.dataset.route))); showRoute('paid');
const contrasts=[['Income source framing',23.4,8.59],['Success story manipulation',1.85,11.43],['Addiction normalization',.33,9.74]];
$('#leadCompare').innerHTML=contrasts.map(([label,p,o])=>`<div class="r"><div class="l">${label}</div><div class="tr"><div class="base"></div><div class="ln" style="left:${Math.min(p,o)}%;width:${Math.abs(p-o)}%"></div><div class="dot p" style="left:${p}%"></div><div class="dot o" style="left:${o}%"></div><div class="v p" style="left:${p}%">${pct(p)}</div><div class="v o" style="left:${o}%">${pct(o)}</div></div></div>`).join('')+'<div class="axis"><div></div><div><span>0%</span><span>50%</span><span>100%</span></div></div>';
const week=100*DER.hist.slice(0,7).reduce((n,d)=>n+d[1],0)/DER.n_dur;
$('#weekShare').textContent=Math.round(week)+'%'; $('#weekTrack span').style.width=week+'%'; $('#weekTrack').setAttribute('aria-label',`${Math.round(week)}% of ${nf.format(DER.n_dur)} dated ad IDs ended within seven days`);
// Tab sets expose one tab stop and support keyboard navigation.
$$('[role="tablist"]').forEach(list=>{ const sync=()=>$$('[role="tab"]',list).forEach(b=>b.tabIndex=b.getAttribute('aria-selected')==='true'?0:-1); sync(); list.addEventListener('click',sync); if(list.id==='nlist')return; list.addEventListener('keydown',e=>{const tabs=$$('[role="tab"]',list),i=tabs.indexOf(document.activeElement); if(i<0)return; let j;if(e.key==='ArrowRight'||e.key==='ArrowDown')j=(i+1)%tabs.length;else if(e.key==='ArrowLeft'||e.key==='ArrowUp')j=(i+tabs.length-1)%tabs.length;else if(e.key==='Home')j=0;else if(e.key==='End')j=tabs.length-1;else return;e.preventDefault();tabs[j].click();tabs[j].focus();sync();}); });
revealHash();

return () => {
	alive = false;
	ac.abort();
	observers.forEach((o) => o.disconnect());
};
}

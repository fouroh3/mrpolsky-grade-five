// The Crossroads: the app. Walking, looking, tapping, stop cards, map, passport.
import { STOPS, PEOPLE, LESSON_BASE } from './data.js';
import { WORLD, START, PAD, ROAD, WALLS, riverZ, heightAt, walkHeight, canWalk, clamp, lerp } from './terrain.js';

const $ = s => document.querySelector(s);
const el = (tag, cls, text) => { const n = document.createElement(tag); if (cls) n.className = cls; if (text != null) n.textContent = text; return n; };
const KEY = 'g5-ancient-walk-v1';
const save = (() => { try { return Object.assign({ visited: [], notes: {}, name: '' }, JSON.parse(localStorage.getItem(KEY) || '{}')); } catch { return { visited: [], notes: {}, name: '' }; } })();
const persist = () => { try { localStorage.setItem(KEY, JSON.stringify(save)); } catch { } };
const reducedQ = matchMedia('(prefers-reduced-motion: reduce)');
const params = new URLSearchParams(location.search);
{ const b = document.querySelector('#bar a.back'); if (b && /^https:/.test(LESSON_BASE)) b.href = LESSON_BASE + 'index.html'; }
const state = { values: {}, current: null, person: null, dismissed: null, ready: false, fps: 60, moved: false };
for (const s of STOPS) { state.values[s.id] = {}; for (const c of s.controls) state.values[s.id][c.id] = c.type === 'toggles' ? [] : c.value; }

function fallback(why) {
  console.warn('Crossroads: using the list view.', why);
  $('#app').hidden = true; $('#app').style.display = 'none'; const f = $('#fallback'); f.hidden = false; document.documentElement.style.overflow = document.body.style.overflow = 'auto'; document.body.style.height = 'auto';
  const ol = $('#fb-list'); ol.replaceChildren();
  for (const s of STOPS) { const li = el('li'); li.append(el('small', '', `Stop ${s.n} · ${s.place}`), el('h2', '', s.title), el('p', '', s.text), el('p', '', s.think)); const a = el('a', '', `Open the lesson: ${s.lesson}`); a.href = LESSON_BASE + s.slug + '.html'; li.append(a); ol.append(li); }
}

let W = null; // the 3D world, once it exists
async function boot() {
  const probe = document.createElement('canvas'); const gl = probe.getContext('webgl2');
  if (!gl || params.get('view') === 'list') return fallback('WebGL 2 is not available');
  const [{ THREE, People, Labels }, scn, s1, s2] = await Promise.all([import('./kit.js'), import('./scene.js'), import('./stops1.js'), import('./stops2.js')]);
  const canvas = $('#view');
  const low = (navigator.hardwareConcurrency || 4) <= 4 || (navigator.deviceMemory || 8) <= 4 || matchMedia('(pointer:coarse)').matches;
  const quality = { tier: 0, shadows: true, shadowSize: low ? 1024 : 2048, ratio: Math.min(devicePixelRatio || 1, low ? 1.25 : 1.6) };
  const renderer = new THREE.WebGLRenderer({ canvas, antialias: true, powerPreference: 'high-performance' });
  renderer.setPixelRatio(quality.ratio); renderer.outputColorSpace = THREE.SRGBColorSpace; renderer.toneMapping = THREE.ACESFilmicToneMapping; renderer.toneMappingExposure = 1.02;
  renderer.shadowMap.enabled = true; renderer.shadowMap.type = THREE.PCFSoftShadowMap; renderer.shadowMap.autoUpdate = false;
  const scene = new THREE.Scene(); scene.fog = new THREE.Fog('#ecdcb6', 70, 330);
  const camera = new THREE.PerspectiveCamera(64, 1, 0.15, 700); camera.rotation.order = 'YXZ';
  const env = { flood: 0.12, dry: 0, haze: 0, waterY: -0.6 };
  scn.buildSky(scene, env); scn.buildLights(scene, env, quality); scn.buildTerrain(scene, env); scn.buildWater(scene, env); scn.buildScenery(scene, env);
  const people = new People(scene, 300), labels = new Labels($('#labels'), camera), pinLabels = new Labels($('#pins'), camera);
  const ctx = { scene, env, people, labels, picks: [], hitMat: new THREE.MeshBasicMaterial({ visible: false }), reduced: () => reducedQ.matches };
  const builders = { gate: s1.gate, dig: s1.dig, river: s1.river, survey: s1.survey, nature: s1.nature, farms: s1.farms, market: s2.market, caravan: s2.caravan, palace: s2.palace, classes: s2.classes, wall: s2.wall, library: s2.library };
  const beaconTex = (() => { const c = document.createElement('canvas'); c.width = 4; c.height = 128; const g = c.getContext('2d'), gr = g.createLinearGradient(0, 0, 0, 128); gr.addColorStop(0, 'rgba(255,255,255,.8)'); gr.addColorStop(1, 'rgba(255,255,255,0)'); g.fillStyle = gr; g.fillRect(0, 0, 4, 128); return new THREE.CanvasTexture(c); })();
  for (const s of STOPS) {
    s.piece = builders[s.id](ctx, s); s.piece.apply(state.values[s.id]);
    const [fx, fz, fh] = s.focus; s.fy = Math.max(heightAt(fx, fz), 0) + fh;
    s.pin = pinLabels.add(new THREE.Vector3(fx, s.fy + 2.2, fz), `<b>${s.n}</b><span>${s.title}</span>`, 'pin', { html: true, button: true, max: 420, fade: false });
    s.pin.el.setAttribute('aria-label', `Stop ${s.n}: ${s.title}. Go there.`); s.pin.el.addEventListener('click', () => { const d = Math.hypot(P.x - s.anchor[0], P.z - s.anchor[1]); if (d > 16) jump(s); else openStop(s); });
  }
  s2.statues(ctx);
  for (const p of PEOPLE) p.label.el.addEventListener('click', () => openPerson(p));

  // player ---------------------------------------------------------------------------------------
  const P = { x: START.x, z: START.z, yaw: 0, pitch: -0.06, vx: 0, vz: 0, y: 0, ground: 0, eye: 1.68 };
  const keys = new Set(), stick = { x: 0, y: 0, id: null }, drag = { id: null, x: 0, y: 0, moved: 0 };
  const facing = (ax, az, fx, fz) => Math.atan2(-(fx - ax), -(fz - az));
  function place(x, z, yaw, pitch = -0.04) { P.x = x; P.z = z; P.yaw = yaw; P.pitch = pitch; P.vx = P.vz = 0; P.ground = walkHeight(x, z); P.y = P.ground + P.eye; lastShadow.x = 1e9; }
  const lastShadow = { x: 1e9, z: 0, t: 0 };
  function jump(s, open = true) {
    const go = () => { const [ax, az] = s.anchor, [fx, fz] = s.focus; const d = Math.hypot(fx - ax, fz - az), ay = walkHeight(ax, az) + P.eye; place(ax, az, facing(ax, az, fx, fz), clamp(Math.atan2(s.fy - 1.2 - ay, d), -0.62, 0.42)); state.dismissed = null; if (open) openStop(s); fade.classList.remove('on'); };
    if (reducedQ.matches || !state.ready) return go(); fade.classList.add('on'); setTimeout(go, 230);
  }
  const fade = $('#fade');

  // input ----------------------------------------------------------------------------------------
  const typing = () => { const a = document.activeElement; return a && (a.tagName === 'INPUT' || a.tagName === 'TEXTAREA' || a.tagName === 'SELECT' || a.isContentEditable); };
  const moveKeys = new Set(['KeyW', 'KeyA', 'KeyS', 'KeyD', 'KeyQ', 'KeyE', 'ArrowUp', 'ArrowDown', 'ArrowLeft', 'ArrowRight', 'ShiftLeft', 'ShiftRight']);
  addEventListener('keydown', e => {
    if (e.ctrlKey || e.metaKey || e.altKey || typing() || document.querySelector('dialog[open]')) return;
    const onButton = document.activeElement && document.activeElement.tagName === 'BUTTON';
    if (moveKeys.has(e.code)) { if (onButton && e.code.startsWith('Arrow') && document.activeElement.closest('.opts')) return; keys.add(e.code); e.preventDefault(); hintGone(); return; }
    if (e.code === 'Escape') { closeCard(); canvas.focus({ preventScroll: true }); }
    else if ((e.code === 'Enter' || e.code === 'Space') && !onButton && document.activeElement.tagName !== 'A' && document.activeElement.tagName !== 'SUMMARY') { e.preventDefault(); const n = nearest(); if (n.person && n.pd < 6 && n.pd < n.d) openPerson(n.person); else if (n.stop) { if (n.d > 30) jump(n.stop); else openStop(n.stop, true); } }
    else if (e.code === 'KeyN' && !onButton) { jump(STOPS[((state.current ? state.current.n : firstUnvisited()) % STOPS.length)]); }
    else if (e.code === 'KeyM') $('#jump').focus();
  });
  addEventListener('keyup', e => keys.delete(e.code)); addEventListener('blur', () => keys.clear());
  const firstUnvisited = () => { const s = STOPS.find(s => !save.visited.includes(s.id)); return s ? s.n - 1 : 0; };
  const ray = new THREE.Raycaster(), ndc = new THREE.Vector2();
  canvas.addEventListener('pointerdown', e => { if (drag.id !== null) return; drag.id = e.pointerId; drag.x = e.clientX; drag.y = e.clientY; drag.moved = 0; drag.sx = e.clientX; drag.sy = e.clientY; canvas.setPointerCapture(e.pointerId); canvas.focus({ preventScroll: true }); });
  canvas.addEventListener('pointermove', e => { if (e.pointerId !== drag.id) return; const dx = e.clientX - drag.x, dy = e.clientY - drag.y; drag.x = e.clientX; drag.y = e.clientY; drag.moved += Math.abs(dx) + Math.abs(dy); if (drag.moved < 6) return; const k = e.pointerType === 'touch' ? 0.0062 : 0.0046; P.yaw -= dx * k; P.pitch = clamp(P.pitch - dy * k * 0.8, -1.05, 1.15); hintGone(); });
  const endDrag = e => { if (e.pointerId !== drag.id) return; drag.id = null; if (drag.moved < 8 && e.type === 'pointerup') tap(e.clientX, e.clientY, e.pointerType === 'touch'); };
  canvas.addEventListener('pointerup', endDrag); canvas.addEventListener('pointercancel', endDrag);
  canvas.addEventListener('wheel', e => { e.preventDefault(); const f = clamp(-e.deltaY * 0.012, -3, 3); tryMove(-Math.sin(P.yaw) * f, -Math.cos(P.yaw) * f); }, { passive: false });
  function pick(cx, cy) { const r = canvas.getBoundingClientRect(); ndc.set((cx - r.left) / r.width * 2 - 1, -((cy - r.top) / r.height) * 2 + 1); ray.setFromCamera(ndc, camera); ray.far = 70; const hit = ray.intersectObjects(ctx.picks, false)[0]; return hit ? hit.object.userData : null; }
  function tap(cx, cy, touch) {
    let d = pick(cx, cy); if (!d && touch) for (const [ox, oy] of [[18, 0], [-18, 0], [0, 18], [0, -18]]) { d = pick(cx + ox, cy + oy); if (d) break; }
    if (!d) return;
    if (d.person) return openPerson(d.person);
    openStop(d.stop);
    if (d.control) setControl(d.stop, d.control, d.option, true);
    if (d.find) { const note = d.stop.piece.onPick(d); if (note) { card.querySelector('.read').textContent = note; announce(note); } }
  }
  // thumb stick
  const stickEl = $('#stick'), knob = stickEl.firstElementChild;
  const touchQ = matchMedia('(pointer:coarse), (hover:none)'); const setTouch = () => document.documentElement.classList.toggle('touch', touchQ.matches || params.get('touch') === '1'); setTouch(); touchQ.addEventListener('change', setTouch);
  const stickMove = e => { const r = stickEl.getBoundingClientRect(), R = r.width / 2; let x = (e.clientX - r.left - R) / (R * 0.72), y = (e.clientY - r.top - R) / (R * 0.72); const m = Math.hypot(x, y); if (m > 1.25) { x *= 1.25 / m; y *= 1.25 / m; } stick.x = x; stick.y = y; knob.style.transform = `translate(${x * R * 0.6}px,${y * R * 0.6}px)`; };
  stickEl.addEventListener('pointerdown', e => { stick.id = e.pointerId; stickEl.setPointerCapture(e.pointerId); stickMove(e); hintGone(); e.preventDefault(); });
  stickEl.addEventListener('pointermove', e => { if (e.pointerId === stick.id) stickMove(e); });
  const stickEnd = e => { if (e.pointerId !== stick.id) return; stick.id = null; stick.x = stick.y = 0; knob.style.transform = ''; };
  stickEl.addEventListener('pointerup', stickEnd); stickEl.addEventListener('pointercancel', stickEnd);

  function tryMove(dx, dz) { let moved = false; if (canWalk(P.x + dx, P.z)) { P.x += dx; moved = true; } if (canWalk(P.x, P.z + dz)) { P.z += dz; moved = true; } return moved; }

  // cards ----------------------------------------------------------------------------------------
  const card = $('#card'), status = $('#status'); let liveEl = null;
  const announce = t => { status.textContent = ''; setTimeout(() => status.textContent = t, 30); };
  function setControl(s, id, value, fromWorld) {
    const c = s.controls.find(c => c.id === id), v = state.values[s.id];
    if (c.type === 'toggles') { const i = v[id].indexOf(value); if (i < 0) v[id] = [...v[id], value]; else v[id] = v[id].filter(x => x !== value); } else v[id] = c.type === 'slider' ? +value : value;
    s.piece.apply(v); lastShadow.t = 0;
    if (state.current === s) syncCard(s, fromWorld);
  }
  function syncCard(s, say) {
    const v = state.values[s.id];
    for (const c of s.controls) {
      if (c.type === 'slider') { const i = card.querySelector(`[data-c="${c.id}"]`); if (i && +i.value !== v[c.id]) i.value = v[c.id]; }
      else card.querySelectorAll(`[data-c="${c.id}"]`).forEach(b => { const on = c.type === 'toggles' ? v[c.id].includes(b.dataset.o) : v[c.id] === b.dataset.o; b.setAttribute(c.type === 'toggles' ? 'aria-pressed' : 'aria-checked', on); if (c.type === 'choice') b.tabIndex = on ? 0 : -1; });
    }
    const t = s.read(v); card.querySelector('.read').textContent = t; if (say) announce(t);
  }
  function header(numText, small, title, meet) {
    const h = el('div', 'card-head'), n = el('div', 'num' + (meet ? ' meet' : ''), numText), g = el('div', 'grow'); g.append(el('small', '', small), el('h2', '', title));
    const min = el('button', 'icon-btn', '–'); min.type = 'button'; min.setAttribute('aria-label', 'Shrink or grow this card'); min.setAttribute('aria-expanded', 'true'); min.addEventListener('click', () => { const m = card.classList.toggle('min'); document.documentElement.classList.toggle('card-min', m); min.setAttribute('aria-expanded', String(!m)); min.textContent = m ? '+' : '–'; });
    const x = el('button', 'icon-btn', '×'); x.type = 'button'; x.setAttribute('aria-label', 'Close and keep exploring'); x.addEventListener('click', () => { closeCard(); canvas.focus({ preventScroll: true }); });
    h.append(n, g, min, x); return h;
  }
  function listenBtn(text) { if (!('speechSynthesis' in window)) return null; const b = el('button', '', '🔊 Listen'); b.type = 'button'; b.addEventListener('click', () => { const sy = speechSynthesis; if (sy.speaking) { sy.cancel(); b.textContent = '🔊 Listen'; return; } const u = new SpeechSynthesisUtterance(text()); u.lang = 'en-CA'; u.rate = 0.95; u.onend = () => b.textContent = '🔊 Listen'; b.textContent = '■ Stop'; sy.speak(u); }); return b; }
  function openStop(s, focusCard) {
    if (state.current === s && !card.hidden) { if (focusCard) card.focus(); return; }
    if ('speechSynthesis' in window) speechSynthesis.cancel();
    state.current = s; state.person = null; state.dismissed = null; card.classList.remove('min'); document.documentElement.classList.remove('card-min'); card.replaceChildren(header(String(s.n), `Stop ${s.n} of ${STOPS.length} · ${s.place}`, s.title));
    const body = el('div', 'body'); body.append(el('p', '', s.text));
    for (const c of s.controls) {
      const wrap = el('div', 'ctl');
      if (c.type === 'slider') { const id = `c-${s.id}-${c.id}`, lab = el('label', '', c.label); lab.htmlFor = id; const i = el('input'); i.type = 'range'; i.id = id; i.min = c.min; i.max = c.max; i.step = 1; i.value = state.values[s.id][c.id]; i.dataset.c = c.id; i.addEventListener('input', () => setControl(s, c.id, i.value)); i.addEventListener('change', () => announce(s.read(state.values[s.id]))); wrap.append(lab, i); }
      else {
        const lab = el('span', '', c.label); lab.id = `l-${s.id}-${c.id}`; const o = el('div', 'opts' + (c.type === 'toggles' ? ' toggles' : '')); o.setAttribute('role', c.type === 'choice' ? 'radiogroup' : 'group'); o.setAttribute('aria-labelledby', lab.id);
        for (const op of c.options) { const b = el('button', '', op.label); b.type = 'button'; b.dataset.c = c.id; b.dataset.o = op.id; if (c.type === 'choice') b.setAttribute('role', 'radio'); b.addEventListener('click', () => setControl(s, c.id, op.id, true)); o.append(b); }
        if (c.type === 'choice') o.addEventListener('keydown', e => { const d = e.key === 'ArrowRight' || e.key === 'ArrowDown' ? 1 : e.key === 'ArrowLeft' || e.key === 'ArrowUp' ? -1 : 0; if (!d) return; e.preventDefault(); e.stopPropagation(); const bs = [...o.children], i = bs.indexOf(document.activeElement), n = bs[(i + d + bs.length) % bs.length]; n.focus(); n.click(); });
        wrap.append(lab, o);
      }
      body.append(wrap);
    }
    const read = el('p', 'read'); body.append(read);
    liveEl = s.piece.live ? el('p', 'live') : null; if (liveEl) body.append(liveEl);
    const th = el('details', 'think'), sm = el('summary', '', 'Think about it'); const ta = el('textarea'); ta.placeholder = 'Write a note for your passport'; ta.setAttribute('aria-label', `Your note for ${s.title}`); ta.value = save.notes[s.id] || ''; ta.addEventListener('input', () => { save.notes[s.id] = ta.value.slice(0, 600); persist(); });
    th.append(sm, el('p', '', s.think), ta); body.append(th);
    const acts = el('div', 'acts'), a = el('a', 'primary', 'Open the lesson'); a.href = LESSON_BASE + s.slug + '.html'; a.setAttribute('aria-label', `Open the lesson: ${s.lesson}`);
    const lb = listenBtn(() => `${s.title}. ${s.text} ${s.read(state.values[s.id])}`); const nx = el('button', 'next', s.n < STOPS.length ? `Stop ${s.n + 1} →` : 'Back to stop 1'); nx.type = 'button'; nx.addEventListener('click', () => jump(STOPS[s.n % STOPS.length]));
    acts.append(a); if (lb) acts.append(lb); acts.append(nx); body.append(acts); card.append(body);
    card.hidden = false; document.documentElement.classList.add('card-open'); for (const c of s.controls) if (c.onOpen && !s.opened) { state.values[s.id][c.id] = c.onOpen; s.piece.apply(state.values[s.id]); } s.opened = true; syncCard(s); card.scrollTop = 0;
    if (!save.visited.includes(s.id)) { save.visited.push(s.id); persist(); }
    refreshProgress(); $('#jump').value = s.id; announce(`Stop ${s.n}: ${s.title}. ${s.text}`); if (focusCard) card.focus();
  }
  function openPerson(p) {
    if ('speechSynthesis' in window) speechSynthesis.cancel();
    state.current = null; state.person = p; state.personAt = { x: P.x, z: P.z }; liveEl = null; card.classList.remove('min'); document.documentElement.classList.remove('card-min'); card.replaceChildren(header('☺', 'Meet the people', p.name, true));
    const body = el('div', 'body'); body.append(el('p', '', `${p.role}. ${p.tagline}.`), el('p', '', 'This statue is an illustration. Open the page to talk with them and walk through their world.'));
    const acts = el('div', 'acts'), a = el('a', 'primary', `Meet ${p.name.replace(/^The /, 'the ')}`); a.href = `${LESSON_BASE}meet-${p.slug}.html`; acts.append(a); body.append(acts); card.append(body);
    card.hidden = false; document.documentElement.classList.add('card-open'); announce(`${p.name}. ${p.role}.`);
  }
  function welcome() {
    state.current = null; state.person = null; liveEl = null; card.classList.remove('min'); document.documentElement.classList.remove('card-min'); card.replaceChildren(header('✦', 'Grade 5 · Ancient Civilizations', 'Welcome to the Crossroads', true));
    const body = el('div', 'body'); body.append(el('p', '', 'This valley is an illustration. It mixes ideas from many ancient places so you can walk between them. Twelve stops wait along the road, one for each lesson.'), el('p', '', document.documentElement.classList.contains('touch') ? 'Use your left thumb on the circle to walk. Drag to look. Tap a numbered pin to travel there.' : 'Walk with W A S D or the arrow keys. Drag to look around. Click a numbered pin to travel there.'));
    const acts = el('div', 'acts'), go = el('button', 'primary', save.visited.length && save.visited.length < STOPS.length ? 'Go to my next stop' : 'Go to stop 1'); go.type = 'button'; go.addEventListener('click', () => jump(STOPS[save.visited.length < STOPS.length ? firstUnvisited() : 0])); const ex = el('button', '', 'Explore on my own'); ex.type = 'button'; ex.addEventListener('click', () => { closeCard(); canvas.focus({ preventScroll: true }); }); acts.append(go, ex); body.append(acts); card.append(body);
    card.hidden = false; document.documentElement.classList.add('card-open'); state.welcome = true;
  }
  function closeCard() { state.welcome = false; if (card.hidden) return; if ('speechSynthesis' in window) speechSynthesis.cancel(); state.dismissed = state.current; state.current = null; state.person = null; card.hidden = true; document.documentElement.classList.remove('card-open'); }
  function nearest() { let stop = null, d = 1e9, person = null, pd = 1e9; for (const s of STOPS) { const q = Math.min(Math.hypot(P.x - s.anchor[0], P.z - s.anchor[1]), Math.hypot(P.x - s.focus[0], P.z - s.focus[1])); if (q < d) { d = q; stop = s; } } for (const p of PEOPLE) { const q = Math.hypot(P.x - p.x, P.z - p.z); if (q < pd) { pd = q; person = p; } } return { stop, d, person, pd }; }

  // bar, jump menu, passport, help, theme ----------------------------------------------------------
  const jumpSel = $('#jump'); jumpSel.append(new Option('Jump to a stop…', '')); for (const s of STOPS) jumpSel.append(new Option(`${s.n}. ${s.title}`, s.id));
  jumpSel.addEventListener('change', () => { const s = STOPS.find(s => s.id === jumpSel.value); if (s) jump(s); });
  function refreshProgress() { $('#count').textContent = `${save.visited.length}/${STOPS.length}`; for (const s of STOPS) { s.pin.el.classList.toggle('done', save.visited.includes(s.id)); s.pin.el.classList.toggle('here', state.current === s); } }
  const pass = $('#passport'), passBody = $('#passport-body');
  $('#passport-btn').addEventListener('click', () => { passBody.replaceChildren(); for (const s of STOPS) { const got = save.visited.includes(s.id), d = el('div', 'stamp' + (got ? ' got' : '')); if (got) d.append(el('span', 'tick', '✓ Visited')); d.append(el('b', '', `${s.n}. ${s.title}`), el('small', '', s.lesson)); if (save.notes[s.id]) d.append(el('p', '', save.notes[s.id])); passBody.append(d); } $('#pp-name').value = save.name || ''; pass.showModal(); });
  $('#pp-name').addEventListener('input', e => { save.name = e.target.value.slice(0, 40); persist(); });
  $('#pp-print').addEventListener('click', () => window.print());
  $('#help-btn').addEventListener('click', () => $('#help').showModal());
  let night = document.documentElement.classList.contains('dark') ? 1 : 0, nightCur = night;
  $('#theme-btn').addEventListener('click', () => { const d = !document.documentElement.classList.contains('dark'); document.documentElement.classList.toggle('dark', d); night = d ? 1 : 0; try { localStorage.setItem('polsky-theme', JSON.stringify(d)); } catch { } });
  $('#full-btn').addEventListener('click', () => { if (document.fullscreenElement) document.exitFullscreen(); else document.documentElement.requestFullscreen?.().catch(() => { }); });
  if (!document.documentElement.requestFullscreen) $('#full-btn').hidden = true;
  const hint = $('#hint'); const hintText = () => hint.textContent = document.documentElement.classList.contains('touch') ? 'Left thumb walks · drag to look · tap a pin to travel' : 'W A S D to walk · drag to look · click a pin to travel';
  hintText(); touchQ.addEventListener('change', hintText); let hintT = 0; function hintGone() { if (!state.moved) { state.moved = true; hintT = performance.now(); } }

  // minimap --------------------------------------------------------------------------------------
  const map = $('#map'), mg = map.getContext('2d'), MW = map.width, MH = map.height, mb = WORLD.walk;
  const mx = x => (x - mb.minX + 8) / (mb.maxX - mb.minX + 16) * MW, mz = z => (1 - (z - mb.minZ + 8) / (mb.maxZ - mb.minZ + 16)) * MH * -1 + MH; // north (−z) at the top
  const mzz = z => (z - mb.minZ + 8) / (mb.maxZ - mb.minZ + 16) * MH;
  function drawMap() {
    const dark = document.documentElement.classList.contains('dark'); mg.clearRect(0, 0, MW, MH);
    mg.fillStyle = dark ? '#1b2340' : '#f1e4c2'; mg.fillRect(0, 0, MW, MH);
    mg.strokeStyle = dark ? '#3f79b8' : '#5aa3c6'; mg.lineWidth = 12; mg.lineCap = 'round'; mg.beginPath(); for (let x = -80; x <= 80; x += 8) { const X = mx(x), Y = mzz(riverZ(x)); x === -80 ? mg.moveTo(X, Y) : mg.lineTo(X, Y); } mg.stroke();
    mg.strokeStyle = dark ? '#8a7a5a' : '#b89a62'; mg.lineWidth = 5; for (const w of WALLS) { mg.beginPath(); mg.moveTo(mx(-64), mzz(w.z)); mg.lineTo(mx(-w.gap - 2), mzz(w.z)); mg.moveTo(mx(w.gap + 2), mzz(w.z)); mg.lineTo(mx(64), mzz(w.z)); mg.stroke(); } mg.strokeRect(mx(-64), mzz(WALLS[1].z), mx(64) - mx(-64), mzz(WALLS[0].z) - mzz(WALLS[1].z));
    mg.strokeStyle = dark ? '#d8c08e' : '#9a7a44'; mg.lineWidth = 3; mg.setLineDash([7, 6]); mg.beginPath(); ROAD.forEach(([x, z], i) => i ? mg.lineTo(mx(x), mzz(z)) : mg.moveTo(mx(x), mzz(z))); mg.stroke(); mg.setLineDash([]);
    mg.font = '800 17px Manrope, "DM Sans", sans-serif'; mg.textAlign = 'center'; mg.textBaseline = 'middle';
    for (const s of STOPS) { const X = mx(s.anchor[0]), Y = mzz(s.anchor[1]), got = save.visited.includes(s.id); mg.beginPath(); mg.arc(X, Y, 13, 0, 7); mg.fillStyle = got ? '#17806f' : '#234e94'; mg.fill(); mg.lineWidth = state.current === s ? 5 : 2.5; mg.strokeStyle = '#f0c35a'; mg.stroke(); mg.fillStyle = '#fff8e2'; mg.fillText(String(s.n), X, Y + 1); }
    const X = mx(P.x), Y = mzz(P.z); mg.save(); mg.translate(X, Y); mg.rotate(-P.yaw); mg.beginPath(); mg.moveTo(0, -15); mg.lineTo(10, 11); mg.lineTo(0, 5); mg.lineTo(-10, 11); mg.closePath(); mg.fillStyle = '#e4572e'; mg.fill(); mg.lineWidth = 2.5; mg.strokeStyle = '#fff'; mg.stroke(); mg.restore();
  }
  map.addEventListener('click', e => { const r = map.getBoundingClientRect(), X = (e.clientX - r.left) / r.width * MW, Y = (e.clientY - r.top) / r.height * MH; let best = null, bd = 1e9; for (const s of STOPS) { const d = Math.hypot(mx(s.anchor[0]) - X, mzz(s.anchor[1]) - Y); if (d < bd) { bd = d; best = s; } } if (best) jump(best); });

  // frame ----------------------------------------------------------------------------------------
  let shift = 0, shiftY = 0, shiftApplied = 0, baseFov = 64;
  let w = 0, h = 0; function resize() { const r = canvas.getBoundingClientRect(); w = Math.max(1, r.width); h = Math.max(1, r.height); renderer.setSize(w, h, false); camera.aspect = w / h; baseFov = camera.fov = w < h ? 74 : 64; shiftApplied = -1; camera.clearViewOffset(); camera.updateProjectionMatrix(); }
  new ResizeObserver(resize).observe(canvas); resize();
  let last = performance.now(), slow = 0, mapT = 0, wet = -0.6, hazeCur = 0, frames = 0; const waterBlue = new THREE.Color('#3f93b8'), waterMud = new THREE.Color('#8f7a52');
  function setTier(n) {
    quality.tier = n;
    if (n >= 1 && quality.ratio > 1) { quality.ratio = 1; renderer.setPixelRatio(1); resize(); }
    if (n >= 2 && quality.shadows) { quality.shadows = false; env.sun.castShadow = false; renderer.shadowMap.needsUpdate = true; }
    if (n >= 3) { quality.ratio = 0.7; renderer.setPixelRatio(0.7); resize(); if (env.tufts) env.tufts.visible = false; if (env.clouds) env.clouds.visible = false; }
  }
  { const q = +params.get('q'); if (q > 0) setTier(Math.min(3, q)); }
  function frame(now) {
    const raw = (now - last) / 1000; const dt = Math.min(raw, 0.066); last = now; const t = now / 1000, still = reducedQ.matches; frames++;
    state.fps = frames < 4 ? 1 / Math.max(raw, 0.001) : lerp(state.fps, 1 / Math.max(raw, 0.001), 0.12);
    // adapt quality if the device is struggling
    if (frames > 20 && !document.hidden && raw < 1) { if (raw > 0.042) slow += raw; else if (raw < 0.03) slow = Math.max(0, slow - raw * 0.5); if (slow > 2.5 && quality.tier < 3) { slow = 0; setTier(quality.tier + 1); } }
    // move
    const blocked = !!document.querySelector('dialog[open]');
    let f = (keys.has('KeyW') || keys.has('ArrowUp') ? 1 : 0) - (keys.has('KeyS') || keys.has('ArrowDown') ? 1 : 0) - stick.y, sd = (keys.has('KeyD') ? 1 : 0) - (keys.has('KeyA') ? 1 : 0) + (Math.abs(stick.x) > 0.35 && Math.abs(stick.y) > 0.6 ? 0 : 0);
    const turn = (keys.has('ArrowLeft') || keys.has('KeyQ') ? 1 : 0) - (keys.has('ArrowRight') || keys.has('KeyE') ? 1 : 0) - stick.x * 0.85;
    if (blocked) { f = 0; sd = 0; } else P.yaw += turn * 1.75 * dt;
    const mag = Math.hypot(f, sd), run = keys.has('ShiftLeft') || keys.has('ShiftRight') || Math.abs(stick.y) > 1.02;
    const inWater = heightAt(P.x, P.z) < env.waterY - 0.25 && walkHeight(P.x, P.z) < env.waterY;
    const sp = (run ? 10.5 : 5.4) * (inWater ? 0.5 : 1) * Math.min(1, mag || 0);
    const tx = mag ? (-Math.sin(P.yaw) * f + Math.cos(P.yaw) * sd) / mag * sp : 0, tz = mag ? (-Math.cos(P.yaw) * f - Math.sin(P.yaw) * sd) / mag * sp : 0;
    const acc = Math.min(1, dt * 9); P.vx = lerp(P.vx, tx, acc); P.vz = lerp(P.vz, tz, acc);
    if (Math.abs(P.vx) + Math.abs(P.vz) > 0.02) { tryMove(P.vx * dt, P.vz * dt); if (state.welcome && Math.hypot(P.x - START.x, P.z - START.z) > 4) closeCard(); }
    P.ground = walkHeight(P.x, P.z); const bob = still ? 0 : Math.sin(t * 9) * 0.035 * Math.min(1, Math.hypot(P.vx, P.vz) / 5);
    const ty = Math.max(P.ground, inWater ? env.waterY - 0.9 : -9) + P.eye; P.y = Math.abs(ty - P.y) > 3 ? ty : lerp(P.y, ty, Math.min(1, dt * 12));
    camera.position.set(P.x, P.y + bob, P.z); camera.rotation.set(P.pitch, P.yaw, 0);
    { const open = !card.hidden && !card.classList.contains('min');
      const wantX = open && w > 720 && !(h < 520 && w > h) ? Math.min(380, w * 0.3) : 0, wantY = open && w <= 720 && h > w ? card.offsetHeight * 0.62 : 0, k = still ? 1 : Math.min(1, dt * 5);
      shift = lerp(shift, wantX, k); shiftY = lerp(shiftY, wantY, k); if (Math.abs(shift - wantX) < 0.6) shift = wantX; if (Math.abs(shiftY - wantY) < 0.6) shiftY = wantY;
      const key = Math.round(shift) * 4096 + Math.round(shiftY);
      if (key !== shiftApplied) { shiftApplied = key; camera.fov = 2 * Math.atan(Math.tan(baseFov * Math.PI / 360) * (h + shiftY) / h) * 180 / Math.PI; if (key) camera.setViewOffset(w + shift, h + shiftY, 0, shiftY, w, h); else camera.clearViewOffset(); camera.updateProjectionMatrix(); } }
    // world
    for (const s of STOPS) s.piece.update(t, dt, P);
    people.update(t, dt, heightAt, still);
    env.waterY = lerp(-0.8, 1.14, env.flood) - env.dry * 0.9; env.water.position.y = env.waterY; wet = Math.max(wet - dt * 0.03, env.waterY); if (env.dry > 0.5) wet = Math.min(wet, lerp(wet, env.waterY, dt)); env.uniforms.uWet.value = wet;
    if (!still) env.waterTex.offset.x = t * 0.012; env.water.material.color.copy(waterBlue).lerp(waterMud, clamp((env.flood - 0.3) * 1.1, 0, 0.75));
    nightCur = still ? night : lerp(nightCur, night, Math.min(1, dt * 2)); hazeCur = lerp(hazeCur, env.haze, Math.min(1, dt * 2)); scn.applyMood(scene, env, nightCur, hazeCur);
    if (!still) env.clouds.position.x = ((t * 0.6) % 120) - 60;
    // sun and shadow follow the walker
    if (quality.shadows && (Math.hypot(P.x - lastShadow.x, P.z - lastShadow.z) > 6 || t - lastShadow.t > 0.2)) { const sx = Math.round(P.x / 6) * 6, sz = Math.round(P.z / 6) * 6 - 14 * Math.cos(P.yaw), sxx = sx - 14 * Math.sin(P.yaw); env.sun.target.position.set(sxx, 0, sz); env.sun.position.set(sxx, 0, sz).add(env.sunOffset); env.sun.target.updateMatrixWorld(); lastShadow.x = P.x; lastShadow.z = P.z; lastShadow.t = t; renderer.shadowMap.needsUpdate = true; }
    renderer.render(scene, camera);
    labels.update(w, h); pinLabels.update(w, h);
    const nextStop = STOPS.find(s => !save.visited.includes(s.id)) || null;
    for (const s of STOPS) { const d = Math.hypot(P.x - s.focus[0], P.z - s.focus[1]); s.pin.el.classList.toggle('far', d > 46); s.pin.show = !(state.current === s && d < 30) && (d < 90 || s === nextStop); }
    // arrive at a stop: open its card once
    if (state.ready && !blocked) { const n = nearest(); const da = n.stop ? Math.hypot(P.x - n.stop.anchor[0], P.z - n.stop.anchor[1]) : 1e9; if (da < 6.5 && state.current !== n.stop && state.dismissed !== n.stop && !state.person && !state.welcome) openStop(n.stop); if (state.dismissed && Math.hypot(P.x - state.dismissed.anchor[0], P.z - state.dismissed.anchor[1]) > 13) state.dismissed = null; if (state.current && Math.min(Math.hypot(P.x - state.current.anchor[0], P.z - state.current.anchor[1]), Math.hypot(P.x - state.current.focus[0], P.z - state.current.focus[1])) > 34) closeCard(); if (state.person && Math.hypot(P.x - state.personAt.x, P.z - state.personAt.z) > 10) closeCard(); }
    if (liveEl && state.current && state.current.piece.live && frames % 6 === 0) liveEl.textContent = state.current.piece.live(P);
    if (now - mapT > 140) { drawMap(); mapT = now; }
    if (state.moved && hintT && now - hintT > 2500) { hint.classList.add('gone'); hintT = 0; }
    requestAnimationFrame(frame);
  }
  // start ----------------------------------------------------------------------------------------
  const startStop = STOPS.find(s => s.id === params.get('stop') || s.slug === params.get('stop') || s.id === location.hash.slice(1));
  place(START.x, START.z, 0, -0.03); refreshProgress();
  if (startStop) jump(startStop); else welcome();
  renderer.compile(scene, camera); requestAnimationFrame(now => { last = now; frame(now); state.ready = true; $('#loading').classList.add('done'); setTimeout(() => $('#loading').remove(), 700); });
  W = window.__walk = { state, P, STOPS, PEOPLE, jump, openStop, openPerson, closeCard, setControl, env, renderer, quality, save, place, scene, camera, people };
}
boot().catch(e => fallback(e && e.message || e));

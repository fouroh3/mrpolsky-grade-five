// Shared engine for the Grade 5 "step inside" worlds: renderer, walking, looking, stops, cards, labels.
// A world (water cycle, digestion, number-line city) describes itself with startWorld(def).
// Nothing here knows about any one topic. Three.js r160 is vendored next to this file.
import * as THREE from './three.module.min.js';
export { THREE };

export const $ = s => document.querySelector(s);
export const el = (tag, cls, text) => { const n = document.createElement(tag); if (cls) n.className = cls; if (text != null) n.textContent = text; return n; };
export const clamp = (v, a, b) => Math.min(b, Math.max(a, v));
export const lerp = (a, b, t) => a + (b - a) * t;
export const smooth = t => t * t * (3 - 2 * t);
export const rand = (() => { let s = 1234567; return () => (s = (s * 16807) % 2147483647) / 2147483647; })();
export const reducedQ = matchMedia('(prefers-reduced-motion: reduce)');
const params = new URLSearchParams(location.search);

// ---- small UI builders the worlds use inside a stop card -------------------------------------------------
export const ui = {
  slider({ label, min, max, step = 1, value, fmt = v => v, on, track }) {
    const wrap = el('div', 'ctl'), id = 'sl' + Math.random().toString(36).slice(2, 7);
    const lab = el('label'); lab.htmlFor = id; const name = el('span', '', label), out = el('output'); out.setAttribute('for', id); lab.append(name, out);
    const inp = el('input'); inp.type = 'range'; inp.id = id; inp.min = min; inp.max = max; inp.step = step; inp.value = value; if (track) inp.style.setProperty('--track', track);
    const sync = () => { out.textContent = fmt(+inp.value); inp.setAttribute('aria-valuetext', String(fmt(+inp.value))); };
    inp.addEventListener('input', () => { sync(); on(+inp.value); }); sync(); wrap.append(lab, inp);
    wrap.set = v => { inp.value = v; sync(); }; wrap.input = inp; return wrap;
  },
  buttons(label, items, on, { toggle = false } = {}) {
    const wrap = el('div', 'ctl'); if (label) wrap.append(el('span', '', label)); const row = el('div', 'opts'); wrap.append(row);
    const btns = items.map(it => { const b = el('button', '', it.label); b.type = 'button'; if (toggle || it.value != null) b.setAttribute('aria-pressed', it.on ? 'true' : 'false'); b.addEventListener('click', () => { if (toggle) b.setAttribute('aria-pressed', b.getAttribute('aria-pressed') === 'true' ? 'false' : 'true'); else if (it.value != null) { btns.forEach(x => x.setAttribute('aria-pressed', 'false')); b.setAttribute('aria-pressed', 'true'); } on(it, b); }); row.append(b); return b; });
    wrap.btns = btns; return wrap;
  },
  read(html) { const p = el('p', 'read'); p.setAttribute('aria-live', 'polite'); p.innerHTML = html || ''; p.set = h => { p.innerHTML = h; }; return p; },
  text(html) { const p = el('p'); p.innerHTML = html; return p; },
};

// ---- labels: little HTML chips that follow a point in the 3D scene ---------------------------------------
export class Labels {
  constructor(root, camera) { this.root = root; this.camera = camera; this.items = []; this.v = new THREE.Vector3(); }
  add(pos, html, cls = 'chip', o = {}) {
    const n = el(o.button ? 'button' : 'div', 'wl ' + cls); if (o.html) n.innerHTML = html; else n.textContent = html; if (o.button) n.type = 'button';
    this.root.append(n); const it = { el: n, pos, max: o.max || 60, min: o.min || 0, fade: o.fade !== false, dx: o.dx || 0, dy: o.dy || 0, anchor: o.anchor || 'above', on: true }; this.items.push(it); return it;
  }
  update(w, h) {
    const cam = this.camera;
    for (const it of this.items) {
      if (!it.on) { if (!it.el.hidden) it.el.hidden = true; continue; }
      const p = typeof it.pos === 'function' ? it.pos(this.v) : this.v.copy(it.pos);
      const dx = p.x - cam.position.x, dy = p.y - cam.position.y, dz = p.z - cam.position.z, d = Math.hypot(dx, dy, dz);
      p.project(cam);
      const vis = p.z < 1 && p.z > -1 && Math.abs(p.x) < 1.15 && Math.abs(p.y) < 1.15 && d < it.max && d >= it.min;
      if (!vis) { if (!it.el.hidden) it.el.hidden = true; continue; }
      if (it.el.hidden) it.el.hidden = false;
      const x = (p.x * 0.5 + 0.5) * w + it.dx, y = (-p.y * 0.5 + 0.5) * h + it.dy;
      const t = it.anchor === 'center' ? 'translate(-50%,-50%)' : it.anchor === 'below' ? 'translate(-50%,10px)' : 'translate(-50%,calc(-100% - 8px))';
      it.el.style.transform = `translate(${x.toFixed(1)}px,${y.toFixed(1)}px) ${t}`;
      if (it.fade) it.el.style.opacity = clamp(1.6 - d / it.max * 1.6, 0.25, 1).toFixed(2);
      if (it.far) it.el.classList.toggle('far', d > it.far);
    }
  }
}

// ---- a soft gradient sky dome (also used to light the scene) ---------------------------------------------
export function skyDome({ top = '#3b78d8', mid = '#9ccdf7', bottom = '#e8f3ff', sun = null, radius = 900 } = {}) {
  const mat = new THREE.ShaderMaterial({
    side: THREE.BackSide, depthWrite: false, fog: false,
    uniforms: { top: { value: new THREE.Color(top) }, mid: { value: new THREE.Color(mid) }, bottom: { value: new THREE.Color(bottom) }, sunDir: { value: sun ? sun.clone().normalize() : new THREE.Vector3(0, 1, 0) }, sunOn: { value: sun ? 1 : 0 } },
    vertexShader: 'varying vec3 vP; void main(){ vP = normalize(position); gl_Position = projectionMatrix*modelViewMatrix*vec4(position,1.0); }',
    fragmentShader: 'uniform vec3 top; uniform vec3 mid; uniform vec3 bottom; uniform vec3 sunDir; uniform float sunOn; varying vec3 vP; void main(){ float h = vP.y; vec3 c = h>0.0 ? mix(mid, top, pow(clamp(h,0.0,1.0),0.55)) : mix(mid, bottom, clamp(-h*3.0,0.0,1.0)); float s = max(dot(normalize(vP), sunDir),0.0); c += sunOn*(pow(s,900.0)*2.2 + pow(s,40.0)*0.35 + pow(s,6.0)*0.08)*vec3(1.0,0.92,0.7); gl_FragColor = vec4(c,1.0); }',
  });
  const m = new THREE.Mesh(new THREE.SphereGeometry(radius, 32, 16), mat); m.renderOrder = -10; m.frustumCulled = false; return m;
}

// ---- the shell: top bar, card, stick, dialogs ------------------------------------------------------------
function mountShell(def) {
  const app = $('#app');
  app.innerHTML = `
  <canvas id="view" tabindex="0" role="application" aria-label="${def.ariaLabel}"></canvas>
  <div id="labels"></div><div id="pins"></div>
  <header id="bar">
    <a class="back" href="${def.unitHref}" aria-label="Back to the lesson"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M15 5l-7 7 7 7"/></svg><span>Lesson</span></a>
    <div class="brand"><strong>${def.title}</strong><span>${def.subtitle}</span></div>
    <label class="jump"><span class="sr">Travel to a stop</span><select id="jump"></select></label>
    <button id="help-btn" type="button" aria-label="How to move" aria-haspopup="dialog"><svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M9.5 9.5a2.5 2.5 0 1 1 3.5 2.3c-.7.4-1 .9-1 1.7M12 17h.01"/></svg></button>
    <button id="full-btn" type="button" aria-label="Full screen"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 9V4h5M20 9V4h-5M4 15v5h5M20 15v5h-5"/></svg></button>
    <button id="theme-btn" type="button" aria-label="Switch light and dark"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M20 14.5A8 8 0 0 1 9.5 4 8 8 0 1 0 20 14.5z"/></svg></button>
    <span id="count" title="Stops visited" aria-label="Stops visited">0/0</span>
  </header>
  <div id="cap" role="status" hidden></div>
  <aside id="card" aria-label="Stop information" tabindex="-1" hidden></aside>
  <button id="act" type="button" hidden></button>
  <button id="tour" type="button" hidden></button>
  <div id="stick" aria-hidden="true"><i></i></div>
  <p id="hint" aria-hidden="true"></p>
  <p id="status" class="sr" role="status" aria-live="polite"></p>
  <div id="fade" aria-hidden="true"></div>
  <div id="loading"><div><strong>${def.title}</strong><span>${def.loadingText || 'Getting ready…'}</span></div></div>`;
  const dlg = el('dialog'); dlg.id = 'help'; dlg.setAttribute('aria-labelledby', 'help-title');
  dlg.innerHTML = `<form method="dialog" class="dlg-head"><h2 id="help-title">How to explore</h2><button aria-label="Close">×</button></form>
  <div class="help-grid"><div><h3>Keyboard and mouse</h3><ul><li><kbd>W</kbd><kbd>A</kbd><kbd>S</kbd><kbd>D</kbd> or arrow keys to move</li><li>Hold <kbd>Shift</kbd> to go faster</li><li>Drag to look around</li><li>Click a glowing label or a pin to learn about it</li><li><kbd>Enter</kbd> opens the nearest stop. <kbd>N</kbd> goes to the next stop. <kbd>Esc</kbd> closes a card.</li></ul></div>
  <div><h3>Touch</h3><ul><li>Left thumb on the circle to move</li><li>Drag anywhere else to look</li><li>Tap a numbered pin to travel there</li><li>Tap glowing labels and objects to use them</li></ul></div></div>
  <p class="note">${def.honest}</p>`;
  document.body.append(dlg);
  const fb = el('section'); fb.id = 'fallback'; fb.hidden = true; fb.setAttribute('aria-labelledby', 'fb-title'); fb.innerHTML = `<h1 id="fb-title">${def.title}</h1><p>This device could not start the 3D world, so here are the stops as a list. Each one links to the lesson.</p><ol id="fb-list"></ol>`;
  document.body.append(fb);
}

// ---- startWorld -----------------------------------------------------------------------------------------
export async function startWorld(def) {
  mountShell(def);
  const save = (() => { try { return Object.assign({ visited: [] }, JSON.parse(localStorage.getItem('g5-world-' + def.id) || '{}')); } catch { return { visited: [] }; } })();
  const persist = () => { try { localStorage.setItem('g5-world-' + def.id, JSON.stringify(save)); } catch { } };
  const stops = def.stops;
  const probe = document.createElement('canvas');
  if (!probe.getContext('webgl2') || params.get('view') === 'list') return fallback(def, stops);

  const canvas = $('#view'), app = $('#app');
  const low = (navigator.hardwareConcurrency || 4) <= 4 || (navigator.deviceMemory || 8) <= 4 || matchMedia('(pointer:coarse)').matches;
  const quality = { tier: +(params.get('q') || 0), low, ratioMax: Math.min(devicePixelRatio || 1, low ? 1.25 : 1.6), shadows: true };
  const renderer = new THREE.WebGLRenderer({ canvas, antialias: true, powerPreference: 'high-performance' });
  renderer.outputColorSpace = THREE.SRGBColorSpace; renderer.toneMapping = THREE.ACESFilmicToneMapping; renderer.toneMappingExposure = def.exposure || 1.0;
  renderer.shadowMap.enabled = true; renderer.shadowMap.type = THREE.PCFSoftShadowMap;
  const scene = new THREE.Scene(), camera = new THREE.PerspectiveCamera(64, 1, 0.1, 1200); camera.rotation.order = 'YXZ';
  const labels = new Labels($('#labels'), camera), pinLabels = new Labels($('#pins'), camera);
  const picks = [];
  const tierHooks = [];
  const ctx = {
    THREE, scene, camera, renderer, labels, pinLabels, quality, picks, reduced: () => reducedQ.matches, onTier: f => tierHooks.push(f),
    pick(mesh, fn, hint) { mesh.userData.onTap = fn; mesh.userData.hint = hint; picks.push(mesh); return mesh; },
    announce: t => { const s = $('#status'); s.textContent = ''; setTimeout(() => s.textContent = t, 30); },
    caption(title, text) { const c = $('#cap'); if (!title) { c.hidden = true; return; } c.hidden = false; c.innerHTML = ''; const b = el('b', '', title); c.append(b, document.createTextNode(text || '')); },
  };
  const P = { x: 0, y: 0, z: 0, yaw: 0, pitch: 0, baseYaw: 0, vx: 0, vz: 0, ground: 0, eye: def.eye || 1.65, bob: 0 };
  ctx.P = P;
  const world = def.build(ctx);   // { update(dt,t), apply? }
  const input = { fwd: 0, strafe: 0, turn: 0, run: false };
  const state = { stop: null, ready: false, fps: 60, moved: false, free: true };
  const place = (x, z, yaw, pitch = -0.04) => { P.x = x; P.z = z; P.yaw = yaw; P.pitch = pitch; P.vx = P.vz = 0; P.ground = def.ground ? (def.ground(x, z) ?? 0) : 0; P.y = P.ground + P.eye; };
  place(def.start.x, def.start.z, def.start.yaw, def.start.pitch);

  // sizing
  const resize = () => { const w = app.clientWidth, h = app.clientHeight; renderer.setPixelRatio(quality.tier === 0 ? quality.ratioMax : quality.tier === 1 ? Math.min(quality.ratioMax, 1) : 0.75); renderer.setSize(w, h, false); camera.aspect = w / h; camera.fov = w / h < 0.8 ? 78 : w / h < 1.2 ? 70 : 62; camera.updateProjectionMatrix(); };
  new ResizeObserver(resize).observe(app); resize();
  const setTier = n => { quality.tier = n; resize(); for (const f of tierHooks) f(n); };

  // ---- stops, pins, travel menu
  const jumpSel = $('#jump'); jumpSel.append(new Option('Travel to…', ''));
  for (const s of stops) jumpSel.append(new Option(`${s.n}. ${s.title}`, s.id));
  jumpSel.addEventListener('change', () => { const s = stops.find(s => s.id === jumpSel.value); jumpSel.value = ''; if (s) jump(s); });
  const updateCount = () => { $('#count').textContent = `${save.visited.length}/${stops.length}`; };
  updateCount();
  const dist = s => def.dist ? def.dist(P, s) : Math.hypot(P.x - s.anchor[0], P.z - s.anchor[1]);
  for (const s of stops) {
    s.pin = pinLabels.add(typeof s.pinAt === 'function' ? s.pinAt : (s.pinAt || new THREE.Vector3(...s.look)), `<b>${s.n}</b><span>${s.short || s.title}</span>`, 'pin', { html: true, button: true, max: s.pinMax || 520, fade: false });
    s.pin.far = 30; s.pin.el.style.setProperty('--pin1', s.color || '#4d8ff0');
    s.pin.el.setAttribute('aria-label', `Stop ${s.n}: ${s.title}. ${dist(s) > 12 ? 'Go there.' : 'Open.'}`);
    s.pin.el.addEventListener('click', () => { if (dist(s) > (def.near || 12)) jump(s); else open(s); });
  }

  // ---- card
  const card = $('#card'); let cardObs = null;
  function open(s, quiet) {
    state.stop = s; card.hidden = false; card.classList.remove('min'); card.replaceChildren();
    const head = el('div', 'card-head'), n = el('div', 'n', String(s.n)); n.style.setProperty('--pin1', s.color || '#4d8ff0'); n.setAttribute('aria-hidden', 'true');
    const g = el('div', 'grow'); g.append(el('small', '', s.kicker || `Stop ${s.n}`), el('h2', '', s.title));
    const min = el('button', 'icon-btn', '–'); min.type = 'button'; min.setAttribute('aria-label', 'Shrink this card'); min.addEventListener('click', () => { card.classList.toggle('min'); min.textContent = card.classList.contains('min') ? '+' : '–'; min.setAttribute('aria-label', card.classList.contains('min') ? 'Open this card' : 'Shrink this card'); });
    const x = el('button', 'icon-btn', '×'); x.type = 'button'; x.setAttribute('aria-label', 'Close this card'); x.addEventListener('click', () => close(true));
    head.append(n, g, min, x);
    const body = el('div', 'body'); body.append(ui.text(s.text)); if (s.build) s.build(body, ctx, s);
    if (s.think) { const d = el('details', 'think'); d.append(el('summary', '', 'Think about it'), ui.text(s.think)); body.append(d); }
    const acts = el('div', 'acts'); if (def.lessonHref) { const a = el('a', 'primary'); a.href = def.lessonHref + (s.lesson ? '' : ''); a.textContent = def.lessonCta || 'Back to the lesson'; acts.append(a); }
    const i = stops.indexOf(s), nx = stops[(i + 1) % stops.length]; const nb = el('button', 'next', `Next: ${nx.short || nx.title} →`); nb.type = 'button'; nb.addEventListener('click', () => jump(nx)); acts.append(nb);
    card.append(head, body, acts);
    if (!save.visited.includes(s.id)) { save.visited.push(s.id); persist(); updateCount(); }
    for (const t of stops) t.pin.el.classList.toggle('done', save.visited.includes(t.id)), t.pin.el.classList.toggle('here', t === s);
    if (s.onOpen) s.onOpen(ctx, s);
    ctx.announce(`${s.title}. ${s.text.replace(/<[^>]+>/g, '')}`);
    if (!quiet) { try { history.replaceState(null, '', '#' + s.id); } catch { } }
    syncCardH(); hintGone();
  }
  function close(focus) { const s = state.stop; card.hidden = true; state.stop = null; if (s && s.onClose) s.onClose(ctx, s); syncCardH(); if (focus) canvas.focus({ preventScroll: true }); }
  const syncCardH = () => { app.style.setProperty('--card-h', card.hidden || !matchMedia('(max-width:640px)').matches ? '0px' : card.offsetHeight + 'px'); };
  cardObs = new ResizeObserver(syncCardH); cardObs.observe(card);
  matchMedia('(max-width:640px)').addEventListener('change', syncCardH);

  // ---- travel
  const fade = $('#fade');
  function jump(s, openIt = true) {
    if (state.touring && ctx.tour) ctx.tour.set(false);
    const go = () => { if (def.place) def.place(P, s, place); else { const [ax, az] = s.anchor, [fx, fy, fz] = s.look; const d = Math.hypot(fx - ax, fz - az), ay = (def.ground ? def.ground(ax, az) ?? 0 : 0) + P.eye; place(ax, az, Math.atan2(-(fx - ax), -(fz - az)), clamp(Math.atan2(fy - ay, Math.max(d, 1)), -0.6, 0.5)); } if (openIt) open(s); fade.classList.remove('on'); };
    if (reducedQ.matches || !state.ready) return go(); fade.classList.add('on'); setTimeout(go, 230);
  }

  // ---- input
  const keys = new Set(), stick = { x: 0, y: 0, id: null }, drag = { id: null, x: 0, y: 0, moved: 0 };
  const hint = $('#hint'); hint.textContent = def.hint || 'Drag to look. W A S D to walk.';
  const hintGone = () => hint.classList.add('gone');
  const typing = () => { const a = document.activeElement; return a && (a.tagName === 'INPUT' || a.tagName === 'SELECT' || a.tagName === 'TEXTAREA'); };
  const moveKeys = new Set(['KeyW', 'KeyA', 'KeyS', 'KeyD', 'KeyQ', 'KeyE', 'ArrowUp', 'ArrowDown', 'ArrowLeft', 'ArrowRight', 'ShiftLeft', 'ShiftRight']);
  addEventListener('keydown', e => {
    if (e.ctrlKey || e.metaKey || e.altKey || document.querySelector('dialog[open]')) return;
    if (typing() && !(e.code === 'Escape')) return;
    const onButton = document.activeElement && ['BUTTON', 'A', 'SUMMARY'].includes(document.activeElement.tagName);
    if (moveKeys.has(e.code)) { if (state.touring && ctx.tour) ctx.tour.set(false); if (onButton && e.code.startsWith('Arrow') && document.activeElement.closest('.opts')) return; keys.add(e.code); e.preventDefault(); state.moved = true; hintGone(); if (def.onMove) def.onMove(); return; }
    if (e.code === 'Escape') { if (state.stop) close(true); }
    else if ((e.code === 'Enter' || e.code === 'Space') && !onButton) { e.preventDefault(); const n = nearest(); if (n && n.d < (def.near || 12) && n.s !== state.stop) open(n.s); }
    else if (e.code === 'KeyN' && !onButton) { const i = state.stop ? stops.indexOf(state.stop) : -1; jump(stops[(i + 1) % stops.length]); }
  });
  addEventListener('keyup', e => keys.delete(e.code)); addEventListener('blur', () => keys.clear());
  const ray = new THREE.Raycaster(), ndc = new THREE.Vector2();
  canvas.addEventListener('pointerdown', e => { if (drag.id !== null) return; drag.id = e.pointerId; drag.x = e.clientX; drag.y = e.clientY; drag.moved = 0; canvas.setPointerCapture(e.pointerId); canvas.focus({ preventScroll: true }); });
  canvas.addEventListener('pointermove', e => { if (e.pointerId !== drag.id) return; const dx = e.clientX - drag.x, dy = e.clientY - drag.y; drag.x = e.clientX; drag.y = e.clientY; drag.moved += Math.abs(dx) + Math.abs(dy); if (drag.moved < 6 || (def.noLook && def.noLook())) return; const k = e.pointerType === 'touch' ? 0.0062 : 0.0046; P.yaw -= dx * k; P.pitch = clamp(P.pitch - dy * k * 0.8, -1.1, 1.2); hintGone(); });
  const endDrag = e => { if (e.pointerId !== drag.id) return; drag.id = null; if (drag.moved < 8 && e.type === 'pointerup') tap(e.clientX, e.clientY, e.pointerType === 'touch'); };
  canvas.addEventListener('pointerup', endDrag); canvas.addEventListener('pointercancel', endDrag);
  canvas.addEventListener('wheel', e => { e.preventDefault(); if (def.onWheel) return def.onWheel(e); const f = clamp(-e.deltaY * 0.012, -3, 3); input.nudge = (input.nudge || 0) + f; }, { passive: false });
  function pickAt(cx, cy) { const r = canvas.getBoundingClientRect(); ndc.set((cx - r.left) / r.width * 2 - 1, -((cy - r.top) / r.height) * 2 + 1); ray.setFromCamera(ndc, camera); ray.far = def.pickFar || 90; const hits = ray.intersectObjects(picks.filter(m => m.visible && (!m.parent || m.parent.visible !== false)), false); return hits[0] || null; }
  function tap(cx, cy, touch) { let h = pickAt(cx, cy); if (!h && touch) for (const [ox, oy] of [[20, 0], [-20, 0], [0, 20], [0, -20]]) { h = pickAt(cx + ox, cy + oy); if (h) break; } if (h && h.object.userData.onTap) { h.object.userData.onTap(h.object, h); hintGone(); } }
  const stickEl = $('#stick'), knob = stickEl.firstElementChild;
  const touchQ = matchMedia('(pointer:coarse), (hover:none)'); const setTouch = () => document.documentElement.classList.toggle('touch', touchQ.matches || params.get('touch') === '1'); setTouch(); touchQ.addEventListener('change', setTouch);
  const stickMove = e => { const r = stickEl.getBoundingClientRect(), R = r.width / 2; let x = (e.clientX - r.left - R) / (R * 0.72), y = (e.clientY - r.top - R) / (R * 0.72); const m = Math.hypot(x, y); if (m > 1.25) { x *= 1.25 / m; y *= 1.25 / m; } stick.x = x; stick.y = y; knob.style.transform = `translate(${x * R * 0.6}px,${y * R * 0.6}px)`; };
  stickEl.addEventListener('pointerdown', e => { stick.id = e.pointerId; stickEl.setPointerCapture(e.pointerId); stickMove(e); hintGone(); state.moved = true; e.preventDefault(); });
  stickEl.addEventListener('pointermove', e => { if (e.pointerId === stick.id) stickMove(e); });
  const stickEnd = e => { if (e.pointerId !== stick.id) return; stick.id = null; stick.x = stick.y = 0; knob.style.transform = ''; };
  stickEl.addEventListener('pointerup', stickEnd); stickEl.addEventListener('pointercancel', stickEnd);
  $('#help-btn').addEventListener('click', () => $('#help').showModal());
  $('#full-btn').addEventListener('click', () => { const d = document; if (d.fullscreenElement) d.exitFullscreen(); else (document.documentElement.requestFullscreen || (() => { })).call(document.documentElement); });
  $('#theme-btn').addEventListener('click', () => { const on = document.documentElement.classList.toggle('dark'); try { localStorage.setItem('polsky-theme', JSON.stringify(on)); } catch { } });

  // ---- optional guided ride (def.tour = { label, stopLabel, start(ctx), stop(ctx) })
  const tourBtn = $('#tour'); state.touring = false;
  if (def.tour) {
    tourBtn.hidden = false; tourBtn.textContent = def.tour.label;
    const setTour = on => { state.touring = on; tourBtn.textContent = on ? def.tour.stopLabel : def.tour.label; tourBtn.classList.toggle('on', on); if (on) { close(false); def.tour.start(ctx); } else { def.tour.stop(ctx); ctx.caption(null); } };
    ctx.tour = { set: setTour, end: () => { if (state.touring) setTour(false); } };
    tourBtn.addEventListener('click', () => setTour(!state.touring));
  }
  // ---- act button: "Open this stop" when you are close
  const act = $('#act');
  function nearest() { let best = null; for (const s of stops) { const d = dist(s); if (!best || d < best.d) best = { s, d }; } return best; }
  act.addEventListener('click', () => { const n = nearest(); if (n) open(n.s); });

  // ---- frame loop
  function walk(dt) {
    const f = clamp(-stick.y + (keys.has('KeyW') || keys.has('ArrowUp') ? 1 : 0) - (keys.has('KeyS') || keys.has('ArrowDown') ? 1 : 0), -1, 1);
    const sx = clamp(stick.x + (keys.has('KeyD') ? 1 : 0) - (keys.has('KeyA') ? 1 : 0), -1, 1);
    const turn = (keys.has('KeyQ') || keys.has('ArrowLeft') ? 1 : 0) - (keys.has('KeyE') || keys.has('ArrowRight') ? 1 : 0);
    P.yaw += turn * 1.7 * dt;
    input.fwd = f + (input.nudge || 0) * 0.5; input.nudge = 0; input.strafe = sx; input.run = keys.has('ShiftLeft') || keys.has('ShiftRight') || Math.hypot(stick.x, stick.y) > 1.05;
    if (def.control && def.control(P, input, dt, ctx)) return;
    const sp = (input.run ? 9 : 5) * (def.speed || 1);
    const vx = (-Math.sin(P.yaw) * input.fwd + Math.cos(P.yaw) * input.strafe) * sp, vz = (-Math.cos(P.yaw) * input.fwd - Math.sin(P.yaw) * input.strafe) * sp;
    P.vx += (vx - P.vx) * Math.min(1, dt * 10); P.vz += (vz - P.vz) * Math.min(1, dt * 10);
    const nx = P.x + P.vx * dt, nz = P.z + P.vz * dt;
    const ok = (x, z) => { const h = def.ground(x, z); return h != null && Math.abs(h - P.ground) < 1.4; };
    if (ok(nx, P.z)) P.x = nx; else P.vx = 0; if (ok(P.x, nz)) P.z = nz; else P.vz = 0;
    const gh = def.ground(P.x, P.z) ?? P.ground; P.ground += (gh - P.ground) * Math.min(1, dt * 12);
    const speed = Math.hypot(P.vx, P.vz); P.bob += speed * dt * 1.9;
    P.y = P.ground + P.eye + (reducedQ.matches ? 0 : Math.sin(P.bob) * 0.035 * Math.min(1, speed / 4));
  }
  let last = performance.now(), tAcc = 0, slow = 0, frames = 0;
  function frame(now) {
    requestAnimationFrame(frame);
    const dt = Math.min(0.05, (now - last) / 1000); last = now; tAcc += dt; frames++;
    state.fps += (1 / Math.max(dt, 1e-3) - state.fps) * 0.05;
    if (state.ready && frames > 40) { slow += (dt > 0.036 ? 1 : -0.5); slow = clamp(slow, 0, 80); if (slow > 45 && quality.tier < 2) { slow = 0; setTier(quality.tier + 1); } }
    walk(dt);
    if (world.update) world.update(dt, tAcc, P);
    camera.position.set(P.x, P.y, P.z); camera.rotation.set(P.pitch + (P.basePitch || 0), P.yaw + P.baseYaw, 0, 'YXZ');
    if (def.camera) def.camera(camera, P, tAcc);
    renderer.render(scene, camera);
    const w = app.clientWidth, h = app.clientHeight; labels.update(w, h); pinLabels.update(w, h);
    const n = nearest(), show = n && n.d < (def.near || 12) && state.stop !== n.s && !document.querySelector('dialog[open]');
    if (show) { act.hidden = false; const t = `Open: ${n.s.short || n.s.title}`; if (act.textContent !== t) act.textContent = t; } else act.hidden = true;
    if (state.stop && def.leave && dist(state.stop) > def.leave) close(false);
    // keep the loading curtain until a couple of frames have drawn
    if (!state.ready && frames > 3) { state.ready = true; $('#loading').classList.add('done'); const want = (location.hash || '').slice(1) || params.get('stop'); const s = stops.find(s => s.id === want); if (s) jump(s); }
  }
  addEventListener('resize', resize);
  requestAnimationFrame(frame);
  window.__world = { P, state, stops, ctx, def, open, jump, close, setTier, save, input, keys };
}

function fallback(def, stops) {
  console.warn(def.title + ': using the list view.');
  $('#app').hidden = true; $('#app').style.display = 'none'; const f = $('#fallback'); f.hidden = false;
  document.documentElement.style.overflow = document.body.style.overflow = 'auto'; document.body.style.height = 'auto';
  const ol = $('#fb-list'); ol.replaceChildren();
  for (const s of stops) { const li = el('li'); li.append(el('small', '', `Stop ${s.n}`), el('h2', '', s.title)); const p = el('p'); p.innerHTML = s.text; li.append(p); if (s.think) { const q = el('p'); q.innerHTML = s.think; li.append(q); } const a = el('a', '', def.lessonCta || 'Back to the lesson'); a.href = def.lessonHref; li.append(a); ol.append(li); }
}

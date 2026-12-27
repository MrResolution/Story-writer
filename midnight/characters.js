import * as THREE from 'three';
import { RoundedBoxGeometry } from 'three/addons/geometries/RoundedBoxGeometry.js';

export const mat = (c, o = {}) => new THREE.MeshStandardMaterial({ color: c, roughness: 0.42, metalness: 0, ...o });
export function box(w, h, d, m, x = 0, y = 0, z = 0, r = 0.05) {
  const g = new RoundedBoxGeometry(w, h, d, 4, Math.min(r, w / 2.01, h / 2.01, d / 2.01));
  const o = new THREE.Mesh(g, m.isMaterial ? m : mat(m));
  o.position.set(x, y, z); o.castShadow = o.receiveShadow = true; return o;
}
export function canvasTex(w, h, draw) {
  const c = document.createElement('canvas'); c.width = w; c.height = h;
  draw(c.getContext('2d'), w, h);
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; return t;
}

// ---- faces ----
function drawFace(g, e, f) {
  let talk = null; if (e.includes('~')) { const q = e.split('~'); e = q[0]; talk = +q[1]; }
  g.clearRect(0, 0, 512, 512); g.lineCap = g.lineJoin = 'round';
  const ink = '#1d1a22', brow = f.brow || '#2b1c14';
  const eye = (x, y, w, h) => {
    if (f._b) { g.strokeStyle = ink; g.lineWidth = 13; g.beginPath(); g.moveTo(x - w * .8, y + 6); g.quadraticCurveTo(x, y + 26, x + w * .8, y + 6); g.stroke(); return; }
    g.fillStyle = ink; g.beginPath(); g.ellipse(x, y, w * .72, h * .92, 0, 0, 7); g.fill();
    g.fillStyle = '#fff'; g.beginPath(); g.ellipse(x - w * .2, y - h * .38, w * .24, h * .26, 0, 0, 7); g.fill();
  };
  const line = (c, w, ...p) => { g.strokeStyle = c; g.lineWidth = w; g.beginPath(); g.moveTo(p[0], p[1]);
    p.length === 6 ? g.quadraticCurveTo(p[2], p[3], p[4], p[5]) : g.lineTo(p[2], p[3]); g.stroke(); };
  const L = 160, R = 352, Y = 215;
  const mouthOpen = (x, y, w, h, tongue = true) => { g.fillStyle = '#5a1420'; g.beginPath(); g.ellipse(x, y, w, h, 0, 0, 7); g.fill();
    if (tongue) { g.save(); g.clip(); g.fillStyle = '#e8707a'; g.beginPath(); g.ellipse(x, y + h * .75, w * .7, h * .55, 0, 0, 7); g.fill(); g.restore(); } };
  const grin = (y, w, h) => { g.fillStyle = '#5a1420'; g.beginPath(); g.moveTo(256 - w, y); g.quadraticCurveTo(256, y + h * 2, 256 + w, y); g.closePath(); g.fill();
    g.save(); g.clip(); g.fillStyle = '#fff'; g.fillRect(256 - w, y, w * 2, h * .34); g.fillStyle = '#e8707a'; g.beginPath(); g.ellipse(256, y + h * 1.05, w * .5, h * .4, 0, 0, 7); g.fill(); g.restore(); };
  if (false) { g.fillStyle = 'rgba(240,90,90,.28)'; for (const x of [98, 414]) { g.beginPath(); g.ellipse(x, 300, 40, 24, 0, 0, 7); g.fill(); } }
  if (f.freckles) { g.fillStyle = 'rgba(140,70,30,.5)'; for (const [x, y] of [[105, 290], [130, 308], [92, 316], [407, 290], [382, 308], [420, 316]]) { g.beginPath(); g.arc(x, y, 6, 0, 7); g.fill(); } }
  if (e === 'happy') { eye(L, Y, 40, 52); eye(R, Y, 40, 52); line(brow, 17, 112, 130, 160, 102, 205, 126); line(brow, 17, 307, 126, 352, 102, 400, 130); grin(325, 78, 48); }
  else if (e === 'neutral') { eye(L, Y, 38, 50); eye(R, Y, 38, 50); line(brow, 17, 115, 140, 160, 122, 205, 138); line(brow, 17, 307, 138, 352, 122, 397, 140); line(ink, 14, 195, 348, 256, 385, 317, 348); }
  else if (e === 'angry') { eye(L, Y + 8, 40, 40, 6, 2); eye(R, Y + 8, 40, 40, -6, 2); line(brow, 24, 102, 140, 216, 190); line(brow, 24, 296, 190, 410, 140);
    g.fillStyle = '#5a1420'; g.beginPath(); g.roundRect(178, 310, 156, 104, 40); g.fill(); g.save(); g.clip(); g.fillStyle = '#fff'; g.fillRect(170, 310, 172, 24); g.fillStyle = '#e8707a'; g.beginPath(); g.ellipse(256, 418, 55, 36, 0, 0, 7); g.fill(); g.restore(); }
  else if (e === 'sad') { eye(L, Y, 38, 46, 0, 8); eye(R, Y, 38, 46, 0, 8); line(brow, 17, 108, 160, 205, 118); line(brow, 17, 307, 118, 404, 160); line(ink, 14, 200, 378, 256, 338, 312, 378); }
  else if (e === 'scared') { eye(L, Y, 48, 60); eye(R, Y, 48, 60); line(brow, 17, 108, 128, 200, 98); line(brow, 17, 312, 98, 404, 128); mouthOpen(256, 366, 34, 42, false); }
  else if (e === 'whisper') { eye(L, Y, 38, 48, 12, 0); eye(R, Y, 38, 48, 12, 0); line(brow, 17, 112, 130, 160, 104, 205, 126); line(brow, 17, 307, 126, 352, 104, 400, 130); mouthOpen(256, 356, 24, 20, false); }
  else if (e === 'cry') { for (const [a, b] of [[118, 202], [310, 394]]) line(ink, 15, a, 222, (a + b) / 2, 252, b, 222); line(brow, 17, 112, 140, 160, 112, 205, 132); line(brow, 17, 307, 132, 352, 112, 400, 140); grin(320, 80, 50); }
  else if (e === 'closed') { for (const [a, b, q] of [[112, 206, -1], [306, 400, 1]]) { line(ink, 14, a, 222, (a + b) / 2, 254, b, 222); const x = q < 0 ? a : b; line(ink, 9, x, 224, x + q * 15, 234); line(ink, 9, x - q * 20, 236, x - q * 10, 252); } line(brow, 17, 112, 150, 160, 134, 205, 148); line(brow, 17, 307, 148, 352, 134, 400, 150); line(ink, 13, 216, 354, 256, 362, 296, 354); }
  else if (e === 'smirk') { eye(L, Y + 6, 40, 40); eye(R, Y + 6, 40, 40); line(brow, 20, 108, 150, 208, 168); line(brow, 20, 304, 160, 404, 118); line(ink, 14, 200, 352, 270, 392, 336, 322); }
  else if (e === 'blank') { eye(L, Y, 38, 50); eye(R, Y, 38, 50); line(brow, 17, 112, 126, 160, 108, 205, 122); line(brow, 17, 307, 132, 352, 122, 400, 138); line(ink, 14, 226, 358, 256, 360, 288, 354); }
  else if (e === 'cold') { eye(L, Y + 6, 38, 38); eye(R, Y + 6, 38, 38); line(brow, 22, 106, 152, 212, 176); line(brow, 22, 300, 176, 406, 152); line(ink, 14, 206, 352, 256, 348, 306, 352); }
  else if (e === 'creepy') { for (const x of [L, R]) { g.fillStyle = '#fff'; g.beginPath(); g.ellipse(x, Y, 40, 46, 0, 0, 7); g.fill(); g.fillStyle = ink; g.beginPath(); g.arc(x, Y, 9, 0, 7); g.fill(); }
    line(brow, 19, 112, 146, 160, 124, 205, 144); line(brow, 19, 307, 144, 352, 124, 400, 146); line(ink, 13, 138, 338, 256, 440, 374, 338); }
  if (talk !== null) { g.clearRect(140, 292, 232, 180); if (talk < .12) line(ink, 14, 206, 356, 256, 360, 306, 356); else { mouthOpen(256, 360, 34 + 22 * talk, 10 + 40 * talk, talk > .5); if (talk > .3) { g.fillStyle = '#fff'; g.beginPath(); g.roundRect(256 - 24 - 12 * talk, 360 - 9 - 36 * talk, 48 + 24 * talk, 9 + 7 * talk, 5); g.fill(); } } }
  if (f.moustache) { g.fillStyle = f.moustache; for (const s of [-1, 1]) { g.beginPath(); g.moveTo(256, 292); g.quadraticCurveTo(256 + s * 62, 276, 256 + s * 104, 334); g.quadraticCurveTo(256 + s * 52, 330, 256, 326); g.fill(); } }
}

// ---- body ----
export function headMesh(m) {
  const pts = [new THREE.Vector2(0, 0)], r = .34, h = .62, b = .1;
  for (let i = 0; i <= 8; i++) { const a = -Math.PI / 2 + i * Math.PI / 16; pts.push(new THREE.Vector2(r - b + Math.cos(a) * b, b + Math.sin(a) * b)); }
  for (let i = 0; i <= 8; i++) { const a = i * Math.PI / 16; pts.push(new THREE.Vector2(r - b + Math.cos(a) * b, h - b + Math.sin(a) * b)); }
  pts.push(new THREE.Vector2(0, h)); const o = new THREE.Mesh(new THREE.LatheGeometry(pts, 48), m); o.castShadow = o.receiveShadow = true; return o;
}
export function makeChar(d) {
  const root = new THREE.Group(), P = {};
  const skin = mat(d.skin), shirt = mat(d.shirt), sleeve = mat(d.sleeve || d.shirt), pants = mat(d.pants), shoe = mat(d.shoes || '#f2f2f2');
  const hs = d.headScale || 1;
  for (const s of [-1, 1]) {
    const leg = new THREE.Group(); leg.position.set(s * .25, 1, 0);
    leg.add(box(.495, .82, .5, pants, 0, -.41, 0, .015), box(.495, .18, .5, shoe, 0, -.91, 0, .015)); root.add(leg); P[s < 0 ? 'legL' : 'legR'] = leg;
    const arm = new THREE.Group(); arm.position.set(s * .752, 1.8, 0);
    const L = d.long !== false ? .76 : .42;
    arm.add(box(.495, L, .5, sleeve, 0, .2 - L / 2, 0, .015), box(.495, 1 - L, .5, skin, 0, .2 - L - (1 - L) / 2, 0, .015));
    root.add(arm); P[s < 0 ? 'armL' : 'armR'] = arm;
  }
  root.add(box(1, 1, .5, shirt, 0, 1.5, 0, .015));
  if (d.robe) root.add(box(1.04, .6, .54, shirt, 0, .72, 0, .015));
  if (d.print) { const t = canvasTex(512, 512, d.print); const p = new THREE.Mesh(new THREE.PlaneGeometry(.98, .98), new THREE.MeshStandardMaterial({ map: t, transparent: true, roughness: .7 })); p.position.set(0, 1.5, .253); p.receiveShadow = true; root.add(p); }
  const head = new THREE.Group(); head.position.set(0, 2.0, 0); head.scale.setScalar(hs); root.add(head); P.head = head;
  head.add(headMesh(skin));
  const c = document.createElement('canvas'); c.width = c.height = 512; const g = c.getContext('2d');
  const tex = new THREE.CanvasTexture(c); tex.colorSpace = THREE.SRGBColorSpace; tex.anisotropy = 8;
  const face = new THREE.Mesh(new THREE.CylinderGeometry(.343, .343, .6, 40, 1, true, -.95, 1.9), new THREE.MeshStandardMaterial({ map: tex, transparent: true, roughness: .5 })); face.position.set(0, .3, 0); head.add(face);
  let last; root.setFace = (e, bl = false) => { if (last === e + bl) return; last = e + bl; drawFace(g, e, { ...d.face, _b: bl }); tex.needsUpdate = true; }; root.setFace(d.expr || 'neutral');
  const hg = new THREE.Group(); if (!d.rawHair) hg.scale.set(.82, .76, .92); head.add(hg); d.hair?.(hg, mat(d.hairColor || '#333', { roughness: .7 }));
  d.extra?.(root, P);
  root.P = P; root.scale.setScalar(d.scale || 1); return root;
}
export function pose(c, p) { for (const k in p) c.P[k].rotation.set(...p[k]); return c; }

// ---- strand hair for Max: 'fringe' | 'curly' | 'spiky' | 'part' ----
export const MAX_HAIR = 'fringe';
const HC = new THREE.Vector3(0, .36, -.01);
export function tuft(a, b, c, w, th) { // tapered, slightly flattened lock along a quadratic curve
  const cv = new THREE.QuadraticBezierCurve3(a, b, c), n = 12, k = 10, pos = [], idx = [];
  for (let i = 0; i <= n; i++) { const t = i / n, p = cv.getPoint(t), T = cv.getTangent(t), N = p.clone().sub(HC); N.addScaledVector(T, -N.dot(T)).normalize(); const B = T.clone().cross(N), q = Math.pow(Math.sin(Math.PI * (.16 + .84 * t)), .75) * (1 - .25 * t); for (let j = 0; j < k; j++) { const f = j / k * Math.PI * 2, v = p.clone().addScaledVector(B, Math.cos(f) * w * q).addScaledVector(N, Math.sin(f) * th * q); pos.push(v.x, v.y, v.z); } }
  for (let i = 0; i < n; i++) for (let j = 0; j < k; j++) { const x = i * k + j, y = i * k + (j + 1) % k; idx.push(x, y, x + k, y, y + k, x + k); }
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3)); g.setIndex(idx); g.computeVertexNormals(); return g; }
export function maxHair(h, style, cols) {
  let sd = 19; const R = () => (sd = sd * 16807 % 2147483647) / 2147483647, V = (x, y, z) => new THREE.Vector3(x, y, z), ms = (cols || (style == 'curly' ? ['#3b2417', '#472c1c', '#523322'] : style == 'spiky' ? ['#2a1b14', '#35221a', '#402a1f'] : ['#4a2c1a', '#573520', '#654027'])).map(c => mat(c, { roughness: .5, side: THREE.DoubleSide }));
  const add = (g, i = R() * 3 | 0) => { const o = new THREE.Mesh(g, ms[i]); o.castShadow = o.receiveShadow = true; h.add(o); return o; }, P = (az, r, y) => V(Math.sin(az) * r, y, Math.cos(az) * r - .01);
  const cp = [], cr = .362, ch = .655, cb = .13, y0 = style == 'curly' ? .5 : .485; cp.push(new THREE.Vector2(.335, y0), new THREE.Vector2(cr, y0 + .012)); for (let i = 0; i <= 10; i++) { const a = i * Math.PI / 20; cp.push(new THREE.Vector2(cr - cb + Math.cos(a) * cb, ch - cb + Math.sin(a) * cb)); } cp.push(new THREE.Vector2(.12, ch + .02), new THREE.Vector2(0, ch + .028)); const top = add(new THREE.LatheGeometry(cp, 44), 0); top.position.z = -.008;
  const low = style == 'part' ? .24 : .1; const bk = add(new THREE.CylinderGeometry(.362, .352, .48 - low, 36, 1, true, 1.75, 2.78), 0); bk.position.set(0, (.48 + low) / 2, -.01);
  const front = az => Math.max(0, Math.cos(az)); // 1 at the face, 0 at sides and back
  if (style == 'fringe') { for (let L = 0; L < 3; L++) for (let i = 0; i < 22; i++) { const az = (i + L * .33 + R() * .4) / 22 * 6.2832 - Math.PI, f = front(az), sw = .5 * f + (R() - .5) * .18, y1 = f > .55 ? .44 + L * .05 + R() * .05 + Math.sin(az) * .03 : f > .1 ? .3 + L * .07 + R() * .05 : .07 + L * .12 + R() * .06; add(tuft(P(az - .5 * f, .1 + L * .02, .74 + L * .012), P(az - .1, .47 - L * .02, .76 - L * .015), P(az + sw, .385 + R() * .035, y1), .085, .04)); } }
  if (style == 'curly') { for (let i = 0; i < 150; i++) { const y = .1 + .66 * (i + .5) / 150, az = i * 2.39996, f = Math.cos(az); if (f > .42 && y < .52) continue; if (f > -.1 && f <= .42 && y < .34) continue; const r = y > .5 ? Math.sqrt(Math.max(0, 1 - Math.pow((y - .5) / .3, 2))) * .37 : .37, s = .075 + R() * .035, g = new THREE.TorusGeometry(s * .72, s * .42, 8, 14), o = add(g); o.position.copy(P(az, r + .015, y)); o.rotation.set(R() * 6, R() * 6, R() * 6); const b = add(new THREE.SphereGeometry(s * .85, 12, 9)); b.position.copy(P(az + .12, r, y)); } }
  if (style == 'spiky') { for (let L = 0; L < 4; L++) for (let i = 0; i < 15 - L * 3; i++) { const n = 15 - L * 3, az = (i + L * .5 + R() * .3) / n * 6.2832 - Math.PI, f = front(az), r0 = .3 - L * .08, y0 = .6 + L * .045; add(tuft(P(az, r0, y0 - .06), P(az + .1, r0 + .15, y0 + .1), P(az + .32, r0 + .21 - f * .03, y0 + .15 + L * .055 + R() * .06), .08, .055)); } for (let i = 0; i < 7; i++) { const az = -.75 + i * .25; add(tuft(P(az, .3, .68), P(az + .05, .44, .7), P(az + .16, .4, .47 + (i % 2) * .05), .065, .035)); } for (let i = 0; i < 14; i++) { const az = 1.15 + i * .3; add(tuft(P(az, .33, .56), P(az, .42, .45), P(az, .385, .14 + (i % 2) * .08), .08, .035)); } }
  if (style == 'part') { const px = .15; for (let L = 0; L < 3; L++) { for (let i = 0; i < 12; i++) { const z = -.3 + i * .056, e = .74 - Math.abs(z) * .25 + L * .016; add(tuft(V(px, e - .03, z), V(-.16, .92 - L * .03 - Math.abs(z) * .3, z + .1), V(-.4 - R() * .02, .5 - L * -.05 - (i < 6 ? .12 : 0), z + (i > 8 ? .02 : .04)), .06, .04)); if (L < 2) add(tuft(V(px, e - .03, z), V(.33, .8 - Math.abs(z) * .3, z), V(.385, .42 + L * .08, z), .055, .035)); } } for (let i = 0; i < 6; i++) add(tuft(V(px - i * .035, .72, .2), V(-.02 - i * .06, .84 - i * .02, .46), V(-.2 - i * .035, .56 - i * .012, .36 - i * .03), .06, .035)); for (let i = 0; i < 12; i++) { const az = 1.9 + i * .22; add(tuft(P(az, .3, .62), P(az, .43, .5), P(az, .375, .22 + R() * .05), .075, .03)); } }
}
const cap = (h, m, y = .79, hh = .2) => h.add(box(.92, hh, .84, m, 0, y, -.01, .09), box(.92, .55, .24, m, 0, .56, -.33, .09));
export const CAST = {
  Max: { skin: '#f0b98d', shirt: '#e23b3b', pants: '#2c3e63', hairColor: '#5b3420', scale: .86, headScale: 1.08, face: { brow: '#432514', iris: '#3b7a4a', freckles: true },
    print: (g) => { g.strokeStyle = '#ffd23f'; g.lineWidth = 58; g.lineJoin = 'round'; g.beginPath(); g.moveTo(310, 70); g.lineTo(200, 260); g.lineTo(312, 260); g.lineTo(204, 445); g.lineWidth = 46; g.stroke(); },
    rawHair: true, hair: (h, m) => maxHair(h, (globalThis.location && new URLSearchParams(location.search).get('hair')) || MAX_HAIR),
    extra: r => { r.add(box(.8, .3, .12, mat('#b92c2c'), 0, 1.86, -.3, .04)); } },
  Leo: { skin: '#f0b98d', shirt: '#ffd23f', sleeve: '#ffd23f', long: false, pants: '#3aa0a8', hairColor: '#8a5530', scale: .62, headScale: 1.15, expr: 'happy', face: { brow: '#6b3f22', iris: '#3b7a4a', blush: true },
    print: g => { g.fillStyle = '#2f9e58'; g.beginPath(); g.ellipse(240, 300, 110, 70, 0, 0, 7); g.fill(); g.fillRect(290, 130, 60, 160); g.beginPath(); g.ellipse(345, 140, 70, 42, 0, 0, 7); g.fill(); g.fillRect(170, 330, 40, 90); g.fillRect(270, 330, 40, 90); g.beginPath(); g.moveTo(140, 270); g.lineTo(50, 210); g.lineTo(150, 340); g.fill(); g.fillStyle = '#fff'; g.beginPath(); g.arc(360, 130, 13, 0, 7); g.fill(); },
    hair: (h, m) => { cap(h, m); h.add(box(.9, .24, .12, m, 0, .73, .38, .05)); for (const s of [-1, 1]) h.add(box(.12, .42, .6, m, s * .43, .6, -.06, .05)); const t = box(.09, .26, .09, m, .05, .98, 0, .03); t.rotation.z = -.35; h.add(t); } },
  Mom: { skin: '#e9ad80', shirt: '#1fa294', pants: '#4b3b6b', hairColor: '#8c3b1c', scale: 1.06, expr: 'happy', face: { brow: '#6a2c14', iris: '#3b7a4a', blush: true }, shoes: '#7a4a35',
    print: g => { g.fillStyle = '#fff3d6'; for (let y = 90; y < 512; y += 130) for (let x = (y / 130 | 0) % 2 ? 60 : 125; x < 512; x += 130) { g.beginPath(); g.arc(x, y, 17, 0, 7); g.fill(); } },
    hair: (h, m) => { cap(h, m); for (const s of [-1, 1]) h.add(box(.16, 1.0, .5, m, s * .46, .34, -.1, .07)); h.add(box(.92, 1.15, .22, m, 0, .28, -.38, .09)); const b = box(.6, .2, .12, m, -.15, .76, .38, .05); b.rotation.z = .2; h.add(b); const c = box(.34, .16, .12, m, .27, .78, .38, .05); c.rotation.z = -.35; h.add(c); } },
  Dad: { skin: '#eab488', shirt: '#3166c4', pants: '#5a4636', hairColor: '#2c1d15', scale: 1.14, expr: 'happy', shoes: '#33261d', face: { brow: '#2c1d15', iris: '#4a2f1c' },
    print: g => { g.globalAlpha = .55; g.fillStyle = '#163878'; for (const x of [60, 215, 370]) { g.fillRect(x, 0, 66, 512); g.fillRect(0, x, 512, 66); } g.globalAlpha = 1; g.fillStyle = '#fff'; g.fillRect(250, 0, 8, 512); for (const y of [90, 220, 350, 470]) { g.beginPath(); g.arc(254, y, 13, 0, 7); g.fill(); } },
    hair: (h, m) => { cap(h, m); const b = box(.86, .24, .22, m, .03, .86, .32, .08); b.rotation.z = -.08; h.add(b); for (const s of [-1, 1]) h.add(box(.07, .5, .3, m, s * .425, .38, .1, .03)); h.add(box(.86, .16, .72, m, 0, .05, .035, .07)); } },
  Grandpa: { skin: '#dfae8a', shirt: '#6e4b2f', pants: '#4d4f55', hairColor: '#e4e4e0', scale: 1.05, shoes: '#2b211b', expr: 'neutral', face: { brow: '#e4e4e0', iris: '#5a7f96', moustache: '#efefea' },
    print: g => { g.fillStyle = '#efe6d2'; g.beginPath(); g.moveTo(150, 0); g.lineTo(362, 0); g.lineTo(256, 330); g.fill(); g.fillStyle = '#7d1f2b'; g.beginPath(); g.moveTo(230, 20); g.lineTo(282, 20); g.lineTo(272, 230); g.lineTo(256, 262); g.lineTo(240, 230); g.fill(); g.fillStyle = '#d9b45b'; for (const y of [370, 460]) { g.beginPath(); g.arc(256, y, 15, 0, 7); g.fill(); } },
    hair: (h, m) => { for (const s of [-1, 1]) h.add(box(.12, .34, .5, m, s * .43, .5, -.08, .05)); h.add(box(.86, .4, .16, m, 0, .48, -.36, .06));
      const c = mat('#4f5a4c', { roughness: .95 }); h.add(box(.98, .2, .94, c, 0, .86, 0, .1), box(.8, .07, .34, c, 0, .79, .5, .03));
      const gm = mat('#c9a24a', { metalness: .7, roughness: .3 }); for (const s of [-1, 1]) { const t = new THREE.Mesh(new THREE.TorusGeometry(.115, .014, 10, 32), gm); t.position.set(s * .139, .46, .42); h.add(t); } h.add(box(.07, .018, .018, gm, 0, .48, .42, .005)); },
    extra: (r, P) => { const m = mat('#3b2415'); P.armR.add(box(.09, 1.5, .09, m, .02, -1.04, .32, .02), box(.1, .1, .36, m, .02, -.3, .3, .02)); } },
  'Mrs. Pepper': { skin: '#8d5a3a', shirt: '#f07fae', robe: true, pants: '#f07fae', hairColor: '#3a2a55', scale: 1, expr: 'whisper', shoes: '#fff', face: { brow: '#22160f', blush: true },
    hair: (h, m) => { cap(h, m); const p = mat('#7ce0d3'); for (let i = -1; i <= 1; i++) for (let j = 0; j < 3; j++) { const o = new THREE.Mesh(new THREE.CylinderGeometry(.12, .12, .25, 18), p); o.rotation.z = Math.PI / 2; o.position.set(i * .29, .93 - (j ? 0 : .05), .3 - j * .3); o.castShadow = true; h.add(o); } } },
  Theo: { skin: '#c98d5e', shirt: '#7a4fd0', pants: '#2b2b3a', hairColor: '#14141c', scale: .92, headScale: 1, expr: 'whisper', face: { brow: '#14141c' },
    print: g => { g.fillStyle = '#fff'; g.font = '900 250px Montserrat'; g.textAlign = 'center'; g.fillText('A+', 256, 345); },
    hair: (h, m) => { cap(h, m, .82, .3); h.add(box(.9, .2, .14, m, 0, .78, .37, .06)); const k = mat('#111'); for (const s of [-1, 1]) { const t = new THREE.Mesh(new THREE.TorusGeometry(.125, .02, 4, 4), k); t.rotation.z = Math.PI / 4; t.scale.set(1.15, 1.15, 1); t.position.set(s * .139, .46, .41); h.add(t); } h.add(box(.06, .025, .02, k, 0, .48, .41, .005)); } },
  'Mr. Bun': { skin: '#f3c6a5', shirt: '#ffffff', pants: '#3b4a6b', hairColor: '#ffffff', scale: 1.08, expr: 'whisper', face: { brow: '#b5651d', moustache: '#b5651d', blush: true },
    print: g => { g.fillStyle = '#ff8c42'; g.fillRect(90, 150, 332, 362); g.fillRect(110, 0, 34, 160); g.fillRect(368, 0, 34, 160); g.fillStyle = '#fff'; g.fillRect(170, 320, 172, 110); },
    hair: (h, m) => { h.add(box(.9, .3, .82, m, 0, .9, 0, .07), box(1.06, .34, .98, m, 0, 1.16, 0, .16)); } },
};
// ---- "Level One" ----
CAST.Kai = { skin: '#e6b48e', shirt: '#6d727b', pants: '#3a3e47', shoes: '#8f8a7c', scale: .88, headScale: 1.08, rawHair: true, face: { brow: '#15151c' }, hair: h => maxHair(h, 'spiky', ['#101118', '#171923', '#1f2230']),
  print: g => { g.fillStyle = 'rgba(0,0,0,.18)'; g.fillRect(120, 330, 272, 120); g.strokeStyle = '#d8d8d8'; g.lineWidth = 9; for (const x of [215, 297]) { g.beginPath(); g.moveTo(x, 0); g.lineTo(x, 150); g.stroke(); } const P = (x, y, w, h, c, r) => { g.save(); g.translate(x, y); g.rotate(r); g.fillStyle = c; g.fillRect(0, 0, w, h); g.strokeStyle = '#e8e2d0'; g.lineWidth = 5; g.setLineDash([13, 9]); g.strokeRect(7, 7, w - 14, h - 14); g.restore(); }; P(60, 190, 120, 110, '#8a5a3c', -.08); P(350, 60, 100, 95, '#4a6a86', .1); g.setLineDash([]); g.strokeStyle = 'rgba(20,20,24,.7)'; g.lineWidth = 7; g.beginPath(); g.moveTo(330, 470); g.lineTo(380, 430); g.lineTo(420, 480); g.stroke(); },
  extra: (r, P) => { r.add(box(.84, .34, .16, mat('#5c616a'), 0, 1.88, -.3, .06)); const tp = mat('#cfcabb', { roughness: .35 }); for (const L of [P.legL, P.legR]) { const a = box(.515, .055, .52, tp, 0, -.86, 0, .005), b = box(.515, .05, .52, tp, 0, -.955, 0, .005), c = box(.12, .19, .53, tp, .08, -.905, 0, .005); a.rotation.z = .07; b.rotation.z = -.05; c.rotation.z = .25; L.add(a, b, c); } } };
CAST.Blaze = { skin: '#f3c9a6', shirt: '#b81f26', pants: '#3a0f14', shoes: '#d9a93f', scale: 1.02, headScale: 1.02, rawHair: true, expr: 'smirk', face: { brow: '#a87a24' }, hair: h => maxHair(h, 'part', ['#d9a93f', '#e6bd58', '#f0cf7a']),
  print: g => { const l = g.createLinearGradient(0, 0, 512, 512); l.addColorStop(0, '#e5484f'); l.addColorStop(1, '#8c1218'); g.fillStyle = l; g.beginPath(); g.moveTo(40, 20); g.lineTo(472, 20); g.lineTo(440, 330); g.lineTo(256, 440); g.lineTo(72, 330); g.fill(); g.strokeStyle = '#ffd76a'; g.lineWidth = 16; g.stroke(); g.fillStyle = '#ffd76a'; g.beginPath(); g.moveTo(256, 90); g.quadraticCurveTo(370, 220, 300, 320); g.quadraticCurveTo(290, 260, 256, 240); g.quadraticCurveTo(225, 280, 214, 325); g.quadraticCurveTo(140, 230, 256, 90); g.fill(); },
  extra: (r, P) => { const gd = mat('#d9a93f', { metalness: .8, roughness: .25 }), rd = mat('#a3171e', { metalness: .5, roughness: .3 }); for (const L of [P.armL, P.armR]) { L.add(box(.64, .3, .62, rd, 0, .16, 0, .1), box(.67, .07, .65, gd, 0, .03, 0, .02), box(.53, .2, .54, gd, 0, -.48, 0, .03)); } r.add(box(1.04, .12, .54, gd, 0, 1.03, 0, .02)); const cp = box(1.05, 1.62, .05, mat('#6e0f14', { roughness: .8 }), 0, 1.12, -.36, .02); cp.rotation.x = .1; r.add(cp); } };
// ---- "The Missing Word" ----
const BR = ['#5a3620', '#6a4228', '#7a4f32'], LB = ['#8a5c38', '#9a6a43', '#ab7950'];
CAST.Ollie = { skin: '#efb98f', shirt: '#e8b33a', pants: '#3f5470', shoes: '#f0ece2', scale: .88, headScale: 1.08, rawHair: true, face: { brow: '#4a2c1a', freckles: true }, hair: h => maxHair(h, 'curly', BR), print: g => { g.fillStyle = '#fff3d6'; g.fillRect(0, 190, 512, 46); g.fillStyle = '#c9702e'; g.fillRect(0, 250, 512, 26); }, extra: r => r.add(box(.72, .1, .42, mat('#c9702e', { roughness: .9 }), 0, 1.99, 0, .04)) };
CAST.Sky = { skin: '#efb98f', shirt: '#4a9fc4', pants: '#e6dcc6', shoes: '#c9503f', long: false, scale: .66, headScale: 1.2, rawHair: true, face: { brow: '#7a4f32', freckles: true }, hair: h => maxHair(h, 'curly', LB), print: g => { g.fillStyle = '#fff'; g.beginPath(); g.moveTo(262, 90); g.lineTo(262, 290); g.lineTo(130, 290); g.fill(); g.beginPath(); g.moveTo(285, 130); g.lineTo(285, 290); g.lineTo(385, 290); g.fill(); g.fillStyle = '#c9503f'; g.beginPath(); g.moveTo(110, 315); g.lineTo(402, 315); g.lineTo(350, 390); g.lineTo(160, 390); g.fill(); } };
CAST.MomO = { skin: '#eab088', shirt: '#d9705f', pants: '#5b4a6b', shoes: '#7a4a35', scale: 1.04, rawHair: true, face: { brow: '#2c1a12' }, hair: h => { maxHair(h, 'part', ['#2f1d15', '#3a251b', '#452d21']); const m = mat('#3a251b', { roughness: .5 }); h.add(box(.34, .32, .3, m, 0, .62, -.38, .14), box(.66, .5, .14, m, 0, .34, -.3, .06)); }, print: g => { g.fillStyle = '#fff3e6'; g.beginPath(); g.moveTo(170, 0); g.lineTo(342, 0); g.lineTo(256, 210); g.fill(); for (const y of [270, 360, 450]) { g.beginPath(); g.arc(256, y, 12, 0, 7); g.fill(); } } };
CAST.DadO = { skin: '#e3a87e', shirt: '#5f8060', pants: '#4a4036', shoes: '#33261d', scale: 1.12, rawHair: true, face: { brow: '#4a2c1a', moustache: '#5a3620' }, hair: h => maxHair(h, 'fringe', BR), print: g => { g.strokeStyle = '#e6dcc0'; g.lineWidth = 12; for (let i = 0; i < 6; i++) { g.beginPath(); for (let x = 0; x <= 512; x += 43) g.lineTo(x, 60 + i * 80 + (x / 43 % 2 ? 22 : 0)); g.stroke(); } } };
CAST.Nia = { skin: '#9a6240', shirt: '#d96fa0', pants: '#7a4a8a', shoes: '#fff', scale: .84, headScale: 1.08, rawHair: true, expr: 'happy', face: { brow: '#20130c' }, hair: h => { maxHair(h, 'curly', ['#20140f', '#2a1b14', '#332119']); h.add(box(.16, .12, .12, mat('#ffd24a'), .3, .62, .22, .04)); } };
// ---- "brb" ----
const PK = ['#f06aa8', '#f788bb', '#e85598'];
CAST.Milo = { skin: '#f7cf46', shirt: '#ff8a3c', pants: '#3f78c9', shoes: '#f4f4f0', scale: .9, headScale: 1.06, rawHair: true, expr: 'happy', face: { brow: '#8a6414' },
  hair: h => { const r = mat('#e2483d', { roughness: .8 }), b = mat('#3f78c9', { roughness: .8 }), w = mat('#fff3dc', { roughness: .8 }); for (let i = 0; i < 6; i++) { const g = new THREE.SphereGeometry(.375, 12, 16, i * Math.PI / 3, Math.PI / 3, 0, Math.PI / 2), o = new THREE.Mesh(g, [r, w, b][i % 3]); o.position.set(0, .47, 0); o.scale.y = .82; o.castShadow = true; h.add(o); } h.add(box(.78, .06, .78, r, 0, .48, 0, .03)); const st = box(.035, .16, .035, mat('#d9d9d9', { metalness: .6 }), 0, .85, 0, .01), pr = new THREE.Group(); pr.name = 'prop'; pr.position.set(0, .93, 0); pr.add(box(.46, .025, .1, mat('#ffd23f'), .2, 0, 0, .01), box(.46, .025, .1, mat('#58c26a'), -.2, 0, 0, .01), box(.07, .06, .07, r, 0, 0, 0, .02)); h.add(st, pr); },
  print: g => { g.fillStyle = '#fff3dc'; g.beginPath(); for (let i = 0; i < 10; i++) { const a = -Math.PI / 2 + i * Math.PI / 5, r = i % 2 ? 62 : 150; g.lineTo(256 + Math.cos(a) * r, 262 + Math.sin(a) * r); } g.fill(); } };
CAST.Juno = { skin: '#e9b48c', shirt: '#7c5bd6', pants: '#2f3350', shoes: '#ffffff', scale: .9, headScale: 1.06, rawHair: true, expr: 'happy', face: { brow: '#b0366f' },
  hair: h => { maxHair(h, 'fringe', PK); const m = mat(PK[0], { roughness: .5 }); for (let i = 0; i < 7; i++) { const a = Math.PI * (.62 + i * .127), b = box(.17, .7 + (i % 2) * .09, .12, mat(PK[i % 3], { roughness: .5 }), Math.sin(a) * .36, .08, Math.cos(a) * .33, .05); b.rotation.y = a; h.add(b); } const k = mat('#22263c', { roughness: .4 }), c = mat('#4de0d0', { roughness: .3 }), bd = new THREE.Mesh(new THREE.TorusGeometry(.42, .035, 10, 30, Math.PI), k); bd.position.set(0, .38, 0); bd.castShadow = true; h.add(bd); for (const s of [-1, 1]) h.add(box(.12, .28, .28, k, s * .42, .34, 0, .05), box(.05, .18, .18, c, s * .49, .34, 0, .03)); },
  print: g => { g.fillStyle = '#ffe27a'; g.font = '900 250px Montserrat'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText('J', 256, 262); g.strokeStyle = '#ffe27a'; g.lineWidth = 16; g.beginPath(); g.arc(256, 256, 170, 0, 7); g.stroke(); },
  extra: r => { const b = mat('#4de0d0', { roughness: .8 }), d = mat('#2a9f94', { roughness: .8 }); r.add(box(.78, .84, .32, b, 0, 1.52, -.42, .1), box(.56, .36, .12, d, 0, 1.36, -.6, .05)); for (const s of [-1, 1]) r.add(box(.13, .98, .56, d, s * .33, 1.53, 0, .03)); } };
export function citizen(i) { let q = i * 7919 + 13; const R = () => (q = q * 16807 % 2147483647) / 2147483647, P = a => a[R() * a.length | 0]; R(); const c = P(['#2f6f9f', '#a8482e', '#3f7d5a', '#7a4fd0', '#c9a03c', '#39424f', '#b0507a']), hero = i % 3 == 0;
  return makeChar({ skin: P(['#f3c6a5', '#e0a87c', '#c98d5e', '#8d5a3a', '#6b432c']), shirt: hero ? P(['#2b4f8c', '#5a6472', '#3f6f5a']) : c, pants: P(['#2b2f3a', '#3b4a6b', '#4a3b32']), shoes: P(['#e8e8e8', '#33261d', '#5a5f6a']), scale: .94 + R() * .2, rawHair: true, expr: P(['happy', 'neutral', 'happy']), face: { brow: '#241a14' }, hair: h => maxHair(h, P(['fringe', 'part', 'curly', 'spiky']), P([['#2a1b14', '#35221a', '#402a1f'], ['#6b4326', '#7a4f2f', '#8a5c39'], ['#8f8f94', '#a2a2a8', '#b5b5bb'], ['#7a2f1c', '#8c3b24', '#a04a2f']])),
    extra: hero ? (r, P) => { const m = mat('#aab4c2', { metalness: .8, roughness: .3 }); for (const L of [P.armL, P.armR]) L.add(box(.62, .26, .6, m, 0, .17, 0, .1)); r.add(box(1.03, .5, .54, m, 0, 1.62, 0, .05)); } : null }); }
export const make = (n, expr) => { const c = makeChar(CAST[n]); if (expr) c.setFace(expr); return c; };

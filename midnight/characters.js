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
  else if (e === 'creepy') { for (const x of [L, R]) { g.fillStyle = '#fff'; g.beginPath(); g.ellipse(x, Y, 40, 46, 0, 0, 7); g.fill(); g.fillStyle = ink; g.beginPath(); g.arc(x, Y, 9, 0, 7); g.fill(); }
    line(brow, 19, 112, 146, 160, 124, 205, 144); line(brow, 19, 307, 144, 352, 124, 400, 146); line(ink, 13, 138, 338, 256, 440, 374, 338); }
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
  const hg = new THREE.Group(); hg.scale.set(.82, .76, .92); head.add(hg); d.hair?.(hg, mat(d.hairColor || '#333', { roughness: .7 }));
  d.extra?.(root, P);
  root.P = P; root.scale.setScalar(d.scale || 1); return root;
}
export function pose(c, p) { for (const k in p) c.P[k].rotation.set(...p[k]); return c; }

const cap = (h, m, y = .79, hh = .2) => h.add(box(.92, hh, .84, m, 0, y, -.01, .09), box(.92, .55, .24, m, 0, .56, -.33, .09));
export const CAST = {
  Max: { skin: '#f0b98d', shirt: '#e23b3b', pants: '#2c3e63', hairColor: '#5b3420', scale: .86, headScale: 1.08, face: { brow: '#432514', iris: '#3b7a4a', freckles: true },
    print: (g) => { g.strokeStyle = '#ffd23f'; g.lineWidth = 58; g.lineJoin = 'round'; g.beginPath(); g.moveTo(310, 70); g.lineTo(200, 260); g.lineTo(312, 260); g.lineTo(204, 445); g.lineWidth = 46; g.stroke(); },
    hair: (h, m) => { cap(h, m); for (const [x, y, z, r, s] of [[-.3, .93, .2, .4, .26], [-.08, .99, .22, .1, .3], [.16, .96, .2, -.3, .28], [.34, .9, .1, -.6, .24], [-.2, .97, -.12, .3, .28], [.12, .99, -.14, -.2, .3]]) { const b = box(s, .32, s, m, x, y, z, .06); b.rotation.z = r; b.rotation.x = .25; h.add(b); }
      for (const [x, r] of [[-.27, .25], [-.02, -.1], [.24, -.3]]) { const b = box(.27, .2, .1, m, x, .76, .4, .04); b.rotation.z = r; h.add(b); } },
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
export const make = (n, expr) => { const c = makeChar(CAST[n]); if (expr) c.setFace(expr); return c; };

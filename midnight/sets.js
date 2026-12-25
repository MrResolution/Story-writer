import * as THREE from 'three';
import { box, mat, canvasTex } from './characters.js';
export function clockTex(h = 11, m = 59) { return canvasTex(512, 512, g => {
  g.fillStyle = '#fff4cf'; g.beginPath(); g.arc(256, 256, 250, 0, 7); g.fill(); g.strokeStyle = '#3a2a20'; g.lineWidth = 22; g.beginPath(); g.arc(256, 256, 240, 0, 7); g.stroke();
  g.fillStyle = '#3a2a20'; g.font = '900 58px Montserrat'; g.textAlign = 'center'; g.textBaseline = 'middle';
  for (let i = 1; i <= 12; i++) { const a = i * Math.PI / 6; g.fillText(i, 256 + Math.sin(a) * 188, 258 - Math.cos(a) * 188); }
  const hand = (a, l, w, c) => { g.strokeStyle = c; g.lineWidth = w; g.lineCap = 'round'; g.beginPath(); g.moveTo(256, 256); g.lineTo(256 + Math.sin(a) * l, 256 - Math.cos(a) * l); g.stroke(); };
  hand((h % 12 + m / 60) * Math.PI / 6, 105, 24, '#3a2a20'); hand(m * Math.PI / 30, 160, 15, '#c22'); g.fillStyle = '#3a2a20'; g.beginPath(); g.arc(256, 256, 20, 0, 7); g.fill(); }); }
export function clockTower(h, m) { const g = new THREE.Group(), b = mat('#8b6f5e'), t = mat('#6b5348');
  g.add(box(3, 11, 3, b, 0, 5.5, 0, .1), box(3.5, .5, 3.5, t, 0, 11, 0), box(3.3, 3.3, 3.3, b, 0, 12.8, 0, .1), box(3.8, .5, 3.8, t, 0, 14.6, 0));
  const r = new THREE.Mesh(new THREE.ConeGeometry(2.6, 3, 4), mat('#34456e')); r.rotation.y = Math.PI / 4; r.position.y = 16.3; g.add(r);
  const f = new THREE.Mesh(new THREE.CircleGeometry(1.45, 48), new THREE.MeshBasicMaterial({ map: clockTex(h, m), fog: false })); f.position.set(0, 12.8, 1.68); g.add(f); return g; }
export function house(c, roof, lit = true) { const g = new THREE.Group(); g.add(box(5, 4.6, 4, mat(c), 0, 2.3, 0, .05));
  const s = new THREE.Shape([new THREE.Vector2(-3, 0), new THREE.Vector2(3, 0), new THREE.Vector2(0, 2.3)]); const r = new THREE.Mesh(new THREE.ExtrudeGeometry(s, { depth: 4.8, bevelEnabled: false }), mat(roof)); r.position.set(0, 4.5, -2.4); r.castShadow = true; g.add(r);
  const w = new THREE.MeshStandardMaterial({ color: lit ? '#ffcf70' : '#26304d', emissive: lit ? '#ffb347' : '#000', emissiveIntensity: .9 });
  for (const [x, y] of [[-1.4, 3.4], [1.4, 3.4], [1.4, 1.4]]) g.add(box(1.25, 1.25, .1, mat('#f5efe3'), x, y, 2.02), box(1, 1, .1, w, x, y, 2.06, .02), box(.06, 1, .05, mat('#f5efe3'), x, y, 2.12, .01), box(1, .06, .05, mat('#f5efe3'), x, y, 2.12, .01));
  g.add(box(1.2, 2.2, .12, mat('#6a3d2a'), -1.3, 1.1, 2.03)); return g; }
export function tree(s = 1) { const g = new THREE.Group(); g.add(box(.5, 2, .5, mat('#5b3b27'), 0, 1, 0), box(2.2, 1.5, 2.2, mat('#2f8d4a'), 0, 2.5, 0, .02), box(1.4, 1.2, 1.4, mat('#3fa55c'), 0, 3.8, 0, .02)); g.scale.setScalar(s); return g; }
export function lamp() { const g = new THREE.Group(); g.add(box(.16, 4, .16, mat('#2a2d38'), 0, 2, 0), box(.5, .55, .5, new THREE.MeshStandardMaterial({ color: '#fff0c0', emissive: '#ffd27a', emissiveIntensity: 1.6 }), 0, 4.2, 0), box(.64, .12, .64, mat('#2a2d38'), 0, 4.52, 0)); const l = new THREE.PointLight('#ffc36b', 30, 14, 1.8); l.position.y = 4; g.add(l); return g; }
export function sky(scene, top, bot) { scene.background = canvasTex(16, 512, (g, w, h) => { const l = g.createLinearGradient(0, 0, 0, h); l.addColorStop(0, top); l.addColorStop(1, bot); g.fillStyle = l; g.fillRect(0, 0, w, h); }); }
export function stars(scene) { const p = []; let s = 7; const R = () => (s = s * 16807 % 2147483647) / 2147483647; for (let i = 0; i < 260; i++) p.push(-70 + R() * 140, 6 + R() * 70, -60); const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(p, 3)); scene.add(new THREE.Points(g, new THREE.PointsMaterial({ color: '#fff', size: .32, fog: false })));
}
export function moon(scene, x, y) { const m = new THREE.Mesh(new THREE.CircleGeometry(3, 48), new THREE.MeshBasicMaterial({ color: '#fff6d8', fog: false })); m.position.set(x, y, -58); scene.add(m); }
export function key(scene, c, i, x, y, z, r = 12) { const l = new THREE.DirectionalLight(c, i); l.position.set(x, y, z); l.castShadow = true; l.shadow.mapSize.set(2048, 2048); Object.assign(l.shadow.camera, { left: -r, right: r, top: r, bottom: -r, near: .5, far: 60 }); l.shadow.bias = -.0004; l.shadow.normalBias = .03; l.shadow.radius = 5; scene.add(l); return l; }
export function street(scene, h = 11, m = 59) { studs(scene, '#3f9a55', -16, 16, 4, 11, -.02); studs(scene, '#3f9a55', -18, 18, -12, -4.4, -.02); scene.add(box(120, .2, 90, mat('#3f9a55'), 0, -.12, -20, .02), box(120, .1, 7, mat('#3a3d4a'), 0, -.03, .5, .02), box(120, .16, 1.4, mat('#9a9aa6'), 0, 0, -3.6, .02)); for (let x = -24; x < 26; x += 4) scene.add(box(1.8, .02, .2, mat('#ffe08a'), x, .03, 2.4, .005));
  const H = [['#c96f5b', '#5a2f3a', -14], ['#5f8fc0', '#2f3b5c', -7.4], ['#e0b35c', '#7a4030', 7.4], ['#7fae7a', '#3b4a35', 14]]; for (const [a, b, x] of H) { const o = house(a, b); o.position.set(x, 0, -8); scene.add(o); }
  const T = clockTower(h, m); T.scale.setScalar(.72); T.position.set(0, 0, -15); scene.add(T); for (const x of [-10.8, -4, 4, 10.8]) { const t = tree(.85); t.position.set(x, 0, -6); scene.add(t); } for (const x of [-6.2, 6.2]) { const l = lamp(); l.position.set(x, 0, -3.6); scene.add(l); } }

export function studs(scene, c, x0, x1, z0, z1, y = 0, st = .5) { const nx = Math.round((x1 - x0) / st), nz = Math.round((z1 - z0) / st), g = new THREE.CylinderGeometry(.15, .15, .07, 14), im = new THREE.InstancedMesh(g, mat(c), nx * nz), m = new THREE.Matrix4(); let k = 0;
  for (let i = 0; i < nx; i++) for (let j = 0; j < nz; j++) im.setMatrixAt(k++, m.makeTranslation(x0 + (i + .5) * st, y + .035, z0 + (j + .5) * st)); im.castShadow = im.receiveShadow = true; im.frustumCulled = false; scene.add(im); }

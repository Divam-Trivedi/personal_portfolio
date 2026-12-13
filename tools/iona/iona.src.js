// IONA interactive model. Bundled to assets/js/iona.js (see tools/iona/bundle.sh).
import * as THREE from 'three';
import { OrbitControls } from 'three/examples/jsm/controls/OrbitControls.js';
import { TransformControls } from 'three/examples/jsm/controls/TransformControls.js';
import { GLTFLoader } from 'three/examples/jsm/loaders/GLTFLoader.js';
import { RoomEnvironment } from 'three/examples/jsm/environments/RoomEnvironment.js';
import URDFLoader from 'urdf-loader';

const $ = (s, r = document) => r.querySelector(s);
const vp = $('#vp'), ld = $('#ld');
const PKG = { fetch_description: '/assets/iona/fetch', kortex_description: '/assets/iona/kortex' };

// ---------- WebGL check ----------
(function () {
  try { const c = document.createElement('canvas'); if (!(c.getContext('webgl2') || c.getContext('webgl'))) throw 0; }
  catch (e) { ld.textContent = 'This view needs WebGL, which your browser has turned off.'; throw new Error('no webgl'); }
})();

// ---------- scene ----------
const renderer = new THREE.WebGLRenderer({ antialias: true, alpha: true });
renderer.setPixelRatio(Math.min(devicePixelRatio, 2));
renderer.shadowMap.enabled = true; renderer.shadowMap.type = THREE.PCFSoftShadowMap;
renderer.outputColorSpace = THREE.SRGBColorSpace;
renderer.toneMapping = THREE.NeutralToneMapping; renderer.toneMappingExposure = 1.0;
vp.prepend(renderer.domElement);
const scene = new THREE.Scene();
const camera = new THREE.PerspectiveCamera(38, 1, 0.05, 50);
camera.up.set(0, 0, 1); camera.position.set(2.3, -2.0, 1.55);
const orbit = new OrbitControls(camera, renderer.domElement);
orbit.target.set(0, 0, 0.9); orbit.enableDamping = true; orbit.maxPolarAngle = Math.PI * 0.52;
const pmrem = new THREE.PMREMGenerator(renderer);
scene.environment = pmrem.fromScene(new RoomEnvironment(), 0.04).texture;     // soft studio reflections for the metal
scene.add(new THREE.HemisphereLight(0xffffff, 0xb9b4a6, 0.45));
const sun = new THREE.DirectionalLight(0xffffff, 1.6); sun.position.set(2, -3, 5); sun.castShadow = true;
sun.shadow.mapSize.set(2048, 2048); Object.assign(sun.shadow.camera, { left: -2, right: 2, top: 2, bottom: -2, near: 0.5, far: 12 });
scene.add(sun);
const fill = new THREE.DirectionalLight(0xdfe6ff, 0.5); fill.position.set(-3, 2, 2); scene.add(fill);
const grid = new THREE.GridHelper(6, 24, 0xa63a1e, 0xc9c5b8); grid.rotation.x = Math.PI / 2; grid.material.transparent = true; grid.material.opacity = 0.55; scene.add(grid);
const floor = new THREE.Mesh(new THREE.PlaneGeometry(6, 6), new THREE.ShadowMaterial({ opacity: 0.18 })); floor.receiveShadow = true; scene.add(floor);

function resize() { const w = vp.clientWidth, h = vp.clientHeight; renderer.setSize(w, h, false); camera.aspect = w / h; camera.updateProjectionMatrix(); }
new ResizeObserver(resize).observe(vp); resize();

// ---------- robot ----------
let robot = null, frames = [], axes = [];
const ARMS = { left: {}, right: {} };
const manager = new THREE.LoadingManager();
manager.onProgress = (u, i, n) => { ld.textContent = `Loading model… ${Math.round(100 * i / n)}%`; };
manager.onLoad = () => { ld.hidden = true; upgradeMaterials(); buildCables(); };

// Convert the loader's Phong materials to physically based ones; metals for the aluminium parts.
const PBR = { alu: [0.85, 0.36], alu_d: [0.8, 0.5], steel: [0.9, 0.3], thread: [0.8, 0.4], slot: [0.2, 0.7], bolt: [0.7, 0.35], plate: [0.3, 0.55], lens: [0.1, 0.1], glass: [0.3, 0.08] };
const swapped = new Map();
function pbr(m) {
  if (m.isMeshStandardMaterial || !m.isMaterial) return m;
  if (swapped.has(m)) return swapped.get(m);
  const [metal, rough] = PBR[m.name] || [0.15, 0.55];
  const n = new THREE.MeshStandardMaterial({ color: m.color, map: m.map, metalness: metal, roughness: rough, transparent: m.transparent, opacity: m.opacity, side: m.side });
  swapped.set(m, n); return n;
}
function upgradeMaterials() {
  if (!robot) return;
  robot.traverse(o => { if (o.isMesh) { const one = m => pbr(m).clone(); o.material = Array.isArray(o.material) ? o.material.map(one) : one(o.material); o.castShadow = true; } });
}
function loadMesh(path, mgr, mat, done) {
  if (/\.glb$|\.gltf$/i.test(path)) new GLTFLoader(mgr).load(path, g => done(g.scene), null, e => done(null, e));
  else this.defaultMeshLoader(path, mgr, mat, done);
}

function load(urdfText) {
  if (robot) { scene.remove(robot); }
  const loader = new URDFLoader(manager); loader.packages = PKG; loader.loadMeshCb = loadMesh.bind(loader);
  const r = loader.parse(urdfText);
  r.traverse(o => { if (o.isMesh) { o.castShadow = true; o.receiveShadow = false; } });
  scene.add(r); robot = r;
  setup();
  return r;
}

const ARM_JOINTS = s => [1, 2, 3, 4, 5, 6, 7].map(i => `${s}_joint_${i}`);
function setup() {
  Object.keys(ARMS).forEach(s => { ARMS[s].names = ARM_JOINTS(s); });
  buildJointsTab(); buildFrames(); syncTargets();
  setPose(window.__startPose && POSES[window.__startPose] ? window.__startPose : 'ready', true);
}

// ---------- joint panel ----------
const GROUPS = [
  ['Lift', ['torso_lift_joint']],
  ['Neck', ['neck_pan_joint', 'neck_tilt_joint']],
  ['Left arm', ARM_JOINTS('left')], ['Left gripper', ['left_finger_joint']],
  ['Right arm', ARM_JOINTS('right')], ['Right gripper', ['right_finger_joint']],
  ['Base wheels', ['l_wheel_joint', 'r_wheel_joint']],
];
const sliders = {};
function buildJointsTab() {
  const box = $('#tab-joints'); box.innerHTML = '';
  for (const [title, names] of GROUPS) {
    const g = document.createElement('div'); g.className = 'jg'; g.innerHTML = `<h5>${title}</h5>`;
    for (const n of names) {
      const j = robot.joints[n]; if (!j) continue;
      const cont = j.jointType === 'continuous' || (j.limit.lower === 0 && j.limit.upper === 0);
      const lo = cont ? -Math.PI : j.limit.lower, hi = cont ? Math.PI : j.limit.upper, prism = j.jointType === 'prismatic';
      const row = document.createElement('label'); row.className = 'jr';
      const nm = n.replace(/^(left|right)_/, '').replace('_joint', '').replace('torso_lift', 'height').replace(/_/g, ' ');
      row.innerHTML = `<span class="jn">${nm}</span><input type="range" min="${lo}" max="${hi}" step="0.005" value="0"><output></output>`;
      const inp = row.querySelector('input'), out = row.querySelector('output');
      const show = v => { out.textContent = prism ? v.toFixed(2) + ' m' : (v * 180 / Math.PI).toFixed(0) + '°'; };
      inp.addEventListener('input', () => { j.setJointValue(parseFloat(inp.value)); show(parseFloat(inp.value)); refresh(); });
      sliders[n] = { inp, show }; g.appendChild(row);
    }
    box.appendChild(g);
  }
}
function syncSliders() {
  for (const n in sliders) { const j = robot.joints[n]; const v = j.angle ?? 0; sliders[n].inp.value = v; sliders[n].show(v); }
}

// ---------- TF frames ----------
const FRAME_NAMES = ['base_link', 'torso_frame', 'carriage', 'chest_cam_link', 'neck_cam_link', 'base_cam_link', 'left_wrist_cam_link', 'left_tool_frame', 'right_tool_frame'];
function buildFrames() {
  axes.forEach(a => a.parent && a.parent.remove(a)); axes = [];
  for (const n of FRAME_NAMES) {
    const l = robot.links[n] || robot.frames[n]; if (!l) continue;
    const a = new THREE.AxesHelper(n.includes('tool') ? 0.08 : 0.12); a.visible = $('#show-tf').checked;
    a.material.depthTest = false; a.renderOrder = 10; l.add(a); axes.push(a);
  }
}
$('#show-tf').addEventListener('change', e => axes.forEach(a => (a.visible = e.target.checked)));

// ---------- IK (damped least squares, numeric Jacobian) ----------
const tc = new TransformControls(camera, renderer.domElement);
scene.add(tc.getHelper());
tc.size = 0.7;
const targets = { left: new THREE.Object3D(), right: new THREE.Object3D() };
scene.add(targets.left, targets.right);
let active = 'left', dragging = false;

function toolPose(side, outP, outQ) {
  const l = robot.links[`${side}_tool_frame`] || robot.frames[`${side}_tool_frame`];
  l.updateWorldMatrix(true, false); l.matrixWorld.decompose(outP, outQ, new THREE.Vector3());
}
function syncTargets() {
  robot.updateMatrixWorld(true);
  for (const s of ['left', 'right']) { toolPose(s, targets[s].position, targets[s].quaternion); }
  tc.attach(targets[active]);
}
function solve(A) {                     // solve A x = b for 6x6 via Gauss elimination; A is [rows][cols+1]
  const n = A.length;
  for (let i = 0; i < n; i++) {
    let p = i; for (let r = i + 1; r < n; r++) if (Math.abs(A[r][i]) > Math.abs(A[p][i])) p = r;
    [A[i], A[p]] = [A[p], A[i]];
    const d = A[i][i] || 1e-9;
    for (let r = i + 1; r < n; r++) { const f = A[r][i] / d; for (let c = i; c <= n; c++) A[r][c] -= f * A[i][c]; }
  }
  const x = new Array(n).fill(0);
  for (let i = n - 1; i >= 0; i--) { let s = A[i][n]; for (let c = i + 1; c < n; c++) s -= A[i][c] * x[c]; x[i] = s / (A[i][i] || 1e-9); }
  return x;
}
const _p = new THREE.Vector3(), _q = new THREE.Quaternion(), _pq = new THREE.Quaternion(), _pp = new THREE.Vector3();
function errVec(side, tp, tq, w, out) {
  toolPose(side, _p, _q);
  out[0] = tp.x - _p.x; out[1] = tp.y - _p.y; out[2] = tp.z - _p.z;
  const dq = tq.clone().multiply(_q.clone().invert()); if (dq.w < 0) { dq.x *= -1; dq.y *= -1; dq.z *= -1; dq.w *= -1; }
  const ang = 2 * Math.acos(Math.min(1, dq.w)), s = Math.sqrt(1 - dq.w * dq.w) || 1;
  out[3] = w * ang * dq.x / s; out[4] = w * ang * dq.y / s; out[5] = w * ang * dq.z / s;
}
function ikStep(side, iters = 6) {
  const names = ARMS[side].names, J = names.map(n => robot.joints[n]);
  const tp = targets[side].position, tq = targets[side].quaternion, w = parseFloat($('#ori-w').value);
  const e = new Array(6), e2 = new Array(6), lam = 0.06;
  for (let it = 0; it < iters; it++) {
    robot.updateMatrixWorld(true); errVec(side, tp, tq, w, e);
    const en = Math.hypot(...e); if (en < 5e-4) break;
    const cols = [];
    for (let k = 0; k < J.length; k++) {                       // numeric Jacobian
      const j = J[k], v0 = j.angle, d = 1e-3;
      toolPose(side, _pp, _pq); const p0 = _pp.clone(), q0 = _pq.clone();
      j.setJointValue(v0 + d); robot.updateMatrixWorld(true); toolPose(side, _pp, _pq);
      const dq = _pq.clone().multiply(q0.clone().invert()); if (dq.w < 0) { dq.x *= -1; dq.y *= -1; dq.z *= -1; dq.w *= -1; }
      const ang = 2 * Math.acos(Math.min(1, dq.w)), s = Math.sqrt(1 - dq.w * dq.w) || 1;
      cols.push([(_pp.x - p0.x) / d, (_pp.y - p0.y) / d, (_pp.z - p0.z) / d, w * ang * dq.x / s / d, w * ang * dq.y / s / d, w * ang * dq.z / s / d]);
      j.setJointValue(v0);
    }
    // dq = J^T (J J^T + lam^2 I)^-1 e
    const M = [...Array(6)].map((_, r) => [...Array(7)].map((__, c) => {
      if (c === 6) return e[r];
      let s = 0; for (let k = 0; k < J.length; k++) s += cols[k][r] * cols[k][c]; return s + (r === c ? lam * lam : 0);
    }));
    const y = solve(M);
    for (let k = 0; k < J.length; k++) {
      let s = 0; for (let r = 0; r < 6; r++) s += cols[k][r] * y[r];
      s = Math.max(-0.15, Math.min(0.15, s));
      const j = J[k], cont = j.jointType === 'continuous'; let v = j.angle + s;
      if (!cont) v = Math.max(j.limit.lower, Math.min(j.limit.upper, v));
      j.setJointValue(v);
    }
  }
  robot.updateMatrixWorld(true); syncSliders(); readout();
}
tc.addEventListener('dragging-changed', e => { orbit.enabled = !e.value; dragging = e.value; });
tc.addEventListener('objectChange', () => ikStep(active, 8));
$('#arm-sel').addEventListener('change', e => { active = e.target.value; tc.attach(targets[active]); readout(); });
$('#mode-sel').addEventListener('change', e => tc.setMode(e.target.value));
$('#ori-w').addEventListener('input', () => {});

function refresh() { robot.updateMatrixWorld(true); if (!dragging) { syncTargets(); } readout(); }
function readout() {
  toolPose(active, _p, _q);
  const rel = robot.worldToLocal(_p.clone()), qr = _q.clone(); const e = new THREE.Euler().setFromQuaternion(qr, 'XYZ');
  const d = v => (v * 180 / Math.PI).toFixed(0);
  $('#ro').innerHTML = `<b>${active} tool frame</b> in <i>base_link</i><br>x ${rel.x.toFixed(3)} · y ${rel.y.toFixed(3)} · z ${rel.z.toFixed(3)} m<br>roll ${d(e.x)}° · pitch ${d(e.y)}° · yaw ${d(e.z)}°`;
}

// ---------- poses ----------
const D = Math.PI / 180;
const POSES = {
  stow:  { label: 'Stowed', v: { torso_lift_joint: 0, neck_pan_joint: 0, neck_tilt_joint: 0.5,
    ...arm('left', [0, 15, 180, 230, 0, 55, 90]), ...arm('right', [0, 15, 180, 230, 0, 55, 90]), left_finger_joint: 0, right_finger_joint: 0 } },
  ready: { label: 'Ready', v: { torso_lift_joint: 0.35, neck_pan_joint: 0, neck_tilt_joint: 0.45,
    ...arm('left', [0, 20, 180, 245, 0, 40, 90]), ...arm('right', [0, 20, 180, 245, 0, 40, 90]), left_finger_joint: 0.1, right_finger_joint: 0.1 } },
  reach: { label: 'Reach forward', v: { torso_lift_joint: 0.55, neck_pan_joint: 0.35, neck_tilt_joint: 0.55,
    ...arm('left', [0, 55, 180, 280, 0, 35, 90]), ...arm('right', [0, 15, 180, 245, 0, 40, 90]), left_finger_joint: 0.0, right_finger_joint: 0.1 } },
  high:  { label: 'Torso up', v: { torso_lift_joint: 0.72, neck_pan_joint: 0, neck_tilt_joint: 0.2,
    ...arm('left', [0, 20, 180, 245, 0, 40, 90]), ...arm('right', [0, 20, 180, 245, 0, 40, 90]) } },
  present: { label: 'Presenting', v: { torso_lift_joint: 0.576, neck_pan_joint: 0, neck_tilt_joint: 0,
    ...arm('left', [0,100,180,300,0,30,90]), ...arm('right', [0,100,180,300,0,30,90]), left_finger_joint: 0.1, right_finger_joint: 0.1 } },
  look:  { label: 'Look around', v: { torso_lift_joint: 0.5, neck_pan_joint: -0.9, neck_tilt_joint: 0.2 } },
  open:  { label: 'Grippers open', v: { left_finger_joint: 0, right_finger_joint: 0 } },
  close: { label: 'Grippers closed', v: { left_finger_joint: 0.8, right_finger_joint: 0.8 } },
};
function arm(s, deg) { const o = {}; deg.forEach((d, i) => { o[`${s}_joint_${i + 1}`] = d * D; }); return o; }
let anim = null;
function setPose(key, instant) {
  const tgt = POSES[key].v, from = {};
  for (const n in tgt) from[n] = robot.joints[n]?.angle ?? 0;
  const t0 = performance.now(), dur = instant ? 1 : 1100;
  anim = t => {
    const k = Math.min(1, (t - t0) / dur), e = k < .5 ? 2 * k * k : 1 - Math.pow(-2 * k + 2, 2) / 2;
    for (const n in tgt) { const j = robot.joints[n]; if (j) j.setJointValue(from[n] + (tgt[n] - from[n]) * e); }
    robot.updateMatrixWorld(true); syncSliders(); syncTargets(); readout();
    if (k >= 1) anim = null;
  };
}
$('#tab-poses').innerHTML = Object.entries(POSES).map(([k, p]) => `<button type="button" data-pose="${k}">${p.label}</button>`).join('');
$('#tab-poses').addEventListener('click', e => { const b = e.target.closest('[data-pose]'); if (b) setPose(b.dataset.pose); });

// views
const VIEWS = { iso: [2.6, -2.2, 1.7, 0.95], front: [3.2, 0, 1.2, 0.95], side: [0, -3.2, 1.2, 0.95], top: [0.01, -0.01, 4.2, 0.4] };
$('#views').addEventListener('click', e => { const b = e.target.closest('[data-v]'); if (!b) return; const v = VIEWS[b.dataset.v]; camera.position.set(v[0], v[1], v[2]); orbit.target.set(0, 0, v[3]); });

// ---------- tabs ----------
document.querySelectorAll('.tabs button').forEach(b => b.addEventListener('click', () => {
  document.querySelectorAll('.tabs button').forEach(x => x.setAttribute('aria-selected', x === b));
  document.querySelectorAll('.tp').forEach(p => (p.hidden = p.id !== 'tab-' + b.dataset.t));
}));

// ---------- URDF editor ----------
const ta = $('#urdf-src');
$('#urdf-apply').addEventListener('click', () => {
  try {
    const doc = new DOMParser().parseFromString(ta.value, 'application/xml');
    if (doc.querySelector('parsererror')) throw new Error('XML parse error');
    const keep = robot ? Object.fromEntries(Object.entries(robot.joints).map(([n, j]) => [n, j.angle])) : {};
    load(ta.value); for (const n in keep) robot.joints[n]?.setJointValue(keep[n] ?? 0);
    refresh(); syncSliders(); $('#urdf-msg').textContent = 'Applied.';
  } catch (err) { $('#urdf-msg').textContent = 'Could not apply: ' + err.message; }
});
$('#urdf-dl').addEventListener('click', () => {
  const a = document.createElement('a'); a.href = URL.createObjectURL(new Blob([ta.value], { type: 'application/xml' })); a.download = 'iona.urdf'; a.click();
});


// ---------- cables + corrugated sleeve (rebuilt when the lift or neck moves) ----------
const cableGroup = new THREE.Group(); scene.add(cableGroup);
const V = (...a) => new THREE.Vector3(...a);
const anchorW = (link, xyz) => { const l = robot.links[link] || robot.frames[link]; l.updateWorldMatrix(true, false); return l.localToWorld(V(...xyz)); };
// each cable: two anchors, a fixed length (so it slacks when the ends come together), and a bulge direction for the slack
const SLEEVE_MAT = new THREE.MeshStandardMaterial({ color: 0x141414, roughness: 0.75, metalness: 0.05 });
const CABLES = [
  { name: 'Corrugated cable sleeve', sleeve: true, a: ['torso_frame', [-0.02, 0.185, 0.07]], b: ['carriage', [-0.075, 0.115, -0.14]], len: 1.12, bulge: V(0.1, 0.9, 0), r: 0.0185, cap: 0.1 },
  { name: 'Power & signal cables', a: ['torso_frame', [-0.03, -0.185, 0.05]], b: ['carriage', [-0.075, -0.115, -0.12]], len: 1.1, bulge: V(0.1, -0.9, 0), r: 0.006, cap: 0.07, col: 0x1b1b1b },
  { name: 'Ethernet', a: ['electronics_board', [0.12, 0.03, 0.075]], b: ['carriage', [-0.06, 0.02, -0.17]], len: 1.1, bulge: V(0.9, 0.2, 0), cap: 0.08, r: 0.0032, col: 0xc21b1b },
  { name: 'Ethernet', a: ['electronics_board', [0.12, -0.03, 0.075]], b: ['carriage', [-0.06, -0.02, -0.17]], len: 1.12, bulge: V(0.9, -0.2, 0), cap: 0.08, r: 0.0032, col: 0x2250d8 },
  { name: 'Ethernet', a: ['left_base_link', [0.045, 0.0, 0.07]], b: ['carriage', [-0.06, 0.04, 0.0]], len: 0.42, bulge: V(0.3, 0.3, -1), r: 0.0032, col: 0x2250d8 },
  { name: 'Ethernet', a: ['right_base_link', [0.045, 0.0, 0.07]], b: ['carriage', [-0.06, -0.04, 0.0]], len: 0.42, bulge: V(0.3, -0.3, -1), r: 0.0032, col: 0x2250d8 },
  { name: 'Camera cable', a: ['carriage', [0.0, 0.0, 0.2]], b: ['neck_tilt_link', [-0.02, 0.0, -0.02]], len: 0.20, bulge: V(-1, 0, 0), r: 0.0028, col: 0x151515 },
  { name: 'Camera cable', a: ['base_cam_link', [-0.012, 0.0, -0.012]], b: ['electronics_board', [0.10, 0.0, 0.075]], len: 0.42, bulge: V(0.5, 0, -1), r: 0.0028, col: 0x151515 },
];
function sweep(pts, r, corrugate) {
  const n = pts.length, seg = 12, pos = [], idx = [];
  let t = pts[1].clone().sub(pts[0]).normalize(), nrm = Math.abs(t.z) < 0.9 ? V(0, 0, 1).cross(t).normalize() : V(1, 0, 0).cross(t).normalize();
  let run = 0;
  for (let i = 0; i < n; i++) {
    const tan = (i < n - 1 ? pts[i + 1].clone().sub(pts[i]) : pts[i].clone().sub(pts[i - 1])).normalize();
    nrm.sub(tan.clone().multiplyScalar(nrm.dot(tan))).normalize();            // parallel transport
    const bin = tan.clone().cross(nrm);
    if (i) run += pts[i].distanceTo(pts[i - 1]);
    const rr = corrugate ? r * (1 + 0.11 * Math.sin(run / 0.0085 * 2 * Math.PI)) : r;
    for (let k = 0; k < seg; k++) {
      const a = k / seg * 2 * Math.PI;
      pos.push(pts[i].x + (nrm.x * Math.cos(a) + bin.x * Math.sin(a)) * rr, pts[i].y + (nrm.y * Math.cos(a) + bin.y * Math.sin(a)) * rr, pts[i].z + (nrm.z * Math.cos(a) + bin.z * Math.sin(a)) * rr);
    }
    if (i < n - 1) for (let k = 0; k < seg; k++) { const a = i * seg + k, b = i * seg + (k + 1) % seg; idx.push(a, b, a + seg, b, b + seg, a + seg); }
  }
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3)); g.setIndex(idx); g.computeVertexNormals(); return g;
}
function buildCables() {
  cableGroup.children.slice().forEach(m => { m.geometry.dispose(); cableGroup.remove(m); });
  if (!robot) return;
  robot.updateMatrixWorld(true);
  for (const c of CABLES) {
    let A, B; try { A = anchorW(...c.a); B = anchorW(...c.b); } catch (e) { continue; }
    const d = A.distanceTo(B), ex = Math.max(0, c.len - d);
    const h = Math.min(c.cap ?? 0.06, Math.sqrt(3 * d * ex / 8));                 // sag of an arc with chord d and arc length len
    const mid = A.clone().add(B).multiplyScalar(0.5).add(c.bulge.clone().normalize().multiplyScalar(2 * h));
    const pts = new THREE.QuadraticBezierCurve3(A, mid, B).getPoints(Math.max(40, Math.round(c.len / (c.sleeve ? 0.004 : 0.012))));
    const mesh = new THREE.Mesh(sweep(pts, c.r, c.sleeve), c.sleeve ? SLEEVE_MAT : new THREE.MeshStandardMaterial({ color: c.col, roughness: 0.55 }));
    mesh.castShadow = true; mesh.userData.label = c.name; cableGroup.add(mesh);
  }
}
let cableKey = '';
function cablesIfMoved() {
  if (!robot) return;
  const k = ['torso_lift_joint', 'neck_pan_joint', 'neck_tilt_joint'].map(n => (robot.joints[n]?.angle ?? 0).toFixed(3)).join();
  if (k !== cableKey) { cableKey = k; buildCables(); }
}

// ---------- hover labels ----------
const ray = new THREE.Raycaster(), mouse = new THREE.Vector2(), tip = $('#tip');
function labelFor(n) {
  const m = n.match(/^(left|right)_(.+)$/);
  if (m && /robotiq|knuckle|finger/.test(m[2])) return ['Robotiq 2F-85 gripper', ''];
  if (m && m[2] === 'mount_plate') return ['Arm mount', ''];
  if (m && /bracelet/.test(m[2]) && m[1] === 'right') return ['Kinova Gen3 arm', 'Built-in vision module'];
  if (m && /^(base|shoulder|half_arm_1|half_arm_2|forearm|spherical_wrist_1|spherical_wrist_2|bracelet)_link$/.test(m[2])) return ['Kinova Gen3 arm', ''];
  return ({
    base_link: ['Fetch Freight100 base', ''], r_wheel_link: ['Fetch Freight100 base', ''], l_wheel_link: ['Fetch Freight100 base', ''],
    laser_link: ['Fetch Freight100 base', ''], estop_link: ['Fetch Freight100 base', ''],
    foot: ['Tower base', ''], electronics_board: ['Electronics board', ''],
    column_l: ['Aluminum tower', ''], column_r: ['Aluminum tower', ''],
    lead_screw: ['Lead screw', ''], carriage: ['Torso', ''],
    chest_cam_link: ['Intel RealSense D435', 'Chest'], neck_cam_link: ['Intel RealSense D435', 'Neck'],
    base_cam_link: ['Intel RealSense D435i', 'Base'], left_wrist_cam_link: ['Intel RealSense D435', 'Left wrist'],
    neck_mast: ['Neck', ''], neck_pan_link: ['Dynamixel (pan)', ''], neck_tilt_link: ['Dynamixel (tilt)', ''],
  })[n];
}
let hover = null;
function setHover(h) {
  if (hover && hover.meshes) hover.meshes.forEach(m => m.material.emissive && m.material.emissive.setHex(0x000000));
  hover = h; if (h && h.meshes) h.meshes.forEach(m => { if (m.material.emissive) { m.material.emissive.setHex(0x2a4ea8); m.material.emissiveIntensity = 0.55; } });
}
function linkMeshes(link) { const out = []; (function w(o) { o.children.forEach(c => { if (c.isURDFLink) return; if (c.isMesh) out.push(c); w(c); }); })(link); return out; }
function pick(ev) {
  if (!robot || dragging) return;
  const r = renderer.domElement.getBoundingClientRect();
  mouse.set(((ev.clientX - r.left) / r.width) * 2 - 1, -((ev.clientY - r.top) / r.height) * 2 + 1); ray.setFromCamera(mouse, camera);
  const hit = ray.intersectObjects([robot, cableGroup], true).find(h => h.object.isMesh && h.object.visible && !h.object.isAxes);
  let info = null, h = null;
  if (hit) {
    const o = hit.object;
    if (o.userData.label) { info = [o.userData.label, '']; h = { meshes: [o] }; }
    else { let p = o; while (p && !p.isURDFLink) p = p.parent; if (p) { info = labelFor(p.urdfName || p.name); if (info) h = { meshes: linkMeshes(p) }; } }
  }
  if (h !== hover && !(h && hover && h.meshes[0] === hover.meshes[0])) setHover(h);
  if (info) { tip.innerHTML = `<b>${info[0]}</b>${info[1] ? `<span>${info[1]}</span>` : ''}`; tip.hidden = false;
    const x = ev.clientX - r.left + 14, y = ev.clientY - r.top + 14; tip.style.left = Math.min(x, r.width - tip.offsetWidth - 8) + 'px'; tip.style.top = Math.min(y, r.height - tip.offsetHeight - 8) + 'px'; }
  else tip.hidden = true;
}
vp.addEventListener('pointermove', pick); vp.addEventListener('pointerdown', pick);
vp.addEventListener('pointerleave', () => { setHover(null); tip.hidden = true; });

// ?cam=x,y,z,tx,ty,tz and ?pose=key set the start view (handy for sharing a view)
(function () {
  const q = new URLSearchParams(location.search), c = (q.get('cam') || '').split(',').map(Number);
  if (c.length === 6 && c.every(Number.isFinite)) { camera.position.set(c[0], c[1], c[2]); orbit.target.set(c[3], c[4], c[5]); }
  window.__startPose = q.get('pose');
  if (q.has('clean')) { window.__clean = true; const st = document.createElement('style'); st.textContent = '.hud,.views,.tip,.ld{display:none!important} html,body{background:none!important} body::before,body::after{display:none!important} body *{visibility:hidden} .vp,.vp *{visibility:visible} .vp{position:fixed!important;inset:0;z-index:99;background:none!important;border:0!important;box-shadow:none!important;height:100vh!important;width:100vw!important}'; grid.visible = false; floor.material.opacity = 0.0; document.head.appendChild(st); }
})();
// ---------- boot ----------
fetch('/assets/iona/iona.urdf').then(r => r.text()).then(t => { ta.value = t; load(t); }).catch(() => { ld.textContent = 'Could not load the model.'; });
(function loop(t) {
  requestAnimationFrame(loop);
  if (anim) anim(t);
  cablesIfMoved();
  if (window.__clean) tc.getHelper().visible = false;
  orbit.update(); renderer.render(scene, camera);
})(0);
window.__iona = { get robot() { return robot; }, camera, orbit };

// 3D stage for the "3D with a 2D soul" shots: flat planes (real sheets, UI cards drawn on canvases)
// floating in space, a physical camera with depth of field, soft contact shadows. Unlit materials keep
// every surface exactly its 2D colour; depth comes from parallax, focus and shadow.
import * as THREE from 'three';
import { EffectComposer } from 'three/addons/postprocessing/EffectComposer.js';
import { RenderPass } from 'three/addons/postprocessing/RenderPass.js';
import { BokehPass } from 'three/addons/postprocessing/BokehPass.js';
import { OutputPass } from 'three/addons/postprocessing/OutputPass.js';

import { W, H } from './format.js';
export { W, H };
let renderer, composer, scene, camera, bokeh, shadowTex;
const meshes = new Map(), textures = new Map(), surfaces = new Map();
const used = new Set();

export function initStage() {
  renderer = new THREE.WebGLRenderer({ antialias: true, preserveDrawingBuffer: true, powerPreference: 'high-performance' });
  renderer.setPixelRatio(1); renderer.setSize(W, H, false);
  renderer.outputColorSpace = THREE.SRGBColorSpace;
  scene = new THREE.Scene();
  camera = new THREE.PerspectiveCamera(30, W / H, 5, 120000);
  const target = new THREE.WebGLRenderTarget(W, H, { samples: 4, type: THREE.HalfFloatType });
  composer = new EffectComposer(renderer, target);
  composer.addPass(new RenderPass(scene, camera));
  bokeh = new BokehPass(scene, camera, { focus: 1000, aperture: 0, maxblur: .012 });
  composer.addPass(bokeh);
  composer.addPass(new OutputPass());
  // soft rectangular shadow, reused by every floating plane
  const c = document.createElement('canvas'); c.width = c.height = 256;
  const g = c.getContext('2d'); g.filter = 'blur(22px)'; g.fillStyle = 'rgba(20,22,26,1)'; g.fillRect(48, 48, 160, 160);
  shadowTex = new THREE.CanvasTexture(c); shadowTex.colorSpace = THREE.SRGBColorSpace;
  return renderer.domElement;
}

// texture from an image/canvas, cached; anisotropic so tilted sheets stay sharp
export function texture(src, { dynamic = false } = {}) {
  let t = textures.get(src);
  if (!t) {
    t = src instanceof HTMLCanvasElement ? new THREE.CanvasTexture(src) : new THREE.Texture(src);
    t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = renderer.capabilities.getMaxAnisotropy();
    t.generateMipmaps = true; t.minFilter = THREE.LinearMipmapLinearFilter; t.needsUpdate = true;
    textures.set(src, t);
  } else if (dynamic) t.needsUpdate = true;
  return t;
}

// an offscreen canvas surface keyed by id; draw(ctx) is called when the key changes (or every frame if key undefined)
export function surface(id, w, h, draw, key) {
  let s = surfaces.get(id);
  if (!s) { const c = document.createElement('canvas'); c.width = w; c.height = h; s = { c, ctx: c.getContext('2d'), key: Symbol() }; surfaces.set(id, s); }
  if (key === undefined || key !== s.key) {
    s.ctx.setTransform(1, 0, 0, 1, 0, 0); s.ctx.clearRect(0, 0, w, h); draw(s.ctx, w, h); s.key = key;
    texture(s.c, { dynamic: true });
  }
  return s.c;
}

// a plane: pos = centre [x, y, z] (y up), size [w, h] world units, rot = [rx, ry, rz] radians
export function plane(id, map, { pos = [0, 0, 0], size = [100, 100], rot = [0, 0, 0], opacity = 1, shadow = 0, color = null, order = 0, blend = false } = {}) {
  let m = meshes.get(id);
  if (!m) {
    m = new THREE.Mesh(new THREE.PlaneGeometry(1, 1), new THREE.MeshBasicMaterial({ transparent: true, side: THREE.DoubleSide, toneMapped: false }));
    m.userData.shadow = new THREE.Mesh(new THREE.PlaneGeometry(1, 1), new THREE.MeshBasicMaterial({ map: shadowTex, transparent: true, depthWrite: false, toneMapped: false }));
    scene.add(m); scene.add(m.userData.shadow); meshes.set(id, m);
  }
  const mat = m.material;
  const tex = map ? texture(map) : null;
  if (mat.map !== tex) { mat.map = tex; mat.needsUpdate = true; }
  mat.color.set(color ?? '#ffffff'); mat.opacity = opacity; mat.depthWrite = opacity > .99 && !blend;
  m.position.set(...pos); m.rotation.set(...rot); m.scale.set(size[0], size[1], 1); m.renderOrder = order; m.visible = opacity > .001;
  // contact shadow: same transform, pushed back along the plane normal, enlarged
  const sh = m.userData.shadow;
  sh.visible = shadow > 0 && m.visible;
  if (sh.visible) {
    const n = new THREE.Vector3(0, 0, -1).applyEuler(m.rotation);
    sh.position.set(pos[0] + n.x * 2 + 6, pos[1] + n.y * 2 - 14, pos[2] + n.z * 2);
    sh.rotation.copy(m.rotation); sh.scale.set(size[0] * 1.32, size[1] * 1.32, 1);
    sh.material.opacity = .26 * shadow * opacity; sh.renderOrder = order - .5;
  }
  used.add(id);
  return m;
}

export function begin(bg = '#f3f1ec') { used.clear(); scene.background = new THREE.Color(bg); }

// camera: pos, look ([x, y, z]), fov, roll, focus (distance to sharp plane, world units), aperture (0 = all sharp)
export function render({ pos = [0, 0, 1500], look = [0, 0, 0], fov = 30, roll = 0, focus = null, aperture = 0, maxblur = .012 } = {}) {
  for (const [id, m] of meshes) if (!used.has(id)) { m.visible = false; m.userData.shadow.visible = false; }
  const dist = Math.hypot(pos[0] - look[0], pos[1] - look[1], pos[2] - look[2]);
  camera.near = Math.max(2, dist * .06); camera.far = dist * 12;
  camera.fov = fov; camera.position.set(...pos); camera.up.set(Math.sin(roll), Math.cos(roll), 0); camera.lookAt(...look); camera.updateProjectionMatrix();
  const f = focus ?? dist;
  bokeh.enabled = aperture > 0;
  bokeh.uniforms.focus.value = f; bokeh.uniforms.aperture.value = aperture * 1e-5; bokeh.uniforms.maxblur.value = maxblur;
  bokeh.uniforms.nearClip.value = camera.near; bokeh.uniforms.farClip.value = camera.far;
  composer.render();
  return renderer.domElement;
}

// world point → screen px (to pin 2D overlays to 3D objects)
export function project([x, y, z]) {
  const v = new THREE.Vector3(x, y, z).project(camera);
  return [(v.x + 1) / 2 * W, (1 - v.y) / 2 * H, v.z];
}
export { THREE };

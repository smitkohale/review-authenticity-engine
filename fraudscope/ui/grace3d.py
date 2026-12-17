"""Grace, live in 3D: the real model from github.com/smitkohale/grace, drawn with three.js.

The model (static/grace/grace.glb) and its still render are copied from the grace repository;
the lighting, camera and motion follow that project's ui/src/mascot/scene.ts. Each Grace is a
small iframe. She blinks, turns her head toward the pointer, bobs, floats her cubes and waves
or hops when clicked. She can also point, think while the model runs, and react to a verdict.
Without WebGL, or with reduced motion, she falls back to the still render.

build_html has no Streamlit import, so it is unit-testable.
"""

from __future__ import annotations

import base64
import json
from functools import lru_cache
from pathlib import Path

STATIC = Path(__file__).resolve().parents[2] / "static" / "grace"
REPO_RAW = "https://raw.githubusercontent.com/smitkohale/review-authenticity-engine/main/static/grace"
THREE = "https://cdn.jsdelivr.net/npm/three@0.170.0"

STATES = ("idle", "hello", "point", "point-down", "thinking", "happy", "alert")


@lru_cache(maxsize=1)
def still_data_uri() -> str:
    """The 256 px still render, inline, so a picture shows before the 3D model loads."""
    data = (STATIC / "grace-256.webp").read_bytes()
    return "data:image/webp;base64," + base64.b64encode(data).decode("ascii")


def still_img(size: int = 120, alt: str = "Grace, the guide") -> str:
    return f'<img src="{still_data_uri()}" width="{size}" height="{size}" alt="{alt}" style="display:block">'


_TEMPLATE = r"""<!doctype html><html><head><meta charset="utf-8">
<style>
html,body{margin:0;height:100%;background:transparent;overflow:hidden}
#stage{position:relative;width:100%;height:100%;cursor:pointer;-webkit-tap-highlight-color:transparent}
#still,#c{position:absolute;inset:0;width:100%;height:100%;object-fit:contain;transition:opacity .5s}
#c{opacity:0;touch-action:none}
#stage.live #c{opacity:1}#stage.live #still{opacity:0}
</style>
<script type="importmap">{"imports":{"three":"__THREE__/build/three.module.js","three/addons/":"__THREE__/examples/jsm/"}}</script>
</head><body>
<div id="stage" role="img" aria-label="__LABEL__" title="Click me">
<img id="still" src="__STILL__" alt=""><canvas id="c"></canvas></div>
<script type="module">
const CFG = __CFG__;
const stage = document.getElementById('stage');
const canvas = document.getElementById('c');
const reduced = matchMedia('(prefers-reduced-motion: reduce)').matches;
let webgl = false;
try { const p = document.createElement('canvas'); const gl = p.getContext('webgl2') || p.getContext('webgl');
      webgl = !!gl; gl && gl.getExtension('WEBGL_lose_context')?.loseContext(); } catch (e) {}
if (webgl && !reduced) start().catch(() => {});

function modelUrls() {
  const urls = [];
  try { urls.push(new URL('app/static/grace/grace.glb', window.parent.document.baseURI).href); } catch (e) {}
  urls.push(CFG.fallback);
  return urls;
}

async function start() {
  const THREE = await import('three');
  const { GLTFLoader } = await import('three/addons/loaders/GLTFLoader.js');
  const { RoomEnvironment } = await import('three/addons/environments/RoomEnvironment.js');

  const renderer = new THREE.WebGLRenderer({ canvas, antialias: true, alpha: true, powerPreference: 'low-power' });
  renderer.setPixelRatio(Math.min(devicePixelRatio || 1, 2));
  renderer.outputColorSpace = THREE.SRGBColorSpace;
  renderer.toneMapping = THREE.NeutralToneMapping;
  renderer.toneMappingExposure = 0.88;
  renderer.shadowMap.enabled = true;
  renderer.shadowMap.type = THREE.PCFShadowMap;

  const scene = new THREE.Scene();
  const camera = new THREE.PerspectiveCamera(16, 1, 0.1, 50);
  const target = new THREE.Vector3(0.21, 1.0, -0.36);
  const pitch = 6.3 * Math.PI / 180, dist = 9.3;
  camera.position.set(target.x, target.y + Math.sin(pitch) * dist, target.z + Math.cos(pitch) * dist);
  camera.lookAt(target);

  const sc = document.createElement('canvas'); sc.width = sc.height = 128;
  const g2 = sc.getContext('2d'); const grad = g2.createRadialGradient(64, 64, 0, 64, 64, 64);
  grad.addColorStop(0, 'rgba(53,49,46,0.30)'); grad.addColorStop(1, 'rgba(53,49,46,0)');
  g2.fillStyle = grad; g2.fillRect(0, 0, 128, 128);
  const shadow = new THREE.Mesh(new THREE.PlaneGeometry(2.7, 1.2),
    new THREE.MeshBasicMaterial({ map: new THREE.CanvasTexture(sc), transparent: true, depthWrite: false }));
  shadow.rotation.x = -Math.PI / 2; shadow.position.set(0.3, 0.002, -0.36); scene.add(shadow);

  const pmrem = new THREE.PMREMGenerator(renderer);
  const room = new RoomEnvironment();
  scene.environment = pmrem.fromScene(room, 0.04).texture; pmrem.dispose(); room.dispose();
  scene.environmentIntensity = 0.25;
  scene.add(new THREE.HemisphereLight(0xfff4ec, 0xa88a7c, 0.5));
  const key = new THREE.DirectionalLight(0xfff1e6, 3.0);
  key.position.set(-3, 7, 4); key.castShadow = true; key.shadow.mapSize.set(1024, 1024);
  key.shadow.bias = -0.0004; key.shadow.normalBias = 0.02; key.shadow.radius = 4;
  Object.assign(key.shadow.camera, { left: -1.6, right: 1.9, top: 2.2, bottom: -0.6, near: 0.5, far: 20 });
  scene.add(key);
  const fill = new THREE.DirectionalLight(0xffe9dd, 0.5); fill.position.set(5, 1.5, 4); scene.add(fill);

  let gltf = null;
  for (const url of modelUrls()) {
    try { gltf = await new GLTFLoader().loadAsync(url); break; } catch (e) {}
  }
  if (!gltf) { renderer.dispose(); return; }
  const model = gltf.scene; scene.add(model);
  model.traverse(o => {
    if (!o.isMesh) return; o.castShadow = o.receiveShadow = true;
    for (const m of [].concat(o.material)) if (m.isMeshStandardMaterial) { m.flatShading = true; m.needsUpdate = true; }
  });
  const $ = n => model.getObjectByName(n);
  const root = $('Grace'), look = $('LookPivot'), ahoge = $('Ahoge'), tail = $('Tail');
  const eyes = [$('EyeL'), $('EyeR')], pupils = [$('PupilL'), $('PupilR')], armR = $('ArmR'), armL = $('ArmL');
  const cubes = []; for (let k = 0; $('Cube' + k); k++) cubes.push($('Cube' + k));
  const cubeHome = cubes.map(c => c.position.clone()), pupilHome = pupils.map(p => p.position.clone());
  const ahogeHome = ahoge.rotation.z;
  const pupilMats = pupils.flatMap(p => [].concat(p.material));

  const POSES = {
    idle:        { eye: 1,   pitch: 0,     roll: 0,     ahoge: 0,     cubes: 'float', arm: 0,   yaw: 0 },
    hello:       { eye: 1,   pitch: 0,     roll: 0,     ahoge: 0.1,   cubes: 'float', arm: 0,   yaw: 0 },
    point:       { eye: 1,   pitch: 0,     roll: -0.05, ahoge: 0.1,   cubes: 'aim', aim: [1, 0.05],  arm: 0, yaw: 0.32, lean: -0.06 },
    'point-down':{ eye: 1,   pitch: 0.12,  roll: -0.07, ahoge: 0.1,   cubes: 'aim', aim: [0.75, -0.66], arm: 0, yaw: 0.3, lean: -0.08 },
    thinking:    { eye: 1,   pitch: -0.06, roll: 0.08,  ahoge: 0.1,   cubes: 'orbit', arm: 0,   yaw: 0 },
    happy:       { eye: 1,   pitch: -0.04, roll: 0,     ahoge: 0.3,   cubes: 'float', arm: 0,   yaw: 0 },
    alert:       { eye: 0.62, pitch: 0.04, roll: -0.1,  ahoge: -0.15, cubes: 'float', arm: 0,   yaw: -0.12 },
  };
  const pose = POSES[CFG.state] || POSES.idle;
  const approach = (c, t, r, dt) => t + (c - t) * Math.exp(-r * dt);
  const easeOut = x => 1 - (1 - x) ** 3;
  const waveAngle = p => p <= 0 || p >= 1 ? 0 : p < 0.2 ? 2.5 * easeOut(p / 0.2)
    : p > 0.8 ? 2.5 * (1 - easeOut((p - 0.8) / 0.2)) : 2.5 + 0.35 * Math.sin((p - 0.2) / 0.6 * Math.PI * 6);
  const hopHeight = p => p <= 0 || p >= 1 ? 0 : 0.08 * Math.sin(Math.PI * p);
  const burst = p => p <= 0 || p >= 1 ? 0 : Math.sin(Math.PI * p) * (1 - p * 0.5);

  const WAVE = 1.6, HOP = 0.4, BURST = 0.9;
  let t = 0, last = performance.now(), frame = 0, since = 1, hover = false;
  let nextBlink = 1 + Math.random() * 3, blink = 0;
  let wave = (CFG.state === 'hello' || CFG.state === 'happy') ? WAVE : 0;
  let hop = CFG.state === 'happy' ? HOP : 0, burstT = CFG.state === 'happy' ? BURST : 0;
  const cur = { eye: pose.eye, pitch: pose.pitch, roll: pose.roll, ahoge: pose.ahoge, arm: 0, lean: 0 };
  const lookNow = { yaw: 0, pitch: 0 }, lookT = { yaw: 0, pitch: 0 };

  function resize() {
    const w = stage.clientWidth || 160, h = stage.clientHeight || 160;
    renderer.setSize(w, h, false); camera.aspect = w / h; camera.updateProjectionMatrix(); since = 1;
  }
  new ResizeObserver(resize).observe(stage); resize();

  // Follow the pointer anywhere on the page, not just inside this little frame.
  const host = (() => { try { return window.parent.document && window.parent; } catch (e) { return window; } })();
  host.addEventListener('pointermove', ev => {
    let rect = stage.getBoundingClientRect(), ox = 0, oy = 0;
    if (host !== window && window.frameElement) { const f = window.frameElement.getBoundingClientRect(); ox = f.left; oy = f.top; }
    const dx = (ev.clientX - (ox + rect.left + rect.width / 2)) / (host.innerWidth / 2);
    const dy = (ev.clientY - (oy + rect.top + rect.height / 2)) / (host.innerHeight / 2);
    lookT.yaw = Math.max(-0.35, Math.min(0.35, dx * 0.35));
    lookT.pitch = Math.max(-0.2, Math.min(0.2, dy * 0.2));
  });
  stage.addEventListener('pointerenter', () => hover = true);
  stage.addEventListener('pointerleave', () => hover = false);
  stage.addEventListener('click', () => { wave = WAVE; hop = HOP; burstT = BURST; });

  function animate(dt) {
    t += dt;
    nextBlink -= dt; if (nextBlink <= 0) { blink = 0.13; nextBlink = 2.5 + Math.random() * 3.5; }
    blink = Math.max(0, blink - dt);
    cur.eye = approach(cur.eye, Math.min(pose.eye, blink > 0 ? 0.1 : 1), 30, dt);
    for (const e of eyes) e.scale.y = cur.eye;

    lookNow.yaw = approach(lookNow.yaw, lookT.yaw * 0.6 + pose.yaw, 6, dt);
    lookNow.pitch = approach(lookNow.pitch, lookT.pitch, 6, dt);
    cur.pitch = approach(cur.pitch, pose.pitch, 4, dt); cur.roll = approach(cur.roll, pose.roll, 4, dt);
    look.rotation.set(cur.pitch + lookNow.pitch, lookNow.yaw, cur.roll);
    pupils.forEach((p, i) => { p.position.x = pupilHome[i].x + lookNow.yaw * 0.08; p.position.y = pupilHome[i].y - lookNow.pitch * 0.12; });

    cur.ahoge = approach(cur.ahoge, pose.ahoge + (hover ? 0.28 : 0), 8, dt);
    ahoge.rotation.z = ahogeHome + cur.ahoge;
    for (const m of pupilMats) if (m.isMeshStandardMaterial) m.emissiveIntensity = approach(m.emissiveIntensity, hover ? 1.4 : 0.7, 8, dt);

    hop = Math.max(0, hop - dt);
    const lift = hop > 0 ? hopHeight(1 - hop / HOP) : 0;
    root.position.y = 0.012 * Math.sin(t * 2 * Math.PI / 3) + lift;
    shadow.scale.setScalar(1 - lift * 2.5);
    tail.rotation.y = 0.07 * Math.sin(t * 0.9);
    cur.lean = approach(cur.lean, pose.lean || 0, 4, dt);
    root.rotation.z = cur.lean;

    wave = Math.max(0, wave - dt);
    cur.arm = approach(cur.arm, pose.arm, 7, dt);
    armR.rotation.z = wave > 0 ? waveAngle(1 - wave / WAVE) : cur.arm;
    armL.rotation.z = CFG.state === 'happy' && wave > 0 ? -waveAngle(1 - wave / WAVE) : 0;

    burstT = Math.max(0, burstT - dt);
    const out = burstT > 0 ? burst(1 - burstT / BURST) : 0;
    cubes.forEach((c, k) => {
      const home = cubeHome[k];
      if (pose.cubes === 'aim') {
        // Her cubes float out in a line toward what she is showing you, and pulse along it.
        const [ax, ay] = pose.aim, d = 0.95 + 0.32 * k + 0.07 * Math.sin(t * 4 - k * 0.9);
        c.position.set(0.25 + ax * d, 0.95 + ay * d, 0.05);
      } else if (pose.cubes === 'orbit') {
        const a = t * 1.4 + k * 2 * Math.PI / cubes.length;
        c.position.set(Math.cos(a) * 0.95, 1.15 + 0.1 * Math.sin(a * 2), -0.35 + Math.sin(a) * 0.85);
      } else c.position.set(home.x, home.y + 0.03 * Math.sin(t * 1.3 + k * 1.7), home.z);
      if (out > 0) c.position.addScaledVector(new THREE.Vector3(c.position.x - 0.4, c.position.y - 0.9, c.position.z).normalize(), out * 0.35);
      c.rotation.x += dt * 0.4; c.rotation.y += dt * 0.6;
    });
  }

  function loop(now) {
    frame = requestAnimationFrame(loop);
    const dt = Math.min(0.1, (now - last) / 1000); last = now; since += dt;
    if (wave <= 0 && hop <= 0 && burstT <= 0 && since < 1 / 30) return;
    animate(since); since = 0; renderer.render(scene, camera);
  }
  const run = on => { if (on && !frame) { last = performance.now(); frame = requestAnimationFrame(loop); }
                      if (!on && frame) { cancelAnimationFrame(frame); frame = 0; } };
  animate(0); renderer.render(scene, camera); stage.classList.add('live'); run(true);

  // Pause while scrolled away or inside a hidden tab.
  try {
    const IO = host.IntersectionObserver || IntersectionObserver;
    new IO(es => run(es.some(e => e.isIntersecting))).observe(window.frameElement || stage);
  } catch (e) {}
}
</script></body></html>"""


def build_html(state: str = "idle", label: str = "Grace, the guide") -> str:
    if state not in STATES:
        state = "idle"
    cfg = {"state": state, "fallback": f"{REPO_RAW}/grace.glb"}
    return (
        _TEMPLATE.replace("__THREE__", THREE)
        .replace("__STILL__", still_data_uri())
        .replace("__LABEL__", label.replace('"', "&quot;"))
        .replace("__CFG__", json.dumps(cfg))
    )


def grace(state: str = "idle", height: int = 170, label: str = "Grace, the guide") -> None:
    """Render a live Grace in the current Streamlit container."""
    import streamlit.components.v1 as components

    components.html(build_html(state, label), height=height)

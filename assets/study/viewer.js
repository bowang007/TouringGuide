// The tour engine supplies wall cuts, projection and memory management. No
// transition ever projects an original panorama onto the changed geometry.
import { createEngine } from '../js/tour/engine.js';

const rad = Math.PI / 180;
const clamp = (x, lo, hi) => Math.max(lo, Math.min(x, hi));
const house = [19.7, 26.8, 51, 60];
// Keep the fixed comparison views matched to the December 9 model.
const oldPositions = { A0: [5.5, 5.0853, 24.5], S1: [7.15, 5.0853, 21], S0: [8, 5.0853, 16] };
const archived = new Set([...Object.keys(oldPositions), 'A1', 'D0']);

export function createStudyView(canvas, modelUrl = 'option.glb', folder = '') {
  const tour = fetch('../data/tour.json').then(response => response.json());
  const $ = id => document.getElementById(id);
  let engine, loadedPlan, mode, room, eye, yaw, pitch, zoom, focus;
  let whole = false;
  const pointers = new Map();

  function reset(frame = room.plan) {
    whole = frame === house;
    $('whole').textContent = whole ? 'Room view' : 'Whole house';
    [yaw, pitch] = (mode === 'model' ? (whole ? [24, 55] : [0, 90]) : room.look).map(v => v * rad);
    focus = [...frame];
    zoom = 1;
    draw();
  }

  function cameraScale() {
    const [, , width, height] = focus;
    return Math.max(width / canvas.clientWidth, height / canvas.clientHeight) / zoom;
  }

  // Mark the actual endpoints only in an unrotated plan view. A dimension
  // between two furniture edges is not necessarily a clear walking width.
  function showMeasure(width, height) {
    const line = $('span');
    const span = room.span?.[loadedPlan];
    line.hidden = true;
    if (!span || whole || pitch !== Math.PI / 2 || yaw !== 0) return;
    const project = (x, z) => {
      const point = engine.project([x, 0, z]);
      return [(point.x + 1) * width / 2, (1 - point.y) * height / 2];
    };
    const [x, y] = project(span[0], span[1]);
    const [u, v] = project(span[2], span[3]);
    if (x < 4 || y < 4 || u > width - 4 || v > height - 4) return;
    line.hidden = false;
    line.classList.toggle('vertical', span[0] === span[2]);
    line.firstElementChild.textContent = room.lineLabels?.[loadedPlan] ??
      (loadedPlan === 'original' ? room.before : room.after);
    Object.assign(line.style, { left: x + 'px', top: y + 'px',
      width: Math.max(2, u - x) + 'px', height: Math.max(2, v - y) + 'px' });
  }

  function draw() {
    if (canvas.hidden || !engine || !canvas.clientWidth) return;
    const width = canvas.clientWidth, height = canvas.clientHeight;
    const size = { width, height, pixelRatio: Math.min(devicePixelRatio, 2) };
    const sy = Math.sin(yaw), cy = Math.cos(yaw), sp = Math.sin(pitch), cp = Math.cos(pitch);
    if (mode === 'model') {
      const [x, z] = focus;
      engine.render({ ...size, ortho: { halfHeight: cameraScale() * height / 2 },
        eye: [x + 100 * cp * sy, 2 + 100 * sp, z + 100 * cp * cy], aim: [x, 2, z],
        up: [-sp * sy, cp, -sp * cy] });
      showMeasure(width, height);
    } else {
      const aim = [eye[0] + cp * sy, eye[1] + sp, eye[2] - cp * cy];
      engine.render({ ...size, eye, aim, fovY: 2 * Math.atan(.68 / zoom) });
    }
  }

  // Serialize loads to avoid disposing a model while the decoder is using it.
  // Keep only one GLB resident, including on phones.
  let pending = Promise.resolve();
  function open(nextRoom, nextMode, plan, reframe, current) {
    pending = pending.catch(() => {}).then(async () => {
      const data = await tour;
      if (!current()) return;
      if (nextMode === 'model' && loadedPlan && loadedPlan !== plan) {
        engine.dispose();
        engine = loadedPlan = null;
      }
      if (!engine) {
        engine = createEngine(canvas, {
          footprint: data.footprint, clipY: 3.7, capColor: 0x49463f,
          warm: false, preloadDecoder: false, budget: { max4k: 2, max8k: 0 },
        });
        engine.setBackground(0xedeae2);
        engine.setAdaptation([1.52, 1.52, 1.52], null, true);
      }
      if (nextMode === 'model') {
        engine.setSweepBlend(null);
        engine.setMode('dollhouse');
        engine.setClassOpacity('decor_high', 0);
        if (!loadedPlan) {
          await engine.load(plan === 'option' ? modelUrl : 'original/house.glb');
          loadedPlan = plan;
        }
      } else {
        const id = nextRoom.stop;
        const key = plan + '-' + id;
        const position = oldPositions[id] || data.sweeps.find(stop => stop.id === id).p;
        if (!engine.hasPanorama(key)) {
          const image = new Image();
          const original = archived.has(id) ? 'original/panos/' : '../panos/4k/';
          image.src = (plan === 'option' ? folder + 'panos/' : original) + id + '.webp';
          await image.decode();
          if (!current()) return;
          if (!engine.setPanorama(key, image, '4k', { center: position })) throw Error('Panorama unavailable');
        }
        eye = position;
        engine.setMode('inside');
        engine.setSweepBlend(key);
      }
      if (!current()) return;
      const changed = mode !== nextMode || room !== nextRoom;
      mode = nextMode;
      room = nextRoom;
      if (changed || reframe) reset();
    });
    return pending;
  }

  let frame;
  function invalidate() {
    if (!frame) frame = requestAnimationFrame(() => { frame = 0; draw(); });
  }
  function magnify(factor) {
    zoom = clamp(zoom * factor, mode === 'model' ? .45 : .61, mode === 'model' ? 6 : 2.6);
    invalidate();
  }
  function drag(dx, dy, pan) {
    if (pan && mode === 'model') {
      const scale = cameraScale(), sy = Math.sin(yaw), cy = Math.cos(yaw);
      dy /= Math.sin(pitch);
      focus[0] = clamp(focus[0] - scale * (dx * cy + dy * sy), 0, 39.5);
      focus[1] = clamp(focus[1] - scale * (dy * cy - dx * sy), 0, 54);
    } else {
      yaw -= dx * .006 / (mode === 'model' ? 1 : zoom);
      pitch = mode === 'model' ? clamp(pitch + dy * .006, .39, Math.PI / 2)
        : clamp(pitch + dy * .006 / zoom, -1.52, 1.52);
    }
    invalidate();
  }

  const pinch = () => {
    const [a, b] = pointers.values();
    return Math.max(1, Math.hypot(b.clientX - a.clientX, b.clientY - a.clientY));
  };
  canvas.addEventListener('pointerdown', e => {
    canvas.setPointerCapture(e.pointerId);
    pointers.set(e.pointerId, e);
  });
  canvas.addEventListener('pointermove', e => {
    const prev = pointers.get(e.pointerId);
    if (!prev) return;
    const dist = pointers.size === 2 && pinch();
    pointers.set(e.pointerId, e);
    const dx = e.clientX - prev.clientX, dy = e.clientY - prev.clientY;
    if (dist) {
      magnify(pinch() / dist);
      if (mode === 'model') drag(dx / 2, dy / 2, true);
    } else drag(dx, dy, e.shiftKey || e.buttons === 2);
  });
  canvas.addEventListener('lostpointercapture', e => pointers.delete(e.pointerId));
  canvas.addEventListener('contextmenu', e => e.preventDefault());
  canvas.addEventListener('wheel', e => {
    e.preventDefault();
    magnify(Math.exp(-clamp(e.deltaY * (e.deltaMode ? 14 : 1), -125, 125) * .002));
  }, { passive: false });
  canvas.addEventListener('keydown', e => {
    const dir = { ArrowLeft: [23, 0], ArrowRight: [-23, 0], ArrowUp: [0, 23], ArrowDown: [0, -23] }[e.key];
    if (dir) drag(...dir, e.shiftKey);
    else if (e.key === '0') reset();
    else if (['+', '='].includes(e.key)) magnify(1.2);
    else if (e.key === '-') magnify(1/1.2);
    else return;
    e.preventDefault();
  });
  $('whole').onclick = () => reset(whole ? room.plan : house);
  $('top').onclick = () => { yaw = 0; pitch = Math.PI / 2; draw(); };
  $('plus').onclick = () => magnify(1.25);
  $('minus').onclick = () => magnify(.8);
  $('reset').onclick = () => reset();
  new ResizeObserver(invalidate).observe(canvas);
  return { open, draw };
}

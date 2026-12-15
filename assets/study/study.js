import { rooms as houseRooms } from './rooms.js';
import { rooms as primaryRooms } from './primary/rooms.js';
import { annotatedPlan } from './primary/plan.js';

const $ = selector => document.querySelector(selector);
const choices = $('#choices');
const canvas = $('#view');
const photo = $('#photo');
const status = $('#status');
const help = $('#help');
const query = new URLSearchParams(location.search);
const primary = query.get('study') === 'primary';
const rooms = primary ? primaryRooms : houseRooms;
const folder = primary ? 'primary/' : '';
if (primary) {
  document.title = 'Primary bath · 1095 W McKinley';
  $('.identity span').textContent = 'Primary bath';
  $('.links a[download]').href = 'primary/McKinley-primary-bath.pdf';
  $('footer a').href = 'primary/primary.glb';
  $('footer a').download = 'McKinley-primary-bath.glb';
  $('footer a').textContent = 'Download house with new bath (.glb)';
  $('#alternate').href = './?room=suite';
  $('#alternate').textContent = '← House study';
  choices.setAttribute('aria-label', 'Primary bath views');
}
let room = rooms.find(r => r.id === query.get('room')) || rooms[0];
let plan = query.get('plan') === 'original' ? 'original' : 'option';
let mode = ['pano', 'model'].includes(query.get('view')) ? query.get('view') : 'photo';

for (const item of rooms) {
  const button = document.createElement('button');
  const thumb = new Image();
  thumb.alt = '';
  thumb.src = folder + 'option/' + item.id + '.webp';
  button.append(thumb, item.label);
  button.dataset.room = item.id;
  choices.append(button);
}

function bind(key, change) {
  document.querySelectorAll('[data-' + key + ']').forEach(button => {
    button.addEventListener('click', () => change(button.dataset[key]));
  });
}
bind('room', id => {
  room = rooms.find(r => r.id === id);
  if (primary && ['above', 'plan'].includes(id)) mode = 'photo';
  show(true);
});
bind('plan', value => {
  if (plan === value) return;
  plan = value;
  show(false); // A/B comparison always retains the current camera.
});
bind('mode', value => {
  mode = value;
  show(true);
});

function mark(key, selected) {
  document.querySelectorAll('[data-' + key + ']').forEach(button => {
    const pressed = button.dataset[key] === selected;
    button.setAttribute('aria-pressed', String(pressed));
  });
}

let viewer, sequence = 0;
async function show(reset) {
  const ticket = ++sequence;
  mark('room', room.id);
  mark('plan', plan);
  mark('mode', mode);
  $('h1').textContent = room.title;
  $('#number').textContent = '0' + (rooms.indexOf(room) + 1) + '   /   ' + room.label;
  for (const key of ['detail', 'measure', 'before', 'after', 'note']) $('#' + key).textContent = room[key];
  const url = new URL(location.href);
  url.searchParams.set('room', room.id);
  url.searchParams.set('view', mode);
  url.searchParams.set('plan', plan);
  history.replaceState(null, '', url);
  const label = room.label + ' · ' + (plan === 'option' ? 'New layout' : 'December 9 plan');
  photo.alt = label + ' rendering';
  photo.src = folder + plan + '/' + room.id + '.webp';
  const measured = primary && room.id === 'plan' && mode === 'photo';
  $('#annotations').hidden = !measured;
  const planLink = $('#open-plan');
  planLink.hidden = !primary || (measured && plan === 'original');
  planLink.textContent = measured ? 'Download plan (PNG)' : 'See the measured plan';
  planLink.href = measured ? 'primary/primary-plan.png' : '?study=primary&room=plan&plan=' + plan;
  planLink.toggleAttribute('download', measured);
  $('.scene').classList.toggle('square', primary && mode === 'photo' && ['above','plan'].includes(room.id));
  if (measured) {
    $('#annotations').innerHTML = annotatedPlan(plan);
    photo.alt = label + '. Tub at upper left, shower below it, toilet by the entry and two sinks on the right. '
      + room.measure + ' ' + (plan === 'option' ? room.after : room.before);
  }
  photo.hidden = false;
  canvas.hidden = $('#span').hidden = true;
  $('.actions').hidden = help.hidden = true;
  status.hidden = mode === 'photo';
  if (mode === 'photo') return;
  status.textContent = mode === 'model' ? 'Loading the 3D model…' : 'Loading the panorama…';
  try {
    const { createStudyView } = await import('./viewer.js?v=2026-12-15b');
    if (ticket !== sequence) return;
    if (!viewer) viewer = createStudyView(canvas, primary ? 'primary/primary.glb' : 'option.glb', folder);
    await viewer.open(room, mode, plan, reset, () => ticket === sequence);
    if (ticket !== sequence) return;
    canvas.setAttribute('aria-label', label + (mode === 'model' ? ' 3D plan' : ' panorama'));
    help.textContent = mode === 'model'
      ? 'Drag to turn. Shift-drag or use two fingers to move. Pinch or scroll to zoom.'
      : 'Drag or use the arrow keys to look around. Switch layouts to compare the same angle.';
    $('#whole').hidden = $('#top').hidden = mode !== 'model';
    $('.actions').hidden = help.hidden = canvas.hidden = false;
    viewer.draw();
    photo.hidden = status.hidden = true;
  } catch (error) {
    if (ticket !== sequence) return;
    console.warn('Study view unavailable', error);
    mode = 'photo';
    show(true);
    status.textContent = 'Interactive view unavailable. Showing the room render.';
    status.hidden = false;
  }
}
show(true);

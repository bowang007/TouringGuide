import * as THREE from 'three';
import { GLTFLoader } from 'three/addons/loaders/GLTFLoader.js';
import { DRACOLoader } from 'three/addons/loaders/DRACOLoader.js';

const by=id=>document.getElementById(id),canvas=by('live');
const views={
  center:[137,-24, 'Looking into the open corner','The vanity ends at the cabinet. The toilet faces the shower across 24″ of open floor.','angle'],
  door:[-191,-17,'From the bedroom doorway','You can see the toilet beside the double vanity. The closet has its own bedroom entrance.','bath'],
  shower:[76,-17,'From the shower','There is no divider between the sinks and the toilet. Both sinks moved 18″ toward the toilet.','across'],
  model:[-21,73,'3D cutaway','Drag to rotate. Zoom in on the shower, or choose Top view to check the layout. The closet sits beside the entry.','suite']
};
const rad=Math.PI/180, clamp=THREE.MathUtils.clamp;
const scene=new THREE.Scene();
const panoCam=new THREE.PerspectiveCamera(70,1,.01,200);
const overCam=new THREE.OrthographicCamera(-1,1,1,-1,.05,120);
const sphere=new THREE.Mesh(new THREE.SphereGeometry(30,72,48).scale(-1,1,1), new THREE.MeshBasicMaterial());
sphere.rotation.y=-Math.PI/2;
sphere.visible=false;
scene.add(sphere);
scene.background=new THREE.Color(0xeeeae2);
const textures=new Map();
const target=new THREE.Vector3(5.6,1.9,20.85).multiplyScalar(.3048);
let gl,model,modelPromise,mode,ready=false,yaw,pitch,zoom,ticket=0,raf=0;
function attach(){
  if(gl) return;
  gl=new THREE.WebGLRenderer({canvas,antialias:true,powerPreference:'high-performance'});
  gl.setPixelRatio(Math.min(window.devicePixelRatio,2));
}
function update(){
  raf=0;
  if(!ready||!gl) return;
  const w=canvas.clientWidth,h=canvas.clientHeight;
  if(!w||!h) return;
  gl.setSize(w,h,false);
  const aspect=w/h, cp=Math.cos(pitch),sp=Math.sin(pitch),sy=Math.sin(yaw),cy=Math.cos(yaw);
  if(mode==='model'){
    const a=Math.max(3.03,2.61/aspect)/zoom;
    Object.assign(overCam,{top:a,bottom:-a,left:-a*aspect,right:a*aspect});
    overCam.position.copy(target).add(new THREE.Vector3(cp*sy,sp,cp*cy).multiplyScalar(30));
    overCam.up.set(-sp*sy,cp,-sp*cy);
    overCam.lookAt(target);
    overCam.updateProjectionMatrix();
    gl.render(scene,overCam);
  }else{
    panoCam.aspect=aspect;
    panoCam.fov=clamp(2*Math.atan((aspect<1?.96:.68)/zoom)/rad,28,106);
    panoCam.lookAt(cp*sy,sp,-cp*cy);
    panoCam.updateProjectionMatrix();
    gl.render(scene,panoCam);
  }
}
function redraw(){if(!raf)raf=requestAnimationFrame(update)}
function reset(){
  yaw=views[mode][0]*rad;pitch=views[mode][1]*rad;zoom=1;
  redraw();
}
async function getModel(){
  const draco=new DRACOLoader();
  draco.setDecoderPath('../../vendor/three/examples/jsm/libs/draco/gltf/');
  const loader=new GLTFLoader().setDRACOLoader(draco);
  try{
    const {scene:cut}=await loader.loadAsync('suite.glb');
    cut.traverse(o=>{
      if(!o.isMesh)return;
      if(o.name.startsWith('glass')){
        o.material=new THREE.MeshBasicMaterial({color:0x93c9d6,transparent:true,opacity:.22,side:THREE.DoubleSide,depthWrite:false});
      }else{
        const map=o.material.map;
        if(map)map.anisotropy=4;
        o.material=new THREE.MeshBasicMaterial({map,side:THREE.DoubleSide});
      }
    });
    cut.visible=false;
    scene.add(cut);
    return cut;
  }finally{draco.dispose()}
}
async function select(next,overhead=false){
  const token=++ticket;
  mode=next;ready=false;
  const [,,label,desc,poster]=views[mode];
  by('poster').alt=label+'. '+desc;
  by('poster').src=poster+'.webp';by('poster').hidden=false;
  by('label').textContent=label;by('desc').textContent=desc;
  by('msg').hidden=false;
  by('msg').textContent=mode==='model'?'Loading 3D model…':'Loading 360° view…';
  document.querySelectorAll('[data-mode]').forEach(el=>el.setAttribute('aria-pressed',String(el.dataset.mode===mode)));
  reset();
  if(overhead){pitch=Math.PI/2;yaw=0}
  try{
    attach();
    if(mode==='model'){
      model=await (modelPromise??=getModel());
      if(token!==ticket)return;
      sphere.visible=false;model.visible=true;
    }else{
      if(!textures.has(mode)) textures.set(mode,new THREE.TextureLoader().loadAsync(mode+'360.webp'));
      const image=await textures.get(mode);
      if(token!==ticket)return;
      image.colorSpace=THREE.SRGBColorSpace;
      image.wrapS=THREE.RepeatWrapping;
      sphere.material.map=image;
      sphere.material.needsUpdate=true;
      sphere.visible=true;
      if(model)model.visible=false;
    }
    ready=true;
    update();
    by('poster').hidden=true;by('msg').hidden=true;
    canvas.dataset.view=mode;
  }catch(e){
    if(token!==ticket)return;
    console.error(e);
    modelPromise=null; textures.delete(mode);ready=false;
    by('msg').textContent='Still view · Interactive view unavailable. Try another viewpoint.';
    canvas.dataset.view='still';
  }
}
function turn(x,y){
  const orbit=mode==='model';
  yaw-=x*.0055/Math.sqrt(zoom);
  pitch=clamp(pitch+y*.0055/Math.sqrt(zoom),orbit?.22:-1.5,orbit?Math.PI/2:1.5);
  redraw();
}
function magnify(f){zoom=clamp(zoom*f,mode==='model'?.6:.7,mode==='model'?4.8:3.2);redraw()}
const pointers=new Map();
function span(){const [a,b]=pointers.values();return Math.hypot(a.clientX-b.clientX,a.clientY-b.clientY)}
canvas.onpointerdown=e=>{canvas.setPointerCapture(e.pointerId);pointers.set(e.pointerId,e)};
canvas.onpointermove=e=>{
 const prev=pointers.get(e.pointerId);if(!prev)return;
 const old=pointers.size===2?span():0;
 pointers.set(e.pointerId,e);
 if(old) magnify(span()/old);
 else if(pointers.size===1)turn(e.clientX-prev.clientX,e.clientY-prev.clientY);
};
canvas.onlostpointercapture=e=>pointers.delete(e.pointerId);
canvas.addEventListener('wheel',e=>{e.preventDefault();magnify(Math.exp(-clamp(e.deltaY*(e.deltaMode?14:1),-150,150)*.002))},{passive:false});
canvas.onkeydown=e=>{
 const step={ArrowLeft:[40,0],ArrowRight:[-40,0],ArrowUp:[0,40],ArrowDown:[0,-40]}[e.key];
 if(step) turn(...step);
 else if(e.key==='0') reset();
 else if(['=','+','-'].includes(e.key))magnify(e.key==='-'?.85:1.18);
 else return;
 e.preventDefault();
};
document.querySelectorAll('[data-mode]').forEach(el=>el.onclick=()=>select(el.dataset.mode));
by('reset').onclick=reset;
by('top').onclick=()=>select('model',true);
by('in').onclick=()=>magnify(1.22);
by('out').onclick=()=>magnify(1/1.22);
if(document.fullscreenEnabled){
 by('full').onclick=()=>document.querySelector('.viewer').requestFullscreen();
 by('leave').onclick=()=>document.exitFullscreen();
} else by('full').hidden=true;
new ResizeObserver(redraw).observe(canvas);
const initial=location.hash.slice(1);
select(Object.hasOwn(views,initial)?initial:'shower');

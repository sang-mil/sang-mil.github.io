import * as THREE from './node_modules/three/build/three.module.js';
import {RoomEnvironment} from './node_modules/three/examples/jsm/environments/RoomEnvironment.js';
import {RoundedBoxGeometry} from './node_modules/three/examples/jsm/geometries/RoundedBoxGeometry.js';
export {THREE,RoundedBoxGeometry};
export function setup({bg=0xfbe3c2,fov=30,exposure=1,env=.55}={}){
  const r=new THREE.WebGLRenderer({antialias:true,preserveDrawingBuffer:true});
  r.setSize(1080,1920,false); document.body.style.margin=0; document.body.appendChild(r.domElement);
  r.shadowMap.enabled=true; r.shadowMap.type=THREE.PCFShadowMap;
  r.toneMapping=THREE.NeutralToneMapping; r.toneMappingExposure=exposure;
  const scene=new THREE.Scene(); scene.background=new THREE.Color(bg);
  const pm=new THREE.PMREMGenerator(r); scene.environment=pm.fromScene(new RoomEnvironment(),.04).texture; scene.environmentIntensity=env;
  const cam=new THREE.PerspectiveCamera(fov,1080/1920,.1,200);
  const sun=new THREE.DirectionalLight(0xfff0dd,2.0); sun.position.set(-4,8,6); sun.castShadow=true;
  sun.shadow.mapSize.set(1024,1024); sun.shadow.radius=6; sun.shadow.bias=-.0004; sun.shadow.normalBias=.02;
  Object.assign(sun.shadow.camera,{left:-8,right:8,top:8,bottom:-8,near:1,far:30});
  scene.add(sun); const hemi=new THREE.HemisphereLight(0xffffff,0xd8a070,.5); scene.add(hemi);
  return {r,scene,cam,sun,hemi};
}
export const vinyl=(c,o={})=>new THREE.MeshPhysicalMaterial({color:c,roughness:.42,clearcoat:.6,clearcoatRoughness:.3,...o});
export const clamp=(x,a=0,b=1)=>Math.min(b,Math.max(a,x));
export const ss=(a,b,x)=>{const t=clamp((x-a)/(b-a));return t*t*(3-2*t)};
export const back=u=>{u=clamp(u);const c=1.9;return 1+(c+1)*Math.pow(u-1,3)+c*Math.pow(u-1,2)};
export function mesh(g,m,p,parent){const o=new THREE.Mesh(g,m);o.castShadow=true;o.receiveShadow=true;if(p)o.position.set(...p);if(parent)parent.add(o);return o}

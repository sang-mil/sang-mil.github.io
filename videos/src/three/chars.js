import {THREE,vinyl,mesh,clamp,ss} from './base.js';
const black=vinyl(0x1c1410,{roughness:.12,clearcoat:1,clearcoatRoughness:.05});
const white=new THREE.MeshBasicMaterial({color:0xffffff});
const blush=new THREE.MeshStandardMaterial({color:0xff8d86,roughness:.7,transparent:true,opacity:.85});
// body: lathe from a radius profile, so the face can be placed exactly on its surface
function lathe(prof,n=96){const c=new THREE.SplineCurve(prof.map(p=>new THREE.Vector2(...p)));const pts=c.getPoints(80);pts.forEach(p=>p.x=Math.max(0,p.x));
  const g=new THREE.LatheGeometry(pts,n);return {g,pts}}
function surfaceZ(body,x,y){const ray=new THREE.Raycaster(new THREE.Vector3(x,y,10),new THREE.Vector3(0,0,-1));body.updateMatrixWorld(true);
  const h=ray.intersectObject(body,false)[0];return h?{p:h.point,n:h.face.normal.clone()}:{p:new THREE.Vector3(x,y,.8),n:new THREE.Vector3(0,0,1)}}
function onSurface(body,obj,x,y,lift){const s=surfaceZ(body,x,y);obj.position.copy(s.p).addScaledVector(s.n,lift);obj.quaternion.setFromUnitVectors(new THREE.Vector3(0,0,1),s.n);body.parent.add(obj);return obj}
function face(body,{y,dx,er,my}){
  const eyes=[],happy=[];
  for(const s of[-1,1]){
    const e=new THREE.Group();
    const ball=mesh(new THREE.SphereGeometry(er,40,28),black,null,e);ball.scale.set(1,1.18,.55);ball.castShadow=false;
    const h1=new THREE.Mesh(new THREE.SphereGeometry(er*.34,20,14),white);h1.position.set(-er*.3,er*.42,er*.55);h1.scale.z=.3;e.add(h1);
    const h2=new THREE.Mesh(new THREE.SphereGeometry(er*.15,16,10),white);h2.position.set(er*.34,-er*.35,er*.55);h2.scale.z=.3;e.add(h2);
    onSurface(body,e,s*dx,y,er*.12);eyes.push(e);
    const a=new THREE.Group();const arc=mesh(new THREE.TorusGeometry(er*.85,er*.22,14,32,Math.PI),black,[0,-er*.3,0],a);arc.castShadow=false;
    for(const k of[-1,1])mesh(new THREE.SphereGeometry(er*.22,12,10),black,[k*er*.85,-er*.3,0],a);
    onSurface(body,a,s*dx,y,er*.2);happy.push(a);a.visible=false;
    const c=new THREE.Mesh(new THREE.CircleGeometry(er*.95,32),blush);c.scale.y=.6;onSurface(body,c,s*(dx+er*1.55),y-er*1.55,.022);
  }
  const smile=new THREE.Group();const m=mesh(new THREE.TorusGeometry(er*.6,er*.15,12,28,Math.PI),black,null,smile);m.rotation.z=Math.PI;m.castShadow=false;
  for(const k of[-1,1])mesh(new THREE.SphereGeometry(er*.15,10,8),black,[k*er*.6,0,0],smile);
  onSurface(body,smile,0,my,er*.1);
  const open=new THREE.Group();const sh=new THREE.Shape();sh.absarc(0,0,er*.82,Math.PI,Math.PI*2);sh.closePath();
  const om=new THREE.Mesh(new THREE.ShapeGeometry(sh,32),new THREE.MeshBasicMaterial({color:0x5a1f1c}));open.add(om);
  const tongue=new THREE.Mesh(new THREE.CircleGeometry(er*.42,24),new THREE.MeshBasicMaterial({color:0xf2766e}));tongue.position.set(0,-er*.5,.008);tongue.scale.y=.55;open.add(tongue);
  onSurface(body,open,0,my+er*.18,er*.22);open.visible=false;
  return {eyes,happy,smile,open};
}
function limb(mat,r,len){const g=new THREE.Group();mesh(new THREE.CapsuleGeometry(r,len,8,20),mat,[0,-len/2,0],g);return g}
function base(color,prof,f,{arm,feet=true}={}){
  const root=new THREE.Group(),rig=new THREE.Group();root.add(rig);
  const mat=vinyl(color);const {g}=lathe(prof);const body=mesh(g,mat,null,rig);
  const fc=face(body,f);
  const arms=[-1,1].map(s=>{const a=limb(mat,.13,.32);a.position.set(s*arm[0],arm[1],.05);a.rotation.z=s*.55;rig.add(a);return a});
  if(feet)for(const s of[-1,1]){const ft=mesh(new THREE.SphereGeometry(.27,32,20),mat,[s*.42,.1,.3],root);ft.scale.set(1,.62,1.25)}
  return {root,rig,body,mat,arms,face:fc,
    set({blink=0,joy=0,mouth=0,waveL=0,waveR=0,t=0,squash=0}){
      fc.eyes.forEach(e=>{e.visible=joy<.5;e.scale.y=Math.max(.08,1-blink)});
      fc.happy.forEach(h=>h.visible=joy>=.5);fc.open.visible=mouth>.5;fc.smile.visible=mouth<=.5;
      [waveL,waveR].forEach((w,i)=>{const s=i?1:-1;this.arms[i].rotation.z=s*(.55+w*(1.9+.35*Math.sin(t*11)))});
      rig.scale.set(1+squash*.5,1-squash,1+squash*.5);
    }}
}
export function kong(){ // seed with a sprout
  const c=base(0xffd36b,[[0,.12],[.62,.16],[.98,.45],[1.07,.95],[.95,1.55],[.68,1.98],[.34,2.2],[0,2.25]],{y:1.28,dx:.38,er:.165,my:.95},{arm:[.99,1.02]});
  const sprout=new THREE.Group();sprout.position.y=2.2;c.rig.add(sprout);
  const green=vinyl(0x6cbf4b,{roughness:.5});
  const curve=new THREE.QuadraticBezierCurve3(new THREE.Vector3(0,0,0),new THREE.Vector3(-.04,.28,0),new THREE.Vector3(.08,.46,0));
  mesh(new THREE.TubeGeometry(curve,24,.055,12),green,null,sprout);
  const leafS=new THREE.Shape();leafS.moveTo(0,0);leafS.bezierCurveTo(.14,.3,.5,.34,.66,.06);leafS.bezierCurveTo(.46,-.2,.14,-.2,0,0);
  const lg=new THREE.ExtrudeGeometry(leafS,{depth:.03,bevelEnabled:true,bevelThickness:.035,bevelSize:.035,bevelSegments:4,curveSegments:24});
  const leaves=[-1,1].map(s=>{const l=mesh(lg,green,[.08,.45,0],sprout);l.rotation.y=s<0?Math.PI:0;l.rotation.z=.35;return l});
  const flower=new THREE.Group();flower.position.set(.08,.55,0);sprout.add(flower);
  for(let i=0;i<6;i++){const a=i/6*Math.PI*2;const p=mesh(new THREE.SphereGeometry(.19,24,16),vinyl(0xff9ab0),[Math.cos(a)*.22,Math.sin(a)*.22,0],flower);p.scale.set(1,1,.45)}
  mesh(new THREE.SphereGeometry(.14,24,16),vinyl(0xffd84d),[0,0,.08],flower);flower.scale.setScalar(.001);
  c.sprout=sprout;c.leaves=leaves;c.flower=flower;return c}
export function tok(){ // water drop
  const c=base(0x6cc4f2,[[0,.12],[.6,.17],[.93,.5],[.95,.92],[.75,1.38],[.44,1.78],[.18,2.12],[.04,2.32],[0,2.34]],{y:1.0,dx:.32,er:.15,my:.7},{arm:[.88,.82]});
  c.mat.roughness=.16;c.mat.clearcoat=1;return c}
export function mong(){ // little cloud
  const c=base(0xf7f6ff,[[0,.2],[.66,.25],[.92,.6],[.94,1.05],[.78,1.5],[.45,1.8],[0,1.9]],{y:1.08,dx:.33,er:.15,my:.77},{arm:[.93,.85],feet:false});
  for(const[x,y,z,r]of[[-.82,.72,-.1,.52],[.82,.72,-.1,.52],[-.66,1.45,-.12,.46],[.66,1.45,-.12,.46],[0,1.82,-.1,.56],[-.35,.5,-.55,.55],[.4,.55,-.55,.55],[0,1.1,-.6,.8]])
    mesh(new THREE.SphereGeometry(r,48,32),c.mat,[x,y,z],c.rig);
  return c}

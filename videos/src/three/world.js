import {THREE,RoundedBoxGeometry,setup,vinyl,mesh,ss,back,clamp} from './base.js';
import {kong,tok,mong} from './chars.js';
const style=new URLSearchParams(location.search).get('s');
const h=(i,k=0)=>{const x=Math.sin(i*127.1+k*311.7)*43758.5;return x-Math.floor(x)};
const std=(c,o={})=>new THREE.MeshStandardMaterial({color:c,roughness:.8,...o});
let update;
const cfg={voxel:{bg:0xaedcf5,env:.35},brick:{bg:0x2f6fd0,env:.6},clay:{bg:0xf3d9c4,env:.3},popup:{bg:0x5a4a6a,env:.3}}[style];
const S=setup(cfg);const {r,scene,cam,sun,hemi}=S;
const ground=(c,y=0)=>{const f=mesh(new THREE.PlaneGeometry(200,200),std(c),[0,y,0],scene);f.rotation.x=-Math.PI/2;f.castShadow=false;return f};
const orbit=(t,dist,hgt,ty,a0,sp)=>{const a=a0+t*sp;cam.position.set(Math.sin(a)*dist,hgt,Math.cos(a)*dist);cam.lookAt(0,ty,0)};
if(style==='voxel'){
  const N=24,cells=[];const col={g:0x6fbf4a,d:0x8a5a38,s:0x9aa0a8,w:0x4ab0e0,sand:0xe8d18c,snow:0xf8fbff,wood:0x7a5030,leaf:0x3f9a4a,pink:0xf29ab5,roof:0xd9534a,wall:0xf6ead0,win:0xffd66b};
  const put=(x,y,z,c)=>cells.push([x,y,z,c]);
  const H=(x,z)=>{const m=7*Math.exp(-((x+5)**2+(z+5)**2)/18)+3*Math.exp(-((x-6)**2+(z+6)**2)/10);return Math.floor(m)};
  const pond=(x,z)=>(x-4)**2+(z-4)**2<11, beach=(x,z)=>(x-4)**2+(z-4)**2<20;
  for(let x=-11;x<=11;x++)for(let z=-11;z<=11;z++){const R=Math.hypot(x,z);if(R>11.3)continue;const ht=H(x,z);
    const depth=Math.floor((11.5-R)*.75+h(x*31+z,2)*2);for(let y=-depth;y<0;y++)if(R>9||y===-depth||y===-1)put(x,y,z,y<-3?col.s:col.d);
    if(pond(x,z))put(x,0,z,col.w);else for(let y=0;y<=ht;y++)if(y>=ht-1)put(x,y,z,ht>=5&&y===ht?col.snow:ht>=4?col.s:beach(x,z)?col.sand:col.g)}
  const tree=(x,z,c)=>{const b=H(x,z);for(let y=1;y<=3;y++)put(x,b+y,z,col.wood);for(let dx=-1;dx<=1;dx++)for(let dz=-1;dz<=1;dz++)for(let dy=3;dy<=4;dy++)put(x+dx,b+dy,z+dz,c);put(x,b+5,z,c)};
  [[-8,2],[-7,7],[7,-1],[1,-8],[9,3]].forEach((p,i)=>tree(...p,i%2?col.pink:col.leaf));
  for(let x=-3;x<=0;x++)for(let z=3;z<=5;z++)for(let y=1;y<=3;y++)put(x,y,z,(z===5&&y===2&&(x===-3||x===0))?col.win:(z===5&&x===-2&&y<3)?col.wood:col.wall);
  for(let l=0;l<3;l++)for(let x=-4+l;x<=1-l;x++)for(let z=2+l;z<=6-l;z++)put(x,4+l,z,col.roof);
  const geo=new RoundedBoxGeometry(.98,.98,.98,2,.06);const mat=new THREE.MeshStandardMaterial({roughness:.75});
  const im=new THREE.InstancedMesh(geo,mat,cells.length);im.castShadow=im.receiveShadow=true;im.frustumCulled=false;scene.add(im);
  const c=new THREE.Color();cells.forEach(([x,y,z,k],i)=>{c.setHex(k).multiplyScalar(.9+h(i,5)*.18);im.setColorAt(i,c)});
  Object.assign(sun.shadow.camera,{left:-18,right:18,top:18,bottom:-18,far:80});sun.position.set(-14,26,18);sun.shadow.mapSize.set(1024,1024);
  const M=new THREE.Matrix4();
  update=t=>{cells.forEach(([x,y,z],i)=>{const d=.2+(y+9)*.22+Math.hypot(x,z)*.035+h(i,1)*.15;const u=clamp((t-d)/.45);
      M.makeTranslation(x,u>0?y+(1-back(u))*-0+ (1-u)*(1-u)*14:-999,z);im.setMatrixAt(i,M)});im.instanceMatrix.needsUpdate=true;
    orbit(t,77,44,1.5,.75,-.11)};
}
if(style==='brick'){
  ground(0x3f8f4a,-.02);
  const studs=new THREE.InstancedMesh(new THREE.CylinderGeometry(.3,.3,.18,20),vinyl(0x3f8f4a,{roughness:.3}),900);let n=0;const M=new THREE.Matrix4();
  for(let x=-15;x<15;x++)for(let z=-15;z<15;z++){M.makeTranslation(x+.5,.07,z+.5);studs.setMatrixAt(n++,M)}studs.receiveShadow=true;scene.add(studs);
  const list=[];const brick=(x,y,z,w,d,c)=>{const g=new THREE.Group();const m=vinyl(c,{roughness:.28,clearcoat:.8});
    mesh(new RoundedBoxGeometry(w-.04,1.16,d-.04,3,.07),m,[0,.6,0],g);
    for(let i=0;i<w;i++)for(let j=0;j<d;j++)mesh(new THREE.CylinderGeometry(.3,.3,.2,24),m,[i-w/2+.5,1.27,j-d/2+.5],g);
    g.userData={p:[x+w/2,y*1.2,z+d/2]};scene.add(g);list.push(g)};
  // lighthouse tower of stacked bricks, then a house
  for(let y=0;y<9;y++){const c=(y%4<2)?0xe0382e:0xf4f4ee;const o=y%2;
    if(o){brick(-3,y,-2,2,4,c);brick(-1,y,-2,2,4,c)}else{brick(-3,y,-2,4,2,c);brick(-3,y,0,4,2,c)}}
  brick(-3,9,-2,4,4,0x2b2d33);brick(-2,10,-1,2,2,0xffd21f);brick(-2,11,-1,2,2,0xffd21f);brick(-3,12,-2,4,4,0xe0382e);brick(-2,13,-1,2,2,0xe0382e);
  for(let y=0;y<3;y++){brick(2,y,1,4,2,0xffb51f);brick(2,y,3,4,2,0xffb51f)}
  brick(2,3,1,4,4,0x1f63c8);brick(3,4,2,2,2,0x1f63c8);
  [[-7,3],[5,-5],[-6,-6]].forEach(([x,z])=>{brick(x,0,z,1,1,0x7a4a28);brick(x-1,1,z-1,3,3,0x1f8a42);brick(x-1,2,z-1,3,3,0x27a04e);brick(x,3,z,1,1,0x27a04e)});
  Object.assign(sun.shadow.camera,{left:-16,right:16,top:20,bottom:-12,far:70});sun.position.set(-12,22,16);sun.shadow.mapSize.set(1024,1024);
  update=t=>{list.forEach((g,i)=>{const d=.3+i*(7/list.length);const u=clamp((t-d)/.32);g.visible=u>0;const [x,y,z]=g.userData.p;
      g.position.set(x,y+(1-u*u)*7+(u>=1?Math.max(0,.12*Math.sin((t-d-.32)*30)*Math.exp(-(t-d-.32)*14)):0),z)});
    orbit(t,58,30,7,.55,-.085)};
}
if(style==='clay'){
  // hand-moulded look: lumpy geometry that "boils" at 8 fps, as stop motion does
  const clay=c=>std(c,{roughness:.95});
  const lump=(geo,seed,amt)=>{const g=geo.clone(),p=g.attributes.position,v=new THREE.Vector3();for(let i=0;i<p.count;i++){v.fromBufferAttribute(p,i);
    const k=1+amt*(Math.sin(v.x*7+seed)*Math.sin(v.y*8+seed*2)*Math.sin(v.z*6+seed*3)+.5*Math.sin(v.x*17+seed)*Math.sin(v.y*19)*Math.sin(v.z*15));p.setXYZ(i,v.x*k,v.y*k,v.z*k)}g.computeVertexNormals();return g};
  const boil=[];const ball=(rad,c,pos,sc,parent=scene)=>{const base=new THREE.SphereGeometry(rad,64,48);const vs=[0,1,2].map(k=>lump(base,k*2.1+pos[0],.035));const m=mesh(vs[0],clay(c),pos,parent);if(sc)m.scale.set(...sc);boil.push([m,vs]);return m};
  ground(0x9fc46a);ball(5,0x8ab85a,[-5,-3.6,-6],[1.3,1,1]);ball(6,0x78a850,[5,-4.6,-8],[1.2,1,1]);
  const sunb=ball(1.1,0xffb338,[1.8,6.2,-6]);
  const pot=mesh(lump(new THREE.CylinderGeometry(1.15,.85,1.5,48,12),2,.03),clay(0xd1704a),[0,.76,0],scene);
  ball(1.2,0xc25f3c,[0,1.5,0],[1,.2,1]);ball(1.0,0x5a3826,[0,1.62,0],[1,.22,1]);
  const stem=new THREE.Group();stem.position.set(0,1.7,0);scene.add(stem);
  const segs=[...Array(12)].map((_,i)=>ball(.19,0x4f9a3c,[Math.sin(i*.45)*.18,i*.26,0],null,stem));
  const leaves=[[-1,.9],[1,1.7]].map(([s,y])=>{const g=new THREE.Group();g.position.set(0,y,0);stem.add(g);ball(.62,0x66b347,[s*.68,.1,0],[1.25,.3,.7],g).rotation.z=s*.35;return g});
  const fl=new THREE.Group();fl.position.set(.1,3.15,.15);stem.add(fl);
  const petals=[...Array(8)].map((_,i)=>{const a=i/8*Math.PI*2;const m=ball(.55,0xf27d98,[Math.cos(a)*.78,Math.sin(a)*.78,0],[1,.62,.38],fl);m.rotation.z=a;return m});
  ball(.55,0xffd04a,[0,0,.18],[1,1,.6],fl);
  const bee=new THREE.Group();scene.add(bee);ball(.36,0xffc928,[0,0,0],[1.35,1,1],bee);[-.12,.18].forEach(x=>{const b=mesh(new THREE.TorusGeometry(.33,.07,12,32),clay(0x2b211c),[x,0,0],bee);b.rotation.y=Math.PI/2});
  ball(.07,0x1c1410,[.48,.08,.2],null,bee);const wings=[-1,1].map(s=>ball(.24,0xf4fbff,[-.05,.42,s*.18],[1,.5,.7],bee));
  update=t=>{const q=Math.floor(t*12)/12;boil.forEach(([m,vs],i)=>m.geometry=vs[(Math.floor(q*7)+i)%3]);
    segs.forEach((s,i)=>s.visible=q>1+i*.22);leaves.forEach((l,i)=>{l.scale.setScalar(Math.max(.001,back((q-2.1-i*.9)/.7)));l.rotation.z=Math.sin(q*2+i)*.05});
    fl.visible=q>4.3;fl.scale.setScalar(Math.max(.001,back((q-4.3)/1)));petals.forEach((p,i)=>p.visible=q>4.3+i*.1);
    const a=q*1.7;bee.visible=q>6;const k=ss(6,8,q);bee.position.set((1-k)*-7+k*Math.cos(a)*2.0,4.4+Math.sin(q*3)*.35,k*Math.sin(a)*1.5+.4);bee.rotation.y=k*(-a-Math.PI/2);
    wings.forEach(w=>w.position.y=.42+(Math.floor(q*12)%2)*.1);sunb.position.y=3.5+ss(0,5,q)*3;
    cam.position.set(Math.sin(q*.12-.6)*3,5.2,19.5-ss(0,11,q)*2);cam.lookAt(0,3.4,0)};
}
if(style==='popup'){
  const paper=(c)=>std(c,{roughness:1,side:THREE.DoubleSide});
  const page=mesh(new THREE.BoxGeometry(9,.25,8),paper(0xf6eedc),[0,-.13,0],scene);
  mesh(new THREE.BoxGeometry(9.4,.18,8.4),paper(0x9c3f3a),[0,-.34,0],scene);mesh(new THREE.BoxGeometry(.06,.02,8),paper(0xd8ccb4),[0,.005,0],scene);
  ground(0x4a3b55,-.45);
  const cut=(pts,c,x,z,delay,ry=0)=>{const s=new THREE.Shape();s.moveTo(...pts[0]);pts.slice(1).forEach(p=>s.lineTo(...p));
    const hinge=new THREE.Group();hinge.position.set(x,.01,z);hinge.rotation.y=ry;const m=mesh(new THREE.ExtrudeGeometry(s,{depth:.05,bevelEnabled:false}),paper(c),null,hinge);
    scene.add(hinge);hinge.userData={delay,m};return hinge};
  const list=[];const ridge=(w,hs)=>[[-w/2,0],...hs.map((v,i)=>[-w/2+(i+.5)*w/hs.length,v]),[w/2,0]];
  list.push(cut(ridge(8.4,[2.4,4.2,2.8,5.0,3.0,3.9]),0x7f8fc4,0,-3.4,.5));
  list.push(cut(ridge(8.6,[2.6,1.7,2.0,1.5,2.9,2.2]),0x5f9f86,0,-2.4,1.0));
  list.push(cut([[-1.2,0],[-1.2,2.2],[-1.5,2.2],[0,3.5],[1.5,2.2],[1.2,2.2],[1.2,0]],0xf2c46a,-.4,-1,1.8));
  list.push(cut([[-.9,2.25],[0,3.1],[.9,2.25]],0xd9604c,-.4,-.93,2.3));
  [[-.95,.0],[.35,.0]].forEach(([dx])=>list.push(cut([[0,.9],[0,1.6],[.55,1.6],[.55,.9]],0x5a3a55,-.4+dx,-.92,2.7)));
  list.push(cut([[-.3,0],[-.3,.75],[0,.95],[.3,.75],[.3,0]],0x7a4a32,-.4,-.9,2.9));
  const pine=(x,z,s,d,c)=>list.push(cut([[-.1,0],[-.1,.5],[-.8,.5],[-.3,1.3],[-.62,1.3],[0,2.4],[.62,1.3],[.3,1.3],[.8,.5],[.1,.5],[.1,0]].map(([a,b])=>[a*s,b*s]),c,x,z,d));
  pine(-3,-.6,1.15,3.2,0x2f6f55);pine(-2.2,.5,.8,3.5,0x45895f);pine(2.6,-.9,1.3,3.4,0x2f6f55);pine(3.4,.4,.85,3.7,0x45895f);pine(1.8,.3,.7,3.9,0x57a06c);
  list.push(cut(ridge(8.6,[.5,.8,.35,.3,.35,.7,.5]),0x8ec07c,0,2.3,4.2));
  const moon=mesh(new THREE.CircleGeometry(.8,48),new THREE.MeshStandardMaterial({color:0xfff0b8,emissive:0xffd96a,emissiveIntensity:.7,side:2}),[1.7,6.0,-3.6],scene);
  const thread=mesh(new THREE.CylinderGeometry(.012,.012,9),paper(0xddd0c0),[1.7,11.6,-3.6],scene);
  const stars=[...Array(14)].map((_,i)=>{const s=mesh(new THREE.OctahedronGeometry(.12+h(i)*.08),new THREE.MeshStandardMaterial({color:0xfff6d0,emissive:0xffe9a0,emissiveIntensity:.8}),[(h(i,1)-.5)*9,3.9+h(i,2)*2.4,-4+h(i,3)],scene);return s});
  const lamp=new THREE.PointLight(0xffb45a,0,7,1.5);lamp.position.set(-.4,1.3,.2);scene.add(lamp);
  Object.assign(sun.shadow.camera,{left:-9,right:9,top:11,bottom:-7,far:40});sun.position.set(-5,11,8);sun.shadow.mapSize.set(1024,1024);
  update=t=>{list.forEach(g=>{const u=clamp((t-g.userData.delay)/.9);g.visible=u>0;g.rotation.x=-Math.PI/2*(1-back(u*.999))});
    const d=ss(6,8.5,t);sun.intensity=2.2-1.5*d;hemi.intensity=.55-.3*d;lamp.intensity=14*d;scene.background.setHex(0x8a6a8a).lerp(new THREE.Color(0x141432),d);
    moon.position.y=thread.visible?3.8+ss(5,8,t)*2.0:0;thread.position.y=moon.position.y+5.3;stars.forEach((s,i)=>{s.scale.setScalar(Math.max(.001,back((t-7-i*.12)/.4)));s.rotation.y=t*2+i});
    const a=Math.sin(t*.28-1)*.38,dist=32-ss(0,11,t)*3;cam.position.set(Math.sin(a)*dist,11,Math.cos(a)*dist);cam.lookAt(0,2.6,0)};
}
window.renderAt=t=>{update(t);r.render(scene,cam);return r.domElement.toDataURL('image/jpeg',.92)};
window.ready=true;

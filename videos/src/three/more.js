import {THREE,RoundedBoxGeometry,setup,vinyl,mesh,ss,back,clamp} from './base.js';
const style=new URLSearchParams(location.search).get('s');
const h=(i,k=0)=>{const x=Math.sin(i*127.1+k*311.7)*43758.5;return x-Math.floor(x)};
const std=(c,o={})=>new THREE.MeshStandardMaterial({color:c,roughness:.8,...o});
const basic=(c,o={})=>new THREE.MeshBasicMaterial({color:c,...o});
const cfg={iso:{bg:0xbfe3f0,env:.45},holo:{bg:0x070b1c,env:.2},diorama:{bg:0x1b2a4a,env:.3},owl:{bg:0xe9dcc6,env:.45}}[style];
const {r,scene,cam,sun,hemi}=setup(cfg);
const rbox=(w,hh,d,rad,m,p,par=scene)=>mesh(new RoundedBoxGeometry(w,hh,d,3,rad),m,p,par);
const grp=(p,par=scene)=>{const g=new THREE.Group();if(p)g.position.set(...p);par.add(g);return g};
let update,camera=cam;
if(style==='iso'){
  const oc=new THREE.OrthographicCamera(-9,9,16,-16,.1,200);camera=oc;
  Object.assign(sun.shadow.camera,{left:-12,right:12,top:12,bottom:-12,far:60});sun.position.set(-9,16,7);
  rbox(12,1,12,.25,std(0x8fcf6a),[0,-.5,0]);rbox(11.6,1,11.6,.2,std(0x9a6b45),[0,-1.4,0]);
  const road=std(0x4a5060);rbox(12,.06,1.8,.02,road,[0,.02,1]);rbox(1.8,.06,12,.02,road,[-1,.03,0]);
  for(let i=-5;i<=5;i++){rbox(.5,.02,.1,.01,basic(0xffffff),[i*1.1,.07,1]);rbox(.1,.02,.5,.01,basic(0xffffff),[-1,.07,i*1.1])}
  const winM=[];const items=[];
  const building=(x,z,w,ht,d,c,roof,t0)=>{const g=grp([x,0,z]);rbox(w,ht,d,.12,std(c),[0,ht/2,0],g);rbox(w+.2,.25,d+.2,.08,std(roof),[0,ht+.12,0],g);
    rbox(w*.4,.35,d*.4,.08,std(0xd9dde4),[0,ht+.4,0],g);
    for(let y=.7;y<ht-.3;y+=.75)for(let k=-1;k<=1;k++){for(const s of[0,1]){const m=std(0x6fb4d8,{roughness:.25,emissive:0xffc95c,emissiveIntensity:0});winM.push([m,h(winM.length)]);
      const o=s?rbox(.04,.42,d*.2,.01,m,[w/2+.01,y,k*d*.3],g):rbox(w*.2,.42,.04,.01,m,[k*w*.3,y,d/2+.01],g)}}
    items.push([g,t0])};
  building(-3.9,-3.3,2.6,5.2,2.6,0xf2b680,0xc46a4a,.6);building(2.2,-3.6,2.4,3.6,2.4,0xf4ead6,0x5a7fb8,1.2);building(4.4,-1.2,1.8,2.2,1.8,0xf29ab0,0x8a4a6a,1.8);
  building(-4,3.9,2.4,2.0,2.2,0xf9d65c,0xd9534a,2.4);
  const tree=(x,z,s,t0)=>{const g=grp([x,0,z]);mesh(new THREE.CylinderGeometry(.1,.13,.6,8),std(0x7a5030),[0,.3,0],g);
    mesh(new THREE.IcosahedronGeometry(.55*s,1),std(0x3f9a4a,{flatShading:true}),[0,.6+.45*s,0],g);items.push([g,t0])};
  [[1.2,3.2],[2.4,4.4],[3.9,3.4],[4.8,4.8],[1.4,-1],[-2.8,-.8],[-5,-.8],[-2.6,5.2],[5,-4.6],[.6,-5]].forEach(([x,z],i)=>tree(x,z,.8+h(i)*.5,2.8+i*.18));
  const pond=mesh(new THREE.CylinderGeometry(1.2,1.2,.1,28),std(0x4ab8e0,{roughness:.2}),[3.2,.05,3.9],scene);pond.scale.set(1,1,.6);pond.visible=false;
  const cars=[0xd9534a,0x3a6ee0,0xffffff].map((c,i)=>{const g=grp();rbox(.9,.32,.5,.1,vinyl(c),[0,.3,0],g);rbox(.45,.26,.46,.1,vinyl(0x2b3a55),[-.05,.55,0],g);
    for(const x of[-.28,.28])for(const z of[-.25,.25]){const wl=mesh(new THREE.CylinderGeometry(.12,.12,.1,12),std(0x222222),[x,.14,z],g);wl.rotation.x=Math.PI/2}return g});
  const day=new THREE.Color(0xbfe3f0),dusk=new THREE.Color(0xf3b48a),night=new THREE.Color(0x1c2448);
  update=t=>{items.forEach(([g,t0])=>{const s=Math.max(.001,back((t-t0)/.7));g.scale.set(Math.min(1,s*1.2),s,Math.min(1,s*1.2));g.visible=t>t0});
    cars.forEach((c,i)=>{const u=((t*.14+i*.37)%1)*13-6.5;c.visible=t>3.2;if(i<2){c.position.set(i?-u:u,0,i?.6:1.45);c.rotation.y=i?Math.PI:0}else{c.position.set(-.55,0,-u);c.rotation.y=Math.PI/2}});
    const e=ss(6,8,t),n=ss(7.6,9,t);scene.background.copy(day).lerp(dusk,e).lerp(night,n);
    sun.intensity=2-1.6*n;sun.color.set(0xfff0dd).lerp(new THREE.Color(0xff9a5a),e*(1-n));hemi.intensity=.5-.3*n;scene.environmentIntensity=.45-.3*n;
    winM.forEach(([m,k])=>{m.emissiveIntensity=t>8+k*2.5?1.3:0});
    const a=Math.PI/4+.25*Math.sin(t*.22-1);oc.position.set(Math.sin(a)*30,26,Math.cos(a)*30);oc.lookAt(0,2.6,0);oc.zoom=1-.06*ss(0,12,t)+.06;oc.updateProjectionMatrix()};
}else if(style==='holo'){
  const glowTex=(()=>{const c=document.createElement('canvas');c.width=c.height=128;const x=c.getContext('2d');const g=x.createRadialGradient(64,64,0,64,64,64);g.addColorStop(0,'rgba(255,255,255,1)');g.addColorStop(.3,'rgba(255,255,255,.35)');g.addColorStop(1,'rgba(255,255,255,0)');x.fillStyle=g;x.fillRect(0,0,128,128);return new THREE.CanvasTexture(c)})();
  const glow=(c,s,p,par=scene,o=1)=>{const sp=new THREE.Sprite(new THREE.SpriteMaterial({map:glowTex,color:c,transparent:true,blending:THREE.AdditiveBlending,depthWrite:false,opacity:o}));sp.scale.set(s,s,1);sp.position.set(...p);par.add(sp);return sp};
  const label=(text,c,p)=>{const cv=document.createElement('canvas');cv.width=512;cv.height=128;const x=cv.getContext('2d');x.font='bold 64px "Noto Sans CJK KR",sans-serif';x.textAlign='center';x.textBaseline='middle';x.shadowColor=c;x.shadowBlur=18;x.fillStyle='#fff';x.fillText(text,256,64);
    const tx=new THREE.CanvasTexture(cv);tx.colorSpace=THREE.SRGBColorSpace;const sp=new THREE.Sprite(new THREE.SpriteMaterial({map:tx,transparent:true,depthTest:false,toneMapped:false}));sp.scale.set(4,1,1);sp.position.set(...p);scene.add(sp);return sp};
  const nodes=[['브라우저',0x45d9ff,'#45d9ff',7.2],['CDN',0x9d7bff,'#9d7bff',3.2],['서버',0xff6ba8,'#ff6ba8',-.8],['데이터베이스',0xffc34d,'#ffc34d',-4.8]].map(([n,c,cs,y],i)=>{
    const g=grp([0,y,0]);const geo=[new THREE.BoxGeometry(2.6,1.6,.2),new THREE.OctahedronGeometry(1.2),new THREE.BoxGeometry(1.8,1.6,1.8),new THREE.CylinderGeometry(1.1,1.1,1.6,24)][i];
    const fill=new THREE.Mesh(geo,basic(c,{transparent:true,opacity:.18,depthWrite:false}));g.add(fill);
    const wire=new THREE.LineSegments(new THREE.EdgesGeometry(geo,20),new THREE.LineBasicMaterial({color:c}));g.add(wire);
    if(i===3)for(const yy of[-.27,.27]){const ring=new THREE.Mesh(new THREE.TorusGeometry(1.1,.025,6,48),basic(c));ring.rotation.x=Math.PI/2;ring.position.y=yy;g.add(ring)}
    const base=new THREE.Mesh(new THREE.RingGeometry(1.7,1.78,64),basic(c,{side:THREE.DoubleSide,transparent:true,opacity:.7}));base.rotation.x=-Math.PI/2;base.position.y=-1.15;g.add(base);
    const gl=glow(c,5,[0,0,0],g,.3);const lb=label(n,cs,[0,y+1.75,0]);return {g,gl,lb,y}});
  for(let i=0;i<3;i++){const ln=new THREE.Line(new THREE.BufferGeometry().setFromPoints([new THREE.Vector3(0,nodes[i].y-1.1,0),new THREE.Vector3(0,nodes[i+1].y+1,0)]),new THREE.LineBasicMaterial({color:0x2c4a80}));scene.add(ln)}
  for(let i=0;i<260;i++)glow(0x5f7fd0,.05+h(i)*.12,[(h(i,1)-.5)*22,(h(i,2)-.5)*30,-6-h(i,3)*12],scene,.6);
  const gridm=new THREE.GridHelper(40,40,0x1d3b7a,0x122452);gridm.position.y=-7.2;scene.add(gridm);
  const pk=[...Array(9)].map((_,i)=>[glow(0xffffff,.9,[0,0,0]),glow(0x45d9ff,1.8,[0,0,0],scene,.7)]);
  const at=[1,2.4,4,5.6];
  update=t=>{nodes.forEach((n,i)=>{const s=Math.max(.001,back((t-.3-i*.3)/.6));n.g.scale.setScalar(s);n.lb.material.opacity=ss(.5+i*.3,1+i*.3,t);n.g.rotation.y=i===0?Math.sin(t*.8)*.35:t*.5+i;
      const hit=Math.max(0,1-Math.abs(t-at[i]-1)/.5)+Math.max(0,1-Math.abs(t-(11.2-i*1.4))/.5);n.gl.material.opacity=.25+.6*hit});
    const Y=[7.2,3.2,-.8,-4.8];
    pk.forEach((p,i)=>{let y,vis=true,c;const u=t-2-i*.07;
      if(u<0)vis=false;else if(u<4.8){const k=Math.min(2.999,u/1.6),j=Math.floor(k),f=ss(0,1,k-j);y=Y[j]+(Y[j+1]-Y[j])*f;c=0x45d9ff}
      else{const w=t-7-i*.07;if(w<0){y=Y[3];vis=true;c=0xffc34d}else{const k=Math.min(3,w/1.4),j=Math.min(2,Math.floor(k)),f=ss(0,1,k-j);y=Y[3-j]+(Y[2-j]-Y[3-j])*f;c=0x6dffa0;if(k>=3)vis=false}}
      p.forEach((s,q)=>{s.visible=vis;s.position.set(Math.sin(t*9+i)*.12,y,.2);s.material.opacity=(1-i/11)*(q?0.7:1)});if(vis)p[1].material.color.set(c)});
    const a=Math.sin(t*.25-.8)*.45;cam.position.set(Math.sin(a)*40,5.5,Math.cos(a)*40);cam.lookAt(0,2.1,0)};
}else if(style==='diorama'){
  Object.assign(sun.shadow.camera,{left:-9,right:9,top:12,bottom:-12,far:50});sun.position.set(-3,8,10);sun.intensity=1.6;
  const flat=(shape,c,z,par=scene)=>{const g=new THREE.ExtrudeGeometry(shape,{depth:.08,bevelEnabled:false,curveSegments:32});return mesh(g,std(c,{roughness:.95}),[0,0,z],par)};
  const hill=(base,amp,freq,ph)=>{const s=new THREE.Shape();s.moveTo(-9,-12);for(let x=-9;x<=9.01;x+=.25)s.lineTo(x,base+Math.sin(x*freq+ph)*amp+Math.sin(x*freq*2.7+ph*2)*amp*.35);s.lineTo(9,-12);return s};
  const pine=(x,y,w,ht)=>{const s=new THREE.Shape();s.moveTo(x,y+ht);for(let i=1;i<=3;i++){const yy=y+ht-ht*.28*i,ww=w*(.35+.22*i);s.lineTo(x+ww,yy);s.lineTo(x+ww*.45,yy+.05)}s.lineTo(x+.09,y+ht*.14);s.lineTo(x+.09,y);s.lineTo(x-.09,y);s.lineTo(x-.09,y+ht*.14);
    for(let i=3;i>=1;i--){const yy=y+ht-ht*.28*i,ww=w*(.35+.22*i);s.lineTo(x-ww*.45,yy+.05);s.lineTo(x-ww,yy)}return s};
  const moon=new THREE.Mesh(new THREE.CircleGeometry(1.25,48),basic(0xfff0c0,{toneMapped:false}));moon.position.set(1.6,3.6,-9);scene.add(moon);
  for(let i=0;i<80;i++){const s=new THREE.Mesh(new THREE.CircleGeometry(.02+h(i)*.04,8),basic(0xfff6dd));s.position.set((h(i,1)-.5)*18,h(i,2)*10-1,-10);scene.add(s)}
  const layers=[[-7,.2,0x3d5585,.9,.5,1,0x35496f,0],[-5,-1.2,0x2f6b7a,.8,.7,3,0x255866,6],[-3,-2.6,0x24584f,.6,.9,5,0x1b463d,7],[-1,-4.2,0x17382f,.5,.8,2,0x102a22,5]];
  layers.forEach(([z,base,c,amp,f,ph,tc,n],i)=>{const g=grp();flat(hill(base,amp,f,ph),c,z,g);for(let k=0;k<n;k++){const x=(h(k,i)-.5)*11;flat(pine(x,base+Math.sin(x*f+ph)*amp-.5,.55+h(k,i+9)*.25,1.6+h(k,i+4)*1.2),tc,z+.12,g)}g.userData.d=i});
  const cabin=grp([-.9,-2.55,-1.8]);rbox(1.5,1,.3,.04,std(0x8a5a3a),[0,.5,0],cabin);const roof=new THREE.Shape();roof.moveTo(-1,1);roof.lineTo(0,1.75);roof.lineTo(1,1);flat(roof,0xb8493a,.1,cabin);
  const win=basic(0xffd27a,{toneMapped:false});rbox(.34,.34,.04,.01,win,[-.35,.55,.17],cabin);rbox(.34,.34,.04,.01,win,[.35,.55,.17],cabin);
  const lamp=new THREE.PointLight(0xffb45a,0,6,1.5);lamp.position.set(-.9,-2,-1);scene.add(lamp);
  const frame=new THREE.Shape();frame.moveTo(-9,-14);frame.lineTo(9,-14);frame.lineTo(9,14);frame.lineTo(-9,14);
  const hole=new THREE.Path();hole.moveTo(-3.3,-5.4);hole.lineTo(3.3,-5.4);hole.lineTo(3.3,2.6);hole.absarc(0,2.6,3.3,0,Math.PI,false);hole.lineTo(-3.3,-5.4);frame.holes.push(hole);
  flat(frame,0x3a2620,1.4);rbox(7.6,.35,.8,.08,std(0x54352a),[0,-5.55,1.8]);
  const pot=grp([2.1,-5.35,2]);mesh(new THREE.CylinderGeometry(.34,.25,.55,20),std(0xc8714a),[0,.28,0],pot);for(let i=0;i<7;i++){const l=mesh(new THREE.SphereGeometry(.2,12,8),std(0x4f9a5a),[Math.sin(i*2.3)*.25,.7+h(i)*.4,Math.cos(i*1.7)*.15],pot);l.scale.set(.6,1.3,.4);l.rotation.z=Math.sin(i*2.3)*-.6}
  const flies=[...Array(18)].map((_,i)=>{const s=new THREE.Mesh(new THREE.SphereGeometry(.04,8,6),basic(0xffe98a,{toneMapped:false,transparent:true}));scene.add(s);return s});
  update=t=>{const sway=Math.sin(t*.5-1.2)*1.6,zz=ss(0,11,t);cam.position.set(sway,.2+Math.sin(t*.3)*.3,32-zz*2);cam.lookAt(sway*.15,-.4,-2);
    moon.position.y=1.6+ss(0,6,t)*2.2;const on=ss(4,4.6,t);win.color.setRGB(.15+.85*on,.12+.7*on,.1+.35*on);lamp.intensity=on*6;
    flies.forEach((s,i)=>{s.position.set((h(i)-.5)*6+Math.sin(t*(.4+h(i,1))+i)*.6,-4+h(i,2)*3+Math.sin(t*(.6+h(i,3))+i*2)*.4,-.5+h(i,4)*1.2);s.material.opacity=ss(5.5,7,t)*(.5+.5*Math.sin(t*3+i*2))})};
}else{
  Object.assign(sun.shadow.camera,{left:-7,right:7,top:9,bottom:-9,far:40});sun.position.set(-5,7,9);sun.intensity=1.7;
  const paper=c=>std(c,{roughness:.95});
  const flat=(shape,c,par,depth=.12)=>mesh(new THREE.ExtrudeGeometry(shape,{depth,bevelEnabled:true,bevelSize:.025,bevelThickness:.02,bevelSegments:2,curveSegments:40}),paper(c),[0,0,0],par);
  const oval=(x,y,rx,ry,rot=0)=>{const s=new THREE.Shape();s.absellipse(x,y,rx,ry,0,Math.PI*2,false,rot);return s};
  const tri=(a,b,c)=>{const s=new THREE.Shape();s.moveTo(...a);s.lineTo(...b);s.lineTo(...c);s.lineTo(...a);return s};
  const layers=[];const layer=(z,fn,dir=[0,0])=>{const g=grp();fn(g);layers.push({g,z,dir});return g};
  layer(-.5,g=>flat(oval(0,0,3.3,3.9),0x6f9f8f,g));
  layer(-.32,g=>{const s=new THREE.Shape();s.moveTo(-3.6,-2.55);s.bezierCurveTo(-1,-2.2,1,-2.9,3.6,-2.4);s.lineTo(3.5,-2.75);s.bezierCurveTo(1,-3.25,-1,-2.6,-3.5,-2.9);flat(s,0x8a5a3a,g);flat(oval(2.5,-1.9,.6,.28,.5),0x3f7a52,g);flat(oval(-2.7,-2.1,.6,.28,-.4),0x3f7a52,g)},[0,-1]);
  layer(0,g=>{flat(tri([-1.9,1.3],[-1.65,3.0],[-.5,2.2]),0x8a5230,g);flat(tri([1.9,1.3],[1.65,3.0],[.5,2.2]),0x8a5230,g);flat(oval(0,0,2.05,2.5),0xa8673a,g)});
  layer(.2,g=>{flat(oval(0,-.75,1.35,1.55),0xf0d9b0,g);},[0,-.5]);
  layer(.38,g=>{for(let r_=0;r_<3;r_++)for(let k=0;k<3-r_%2;k++){const x=(k-(2-r_%2)/2)*.62,y=-.45-r_*.52;const s=new THREE.Shape();s.moveTo(x-.24,y);s.quadraticCurveTo(x,y-.42,x+.24,y);s.quadraticCurveTo(x,y-.13,x-.24,y);flat(s,0xd39a62,g,.06)}},[0,-1]);
  for(const s of[-1,1])layer(.5,g=>{flat(oval(s*1.8,-.55,.55,1.45,s*.22),0x7c4a2c,g);flat(oval(s*1.87,-1.0,.34,.85,s*.25),0x9a5f38,g)},[s,0]);
  layer(.55,g=>{for(const s of[-1,1]){flat(oval(s*.85,.95,.92,.92),0xf6e8cc,g)}},[0,.6]);
  const eyes=[];layer(.75,g=>{for(const s of[-1,1]){const e=grp([s*.82,.95,0],g);flat(oval(0,0,.62,.62),0xf2b23a,e,.08);const p=grp([0,0,.12],e);flat(oval(0,0,.43,.43),0x231a18,p,.06);
      const w=basic(0xffffff,{toneMapped:false});const a=new THREE.Mesh(new THREE.CircleGeometry(.14,24),w);a.position.set(-.13,.15,.1);p.add(a);const b=new THREE.Mesh(new THREE.CircleGeometry(.065,16),w);b.position.set(.15,-.11,.1);p.add(b);eyes.push(e)}},[0,1]);
  layer(.98,g=>flat(tri([-.3,.5],[0,-.15],[.3,.5]),0xe8892f,g),[0,-.3]);
  layer(.55,g=>{for(const s of[-1,1])for(let k=-1;k<=1;k++)flat(oval(s*.65+k*.19,-2.48,.1,.27),0xe8892f,g)},[0,-1]);
  update=t=>{const join=ss(4.2,6.8,t);layers.forEach((l,i)=>{const app=back((t-.2-i*.22)/.6);l.g.visible=t>.2+i*.22;const ex=1-join;
      l.g.position.set(l.dir[0]*ex*.35,l.dir[1]*ex*.6,l.z*(1+ex*5.5)+(1-app)*9)});
    const bl=(t>8.1&&t<8.25)||(t>9.6&&t<9.75);eyes.forEach(e=>e.scale.y=bl?.12:1);
    const a=.55*(1-join)+Math.sin(t*.8)*.12*join;cam.position.set(Math.sin(a)*(36-9*join),1.2,Math.cos(a)*(36-9*join));cam.lookAt(0,.1,.5)};
}
window.renderAt=t=>{update(t);r.render(scene,camera);return r.domElement.toDataURL('image/jpeg',.93)};
window.ready=true;

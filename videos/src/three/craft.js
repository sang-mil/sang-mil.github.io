// 39 PS1 폴리곤 · 42 마리오네트 · 48 종이접기 · 49 립싱크
import {THREE,RoundedBoxGeometry,setup,vinyl,mesh,ss,back,clamp} from './base.js';
import {kong,tok} from './chars.js';
const Q=new URLSearchParams(location.search),style=Q.get('s');
const h=(i,k=0)=>{const x=Math.sin(i*127.1+k*311.7)*43758.5;return x-Math.floor(x)};
const std=(c,o={})=>new THREE.MeshStandardMaterial({color:c,roughness:.8,...o});
const V=(x,y,z)=>new THREE.Vector3(x,y,z);
const cv=(w,hh,fn)=>{const c=document.createElement('canvas');c.width=w;c.height=hh;fn(c.getContext('2d'),w,hh);const t=new THREE.CanvasTexture(c);t.colorSpace=THREE.SRGBColorSpace;return t};
let render;
if(style==='ps1'){
  const LW=270,LH=480,r=new THREE.WebGLRenderer({antialias:false,preserveDrawingBuffer:true});r.setSize(LW,LH,false);document.body.appendChild(r.domElement);
  const scene=new THREE.Scene(),fogc=new THREE.Color(0x1b2436);scene.background=fogc;scene.fog=new THREE.Fog(fogc,4,21);
  const cam=new THREE.PerspectiveCamera(58,LW/LH,.1,60);scene.add(new THREE.AmbientLight(0x7f8fc0,1.5));
  const ps=(map,o={})=>{if(map){map.magFilter=map.minFilter=THREE.NearestFilter;map.generateMipmaps=false}
    const m=new THREE.MeshLambertMaterial({map,flatShading:false,...o});
    m.onBeforeCompile=s=>{s.vertexShader=s.vertexShader.replace('#include <project_vertex>',`#include <project_vertex>
      vec2 g=vec2(${LW/2}.,${LH/2}.)*.5; gl_Position.xy=floor(gl_Position.xy/gl_Position.w*g+.5)/g*gl_Position.w;
      #ifdef USE_MAP
      vMapUv*=gl_Position.w; vAff=gl_Position.w;
      #endif`).replace('void main() {','varying float vAff;\nvoid main() {vAff=1.;');
      s.fragmentShader=s.fragmentShader.replace('void main() {','varying float vAff;\nvoid main() {').replace('#include <map_fragment>',`#ifdef USE_MAP
      diffuseColor*=texture2D(map,vMapUv/vAff);
      #endif`)};return m};
  const tex=(w,hh,base,va,fn)=>cv(w,hh,(x)=>{for(let j=0;j<hh;j++)for(let i=0;i<w;i++){const n=(h(i+j*w,w)-.5)*va;x.fillStyle=`rgb(${base.map(b=>clamp(b+n,0,255)|0)})`;x.fillRect(i,j,1,1)}fn&&fn(x,w,hh)});
  const rep=(t,a,b)=>{t.wrapS=t.wrapT=THREE.RepeatWrapping;t.repeat.set(a,b);return t};
  const plane=(w,hh,sx,sy,m,p,ry=0,rx=0)=>{const o=new THREE.Mesh(new THREE.PlaneGeometry(w,hh,sx,sy),m);o.position.set(...p);o.rotation.set(rx,ry,0);scene.add(o);return o};
  const box=(w,hh,d,m,p,par=scene,s=1)=>{const o=new THREE.Mesh(new THREE.BoxGeometry(w,hh,d,s,s,s),m);o.position.set(...p);par.add(o);return o};
  const asp=rep(tex(64,64,[78,82,96],38,(x)=>{x.fillStyle='rgba(20,22,34,.5)';for(let i=0;i<8;i++)x.fillRect(h(i)*60|0,h(i,2)*60|0,3+h(i,3)*9|0,1)}),5,14);
  plane(10,40,12,48,ps(asp),[0,0,-14],0,-Math.PI/2);
  const line=ps(tex(8,32,[214,196,120],40));for(let i=0;i<13;i++)plane(.14,1.4,1,3,line,[1.2,.012,2-i*2.8],0,-Math.PI/2);
  const curb=ps(rep(tex(32,8,[150,150,158],40),14,1));box(.5,.18,40,curb,[-1.9,.09,-14]);const walk=ps(rep(tex(32,32,[116,112,120],30,(x)=>{x.fillStyle='#4a4854';x.fillRect(0,0,32,1);x.fillRect(0,0,1,32);x.fillRect(16,16,1,16);x.fillRect(0,16,32,1)}),2,24));plane(3,40,4,48,walk,[-3.4,.18,-14],0,-Math.PI/2);
  // 왼쪽 벽: 벽돌, 셔터, 창
  const brick=()=>tex(64,64,[124,70,62],34,(x)=>{x.fillStyle='#4c3436';for(let j=0;j<8;j++){x.fillRect(0,j*8,64,1);for(let i=0;i<5;i++)x.fillRect(i*16+(j%2)*8,j*8,1,8)}});
  const shut=()=>tex(64,64,[96,112,122],20,(x)=>{for(let j=0;j<64;j+=5){x.fillStyle='#3e4a56';x.fillRect(0,j,64,1);x.fillStyle='#8fa0a8';x.fillRect(0,j+1,64,1)}});
  for(let i=0;i<8;i++){const z=1-i*4;plane(4,5.2,6,6,ps(rep(brick(),2,2.6)),[-4.9,2.6,z],Math.PI/2);if(i%2)plane(2.6,2.4,4,4,ps(shut()),[-4.87,1.38,z],Math.PI/2);
    if(i%3!==1){const lit=h(i,9)>.45;plane(.9,1,1,1,ps(tex(16,16,lit?[250,206,120]:[36,46,70],30,(x)=>{x.fillStyle='#2a2024';x.fillRect(7,0,2,16);x.fillRect(0,7,16,2)}),lit?{emissive:0x9a7030}:{}),[-4.86,3.9,z+.6],Math.PI/2)}}
  // 자판기
  const vend=new THREE.Group();vend.position.set(-3.9,.18,-6.2);vend.rotation.y=.55;scene.add(vend);
  const vt=tex(48,96,[206,58,58],16,(x)=>{x.fillStyle='#e9f6ff';x.fillRect(4,6,40,46);const c=['#e8503a','#3a8ee8','#f0c23c','#4fae5a','#f08ab0','#7a5ad0'];for(let j=0;j<3;j++)for(let i=0;i<6;i++){x.fillStyle=c[(i+j*2)%6];x.fillRect(6+i*6,10+j*14,4,8);x.fillStyle='#fff';x.fillRect(6+i*6,12+j*14,4,2);x.fillStyle='#ff5a3a';x.fillRect(6+i*6,20+j*14,4,1)}x.fillStyle='#fff';x.fillRect(6,56,22,7);x.fillStyle='#c8323a';x.fillRect(8,58,18,3);x.fillStyle='#22242c';x.fillRect(8,74,30,12);x.fillStyle='#c8ccd4';x.fillRect(34,58,8,10);x.fillStyle='#22242c';x.fillRect(37,60,2,5)});
  const side=ps(tex(16,32,[150,36,42],20));const front=ps(vt,{emissive:0xffffff,emissiveMap:vt,emissiveIntensity:.75});const vb=new THREE.Mesh(new THREE.BoxGeometry(1.15,2.2,.8,3,5,2),[side,side,side,side,front,side]);vb.position.y=1.1;vend.add(vb);
  const vl=new THREE.PointLight(0xcfeaff,14,7,1.6);vl.position.set(-3,1.6,-5.2);scene.add(vl);
  // 가로등, 전봇대, 전선
  const pole=ps(tex(8,32,[112,110,112],36));for(let i=0;i<4;i++){const z=-1-i*7.5;const p=new THREE.Mesh(new THREE.CylinderGeometry(.1,.13,6,5,4),pole);p.position.set(-2.3,3,z);scene.add(p);box(1.3,.09,.09,pole,[-1.7,5.7,z]);const bulb=new THREE.Mesh(new THREE.BoxGeometry(.4,.13,.22),new THREE.MeshBasicMaterial({color:0xffe2a0}));bulb.position.set(-1.15,5.62,z);scene.add(bulb);
    const l=new THREE.PointLight(0xffb868,24,9,1.7);l.position.set(-1.15,5.2,z);scene.add(l);
    if(!i)continue;const cone=new THREE.Mesh(new THREE.ConeGeometry(1.7,5.5,6,1,true),new THREE.MeshBasicMaterial({color:0xffc880,transparent:true,opacity:.09,side:THREE.DoubleSide,depthWrite:false}));cone.position.set(-1.15,2.85,z);scene.add(cone)}
  // 오른쪽: 울타리와 나무
  const fence=tex(32,32,[0,0,0],0);const fc=fence.image.getContext('2d');fc.clearRect(0,0,32,32);fc.strokeStyle='#8a98a4';for(let i=-32;i<64;i+=8){fc.beginPath();fc.moveTo(i,0);fc.lineTo(i+32,32);fc.moveTo(i+32,0);fc.lineTo(i,32);fc.stroke()}rep(fence,16,1);plane(40,2.2,32,3,ps(fence,{alphaTest:.4,side:THREE.DoubleSide}),[4.4,1.1,-14],-Math.PI/2);
  const leaf=tex(16,16,[52,92,70],50);for(let i=0;i<8;i++){const z=1-i*4.1,t=new THREE.Mesh(new THREE.CylinderGeometry(.12,.17,2,5),pole);t.position.set(5.6,1,z);scene.add(t);const c=new THREE.Mesh(new THREE.IcosahedronGeometry(1.3,0),ps(leaf));c.position.set(5.6,2.9+h(i)*.5,z);c.scale.y=1.2;scene.add(c)}
  // 고양이
  const cat=new THREE.Group();cat.position.set(-2.95,.18,-4.75);cat.rotation.y=.35;scene.add(cat);const fur=ps(tex(16,16,[222,150,82],50,(x)=>{x.fillStyle='#a8602c';for(let i=0;i<16;i+=4)x.fillRect(i,0,1,16)})),dark=ps(tex(4,4,[36,28,30],0));
  const cg=(geo,m,p,par=cat)=>{const o=new THREE.Mesh(geo,m);o.position.set(...p);par.add(o);return o};
  cg(new THREE.CylinderGeometry(.13,.26,.55,6),fur,[0,.28,0]);const chd=new THREE.Group();chd.position.set(0,.64,.06);cat.add(chd);cg(new THREE.DodecahedronGeometry(.2,0),fur,[0,0,0],chd);
  const eyes=[-1,1].map(s=>{cg(new THREE.ConeGeometry(.075,.15,4),fur,[s*.11,.2,0],chd);return cg(new THREE.BoxGeometry(.05,.05,.02),new THREE.MeshBasicMaterial({color:0xd8ff8a}),[s*.075,.02,.185],chd)});
  const tail=cg(new THREE.CylinderGeometry(.04,.05,.5,5),fur,[.27,.12,-.1]);tail.rotation.z=1.3;
  // 자동차
  const car=new THREE.Group();scene.add(car);const cb=ps(tex(16,16,[70,110,150],26)),gl=ps(tex(8,8,[34,44,62],20));box(1.7,.55,3.6,cb,[0,.6,0],car,2);box(1.5,.5,1.8,gl,[0,1.1,-.1],car);box(1.45,.08,1.6,cb,[0,1.37,-.1],car);
  for(const x of[-.8,.8])for(const z of[-1.1,1.15]){const w=new THREE.Mesh(new THREE.CylinderGeometry(.33,.33,.22,6),dark);w.rotation.z=Math.PI/2;w.position.set(x,.33,z);car.add(w)}
  for(const x of[-.55,.55]){const l=new THREE.Mesh(new THREE.BoxGeometry(.32,.18,.05),new THREE.MeshBasicMaterial({color:0xfff6cc}));l.position.set(x,.66,1.82);car.add(l);const b=new THREE.Mesh(new THREE.ConeGeometry(1.1,7,6,1,true),new THREE.MeshBasicMaterial({color:0xfff0b8,transparent:true,opacity:.12,side:THREE.DoubleSide,depthWrite:false}));b.rotation.x=-Math.PI/2;b.position.set(x,.6,5.3);car.add(b)}
  const hl=new THREE.PointLight(0xfff0c0,30,12,1.4);hl.position.set(0,.9,3.6);car.add(hl);
  const can=new THREE.Mesh(new THREE.CylinderGeometry(.07,.07,.2,6),ps(tex(8,8,[232,80,58],20)));scene.add(can);
  render=t=>{const u=ss(0,6.5,t);cam.position.set(.7-1.9*u,1.65+.045*Math.sin(t*6.2)*(1-ss(6,6.6,t))-.55*ss(7.4,9.2,t),4.2-6.0*u-.5*ss(7.4,9.2,t));cam.lookAt(-1.4-1.9*u,1.5-.45*u-.35*ss(7.4,9.2,t),-6);
    vl.intensity=(Math.sin(t*31)>.93||(t>1.9&&t<2.05))?4:14;front.emissiveIntensity=vl.intensity>10?.75:.25;
    car.position.set(1.9,0,-32+(t-3.1)*11);car.visible=t>2.6&&t<8;
    const k=clamp((t-7)/.45);can.visible=t>7;can.position.set(-3.55+k*.35,.28+Math.abs(Math.sin(k*5))*(1-k)*.35,-5.45+k*.3);can.rotation.set(Math.PI/2,0,k*4);
    chd.rotation.y=.2*Math.sin(t*.8)+(t>7.05?ss(7.05,7.25,t)*-.7*(1-ss(8,8.5,t)):0);chd.rotation.x=t>8.6?-.15*ss(8.6,9,t):0;tail.rotation.z=1.3+Math.sin(t*3)*.25;const bl=(t%2.7)<.12;eyes.forEach(e=>e.scale.y=bl?.2:1);
    r.render(scene,cam);return r.domElement.toDataURL('image/png')};
}else if(style==='puppet'){
  const {r,scene,cam,sun,hemi}=setup({bg:0x1a0d10,env:.22,exposure:1.05});hemi.intensity=.25;sun.intensity=.5;
  const spot=new THREE.SpotLight(0xffe6b8,190,30,.42,.55,1.6);spot.position.set(-2,10,9);spot.target.position.set(0,-1,0);spot.castShadow=true;spot.shadow.mapSize.set(2048,2048);spot.shadow.bias=-.0005;spot.shadow.radius=5;scene.add(spot,spot.target);
  const wt=(a,b,rx=1,ry=1)=>{const t=cv(256,256,(x)=>{x.fillStyle=a;x.fillRect(0,0,256,256);x.strokeStyle=b;for(let i=0;i<70;i++){x.globalAlpha=.10+h(i)*.3;x.lineWidth=1+h(i,2)*3;x.beginPath();const y=h(i,1)*256;x.moveTo(0,y);x.bezierCurveTo(80,y+h(i,3)*16-8,170,y+h(i,4)*16-8,256,y);x.stroke()}});t.wrapS=t.wrapT=THREE.RepeatWrapping;t.repeat.set(rx,ry);return t};
  const wood=new THREE.MeshPhysicalMaterial({map:wt('#e3b57c','#8a5528'),roughness:.55,clearcoat:.35,clearcoatRoughness:.4}),red=std(0xb8322e,{roughness:.5}),blue=std(0x27507e,{roughness:.55}),gold=std(0xd9a441,{roughness:.35,metalness:.5}),dark=vinyl(0x20140f,{roughness:.25});
  mesh(new THREE.BoxGeometry(9,.4,6),std(0xffffff,{map:wt('#8a5a34','#3e2412',2,2),roughness:.6}),[0,-3.75,0],scene);
  const curt=(x0,x1,z,c)=>{const g=new THREE.PlaneGeometry(x1-x0,13,90,30);const p=g.attributes.position;for(let i=0;i<p.count;i++){const x=p.getX(i),y=p.getY(i);p.setZ(i,Math.sin(x*7)*.16*(1.15-y*.05)+Math.sin(x*3.1+1)*.08)}g.computeVertexNormals();return mesh(g,std(c,{roughness:.85,side:THREE.DoubleSide}),[(x0+x1)/2,2.2,z],scene)};
  curt(-6,6,-2.6,0x6a1720);const cl=curt(-6,-2.05,1.7,0xa8202a),cr=curt(2.05,6,1.7,0xa8202a);
  for(let i=0;i<9;i++){const s=mesh(new THREE.SphereGeometry(.85,24,16),std(0xa8202a,{roughness:.85}),[-4+i,6.6-(i%2)*.1,1.9],scene);s.scale.set(.75,1,.3)}
  // 인형
  const J=()=>new THREE.Group(),P=J();scene.add(P);const torso=J();P.add(torso);
  const prof=(pts,m,par,p)=>mesh(new THREE.LatheGeometry(new THREE.SplineCurve(pts.map(q=>new THREE.Vector2(...q))).getPoints(40),40),m,p,par);
  prof([[0,-.62],[.42,-.6],[.5,-.3],[.4,0],[.52,.42],[.4,.62],[0,.66]],red,torso);for(const y of[.28,0,-.28])mesh(new THREE.SphereGeometry(.065,16,12),gold,[0,y,.48-(y===0?.07:0)],torso);
  const hip=J();hip.position.y=-.82;P.add(hip);prof([[0,-.25],[.36,-.22],[.46,.02],[.38,.2],[0,.22]],blue,hip);
  const head=J();head.position.y=.84;torso.add(head);mesh(new THREE.CylinderGeometry(.1,.1,.24,16),wood,[0,-.02,0],head);prof([[0,.02],[.3,.06],[.47,.32],[.47,.62],[.3,.92],[0,1]],wood,head);
  mesh(new THREE.CylinderGeometry(.05,.085,.34,16),wood,[0,.48,.6],head).rotation.x=Math.PI/2;const eye=[-1,1].map(s=>{const e=mesh(new THREE.SphereGeometry(.068,20,14),dark,[s*.18,.62,.44],head);const w=new THREE.Mesh(new THREE.SphereGeometry(.02,8,8),new THREE.MeshBasicMaterial({color:0xffffff}));w.position.set(-.02,.025,.06);e.add(w);const br=mesh(new THREE.CapsuleGeometry(.018,.14,4,8),dark,[s*.19,.78,.41],head);br.rotation.z=Math.PI/2+s*.2;const c=mesh(new THREE.CircleGeometry(.075,20),std(0xe0785a,{roughness:.9}),[s*.29,.42,.4],head);c.rotation.y=s*.6;return e});
  const sm=mesh(new THREE.TorusGeometry(.12,.018,8,24,Math.PI),dark,[0,.38,.45],head);sm.rotation.z=Math.PI;const jaw=J();head.add(jaw);
  prof([[0,.98],[.5,.86],[.5,.92],[.36,1.0],[.3,1.42],[0,1.46]],blue,head);mesh(new THREE.TorusGeometry(.37,.04,10,40),gold,[0,1.0,0],head).rotation.x=Math.PI/2;
  const limb=(m1,m2,l1,l2,rad,end)=>{const a=J();mesh(new THREE.SphereGeometry(rad*1.12,20,14),gold,[0,0,0],a);mesh(new THREE.CapsuleGeometry(rad,l1-rad,8,20),m1,[0,-l1/2-.03,0],a);const b=J();b.position.y=-l1-.1;a.add(b);mesh(new THREE.SphereGeometry(rad*1.05,20,14),gold,[0,0,0],b);mesh(new THREE.CapsuleGeometry(rad*.92,l2-rad,8,20),m2,[0,-l2/2-.03,0],b);const e=J();e.position.y=-l2-.12;b.add(e);end(e);a.userData={b,e};return a};
  const hand=e=>{const m=mesh(new THREE.SphereGeometry(.15,20,14),wood,[0,-.04,0],e);m.scale.set(1,1.2,.6)},foot=e=>{const m=mesh(new RoundedBoxGeometry(.27,.18,.5,3,.08),dark,[0,-.02,.1],e)};
  const arm=[-1,1].map(s=>{const a=limb(red,wood,.62,.56,.115,hand);a.position.set(s*.56,.44,0);torso.add(a);return a}),leg=[-1,1].map(s=>{const a=limb(blue,wood,.72,.68,.14,foot);a.position.set(s*.22,-.22,0);hip.add(a);return a});
  // 조종대와 줄
  const ctl=J();scene.add(ctl);mesh(new RoundedBoxGeometry(2.7,.13,.2,3,.05),wood,[0,0,0],ctl);mesh(new RoundedBoxGeometry(.2,.13,1.5,3,.05),wood,[0,.1,.1],ctl);const c2=mesh(new RoundedBoxGeometry(1.7,.11,.17,3,.05),wood,[0,.12,.62],ctl);
  const sg=[];const strmat=std(0xf6ead0,{roughness:.6,emissive:0x5a4a30});for(let i=0;i<7;i++){const o=new THREE.Mesh(new THREE.CylinderGeometry(.011,.011,1,6),strmat);scene.add(o);sg.push(o)}
  const W=(o,v=V(0,0,0))=>o.localToWorld(v.clone());const beat=60/112;
  const dust=[...Array(60)].map((_,i)=>{const s=new THREE.Mesh(new THREE.SphereGeometry(.012+.012*h(i),6,5),new THREE.MeshBasicMaterial({color:0xffe6b8,transparent:true,opacity:.35}));scene.add(s);return s});
  render=t=>{const op=ss(.2,1.6,t);cl.position.x=-4.02+(1-op)*2.02;cr.position.x=4.02-(1-op)*2.02;
    const wake=ss(1.5,2.6,t),danceIn=ss(2.8,3.3,t),end=ss(10.2,10.9,t),b=(t-3)/beat*Math.PI,d=danceIn*(1-end);const hop=Math.abs(Math.sin(b))*.26*d;
    P.position.set(Math.sin(b*.5)*.5*d,-.62+hop-(1-wake)*1.12-.12*end*Math.sin(Math.PI*clamp((t-10.2)/1.6)),0);P.rotation.y=Math.sin(b*.25)*.45*d+(t>7.6&&t<8.7?ss(7.6,8.6,t)*Math.PI*2:0);
    const bow=Math.sin(Math.PI*clamp((t-10.5)/1.9))*.85;torso.rotation.set(bow+(1-wake)*.55,0,Math.sin(b*.5)*.13*d);head.rotation.set((1-wake)*.75+bow*.35,Math.sin(b*.5+.5)*.22*d,Math.sin(b*.5)*.2*d+Math.sin(t*1.7)*.03);
    const wave=ss(12.2,12.6,t);
    arm.forEach((a,i)=>{const s=i?1:-1,ph=b*.5+(i?0:Math.PI);a.rotation.set(-.25*d-.3*wake-bow*.3,0,s*(.18+wake*.12+d*(1.15+.95*Math.sin(ph))+bow*(i?0:.5))+(i?wave*2.35:0));a.userData.b.rotation.set(-(.35*wake+d*(.75+.5*Math.sin(ph+1))),0,(i?wave*(.35+.4*Math.sin(t*9)):0))});
    leg.forEach((l,i)=>{const s=i?1:-1,u=Math.max(0,Math.sin(b*.5+(i?0:Math.PI)));l.rotation.x=-(d*u*1.0+(1-wake)*1.35);l.rotation.z=s*(.05+d*u*.22);l.userData.b.rotation.x=d*u*1.25+(1-wake)*2.0;l.userData.e.rotation.x=-(1-wake)*.5});
    const bl=(t%2.3)<.1||wake<.2;eye.forEach(e=>e.scale.y=bl?.15:1);
    ctl.position.set(P.position.x*.7,4.35+hop*.6-(1-wake)*.35,.1);ctl.rotation.z=Math.sin(b*.5+.3)*.16*d+Math.sin(t)*.02;ctl.rotation.x=bow*.3;c2.rotation.y=Math.sin(b*.5)*.3*d;scene.updateMatrixWorld(true);
    const pr=[[W(ctl,V(-.32,0,0)),W(head,V(-.34,1.1,0))],[W(ctl,V(.32,0,0)),W(head,V(.34,1.1,0))],[W(ctl,V(-1.28,0,0)),W(arm[0].userData.e)],[W(ctl,V(1.28,0,0)),W(arm[1].userData.e)],[W(c2,V(-.78,0,0)),W(leg[0].userData.b,V(0,0,.13))],[W(c2,V(.78,0,0)),W(leg[1].userData.b,V(0,0,.13))],[W(ctl,V(0,0,-.5)),W(torso,V(0,.4,-.42))]];
    pr.forEach(([p,q],i)=>{const v=q.clone().sub(p),l=v.length();sg[i].position.copy(p).addScaledVector(v,.5);sg[i].scale.y=l;sg[i].quaternion.setFromUnitVectors(V(0,1,0),v.normalize())});
    dust.forEach((s,i)=>s.position.set((h(i)-.5)*5+Math.sin(t*.3+i)*.4,((h(i,1)*9+t*(.08+h(i,2)*.1))%9)-3.4,h(i,3)*3-1));
    cam.position.set(Math.sin(t*.35-1)*.9,.9,19.5-1.6*ss(1,6,t));cam.lookAt(0,.2,0);r.render(scene,cam);return r.domElement.toDataURL('image/jpeg',.93)};
}else if(style==='fold'){
  const {r,scene,cam,sun,hemi}=setup({bg:0xf3e3cf,env:.42});sun.position.set(-5,9,6);sun.intensity=2.1;Object.assign(sun.shadow.camera,{left:-7,right:7,top:9,bottom:-9,far:40});sun.shadow.mapSize.set(2048,2048);
  const pt=(a,b,dots)=>cv(512,768,(x)=>{x.fillStyle=a;x.fillRect(0,0,512,768);x.fillStyle=b;if(dots)for(let j=0;j<20;j++)for(let i=0;i<14;i++){x.beginPath();x.arc(i*40+(j%2)*20,j*40,7,0,7);x.fill()}for(let i=0;i<9000;i++){x.globalAlpha=.05;x.fillStyle=h(i)>.5?'#fff':'#000';x.fillRect(h(i,1)*512,h(i,2)*768,2,2)}});
  const mf=std(0xffffff,{map:pt('#d9483b','#f6d9a8',1),roughness:.85,side:THREE.FrontSide}),mb=std(0xffffff,{map:pt('#f8f1e2','#f8f1e2',0),roughness:.9,side:THREE.BackSide});mf.shadowSide=mb.shadowSide=THREE.DoubleSide;
  const table=mesh(new THREE.PlaneGeometry(60,60),std(0xe9cda6,{roughness:.95}),[0,0,0],scene);table.rotation.x=-Math.PI/2;
  // 종이: +z 가 크림색 윗면. 접는 선마다 바깥쪽 조각을 선 둘레로 돌린다
  const A=2,B=3,EP=.012,folds=[];let faces=[{p:[[-A,-B],[A,-B],[A,B],[-A,B]],f:[]}];
  const refl=(q,ids)=>ids.reduce((a,k)=>{const F=folds[k],d=(a[0]-F.o[0])*F.n[0]+(a[1]-F.o[1])*F.n[1];return[a[0]-2*d*F.n[0],a[1]-2*d*F.n[1]]},q);
  const area=p=>Math.abs(p.reduce((s,q,i)=>{const z=p[(i+1)%p.length];return s+q[0]*z[1]-q[1]*z[0]},0));
  const splitBy=(o,n,id)=>{const nf=[];for(const F of faces){const w=F.p.map(q=>{const a=refl(q,F.f);return(a[0]-o[0])*n[0]+(a[1]-o[1])*n[1]}),pos=[],neg=[];
    F.p.forEach((q,i)=>{const j=(i+1)%F.p.length,e=F.p[j];if(w[i]>=-1e-6)pos.push(q);if(w[i]<=1e-6)neg.push(q);if(w[i]*w[j]<-1e-9){const u=w[i]/(w[i]-w[j]),m=[q[0]+(e[0]-q[0])*u,q[1]+(e[1]-q[1])*u];pos.push(m);neg.push(m)}});
    if(neg.length>2&&area(neg)>1e-4)nf.push({p:neg,f:[...F.f]});if(pos.length>2&&area(pos)>1e-4)nf.push({p:pos,f:id===null?[...F.f]:[...F.f,id]})}faces=nf};
  const fold=(o,n,t0,t1,zc)=>{const l=Math.hypot(...n);n=[n[0]/l,n[1]/l];folds.push({o,n,t0,t1,zc});splitBy(o,n,folds.length-1)};
  const tq=Math.tan(Math.PI/8),KW=.5;
  fold([0,B],[1,1],1.0,1.9,EP/2);fold([0,B],[-1,1],1.8,2.7,EP/2);fold([0,B],[1,tq],2.9,3.8,EP*1.5);fold([0,B],[-1,tq],3.7,4.6,EP*1.5);
  splitBy([0,0],[1,0],null);splitBy([KW,0],[1,0],null);splitBy([-KW,0],[-1,0],null);
  const paper=new THREE.Group(),tilt=new THREE.Group();scene.add(tilt);tilt.add(paper);
  const ms=faces.map(F=>{const n=F.p.length-2,g=new THREE.BufferGeometry(),uv=[];g.setAttribute('position',new THREE.BufferAttribute(new Float32Array(n*9),3));for(let i=0;i<n;i++)for(const q of[F.p[0],F.p[i+1],F.p[i+2]])uv.push((q[0]+A)/(2*A),(q[1]+B)/(2*B));g.setAttribute('uv',new THREE.BufferAttribute(new Float32Array(uv),2));
    const c=F.p.reduce((s,q)=>[s[0]+q[0]/F.p.length,s[1]+q[1]/F.p.length],[0,0]),fc=refl(c,F.f);F.sx=fc[0]>=0?1:-1;F.wing=Math.abs(fc[0])>KW;
    const a=mesh(g,mb,null,paper),b=mesh(g,mf,null,paper);a.frustumCulled=b.frustumCulled=false;return g});
  mb.side=THREE.FrontSide;mf.side=THREE.BackSide;
  const world=(F,q,t)=>{let x=q[0],y=q[1],z=0;for(const k of F.f){const f=folds[k],a=Math.PI*ss(f.t0,f.t1,t),d=(x-f.o[0])*f.n[0]+(y-f.o[1])*f.n[1],c=Math.cos(a),s=Math.sin(a),d2=d*c-(z-f.zc)*s;z=f.zc+d*s+(z-f.zc)*c;x+=(d2-d)*f.n[0];y+=(d2-d)*f.n[1]}
    const ph=1.42*ss(4.9,5.8,t)-.12*ss(6.1,6.9,t),ps=1.40*ss(6.0,6.9,t);let X=x*F.sx;if(F.wing){const c=Math.cos(ps),s=Math.sin(ps),dx=X-KW;X=KW+dx*c+z*s;z=-dx*s+z*c}const c=Math.cos(ph),s=Math.sin(ph);return[F.sx*(X*c-z*s),X*s+z*c,-y]};
  // 하늘: 종이 구름, 종이 산, 종이 해
  const sky=new THREE.Group();scene.add(sky);sky.visible=false;const pap=c=>std(c,{roughness:.95});
  const flat=(sh,c,p,d=.12)=>mesh(new THREE.ExtrudeGeometry(sh,{depth:d,bevelEnabled:false,curveSegments:24}),pap(c),p,sky);
  const cloud=()=>{const s=new THREE.Shape();s.moveTo(-2,-.5);s.lineTo(2,-.5);s.absarc(1.75,0,.52,-Math.PI/2,Math.PI/2,false);s.absarc(.75,.35,.8,0,Math.PI*.85,false);s.absarc(-.75,.25,.75,Math.PI*.35,Math.PI,false);s.absarc(-1.8,0,.5,Math.PI*.5,Math.PI*1.5,false);return s};
  const cl=[...Array(18)].map((_,i)=>{const m=flat(cloud(),[0xffffff,0xfdf3e4,0xeaf4f6][i%3],[0,0,0],.16);m.userData={x:(h(i)-.5)*17,y:(h(i,1)-.5)*17+(h(i,1)>.5?2.4:-2.4),z:h(i,2)*44,s:.7+h(i,3)*.9};return m});
  const mt=(z,y,a,c,sd)=>{const s=new THREE.Shape();s.moveTo(-30,-22);for(let i=0;i<=20;i++)s.lineTo(-30+i*3,y+(i%2?a:0)*(.5+h(i,sd)));s.lineTo(30,-22);return flat(s,c,[0,0,z],.3)};const mts=[mt(-46,-7,6,0x8fb8b4,1),mt(-41,-9.5,5,0x5f9a94,2),mt(-36,-12,4,0x3f7a78,3)];
  const sn=mesh(new THREE.CylinderGeometry(3.2,3.2,.2,64),pap(0xf7b35a),[4.5,7,-49],sky);sn.rotation.x=Math.PI/2;
  const day=new THREE.Color(0xf3e3cf),blue=new THREE.Color(0xa9dbe2),e0=new THREE.Euler();
  render=t=>{const pop=back(t/.7);faces.forEach((F,i)=>{const g=ms[i],a=g.attributes.position.array;let k=0;const w=F.p.map(q=>world(F,q,t));for(let j=0;j<w.length-2;j++)for(const v of[w[0],w[j+1],w[j+2]]){a[k++]=v[0];a[k++]=v[1];a[k++]=v[2]}g.attributes.position.needsUpdate=true;g.computeVertexNormals()});
    const fl=t-7.5,u=ss(7.5,8.8,t);sky.visible=fl>0;scene.background.copy(day).lerp(blue,u);
    if(fl<=0){tilt.position.set(0,.03+(1-Math.min(1,pop))*6,.2);tilt.rotation.set(0,0,0);paper.scale.setScalar(1);table.visible=true;table.position.y=0;
      const c=ss(4.6,6.4,t);cam.position.set(5*c,16-5*c,5.5+9*c);cam.lookAt(-.1*c,.3*c,.1);}
    else{const c=ss(0,1.6,fl);table.position.y=-30*c*c-fl*fl*3;table.visible=fl<1.6;
      const lp=ss(3.0,4.5,fl)*Math.PI*2;tilt.position.set(Math.sin(fl*1.1)*.55*c,.03+c*.6+Math.sin(fl*1.6)*.6*c+(1-Math.cos(lp))*1.5,.2-Math.sin(lp)*1.4);tilt.rotation.set(.16*c*Math.cos(fl*1.6)+.12*c+lp,0,-Math.cos(fl*1.1)*.5*c,'YXZ');
      cam.position.set(5*(1-c)+Math.sin(fl*.5)*1.1*c,11-6.2*c,14.5+3.5*c);cam.lookAt(-.1*(1-c),.3+.5*c,.1-2.1*c);
      cl.forEach((m,i)=>{const d=m.userData,z=((d.z+fl*11)%44)-34;m.position.set(d.x,d.y-(1-c)*16,z);m.scale.setScalar(d.s*c+.001);m.visible=z<7;m.rotation.z=Math.sin(t+i)*.05});mts.forEach((m,i)=>m.position.y=-14*(1-c)-fl*.1*(i+1));sn.position.y=7-16*(1-c)}
    r.render(scene,cam);return r.domElement.toDataURL('image/jpeg',.93)};
}else{ // 립싱크
  const D=JSON.parse(Q.get('d')),{r,scene,cam,sun,hemi}=setup({bg:0xffd9a8,env:.55});
  const fl=mesh(new THREE.CylinderGeometry(22,22,.4,120),std(0xffb978),[0,-.2,-1],scene);const bk=mesh(new THREE.PlaneGeometry(60,60),std(0xffd9a8,{roughness:1}),[0,0,-9],scene);bk.castShadow=false;
  for(let i=0;i<5;i++){const s=mesh(new THREE.TorusGeometry(3+i*1.5,.16,12,90,Math.PI),std([0xff8d6a,0xffc04a,0x7ac48a,0x5fb0e0,0xb08ae0][i]),[0,.3,-6-i*.1],scene);s.castShadow=false}
  const tb=mesh(new THREE.CylinderGeometry(.95,.95,.14,48),vinyl(0xfff6e8),[0,.42,1.5],scene);mesh(new THREE.CylinderGeometry(.12,.3,.4,24),vinyl(0xe8a86a),[0,.2,1.5],scene);
  const bowl=mesh(new THREE.LatheGeometry([[0,0],[.22,0],[.26,.05],[.42,.26],[.44,.34],[.40,.34],[.36,.24],[0,.12]].map(p=>new THREE.Vector2(...p)),48),vinyl(0x4f8fd0),[-.38,.49,1.55],scene);const rice=mesh(new THREE.SphereGeometry(.37,40,20,0,Math.PI*2,0,Math.PI/2),std(0xffffff,{roughness:.9}),[-.38,.75,1.55],scene);rice.scale.y=.6;
  const glass=mesh(new THREE.CylinderGeometry(.19,.16,.5,32),new THREE.MeshPhysicalMaterial({color:0xdff4ff,roughness:.05,transparent:true,opacity:.4,clearcoat:1}),[.42,.74,1.55],scene);glass.castShadow=false;mesh(new THREE.CylinderGeometry(.165,.15,.32,32),vinyl(0x5fbdf0,{roughness:.1}),[.42,.67,1.55],scene);
  const cs=[kong(),tok()];cs.forEach((c,i)=>{c.root.position.set(i?1.38:-1.38,0,0);c.root.rotation.y=i?-.42:.42;scene.add(c.root);const o=c.face.open,g=new THREE.Group();g.position.copy(o.position);g.quaternion.copy(o.quaternion);c.rig.add(g);const er=i?.15:.165;
    const cs_=new THREE.CircleGeometry(1,48);const m=new THREE.Mesh(cs_,new THREE.MeshBasicMaterial({color:0x5a1f1c}));g.add(m);const tg=new THREE.Mesh(new THREE.CircleGeometry(1,32),new THREE.MeshBasicMaterial({color:0xf2766e}));tg.position.z=.008;g.add(tg);const te=new THREE.Mesh(new THREE.PlaneGeometry(1,1),new THREE.MeshBasicMaterial({color:0xffffff}));te.position.z=.012;g.add(te);const lip=mesh(new THREE.TorusGeometry(1,.13,10,48),c.mat,null,g);lip.castShadow=false;c.m={g,m,tg,te,lip,er}});
  const shape=(who,t)=>{let w=0,hh=0,on=0;for(const s of D.syl)if(s.who===who||s.who===2){if(t>=s.t-.06&&t<s.t+s.d+.08){const a=ss(s.t-.06,s.t+.05,t)*(1-ss(s.t+s.d-.03,s.t+s.d+.08,t));const lb=s.lip?ss(s.t-.01,s.t+.07,t):1;w+=s.w*a;hh+=s.h*a*lb;on+=a}}return on>.001?[w/on,hh/Math.max(1,on),Math.min(1,on)]:[.8,0,0]};
  render=t=>{cs.forEach((c,i)=>{const [w,hh,on]=shape(i,t),line=D.lines.find(l=>(l.who===i||l.who===2)&&t>=l.t0-.1&&t<l.t1+.1),talk=line&&line.who!==2;const lau=line&&line.who===2;
      const bl=((t+i*1.3)%2.6)<.11?1:0;c.set({blink:bl,joy:lau?1:0,mouth:0,waveL:line&&line.g===1&&i===1?.45:0,waveR:line&&line.g===2&&i===0?.55:lau?.4:0,t:t*.7,squash:.03*Math.sin(t*3+i)+(on*hh)*-.035+(lau?.05*Math.sin(t*22):0)});
      const M=c.m,e=M.er*.92;const open=hh*on;M.g.visible=on>.12;c.face.smile.visible=!M.g.visible;const W_=e*Math.max(.3,w),H_=e*Math.max(.07,open);M.m.scale.set(W_,H_,1);M.lip.scale.set(W_,H_,.05*1);M.tg.scale.set(W_*.62,H_*.42,1);M.tg.position.y=-H_*.52;M.te.visible=w>.95&&open<.8&&open>.18;M.te.scale.set(W_*1.25,H_*.36,1);M.te.position.y=H_*.55;
      const other=D.lines.find(l=>l.who===1-i&&t>=l.t0-.1&&t<l.t1+.1);c.rig.rotation.x=talk?.05*Math.sin(t*9):0;c.rig.rotation.z=(other?.07:0)*(i?1:-1)*Math.sin(t*2)+(lau?.06*Math.sin(t*11+i):0);c.rig.position.y=lau?Math.abs(Math.sin(t*11+i))*.12:0});
    0;cs[0].leaves.forEach((l,i)=>l.rotation.z=.35+.1*Math.sin(t*4+i));
    const f=D.lines.reduce((a,l)=>a+(l.who===2?0:(l.who?1:-1))*ss(l.t0-.25,l.t0+.15,t)*(1-ss(l.t1+.05,l.t1+.4,t)),0);cam.position.set(f*.45,2.3,20.5-Math.abs(f)*1.6);cam.lookAt(f*.4,1.55,0);r.render(scene,cam);return r.domElement.toDataURL('image/jpeg',.93)};
}
render(0);window.renderAt=render;window.ready=true;

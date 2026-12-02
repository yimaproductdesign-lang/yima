import * as THREE from 'three';
import {EffectComposer} from 'three/addons/postprocessing/EffectComposer.js';
import {RenderPass} from 'three/addons/postprocessing/RenderPass.js';
import {BokehPass} from 'three/addons/postprocessing/BokehPass.js';
import {UnrealBloomPass} from 'three/addons/postprocessing/UnrealBloomPass.js';
import {ShaderPass} from 'three/addons/postprocessing/ShaderPass.js';
import {OutputPass} from 'three/addons/postprocessing/OutputPass.js';

const W=720,H=1280;
const renderer=new THREE.WebGLRenderer({antialias:true,preserveDrawingBuffer:true});
renderer.setSize(W,H);renderer.setPixelRatio(1);
renderer.toneMapping=THREE.ACESFilmicToneMapping;renderer.toneMappingExposure=1.05;
renderer.shadowMap.enabled=true;renderer.shadowMap.type=THREE.PCFSoftShadowMap;
document.getElementById('wrap').prepend(renderer.domElement);
const scene=new THREE.Scene();
scene.background=new THREE.Color('#9fb7c4');scene.fog=new THREE.Fog('#b9c6cc',14,60);
const cam=new THREE.PerspectiveCamera(42,W/H,0.05,200); // ~35mm-ish vertical framing

// light: Miami noon, warm sun + sky fill
scene.add(new THREE.HemisphereLight('#cfe3ee','#5a5048',0.9));
const sun=new THREE.DirectionalLight('#fff1dc',2.6);sun.position.set(-8,14,10);sun.castShadow=true;
sun.shadow.mapSize.set(2048,2048);Object.assign(sun.shadow.camera,{left:-20,right:20,top:20,bottom:-20});scene.add(sun);

const tl=new THREE.TextureLoader();
const tex=p=>{const t=tl.load(p);t.colorSpace=THREE.SRGBColorSpace;t.anisotropy=8;return t;};
function canvasTex(w,h,draw,rep){const c=document.createElement('canvas');c.width=w;c.height=h;draw(c.getContext('2d'),w,h);const t=new THREE.CanvasTexture(c);t.colorSpace=THREE.SRGBColorSpace;if(rep){t.wrapS=t.wrapT=THREE.RepeatWrapping;t.repeat.set(...rep);}return t;}
let seed=7;const rnd=()=>{seed=(seed*16807)%2147483647;return seed/2147483647;};
// asphalt + sidewalk
const asph=canvasTex(512,512,(g,w,h)=>{g.fillStyle='#3b3d3f';g.fillRect(0,0,w,h);for(let i=0;i<9000;i++){const v=40+rnd()*50;g.fillStyle=`rgba(${v},${v},${v+3},.5)`;g.fillRect(rnd()*w,rnd()*h,1.5,1.5);}},[12,12]);
const road=new THREE.Mesh(new THREE.PlaneGeometry(80,80),new THREE.MeshStandardMaterial({map:asph,roughness:.55,metalness:.05}));
road.rotation.x=-Math.PI/2;road.receiveShadow=true;scene.add(road);
const walkT=canvasTex(512,512,(g,w,h)=>{g.fillStyle='#b9b2a6';g.fillRect(0,0,w,h);g.strokeStyle='rgba(80,70,60,.35)';g.lineWidth=3;for(let i=0;i<=4;i++){g.beginPath();g.moveTo(i*w/4,0);g.lineTo(i*w/4,h);g.stroke();g.beginPath();g.moveTo(0,i*h/4);g.lineTo(w,i*h/4);g.stroke();}for(let i=0;i<4000;i++){g.fillStyle=`rgba(90,80,70,${rnd()*.15})`;g.fillRect(rnd()*w,rnd()*h,2,2);}},[20,2]);
const walk=new THREE.Mesh(new THREE.BoxGeometry(60,0.15,5),new THREE.MeshStandardMaterial({map:walkT,roughness:.9}));
walk.position.set(10,0.075,-3.2);walk.receiveShadow=true;scene.add(walk);
const curb=new THREE.Mesh(new THREE.BoxGeometry(60,0.16,0.2),new THREE.MeshStandardMaterial({color:'#d8d2c6',roughness:.8}));curb.position.set(10,0.08,-0.6);scene.add(curb);
// buildings
const winT=canvasTex(256,512,(g,w,h)=>{g.fillStyle='#d9cdb8';g.fillRect(0,0,w,h);for(let y=20;y<h;y+=64)for(let x=16;x<w;x+=60){g.fillStyle=rnd()<.3?'#3e5560':'#53707c';g.fillRect(x,y,40,44);}});
function building(x,w,h,col){const m=new THREE.MeshStandardMaterial({map:winT.clone(),color:col,roughness:.85});m.map.wrapS=m.map.wrapT=THREE.RepeatWrapping;m.map.repeat.set(w/4,h/8);m.map.needsUpdate=true;
 const b=new THREE.Mesh(new THREE.BoxGeometry(w,h,6),m);b.position.set(x,h/2,-9);b.castShadow=b.receiveShadow=true;scene.add(b);return b;}
building(-6,8,14,'#e8dfd0');building(2.5,7,9,'#f0e6d6');building(16,8,12,'#efe2cf');building(24,7,16,'#e4d8c4');
// building wrap (real photo) on a tall facade
const wrapB=new THREE.Mesh(new THREE.BoxGeometry(6.4,22,6),new THREE.MeshStandardMaterial({color:'#cfc6b8',roughness:.8}));wrapB.position.set(9.5,11,-9);wrapB.castShadow=true;scene.add(wrapB);
const wrapP=new THREE.Mesh(new THREE.PlaneGeometry(6,10.45),new THREE.MeshStandardMaterial({map:tex('img/ph_wrap.jpg'),roughness:.7}));wrapP.position.set(9.5,8.2,-5.98);scene.add(wrapP);
// kiosks: dark steel body + backlit screen with the real photo
function kiosk(x,img,ar){const g=new THREE.Group();const hgt=2.3,w=hgt*0.62*ar/0.88;
 const body=new THREE.Mesh(new THREE.BoxGeometry(w+0.16,hgt+0.5,0.32),new THREE.MeshStandardMaterial({color:'#1b1e21',roughness:.35,metalness:.6}));body.position.y=(hgt+0.5)/2;body.castShadow=true;g.add(body);
 const scr=new THREE.Mesh(new THREE.PlaneGeometry(w,hgt*0.85),new THREE.MeshBasicMaterial({map:tex(img),toneMapped:false,color:new THREE.Color(1.1,1.1,1.1)}));scr.position.set(0,hgt*0.55,0.165);g.add(scr);
 const glass=new THREE.Mesh(new THREE.PlaneGeometry(w,hgt*0.85),new THREE.MeshPhysicalMaterial({color:'#ffffff',transparent:true,opacity:.08,roughness:.05,metalness:0}));glass.position.set(0,hgt*0.55,0.17);g.add(glass);
 g.position.set(x,0.15,-1.6);scene.add(g);return {g,scr};}
const k1=kiosk(0,'img/ph_kowalski.jpg',950/1080),k2=kiosk(5,'img/ph_weazel.jpg',614/1080*1.25);
// foreground parallax: lamp posts, a palm trunk, parking sign
const steel=new THREE.MeshStandardMaterial({color:'#2a2d30',roughness:.4,metalness:.7});
[[2.4,-0.85],[7.4,-0.85],[12.4,-0.85]].forEach(([x,z])=>{const p=new THREE.Mesh(new THREE.CylinderGeometry(.07,.09,6,16),steel);p.position.set(x,3,z);p.castShadow=true;scene.add(p);
 const arm=new THREE.Mesh(new THREE.BoxGeometry(.08,.08,1.4),steel);arm.position.set(x,5.9,z+0.6);scene.add(arm);});
const bark=new THREE.MeshStandardMaterial({color:'#7a6650',roughness:1});
[[3.6,-0.4],[10.6,-0.5]].forEach(([x,z])=>{const t=new THREE.Mesh(new THREE.CylinderGeometry(.16,.22,7,12),bark);t.position.set(x,3.5,z);t.castShadow=true;scene.add(t);
 for(let i=0;i<7;i++){const f=new THREE.Mesh(new THREE.ConeGeometry(.35,2.6,4),new THREE.MeshStandardMaterial({color:'#3f6b3a',roughness:.9}));f.position.set(x,7,z);f.rotation.set(Math.PI/2.3,i*Math.PI*2/7,0);f.translateY(1.1);f.castShadow=true;scene.add(f);}});
// a parked car silhouette for depth
const car=new THREE.Mesh(new THREE.BoxGeometry(4.2,1.3,1.8),new THREE.MeshStandardMaterial({color:'#6d7a82',roughness:.3,metalness:.6}));car.position.set(14,0.75,0.9);car.castShadow=true;scene.add(car);
const roof=new THREE.Mesh(new THREE.BoxGeometry(2.2,0.7,1.6),new THREE.MeshStandardMaterial({color:'#28323a',roughness:.1,metalness:.3}));roof.position.set(13.8,1.7,0.9);scene.add(roof);

// post: DOF, bloom, grain + vignette + slight chromatic aberration
const comp=new EffectComposer(renderer);comp.addPass(new RenderPass(scene,cam));
const bokeh=new BokehPass(scene,cam,{focus:3,aperture:0.0045,maxblur:0.012});comp.addPass(bokeh);
comp.addPass(new UnrealBloomPass(new THREE.Vector2(W,H),0.28,0.6,0.85));
const film=new ShaderPass({uniforms:{tDiffuse:{value:null},t:{value:0}},vertexShader:`varying vec2 vUv;void main(){vUv=uv;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}`,
 fragmentShader:`uniform sampler2D tDiffuse;uniform float t;varying vec2 vUv;float h(vec2 p){return fract(sin(dot(p,vec2(12.9898,78.233))+t*61.)*43758.5453);}
 void main(){vec2 d=vUv-.5;float r=dot(d,d);vec2 o=d*.0025;vec3 c;c.r=texture2D(tDiffuse,vUv+o).r;c.g=texture2D(tDiffuse,vUv).g;c.b=texture2D(tDiffuse,vUv-o).b;
 c*=1.-r*.9;c+= (h(vUv*vec2(720.,1280.))-.5)*.06;c=mix(c,c*vec3(1.04,1.,.95),.5);gl_FragColor=vec4(c,1.);}`});
comp.addPass(film);comp.addPass(new OutputPass());

// camera path: steadicam keyframes [t, pos, lookAt]
const K=[[0,[0.05,1.55,-0.55],[0.02,1.45,-1.6]],[2.6,[0.1,1.6,0.6],[0.05,1.42,-1.6]],[4.2,[1.6,1.6,1.9],[2.4,1.5,-1.6]],[6.4,[4.4,1.6,1.4],[5,1.5,-1.6]],[7.6,[6.6,1.5,2.2],[7.8,3,-5]],[10,[8.6,1.3,2.6],[9.5,11,-6]]];
const ease=x=>x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2;
const P=new THREE.CatmullRomCurve3(K.map(k=>new THREE.Vector3(...k[1]))),L=new THREE.CatmullRomCurve3(K.map(k=>new THREE.Vector3(...k[2])));
function u(t){for(let i=0;i<K.length-1;i++){if(t<=K[i+1][0]){const a=K[i][0],b=K[i+1][0];return (i+ (t-a)/(b-a))/(K.length-1);}}return 1;}
const caps=[[0.3,3.0,'این برند <em>وجود ندارد</em>.<br>خیابانش واقعی است.','MIAMI'],[3.4,7.0,'برندهای ساختگیِ جی‌تی‌اِی ۶،<br>روی <em>خیابان‌های میامی</em>.','MIAMI'],[7.3,10,'ولی داخلِ بازی،<br>برند واقعی <em>تقریباً راه ندارد</em>.','MIAMI']];
const capEl=document.getElementById('cap'),tagEl=document.getElementById('tag');let curCap=-1;
function setCap(t){const i=caps.findIndex(c=>t>=c[0]&&t<c[1]);if(i!==curCap){curCap=i;capEl.innerHTML=i<0?'':caps[i][2].split(/(<br>)/).map(s=>s==='<br>'?s:s.replace(/(<em>.*?<\/em>|[^\s<]+)/g,'<span>$1</span>')).join('');tagEl.textContent=i<0?'':caps[i][3];}
 if(i<0)return;const sp=[...capEl.querySelectorAll('span')];sp.forEach((s,j)=>{const k=Math.min(1,Math.max(0,(t-caps[i][0]-j*0.09)/0.35)),out=Math.min(1,Math.max(0,(caps[i][1]-t)/0.25));const e=1-Math.pow(1-k,3);s.style.opacity=e*out;s.style.transform=`translateY(${(1-e)*18}px)`;s.style.filter=`blur(${(1-e)*6}px)`;});}
window.renderAt=(t)=>{const s=ease(Math.min(1,t/10))*0.15+u(t)*0.85;const p=P.getPoint(Math.min(1,u(t))),l=L.getPoint(Math.min(1,u(t)));
 // steadicam float
 p.x+=Math.sin(t*1.3)*.015+Math.sin(t*2.9)*.006;p.y+=Math.sin(t*1.7)*.012;cam.position.copy(p);cam.lookAt(l);cam.rotateZ(Math.sin(t*0.9)*.006);
 // focus follows the subject
 bokeh.uniforms.focus.value=p.distanceTo(l);film.uniforms.t.value=t;setCap(t);comp.render();};
window.ready=new Promise(r=>{THREE.DefaultLoadingManager.onLoad=()=>r(true);});

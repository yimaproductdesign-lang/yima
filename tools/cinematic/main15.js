import * as THREE from 'three';
import {EffectComposer} from 'three/addons/postprocessing/EffectComposer.js';
import {RenderPass} from 'three/addons/postprocessing/RenderPass.js';
import {BokehPass} from 'three/addons/postprocessing/BokehPass.js';
import {UnrealBloomPass} from 'three/addons/postprocessing/UnrealBloomPass.js';
import {ShaderPass} from 'three/addons/postprocessing/ShaderPass.js';
import {OutputPass} from 'three/addons/postprocessing/OutputPass.js';
import {RoomEnvironment} from 'three/addons/environments/RoomEnvironment.js';

const W=720,H=1280,T=15;
const renderer=new THREE.WebGLRenderer({antialias:true,preserveDrawingBuffer:true});
renderer.setSize(W,H);renderer.setPixelRatio(1);
renderer.toneMapping=THREE.ACESFilmicToneMapping;renderer.toneMappingExposure=1.0;
renderer.shadowMap.enabled=true;renderer.shadowMap.type=THREE.PCFSoftShadowMap;
document.getElementById('wrap').prepend(renderer.domElement);
const scene=new THREE.Scene();
const pm=new THREE.PMREMGenerator(renderer);scene.environment=pm.fromScene(new RoomEnvironment(),0.04).texture;
scene.fog=new THREE.Fog('#c9cdc8',16,70);
const cam=new THREE.PerspectiveCamera(40,W/H,0.05,250);
const lerp=(a,b,k)=>a+(b-a)*k, clamp=(x,a=0,b=1)=>Math.min(b,Math.max(a,x));
const ease=x=>x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2, smooth=x=>x*x*(3-2*x);

// sky dome: gradient that warms from noon to late afternoon
const skyU={top:{value:new THREE.Color('#6f9fc2')},hor:{value:new THREE.Color('#dfe6e2')}};
const sky=new THREE.Mesh(new THREE.SphereGeometry(200,32,16),new THREE.ShaderMaterial({side:THREE.BackSide,uniforms:skyU,depthWrite:false,fog:false,
 vertexShader:`varying vec3 p;void main(){p=normalize(position);gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}`,
 fragmentShader:`uniform vec3 top,hor;varying vec3 p;void main(){float k=pow(clamp(p.y,0.,1.),.55);gl_FragColor=vec4(mix(hor,top,k),1.);}`}));scene.add(sky);
const hemi=new THREE.HemisphereLight('#d6e6ef','#5b5047',0.75);scene.add(hemi);
const sun=new THREE.DirectionalLight('#fff3e0',2.8);sun.castShadow=true;sun.shadow.mapSize.set(2048,2048);sun.shadow.bias=-0.0004;
Object.assign(sun.shadow.camera,{left:-25,right:25,top:25,bottom:-25,far:80});scene.add(sun);scene.add(sun.target);

const tl=new THREE.TextureLoader();
const tex=(p,rep)=>{const t=tl.load(p);t.colorSpace=THREE.SRGBColorSpace;t.anisotropy=8;if(rep){t.wrapS=t.wrapT=THREE.RepeatWrapping;t.repeat.set(...rep);}return t;};
function canvasTex(w,h,draw,rep,srgb=true){const c=document.createElement('canvas');c.width=w;c.height=h;draw(c.getContext('2d'),w,h);const t=new THREE.CanvasTexture(c);if(srgb)t.colorSpace=THREE.SRGBColorSpace;if(rep){t.wrapS=t.wrapT=THREE.RepeatWrapping;t.repeat.set(...rep);}t.anisotropy=8;return t;}
let seed=11;const rnd=()=>{seed=(seed*16807)%2147483647;return seed/2147483647;};

// wet asphalt with darker damp patches (roughness map) + lane line
const asph=canvasTex(1024,1024,(g,w,h)=>{g.fillStyle='#2f3133';g.fillRect(0,0,w,h);for(let i=0;i<40000;i++){const v=35+rnd()*45;g.fillStyle=`rgba(${v},${v},${v+4},.55)`;g.fillRect(rnd()*w,rnd()*h,1.6,1.6);}},[10,10]);
const rough=canvasTex(512,512,(g,w,h)=>{g.fillStyle='#c8c8c8';g.fillRect(0,0,w,h);for(let i=0;i<18;i++){const x=rnd()*w,y=rnd()*h,r=30+rnd()*90;const gr=g.createRadialGradient(x,y,0,x,y,r);gr.addColorStop(0,'#202020');gr.addColorStop(1,'rgba(200,200,200,0)');g.fillStyle=gr;g.fillRect(x-r,y-r,2*r,2*r);}},[6,6],false);
const road=new THREE.Mesh(new THREE.PlaneGeometry(120,60),new THREE.MeshStandardMaterial({map:asph,roughnessMap:rough,roughness:1,metalness:.1,envMapIntensity:1.4}));
road.rotation.x=-Math.PI/2;road.position.set(10,0,20);road.receiveShadow=true;scene.add(road);
for(let x=-20;x<40;x+=4){const l=new THREE.Mesh(new THREE.PlaneGeometry(2,.12),new THREE.MeshStandardMaterial({color:'#d9d2b0',roughness:.7}));l.rotation.x=-Math.PI/2;l.position.set(x,0.005,2.9);scene.add(l);}
// sidewalk
const walkT=canvasTex(512,512,(g,w,h)=>{g.fillStyle='#c4bdb1';g.fillRect(0,0,w,h);for(let i=0;i<6000;i++){g.fillStyle=`rgba(90,80,70,${rnd()*.12})`;g.fillRect(rnd()*w,rnd()*h,2,2);}g.strokeStyle='rgba(70,62,55,.35)';g.lineWidth=2;for(let i=0;i<=8;i++){g.beginPath();g.moveTo(i*w/8,0);g.lineTo(i*w/8,h);g.stroke();}g.beginPath();g.moveTo(0,h/2);g.lineTo(w,h/2);g.stroke();},[16,1]);
const walk=new THREE.Mesh(new THREE.BoxGeometry(80,0.15,4.6),new THREE.MeshStandardMaterial({map:walkT,roughness:.85}));walk.position.set(10,0.075,-2.9);walk.receiveShadow=true;scene.add(walk);
const curb=new THREE.Mesh(new THREE.BoxGeometry(80,0.17,0.22),new THREE.MeshStandardMaterial({color:'#dcd6ca',roughness:.75}));curb.position.set(10,0.085,-0.6);curb.receiveShadow=true;scene.add(curb);

// buildings with the art-deco facade, tinted for variety
const fac=tex('img/facade.jpg');
function building(x,w,tint,depth=8){const h=w/0.671;const m=new THREE.MeshStandardMaterial({map:fac,color:tint,roughness:.9});
 const front=new THREE.Mesh(new THREE.PlaneGeometry(w,h),m);front.position.set(x,h/2+0.15,-5.2);front.receiveShadow=true;scene.add(front);
 const body=new THREE.Mesh(new THREE.BoxGeometry(w,h,depth),new THREE.MeshStandardMaterial({color:tint,roughness:.9}));body.position.set(x,h/2+0.15,-5.21-depth/2);body.castShadow=true;scene.add(body);
 const cor=new THREE.Mesh(new THREE.BoxGeometry(w+.2,.35,.5),new THREE.MeshStandardMaterial({color:'#efe7da',roughness:.8}));cor.position.set(x,h+0.3,-5.1);cor.castShadow=true;scene.add(cor);return h;}
building(-7.2,7.4,new THREE.Color(1,1,1));building(0.4,7.4,new THREE.Color(1,.93,.88));building(15.4,7.2,new THREE.Color(.9,.97,1));building(22.8,7.4,new THREE.Color(1,.97,.9));
// tall wrap building (real photo of the GTA VI wrap)
const wb=new THREE.Mesh(new THREE.BoxGeometry(7.2,26,8),new THREE.MeshStandardMaterial({color:'#d4ccbf',roughness:.85}));wb.position.set(8,13,-9.2);wb.castShadow=true;scene.add(wb);
const wrapP=new THREE.Mesh(new THREE.PlaneGeometry(6.6,11.5),new THREE.MeshStandardMaterial({map:tex('img/ph_wrap.jpg'),roughness:.6,envMapIntensity:.6}));wrapP.position.set(8,9.4,-5.18);scene.add(wrapP);
for(let i=0;i<9;i++){const m=new THREE.Mesh(new THREE.BoxGeometry(7.2,.12,.15),new THREE.MeshStandardMaterial({color:'#bdb5a8'}));m.position.set(8,15.5+i*1.15,-5.15);scene.add(m);}
// LED ticker on the next building
const tick=document.createElement('canvas');tick.width=1024;tick.height=512;const tg=tick.getContext('2d');const tickT=new THREE.CanvasTexture(tick);tickT.colorSpace=THREE.SRGBColorSpace;
function drawTick(v,a){tg.fillStyle='#07090b';tg.fillRect(0,0,1024,512);tg.globalAlpha=a;tg.fillStyle='#ffb347';tg.font='900 210px Helvetica, Arial';tg.textAlign='center';tg.fillText('$'+v.toFixed(2)+'B',512,270);
 tg.font='700 64px Helvetica, Arial';tg.fillStyle='#ffe2b8';tg.fillText('DAY ONE',512,370);tg.font='500 40px Helvetica, Arial';tg.fillStyle='#9fb0b8';tg.fillText('Take-Two',512,450);tg.globalAlpha=1;
 tg.fillStyle='rgba(0,0,0,.35)';for(let y=0;y<512;y+=6)tg.fillRect(0,y,1024,2);for(let x=0;x<1024;x+=6)tg.fillRect(x,0,2,512);tickT.needsUpdate=true;}
const ledBox=new THREE.Mesh(new THREE.BoxGeometry(4.3,2.3,.3),new THREE.MeshStandardMaterial({color:'#15181b',metalness:.6,roughness:.4}));ledBox.position.set(15.4,5.2,-5.0);scene.add(ledBox);
const led=new THREE.Mesh(new THREE.PlaneGeometry(4,2),new THREE.MeshBasicMaterial({map:tickT,toneMapped:false}));led.position.set(15.4,5.2,-4.84);scene.add(led);

// kiosks: steel body + backlit real photo + glass
function kiosk(x,img,ar){const g=new THREE.Group();const sh=2.0,sw=sh*ar;
 const steel=new THREE.MeshStandardMaterial({color:'#1a1d20',roughness:.3,metalness:.8});
 const body=new THREE.Mesh(new THREE.BoxGeometry(sw+.22,sh+.75,.36),steel);body.position.y=(sh+.75)/2;body.castShadow=true;g.add(body);
 const scr=new THREE.Mesh(new THREE.PlaneGeometry(sw,sh),new THREE.MeshBasicMaterial({map:tex(img),toneMapped:false,color:new THREE.Color(1.08,1.08,1.08)}));scr.position.set(0,.45+sh/2,.185);g.add(scr);
 const glass=new THREE.Mesh(new THREE.PlaneGeometry(sw,sh),new THREE.MeshPhysicalMaterial({color:'#fff',transparent:true,opacity:.12,roughness:0,metalness:1,envMapIntensity:1.5}));glass.position.set(0,.45+sh/2,.19);g.add(glass);
 g.position.set(x,.15,-1.5);scene.add(g);return g;}
kiosk(0,'img/ph_kowalski.jpg',950/1080);kiosk(4.2,'img/ph_weazel.jpg',614/1080);
// foreground: lamp posts, palms, a bench
const steelM=new THREE.MeshStandardMaterial({color:'#25292c',roughness:.35,metalness:.75});
[1.9,5.6,11.2].forEach(x=>{const p=new THREE.Mesh(new THREE.CylinderGeometry(.06,.085,6.5,16),steelM);p.position.set(x,3.25,-.85);p.castShadow=true;scene.add(p);
 const a=new THREE.Mesh(new THREE.CylinderGeometry(.04,.04,1.5,8),steelM);a.rotation.x=Math.PI/2;a.position.set(x,6.4,-.15);scene.add(a);
 const lamp=new THREE.Mesh(new THREE.BoxGeometry(.25,.12,.5),steelM);lamp.position.set(x,6.35,.55);scene.add(lamp);});
const barkT=canvasTex(128,512,(g,w,h)=>{g.fillStyle='#8a755d';g.fillRect(0,0,w,h);for(let y=0;y<h;y+=14){g.fillStyle=`rgba(60,48,36,${.4+rnd()*.3})`;g.fillRect(0,y,w,4);}});
const frond=new THREE.MeshStandardMaterial({color:'#4f7a3f',roughness:.8,side:THREE.DoubleSide});
function palm(x,z,hgt){const t=new THREE.Mesh(new THREE.CylinderGeometry(.14,.24,hgt,14),new THREE.MeshStandardMaterial({map:barkT,roughness:1}));t.position.set(x,hgt/2,z);t.rotation.z=.04;t.castShadow=true;scene.add(t);
 for(let i=0;i<11;i++){const f=new THREE.Mesh(new THREE.PlaneGeometry(.55,3.2,1,6),frond);const pos=f.geometry.attributes.position;for(let j=0;j<pos.count;j++){const y=pos.getY(j);pos.setZ(j,-Math.pow((y+1.6)/3.2,2)*1.1);}f.geometry.computeVertexNormals();
  f.position.set(x+.1,hgt,z);f.rotation.set(-Math.PI/2+.5,i*Math.PI*2/11,0);f.translateY(1.5);f.castShadow=true;scene.add(f);}}
palm(2.9,-.95,7.5);palm(9.6,-.95,8.2);palm(-3.5,-.95,7.8);palm(13.8,-.95,7.4);
// passers-by: soft silhouettes that cross close to the lens (out of focus)
const ped=[];function person(c){const g=new THREE.Group();const m=new THREE.MeshStandardMaterial({color:c,roughness:.9});
 const b=new THREE.Mesh(new THREE.CapsuleGeometry(.2,.9,6,12),m);b.position.y=1.05;g.add(b);const h=new THREE.Mesh(new THREE.SphereGeometry(.12,16,12),new THREE.MeshStandardMaterial({color:'#3a2c24',roughness:.8}));h.position.y=1.82;g.add(h);
 g.traverse(o=>o.castShadow=true);scene.add(g);ped.push(g);return g;}

// the truck: cab + trailer with the real GTA Transport side
const truck=new THREE.Group();const blue=new THREE.MeshStandardMaterial({color:'#1f3fa8',roughness:.35,metalness:.3});
const trailer=new THREE.Mesh(new THREE.BoxGeometry(6.2,2.7,2.4),blue);trailer.position.set(-.8,1.95,0);trailer.castShadow=true;truck.add(trailer);
const side=new THREE.Mesh(new THREE.PlaneGeometry(6.2,2.7),new THREE.MeshStandardMaterial({map:tex('img/trailer.jpg'),roughness:.4}));side.position.set(-.8,1.95,1.205);truck.add(side);
const cab=new THREE.Mesh(new THREE.BoxGeometry(1.9,2.4,2.3),new THREE.MeshStandardMaterial({color:'#e9ecef',roughness:.3,metalness:.4}));cab.position.set(3.4,1.6,0);cab.castShadow=true;truck.add(cab);
const wind=new THREE.Mesh(new THREE.PlaneGeometry(2.0,1.0),new THREE.MeshStandardMaterial({color:'#111820',roughness:.05,metalness:.9}));wind.rotation.y=Math.PI/2;wind.position.set(4.36,2.2,0);truck.add(wind);
[[-2.8],[-1.6],[3.2]].forEach(([x])=>[1.1,-1.1].forEach(z=>{const wh=new THREE.Mesh(new THREE.CylinderGeometry(.48,.48,.32,24),new THREE.MeshStandardMaterial({color:'#111',roughness:.6}));wh.rotation.x=Math.PI/2;wh.position.set(x,.48,z);truck.add(wh);}));
const hl=new THREE.MeshBasicMaterial({color:new THREE.Color(3,2.8,2.4),toneMapped:false});[.75,-.75].forEach(z=>{const h=new THREE.Mesh(new THREE.CircleGeometry(.16,20),hl);h.rotation.y=Math.PI/2;h.position.set(4.37,.95,z);truck.add(h);});
const beam=new THREE.SpotLight('#fff0d8',30,25,.45,.6);beam.position.set(4.4,1,0);truck.add(beam);const bt=new THREE.Object3D();bt.position.set(12,0,0);truck.add(bt);beam.target=bt;
truck.position.set(-30,0,.9);scene.add(truck);

// post: DOF, bloom, grade + grain + vignette + slight chromatic aberration + halation
const comp=new EffectComposer(renderer);comp.addPass(new RenderPass(scene,cam));
const bokeh=new BokehPass(scene,cam,{focus:3,aperture:0.006,maxblur:0.014});comp.addPass(bokeh);
comp.addPass(new UnrealBloomPass(new THREE.Vector2(W,H),0.32,0.7,0.82));
const film=new ShaderPass({uniforms:{tDiffuse:{value:null},t:{value:0},warm:{value:0}},vertexShader:`varying vec2 vUv;void main(){vUv=uv;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}`,
 fragmentShader:`uniform sampler2D tDiffuse;uniform float t,warm;varying vec2 vUv;float h(vec2 p){return fract(sin(dot(p,vec2(12.9898,78.233))+t*61.)*43758.5453);}
 void main(){vec2 d=vUv-.5;float r=dot(d,d);vec2 o=d*.003;vec3 c;c.r=texture2D(tDiffuse,vUv+o).r;c.g=texture2D(tDiffuse,vUv).g;c.b=texture2D(tDiffuse,vUv-o).b;
 float l=dot(c,vec3(.299,.587,.114));c=mix(vec3(l),c,.9);           // slight desat
 c=mix(c,c*vec3(1.06,1.0,.9),warm);c+=vec3(.012,.008,.02)*(1.-l);     // teal-ish shadows, warm highs
 c*=1.-r*1.05;c+=(h(vUv*vec2(720.,1280.))-.5)*.055;gl_FragColor=vec4(c,1.);}`});
comp.addPass(film);comp.addPass(new OutputPass());

// steadicam keyframes [t, pos, look]
const K=[[0,[0.05,1.42,-0.5],[0.02,1.42,-1.5]],[3,[0.35,1.55,0.95],[0.2,1.42,-1.5]],[5,[2.3,1.6,1.5],[4.1,1.45,-1.5]],[7,[3.9,1.55,1.25],[4.2,1.45,-1.5]],
 [8.6,[5.6,1.4,2.0],[7.6,4.2,-5.2]],[10.2,[6.9,1.3,2.5],[8.2,10.5,-5.2]],[11.6,[8.6,1.45,2.6],[14.6,5.6,-4.8]],[12.8,[9.4,1.5,2.8],[15.2,5.2,-4.8]],[14.0,[9.9,1.5,4.4],[6.2,1.9,1.5]],[15,[9.6,1.5,6.6],[5.4,2.0,2.1]]];
const P=new THREE.CatmullRomCurve3(K.map(k=>new THREE.Vector3(...k[1])),false,'centripetal'),L=new THREE.CatmullRomCurve3(K.map(k=>new THREE.Vector3(...k[2])),false,'centripetal');
function u(t){for(let i=0;i<K.length-1;i++){if(t<=K[i+1][0]){const a=K[i][0],b=K[i+1][0];return (i+smooth((t-a)/(b-a))*.5+((t-a)/(b-a))*.5)/(K.length-1);}}return 1;}
// captions
const caps=[[0.35,3.0,'این برند <em>وجود ندارد</em>.<br>خیابانش واقعی است.','MIAMI'],[3.35,7.0,'برندهای ساختگیِ جی‌تی‌اِی ۶،<br>روی <em>خیابان‌های میامی</em>.','MIAMI'],
 [7.3,10.0,'ولی داخلِ بازی،<br>برند واقعی <em>تقریباً راه ندارد</em>.','MIAMI'],[10.25,12.5,'و روز اول،<br><em>۳٫۷۹ میلیارد دلار</em> فروخت.','TAKE-TWO'],[12.75,15.2,'پس از <em>درِ پشتی</em> آمدند.','']];
const capEl=document.getElementById('cap'),tagEl=document.getElementById('tag');let curCap=-2;
function setCap(t){const i=caps.findIndex(c=>t>=c[0]&&t<c[1]);if(i!==curCap){curCap=i;capEl.innerHTML=i<0?'':caps[i][2].split(/(<br>)/).map(s=>s==='<br>'?s:s.replace(/(<em>.*?<\/em>|[^\s<]+)/g,'<span>$1</span>')).join('');tagEl.textContent=i<0?'':caps[i][3];}
 if(i<0){tagEl.style.opacity=0;return;}const out=clamp((caps[i][1]-t)/0.28);tagEl.style.opacity=.8*out;
 [...capEl.querySelectorAll('span')].forEach((s,j)=>{const k=clamp((t-caps[i][0]-j*0.085)/0.38),e=1-Math.pow(1-k,3);s.style.opacity=e*out;s.style.transform=`translateY(${(1-e)*20}px)`;s.style.filter=`blur(${(1-e)*7+(1-out)*4}px)`;});}

window.renderAt=(t)=>{
 const day=clamp(t/15);sun.position.set(lerp(-6,-22,day),lerp(18,7,day),lerp(10,6,day));sun.target.position.set(6,0,-2);
 sun.color.set('#fff3e0').lerp(new THREE.Color('#ffc58a'),day);sun.intensity=lerp(2.9,2.2,day);hemi.intensity=lerp(.8,.55,day);
 skyU.top.value.set('#6f9fc2').lerp(new THREE.Color('#7f8fb0'),day);skyU.hor.value.set('#dfe6e2').lerp(new THREE.Color('#f1c79c'),day);scene.fog.color.copy(skyU.hor.value);
 film.uniforms.warm.value=lerp(.15,.85,day);film.uniforms.t.value=t;
 const v=clamp((t-10.4)/1.6);drawTick(3.79*(1-Math.pow(1-v,3)),clamp((t-9.6)/.6));
 // passers-by crossing near the lens
 ped.forEach((p,i)=>{p.children[0].position.y=1.05+Math.abs(Math.sin(t*6+i))*.03;});
 // truck rolls in from the left and slows down
 const kt=clamp((t-11.8)/3.2);truck.position.x=lerp(-14,7.5,1-Math.pow(1-kt,2.2));
 const p=P.getPoint(u(t)),l=L.getPoint(u(t));p.x+=Math.sin(t*1.3)*.012+Math.sin(t*3.1)*.005;p.y+=Math.sin(t*1.7)*.01;cam.position.copy(p);cam.lookAt(l);cam.rotateZ(Math.sin(t*.8)*.007);
 bokeh.uniforms.focus.value=p.distanceTo(l);setCap(t);comp.render();};
window.ready=new Promise(r=>{THREE.DefaultLoadingManager.onLoad=()=>r(true);});

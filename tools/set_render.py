"""One-take set renderer (owner rule 2026-12-02: one continuous camera move over ONE painted set).
Usage: python3 tools/set_render.py drafts/DATE/set_reel.json fa|en out/
The camera flies over a single upscaled plate (Catmull-Rom path through keyframes [t, cx, cy, zoom] in plate px;
zoom 1 = plate height fills the 1920 px frame). Overlays (handwriting, prints, clay) live in plate coordinates and
move with the camera; text sits on a screen layer. Overlays step at 12 fps (stop-motion feel); the camera is smooth.
A 0.4 s hook cover is prepended (frame 0 = hook). Writes out/<id>/<id>.mp4, cover.png, render_report.json."""
import json, sys, pathlib, subprocess, shutil
import numpy as np
from playwright.sync_api import sync_playwright

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
import reel_music  # noqa: E402

W, H, FPS, COVER_S = 1080, 1920, 30, 0.4


def md(s):
    import re
    return re.sub(r"\*(.+?)\*", r'<span class="k">\1</span>', s)


def page_html(spec, lang):
    def uri(p): return (ROOT / p).as_uri()
    fa = lang == "fa"
    beats = [dict(big=b.get("big", False), t=b["t"], lines=[md(x) for x in b[lang]], tag=b.get("tag", ""), end=b.get("end", False),
                  sub=b.get(f"sub_{lang}", ""), sub_until=b.get("sub_until", b["t"][1]), credit=b.get(f"credit_{lang}", ""))
             for b in spec["beats"]]
    cov = spec["cover"][lang]
    data = dict(cam=spec["camera"], beats=beats, ov=spec["overlays"], plate=spec["plate"], lang=lang,
                cover=dict(kicker=cov["kicker"], title=[md(x) for x in cov["title"]], cam=spec["cover"]["camera"]))
    return f"""<!doctype html><html lang="{lang}" dir="{'rtl' if fa else 'ltr'}"><head><meta charset="utf-8"><style>
@font-face{{font-family:Doran;font-weight:800;src:url('{uri("assets/fonts/DoranFaNum-ExtraBold.ttf")}')}}
@font-face{{font-family:Doran;font-weight:500;src:url('{uri("assets/fonts/DoranFaNum-Medium.ttf")}')}}
@font-face{{font-family:Heros;font-weight:700;src:url('{uri("assets/fonts/helvetica/texgyreheros-bold.otf")}')}}
@font-face{{font-family:Heros;font-weight:400;src:url('{uri("assets/fonts/helvetica/texgyreheros-regular.otf")}')}}
html,body{{margin:0;background:#000;width:{W}px;height:{H}px;overflow:hidden}}
#c{{position:absolute;inset:0}}
#shade{{position:absolute;left:0;right:0;top:0;height:1050px;background:linear-gradient(180deg,rgba(6,9,11,.86) 0%,rgba(6,9,11,.62) 34%,rgba(6,9,11,0) 100%)}}
#txt{{position:absolute;top:150px;left:96px;right:96px;font-family:{'Doran' if fa else 'Heros'};font-weight:{800 if fa else 700};color:#F3F0E9;
  font-size:{62 if fa else 64}px;line-height:1.42;{'letter-spacing:-.01em;' if not fa else ''}}}
#txt .l{{opacity:0;will-change:transform;text-wrap:balance}}
#txt.big{{font-size:{86 if fa else 88}px}}
#txt.end{{font-size:{98 if fa else 100}px}}
.k{{background:linear-gradient(transparent 60%,rgba(53,108,124,.95) 60%,rgba(53,108,124,.95) 94%,transparent 94%);padding:0 .08em}}
#sub,#cred{{position:absolute;left:96px;right:96px;font-family:{'Doran' if fa else 'Heros'};font-weight:500;font-size:{36 if fa else 34}px;color:#bfe3ea;opacity:0;line-height:1.5}}
#tag{{position:absolute;bottom:430px;{'left' if fa else 'right'}:96px;direction:ltr;font:400 28px/1 Heros;color:#F3F0E9;background:rgba(0,0,0,.55);padding:10px 14px;border-radius:6px;opacity:0}}
#sig{{position:absolute;top:1560px;left:0;right:0;text-align:center;font-family:{'Doran' if fa else 'Heros'};font-weight:500;font-size:38px;color:#F3F0E9;opacity:0}}
#cover{{position:absolute;inset:0;display:none}}
#cover .kick{{position:absolute;top:230px;left:96px;right:96px;font-family:{'Doran' if fa else 'Heros'};font-weight:500;font-size:44px;color:#bfe3ea}}
#cover .ti div{{white-space:nowrap}}
#cover .ti{{position:absolute;top:330px;left:96px;right:96px;font-family:{'Doran' if fa else 'Heros'};font-weight:800;font-size:{150 if fa else 144}px;line-height:1.18;color:#F3F0E9}}
</style></head><body>
<canvas id="c" width="{W}" height="{H}"></canvas><div id="shade"></div>
<div id="txt"></div><div id="sub"></div><div id="cred"></div><div id="tag"></div><div id="sig">{'بهنود کاویان' if fa else 'Behnood Kavian'}</div>
<div id="cover"><div class="kick"></div><div class="ti"></div></div>
<script>
const D={json.dumps(data, ensure_ascii=False)};
const P=D.plate, FA=D.lang==='fa';
const IM={{}};
function load(k,src){{return new Promise(r=>{{const i=new Image();i.onload=()=>{{IM[k]=i;r()}};i.onerror=()=>r();i.src=src}})}}
window.ready=Promise.all([load('plate','{uri(spec["plate"]["src"])}'),load('print','{uri(spec["overlays"]["print"]["src"])}'),
  load('clay','{uri(spec["overlays"]["clay"]["src"])}'),load('logo','{uri(spec["overlays"]["logo"]["src"])}'),load('grain','{uri("assets/fx/grain.png")}'),
  document.fonts.load('800 60px Doran','سلام'),document.fonts.load('500 30px Doran','سلام'),document.fonts.load('700 60px Heros','A'),document.fonts.load('400 30px Heros','A')]);
const ctx=document.getElementById('c').getContext('2d');
const clamp=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)), ease=x=>1-Math.pow(1-x,3);
function cr(p0,p1,p2,p3,u){{const u2=u*u,u3=u2*u;return .5*((2*p1)+(-p0+p2)*u+(2*p0-5*p1+4*p2-p3)*u2+(-p0+3*p1-3*p2+p3)*u3);}}
function cam(t){{const K=D.cam;let i=0;while(i<K.length-2&&t>=K[i+1][0])i++;
  const a=K[Math.max(0,i-1)],b=K[i],c=K[i+1],d=K[Math.min(K.length-1,i+2)];
  const u=clamp((t-b[0])/(c[0]-b[0]));const s=u*u*(3-2*u)*.35+u*.65; // gentle ease, never a full stop
  return [cr(a[1],b[1],c[1],d[1],s),cr(a[2],b[2],c[2],d[2],s),Math.exp(cr(Math.log(a[3]),Math.log(b[3]),Math.log(c[3]),Math.log(d[3]),s))];}}
function setView(cx,cy,z,t){{
  const s={H}*z/P.h, ww={W}/s; cx=clamp(cx,ww/2,P.w-ww/2);
  cx+=Math.sin(t*0.9)*0.5/z; cy+=Math.sin(t*0.7+1)*0.4/z; // steadicam breathing
  const dx={W}/2-cx*s, dy={H}/2-cy*s;
  ctx.setTransform(1,0,0,1,0,0);
  const py=dy+P.h*s*0.5; ctx.fillStyle=P.top;ctx.fillRect(0,0,{W},Math.max(0,py));ctx.fillStyle=P.bottom;ctx.fillRect(0,py,{W},{H});
  ctx.imageSmoothingQuality='high';
  ctx.drawImage(IM.plate,dx,dy,P.w*s,P.h*s);
  ctx.setTransform(s,0,0,s,dx,dy);return s;}}
const step=t=>Math.floor(t*12)/12;
function writeOn(text,x,y,size,rot,t0,t,font,color){{ // handwriting revealed left->right (or right->left in Persian)
  const u=clamp((step(t)-t0)/0.6);if(u<=0)return;const rtl=/[\\u0600-\\u06FF]/.test(text);
  ctx.save();ctx.translate(x,y);ctx.rotate(rot*Math.PI/180);ctx.font=font.replace('S',size);ctx.textAlign='center';ctx.textBaseline='middle';
  ctx.direction=rtl?'rtl':'ltr';const w=ctx.measureText(text).width+2;ctx.beginPath();
  if(rtl)ctx.rect(w/2-w*u,-size,w*u,size*2);else ctx.rect(-w/2,-size,w*u,size*2);ctx.clip();
  ctx.fillStyle=color;ctx.fillText(text,0,0);ctx.restore();}}
function overlays(t){{const O=D.ov;
  const bk=O.book,bw=O.book[D.lang];
  writeOn(bw[0],bk.left[0],bk.left[1],bk.size,bk.left[2],bk.t0,t,FA?'800 Spx Doran':'700 Spx Heros','rgba(38,30,24,.88)');
  writeOn(bw[1],bk.right[0],bk.right[1],FA?bk.size*0.8:bk.size*0.85,bk.right[2],bk.t0+0.6,t,FA?'800 Spx Doran':'700 Spx Heros','rgba(38,30,24,.88)');
  for(const n of O.notes){{const L=n[D.lang];L.forEach((line,i)=>{{const rtl=/[\\u0600-\\u06FF]/.test(line);
    writeOn(line,n.x,n.y-(L.length-1)*4+i*8,rtl?7.4:6.6,n.rot,n.t0+i*0.5,t,rtl?'800 Spx Doran':'700 Spx Heros','rgba(30,30,34,.9)');}});}}
  const p=O.print;if(step(t)>=p.t0&&IM.print){{const h=p.w*IM.print.height/IM.print.width,k=step(t)<p.t0+.17?1.15:1;
    ctx.save();ctx.translate(p.x,p.y);ctx.rotate(p.rot*Math.PI/180);ctx.scale(k,k);ctx.shadowColor='rgba(0,0,0,.55)';ctx.shadowBlur=4;ctx.shadowOffsetY=1.5;
    ctx.fillStyle='#f4f1ea';ctx.fillRect(-p.w/2-3,-h/2-3,p.w+6,h+6);ctx.shadowColor='transparent';ctx.drawImage(IM.print,-p.w/2,-h/2,p.w,h);
    ctx.fillStyle='#b8322c';ctx.beginPath();ctx.arc(0,-h/2-1,2.2,0,7);ctx.fill();ctx.restore();}}
  const c=O.clay;if(step(t)>=c.t0&&IM.clay){{const k=step(t)-c.t0,st=k<.17?0:k<.34?1:2,off=[-16,-6,0][st],sc=[1.06,1.02,1][st];
    const h=c.w*IM.clay.height/IM.clay.width;ctx.save();ctx.fillStyle='rgba(0,0,0,'+[.12,.25,.38][st]+')';ctx.beginPath();ctx.ellipse(c.x,c.y+h*.42,c.w*.5,h*.16,0,0,7);ctx.fill();
    ctx.translate(c.x,c.y+off);ctx.scale(sc,sc);ctx.drawImage(IM.clay,-c.w/2,-h/2,c.w,h);ctx.restore();}}
}}
function post(t){{ctx.setTransform(1,0,0,1,0,0);
  const g=ctx.createRadialGradient({W/2},{H*0.52},{H*0.25},{W/2},{H*0.52},{H*0.75});g.addColorStop(0,'rgba(0,0,0,0)');g.addColorStop(1,'rgba(0,0,0,.55)');ctx.fillStyle=g;ctx.fillRect(0,0,{W},{H});
  if(IM.grain){{ctx.globalAlpha=.07;ctx.globalCompositeOperation='overlay';const f=Math.floor(t*24),ox=(f*137)%300,oy=(f*71)%300;
    const pat=ctx.createPattern(IM.grain,'repeat');ctx.translate(-ox,-oy);ctx.fillStyle=pat;ctx.fillRect(0,0,{W}+300,{H}+300);ctx.setTransform(1,0,0,1,0,0);
    ctx.globalAlpha=1;ctx.globalCompositeOperation='source-over';}}}}
let curBeat=-1;const txt=document.getElementById('txt'),sub=document.getElementById('sub'),cred=document.getElementById('cred'),tag=document.getElementById('tag'),sig=document.getElementById('sig');
function texts(t){{const B=D.beats;let i=B.findIndex(b=>t>=b.t[0]&&t<b.t[1]);if(i<0)i=B.length-1;const b=B[i];
  if(i!==curBeat){{curBeat=i;txt.className=b.end?'end':(b.big?'big':'');txt.innerHTML=b.lines.map(l=>`<div class="l">${{l}}</div>`).join('');sub.innerHTML=b.sub;cred.innerHTML=b.credit;tag.textContent=b.tag;}}
  const ls=txt.querySelectorAll('.l');const last=i===B.length-1;
  ls.forEach((l,j)=>{{const d0=i===0?-0.05:0.2,dj=i===0?0.12:0.2;const a=ease(clamp((t-b.t[0]-d0-dj*j)/0.4)),o=last?1:clamp((b.t[1]-0.12-t)/0.25);l.style.opacity=Math.min(a,o);l.style.transform=`translateY(${{(1-a)*26}}px)`;}});
  const bottom=150+txt.offsetHeight+30;sub.style.top=bottom+'px';cred.style.top=bottom+'px';
  const sEnd=b.sub_until;sub.style.opacity=b.sub?Math.min(ease(clamp((t-b.t[0]-0.9)/0.4)),clamp((sEnd-0.1-t)/0.3)):0;
  if(b.sub&&t>=b.t[1]){{sub.style.opacity=clamp((sEnd-0.1-t)/0.3);}}
  cred.style.opacity=b.credit?Math.min(ease(clamp((t-b.t[0]-1.0)/0.4)),clamp((b.t[1]-0.12-t)/0.25)):0;
  tag.style.opacity=b.tag?Math.min(ease(clamp((t-b.t[0]-0.5)/0.4)),clamp((b.t[1]-0.12-t)/0.25))*0.95:0;
  sig.style.opacity=last?ease(clamp((t-b.t[0]-0.6)/0.5)):0;}}
function logo(t){{const B=D.beats,b=B[B.length-1];const a=ease(clamp((t-b.t[0]-0.4)/0.5));if(a<=0||!IM.logo)return;
  ctx.setTransform(1,0,0,1,0,0);ctx.globalAlpha=a;const h=150,w=h*IM.logo.width/IM.logo.height;ctx.drawImage(IM.logo,{W/2}-w/2,1390,w,h);ctx.globalAlpha=1;}}
let subHold=null;
window.render=function(t){{document.getElementById('cover').style.display='none';txt.style.opacity='';
  // the platform sub-line of beat 1 is held into beat 2
  const [cx,cy,z]=cam(t);setView(cx,cy,z,t);overlays(t);post(t);texts(t);logo(t);
  const b0=D.beats[0];if(t>=b0.t[1]&&t<b0.sub_until){{sub.innerHTML=b0.sub;sub.style.top='560px';sub.style.opacity=clamp((b0.sub_until-0.1-t)/0.3);}}
}};
window.renderCover=function(){{const c=D.cover;setView(c.cam[0],c.cam[1],c.cam[2],0);post(0);
  ['txt','sub','cred','tag','sig'].forEach(k=>document.getElementById(k).style.opacity=0);
  const cv=document.getElementById('cover');cv.style.display='block';cv.querySelector('.kick').textContent=c.kicker;const ti=cv.querySelector('.ti');ti.innerHTML=c.title.map(x=>`<div>${{x}}</div>`).join('');let fs=150;ti.style.fontSize=fs+'px';while(fs>110&&[...ti.children].some(d=>d.scrollWidth>888)){{fs-=4;ti.style.fontSize=fs+'px';}}}};
window.measure=function(){{const r=[...document.querySelectorAll('#txt .l,#sub,#cred,#tag')].filter(e=>e.innerHTML).map(e=>{{const b=e.getBoundingClientRect();return [e.id||'l',b.left,b.top,b.right,b.bottom];}});return r;}};
</script></body></html>"""


def audio(spec, total, path):
    SR = reel_music.SR
    mus, beat = reel_music.compose(total, spec["music"]["mood"], spec["music"]["drop_at"] + COVER_S)
    n = int((total + 1.0) * SR); x = np.zeros(n); x[:min(n, len(mus))] = mus[:n]
    rng = np.random.default_rng(7); fx = np.zeros(n)
    def put(sig, t, g):
        i = int(t * SR); m = min(len(sig), n - i)
        if m > 0: fx[i:i + m] += sig[:m] * g
    def click():
        m = int(.05 * SR); e = np.exp(-np.arange(m) / SR / .004); s = rng.standard_normal(m) * e
        s = reel_music.filt(s, 2500, "high"); s2 = np.zeros(int(.09 * SR)); s2[:m] += s; s2[int(.035 * SR):int(.035 * SR) + m] += s * .6
        return s2
    S = spec["sfx"]; o = COVER_S
    for t in S["clicks"]: put(click(), t + o, .55)
    t0, t1 = S["ticks"]; t = t0
    while t < t1:  # stopwatch ticks, speeding up
        m = int(.012 * SR); put(reel_music.filt(rng.standard_normal(m), 4000, "high") * np.exp(-np.arange(m) / SR / .002), t + o, .35)
        t += 0.5 - 0.38 * (t - t0) / (t1 - t0)
    a, b = S["dip"]; g = np.ones(n); ia, ib = int((a + o) * SR), int((b + o) * SR); r = int(.25 * SR)
    g[ia:ib] = .4; g[ia:ia + r] = np.linspace(1, .4, r); g[ib - r:ib] = np.linspace(.4, 1, r); x *= g
    m = int(2.4 * SR); tt = np.arange(m) / SR; put(np.sin(2 * np.pi * 55 * tt) * np.exp(-tt / .9) * (1 - np.exp(-tt / .01)), S["low_note"] + o, .5)
    a, b = S["pencil"]; t = a
    while t < b:  # pencil scratches
        m = int(rng.uniform(.12, .3) * SR); s = reel_music.filt(rng.standard_normal(m), 1800, "high") * np.sin(np.linspace(0, np.pi, m)) ** 2
        put(s, t + o, .08); t += rng.uniform(.25, .6)
    m = int(3.5 * SR); tt = np.arange(m) / SR
    put(sum(np.sin(2 * np.pi * f * tt) for f in (196, 246.9, 293.7)) / 3 * np.exp(-tt / 1.4) * (1 - np.exp(-tt / .03)), S["end_note"] + o, .3)
    y = reel_music.master(x + fx)
    fade = int(.6 * SR); end = int((total) * SR); y = y[:end]; y[-fade:] *= np.linspace(1, 0, fade)
    from scipy.io import wavfile
    wavfile.write(path, SR, (np.stack([y, y], 1) * 32767).astype(np.int16))


def main(spec_path, lang, out_dir):
    spec = json.loads(pathlib.Path(spec_path).read_text(encoding="utf8"))
    rid = f"{spec['date']}_set_{lang}"
    out = pathlib.Path(out_dir).resolve() / rid
    if out.exists(): shutil.rmtree(out)
    (out / "frames").mkdir(parents=True)
    (out / "reel.html").write_text(page_html(spec, lang), encoding="utf8")
    dur = spec["duration"]; total = dur + COVER_S
    rep = {"id": rid, "lang": lang, "duration": total, "fps": FPS, "size": [W, H], "text_boxes": {}}
    with sync_playwright() as pw:
        br = pw.chromium.launch()
        page = br.new_context(viewport={"width": W, "height": H}).new_page()
        page.goto((out / "reel.html").as_uri()); page.evaluate("window.ready"); page.wait_for_timeout(400)
        page.evaluate("renderCover()"); page.screenshot(path=str(out / "cover.png"))
        nc = int(COVER_S * FPS)
        for i in range(nc): shutil.copy(out / "cover.png", out / "frames" / f"{i:05d}.png")
        for b in spec["beats"]:
            page.evaluate(f"render({b['t'][1] - 0.3})"); rep["text_boxes"][str(b["t"][0])] = page.evaluate("measure()")
        page.evaluate("curBeat=-1")
        for k in range(int(dur * FPS)):
            page.evaluate(f"render({k / FPS})")
            page.screenshot(path=str(out / "frames" / f"{nc + k:05d}.jpg"), type="jpeg", quality=93)
        br.close()
    # cover frames are png; convert to jpg for one sequence
    from PIL import Image
    for i in range(int(COVER_S * FPS)):
        Image.open(out / "frames" / f"{i:05d}.png").convert("RGB").save(out / "frames" / f"{i:05d}.jpg", quality=93); (out / "frames" / f"{i:05d}.png").unlink()
    audio(spec, total, str(out / "audio.wav"))
    mp4 = out / f"{rid}.mp4"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-framerate", str(FPS), "-i", str(out / "frames" / "%05d.jpg"), "-i", str(out / "audio.wav"),
                    "-c:v", "libx264", "-preset", "veryfast", "-crf", "19", "-maxrate", "16M", "-bufsize", "32M", "-pix_fmt", "yuv420p",
                    "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", "-shortest", str(mp4)], check=True)
    shutil.rmtree(out / "frames")
    # checks: text inside the safe area (x 96..984, y < 1560), duration 40-60 s
    bad = [(k, b) for k, v in rep["text_boxes"].items() for b in v if b[1] < 90 or b[3] > 990 or b[4] > 1560]
    rep["checks"] = {"duration_ok": 40 <= total <= 60, "text_in_safe_area": not bad, "violations": bad}
    (out / "render_report.json").write_text(json.dumps(rep, ensure_ascii=False, indent=1), encoding="utf8")
    print("rendered", mp4, f"{total:.1f}s", mp4.stat().st_size // 1024, "KB", rep["checks"])


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2], sys.argv[3] if len(sys.argv) > 3 else "out")

#!/usr/bin/env python3
"""
Shared UI for the three tool pages (Dice Roller, Coin Flip, Number Cup Shuffle).
They now use the same layout as the main number generator:
   hero -> result card (animated stage, big result, GO button, recent draws) -> settings card -> FAQ text
Imported by tools_text.py.  Order of every list: en, fr, ru, ja, fil, hi, de, es, pt, id, ar
"""
import html
import json
from pathlib import Path

LANGS = ["en", "fr", "ru", "ja", "fil", "hi", "de", "es", "pt", "id", "ar"]

SOUND = ["Sound", "Son", "Звук", "サウンド", "Tunog", "ध्वनि", "Ton", "Sonido", "Som", "Suara", "الصوت"]

# strings the main page already has (history, skip button, options ...) are re-used from template.html
_KEYS = ["hist", "hclear", "hcopyall", "hcopied", "hcopy", "rskip", "qskip", "opts", "ready"]


def _template_D():
    src = (Path(__file__).resolve().parent / "template.html").read_text(encoding="utf-8")
    a = src.index("var D=") + len("var D=")
    b = src.index("},LS=[", a) + 1
    return json.loads(src[a:b])


_D = _template_D()
for _k in _KEYS:
    assert len(_D[_k]) == 11, _k
assert len(SOUND) == 11


def common(i):
    d = {k: _D[k][i] for k in _KEYS}
    d["sound"] = SOUND[i]
    return d


# ------------------------------------------------------------------------------------------ CSS
CSS = r"""
<style>
.tback{margin:0 0 2px;font-size:.9rem}
.tback a{color:var(--mute);font-weight:700;text-decoration:none}
.tback a:hover{color:var(--brand);text-decoration:underline}
.card.tool .go{text-transform:uppercase}
.card.tset .grp:first-child,.setbox .grp:first-child{margin-top:0}
.chips.grid{display:grid;grid-template-columns:repeat(6,minmax(0,1fr));gap:8px}
.chips.grid .mode span{width:100%;justify-content:center;padding:0 6px}
.chips.g3{grid-template-columns:repeat(3,minmax(0,1fr))}
.chips.g2{grid-template-columns:repeat(2,minmax(0,1fr))}
.hint.pk{color:var(--brand);font-weight:800;font-size:1.2rem}
.big.word{font-size:clamp(2.6rem,11vw,5rem)}
.stage.tstage[data-m=dice] .s-dice,.stage.tstage[data-m=coin] .s-coin,.stage.tstage[data-m=cups] .s-cups{display:flex}
.s-dice,.s-coin,.s-cups{position:relative;width:100%;height:100%;align-items:center;justify-content:center}
html[dir=rtl] .s-dice,html[dir=rtl] .s-coin,html[dir=rtl] .s-cups{direction:ltr}
.stage.tstage[data-m=cups]{height:auto;min-height:250px;padding:12px 6px}
.stage.tstage[data-m=cups] .s-cups{height:auto}

/* ---------- dice (true 3D polyhedra: D4 D6 D8 D10 D12 D20) ---------- */
.stage.tstage[data-m=dice]{height:360px}
.dfloor{position:absolute;left:6%;right:6%;bottom:56px;height:60px;border-radius:50%;background:radial-gradient(ellipse at center,rgba(0,0,0,.42) 0%,transparent 70%)}
:root[data-theme="light"] .dfloor{background:radial-gradient(ellipse at center,rgba(60,60,140,.22) 0%,transparent 70%)}
.dwrap{--ds:96px;position:relative;display:flex;flex-wrap:wrap;justify-content:center;align-content:center;gap:34px 46px;max-width:96%;padding-top:0}
.dwrap[data-n="1"]{--ds:120px}
.dwrap[data-n="2"],.dwrap[data-n="3"]{--ds:96px}
.dwrap[data-n="4"],.dwrap[data-n="5"],.dwrap[data-n="6"]{--ds:74px;gap:30px 40px}
.die{position:relative;width:var(--ds);height:var(--ds);flex:none;perspective:900px;will-change:transform}
.dsh{position:absolute;left:4%;right:4%;bottom:-20px;height:18px;border-radius:50%;background:rgba(0,0,0,.5);filter:blur(7px);will-change:transform,opacity}
:root[data-theme="light"] .dsh{background:rgba(60,60,140,.36)}
.dcube{position:absolute;inset:0;transform-style:preserve-3d;will-change:transform}
.dpf{position:absolute;left:50%;top:50%;overflow:visible;backface-visibility:hidden;-webkit-backface-visibility:hidden;pointer-events:none}
.dpf text{font-family:inherit;font-weight:800;font-variant-numeric:tabular-nums}

/* ---------- coin (3D, thick ridged rim, metal faces, live lighting) ---------- */
.kfloor{position:absolute;left:20%;right:20%;bottom:40px;height:48px;border-radius:50%;background:radial-gradient(ellipse at center,rgba(0,0,0,.42) 0%,transparent 70%)}
:root[data-theme="light"] .kfloor{background:radial-gradient(ellipse at center,rgba(60,60,140,.22) 0%,transparent 70%)}
.kwrap{--kd:150px;position:relative;width:var(--kd);height:var(--kd);perspective:1000px;margin-top:26px}
.ksh{position:absolute;left:8%;right:8%;bottom:-34px;height:22px;border-radius:50%;background:rgba(0,0,0,.5);filter:blur(8px);will-change:transform,opacity}
:root[data-theme="light"] .ksh{background:rgba(60,60,140,.38)}
.kview{position:absolute;inset:0;transform-style:preserve-3d}
.kcoin{position:absolute;inset:0;transform-style:preserve-3d;will-change:transform}
.kl{position:absolute;inset:0;border-radius:50%;background:repeating-conic-gradient(#f6d674 0 2.2deg,#a86f12 2.2deg 4.4deg);filter:brightness(.88)}
.kl:nth-child(1),.kl:nth-child(13){filter:brightness(.5)}
.kl:nth-child(2),.kl:nth-child(12){filter:brightness(.68)}
.kf{position:absolute;inset:0;border-radius:50%;overflow:hidden;display:flex;align-items:center;justify-content:center;font-weight:800;backface-visibility:hidden;-webkit-backface-visibility:hidden;
 background:radial-gradient(circle at 30% 24%,rgba(255,255,255,.5),transparent 42%),conic-gradient(from 30deg,#f7da7e,#d9a335,#fdeeb0,#c58c22,#f3d06c,#b98015,#f7da7e);
 box-shadow:inset 0 0 0 calc(var(--kd)*.012) #fff6c4,inset 0 0 0 calc(var(--kd)*.045) #d3a02f,inset 0 0 0 calc(var(--kd)*.058) #8f5d0e,inset 0 0 calc(var(--kd)*.09) rgba(62,34,0,.55)}
.kf::before{content:"";position:absolute;inset:7.5%;border-radius:50%;background:repeating-conic-gradient(rgba(96,58,6,.62) 0 1.6deg,rgba(255,244,190,.6) 1.6deg 3.2deg,transparent 3.2deg 6deg);-webkit-mask:radial-gradient(circle,transparent 0 92%,#000 93% 100%);mask:radial-gradient(circle,transparent 0 92%,#000 93% 100%)}
.kf::after{content:"";position:absolute;inset:16%;border-radius:50%;background:radial-gradient(circle at 38% 30%,#fdeaa6,#e6bb55 52%,#cf9a2d);box-shadow:inset 0 calc(var(--kd)*.015) calc(var(--kd)*.03) rgba(70,38,0,.5),inset 0 calc(var(--kd)*-.01) calc(var(--kd)*.02) rgba(255,248,200,.7),0 1px 1px rgba(255,245,190,.9),0 -1px 1px rgba(80,44,0,.5)}
.kfc{position:relative;z-index:2;display:flex;flex-direction:column;align-items:center;gap:calc(var(--kd)*.025)}
.kfc b{display:flex;align-items:center;justify-content:center;width:calc(var(--kd)*.35);height:calc(var(--kd)*.35);font-size:calc(var(--kd)*.32);line-height:1;color:#9a6a12;text-shadow:0 1px 0 rgba(255,244,190,.9),0 -1px 0 rgba(70,38,0,.35)}
.kfc b svg{display:block;width:100%;height:100%;fill:#f8dc86;stroke:#a8720f;stroke-width:2;stroke-linejoin:round;filter:drop-shadow(0 1.5px 0 rgba(255,245,190,.85)) drop-shadow(0 -1px 1px rgba(80,44,0,.45))}
.kfc span{font-size:calc(var(--kd)*.08);line-height:1;letter-spacing:.14em;text-transform:uppercase;color:#8f5d0e;text-shadow:0 1px 0 rgba(255,244,190,.9),0 -1px 0 rgba(70,38,0,.3)}
:lang(ar) .kfc span,:lang(hi) .kfc span{letter-spacing:0}
.ksd,.kgl{position:absolute;inset:0;border-radius:50%;pointer-events:none;z-index:3}
.ksd{background:#000;opacity:0}
.kgl{background:linear-gradient(115deg,transparent 30%,rgba(255,255,255,.85) 46%,rgba(255,255,255,.1) 54%,transparent 68%);mix-blend-mode:soft-light;opacity:0}
.kf.h{transform:translateZ(6.5px)}
.kf.t{transform:rotateY(180deg) translateZ(6.5px)}
.tstats{display:grid;grid-template-columns:repeat(3,1fr);gap:10px;margin:16px auto 0;max-width:420px}
.tstat{padding:10px 6px;border-radius:14px;border:1px solid var(--line);background:var(--field)}
.tstat b{display:block;font-size:1.5rem;line-height:1.15;font-variant-numeric:tabular-nums;color:var(--ink)}
.tstat span{font-size:.72rem;font-weight:800;letter-spacing:.08em;text-transform:uppercase;color:var(--mute)}

/* ---------- cups ---------- */
.cs-stage{position:relative;width:100%;max-width:640px;--cw:90px;--ch:99px;--lift:70px;--mv:300ms}
.cs-cup{position:absolute;left:0;top:var(--lift);width:var(--cw);height:var(--ch);padding:0;margin:0;border:0;background:none;color:inherit;font:inherit;cursor:default;-webkit-tap-highlight-color:transparent;transition:transform var(--mv) cubic-bezier(.45,.05,.3,1)}
.cs-cup:disabled{opacity:1;color:inherit}
.cs-stage.nt .cs-cup{transition:none}
.cs-cup:focus-visible{outline:3px solid var(--brand);outline-offset:4px;border-radius:14px}
.cs-hop{position:absolute;inset:0;display:block;transition:transform .18s}
.cs-stage.pick .cs-cup:not(:disabled){cursor:pointer}
.cs-stage.pick .cs-cup:not(:disabled):hover .cs-hop,.cs-stage.pick .cs-cup:focus-visible .cs-hop{transform:translateY(-8px)}
.cs-shadow{position:absolute;left:6%;right:6%;bottom:-7px;height:12px;border-radius:50%;background:rgba(0,0,0,.34);filter:blur(4px)}
:root[data-theme="light"] .cs-shadow{background:rgba(60,60,140,.3)}
.cs-body{position:absolute;left:0;top:0;width:100%;height:100%;z-index:2;transform-origin:50% 100%;transition:transform .55s cubic-bezier(.2,1.25,.4,1);filter:drop-shadow(0 6px 8px rgba(0,0,0,.25))}
.cs-cup.open{z-index:5}
.cs-cup.open .cs-body{transform:translateY(calc(var(--lift)*-1)) rotate(-12deg)}
.cs-num{position:absolute;left:-12%;right:-12%;bottom:10%;z-index:1;text-align:center;font-weight:800;line-height:1;color:var(--ink);white-space:nowrap;font-variant-numeric:tabular-nums;opacity:0;transform:scale(.4);transition:opacity .25s .18s,transform .45s .18s cubic-bezier(.2,1.5,.4,1)}
.cs-cup.open .cs-num{opacity:1;transform:scale(1)}
.cs-cup.open.ghost .cs-num{opacity:.4;color:#8a8fa6;transition-delay:.05s,.05s}
.cs-hint{margin:12px 0 0;color:var(--mute);font-size:.9rem}
.cs-inputs{display:flex;flex-wrap:wrap;gap:8px;margin-top:10px;direction:ltr}
.cs-inputs[hidden]{display:none}
.cs-in{width:68px;height:48px;padding:0 6px;text-align:center;border-radius:12px;border:2px solid transparent;background:var(--field);color:var(--ink);font:inherit;font-size:1.05rem;font-weight:800}
.cs-in:focus{outline:none;border-color:var(--brand);box-shadow:0 0 0 4px var(--glow)}
.cs-in.bad{border-color:#e5484d}
/* reveal wave: centred on the chosen cup and drawn BEHIND the cups (sparks stay on top) */
.stage.tstage[data-m=cups] .s-cups{z-index:1}
.stage.tstage[data-m=cups] .flash,.stage.tstage[data-m=cups] .ring{z-index:0}
.stage.tstage[data-m=cups] #fx{z-index:2}
.stage.tstage[data-m=cups] .ring{background:radial-gradient(circle 200px at var(--rx,50%) var(--ry,55%),transparent 0 40%,var(--glow) 45%,transparent 50%);transform-origin:var(--rx,50%) var(--ry,55%)}

@media(max-width:560px){
.stage.tstage{height:270px}
.stage.tstage[data-m=dice]{height:320px}
.stage.tstage[data-m=cups]{height:auto}
.chips.grid{grid-template-columns:repeat(3,minmax(0,1fr))}
.dwrap[data-n="1"]{--ds:100px}
.dwrap[data-n="2"],.dwrap[data-n="3"]{--ds:68px;gap:26px 34px}
.dwrap[data-n="4"],.dwrap[data-n="5"],.dwrap[data-n="6"]{--ds:56px;gap:24px 28px}
.kwrap{--kd:122px;margin-top:22px}
.tstat b{font-size:1.25rem}
.cs-in{width:56px;height:44px}
}
@media(prefers-reduced-motion:reduce){.cs-cup,.cs-hop,.cs-body,.cs-num{transition:none}}
</style>
"""

# ------------------------------------------------------------------------------------------ shared JS
LIB = r"""
var $=function(i){return document.getElementById(i)};
var RM=!!(window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches);
var soundOn=true;try{soundOn=localStorage.getItem('randomly-sound')!=='off'}catch(e){}
var AC=null,NB=null;
function ac(){if(!soundOn)return null;if(!AC){var C=window.AudioContext||window.webkitAudioContext;if(!C)return null;AC=new C()}if(AC.state==='suspended')AC.resume();return AC}
function tone(o){var a=ac();if(!a)return;var t=a.currentTime+(o.t||0),os=a.createOscillator(),g=a.createGain();
  os.type=o.type||'sine';os.frequency.setValueAtTime(o.f,t);if(o.f2)os.frequency.exponentialRampToValueAtTime(o.f2,t+o.d);
  g.gain.setValueAtTime(.0001,t);g.gain.exponentialRampToValueAtTime(o.v,t+Math.min(.02,o.d/4));g.gain.exponentialRampToValueAtTime(.0001,t+o.d);
  os.connect(g);g.connect(a.destination);os.start(t);os.stop(t+o.d+.05)}
function noise(o){var a=ac();if(!a)return;
  if(!NB){NB=a.createBuffer(1,a.sampleRate,a.sampleRate);var x=NB.getChannelData(0);for(var i=0;i<x.length;i++)x[i]=Math.random()*2-1}
  var t=a.currentTime+(o.t||0),s=a.createBufferSource(),f=a.createBiquadFilter(),g=a.createGain();
  s.buffer=NB;s.loop=true;f.type=o.type||'bandpass';f.frequency.setValueAtTime(o.f,t);if(o.f2)f.frequency.exponentialRampToValueAtTime(o.f2,t+o.d);
  g.gain.setValueAtTime(.0001,t);g.gain.exponentialRampToValueAtTime(o.v,t+o.d*(o.a||.3));g.gain.exponentialRampToValueAtTime(.0001,t+o.d);
  s.connect(f);f.connect(g);g.connect(a.destination);s.start(t);s.stop(t+o.d+.05)}
// ---- high-quality sound engine (shared by Dice / Coin / Cups): compressor + reverb bus, layered voices
var WREV=null,SFXM=[];
function sfR(a,b){return a+Math.random()*(b-a)}
function sfxTrack(g){SFXM.push(g);if(SFXM.length>12)SFXM.shift()}
function sfxStop(){var a=AC;if(!a)return;var t=a.currentTime;
  SFXM.forEach(function(g){try{g.gain.cancelScheduledValues(t);g.gain.setValueAtTime(g.gain.value,t);g.gain.linearRampToValueAtTime(0,t+.08)}catch(e){}});SFXM=[]}
function sfxKit(){
  var a=ac();if(!a)return null;
  if(!NB){NB=a.createBuffer(1,a.sampleRate,a.sampleRate);var q=NB.getChannelData(0);for(var i=0;i<q.length;i++)q[i]=Math.random()*2-1}
  var comp=a.createDynamicsCompressor();comp.threshold.value=-14;comp.knee.value=10;comp.ratio.value=4;comp.attack.value=.003;comp.release.value=.2;
  var mst=a.createGain();mst.gain.value=.9;comp.connect(mst);mst.connect(a.destination);sfxTrack(mst);
  var dry=a.createGain();dry.connect(comp);
  if(!WREV||WREV.sampleRate!==a.sampleRate){var L=Math.floor(a.sampleRate*1.7);WREV=a.createBuffer(2,L,a.sampleRate);
    for(var c=0;c<2;c++){var d=WREV.getChannelData(c);for(var k=0;k<L;k++)d[k]=(Math.random()*2-1)*Math.pow(1-k/L,2.6)}}
  var cvb=a.createConvolver();cvb.buffer=WREV;var wet=a.createGain();wet.gain.value=.3;cvb.connect(wet);wet.connect(comp);
  var send=a.createGain();send.gain.value=1;send.connect(cvb);
  function out(g,rv,pan){var n=g;if(pan&&a.createStereoPanner){n=a.createStereoPanner();n.pan.value=Math.max(-1,Math.min(1,pan));g.connect(n)}n.connect(dry);if(rv){var r=a.createGain();r.gain.value=rv;n.connect(r);r.connect(send)}}
  // tonal voice: attack / decay, optional pitch glide, lowpass, reverb send, pan
  function T(o){var t=a.currentTime+(o.t||0),os=a.createOscillator(),g=a.createGain(),n=os;
    os.type=o.type||'sine';os.frequency.setValueAtTime(o.f,t);if(o.f2)os.frequency.exponentialRampToValueAtTime(o.f2,t+o.d);
    var at=Math.min(o.at||.012,o.d*.9);
    g.gain.value=0;g.gain.setValueAtTime(.0001,t);g.gain.exponentialRampToValueAtTime(o.v,t+at);g.gain.exponentialRampToValueAtTime(.0001,t+o.d);
    if(o.lp){var f=a.createBiquadFilter();f.type='lowpass';f.frequency.value=o.lp;os.connect(f);n=f}
    n.connect(g);out(g,o.rv,o.pan);os.start(t);os.stop(t+o.d+.05)}
  // filtered-noise voice with frequency sweep
  function N(o){var t=a.currentTime+(o.t||0),s=a.createBufferSource(),f=a.createBiquadFilter(),g=a.createGain();
    s.buffer=NB;s.loop=true;f.type=o.type||'bandpass';f.Q.value=o.q||1;
    f.frequency.setValueAtTime(o.f,t);if(o.f2)f.frequency.exponentialRampToValueAtTime(o.f2,t+o.d);
    g.gain.value=0;g.gain.setValueAtTime(.0001,t);g.gain.exponentialRampToValueAtTime(o.v,t+o.d*(o.a||.3));g.gain.exponentialRampToValueAtTime(.0001,t+o.d);
    s.connect(f);f.connect(g);out(g,o.rv,o.pan);s.start(t,Math.random()*.4);s.stop(t+o.d+.05)}
  // fluttering voice (amplitude modulated by an LFO) - the whirr of a spinning coin
  function M(o){var t=a.currentTime+(o.t||0),os=a.createOscillator(),lf=a.createOscillator(),lg=a.createGain(),md=a.createGain(),g=a.createGain();
    os.type=o.type||'triangle';os.frequency.setValueAtTime(o.f,t);if(o.f2)os.frequency.linearRampToValueAtTime(o.f2,t+o.d);
    lf.frequency.setValueAtTime(o.lf,t);if(o.lf2)lf.frequency.linearRampToValueAtTime(o.lf2,t+o.d);
    md.gain.value=.5;lg.gain.value=.5;lf.connect(lg);lg.connect(md.gain);
    var at=Math.min(o.at||.05,o.d*.9);g.gain.value=0;g.gain.setValueAtTime(.0001,t);g.gain.exponentialRampToValueAtTime(o.v,t+at);g.gain.exponentialRampToValueAtTime(.0001,t+o.d);
    os.connect(md);md.connect(g);out(g,o.rv,o.pan);os.start(t);lf.start(t);os.stop(t+o.d+.05);lf.stop(t+o.d+.05)}
  // struck metal: inharmonic partials, each one dying faster than the last
  function ring(o){[1,2.32,4.25,6.63,9.38].forEach(function(r,i){var f=o.f*r;if(f>15000)return;
    T({f:f,t:o.t,d:o.d/(1+i*.75),v:o.v/(1+i*.8),at:.002,rv:o.rv==null?.5:o.rv,pan:o.pan})})}
  return {a:a,T:T,N:N,M:M,ring:ring};
}
// big reveal at the end: kind = 'dice' (deep drum + ivory sparkle) | 'coin' (gold bell shimmer) | 'cup' (magic burst)
function sfxReveal(K,kind,t0){t0=t0||0;var T=K.T,N=K.N,i;
  if(kind==='coin'){
    T({f:150,f2:40,t:t0,d:.8,v:.42});T({f:300,f2:80,t:t0,d:.3,v:.18,type:'triangle'});
    N({f:5200,t:t0,d:.07,v:.14,type:'highpass'});N({f:3000,f2:500,t:t0,d:.5,v:.14,q:1.4,a:.03,rv:.4});
    K.ring({f:1318.5,t:t0,d:2,v:.075,rv:.75});K.ring({f:1975.5,t:t0+.08,d:1.7,v:.05,rv:.8,pan:.3});K.ring({f:2637,t:t0+.16,d:1.5,v:.04,rv:.8,pan:-.3});
    [392,493.9,587.3,783.99,987.8].forEach(function(f,k){T({f:f,t:t0+.03+k*.05,d:1.7,v:.05,type:'triangle',rv:.8,pan:k%2?.3:-.3})});
    for(i=0;i<7;i++)T({f:2093*Math.pow(1.19,i),t:t0+.1+i*.055,d:.8,v:.028,rv:.9,pan:i%2?.5:-.5});
    N({f:7000,t:t0,d:1.6,v:.1,type:'highpass',a:.03,rv:.7})
  }else if(kind==='cup'){
    T({f:105,f2:28,t:t0,d:1.4,v:.55});T({f:240,f2:55,t:t0,d:.45,v:.26,type:'triangle'});T({f:900,f2:70,t:t0,d:.5,v:.08,type:'sawtooth',lp:1400});
    N({f:2200,f2:100,t:t0,d:.9,v:.3,type:'lowpass',a:.03,rv:.35});N({f:5500,t:t0,d:1.7,v:.14,type:'highpass',a:.03,rv:.7});
    N({f:3500,f2:600,t:t0,d:.35,v:.2,q:1.5,a:.03,pan:-.35});N({f:3000,f2:500,t:t0+.01,d:.35,v:.2,q:1.5,a:.03,pan:.35});
    [523.25,659.25,783.99,1046.5,1318.5,1568].forEach(function(f,k){T({f:f,t:t0+.04+k*.05,d:1.7,v:.055,type:'triangle',rv:.8,pan:k%2?.3:-.3});if(k<3)T({f:f,t:t0+.04+k*.05,d:1.5,v:.035,type:'sawtooth',lp:1800,rv:.6})});
    T({f:900,f2:4200,t:t0,d:.55,v:.03,at:.35,rv:.8});
    [1568,2093,2637,3136,4186].forEach(function(f,k){T({f:f,t:t0+.1+k*.06,d:.9,v:.035,rv:.9,pan:k%2?.5:-.5})})
  }else{
    T({f:120,f2:28,t:t0,d:1.3,v:.6});T({f:230,f2:55,t:t0,d:.45,v:.28,type:'triangle'});
    N({f:4200,t:t0,d:.025,v:.16,type:'highpass'});
    N({f:2600,f2:90,t:t0,d:.9,v:.3,type:'lowpass',a:.03,rv:.35});N({f:6000,t:t0,d:1.5,v:.12,type:'highpass',a:.03,rv:.7});
    [523.25,659.25,783.99,1046.5,1318.5].forEach(function(f,k){T({f:f,t:t0+.04+k*.055,d:1.6,v:.055,type:'triangle',rv:.8,pan:k%2?.3:-.3})});
    [1568,2093,2637,3136,4186].forEach(function(f,k){T({f:f,t:t0+.12+k*.06,d:.9,v:.032,rv:.9,pan:k%2?.5:-.5})})
  }}
function sfxHit(kind){var K=sfxKit();if(K)sfxReveal(K,kind,0)}
var TM=[];function later(f,ms){var t=setTimeout(f,ms);TM.push(t);return t}
function clearTM(){TM.forEach(clearTimeout);TM=[]}
var stage=$('stage'),cv=$('fx'),cx=cv.getContext('2d'),P=[],W=0,H=0,ticking=false;
function dk(){return document.documentElement.getAttribute('data-theme')==='dark'}
function fit(){var r=cv.getBoundingClientRect(),d=Math.min(window.devicePixelRatio||1,2);W=r.width;H=r.height;cv.width=W*d;cv.height=H*d;cx.setTransform(d,0,0,d,0,0)}
function tick(){cx.clearRect(0,0,W,H);
  for(var i=P.length-1;i>=0;i--){var p=P[i];if(++p.l>p.L){P.splice(i,1);continue}p.vy+=p.g;p.x+=p.vx;p.y+=p.vy;cx.globalAlpha=(p.a||1)*(1-p.l/p.L);cx.fillStyle=p.c;cx.beginPath();cx.arc(p.x,p.y,p.s,0,6.283);cx.fill()}
  cx.globalAlpha=1;if(P.length)requestAnimationFrame(tick);else ticking=false}
function kick(){if(!ticking){ticking=true;requestAnimationFrame(tick)}}
function sparks(n,x,y){fit();var cols=['#ffffff','#ffe9a8','#c9b8ff'],lc=['#5b5bf0','#8a5cf6','#12b5a6','#f59e0b'];
  for(var i=0;i<n;i++){var a=Math.random()*6.283,v=2+Math.random()*4.5;P.push({x:x==null?W/2:x,y:y==null?H*.55:y,vx:Math.cos(a)*v,vy:Math.sin(a)*v-1.5,g:.07,l:0,L:40+Math.random()*30,s:1+Math.random()*2,c:dk()?cols[i%3]:lc[i%4]})}kick()}
function pulse(id){var e=$(id);e.classList.remove('go');void e.offsetWidth;e.classList.add('go')}
function shake(){stage.classList.remove('shk');void stage.offsetWidth;stage.classList.add('shk')}
function say(t,err){var m=$('msg');m.textContent=t||'';m.className='msg'+(err?' err':'')}
function setHint(t,cls){var h=$('hint');h.textContent=t||'';h.className='hint'+(cls?' '+cls:'')}
function bigIdle(){var b=$('big');b.className='big idle';b.textContent='?'}
function setBig(t,cls){var b=$('big');b.className='big'+(cls?' '+cls:'');void b.offsetWidth;b.classList.add('pop');b.textContent=t}
function lockSet(b){document.querySelectorAll('.tset input,.tset button,.tset select').forEach(function(e){e.disabled=b})}
function lock(b){$('go').disabled=b;lockSet(b)}
function quick(){return RM||$('qskip').checked}
function rad(nm){var s=document.getElementById(nm);if(s&&s.tagName==='SELECT')return s.value;var r=document.querySelector('input[name='+nm+']:checked');return r?r.value:''}
function unfocus(){setTimeout(function(){stage.classList.remove('focus')},700)}
// skip button (shown while an animation runs)
var skipFn=null;
function skipOn(f){skipFn=f;$('rskip').classList.add('on')}
function skipOff(){skipFn=null;$('rskip').classList.remove('on')}
$('rskip').addEventListener('click',function(){if(skipFn){var f=skipFn;skipOff();f()}});
// options
$('snd').checked=soundOn;
$('snd').addEventListener('change',function(){soundOn=this.checked;try{localStorage.setItem('randomly-sound',soundOn?'on':'off')}catch(e){}if(soundOn)tone({f:880,d:.12,v:.08})});
// recent draws (this visit only, nothing is stored)
var HIST=[],HMAX=10,HIC=$('hist').getAttribute('data-ic')||'';
var ICO_COPY='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="9" y="9" width="11" height="11" rx="2"/><path d="M5 15V6a2 2 0 0 1 2-2h9"/></svg>',
    ICO_OK='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg>';
function copyText(t,cb){
  function fb(){var a=document.createElement('textarea');a.value=t;a.setAttribute('readonly','');a.style.cssText='position:fixed;top:0;left:0;opacity:0';document.body.appendChild(a);a.select();
    var ok=false;try{ok=document.execCommand('copy')}catch(e){}document.body.removeChild(a);if(ok&&cb)cb()}
  if(navigator.clipboard&&window.isSecureContext)navigator.clipboard.writeText(t).then(function(){if(cb)cb()},fb);else fb()}
function histDraw(){var box=$('hist'),ol=$('hlist');box.hidden=!HIST.length;ol.innerHTML='';
  HIST.forEach(function(h,i){
    var li=document.createElement('li'),ic=document.createElement('span'),nm=document.createElement('span'),rg=document.createElement('span');
    li.className='hi'+(i===0?' new':'');ic.className='hic';ic.setAttribute('aria-hidden','true');ic.textContent=HIC;
    nm.className='hn';nm.textContent=h.n;rg.className='hm';rg.textContent=h.m;
    var bt=document.createElement('button');bt.type='button';bt.className='hcp';bt.innerHTML=ICO_COPY;bt.title=L.hcopy;bt.setAttribute('aria-label',L.hcopy);
    bt.addEventListener('click',function(){copyText(h.n,function(){bt.classList.add('ok');bt.innerHTML=ICO_OK;bt.title=L.hcopied;setTimeout(function(){bt.classList.remove('ok');bt.innerHTML=ICO_COPY;bt.title=L.hcopy},1300)})});
    li.appendChild(ic);li.appendChild(nm);li.appendChild(rg);li.appendChild(bt);ol.appendChild(li)});ol.scrollTop=0}
function histAdd(n,m){HIST.unshift({n:String(n),m:m||''});if(HIST.length>HMAX)HIST.length=HMAX;histDraw()}
$('hclear').addEventListener('click',function(){HIST=[];histDraw()});
$('hcopyall').addEventListener('click',function(){if(!HIST.length)return;var b=this;
  copyText(HIST.map(function(h){return h.n}).join(', '),function(){b.textContent=L.hcopied;setTimeout(function(){b.textContent=L.hcopyall},1300)})});
"""

# ------------------------------------------------------------------------------------------ dice
DICE_JS = r"""
var wrap=$('dwrap'),dice=[],N=1,S=6,busy=false,raf=0,PH0=120,NS='http://www.w3.org/2000/svg',DEG=Math.PI/180,PHI=(1+Math.sqrt(5))/2;
var PIPS={1:[4],2:[0,8],3:[0,4,8],4:[0,2,6,8],5:[0,2,4,6,8],6:[0,2,3,5,6,8]};
/* ---- tiny vector / matrix helpers ---- */
function vsub(a,b){return[a[0]-b[0],a[1]-b[1],a[2]-b[2]]}
function vdot(a,b){return a[0]*b[0]+a[1]*b[1]+a[2]*b[2]}
function vcross(a,b){return[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]]}
function vlen(a){return Math.sqrt(vdot(a,a))}
function vnorm(a){var l=vlen(a)||1;return[a[0]/l,a[1]/l,a[2]/l]}
function vneg(a){return[-a[0],-a[1],-a[2]]}
function mmul(A,B){var r=[],i,j;for(i=0;i<3;i++)for(j=0;j<3;j++)r.push(A[i*3]*B[j]+A[i*3+1]*B[3+j]+A[i*3+2]*B[6+j]);return r}
function rotAxis(ax,deg){var v=vnorm(ax),x=v[0],y=v[1],z=v[2],r=deg*DEG,c=Math.cos(r),s=Math.sin(r),t=1-c;
  return[t*x*x+c,t*x*y-s*z,t*x*z+s*y, t*x*y+s*z,t*y*y+c,t*y*z-s*x, t*x*z-s*y,t*y*z+s*x,t*z*z+c]}
function Rx(a){var r=a*DEG,c=Math.cos(r),s=Math.sin(r);return[1,0,0,0,c,-s,0,s,c]}
function Ry(a){var r=a*DEG,c=Math.cos(r),s=Math.sin(r);return[c,0,s,0,1,0,-s,0,c]}
var TILT=mmul(Rx(-54),Ry(-26)),UP=Rx(90);
var LV=vnorm([-.25,-.55,.8]),HV=vnorm([LV[0],LV[1],LV[2]+1]);
function rr(a,b){return a+Math.random()*(b-a)}
function sg(){return Math.random()<.5?1:-1}
function rv(){return vnorm([rr(-1,1),rr(-1,1),rr(-1,1)])}
/* ---- geometry: vertices + faces (vertex index lists) ---- */
function byNormals(V,Nn){var F=[];Nn.forEach(function(n){var m=-9,d=V.map(function(v){var q=vdot(v,n);if(q>m)m=q;return q}),f=[];d.forEach(function(q,i){if(q>m-1e-6)f.push(i)});F.push(f)});return F}
function cubeV(){var V=[],a,b,c;for(a=-1;a<=1;a+=2)for(b=-1;b<=1;b+=2)for(c=-1;c<=1;c+=2)V.push([a,b,c]);return V}
function poly(S){var V,F,P=PHI,Q=1/PHI,i,k;
  if(S===4){V=[[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]];F=byNormals(V,V.map(vneg))}
  else if(S===6){V=cubeV();F=byNormals(V,[[1,0,0],[-1,0,0],[0,1,0],[0,-1,0],[0,0,1],[0,0,-1]])}
  else if(S===8){V=[[1,0,0],[-1,0,0],[0,1,0],[0,-1,0],[0,0,1],[0,0,-1]];F=byNormals(V,cubeV())}
  else if(S===10){var h=1.1,z0=h/9.472,U=[],L=[];V=[[0,-h,0],[0,h,0]];
    for(k=0;k<5;k++)V.push([Math.cos(k*72*DEG),-z0,Math.sin(k*72*DEG)]);
    for(k=0;k<5;k++)V.push([Math.cos((k*72+36)*DEG),z0,Math.sin((k*72+36)*DEG)]);
    F=[];for(k=0;k<5;k++)F.push([0,2+k,7+k,2+(k+1)%5]);for(k=0;k<5;k++)F.push([1,7+k,2+(k+1)%5,7+(k+1)%5])}
  else{var ico=[],dod=cubeV(),sA,sB;
    for(sA=-1;sA<=1;sA+=2)for(sB=-1;sB<=1;sB+=2){ico.push([0,sA,sB*P],[sA,sB*P,0],[sA*P,0,sB]);dod.push([0,sA*P,sB*Q],[sA*Q,0,sB*P],[sA*P,sB*Q,0])}
    if(S===12){V=dod;F=byNormals(V,ico)}else{V=ico;F=byNormals(V,dod)}}
  var mx=0;V.forEach(function(v){mx=Math.max(mx,vlen(v))});
  return{V:V.map(function(v){return[v[0]/mx,v[1]/mx,v[2]/mx]}),F:F}}
var RC={4:.64,6:.74,8:.62,10:.62,12:.6,20:.62};
function el(n,at,par){var e=document.createElementNS(NS,n),k;for(k in at)e.setAttribute(k,at[k]);if(par)par.appendChild(e);return e}
function mkDie(box){var g=poly(S),ds=box.offsetWidth||96,Rc=ds*RC[S],F=[],i,j;
  var P=g.V.map(function(v){return[v[0]*Rc,v[1]*Rc,v[2]*Rc]});
  g.F.forEach(function(idx){var pts=idx.map(function(q){return P[q]}),c=[0,0,0];
    pts.forEach(function(p){c[0]+=p[0]/pts.length;c[1]+=p[1]/pts.length;c[2]+=p[2]/pts.length});
    var n=vnorm(vcross(vsub(pts[1],pts[0]),vsub(pts[2],pts[0])));if(vdot(n,c)<0)n=vneg(n);
    var up;if(S===6)up=Math.abs(n[1])>.5?[1,0,0]:[0,1,0];else{var r0=vsub(pts[0],c);up=vnorm(vsub(r0,[n[0]*vdot(r0,n),n[1]*vdot(r0,n),n[2]*vdot(r0,n)]))}
    var v=vneg(up),u=vcross(v,n),loc=pts.map(function(p){var d=vsub(p,c);return[vdot(d,u),vdot(d,v)]});
    if(S!==10)loc.sort(function(a,b){return Math.atan2(a[1],a[0])-Math.atan2(b[1],b[0])});
    var R=0,ri=1e9,A=0,cx=0,cy=0,m=loc.length;
    loc.forEach(function(q){R=Math.max(R,Math.hypot(q[0],q[1]))});
    for(j=0;j<m;j++){var a=loc[j],b=loc[(j+1)%m],cr=a[0]*b[1]-b[0]*a[1];ri=Math.min(ri,Math.abs(cr)/Math.hypot(b[0]-a[0],b[1]-a[1]));A+=cr;cx+=(a[0]+b[0])*cr;cy+=(a[1]+b[1])*cr}
    cx/=3*A;cy/=3*A;if(S!==10){cx=0;cy=0}
    F.push({n:n,u:u,v:v,c:c,loc:loc,R:R,ri:ri,cx:cx,cy:cy,num:0})});
  /* numbers: opposite faces add up to S+1 */
  var k=0;F.forEach(function(f,i2){if(f.num)return;k++;f.num=k;if(S===4)return;
    for(j=i2+1;j<F.length;j++)if(!F[j].num&&vdot(F[j].n,f.n)<-.98){F[j].num=S+1-k;break}});
  if(S===4)F.forEach(function(f,i2){f.num=i2+1});
  F.forEach(function(f){var R=f.R,svg=el('svg',{'class':'dpf',width:2*R,height:2*R,viewBox:'0 0 '+2*R+' '+2*R}),
      pts=f.loc.map(function(q){return(R+q[0]).toFixed(2)+','+(R+q[1]).toFixed(2)}).join(' '),
      inner=f.loc.map(function(q){return(R+q[0]*.82).toFixed(2)+','+(R+q[1]*.82).toFixed(2)}).join(' ');
    svg.style.margin='-'+R+'px 0 0 -'+R+'px';
    svg.style.transform='matrix3d('+[f.u[0],f.u[1],f.u[2],0,f.v[0],f.v[1],f.v[2],0,f.n[0],f.n[1],f.n[2],0,f.c[0],f.c[1],f.c[2],1].map(function(x){return x.toFixed(5)}).join(',')+')';
    el('polygon',{points:pts,fill:'url(#dgr)',stroke:'rgba(255,255,255,.34)','stroke-width':2.4,'stroke-linejoin':'round'},svg);
    el('polygon',{points:inner,fill:'rgba(255,255,255,.07)',stroke:'rgba(255,255,255,.14)','stroke-width':1.2,'stroke-linejoin':'round'},svg);
    f.sh=el('polygon',{points:pts,fill:'#07072a','fill-opacity':0,stroke:'#07072a','stroke-opacity':0,'stroke-width':2.4,'stroke-linejoin':'round'},svg);
    f.gl=el('polygon',{points:pts,fill:'#fff','fill-opacity':0},svg);
    var gn=el('g',{},svg),gq=el('g',{display:'none'},svg),X=R+f.cx,Y=R+f.cy;
    if(S===6){var pp=f.ri*.5,pr=f.ri*.17;PIPS[f.num].forEach(function(q){var px=X+(q%3-1)*pp,py=Y+(Math.floor(q/3)-1)*pp;
        el('circle',{cx:px+pr*.1,cy:py+pr*.18,r:pr,fill:'rgba(0,0,40,.4)'},gn);el('circle',{cx:px,cy:py,r:pr,fill:'#fff'},gn)})}
    else{var fs=f.ri*(f.num>9?.9:1.12);fs=Math.min(fs,f.ri*1.25);
      var tx=el('text',{x:X,y:Y,dy:'.35em','text-anchor':'middle','font-size':fs.toFixed(1),fill:'#fff',stroke:'rgba(10,10,60,.35)','stroke-width':1.6,'paint-order':'stroke'},gn);tx.textContent=f.num;
      if(f.num===6||f.num===9)el('line',{x1:X-fs*.3,x2:X+fs*.3,y1:Y+fs*.62,y2:Y+fs*.62,stroke:'#fff','stroke-width':Math.max(1.4,fs*.07),'stroke-linecap':'round'},gn)}
    var qt=el('text',{x:X,y:Y,dy:'.35em','text-anchor':'middle','font-size':(f.ri*1.25).toFixed(1),fill:'#fff',stroke:'rgba(10,10,60,.35)','stroke-width':1.6,'paint-order':'stroke'},gq);qt.textContent='?';
    f.gn=gn;f.gq=gq;f.svg=svg;box.querySelector('.dcube').appendChild(svg)});
  return F}
function setQ(d,on){d.faces.forEach(function(f){f.gq.setAttribute('display','none');f.gn.setAttribute('display','')});
  if(on){d.q.gq.setAttribute('display','');d.q.gn.setAttribute('display','none')}}
function faceFor(d,v){var i;for(i=0;i<d.faces.length;i++)if(d.faces[i].num===v)return d.faces[i];return d.faces[0]}
function restM(f){return mmul(TILT,mmul(UP,[f.u[0],f.u[1],f.u[2],f.v[0],f.v[1],f.v[2],f.n[0],f.n[1],f.n[2]]))}
function draw(d,M,x,y){var k=Math.max(0,Math.min(1,y/PH0));d.M=M;
  d.cube.style.transform='matrix3d('+[M[0],M[3],M[6],0,M[1],M[4],M[7],0,M[2],M[5],M[8],0,0,0,0,1].map(function(q){return q.toFixed(5)}).join(',')+')';
  d.el.style.transform='translate('+x.toFixed(1)+'px,'+(-y).toFixed(1)+'px) scale('+(1+.14*k).toFixed(3)+')';
  d.sh.style.transform='translate('+(x*.04).toFixed(1)+'px,'+y.toFixed(1)+'px) scale('+(1-.45*k).toFixed(3)+')';d.sh.style.opacity=(1-.68*k).toFixed(3);
  d.faces.forEach(function(f){var n=f.n,nx=M[0]*n[0]+M[1]*n[1]+M[2]*n[2],ny=M[3]*n[0]+M[4]*n[1]+M[5]*n[2],nz=M[6]*n[0]+M[7]*n[1]+M[8]*n[2];
    if(nz<-.03)return;
    var dd=nx*LV[0]+ny*LV[1]+nz*LV[2],sh=Math.max(0,Math.min(.62,.58-.72*dd)),gl=Math.pow(Math.max(0,nx*HV[0]+ny*HV[1]+nz*HV[2]),30)*.5;
    f.sh.setAttribute('fill-opacity',sh.toFixed(2));f.sh.setAttribute('stroke-opacity',(sh*.9).toFixed(2));f.gl.setAttribute('fill-opacity',gl.toFixed(2))})}
function build(){wrap.innerHTML='';wrap.setAttribute('data-n',N);dice=[];
  for(var i=0;i<N;i++){var box=document.createElement('div');box.className='die';
    box.innerHTML='<i class="dsh"></i><div class="dcube"></div>';wrap.appendChild(box);
    var d={el:box,cube:box.querySelector('.dcube'),sh:box.querySelector('.dsh'),M:null};d.faces=mkDie(box);d.q=d.faces[0];dice.push(d)}}
function idle(){dice.forEach(function(d){setQ(d,true);draw(d,restM(d.q),0,0)})}
function setup(){clearTM();skipOff();if(raf){cancelAnimationFrame(raf);raf=0}
  N=1;S=6;build();idle();bigIdle();setHint('');say('');busy=false;lock(false);stage.classList.remove('focus');$('method').textContent=L.ready}
function finish(vals,total){skipOff();clearTM();if(raf){cancelAnimationFrame(raf);raf=0}
  dice.forEach(function(d,i){setQ(d,false);draw(d,restM(faceFor(d,vals[i])),0,0)});
  setBig(N>1?total:vals[0]);setHint(N>1?vals.join(' + '):'');
  $('method').textContent=(N>1?N+' \u00d7 ':'')+'D'+S;histAdd(total,(N>1?N:'')+'D'+S+(N>1?' \u00b7 '+vals.join('+'):''))}
var KD=null;
// the die in the air: hand flick, whoosh that rises then falls (Doppler), sub swell building to the first impact
function diceToss(){var K=KD=sfxKit();if(!K)return;var T=K.T,N=K.N;
  N({f:2600,f2:700,d:.14,v:.08,q:1.2,a:.1,pan:-.3});
  var F=1.12;   /* flight a touch longer than the original - stretch the whoosh, Doppler pass and sub swell to match */
  N({f:300,f2:2400,t:.05,d:.55*F,v:.08,q:1.2,a:.9,rv:.3,pan:-.2});
  N({f:2400,f2:380,t:.6*F,d:.5,v:.09,q:1.2,a:.15,rv:.3,pan:.2});
  T({f:300,f2:950,d:.9*F,v:.03,at:.7*F,rv:.4});
  T({f:48,f2:100,d:1.1*F,v:.15,type:'sawtooth',lp:240,at:.9*F});
  N({f:3000,f2:9000,t:.2,d:.8*F,v:.03,type:'highpass',a:.95})}
// ivory die striking a wooden table; v = impact strength 0..1
function clack(v){var K=KD;if(!K)return;var T=K.T,N=K.N,p=sfR(-.25,.25);
  T({f:175+sfR(0,40),f2:58,d:.14+.16*v,v:.2*v+.06,pan:p});
  T({f:420+sfR(0,160),f2:210,d:.06,v:.05*v+.015,type:'triangle',pan:p});
  N({f:3600,d:.016,v:.09*v+.02,type:'highpass',pan:p});
  N({f:1100+sfR(0,500),d:.1+.06*v,v:.07*v+.015,q:3,a:.05,rv:.25,pan:p});
  T({f:2300+sfR(0,500),f2:1700,d:.03,v:.035*v,type:'square',lp:3200,pan:p});
  if(v>.8){T({f:70,f2:34,d:.45,v:.22,rv:.15});N({f:900,f2:120,d:.25,v:.1,type:'lowpass',a:.05,rv:.3})}
  if(v<.4){[.07,.16,.29,.46].forEach(function(t,i){var w=1/(1+i*.7);T({f:900+sfR(0,300),f2:500,t:t,d:.03,v:.03*w,type:'triangle',pan:p});N({f:2600,t:t,d:.012,v:.03*w,type:'highpass',pan:p})});
    N({f:500,f2:250,d:.5,v:.035,type:'lowpass',a:.1,rv:.2,pan:p})}}
function roll(){if(busy)return;busy=true;lock(true);say('');
  var vals=[],total=0,i;for(i=0;i<N;i++){var v=rnd(S)+1;vals.push(v);total+=v}
  bigIdle();setHint('');
  if(quick()){finish(vals,total);sfxHit('dice');busy=false;lock(false);return}
  stage.classList.add('focus');dice.forEach(function(d){setQ(d,false)});
  function done(){finish(vals,total);pulse('ring');sparks(36);shake();sfxHit('dice');busy=false;lock(false);unfocus()}
  skipOn(function(){sfxStop();done()});
  /* timeline (seconds): a real throw - the die flies in from the side, lands hard, bounces three times with
     shrinking height, skids to a stop. Spin and sideways speed fade out smoothly (no constant-speed spinning). */
  var room=Math.floor(stage.clientHeight/2-(dice[0].el.offsetWidth||100)/2-58),PH=Math.max(44,Math.min(100,room)),
      sw=Math.min(210,stage.clientWidth*.34),
      TF=.72,B=[{d:.40,h:.39},{d:.30,h:.22},{d:.23,h:.13},{d:.18,h:.08},{d:.14,h:.047},{d:.11,h:.029},{d:.09,h:.02},{d:.07,h:.012}],TS=1.0,
      tB=[TF],T3,TOT,SPIN,XD,t0=0,hit=[],IMP=[1,.62,.44,.32,.23,.16,.11,.08,.06];
  B.forEach(function(b,j){tB.push(tB[j]+b.d)});T3=tB[B.length];TOT=T3+TS;SPIN=T3-.05;XD=T3+.55;
  var AX=[1,0,0],SGN=sg(),plan=dice.map(function(d,k){var Rf=restM(faceFor(d,vals[k]));
    return{d:d,Rf:Rf,a1:AX,T1:360*(4+Math.random()*1)*SGN,
      x0:0,y0:0,rk:AX,rka:rr(6,11)*SGN}});
  diceToss();
  function frame(now){if(!t0)t0=now;var tt=(now-t0)/1000,live=false;
    plan.forEach(function(pl,i){var t=tt-i*.09;if(t<0){live=true;pl.d.el.style.visibility='hidden';return}
      pl.d.el.style.visibility='';if(t>=TOT){return}live=true;
      var y=0,s,x,p,ex,wob=0,kick=0;
      if(t<TF){s=t/TF;y=pl.y0*(1-s)+PH*4*s*(1-s)}
      else if(t<T3){var j=0;while(j<B.length-1&&t>=tB[j+1])j++;var u=(t-tB[j])/B[j].d;y=PH*B[j].h*4*u*(1-u)}
      for(var h=0;h<tB.length;h++)if(t>=tB[h]&&!hit[h*N+i]){hit[h*N+i]=1;if(i===0||h===0)clack(IMP[h])}
      /* sideways travel: fast in flight, braked by each bounce, gentle slide at the end */
      s=Math.min(1,t/XD);ex=1-Math.pow(1-s,1.5);x=pl.x0*(1-ex);
      /* spin: angular speed decays smoothly to exactly zero -> lands on the chosen face */
      s=Math.min(1,t/SPIN);p=1-Math.pow(1-s,2.3);
      /* impact kicks: each landing rocks the die a little, then it damps out */
      var k1=0;for(var q=0;q<B.length;q++){if(t>=tB[q]){var dt=t-tB[q];k1+=IMP[q]*Math.exp(-dt*7)*Math.sin(dt*30)}}
      if(t>=T3){var dd=t-T3;wob=Math.exp(-dd*4)*Math.cos(dd*22)*3.5}
      var M=mmul(rotAxis(pl.rk,pl.rka*k1*.6+wob),mmul(rotAxis(pl.a1,pl.T1*(1-p)),pl.Rf));
      draw(pl.d,M,x,y)});
    if(live)raf=requestAnimationFrame(frame);else{raf=0;done()}}
  raf=requestAnimationFrame(frame)}
var rzT=0,lastW=window.innerWidth;window.addEventListener('resize',function(){if(window.innerWidth===lastW)return;lastW=window.innerWidth;clearTimeout(rzT);rzT=setTimeout(function(){if(!busy)setup()},250)});
$('go').addEventListener('click',roll);
setup();
"""

# ------------------------------------------------------------------------------------------ coin
COIN_JS = r"""
var kc=$('kcoin'),front=$('kfront'),back=$('kback'),ksh=$('ksh'),fc=$('kfc1'),bc=$('kfc2'),sdF=$('ksd1'),sdB=$('ksd2'),glF=$('kgl1'),glB=$('kgl2'),
    busy=false,h=0,t=0,cur=0,raf=0,DEG=Math.PI/180;
var EH='<svg viewBox="0 0 100 100" aria-hidden="true"><polygon points="50,5 61,38 96,38 68,59 79,93 50,72 21,93 32,59 4,38 39,38"/></svg>',
ET=(function(){var o='',i,k,a,x,y,r;for(k=-1;k<=1;k+=2)for(i=0;i<7;i++){a=(24+i*22)*DEG;x=50+k*34*Math.sin(a);y=50+34*Math.cos(a);r=Math.atan2(k*Math.cos(a),Math.sin(a))/DEG+k*22;
  o+='<ellipse cx="'+x.toFixed(1)+'" cy="'+y.toFixed(1)+'" rx="6.5" ry="11" transform="rotate('+r.toFixed(0)+' '+x.toFixed(1)+' '+y.toFixed(1)+')"/>'}
  return '<svg viewBox="0 0 100 100" aria-hidden="true">'+o+'<polygon points="50,30 66,50 50,70 34,50"/></svg>'})();
function faces(q){fc.innerHTML=q?'<b>?</b>':'<b>'+EH+'</b><span>'+L.heads+'</span>';bc.innerHTML='<b>'+ET+'</b><span>'+L.tails+'</span>'}
/* one frame: y = height above the table (px), a = flip angle, ry/rz = wobble, x = drift */
function draw(y,a,ry,rz,x){
  var H=74,k=Math.max(0,Math.min(1,y/H));
  kc.style.transform='translate3d('+x.toFixed(1)+'px,'+(-y).toFixed(1)+'px,'+(y*.9).toFixed(1)+'px) rotateZ('+rz.toFixed(2)+'deg) rotateX('+ry.toFixed(2)+'deg) rotateY('+a.toFixed(2)+'deg)';
  ksh.style.transform='translateX('+(x*.8).toFixed(1)+'px) scale('+(1-.5*k).toFixed(3)+')';ksh.style.opacity=(1-.62*k).toFixed(3);
  var r=a*DEG,ca=Math.cos(r),sa=Math.sin(r),d=ca*.82+sa*.5,e=-d;   /* light from above-front */
  var df=Math.max(0,d),db=Math.max(0,e),vf=ca>0,vb=ca<0;
  sdF.style.opacity=(vf?Math.max(0,.5-df*.6):0).toFixed(3);sdB.style.opacity=(vb?Math.max(0,.5-db*.6):0).toFixed(3);
  glF.style.opacity=(vf?Math.pow(df,9)*1.0:0).toFixed(3);glB.style.opacity=(vb?Math.pow(db,9)*1.0:0).toFixed(3);
  glF.style.transform='translateX('+(((a%360)+360)%360-180)*.35+'px)';glB.style.transform=glF.style.transform}
function rest(deg){draw(0,deg,0,0,0)}
function land(r,fx){skipOff();
  setBig(r?L.tails:L.heads,'word');setHint('');$('method').textContent=L.ready;
  histAdd(r?L.tails:L.heads,'');
  if(fx){pulse('flash');pulse('ring');sparks(34);shake()}
  sfxHit('coin');unfocus();busy=false;lock(false)}
function end(r){clearTM();skipOff();if(raf){cancelAnimationFrame(raf);raf=0}cur=r*180;rest(cur);land(r,true)}
var KN=null;
// thumb flick, the spin whirr in the air (flutters as the coin turns edge-on, falls in pitch), dread swell, glints at the top of the arc
function coinToss(){var K=KN=sfxKit();if(!K)return;var T=K.T,N=K.N;
  K.ring({f:3100,d:.5,v:.05,rv:.6,pan:-.2});
  N({f:600,f2:3200,d:.18,v:.07,q:1.4,a:.3,pan:-.2});
  var F=1.3;   /* flight is a bit shorter than the first long version - stretch the whirr and dread swell, the whirr slows as the spin does */
  K.M({f:2300,f2:1100,lf:10,lf2:4,t:.05,d:1.15*F,v:.026,at:.25,rv:.35});
  K.M({f:3450,f2:1700,lf:10,lf2:4,t:.05,d:1.15*F,v:.014,at:.25,rv:.4,type:'sine',pan:.2});
  T({f:50,f2:110,d:1.25*F,v:.13,type:'sawtooth',lp:260,at:1.1*F});
  N({f:4000,f2:9000,t:.1,d:1.1*F,v:.03,type:'highpass',a:.95});
  K.ring({f:4200,t:.55,d:.35,v:.018,rv:.8,pan:.4});K.ring({f:4800,t:.85,d:.3,v:.012,rv:.8,pan:-.3})}
// gold coin on a hard table: ringing strike + thunk; the last call (v<.3) is the spin-down chatter that speeds up and rises in pitch
function clink(v){var K=KN;if(!K)return;var T=K.T,N=K.N,p=sfR(-.2,.2);
  K.ring({f:2250+sfR(0,350),d:.25+.7*v,v:.06*v+.012,rv:.5,pan:p});
  T({f:190,f2:80,d:.1+.08*v,v:.16*v+.04,pan:p});
  N({f:4200,d:.02,v:.1*v+.015,type:'highpass',pan:p});
  N({f:1400,f2:500,d:.07,v:.05*v,q:2,a:.1,rv:.2,pan:p});
  if(v>.8)T({f:75,f2:36,d:.4,v:.18,rv:.15});
  if(v<.3){var t=.06,dt=.12,i=0;
    while(i<14){var w=Math.max(.3,.8-i*.04);K.ring({f:2500+i*70,t:t,d:.12,v:.04*w,rv:.35,pan:sfR(-.1,.1)});T({f:210+i*5,f2:120,t:t,d:.035,v:.03*w,pan:p});t+=dt;dt*=.86;i++}
    N({f:3000,f2:6500,t:.65,d:.3,v:.03,q:1.2,a:.4})}}
function flip(){if(busy)return;busy=true;lock(true);say('');var r=rnd(2);faces(false);bigIdle();setHint('');
  if(quick()){cur=r*180;rest(cur);land(r,false);return}
  stage.classList.add('focus');skipOn(function(){sfxStop();end(r)});
  var turns=9+rnd(4),POST=700,delta=((r*180-cur)%360+360)%360,amount=360*turns+delta,start=cur,
      TF=1500,PH=76,B1=480,B2=300,SET=1150,SPT=B1+B2+SET,TOT=TF+SPT,wA=(8+rnd(6))*(rnd(2)?1:-1),t0=0,s1=0,s2=0,c1=0;
  coinToss();
  /* one toss: spins fast through the air, comes down, bounces twice while still spinning (spin keeps slowing), then settles on the chosen face */
  function frame(now){if(!t0)t0=now;var e=now-t0,y,a,ry=0;
    if(e<TF){var s=e/TF;y=PH*4*s*(1-s);a=start+(amount-POST)*s}
    else{var q=e-TF,yy=0;
      if(q<B1){var u=q/B1;yy=26*4*u*(1-u);if(!s1){s1=1;clink(1)}}
      else if(q<B1+B2){var u2=(q-B1)/B2;yy=9*4*u2*(1-u2);if(!s2){s2=1;clink(.55)}}
      else if(!c1){c1=1;clink(.28)}
      var sq=Math.min(1,q/SPT);a=start+amount-POST*Math.pow(1-sq,2.2);
      var sec=Math.max(0,q-B1-B2)/1000;ry=wA*Math.exp(-sec*4)*Math.cos(2*Math.PI*(4*sec+3*sec*sec));
      y=yy}
    draw(y,a,ry,0,0);
    if(e<TOT){raf=requestAnimationFrame(frame)}else{raf=0;end(r)}}
  raf=requestAnimationFrame(frame)}
$('go').addEventListener('click',flip);
faces(true);rest(0);$('method').textContent=L.ready;
"""

# ------------------------------------------------------------------------------------------ cups
CUPS_JS = r"""
var cst=$('csstage'),inBox=$('csinputs'),hint2=$('cshint'),bGo=$('go'),KC=null;
function cupPan(s){return n>1?(s/(n-1))*1.6-.8:0}
// cups slammed down over the numbers, left to right
function cupsDown(){var K=KC;if(!K)return;for(var i=0;i<n;i++){var t=i*.045,p=cupPan(i);
  K.T({f:150+sfR(0,30),f2:60,t:t,d:.22,v:.17,pan:p});K.T({f:520,f2:240,t:t,d:.06,v:.06,type:'triangle',pan:p});
  K.N({f:1300,f2:260,t:t,d:.12,v:.1,type:'lowpass',a:.05,rv:.2,pan:p});K.N({f:3400,t:t,d:.014,v:.05,type:'highpass',pan:p})}
  K.N({f:300,f2:2400,d:.25,v:.05,q:1,a:.9,rv:.3})}
// tension that builds through the whole shuffle
function cupRise(t,d){var K=KC;if(!K)return;
  K.T({f:50,f2:130,t:t,d:d,v:.1,type:'sawtooth',lp:280,at:d*.85});K.N({f:500,f2:5000,t:t,d:d,v:.05,q:1.1,a:.92,rv:.3});K.T({f:300,f2:1200,t:t,d:d,v:.025,at:d*.85,rv:.5})}
// two cups swap places: slide + tock, panned to where the cups are, getting more intense as the shuffle goes on
function cupSwap(a,b,dur,pr){var K=KC;if(!K)return;var d=Math.max(.05,dur/1000+.03),g=.7+.3*pr;
  [a,b].forEach(function(s,j){var p=cupPan(s),u=j?.7:1;
    K.N({f:420+sfR(0,200),f2:1500+sfR(0,500),d:d,v:.06*g*u,q:1.6,a:.5,rv:.15,pan:p});
    K.T({f:300+sfR(0,120),f2:150,t:d*.7,d:.05,v:.05*g*u,type:'triangle',pan:p});
    K.N({f:1700,f2:400,t:d*.7,d:.05,v:.05*g*u,type:'lowpass',a:.1,pan:p})})}
// cups come to rest: heavy thud + a bell that says "now pick one"
function cupSettle(){var K=sfxKit();if(!K)return;
  K.T({f:120,f2:40,d:.6,v:.3});K.N({f:1200,f2:200,d:.3,v:.14,type:'lowpass',a:.05,rv:.3});K.N({f:2500,d:.02,v:.06,type:'highpass'});
  K.ring({f:988,t:.1,d:.9,v:.04,rv:.7});K.ring({f:1319,t:.24,d:.9,v:.035,rv:.7,pan:.2})}
// lifting the chosen cup: thud, air rush and a rising shimmer into the reveal; then the other cups give up their numbers
function cupPick(){var K=sfxKit();if(!K)return;var d=RM?0:.52,g=RM?0:.9,i;
  K.T({f:170,f2:70,d:.25,v:.18});K.N({f:900,f2:300,d:.2,v:.1,type:'lowpass',rv:.2});
  if(d){K.N({f:400,f2:4200,d:d,v:.07,q:1.1,a:.92,rv:.3});K.T({f:200,f2:1000,d:d,v:.05,at:d*.85,rv:.5});K.T({f:55,f2:115,d:d,v:.12,at:d*.85})}
  sfxReveal(K,'cup',d);
  for(i=0;i<n-1;i++)K.T({f:880*Math.pow(1.1225,i),t:d+g+i*.05,d:.5,v:.03,rv:.7,pan:cupPan(i)});
  K.N({f:3000,f2:800,t:d+g,d:.35,v:.04,q:1.2,a:.2,rv:.4})}
var CUP='<svg class="cs-body" viewBox="0 0 100 110" preserveAspectRatio="none" aria-hidden="true" focusable="false"><path d="M20 4h60l14 98H6z" fill="url(#csg)"/><path d="M31 14l-9 74" stroke="rgba(255,255,255,.4)" stroke-width="7" stroke-linecap="round" fill="none"/><ellipse cx="50" cy="5" rx="30" ry="4" fill="rgba(255,255,255,.35)"/><rect x="2" y="93" width="96" height="15" rx="7.5" fill="rgba(255,255,255,.28)"/></svg>';
var picked=-1,n=3,startN=3,mode='quick',vals=['','','','','','','','','',''],cups=[],slotCup=[],phase='ready',cw=90,ch=99,lift=70,sw=100,cols=3,rows=1,pitch=0,opened=false;
function quickNums(){var a=[],i;for(i=1;i<=n;i++)a.push(i);return a}
function buildInputs(){inBox.innerHTML='';for(var i=0;i<n;i++){(function(i){var inp=document.createElement('input');inp.type='text';inp.setAttribute('inputmode','numeric');inp.maxLength=7;inp.autocomplete='off';inp.className='cs-in';inp.dir='ltr';inp.placeholder='#';inp.value=vals[i];inp.setAttribute('aria-label',L.cs_cup+' '+(i+1));
  inp.addEventListener('input',function(){var v=inp.value.replace(/[^0-9\-]/g,'');if(v!==inp.value)inp.value=v;vals[i]=v;inp.classList.remove('bad');say('');if(phase==='ready')showNums()});
  inp.addEventListener('keydown',function(e){if(e.key==='Enter'){e.preventDefault();bGo.click()}});inBox.appendChild(inp)})(i)}}
function renderMode(){mode=rad('csmode');
  if(mode==='quick'){inBox.hidden=true;inBox.innerHTML='';hint2.textContent='';hint2.hidden=true}
  else{hint2.textContent=L.cs_enter;hint2.hidden=false;inBox.hidden=false;buildInputs()}}
function shownNums(){if(mode==='quick')return quickNums();var out=[],i;for(i=0;i<n;i++){var v=(vals[i]||'').trim();out.push(/^-?\d{1,6}$/.test(v)?parseInt(v,10):'?')}return out}
function showNums(){var a=shownNums();cups.forEach(function(c,i){c.num=a[i];c.numEl.textContent=String(a[i]);fitNum(c);c.el.classList.remove('ghost');c.el.classList.add('open')});opened=true}
function getNumbers(){if(mode==='quick')return quickNums();var out=[],bad=-1,i,ins=inBox.querySelectorAll('.cs-in');
  for(i=0;i<n;i++){var v=(vals[i]||'').trim();ins[i].classList.remove('bad');if(/^-?\d{1,6}$/.test(v))out.push(parseInt(v,10));else{ins[i].classList.add('bad');if(bad<0)bad=i}}
  if(bad>=0){ins[bad].focus();return null}return out}
function place(){for(var s=0;s<n;s++){var col=s%cols,row=Math.floor(s/cols),inRow=Math.min(cols,n-row*cols),off=(cols-inRow)*sw/2;
  cups[slotCup[s]].el.style.transform='translate('+Math.round(col*sw+off+(sw-cw)/2)+'px,'+(row*pitch)+'px)'}}
function fitNum(c){var len=String(c.num).length;c.numEl.style.fontSize=Math.max(11,Math.min(cw*.55,cw*1.0/(len*.62)))+'px'}
function layout(instant){var Wd=cst.clientWidth||300;rows=(n>3&&Wd/n<62)?2:1;cols=Math.ceil(n/rows);sw=Wd/cols;cw=Math.max(34,Math.min(104*(window.FSK||1),sw*.84));ch=Math.round(cw*1.1);lift=Math.round(ch*(rows>1?.6:.72));pitch=rows>1?Math.round(ch*1.42):0;
  cst.style.setProperty('--cw',cw+'px');cst.style.setProperty('--ch',ch+'px');cst.style.setProperty('--lift',lift+'px');cst.style.height=(lift+pitch*(rows-1)+ch+18)+'px';
  if(instant)cst.classList.add('nt');place();if(instant){void cst.offsetWidth;cst.classList.remove('nt')}
  cups.forEach(function(c){if(c.el.classList.contains('open'))fitNum(c)})}
function ui(){var ph=phase;bGo.disabled=!(ph==='ready'||ph==='done');bGo.textContent=ph==='done'?L.cs_again:L.cs_shuffle;
  if(ph==='ready')setHint(L.cs_ready);else if(ph==='shuffling')setHint(L.cs_shuffling);else if(ph==='pick')setHint(L.cs_pick,'pk');else setHint('');
  cst.classList.toggle('pick',ph==='pick')}
function build(nums){cst.querySelectorAll('.cs-cup').forEach(function(e){e.remove()});cups=[];slotCup=[];
  nums.forEach(function(v,i){var b=document.createElement('button');b.type='button';b.className='cs-cup';b.disabled=true;b.dataset.i=i;b.setAttribute('aria-label',L.cs_cup+' '+(i+1));
    b.innerHTML='<span class="cs-hop"><span class="cs-shadow"></span><span class="cs-num"></span>'+CUP+'</span>';
    b.addEventListener('click',function(){pickCup(+b.dataset.i)});cst.appendChild(b);
    cups.push({el:b,hop:b.firstChild,numEl:b.querySelector('.cs-num'),num:v});slotCup.push(i)})}
function rebuild(){clearTM();skipOff();phase='ready';opened=false;say('');bigIdle();stage.classList.remove('focus');lockSet(false);
  build(shownNums());layout(true);showNums();ui();$('method').textContent=L.ready}
function norep(){var e=$('csnorep');return !!(e&&e.checked)}
/* no repeats: the cup that was picked leaves the table, the rest slide together and get shuffled again */
function dropPicked(){var i=picked,c=cups[i];if(!c)return;picked=-1;
  slotCup=slotCup.filter(function(x){return x!==i}).map(function(x){return x>i?x-1:x});cups.splice(i,1);
  cups.forEach(function(x,k){x.el.dataset.i=k});c.el.remove();n=cups.length;
  /* keep the dropdown and the label in step with the cups that are really on the table */
  var sel=$('cscount');if(sel&&n>=2)sel.value=String(n);$('method').textContent=L.cs_cups+': '+n;layout(false)}
function setup(){n=+rad('cscount');startN=n;renderMode();rebuild()}
function hop(c,dy,dur){if(c.hop.animate)c.hop.animate([{transform:'translateY(0)'},{transform:'translateY('+dy+'px)',offset:.5},{transform:'translateY(0)'}],{duration:dur,easing:'ease-in-out'})}
function swapSlots(a,b,dur){var ca=cups[slotCup[a]],cb=cups[slotCup[b]],t=slotCup[a];slotCup[a]=slotCup[b];slotCup[b]=t;
  cst.style.setProperty('--mv',dur+'ms');ca.el.style.zIndex=3;cb.el.style.zIndex=2;place();
  if(!RM&&dur>0){hop(ca,-Math.round(ch*.3),dur);hop(cb,Math.round(ch*.14),dur)}
  later(function(){ca.el.style.zIndex='';cb.el.style.zIndex=''},dur+20)}
function closeAll(){cups.forEach(function(c){c.el.classList.remove('open');c.el.classList.remove('ghost')});if(opened){later(function(){cups.forEach(function(c){c.numEl.textContent=''})},560)}}
function shuffle(){if(phase!=='ready'&&phase!=='done')return;clearTM();var wasOpen=opened;closeAll();opened=false;phase='shuffling';bigIdle();
  cups.forEach(function(c){c.el.disabled=true});ui();lockSet(true);stage.classList.add('focus');
  var total=n<2?0:n<=3?24:n<=5?36:48,k=0,la=-1,lb=-1,fast=quick();
  function pair(){var a,b;do{a=rnd(n);b=rnd(n-1);if(b>=a)b++}while(n>2&&((a===la&&b===lb)||(a===lb&&b===la)));la=a;lb=b;return[a,b]}
  function instant(){clearTM();skipOff();sfxStop();while(k<total){var p=pair();swapSlots(p[0],p[1],0);k++}finish()}
  function step(){if(k>=total){finish();return}
    var p=pair(),dur=Math.round(46-(k/total)*18);swapSlots(p[0],p[1],dur);
    cupSwap(p[0],p[1],dur,k/total);k++;later(step,dur+6)}
  if(fast){instant();return}
  KC=sfxKit();if(KC){if(wasOpen)cupsDown();cupRise(wasOpen?.64:.25,total*.043)}
  skipOn(instant);
  later(step,wasOpen?640:250)}
function finish(){phase='pick';skipOff();
  /* fair: once the cups stop, numbers are secretly re-dealt at random, so tracking a cup cannot help */
  var dn=cups.map(function(c){return c.num}),di,dj,dt;for(di=dn.length-1;di>0;di--){dj=rnd(di+1);dt=dn[di];dn[di]=dn[dj];dn[dj]=dt}cups.forEach(function(c,k){c.num=dn[k]});
  for(var s=0;s<n;s++){var c=cups[slotCup[s]];cst.appendChild(c.el);c.el.setAttribute('aria-label',L.cs_cup+' '+(s+1));c.el.disabled=false}
  lockSet(false);ui();cupSettle();var f=cups[slotCup[0]];if(f)f.el.focus({preventScroll:true})}
function pickCup(i){if(phase!=='pick')return;phase='revealing';var c=cups[i];c.numEl.textContent=String(c.num);fitNum(c);c.el.classList.add('open');opened=true;
  cups.forEach(function(x){x.el.disabled=true});ui();bGo.disabled=true;
  cupPick();picked=i;
  later(function(){
    var cr=c.el.getBoundingClientRect(),sr=stage.getBoundingClientRect();
    later(function(){cups.forEach(function(x){if(x!==c){x.numEl.textContent=String(x.num);fitNum(x);x.el.classList.add('ghost','open')}})},RM?0:900);
    setBig(c.num);setHint('');$('method').textContent=L.cs_cups+': '+n;histAdd(c.num,'\ud83e\udd64 \u00d7'+n);
    stage.style.setProperty('--rx',(cr.left-sr.left+cr.width/2)+'px');stage.style.setProperty('--ry',(cr.top-sr.top+cr.height*.55)+'px');pulse('flash');pulse('ring');sparks(36,cr.left-sr.left+cr.width/2,cr.top-sr.top+ch*.3);shake();
    phase='done';ui();if(norep()&&n===1)setHint(L.cs_last);else if(norep())setHint(L.cs_left+' '+(n-1));unfocus()},RM?0:520)}
bGo.addEventListener('click',function(){if(phase!=='ready'&&phase!=='done')return;
  if(phase==='done'&&norep()){if(n>1){dropPicked();say('');shuffle();return}
    /* last cup was picked: start a fresh round with the full cup count */
    n=startN;var sel=$('cscount');if(sel)sel.value=String(n);renderMode();rebuild()}
  var nm=getNumbers();if(!nm){say(L.cs_err,true);return}say('');
  cups.forEach(function(c,i){c.num=nm[i]});shuffle()});
document.querySelectorAll('#cscount,input[name=csmode],#csnorep').forEach(function(r){r.addEventListener('change',function(){if(phase==='shuffling')return;setup()})});
window.addEventListener('resize',function(){layout(true)});
setup();
"""


# ------------------------------------------------------------------------------------------ markup
def _e(s):
    return html.escape(s, quote=False)


def _radio(name, items, checked, cls=""):
    return "".join(
        '<label class="mode"><input type="radio" name="%s" value="%s"%s><span>%s</span></label>'
        % (name, v, " checked" if v == checked else "", t) for v, t in items)


def _options(lab, extra=""):
    return ('<div class="grp"><div class="lbl" id="g-opt">%s</div><div class="chips" role="group" aria-labelledby="g-opt">'
            '<label class="mode"><input type="checkbox" id="qskip"><span><b>%s</b></span></label>'
            '<label class="mode"><input type="checkbox" id="snd" checked><span><b>\U0001f50a %s</b></span></label>%s</div></div>'
            % (_e(lab["opts"]), _e(lab["qskip"]), _e(lab["sound"]), extra))


def _box(inner, label):
    return '<section class="card setcard tool" aria-label="%s"><div class="setbox tset">%s</div></section>\n' % (_e(label), inner)


def _hist(lab, icon):
    return ('<div class="hist" id="hist" data-ic="%s" hidden><div class="hhead"><div class="htitle">%s</div><div class="hacts">'
            '<button class="hclear" id="hcopyall" type="button">%s</button><button class="hclear" id="hclear" type="button">%s</button></div></div>'
            '<ol class="hlist" id="hlist" aria-label="%s"></ol></div>'
            % (icon, _e(lab["hist"]), _e(lab["hcopyall"]), _e(lab["hclear"]), _e(lab["hist"])))


def _result(lab, h1, mode, scene, go_label, icon, extra="", hide_stage=True):
    return ('<section class="card res tool" aria-labelledby="rh">\n<h2 class="sr" id="rh">%s</h2>\n'
            '<div class="method" id="method">%s</div>\n<div class="sw">\n'
            '<div class="stage tstage" id="stage" data-m="%s"%s>\n%s\n'
            '<div class="ov vig"></div><div class="ov flash" id="flash"></div><div class="ov ring" id="ring"></div><canvas id="fx"></canvas>\n</div>\n'
            '<button class="rskip" id="rskip" type="button">%s</button>\n</div>\n'
            '<div class="big idle" id="big" aria-live="polite" aria-atomic="true">?</div>\n<p class="hint" id="hint"></p>\n'
            '<button class="go" id="go" type="button">%s</button>\n<p class="msg" id="msg" role="status"></p>\n%s\n</section>'
            % (_e(h1), _e(lab["ready"]), mode, ' aria-hidden="true"' if hide_stage else "", scene,
               _e(lab["rskip"]), _e(go_label), _hist(lab, icon)) + "\n" + extra)


def _first_sentence(t):
    best = None
    for ch in ".。!?！？।":
        k = t.find(ch)
        if k > 20 and (best is None or k < best):
            best = k
    return t[:best + 1] if best is not None else t


def card_ui(slug, lab, h1):
    """-> (result card + settings card html, script code)"""
    if slug == "dice":
        scene = ('<svg width="0" height="0" style="position:absolute" aria-hidden="true" focusable="false"><defs>'
                 '<linearGradient id="dgr" x1="0" y1="0" x2="1" y2="1"><stop offset="0" style="stop-color:var(--brand)"/>'
                 '<stop offset="1" style="stop-color:var(--brand2)"/></linearGradient></defs></svg>'
                 '<div class="s-dice"><div class="dfloor"></div><div class="dwrap" id="dwrap"></div></div>')
        res = _result(lab, h1, "dice", scene, lab["roll"], "\U0001f3b2", extra=_box(_options(lab), h1))
        return res, DICE_JS
    if slug == "coin-flip":
        layers = "".join('<i class="kl" style="transform:translateZ(%dpx)"></i>' % z for z in range(-6, 7))
        scene = ('<div class="s-coin"><div class="kfloor"></div><div class="kwrap" id="kwrap"><i class="ksh" id="ksh"></i>'
                 '<div class="kview"><div class="kcoin" id="kcoin">%s'
                 '<div class="kf h" id="kfront"><div class="kfc" id="kfc1"></div><i class="ksd" id="ksd1"></i><i class="kgl" id="kgl1"></i></div>'
                 '<div class="kf t" id="kback"><div class="kfc" id="kfc2"></div><i class="ksd" id="ksd2"></i><i class="kgl" id="kgl2"></i></div>'
                 '</div></div></div></div>' % layers)
        res = _result(lab, h1, "coin", scene, lab["flip"], "\U0001fa99", extra=_box(_options(lab), h1))
        return res, COIN_JS
    # cup shuffle
    defs = ('<svg width="0" height="0" style="position:absolute" aria-hidden="true" focusable="false"><defs>'
            '<linearGradient id="csg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" style="stop-color:var(--brand)"/>'
            '<stop offset="1" style="stop-color:var(--brand2)"/></linearGradient></defs></svg>')
    scene = '<div class="s-cups"><div class="cs-stage" id="csstage"></div></div>'
    inner = ('<div class="grp"><div class="lbl" id="g-c">%s</div><select class="msel" id="cscount" aria-labelledby="g-c">%s</select></div>'
             % (_e(lab["cs_cups"]), "".join('<option value="%d"%s>%d</option>' % (k, " selected" if k == 3 else "", k) for k in range(2, 11)))
             + '<div class="grp"><div class="lbl" id="g-m">%s</div><div class="chips" role="radiogroup" aria-labelledby="g-m">%s</div>'
             % (_e(lab["cs_mode"]), _radio("csmode", [("quick", _e(lab["cs_quick"])), ("custom", _e(lab["cs_custom"]))], "quick"))
             + '<p class="cs-hint" id="cshint"></p><div class="cs-inputs" id="csinputs" hidden></div></div>'
             + _options(lab, '<label class="mode"><input type="checkbox" id="csnorep"><span><b>%s</b></span></label>' % _e(lab["cs_norep"])))
    res = _result(lab, h1, "cups", defs + scene, lab["cs_shuffle"], "\U0001f964", hide_stage=False, extra=_box(inner, h1))
    return res, CUPS_JS

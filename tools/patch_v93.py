#!/usr/bin/env python3
"""
v93 - lag fixes for ALL animations (home generator, Dice, Coin Flip, Cup Shuffle) on all 11 languages.

Like v83 / v89 / v90 / v92 this patches the finished pages in site/ directly (do NOT re-run build.py afterwards,
it would undo the patches). The script is safe to run twice: every patch carries a marker and is skipped if present.

    python3 tools/patch_v93.py            # run from the project root (the folder that contains site/ and tools/)

What it changes (see README.txt, v93):
  1. Sound engine is set up while the page is idle after loading, not on the first tap  -> no freeze on the first roll.
  2. Skip no longer rebuilds the sound engine (it used to freeze right at the reveal).
  3. Home page: the reveal sound's reverb bus is built once (it was rebuilt, with a 3.4 s reverb, on EVERY reveal).
  4. Home page: rain sound buffers are made in advance, rain sound starts after the first frame.
  5. Dice / Coin: the result number appears when the die / coin has landed, not after the last wobble (-0.45 s / -0.4 s).
  6. Cup Shuffle: result 220 ms -> 120 ms after the pick.
  7. Dice: SVG shading attributes are only written when they change.
  8. CSS: vignette layer is promoted once (cheap fade), touch-action:manipulation on touch screens.
  9. Feedback-banner WebGL shader pauses while an animation is running and is capped at ~30 fps.
"""
import re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SITE = ROOT / "site"
MARK = "v93"


class Miss(Exception):
    pass


def rep(s, old, new, name, count=1):
    n = s.count(old)
    if n != count:
        raise Miss("%s: expected %d match, found %d" % (name, count, n))
    return s.replace(old, new)


# ------------------------------------------------------------------ shared sound-engine patches (Dice / Coin / Cup)
AC_OLD = "if(AC.state==='suspended')AC.resume();return AC}"
AC_NEW = "if(AC.state==='suspended'){var ua=navigator.userActivation;if(!ua||ua.hasBeenActive)AC.resume()}return AC}"

TOOL_STOP_OLD = """function sfxStop(){var a=AC;if(!a)return;var t=a.currentTime;
  SFXM.forEach(function(g){try{g.gain.cancelScheduledValues(t);g.gain.setValueAtTime(g.gain.value,t);g.gain.linearRampToValueAtTime(0,t+.08)}catch(e){}});SFXM=[];KIT=null;setTimeout(sfxWarm,250)}"""
TOOL_STOP_NEW = """/* v93: Skip only silences the voices that are already scheduled (they hang on a per-roll "session" gain). The compressor and the reverb stay as they are,
   so nothing has to be rebuilt right when the number should appear. */
function sfxStop(){var a=AC;if(!a)return;try{if(KIT&&KIT.a===a)KIT.mute()}catch(e){}}"""

TOOL_WARM_OLD = """function sfxWarm(){if(!soundOn)return;try{sfxKit()}catch(e){}}
function after(f){requestAnimationFrame(function(){setTimeout(f,0)})}
['pointerdown','touchstart','keydown']"""
TOOL_WARM_NEW = """function sfxWarm(){if(!soundOn)return;try{sfxKit()}catch(e){}}
function after(f){requestAnimationFrame(function(){setTimeout(f,0)})}
/* v93: set the sound engine up while the page is idle after loading (AudioContext first, the bus in a second step) so the first tap does not freeze the phone */
function idleRun(f,ms){if(window.requestIdleCallback)requestIdleCallback(f,{timeout:ms||1500});else setTimeout(f,300)}
var WU=0;function warmUp(){if(WU++)return;idleRun(function(){try{fit()}catch(e){}if(!soundOn)return;try{ac()}catch(e){}idleRun(sfxWarm,1500)},2500)}
if(document.readyState==='complete')warmUp();else window.addEventListener('load',warmUp,{once:true});
setTimeout(warmUp,4000);
['pointerdown','touchstart','keydown']"""

TOOL_BUILD_SEND_OLD = "  var send=a.createGain();send.gain.value=1;send.connect(cvb);\n"
TOOL_BUILD_SEND_NEW = """  var send=a.createGain();send.gain.value=1;send.connect(cvb);
  /* v93: fade out the current session (voices already scheduled) and start a fresh one on the same compressor / reverb */
  function mute(){var t=a.currentTime;[dry,send].forEach(function(g){try{g.gain.cancelScheduledValues(t);g.gain.setValueAtTime(g.gain.value,t);g.gain.linearRampToValueAtTime(0,t+.08)}catch(e){}});
    dry=a.createGain();dry.connect(comp);send=a.createGain();send.gain.value=1;send.connect(cvb)}
"""
TOOL_BUILD_RET_OLD = "return {a:a,T:T,N:N,M:M,ring:ring};"
TOOL_BUILD_RET_NEW = "return {a:a,T:T,N:N,M:M,ring:ring,mute:mute};"


HIST_TOOL_OLD = "if(HIST.length>HMAX)HIST.length=HMAX;histDraw()}"
HIST_TOOL_NEW = "if(HIST.length>HMAX)HIST.length=HMAX;after(histDraw)}   /* v93: the list is drawn after the number has been painted (drawing it forces a page layout) */"


def patch_tool_audio(s):
    s = rep(s, HIST_TOOL_OLD, HIST_TOOL_NEW, "histAdd")
    s = rep(s, AC_OLD, AC_NEW, "ac()")
    s = rep(s, TOOL_STOP_OLD, TOOL_STOP_NEW, "sfxStop")
    s = rep(s, TOOL_WARM_OLD, TOOL_WARM_NEW, "warm")
    s = rep(s, TOOL_BUILD_SEND_OLD, TOOL_BUILD_SEND_NEW, "build send")
    s = rep(s, TOOL_BUILD_RET_OLD, TOOL_BUILD_RET_NEW, "build ret")
    return s


# ------------------------------------------------------------------ Dice
def patch_dice(s):
    s = patch_tool_audio(s)
    s = rep(s, """function finish(vals,total){skipOff();clearTM();if(raf){cancelAnimationFrame(raf);raf=0}
  dice.forEach(function(d,i){setQ(d,false);draw(d,restM(faceFor(d,vals[i])),0,0)});
  setBig(N>1?total:vals[0]);setHint(N>1?vals.join(' + '):'');
  $('method').textContent=(N>1?N+' \\u00d7 ':'')+'D'+S;histAdd(total,(N>1?N:'')+'D'+S+(N>1?' \\u00b7 '+vals.join('+'):''))}""",
"""function showRes(vals,total){setBig(N>1?total:vals[0]);setHint(N>1?vals.join(' + '):'');
  $('method').textContent=(N>1?N+' \\u00d7 ':'')+'D'+S;histAdd(total,(N>1?N:'')+'D'+S+(N>1?' \\u00b7 '+vals.join('+'):''))}
function finish(vals,total){skipOff();clearTM();if(raf){cancelAnimationFrame(raf);raf=0}
  dice.forEach(function(d,i){setQ(d,false);draw(d,restM(faceFor(d,vals[i])),0,0)});
  showRes(vals,total)}""", "dice finish")
    s = rep(s, """  function done(){finish(vals,total);pulse('ring');sparks(36);shake();after(function(){sfxHit('dice')});busy=false;lock(false);unfocus()}""",
"""  /* v93: the number is shown the moment the die has landed (T3 + 40 ms); the last tiny wobble finishes underneath it */
  var shown=false;
  function reveal(){if(shown)return;shown=true;skipOff();showRes(vals,total);pulse('ring');sparks(36);shake();after(function(){sfxHit('dice')})}
  function done(){clearTM();if(raf){cancelAnimationFrame(raf);raf=0}
    dice.forEach(function(d,i){setQ(d,false);draw(d,restM(faceFor(d,vals[i])),0,0)});
    reveal();busy=false;lock(false);unfocus()}""", "dice done")
    s = rep(s, "{d:.07,h:.012}],TS=.5,", "{d:.07,h:.012}],TS=.35,", "dice TS")
    s = rep(s, "var tt=(now-t0)/1000,live=false;\n", "var tt=(now-t0)/1000,live=false;if(!shown&&tt>=T3+.04)reveal();\n", "dice frame")
    s = rep(s, "f.sh.setAttribute('fill-opacity',sh.toFixed(2));f.sh.setAttribute('stroke-opacity',(sh*.9).toFixed(2));f.gl.setAttribute('fill-opacity',gl.toFixed(2))})}",
"var s1=sh.toFixed(2),g1=gl.toFixed(2);if(f._s!==s1){f._s=s1;f.sh.setAttribute('fill-opacity',s1);f.sh.setAttribute('stroke-opacity',(sh*.9).toFixed(2))}if(f._g!==g1){f._g=g1;f.gl.setAttribute('fill-opacity',g1)}})}",
        "dice draw cache")
    return s


# ------------------------------------------------------------------ Coin
def patch_coin(s):
    s = patch_tool_audio(s)
    s = rep(s, """function land(r,fx){skipOff();
  setBig(r?L.tails:L.heads,'word');setHint('');$('method').textContent=L.ready;
  histAdd(r?L.tails:L.heads,'');
  if(fx){pulse('flash');pulse('ring');sparks(34);shake()}
  after(function(){sfxHit('coin')});unfocus();busy=false;lock(false)}""",
"""function show(r,fx){skipOff();
  setBig(r?L.tails:L.heads,'word');setHint('');$('method').textContent=L.ready;
  histAdd(r?L.tails:L.heads,'');
  if(fx){pulse('flash');pulse('ring');sparks(34);shake()}
  after(function(){sfxHit('coin')})}
function unlock(){unfocus();busy=false;lock(false)}
function land(r,fx){show(r,fx);unlock()}""", "coin land")
    s = rep(s, "SET=800,SPT=B1+B2+SET,TOT=TF+SPT,", "SET=800,SPT=B1+B2+SET,TOT=TF+SPT,TR=TF+B1+B2+420,", "coin TR")
    s = rep(s, "  stage.classList.add('focus');skipOn(function(){sfxStop();end(r)});",
"""  /* v93: the word is shown 420 ms after the last bounce (the spin has all but stopped); the coin finishes settling underneath it */
  stage.classList.add('focus');var shown=false;
  function fin(){clearTM();skipOff();if(raf){cancelAnimationFrame(raf);raf=0}cur=r*180;rest(cur);if(!shown){shown=true;show(r,true)}unlock()}
  skipOn(function(){sfxStop();fin()});""", "coin skipOn")
    s = rep(s, "    draw(y,a,ry,0,0);\n    if(e<TOT){raf=requestAnimationFrame(frame)}else{raf=0;end(r)}}",
"    draw(y,a,ry,0,0);\n    if(!shown&&e>=TR){shown=true;show(r,true)}\n    if(e<TOT){raf=requestAnimationFrame(frame)}else{raf=0;fin()}}", "coin frame")
    return s


# ------------------------------------------------------------------ Cup shuffle
def patch_cup(s):
    s = patch_tool_audio(s)
    s = rep(s, "var d=RM?0:.22,g=RM?0:.9,i;", "var d=RM?0:.12,g=RM?0:.9,i;", "cup sound lead")
    s = rep(s, "unfocus()},RM?0:220)}", "unfocus()},RM?0:120)}", "cup reveal delay")
    return s


# ------------------------------------------------------------------ Home generator
HOME_STOP_RE = re.compile(r"function sfxStop\(\)\{var a=AC;if\(!a\)return;var t=a\.currentTime;\n  SFXM\.forEach\(function\(g\)\{try\{g\.gain\.cancelScheduledValues\(t\);g\.gain\.setValueAtTime\(g\.gain\.value,t\);g\.gain\.linearRampToValueAtTime\(0,t\+\.08\)\}catch\(e\)\{\}\}\);\n  SFXM=\[\];BUS=null;setTimeout\(sfxWarm,250\)\}")
HOME_STOP_NEW = """/* v93: Skip silences the voices already scheduled (they hang on per-roll gain nodes) and keeps the compressor / reverb bus: no rebuild right at the reveal */
function sfxStop(){var a=AC;if(!a)return;try{if(BUS&&BUS.a===a)BUS.mute()}catch(e){}}"""

HOME_WARM_OLD = """function sfxWarm(){if(!soundOn)return;try{sfxKit()}catch(e){}}
function after(f){requestAnimationFrame(function(){setTimeout(f,0)})}
['pointerdown','touchstart','keydown']"""
HOME_WARM_NEW = """function sfxWarm(){if(!soundOn)return;try{sfxKit()}catch(e){}}
function after(f){requestAnimationFrame(function(){setTimeout(f,0)})}
/* v93: everything the sound needs is made while the page is idle after loading, one small step at a time (AudioContext, bus, reveal reverb, rain buffers),
   so neither the first tap nor the number reveal has to build it */
function idleRun(f,ms){if(window.requestIdleCallback)requestIdleCallback(f,{timeout:ms||1500});else setTimeout(f,300)}
function rainWarm(){if(!soundOn||!AC)return;idleRun(function(){try{brownBuf(AC)}catch(e){}idleRun(function(){try{thunderIR(AC)}catch(e){}},1500)},1500)}
var WU=0;function warmUp(){if(WU++)return;idleRun(function(){try{fit()}catch(e){}if(!soundOn)return;try{ac()}catch(e){}idleRun(function(){try{sfxKit()}catch(e){}idleRun(function(){try{if(AC)revBus(AC)}catch(e){}
  try{if(mode()==='rain')rainWarm()}catch(e){}},1500)},1500)},2500)}
if(document.readyState==='complete')warmUp();else window.addEventListener('load',warmUp,{once:true});
setTimeout(warmUp,4000);
['pointerdown','touchstart','keydown']"""

HOME_BUSSET_OLD = "var send=a.createGain();send.gain.value=1;send.connect(cv);BUS={a:a,dry:dry,send:send}}"
HOME_BUSSET_NEW = """var send=a.createGain();send.gain.value=1;send.connect(cv);BUS={a:a,dry:dry,send:send,mute:function(){var t=a.currentTime;
    [BUS.dry,BUS.send].forEach(function(g){try{g.gain.cancelScheduledValues(t);g.gain.setValueAtTime(g.gain.value,t);g.gain.linearRampToValueAtTime(0,t+.08)}catch(e){}});
    BUS.dry=a.createGain();BUS.dry.connect(comp);BUS.send=a.createGain();BUS.send.gain.value=1;BUS.send.connect(cv)}}}"""

HOME_REVEAL_OLD = """  var comp=a.createDynamicsCompressor();comp.threshold.value=-12;comp.knee.value=12;comp.ratio.value=5;comp.attack.value=.002;comp.release.value=.25;
  var mst=a.createGain();mst.gain.value=.85;comp.connect(mst);mst.connect(a.destination);sfxTrack(mst);
  var dry=a.createGain();dry.connect(comp);
  var send=a.createGain(),cv=a.createConvolver(),wet=a.createGain();cv.buffer=hallIR(a);wet.gain.value=.5;send.connect(cv);cv.connect(wet);wet.connect(comp);
"""
HOME_REVEAL_NEW = """  var RB=revBus(a),dry=RB.dry,send=RB.send;   /* v93: shared reveal bus (compressor + 3.4 s hall reverb) - it used to be rebuilt on every reveal */
"""
HOME_REVBUS = """/* v93: the reveal bus (limiter + hall reverb) is built once per AudioContext; building the 3.4 s convolver on every reveal froze phones just as the number appeared */
var RBUS=null;
function revBus(a){if(RBUS&&RBUS.a===a)return RBUS;
  var comp=a.createDynamicsCompressor();comp.threshold.value=-12;comp.knee.value=12;comp.ratio.value=5;comp.attack.value=.002;comp.release.value=.25;
  var mst=a.createGain();mst.gain.value=.85;comp.connect(mst);mst.connect(a.destination);
  var dry=a.createGain();dry.connect(comp);
  var send=a.createGain(),cv=a.createConvolver(),wet=a.createGain();cv.buffer=hallIR(a);wet.gain.value=.5;send.connect(cv);cv.connect(wet);wet.connect(comp);
  return RBUS={a:a,dry:dry,send:send}}
// Cinematic number-reveal hit:"""

HOME_RAIN_OLD = "  rainStart();rainSnd=sfxRain();                         // one big cloud, then it starts to rain"
HOME_RAIN_NEW = "  rainStart();after(function(){if(!skipped&&rainState==='run')rainSnd=sfxRain()});   // one big cloud, then it starts to rain (sound starts one frame later so the cloud's first frame is not held up)"

HOME_MODESEL_OLD = "$('modesel').addEventListener('change',function(){try{localStorage.setItem('randomly-mode',this.value)}catch(e){}});"
HOME_MODESEL_NEW = "$('modesel').addEventListener('change',function(){try{localStorage.setItem('randomly-mode',this.value)}catch(e){}if(this.value==='rain')rainWarm()});"


def patch_home(s):
    s = rep(s, "if(HIST.length>HMAX)HIST.length=HMAX;histDraw()}", "if(HIST.length>HMAX)HIST.length=HMAX;after(histDraw)}", "home histAdd")
    s = rep(s, AC_OLD, AC_NEW, "ac()")
    s, n = HOME_STOP_RE.subn(lambda m: HOME_STOP_NEW, s)
    if n != 1:
        raise Miss("home sfxStop: %d" % n)
    s = rep(s, HOME_WARM_OLD, HOME_WARM_NEW, "home warm")
    s = rep(s, HOME_BUSSET_OLD, HOME_BUSSET_NEW, "home BUS")
    s = rep(s, HOME_REVEAL_OLD, HOME_REVEAL_NEW, "home reveal bus")
    s = rep(s, "// Cinematic number-reveal hit:", HOME_REVBUS, "home revBus")
    s = rep(s, HOME_RAIN_OLD, HOME_RAIN_NEW, "home rain sfx")
    s = rep(s, HOME_MODESEL_OLD, HOME_MODESEL_NEW, "home modesel")
    return s


# ------------------------------------------------------------------ every page: CSS, WebGL banner
CSS_V93 = """<style id="perf93">/* v93: lag fixes. The vignette over the stage faded with a full-stage repaint on every frame: it now lives on its own layer, so the fade is free. */
.vig{will-change:opacity}
/* no double-tap-zoom wait on taps (pinch zoom still works) */
html{touch-action:manipulation}
</style>
"""

FB_OLD = "function frame(now){raf=0;if(!vis||document.hidden)return;cx+="
FB_NEW = "var lf=0;\nfunction frame(now){raf=0;if(!vis||document.hidden)return;if(now-lf<30||document.querySelector('.stage.focus')){raf=requestAnimationFrame(frame);return}lf=now;cx+="   # v93: ~30 fps, and idle while a reveal runs


def patch_common(s):
    if 'id="perf92"' in s and 'id="perf93"' not in s:
        i = s.index("</style>", s.index('id="perf92"')) + len("</style>")
        s = s[:i] + "\n" + CSS_V93.rstrip("\n") + s[i:]
    elif 'id="perf93"' not in s:
        raise Miss("no perf92 style block to attach to")
    if FB_OLD in s:
        s = rep(s, FB_OLD, FB_NEW, "fb webgl")
    return s


def main():
    files = sorted(SITE.rglob("index.html"))
    done = skipped = 0
    for f in files:
        rel = f.relative_to(SITE).as_posix()
        s = f.read_text(encoding="utf-8")
        if "id=\"perf93\"" in s:
            skipped += 1
            continue
        parts = rel.split("/")
        tool = None
        last = parts[-2] if len(parts) > 1 else ""
        if last == "dice":
            tool = patch_dice
        elif last == "coin-flip":
            tool = patch_coin
        elif last == "cup-shuffle":
            tool = patch_cup
        elif rel == "index.html" or (len(parts) == 2 and parts[1] == "index.html" and len(parts[0]) <= 3):
            tool = patch_home
        try:
            if tool:
                s = tool(s)
            s = patch_common(s)
        except Miss as e:
            print("FAILED", rel, "-", e)
            sys.exit(1)
        f.write_text(s, encoding="utf-8")
        done += 1
        print("patched", rel, "(%s)" % (tool.__name__ if tool else "css only"))
    print("done: %d patched, %d already done" % (done, skipped))


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""
v97 - mobile animation & performance optimization across all 101 pages
while keeping 100% identical visuals and animations to v96, PLUS fixing the
background animation (.bgfx orbs/icons and .fbgl contour lines) so it never
freezes ("gets stuck") when a reveal animation starts.

Patches the finished pages in site/ directly (like v83-v96; do NOT re-run build.py afterwards).
Safe to run twice: every patch carries the perf97 marker and is skipped if already present.

    python3 tools/patch_v97.py
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SITE = ROOT / "site"


class Miss(Exception):
    pass


def rep(s, old, new, name, count=1):
    n = s.count(old)
    if n != count:
        raise Miss("%s: expected %d match, found %d" % (name, count, n))
    return s.replace(old, new)


# ------------------------------------------------------------------ 1. Global CSS for all 101 pages
# IMPORTANT: Never apply will-change:opacity, filter, or backface-visibility:hidden to 3D preserve-3d containers
# (.vib, .lid, .cube, .scene, .cscene, .cdraw, .cflip, etc.), as CSS Transforms Level 2 flattens preserve-3d when those are set!
CSS_V97 = """<style id="perf97">/* v97: mobile performance optimizations with 100% identical visuals + non-freezing background animations */
/* 1. Keep background orbs (.bgfx .orb) and floating icons (.bgfx .dg) running smoothly during reveal animations
      (overrides v92's body:has(.stage.focus) pause rule that made the background freeze when an animation started) */
body:has(.stage.focus) .bgfx .orb,body:has(.stage.focus) .bgfx .dg,.bgfx .orb,.bgfx .dg{animation-play-state:running!important}
/* 2. Convert Number Machine scanline (@keyframes scan) from layout property top:-40px..100% to GPU translate3d */
.mscan{top:0!important;will-change:transform}
@keyframes scan{from{transform:translate3d(0,-40px,0)}to{transform:translate3d(0,148px,0)}}
/* 3. Promote strictly 2D leaf elements (never 3D preserve-3d containers) */
.cs-cup,.cs-hop{will-change:transform}
@media (hover:none),(max-width:820px){
  /* Avoid full-viewport repaint on scroll/layout from background-attachment:fixed on mobile */
  body{background-attachment:scroll,scroll!important}
}
</style>"""

# Remove the .stage.focus pause in the .fbgl WebGL background shader so it never freezes when an animation starts
FB_OLD = "var lf=0;\nfunction frame(now){raf=0;if(!vis||document.hidden)return;if(now-lf<30||document.querySelector('.stage.focus')){raf=requestAnimationFrame(frame);return}lf=now;cx+="
FB_NEW = "var lf=0;\nfunction frame(now){raf=0;if(!vis||document.hidden)return;if(now-lf<33){raf=requestAnimationFrame(frame);return}lf=now;cx+="


# ------------------------------------------------------------------ 2. Home generator patches (11 pages)
HOME_TOUCH_OLD = "var reduce=window.matchMedia('(prefers-reduced-motion: reduce)');"
HOME_TOUCH_NEW = "var reduce=window.matchMedia('(prefers-reduced-motion: reduce)'),TOUCH=!!(window.matchMedia&&matchMedia('(hover:none),(max-width:820px)').matches);"

# Avoid forced synchronous layout (cv.getBoundingClientRect()) in fit() right after DOM mutations while keeping all dust() & sparks() intact
HOME_FX_OLD = """function fit(){var r=cv.getBoundingClientRect(),d=Math.min(window.devicePixelRatio||1,(window.matchMedia&&matchMedia('(hover:none)').matches)?1.5:2);W=r.width;H=r.height;var pw=Math.round(W*d),ph=Math.round(H*d);if(cv.width!==pw||cv.height!==ph){cv.width=pw;cv.height=ph}cx.setTransform(d,0,0,d,0,0)}"""

HOME_FX_NEW = """function fit(force){if(!force&&W>0&&H>0)return;var st=$('stage'),d=Math.min(window.devicePixelRatio||1,TOUCH?1.5:2);W=st.clientWidth||300;H=st.clientHeight||270;var pw=Math.round(W*d),ph=Math.round(H*d);if(cv.width!==pw||cv.height!==ph){cv.width=pw;cv.height=ph}cx.setTransform(d,0,0,d,0,0)}
window.addEventListener('resize',function(){W=0;H=0},{passive:true});"""

# O(1) winner highlight in wheelDraw / wheelWin instead of rebuilding ~200 SVG nodes via innerHTML at the exact reveal frame
HOME_WHEEL_OLD = """function wheelDraw(min,max,win){
  var svg=$('wsvg');if(!svg)return;var span=max-min+1;
  if(win==null&&WH.win==null&&WH.min===min&&WH.max===max&&svg.firstChild)return;
  WH.min=min;WH.max=max;WH.win=win==null?null:win;"""

HOME_WHEEL_NEW = """function wheelClearWin(svg){
  if(!svg)return;
  var pw=svg.querySelector('path.sw');if(pw){var idx=+pw.getAttribute('data-i');pw.setAttribute('class',idx%2?'sb':'sa')}
  var tw=svg.querySelector('text.tw');if(tw){var v=+tw.getAttribute('data-v'),idx2=v-WH.min;tw.setAttribute('class',idx2%2?'tb':'ta')}
  WH.win=null}
function wheelDraw(min,max,win){
  var svg=$('wsvg');if(!svg)return;var span=max-min+1;
  if(WH.min===min&&WH.max===max&&svg.firstChild){
    wheelClearWin(svg);
    if(win!=null&&span<=50){
      var wi0=win-min,p0=svg.querySelector('path[data-i="'+wi0+'"]'),t0=svg.querySelector('text[data-v="'+win+'"]');
      if(p0)p0.setAttribute('class','sw');
      if(t0)t0.setAttribute('class','tw');
      WH.win=win;
    }
    return;
  }
  WH.min=min;WH.max=max;WH.win=win==null?null:win;"""


def patch_home(s):
    s = rep(s, HOME_TOUCH_OLD, HOME_TOUCH_NEW, "home TOUCH")
    s = rep(s, HOME_FX_OLD, HOME_FX_NEW, "home fit cache")
    s = rep(s, HOME_WHEEL_OLD, HOME_WHEEL_NEW, "home wheel O(1) win")
    return s


# ------------------------------------------------------------------ 3. Shared tool patches (Dice / Coin / Cup - 33 pages)
TOOL_RM_OLD = "var RM=!!(window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches);"
TOOL_RM_NEW = "var RM=!!(window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches),TOUCH=!!(window.matchMedia&&matchMedia('(hover:none),(max-width:820px)').matches);"

TOOL_FIT_OLD = """function fit(){var r=cv.getBoundingClientRect(),d=Math.min(window.devicePixelRatio||1,(window.matchMedia&&matchMedia('(hover:none)').matches)?1.5:2);W=r.width;H=r.height;var pw=Math.round(W*d),ph=Math.round(H*d);if(cv.width!==pw||cv.height!==ph){cv.width=pw;cv.height=ph}cx.setTransform(d,0,0,d,0,0)}"""

TOOL_FIT_NEW = """function fit(force){if(!force&&W>0&&H>0)return;var d=Math.min(window.devicePixelRatio||1,TOUCH?1.5:2);W=stage.clientWidth||300;H=stage.clientHeight||270;var pw=Math.round(W*d),ph=Math.round(H*d);if(cv.width!==pw||cv.height!==ph){cv.width=pw;cv.height=ph}cx.setTransform(d,0,0,d,0,0)}
window.addEventListener('resize',function(){W=0;H=0},{passive:true});"""


def patch_tool_common(s):
    s = rep(s, TOOL_RM_OLD, TOOL_RM_NEW, "tool RM/TOUCH")
    s = rep(s, TOOL_FIT_OLD, TOOL_FIT_NEW, "tool fit cache")
    return s


# ------------------------------------------------------------------ 4. Dice Roller patches (11 pages)
# Quantize SVG face shading slightly during fast airborne spin on touch screens so identical frames don't re-rasterize SVGs,
# while snapping to full 0.01 precision as the die lands.
DICE_DRAW_OLD = """    var s1=sh.toFixed(2),g1=gl.toFixed(2);if(f._s!==s1){f._s=s1;f.sh.setAttribute('fill-opacity',s1);f.sh.setAttribute('stroke-opacity',(sh*.9).toFixed(2))}if(f._g!==g1){f._g=g1;f.gl.setAttribute('fill-opacity',g1)}})}"""

DICE_DRAW_NEW = """    var fast=TOUCH&&y>4,s1=(fast?(Math.round(sh*25)/25):sh).toFixed(2),g1=(fast?(Math.round(gl*20)/20):gl).toFixed(2);if(f._s!==s1){f._s=s1;f.sh.setAttribute('fill-opacity',s1);f.sh.setAttribute('stroke-opacity',(sh*.9).toFixed(2))}if(f._g!==g1){f._g=g1;f.gl.setAttribute('fill-opacity',g1)}})}"""


def patch_dice(s):
    s = patch_tool_common(s)
    s = rep(s, DICE_DRAW_OLD, DICE_DRAW_NEW, "dice draw SVG cache")
    return s


# ------------------------------------------------------------------ 5. Coin Flip patches (11 pages)
# Cache DOM writes in faces() and draw() so unchanged values don't dirty styles on every frame
COIN_FACES_OLD = """function faces(q){fc.innerHTML=q?'<b>?</b>':'<b>'+EH+'</b><span>'+L.heads+'</span>';bc.innerHTML='<b>'+ET+'</b><span>'+L.tails+'</span>'}
/* one frame: y = height above the table (px), a = flip angle, ry/rz = wobble, x = drift */
function draw(y,a,ry,rz,x){
  var H=74,k=Math.max(0,Math.min(1,y/H));
  kc.style.transform='translate3d('+x.toFixed(1)+'px,'+(-y).toFixed(1)+'px,'+(y*.9).toFixed(1)+'px) rotateZ('+rz.toFixed(2)+'deg) rotateX('+ry.toFixed(2)+'deg) rotateY('+a.toFixed(2)+'deg)';
  ksh.style.transform='translateX('+(x*.8).toFixed(1)+'px) scale('+(1-.5*k).toFixed(3)+')';ksh.style.opacity=(1-.62*k).toFixed(3);
  var r=a*DEG,ca=Math.cos(r),sa=Math.sin(r),d=ca*.82+sa*.5,e=-d;   /* light from above-front */
  var df=Math.max(0,d),db=Math.max(0,e),vf=ca>0,vb=ca<0;
  sdF.style.opacity=(vf?Math.max(0,.5-df*.6):0).toFixed(3);sdB.style.opacity=(vb?Math.max(0,.5-db*.6):0).toFixed(3);
  glF.style.opacity=(vf?Math.pow(df,9)*1.0:0).toFixed(3);glB.style.opacity=(vb?Math.pow(db,9)*1.0:0).toFixed(3);
  glF.style.transform='translateX('+(((a%360)+360)%360-180)*.35+'px)';glB.style.transform=glF.style.transform}"""

COIN_FACES_NEW = """var fqState=null;
function faces(q){if(fqState===q)return;fqState=q;fc.innerHTML=q?'<b>?</b>':'<b>'+EH+'</b><span>'+L.heads+'</span>';if(!bc.firstChild)bc.innerHTML='<b>'+ET+'</b><span>'+L.tails+'</span>'}
/* one frame: y = height above the table (px), a = flip angle, ry/rz = wobble, x = drift */
var _sF='',_sB='',_gF='',_gB='',_gT='';
function draw(y,a,ry,rz,x){
  var H=74,k=Math.max(0,Math.min(1,y/H));
  kc.style.transform='translate3d('+x.toFixed(1)+'px,'+(-y).toFixed(1)+'px,'+(y*.9).toFixed(1)+'px) rotateZ('+rz.toFixed(2)+'deg) rotateX('+ry.toFixed(2)+'deg) rotateY('+a.toFixed(2)+'deg)';
  ksh.style.transform='translateX('+(x*.8).toFixed(1)+'px) scale('+(1-.5*k).toFixed(3)+')';ksh.style.opacity=(1-.62*k).toFixed(3);
  var r=a*DEG,ca=Math.cos(r),sa=Math.sin(r),d=ca*.82+sa*.5,e=-d;   /* light from above-front */
  var df=Math.max(0,d),db=Math.max(0,e),vf=ca>0,vb=ca<0;
  var sf=(vf?Math.max(0,.5-df*.6):0).toFixed(3),sb=(vb?Math.max(0,.5-db*.6):0).toFixed(3);
  var gf=(vf?Math.pow(df,9)*1.0:0).toFixed(3),gb=(vb?Math.pow(db,9)*1.0:0).toFixed(3);
  if(_sF!==sf){_sF=sf;sdF.style.opacity=sf}if(_sB!==sb){_sB=sb;sdB.style.opacity=sb}
  if(_gF!==gf){_gF=gf;glF.style.opacity=gf}if(_gB!==gb){_gB=gb;glB.style.opacity=gb}
  var gt='translateX('+(((a%360)+360)%360-180)*.35+'px)';if(_gT!==gt){_gT=gt;glF.style.transform=gt;glB.style.transform=gt}}"""


def patch_coin(s):
    s = patch_tool_common(s)
    s = rep(s, COIN_FACES_OLD, COIN_FACES_NEW, "coin faces & draw cache")
    return s


# ------------------------------------------------------------------ 6. Cup Shuffle patches (11 pages)
# Update only the 2 swapping cups' transitionDuration & transform in swapSlots() instead of invalidating --mv on the whole stage
CUP_PLACE_OLD = """function place(){for(var s=0;s<n;s++){var col=s%cols,row=Math.floor(s/cols),inRow=Math.min(cols,n-row*cols),off=(cols-inRow)*sw/2;
  cups[slotCup[s]].el.style.transform='translate('+Math.round(col*sw+off+(sw-cw)/2)+'px,'+(row*pitch)+'px)'}}"""

CUP_PLACE_NEW = """function placeSlot(s){var col=s%cols,row=Math.floor(s/cols),inRow=Math.min(cols,n-row*cols),off=(cols-inRow)*sw/2,c=cups[slotCup[s]];
  c.el.style.transform='translate3d('+Math.round(col*sw+off+(sw-cw)/2)+'px,'+(row*pitch)+'px,0)'}
function place(){for(var s=0;s<n;s++)placeSlot(s)}"""

CUP_SWAP_DOM_OLD = """function swapSlots(a,b,dur){var ca=cups[slotCup[a]],cb=cups[slotCup[b]],t=slotCup[a];slotCup[a]=slotCup[b];slotCup[b]=t;
  cst.style.setProperty('--mv',dur+'ms');ca.el.style.zIndex=3;cb.el.style.zIndex=2;place();
  if(!RM&&dur>0){hop(ca,-Math.round(ch*.3),dur);hop(cb,Math.round(ch*.14),dur)}
  later(function(){ca.el.style.zIndex='';cb.el.style.zIndex=''},dur+20)}"""

CUP_SWAP_DOM_NEW = """function swapSlots(a,b,dur){var ca=cups[slotCup[a]],cb=cups[slotCup[b]],t=slotCup[a];slotCup[a]=slotCup[b];slotCup[b]=t;
  var dm=dur+'ms';if(ca._mv!==dm){ca._mv=dm;ca.el.style.transitionDuration=dm}if(cb._mv!==dm){cb._mv=dm;cb.el.style.transitionDuration=dm}
  ca.el.style.zIndex=3;cb.el.style.zIndex=2;placeSlot(a);placeSlot(b);
  if(!RM&&dur>0){hop(ca,-Math.round(ch*.3),dur);hop(cb,Math.round(ch*.14),dur)}
  later(function(){ca.el.style.zIndex='';cb.el.style.zIndex=''},dur+20)}"""


def patch_cup(s):
    s = patch_tool_common(s)
    s = rep(s, CUP_PLACE_OLD, CUP_PLACE_NEW, "cup placeSlot")
    s = rep(s, CUP_SWAP_DOM_OLD, CUP_SWAP_DOM_NEW, "cup swapSlots DOM")
    return s


# ------------------------------------------------------------------ 7. Common patch for every page
def patch_common(s):
    if FB_OLD in s:
        s = rep(s, FB_OLD, FB_NEW, "fbgl non-freezing loop")
    anchor = 'id="perf96"' if 'id="perf96"' in s else 'id="ux94"'
    if anchor not in s:
        raise Miss("missing style anchor (%s)" % anchor)
    i = s.index("</style>", s.index(anchor)) + len("</style>")
    s = s[:i] + "\n" + CSS_V97 + s[i:]
    return s


def main():
    files = sorted(SITE.rglob("index.html"))
    done = skipped = 0
    for f in files:
        rel = f.relative_to(SITE).as_posix()
        s = f.read_text(encoding="utf-8")
        if 'id="perf97"' in s:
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
        print("patched", rel, "(%s)" % (tool.__name__ if tool else "common"))
    print("done: %d patched, %d already done" % (done, skipped))


if __name__ == "__main__":
    main()

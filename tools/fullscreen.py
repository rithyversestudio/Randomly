"""v81 - Full screen mode for the reveal animation (home page + Dice / Coin Flip / Cup Shuffle pages).
Run AFTER build.py and add_articles.py:   python3 tools/add_fullscreen.py
(see add_fullscreen.py - it patches every built page that has the animation card; safe to re-run)."""

LABELS = {
 "en": ("Full screen", "Exit full screen"),
 "fr": ("Plein écran", "Quitter le plein écran"),
 "ru": ("На весь экран", "Выйти из полноэкранного режима"),
 "ja": ("全画面表示", "全画面表示を終了"),
 "fil": ("Full screen", "Lumabas sa full screen"),
 "hi": ("फ़ुल स्क्रीन", "फ़ुल स्क्रीन से बाहर निकलें"),
 "de": ("Vollbild", "Vollbild beenden"),
 "es": ("Pantalla completa", "Salir de pantalla completa"),
 "pt": ("Tela cheia", "Sair da tela cheia"),
 "id": ("Layar penuh", "Keluar dari layar penuh"),
 "ar": ("ملء الشاشة", "الخروج من ملء الشاشة"),
}

CSS = r"""
/* ---- FULL SCREEN v81 ---- */
.fsbtn{position:absolute;top:10px;right:10px;z-index:6;width:42px;height:42px;padding:0;border-radius:12px;border:1px solid var(--line);background:var(--card);color:var(--ink);display:grid;place-items:center;cursor:pointer;opacity:.9;transition:opacity .2s,transform .2s,background .2s,box-shadow .2s;box-shadow:0 4px 14px rgba(0,0,0,.12);-webkit-tap-highlight-color:transparent}
[dir=rtl] .fsbtn{right:auto;left:10px}
.fsbtn:hover{opacity:1;transform:scale(1.06);box-shadow:0 6px 20px var(--glow)}
.fsbtn:focus-visible{outline:3px solid var(--brand);outline-offset:2px}
.fsbtn svg{width:20px;height:20px;display:block}
.fsbtn .i-out{display:none}
.res.is-fs .fsbtn .i-in{display:none}
.res.is-fs .fsbtn .i-out{display:block}
html.fs-on,html.fs-on body{overflow:hidden!important;height:100%}
.res.is-fs{position:fixed!important;inset:0;z-index:2147483000;margin:0!important;max-width:none!important;width:100%;height:100%;border-radius:0!important;border:0!important;display:flex!important;flex-direction:column;align-items:center;justify-content:center;gap:0;overflow:hidden;box-shadow:none!important;transform:none!important;
  padding:max(14px,env(safe-area-inset-top)) max(18px,env(safe-area-inset-right)) max(14px,env(safe-area-inset-bottom)) max(18px,env(safe-area-inset-left));
  background:radial-gradient(ellipse 80% 60% at 50% 36%,color-mix(in srgb,var(--brand) 20%,var(--bg)) 0,var(--bg) 72%)}
.res.is-fs .fsbtn{position:fixed;top:max(14px,env(safe-area-inset-top));right:max(14px,env(safe-area-inset-right));width:48px;height:48px;z-index:20}
[dir=rtl] .res.is-fs .fsbtn{right:auto;left:max(14px,env(safe-area-inset-left))}
.res.is-fs .method{flex:0 0 auto;font-size:clamp(.8rem,1.8vh,1rem);margin-top:2px}
.res.is-fs .sw{flex:1 1 auto;min-height:0;width:100%;max-width:1400px;display:flex}
.res.is-fs .stage{flex:1 1 auto;height:auto!important;min-height:0;width:100%;max-width:none;margin:8px 0;border-radius:24px}
.res.is-fs .stage>.s-wheel,.res.is-fs .stage>.s-crate,.res.is-fs .stage>.s-machine,.res.is-fs .stage>.s-card,.res.is-fs .stage>.s-dice,.res.is-fs .stage>.s-coin{zoom:var(--fsk,1)}
.res.is-fs .stage>.s-machine{max-width:none;width:100%}
.res.is-fs .cs-stage{max-width:min(100%,1600px)}
.res.is-fs .big{flex:0 0 auto;font-size:clamp(3.4rem,13vh,9.5rem)}
.res.is-fs .big.idle{height:auto!important;min-height:1.05em!important;overflow:visible!important;visibility:hidden;margin:0}
.res.is-fs .hint{flex:0 0 auto;font-size:clamp(.9rem,2vh,1.1rem);min-height:1.2em}
.res.is-fs #go{flex:0 0 auto;width:min(100%,460px);margin-top:12px}
.res.is-fs .s-rain .rcloud{width:min(420px,62%);top:4%}
.res.is-fs .msg{flex:0 0 auto;margin:6px 0 0}
.res.is-fs .hist{display:none!important}
.res.is-fs .rskip{bottom:14px}
@media(max-height:520px){.res.is-fs #go{min-height:46px;margin-top:6px}.res.is-fs .hint{display:none}.res.is-fs .big{font-size:clamp(2.2rem,15vh,5rem)}.res.is-fs .stage{margin:4px 0}.res.is-fs .method{display:none}}
@media(prefers-reduced-motion:reduce){.fsbtn{transition:none}}
"""

JS = r"""
(function(){
var L=%LABELS%;
var card=document.querySelector('.card.res'),stage=document.getElementById('stage'),sw=card&&card.querySelector('.sw');
if(!card||!stage||!sw)return;
var lang=(document.documentElement.lang||'en').toLowerCase().split('-')[0];
var t=L[lang]||L.en,html=document.documentElement,on=false,native=false;
var btn=document.createElement('button');btn.type='button';btn.className='fsbtn';
btn.innerHTML='<svg class="i-in" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 9V4h5M20 9V4h-5M4 15v5h5M20 15v5h-5"/></svg><svg class="i-out" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M9 4v5H4M15 4v5h5M9 20v-5H4M15 20v-5h5"/></svg>';
sw.appendChild(btn);
function label(){var l=on?t[1]:t[0];btn.setAttribute('aria-label',l);btn.title=l+' (F)';btn.setAttribute('aria-pressed',on?'true':'false')}
function fit(){
  if(!on){stage.style.removeProperty('--fsk');return}
  var w=stage.clientWidth,h=stage.clientHeight,m=stage.getAttribute('data-m')||'wheel';
  var D={wheel:[230,285],crate:[340,400],machine:[w<600?400:520,190],card:[220,275],dice:[190,210],coin:[190,210]},d=D[m];
  var k=d?Math.max(.45,Math.min(6,Math.min(w/d[0],h/d[1]))):1;
  stage.style.setProperty('--fsk',k.toFixed(3));
  if(m==='cups'){var kc=Math.max(.5,Math.min(4.5,(h-70)/1.892/104));if(Math.abs((window.FSK||1)-kc)>.02){window.FSK=kc;try{window.dispatchEvent(new Event('resize'))}catch(e){}}}
}
function kick(){fit();try{window.dispatchEvent(new Event('resize'))}catch(e){}}
function after(){requestAnimationFrame(function(){kick();setTimeout(kick,250)})}
function enter(){
  if(on)return;on=true;card.classList.add('is-fs');html.classList.add('fs-on');label();
  var f=card.requestFullscreen||card.webkitRequestFullscreen;
  if(f){try{var p=f.call(card,{navigationUI:'hide'});native=true;if(p&&p.catch)p.catch(function(){native=false})}catch(e){native=false}}
  after();
}
function leave(){
  if(!on)return;on=false;
  var fe=document.fullscreenElement||document.webkitFullscreenElement;
  if(fe){try{(document.exitFullscreen||document.webkitExitFullscreen).call(document)}catch(e){}}
  native=false;card.classList.remove('is-fs');html.classList.remove('fs-on');stage.style.removeProperty('--fsk');window.FSK=1;label();after();
}
function toggle(){on?leave():enter()}
btn.addEventListener('click',toggle);
function fsChange(){var fe=document.fullscreenElement||document.webkitFullscreenElement;if(on&&native&&!fe)leave();else if(on)after()}
document.addEventListener('fullscreenchange',fsChange);document.addEventListener('webkitfullscreenchange',fsChange);
document.addEventListener('keydown',function(e){
  if(e.key==='Escape'&&on){leave();return}
  if((e.key==='f'||e.key==='F')&&!e.ctrlKey&&!e.metaKey&&!e.altKey){
    var a=document.activeElement,tg=a&&a.tagName;
    if(tg==='INPUT'||tg==='TEXTAREA'||tg==='SELECT'||(a&&a.isContentEditable))return;
    if(document.querySelector('.modal-overlay:not([hidden])'))return;
    e.preventDefault();toggle();
  }
});
window.addEventListener('resize',function(){if(on)fit()});
window.addEventListener('orientationchange',function(){if(on)after()});
if(window.MutationObserver){try{new MutationObserver(function(){if(on)fit()}).observe(stage,{attributes:true,attributeFilter:['data-m']})}catch(e){}}
if(window.ResizeObserver){try{new ResizeObserver(function(){if(on)fit()}).observe(stage)}catch(e){}}
label();
})();
"""

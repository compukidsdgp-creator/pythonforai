// The rotating drum: side cards sit behind the front one on a cylinder. The list beside it follows. It turns by itself until the visitor touches it.
function drum(root,rail,start,open){
 const S=root.querySelector('.drs'),C=[...S.children],N=C.length,B=[...rail.querySelectorAll('button')],still=matchMedia('(prefers-reduced-motion:reduce)'),I=d=>`<svg viewBox="0 0 24 24" aria-hidden="true"><path d="${d}"/></svg>`,bar=document.createElement('div');
 bar.className='drc';bar.innerHTML=`<button aria-label="Previous">${I('m15 5-7 7 7 7')}</button><span></span><button aria-label="Next">${I('m9 5 7 7-7 7')}</button><button aria-label="Pause">${I('M9 6v12M15 6v12')}</button>`;root.append(bar);
 const [prev,next,pause]=bar.querySelectorAll('button'),num=bar.querySelector('span'),mod=x=>((x%N)+N)%N,near=x=>{const d=mod(x);return d>N/2?d-N:d};
 let cur=start,to=start,raf=0,last=-1,timer=0,hover=false,x0=null,moved=false;
 function lay(){const R=(C[last]||C[start]).offsetWidth*.88,f=mod(Math.round(cur));
  C.forEach((c,i)=>{const d=near(i-cur),a=Math.abs(d);c.style.visibility=a>1.9?'hidden':'';if(a>1.9)return;
   c.style.transform=`translate(-50%,-50%) translateZ(${-R}px) rotateY(${d*40}deg) translateZ(${R}px) scale(${1+.05*Math.max(0,1-a)})`;c.style.opacity=a<=1?1-.15*a:Math.max(0,(1.9-a)/.9*.85);c.style.setProperty('--sh',Math.min(.6,a*.42));c.style.zIndex=100-Math.round(a*10)});
  if(f===last)return;last=f;num.textContent=`${f+1} of ${N}`;C.forEach((c,i)=>{c.classList.toggle('front',i===f);c.inert=i!==f});
  B.forEach((b,i)=>{b.classList.toggle('on',i===f);b.setAttribute('aria-current',i===f)});const b=B[f],r=b.parentNode;
  if(!rail.matches(':hover')){if(r.scrollHeight>r.clientHeight+4)r.scrollTo({top:b.offsetTop-r.offsetTop-r.clientHeight/3,behavior:still.matches?'auto':'smooth'});else r.scrollTo({left:b.offsetLeft-r.offsetLeft-20,behavior:still.matches?'auto':'smooth'})}}
 function tick(){const d=to-cur;if(Math.abs(d)<.002||still.matches){cur=to;raf=0;return lay()}cur+=d*.11;lay();raf=requestAnimationFrame(tick)}
 const go=t=>{to=t;raf=raf||requestAnimationFrame(tick)},stop=()=>{clearInterval(timer);timer=0;pause.hidden=true},hand=t=>{stop();go(t)};
 function size(){let h=0;for(const c of C)h=Math.max(h,c.offsetHeight);S.style.height=Math.ceil(h*1.05+100)+'px';lay()}
 prev.onclick=()=>hand(Math.round(to)-1);next.onclick=()=>hand(Math.round(to)+1);pause.onclick=stop;B.forEach((b,i)=>b.onclick=()=>hand(Math.round(to)+near(i-Math.round(to))));
 root.onpointerenter=()=>hover=true;root.onpointerleave=()=>hover=false;root.addEventListener('focusin',()=>hover=true);root.addEventListener('focusout',()=>hover=false);
 S.onpointerdown=e=>{x0=e.clientX;moved=false};addEventListener('pointerup',e=>{if(x0===null)return;const d=e.clientX-x0;x0=null;if(Math.abs(d)>40){moved=true;hand(Math.round(to)+(d<0?1:-1))}});
 S.onclick=e=>{const c=e.target.closest('.dc');if(moved){e.preventDefault();return}if(!c||e.target.closest('a'))return;const d=near(C.indexOf(c)-Math.round(cur));d?hand(Math.round(to)+d):open(c)};
 // side cards are inert, so a click beside the front card turns the drum that way
 S.addEventListener('click',e=>{if(moved||e.target!==S)return;const r=S.getBoundingClientRect();hand(Math.round(to)+(e.clientX<r.left+r.width/2?-1:1))});
 addEventListener('keydown',e=>{if(/INPUT|TEXTAREA/.test(e.target.tagName))return;if(e.key==='ArrowRight')hand(Math.round(to)+1);if(e.key==='ArrowLeft')hand(Math.round(to)-1)});
 new ResizeObserver(size).observe(root);document.fonts?.ready?.then(size);size();if(still.matches||N<2)pause.hidden=true;else timer=setInterval(()=>{if(!hover&&!document.hidden)go(Math.round(to)+1)},4200);
 return size}

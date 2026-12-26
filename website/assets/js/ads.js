/* Google AdSense places. Nothing loads until the Ads tab in the admin saves a publisher ID and switches ads on.
   The settings line is written by tools/site/ads.py. To see the places, open any page with ?ads-preview=1 */
(function(){
var C=/*ADS*/{"on":false,"client":"","unit":""}/*/ADS*/;
var show=/[?&]ads-preview=1/.test(location.search);
if(window.PFA_ADS||(!show&&!(C.on&&C.client)))return;window.PFA_ADS=1;
var path=location.pathname.replace(/\/$/,'/index.html'),page=path.split('/').pop();
if(/^(privacy|terms|demo|admin)\.html$/.test(page))return;                 // no ads on legal pages or the booking form
// [selector, where]. Guides get the most places; every place sits between sections, away from buttons.
var P=/\/blog\//.test(path)?[['#video','afterend'],['#run','beforebegin'],['#setup','afterend'],['main','afterend']]
 :page==='post.html'?[['.post-tags','afterend'],['.share-bar','beforebegin'],['.post-wrap','afterend']]
 :page==='blog.html'?[['.blog-hero','afterend'],['body','beforeend']]
 :page==='index.html'?[['#footer','beforebegin']]
 :[['footer.site-footer','beforebegin']];
var css=document.createElement('style');
css.textContent='.pfa-ad{max-width:970px;width:calc(100% - 40px);margin:0 auto;text-align:center}.pfa-ad.live,.pfa-ad.demo{margin:36px auto}.pfa-ad small{display:block;font:500 12px/1.6 Inter,system-ui,sans-serif;color:#7f8ea8}.pfa-ad .box{border:2px dashed #7f8ea8;border-radius:10px;padding:44px 12px;font:600 15px Inter,system-ui,sans-serif;color:#7f8ea8}ins.adsbygoogle[data-ad-status="unfilled"]{display:none!important}';
document.head.appendChild(css);
if(!show){var s=document.createElement('script');s.async=true;s.crossOrigin='anonymous';s.src='https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=ca-'+C.client;document.head.appendChild(s)}
if(!show&&!C.unit)return;                                                   // without a unit ID, Google's Auto ads choose the places
function put(q,where){var t=document.querySelector(q);if(!t)return;var d=document.createElement('div');d.className='pfa-ad';
 if(show){d.className+=' demo';d.innerHTML='<div class="box">Ad place</div>';t.insertAdjacentElement(where,d);return}
 var i=document.createElement('ins');i.className='adsbygoogle';i.style.display='block';i.dataset.adClient='ca-'+C.client;i.dataset.adSlot=C.unit;i.dataset.adFormat='auto';i.dataset.fullWidthResponsive='true';d.appendChild(i);t.insertAdjacentElement(where,d);
 new MutationObserver(function(){var a=i.dataset.adStatus;if(a==='filled'&&!d.classList.contains('live')){d.classList.add('live');var l=document.createElement('small');l.textContent='Advertisement';d.insertBefore(l,i)}else if(a==='unfilled')d.remove()}).observe(i,{attributes:true,attributeFilter:['data-ad-status']});
 (window.adsbygoogle=window.adsbygoogle||[]).push({})}
function run(){P.forEach(function(p){put(p[0],p[1])})}
document.readyState==='loading'?document.addEventListener('DOMContentLoaded',run):run();
})();

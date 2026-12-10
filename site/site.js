{
const root=document.body.dataset.root||'/';
// old one-page links (/#services, /#contact) -> real pages
if(document.body.dataset.page==='home'){const h=location.hash.slice(1);if(h==='services'||h==='contact')location.replace(root+(document.body.dataset.preview?h+'/index.html':h+'/'))}

// mobile menu
const links=document.getElementById('links'),burger=document.getElementById('burger');
burger.addEventListener('click',()=>{const o=links.classList.toggle('open');burger.setAttribute('aria-expanded',o)});

// review carousels: native scroll-snap + prev/next + arrow keys
document.querySelectorAll('[data-carousel]').forEach(c=>{
  const track=c.querySelector('.track'),prev=c.querySelector('.prev'),next=c.querySelector('.next'),dots=c.querySelector('.dots');
  const items=[...track.children];
  const step=()=>items.length>1?items[1].offsetLeft-items[0].offsetLeft:track.clientWidth;
  const update=()=>{
    const max=track.scrollWidth-track.clientWidth;
    c.classList.toggle('static',max<4);
    prev.disabled=track.scrollLeft<4;next.disabled=track.scrollLeft>max-4;
    const per=Math.max(1,Math.round(track.clientWidth/step())),pages=Math.max(1,items.length-per+1),cur=Math.min(pages-1,Math.round(track.scrollLeft/step()));
    if(dots.childElementCount!==pages)dots.innerHTML='<span></span>'.repeat(pages);
    [...dots.children].forEach((d,i)=>d.classList.toggle('on',i===cur));
  };
  prev.addEventListener('click',()=>track.scrollBy({left:-step()}));
  next.addEventListener('click',()=>track.scrollBy({left:step()}));
  track.addEventListener('keydown',e=>{if(e.key==='ArrowRight'){e.preventDefault();track.scrollBy({left:step()})}if(e.key==='ArrowLeft'){e.preventDefault();track.scrollBy({left:-step()})}});
  track.addEventListener('scroll',()=>requestAnimationFrame(update),{passive:true});
  const ro=new ResizeObserver(update);ro.observe(track);update();
});

// quote form — validation, input filtering and sanitising
const form=document.getElementById('quote');
if(form){
const $=id=>document.getElementById(id);
const loadedAt=Date.now();
const TOWNS=[...$('q-town').options].map(o=>o.value).filter(Boolean);
const SERVICES=[...form.querySelectorAll('input[name=services]')].map(c=>c.value);
const IMG_TYPES=['image/jpeg','image/png','image/webp','image/heic','image/heif'];
const IMG_EXT=/\.(jpe?g|png|webp|heic|heif)$/i;
// strip anything that could become markup or script: angle brackets, backticks, control chars
const clean=(v,max)=>String(v).normalize('NFKC').replace(/[<>`\\{}]/g,'').replace(/[\u0000-\u0008\u000B\u000C\u000E-\u001F\u007F\u200B-\u200F\u2028\u2029]/g,'').replace(/(javascript|vbscript|data)\s*:/gi,'').trim().slice(0,max);
const digits=v=>{let d=String(v).replace(/\D/g,'');if(d.length>10&&d[0]==='1')d=d.slice(1);return d.slice(0,10)};
const fmtPhone=d=>d.length<4?d:d.length<7?`(${d.slice(0,3)}) ${d.slice(3)}`:`(${d.slice(0,3)}) ${d.slice(3,6)}-${d.slice(6)}`;

// live filters: each field only accepts its kind of characters
const filters={
  'q-name':v=>v.replace(/[^\p{L}\p{M}\s'.\-]/gu,'').replace(/\s{2,}/g,' ').replace(/^\s+/,'').slice(0,60),
  'q-phone':v=>fmtPhone(digits(v)),
  'q-email':v=>v.replace(/[\s<>"'`(),;:\\\[\]]/g,'').slice(0,100),
  'q-msg':v=>v.replace(/[<>`\\{}]/g,'').replace(/[\u0000-\u0008\u000B\u000C\u000E-\u001F\u007F]/g,'').slice(0,1500)
};
Object.entries(filters).forEach(([id,f])=>$(id).addEventListener('input',e=>{const el=e.target,v=f(el.value);if(v!==el.value)el.value=v;if(id==='q-msg')$('q-count').textContent=`${v.length} / 1500`}));

const rules={
  'q-name':v=>{v=v.trim();return v.length<2?'Please enter your name.':!/^[\p{L}\p{M}][\p{L}\p{M}\s'.\-]{1,59}$/u.test(v)?'Use letters only.':''},
  'q-phone':v=>digits(v).length===10?'':'Enter a 10-digit phone number.',
  'q-email':v=>!v?'':v.length>100||!/^[A-Za-z0-9._%+\-]+@[A-Za-z0-9.\-]+\.[A-Za-z]{2,24}$/.test(v)?'That email doesn’t look right.':'',
  'q-town':v=>TOWNS.includes(v)?'':'Pick your town.',
  'q-msg':v=>{v=v.trim();return v.length<10?'Tell us a little more about the job (10+ characters).':v.length>1500?'Please keep it under 1500 characters.':''}
};
function check(id){const el=$(id),m=rules[id](el.value);el.classList.toggle('bad',!!m);el.setAttribute('aria-invalid',!!m);el.parentElement.querySelector('.err').textContent=m;return !m}
Object.keys(rules).forEach(id=>$(id).addEventListener('blur',()=>check(id)));
function checkPhoto(){
  const ph=$('q-photo'),f=ph.files[0],pe=ph.parentElement.querySelector('.err');
  const m=!f?'':f.size>8e6?'That photo is over 8 MB — try a smaller one or text it to us.':!(IMG_TYPES.includes(f.type)||(!f.type&&IMG_EXT.test(f.name)))||!IMG_EXT.test(f.name)?'Photos only: JPG, PNG, WebP or HEIC.':'';
  pe.textContent=m;if(m)ph.value='';return !m;
}
$('q-photo').addEventListener('change',checkPhoto);

let sending=false;
function thanks(name){
  const w=$('formWrap');
  w.innerHTML='<form><div class="done"><div class="big">✓</div><h2>Thanks, <span id="nm"></span></h2><p class="sub" style="margin:12px auto 0;max-width:420px">Your request is in. We’ll call you back soon — usually the same day. Need us sooner? Call (541) 399-4222.</p></div></form>';
  $('nm').textContent=name; // textContent: never rendered as HTML
  w.scrollIntoView({block:'start'});
}
form.addEventListener('submit',async e=>{
  e.preventDefault();
  if(sending)return;
  const ok=[...Object.keys(rules).map(check),checkPhoto()].every(Boolean);
  if(!ok){(form.querySelector('.bad')||$('q-photo')).focus();return}
  const name=clean($('q-name').value,60);
  // bots: honeypot filled, or submitted faster than a person could type
  if(form.elements.company.value||Date.now()-loadedAt<4000){thanks(name.split(' ')[0]);return}
  const svc=[...form.querySelectorAll('input[name=services]:checked')].map(c=>c.value).filter(v=>SERVICES.includes(v));
  const fd=new FormData();
  fd.append('form-name','quote');
  fd.append('company','');
  fd.append('name',name);
  fd.append('phone',fmtPhone(digits($('q-phone').value)));
  fd.append('email',clean($('q-email').value,100));
  fd.append('town',$('q-town').value);
  fd.append('services',svc.join(', '));
  fd.append('message',clean($('q-msg').value,1500));
  const f=$('q-photo').files[0];if(f)fd.append('photo',f,clean(f.name,80).replace(/[^\w.\-]/g,'_'));
  sending=true;
  const btn=$('q-send');btn.disabled=true;btn.textContent='Sending…';
  try{
    const r=await fetch('/',{method:'POST',body:fd,credentials:'same-origin'});
    if(!r.ok)throw new Error(r.status);
  }catch(err){
    sending=false;btn.disabled=false;btn.textContent='Send Quote Request';
    form.querySelector('.formnote').innerHTML='<b style="color:#b3412b">Something went wrong sending that.</b> Please call or text (541) 399-4222.';
    return;
  }
  thanks(name.split(' ')[0]);
});
// preselect a service from ?service=slug (links from service pages)
try{const sv=new URLSearchParams(location.search).get('service');if(sv){const cb=form.querySelector(`input[name=services][data-slug="${CSS.escape(sv)}"]`);if(cb)cb.checked=true}}catch(e){}
}

}

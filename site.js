{
const IC={
 removal:'<path d="M16 3 6 17h5l-3 6h16l-3-6h5Z" fill="none" stroke="#d69a63" stroke-width="2" stroke-linejoin="round"/><path d="M16 23v6M4 29h24" stroke="#d69a63" stroke-width="2" stroke-linecap="round"/>',
 trim:'<circle cx="9" cy="23" r="4" fill="none" stroke="#d69a63" stroke-width="2"/><circle cx="23" cy="23" r="4" fill="none" stroke="#d69a63" stroke-width="2"/><path d="M11.5 20 24 4M20.5 20 8 4" stroke="#d69a63" stroke-width="2" stroke-linecap="round"/>',
 stump:'<ellipse cx="16" cy="12" rx="11" ry="5" fill="none" stroke="#d69a63" stroke-width="2"/><ellipse cx="16" cy="12" rx="5" ry="2" fill="none" stroke="#d69a63" stroke-width="1.5"/><path d="M5 12v10c0 3 5 5 11 5s11-2 11-5V12" fill="none" stroke="#d69a63" stroke-width="2"/>',
 lot:'<path d="M3 27h26" stroke="#d69a63" stroke-width="2" stroke-linecap="round"/><path d="M8 5 3 15h10Z M8 15v6" fill="none" stroke="#d69a63" stroke-width="2" stroke-linejoin="round"/><path d="M16 21h12v6H16z M19 21l2-6h5l2 6" fill="none" stroke="#d69a63" stroke-width="2" stroke-linejoin="round"/>',
 storm:'<path d="M8 14a6 6 0 0 1 11-5 5 5 0 1 1 3 9H9a4 4 0 0 1-1-4Z" fill="none" stroke="#d69a63" stroke-width="2" stroke-linejoin="round"/><path d="m16 19-3 6h5l-3 5" fill="none" stroke="#d69a63" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>'
};
const svg=k=>`<svg viewBox="0 0 32 32" aria-hidden="true">${IC[k]}</svg>`;
const SVC=[
 {k:'removal',n:'Tree Removal',s:'Safe takedown of hazardous, dead, or crowding trees — big or small.',l:'Leaning firs over the roof, dead pines, trees crowding a foundation. We take them down in controlled sections so nothing lands where it shouldn’t.',b:['Sectional removal for tight spots near homes and outbuildings','Dead, diseased, and beetle-killed trees','Brush hauled off or chipped on site','Firewood rounds left on request']},
 {k:'trim',n:'Tree Trimming',s:'Shaping, thinning, and clearance to keep your trees healthy and safe.',l:'Good pruning keeps a tree healthy and keeps limbs off your roof, driveway, and view of the river.',b:['Crown thinning and deadwood removal','Roof, driveway, and structure clearance','Limbing up for defensible space','View pruning']},
 {k:'stump',n:'Stump Grinding',s:'Grind stumps below grade so you can reclaim your yard.',l:'We grind stumps below grade so you can replant, lay sod, or build right over the spot.',b:['Grinding below ground level','Surface roots ground out','Chips left as mulch or hauled away','Single stumps or whole yards']},
 {k:'lot',n:'Lot Clearing',s:'Clear brush and trees to prep building sites, pastures, and firebreaks.',l:'Prepping a building site, opening up a pasture, or cutting a firebreak before fire season.',b:['Selective clearing or full clear','Brush and understory removal','Fire-season fuel reduction','Pairs with stump grinding for a clean site']},
 {k:'storm',n:'Storm & Emergency',s:'Downed and hazard trees handled fast. No power-line work.',l:'When wind or ice drops a tree on your house, fence, or driveway, we get out fast to make it safe and clean it up.',b:['Fast response to downed and hanging trees','Trees on roofs, fences, and vehicles','Hazard assessment after storms','Photos for your insurance claim'],f:'We do not work on or near energized power lines. If a tree is touching a line, call your utility first.'}
];
document.getElementById('homeSvc').innerHTML=SVC.map(s=>`<a class="card" href="#services"><div class="ic">${svg(s.k)}</div><h3>${s.n}</h3><p>${s.s}</p></a>`).join('')+
 `<div class="card dark"><h3>Not sure what you need?</h3><p>Send a photo and we'll tell you straight.</p><a class="btn" href="#contact" style="align-self:flex-start;min-height:44px;padding:10px 18px;font-size:14px">Get a Quote</a></div>`;
document.getElementById('svcList').innerHTML=SVC.map(s=>`<div class="svc" id="svc-${s.k}"><div><div class="ic">${svg(s.k)}</div><h2>${s.n}</h2><p class="lead">${s.l}</p></div><div><ul>${s.b.map(x=>`<li>${x}</li>`).join('')}</ul>${s.f?`<p class="fine">${s.f}</p>`:''}</div></div>`).join('');
const REV=[
 ['Took down two huge firs leaning over our house. Careful, fast, and cleaned up every branch. Fair price too.','Dana M., Hood River'],
 ['Ground out a monster stump the previous guys wouldn’t touch. Showed up when he said he would.','Rob T., White Salmon'],
 ['Free estimate was honest and detailed. Local guy who clearly knows what he’s doing. Highly recommend.','Kelly S., The Dalles']];
document.getElementById('reviews').innerHTML=REV.map(r=>`<div class="quote"><div class="stars">★★★★★</div><p>"${r[0]}"</p><cite>— ${r[1]}</cite></div>`).join('');

// routing
const pages=['home','services','contact'];
const links=document.getElementById('links'),burger=document.getElementById('burger');
function route(){
  const h=location.hash.slice(1);
  const p=pages.includes(h)?h:'home';
  pages.forEach(x=>document.getElementById('p-'+x).classList.toggle('on',x===p));
  document.querySelectorAll('.links a[data-p]').forEach(a=>a.classList.toggle('on',a.dataset.p===p));
  document.getElementById('cta').style.display=p==='contact'?'none':'';
  document.title=(p==='home'?'':p[0].toUpperCase()+p.slice(1)+' · ')+'Stretch Tree Service';
  links.classList.remove('open');burger.setAttribute('aria-expanded','false');
  window.scrollTo(0,0);
}
addEventListener('hashchange',route);route();
burger.addEventListener('click',()=>{const o=links.classList.toggle('open');burger.setAttribute('aria-expanded',o)});

// quote form — validation, input filtering and sanitising
const form=document.getElementById('quote');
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
}

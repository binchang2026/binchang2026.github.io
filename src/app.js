(()=>{const D=document,$=(s,r=D)=>r.querySelector(s),$$=(s,r=D)=>[...r.querySelectorAll(s)],X=window.TX,B=window.BASE||'';
const E=(t,p={},...k)=>{const n=Object.assign(D.createElement(t),p);n.append(...k);return n};
/* 留話：和四站同一張表單、同一套檢查（正本是四站的 src/static/talk.js，改要一起改），只用來回覆 */
const e=X.l==='en',T=e?{t:'Tell Bin what you need',n:'What should I look at?',c:'How do I reply?',cp:'Email, or WhatsApp with country code',b:'Send',bz:'Sending…',k:'Free to ask. Only used to reply to you.',ok:'Sent. Bin reads every message himself.',to:'He will reply to',fx:'Wrong? Fix it',er:'It didn’t send. Your text is still here. Try again, or copy it.',cy:'Copy my text',cd:'Copied',x:'Close',f:'Rather order now? Bin on Fiverr',w:'Bin Chang, industrial engineer in Kaohsiung. 10+ years inside factories.',
h:{fix:'Did you mean',use:'Yes, send it',mail:'This email looks incomplete. If it is right, press Send again.',cc:'Which country code? For example +49. If it is right, press Send again.',id:'How can Bin reach you? Add an email, or the app and number. Or press Send again.'}}
:{t:'留話給 Bin',n:'想找什麼、卡在哪？',c:'怎麼回你？',cp:'信箱、LINE 或電話',b:'送出',bz:'送出中…',k:'留話免費。只用來回覆你，不寄廣告。',ok:'收到了，Bin 會自己看。',to:'會回到這裡',fx:'打錯了？改一下',er:'沒送出去，你寫的字還在。再按一次，或先複製起來。',cy:'複製我寫的',cd:'複製好了',x:'關閉',f:'',w:'Bin Chang，在台灣、中國、東南亞的工廠約十年。',
h:{fix:'是不是',use:'對，送出',mail:'信箱好像少打了。沒錯的話，再按一次送出。',cc:'號碼好像少了區碼或開頭的 0。沒錯的話，再按一次送出。',id:'這樣找不到你。留信箱、電話或 LINE ID；沒錯的話，再按一次送出。'}};
/* 聯絡方式看起來找不到人就先問一次；只問不擋，再按一次照樣送 */
const MD=['gmail.com','hotmail.com','outlook.com','yahoo.com','yahoo.com.tw','icloud.com'],MO=/^(ymail|mail|email|rocketmail|hotmail\.co\.[a-z]+)\.?(com)?$/,
AP=/line|whats?\s?app|we\s?chat|weixin|微信|telegram|skype|viber|signal|kakao|zalo|linkedin|facebook|messenger|instagram|賴|臉書|\b(?:fb|ig|wa|tg)\b/i,
d1=(a,b)=>{if(a===b||Math.abs(a.length-b.length)>1)return false;let i=0;while(i<a.length&&a[i]===b[i])i++;const x=a.slice(i),y=b.slice(i);return x.slice(1)===y||x===y.slice(1)||x.slice(1)===y.slice(1)||(x[0]===y[1]&&x[1]===y[0]&&x.slice(2)===y.slice(2))},
how=(s,e)=>{const t=s.normalize('NFKC').trim(),m=t.match(/([^\s@<>(),;:"']+)\s?@\s?([^\s@<>();:"']+)/);
if(m&&!/^(line|id|ig|fb|wechat|微信|賴)$/i.test(m[1])){let q=m[2].replace(/,(?=(com|net|org|co|tw|cn|de|uk)\b)/gi,'.').split(',')[0].replace(/[.。]+$/,'').toLowerCase();
const k=MD.find(x=>x===q)?0:/^(gmail|hotmail|outlook|yahoo|icloud)$/.test(q)?q+'.com':!MO.test(q)&&MD.find(x=>d1(q,x))||(/\.(con|cmo|ocm|comm|vom|xom)$/.test(q)?q.replace(/\.[a-z]+$/,'.com'):0);
if(k)q=k;if(!/^[^.\s]+(\.[^.\s]+)*\.[a-z\u00a1-\uffff]{2,}$/.test(q))return{k:'mail'};
const v=m[1]+'@'+q,was=m[0].split(',')[0].replace(/[.。]+$/,'');return v.toLowerCase()===was.toLowerCase()&&t===s.trim()?0:{k:'fix',v:t.replace(m[0],v+(m[2].match(/,(?!(com|net|org|co|tw|cn|de|uk)\b).*$/i)||[''])[0])}}
if(/https?:|www\.|[a-z0-9-]\.(com|net|org|me|tw)\b/i.test(t))return 0;
const n=t.replace(/\D/g,''),L=(t.match(/[a-z\u4e00-\u9fff]/gi)||[]).length,a=AP.test(t),r=t.replace(new RegExp(AP.source,'gi'),'').replace(/\b(id|my|is|on|at|or)\b|[^a-z0-9]/gi,'');
if(n.length>=7&&(a||L<=12)){if(/\+|(^|\D)00\d/.test(t)||(a&&!e))return 0;if(e)return/line/i.test(t)&&!/whats/i.test(t)?0:{k:'cc'};return/(^|\D)0\d/.test(t)||n.startsWith('886')?0:{k:'cc'}}
if(a)return r.length>=3?0:{k:'id'};
if(/^@[\w.-]{3,}$/.test(t)||(!e&&/^(?=.*[a-z])[\w.-]{4,}$/i.test(t)))return 0;return{k:'id'}};
const ss=v=>{try{return v===undefined?sessionStorage.getItem('tk-c')||'':sessionStorage.setItem('tk-c',v)}catch{return''}};let d,back;
const talk=(pre='')=>{if(!d){let asked='',sent='';const B=(t,f,p={})=>E('button',{type:'button',textContent:t,onclick:f,...p}),shut=()=>d.close(),
need=E('textarea',{id:'tk-n',required:true,maxLength:1500,placeholder:X.tp}),con=E('input',{id:'tk-c',required:true,maxLength:200,placeholder:T.cp,autocomplete:'email',value:ss()}),hp=E('input',{className:'hp',tabIndex:-1,autocomplete:'off',ariaHidden:'true'}),
msg=E('p',{className:'m',hidden:true}),k=E('p',{textContent:T.k}),h=E('p',{className:'h',hidden:true}),go=E('button',{type:'submit',textContent:T.b}),cp=B(T.cy,async()=>{const s=need.value+'\n'+con.value;try{await navigator.clipboard.writeText(s)}catch{need.select();D.execCommand('copy')}cp.textContent=T.cd},{className:'q',hidden:true}),
f=E('form',{},E('label',{htmlFor:'tk-n',textContent:X.n}),need,E('label',{htmlFor:'tk-c',textContent:T.c}),con,hp,h,k,E('div',{className:'r'},go,cp,B(T.x,shut,{className:'q'}))),
w=E('p',{className:'w'},T.w),done=E('div',{className:'r',hidden:true},B(T.x,shut),B(T.fx,()=>{need.value=sent;view(0);con.focus();con.select()},{className:'q'})),
hint=r=>{h.hidden=!r;k.hidden=!!r;d.classList.toggle('z',!!r);if(!r)return;h.replaceChildren(r.k==='fix'?`${T.h.fix} ${r.v}${e?'?':'？'}`:T.h[r.k]);if(r.k==='fix')h.append(' ',B(T.h.use,()=>{con.value=r.v;asked=r.v;go.click()}))},
view=s=>{f.hidden=!!s;done.hidden=!s;msg.hidden=!s;if(!s){hint(0);asked='';cp.hidden=true}};
back=()=>{if(f.hidden)view(0)};
msg.setAttribute('role','status');h.setAttribute('role','alert');d=E('dialog',{id:'talk'},E('h2',{textContent:X.t}),msg,f,done,w);D.body.append(d);d.addEventListener('click',v=>{if(v.target===d)shut()});con.addEventListener('input',()=>hint(0));
f.addEventListener('submit',async v=>{v.preventDefault();if(hp.value)return shut();if(go.disabled)return;const N=need.value.trim(),C=con.value.trim();if(!N)return need.focus();const r=how(C,e);if(r&&asked!==C){asked=C;hint(r);return con.focus()}
hint(0);msg.hidden=true;go.disabled=true;go.textContent=T.bz;const b=new URLSearchParams({'entry.1282845691':'hub-'+X.l,'entry.247358043':N,'entry.3847731':C,'entry.930361812':location.pathname+(/^#[\w-]{1,20}$/.test(location.hash)?location.hash:'')}),A=new AbortController,tm=setTimeout(()=>A.abort(),15000);
try{await fetch('https://docs.google.com/forms/d/e/1FAIpQLSefnhy8OAuxWYs9EIIqsj6Qk1U4A0egaFuQIaAKckP57VCfiQ/formResponse',{method:'POST',mode:'no-cors',body:b,signal:A.signal});sent=need.value;need.value='';ss(C);msg.replaceChildren(T.ok,E('small',{textContent:T.to}),E('b',{textContent:C}));view(1)}catch{msg.textContent=T.er;msg.hidden=false;k.hidden=true;d.classList.add('z');cp.hidden=false;cp.textContent=T.cy}clearTimeout(tm);go.disabled=false;go.textContent=T.b})}back();const n=$('#tk-n');if(pre&&n&&!n.value)n.value=pre;d.showModal();if(pre)$('#tk-c')?.focus()};
D.addEventListener('click',v=>{const a=v.target.closest('[data-talk]');if(a){v.preventDefault();talk(a.dataset.talk||'')}});
/* 網址後面是 #ask（GitHub、llms.txt 連過來的）就直接打開留話；尾巴會跟著送出，看得出從哪來 */
const ask=()=>{if(/^#ask(-[a-z]{1,12})?$/.test(location.hash)&&!(d&&d.open))talk('')};addEventListener('hashchange',ask);setTimeout(ask);
/* 老闆在算：這個寬度放不下的先藏起來（連結還在網頁裡） */
const own=$('.own');if(own){own.style.position='relative';const fx=()=>{const h=own.clientHeight;$$('a',own).forEach(x=>{x.style.visibility=x.offsetTop+x.offsetHeight>h+1?'hidden':''})};fx();addEventListener('resize',fx);document.fonts?.ready.then(fx)}
/* 找 */
const q=$('#q'),hit=$('#hit');if(q){const nz=s=>s.toLowerCase().normalize('NFKC').replace(/臺/g,'台').replace(/[\s\-_／/、,，。.]+/g,' ').trim();const IX=X.ix.map(r=>[r,nz(r[0]+' '+r[2]+' '+(r[3]||''))]);let cur=0;
const find=s=>{const w=nz(s).split(' ').filter(Boolean);if(!w.length)return[];return IX.map(([r,t])=>{let p=0;for(const k of w){const i=t.indexOf(k);if(i<0)return null;p+=i===0?0:t[i-1]===' '?1:2}return[r,p,r[0].length]}).filter(Boolean).sort((a,b)=>a[1]-b[1]||a[2]-b[2]).map(x=>x[0])};
const max=()=>innerHeight<501?4:6,draw=()=>{const s=q.value.trim();if(!s){hit.hidden=true;hit.replaceChildren();return}const r=find(s).slice(0,max());cur=0;hit.replaceChildren(...(r.length?r.map((x,i)=>{const a=E('a',{href:B+x[1],className:i?'':'on'},E('span',{textContent:x[0]}),E('small',{textContent:x[2]}));return a}):[]));if(r.length<max()){const b=E('button',{type:'button',className:r.length?'':'on',textContent:X.no.replace('{q}',s)});b.dataset.talk=X.pre.replace('{q}',s);hit.append(b)}hit.hidden=false};
q.addEventListener('input',draw);q.addEventListener('focus',draw);q.addEventListener('keydown',v=>{const k=[...hit.children];if(v.key==='Escape'){hit.hidden=true;return}if(!k.length)return;if(v.key==='ArrowDown'||v.key==='ArrowUp'){v.preventDefault();k[cur].classList.remove('on');cur=(cur+(v.key==='ArrowDown'?1:-1)+k.length)%k.length;k[cur].classList.add('on')}else if(v.key==='Enter'){v.preventDefault();k[cur].click()}});
D.addEventListener('click',v=>{if(!v.target.closest('.fi'))hit.hidden=true});D.addEventListener('keydown',v=>{if(v.key==='/'&&D.activeElement===D.body){v.preventDefault();q.focus()}})}
/* 內容頁：點哪個工具就換哪一格，放不下就分頁 */
const ls=$$('.ls');if(ls.length){D.documentElement.classList.remove('no');let k='',pg=0;const pn=$('.pn');
const show=()=>{const L=ls.find(x=>x.dataset.k===k),A=[...L.children];ls.forEach(x=>x.classList.toggle('on',x===L));$$('.z2 a').forEach(a=>{const o=a.dataset.k===k;a.classList.toggle('on',o);o?a.setAttribute('aria-current','true'):a.removeAttribute('aria-current')});$$('[data-p]').forEach(x=>x.hidden=x.dataset.p!==k);
pn.replaceChildren();A.forEach(a=>a.hidden=false);const box=$('.z4'),land=innerHeight<501,W=box.clientWidth-20-(land?45:0),H=box.clientHeight-24-(land?0:46),c=Math.max(2,Math.min(4,Math.floor(W/(innerWidth<700?150:170)))),rh=innerWidth<700||land?38:46,rows=Math.max(2,Math.floor((H+6)/(rh+6))),per=c*rows,n=Math.ceil(A.length/per);if(pg>=n)pg=0;const vis=A.slice(pg*per,pg*per+per);A.forEach(a=>a.hidden=!vis.includes(a));L.style.setProperty('--c',c);L.style.gridTemplateRows=`repeat(${n>1?rows:Math.max(Math.ceil(vis.length/c),Math.min(rows,5))},minmax(0,1fr))`;
if(n>1)for(let i=0;i<n;i++){const b=E('button',{type:'button',textContent:i+1,className:i===pg?'on':'',onclick:()=>{pg=i;show()}});b.setAttribute('aria-label',X.pg+' '+(i+1));pn.append(b)}pn.hidden=n<2};
const go=()=>{const h=location.hash.slice(1);k=ls.some(x=>x.dataset.k===h)?h:ls[0].dataset.k;pg=0;show()};addEventListener('hashchange',go);let t;addEventListener('resize',()=>{clearTimeout(t);t=setTimeout(show,80)});go();
D.addEventListener('keydown',v=>{if(d&&d.open)return;const i=ls.findIndex(x=>x.dataset.k===k);if(v.key==='ArrowRight'&&ls[i+1])location.hash=ls[i+1].dataset.k;if(v.key==='ArrowLeft'&&ls[i-1])location.hash=ls[i-1].dataset.k})}
})();

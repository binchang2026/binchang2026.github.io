(()=>{const D=document,$=s=>D.querySelector(s),$$=s=>[...D.querySelectorAll(s)],X=window.CF,z=X.l==='z',C=CARD,cf=$('.cf');
const fm=n=>Math.round(n).toLocaleString('en-US'),mo=n=>(n<0?'-':'')+(z?fm(Math.abs(n))+' 元':'$'+fm(Math.abs(n))),sh=n=>{const a=Math.abs(n),g=n<0?'-':'',f=(v,d)=>v.toLocaleString('en-US',{maximumFractionDigits:d});return a<1e7?mo(n):z?g+(a>=1e8?f(a/1e8,a>=1e10?0:2)+' 億元':f(a/1e4,0)+' 萬元'):g+'$'+(a>=1e12?f(a/1e12,2)+'T':a>=1e9?f(a/1e9,2)+'B':f(a/1e6,1)+'M')},p1=n=>+n.toFixed(2)+'%',hd=n=>n===Infinity?'—':n>=999.5?'999+':n<10?String(+n.toFixed(1)):fm(n),un=n=>n===Infinity?'—':z?hd(n)+' 元':'$'+hd(n);
const st={R:X.d[0],s:X.d[1],t:X.d[2],P:X.d[3],c:.3,m:0},lim={s:[0,100],t:[0,100],c:[0,5],R:[0,1e14],P:[-1e14,1e14]};
{const q=new URLSearchParams(location.hash.slice(1));for(const k of 'RstPcm'){const v=q.get(k);if(v!==null&&v!==''&&isFinite(+v))st[k]=k==='m'?(+v?1:0):Math.min(lim[k][1],Math.max(lim[k][0],+v))}}
let ind=-1,last='';const bars=$$('button.br'),me=$('.br.me');
const put=(id,v)=>{const e=$(id);if(e!==D.activeElement)e.value=v},trk=e=>e.style.setProperty('--v',(e.value-e.min)/(e.max-e.min||1)*100+'%');
const msg=(F)=>X.msg.replace('{per}',X.per[st.m]).replace('{R}',mo(st.R)).replace('{F}',mo(F)).replace('{P}',mo(st.P)).replace('{s}',p1(st.s)).replace('{t}',p1(st.t))+(st.P>0?X.msg2.replace('{x}',C.per100(F,st.P)>=10?fm(C.per100(F,st.P)):+C.per100(F,st.P).toFixed(1)):'')+X.msg3;
function draw(){const F=C.fee(st.R,st.s,st.t),x=C.per100(F,st.P),big=$('.big');
if(st.P>0){big.className='big'+(hd(x).length>3?' m':'');big.innerHTML='';big.append(z?hd(x):'$'+hd(x));if(z){const s=D.createElement('small');s.textContent='元';big.append(s)}$('.say').textContent=X.say}else{big.className='big w';big.textContent=X.none;$('.say').textContent=X.none2}
$('.desk').style.setProperty('--p',C.cover(F,st.P)+'%');$('#sum').textContent=sh(st.P+F);$('#kp').textContent=sh(st.P);$('#fe').textContent=sh(F);
put('#R',fm(st.R));put('#F',fm(F));put('#P',fm(st.P));put('#s1',+st.s.toFixed(1));put('#t1',+st.t.toFixed(2));
for(const[i,v]of[['#s',st.s],['#t',st.t],['#c',st.c]]){const e=$(i);e.value=v;trk(e)}
$('#mg').textContent=st.R>0?X.mg.replace('{x}',p1(st.P/st.R*100)):'';$$('.sg button').forEach(b=>{const o=+b.dataset.m===st.m;b.classList.toggle('on',o);b.setAttribute('aria-pressed',o)});$$('[data-per]').forEach(e=>e.textContent=X.pw[st.m]);
const k=st.s*st.t/100,L=X.ind.map(i=>k/i[1]*100),mx=Math.max(...L,isFinite(x)?Math.min(x,Math.max(...L)*1.6):0)||1;bars.forEach((b,i)=>{b.querySelector('u').style.setProperty('--w',L[i]/mx*100+'%');b.querySelector('b').textContent=un(L[i]);b.classList.toggle('on',i===ind);b.setAttribute('aria-pressed',i===ind)});
me.querySelector('u').style.setProperty('--w',(isFinite(x)?Math.min(100,x/mx*100):100)+'%');me.querySelector('b').textContent=un(x);me.querySelector('small').textContent=st.R>0?p1(st.P/st.R*100):'';
const c=Math.min(st.c,st.t),sv=C.save(st.R,st.s,st.t,c,st.m),mr=C.more(sv,st.R,st.P);$('#a').textContent=p1(st.t);$('#b').textContent=p1(st.t-c);$('.sv').textContent='+'+sh(sv);$('#mr').textContent=mr===Infinity?X.mr0:X.mr.replace('{x}',sh(mr));
const t=msg(F);$$('[data-ask]').forEach(e=>e.dataset.talk=t);const n=$('#tk-n');if(n&&n.value===last)n.value='';last=t}
const set=(k,v)=>{st[k]=Math.min(lim[k][1],Math.max(lim[k][0],v));if(k==='P'||k==='R')ind=-1;draw()};
for(const[i,k]of[['#s','s'],['#t','t'],['#c','c']])$(i).addEventListener('input',e=>set(k,+e.target.value));
for(const[i,k]of[['#R','R'],['#P','P'],['#s1','s'],['#t1','t']])$(i).addEventListener('input',e=>{const v=k==='s'||k==='t'?C.pct(e.target.value,k):C.num(e.target.value);if(v!==null)set(k,v)});
$('#F').addEventListener('input',e=>{const v=C.num(e.target.value);if(v!==null&&v>=0&&st.R*st.s>0){st.t=Math.min(100,C.rate(v,st.R,st.s));draw()}});
$$('.in input[type=text]').forEach(e=>{e.addEventListener('focus',()=>setTimeout(()=>e.select(),0));e.addEventListener('blur',()=>setTimeout(draw,0));e.addEventListener('keydown',v=>{if(v.key==='Enter')e.blur()})});
bars.forEach((b,i)=>b.addEventListener('click',()=>{st.P=st.R*X.ind[i][1]/100;ind=i;draw()}));
$$('.sg button').forEach(b=>b.addEventListener('click',()=>{const m=+b.dataset.m;if(m!==st.m){const k=m?1/12:12;st.R*=k;st.P*=k;st.m=m;draw()}}));
$$('.tb button').forEach(b=>b.addEventListener('click',()=>{cf.dataset.t=b.dataset.t;$$('.tb button').forEach(x=>{x.classList.toggle('on',x===b);x.setAttribute('aria-pressed',x===b)})}));
$('#cp').addEventListener('click',async()=>{const q=new URLSearchParams();for(const k of 'RstPcm')q.set(k,+(+st[k]).toPrecision(12));const u=location.origin+location.pathname+'#'+q,b=$('#cp');history.replaceState(null,'','#'+q);try{await navigator.clipboard.writeText(u);b.textContent=X.cp1}catch{b.textContent=X.cp2}setTimeout(()=>b.textContent=X.cp,2600)});
const w=$('#why'),tab=i=>{$$('.qa nav button').forEach((b,j)=>{b.classList.toggle('on',j===i);b.setAttribute('aria-pressed',j===i)});$$('.qa article').forEach((a,j)=>a.hidden=j!==i)};
D.addEventListener('click',e=>{const a=e.target.closest('[data-why]');if(a){tab(+a.dataset.why);if(!w.open)w.showModal()}else if(e.target===w||e.target.closest('.qa .x,.qa .go'))w.close()});draw()})();

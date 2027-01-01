/* 刷卡手續費 ÷ 淨利：全部算式。R 營業額、s 刷卡佔比 %、t 費率 %、P 淨利、c 費率少幾個百分點、m 每月=1 每年=0 */
const CARD={fee:(R,s,t)=>R*s*t/1e4,
rate:(F,R,s)=>R*s>0?F/(R*s)*1e4:0,
per100:(F,P)=>P>0?F/P*100:Infinity,
cover:(F,P)=>F<=0?0:P<=0?100:F/(F+P)*100,
save:(R,s,t,c,m)=>R*s*Math.min(c,t)/1e4*(m?12:1),
more:(sv,R,P)=>P>0&&R>0?sv/(P/R):Infinity,
num:x=>{let v=String(x).normalize('NFKC').trim().toLowerCase(),g=1;if(/^\(.*\)$/.test(v)){g=-1;v=v.slice(1,-1)}v=v.replace(/^(大?約|about|approx\.?|~)\s*/,'').replace(/^(-|−|虧損?|賠|負)\s*/,()=>{g=-g;return''}).replace(/nt\$?|twd|usd|eur|gbp|[\s$€£元]/g,'').replace(/^-/,()=>{g=-g;return''}).replace(/millions?|mio\.?$/,'m').replace(/thousand/,'k').replace(/billions?/,'b').replace(/万/g,'萬').replace(/亿/g,'億').replace(/w$/,'萬');
/* 1.200.000,00 是德國寫法；2,9 是二點九；其他逗號是千分位 */if(/^\d{1,3}(\.\d{3}){2,}(,\d+)?$|^\d{1,3}(\.\d{3})+,\d+$/.test(v))v=v.replace(/\./g,'').replace(',','.');else if(/^\d+,\d{1,2}(?=\D*$)/.test(v))v=v.replace(',','.');else v=v.replace(/,/g,'');
const U={'億':1e8,'千萬':1e7,'百萬':1e6,'十萬':1e5,'萬':1e4,'千':1e3,k:1e3,m:1e6,b:1e9,'':1};let n=0,last=Infinity;if(!/^((\d+\.?\d*|\.\d+)(億|千萬|百萬|十萬|萬|千|k|m|b)?)+$/.test(v))return null;for(const[,a,u='']of v.matchAll(/(\d+\.?\d*|\.\d+)(億|千萬|百萬|十萬|萬|千|k|m|b)?/g)){if(U[u]>=last)return null;last=U[u];n+=a*U[u]}n*=g;return isFinite(n)&&Math.abs(n)<=1e14?n:null},
/* 幾成、趴、0.5（一半）、費率 0.025（2.5%） */pct:(x,k)=>{const s=String(x).normalize('NFKC').trim().replace(/\s*(%|趴|percent|pct)$/i,(m,u)=>u==='%'?'%':''),c=/^([一二三四五六七八九]|\d(?:\.\d)?)成(半|\d)?$/.exec(s);if(c)return('一二三四五六七八九'.indexOf(c[1])+1||+c[1])*10+(c[2]==='半'?5:+(c[2]||0));const v=CARD.num(s.replace('%',''));return v===null||s.endsWith('%')?v:k==='s'&&v>0&&v<1||k==='t'&&v>0&&v<.1?+(v*100).toFixed(6):v}};
if(typeof module!=='undefined')module.exports=CARD;

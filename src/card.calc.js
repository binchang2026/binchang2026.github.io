/* 刷卡手續費 ÷ 淨利：全部算式。R 營業額、s 刷卡佔比 %、t 費率 %、P 淨利、c 費率少幾個百分點、m 每月=1 每年=0 */
const CARD={fee:(R,s,t)=>R*s*t/1e4,
rate:(F,R,s)=>R*s>0?F/(R*s)*1e4:0,
per100:(F,P)=>P>0?F/P*100:Infinity,
cover:(F,P)=>F<=0?0:P<=0?100:F/(F+P)*100,
save:(R,s,t,c,m)=>R*s*Math.min(c,t)/1e4*(m?12:1),
more:(sv,R,P)=>P>0&&R>0?sv/(P/R):Infinity,
num:x=>{let v=String(x).normalize('NFKC').replace(/[,\s$元]|NT/gi,'').toLowerCase(),k=1;const u={'萬':1e4,'万':1e4,'億':1e8,'亿':1e8,k:1e3,m:1e6,b:1e9}[v.slice(-1)];if(u){k=u;v=v.slice(0,-1)}if(!/^-?\d*\.?\d*$/.test(v)||!/\d/.test(v))return null;const n=parseFloat(v)*k;return isFinite(n)&&Math.abs(n)<=1e14?n:null}};
if(typeof module!=='undefined')module.exports=CARD;

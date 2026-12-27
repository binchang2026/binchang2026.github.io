const $=s=>document.querySelector(s);
const esc=s=>String(s).replace(/[&<>"']/g,c=>'&#'+c.charCodeAt(0)+';');
const num=n=>n>=1000?(n/1000).toFixed(1)+'K':String(n);
const icon=(p,k='')=>`<svg class="ic ${k}" viewBox="0 0 24 24" aria-hidden="true"><path d="${p}"/></svg>`;
const calm=matchMedia('(prefers-reduced-motion:reduce)').matches;
// 正式網址上直接在頁內播放；其他地方（預覽）按了開 YouTube
const LIVE=/\.github\.io$/.test(location.hostname);
const yt=v=>'https://www.youtube.com/shorts/'+v[0];
function cover(c,v){return `<a class="cover" style="--c:${c.col}" href="${yt(v)}" target="_blank" rel="noopener" data-id="${v[0]}" aria-label="播放 ${esc(v[4])}">
${icon(c.i,'big')}<img alt="" src="${LIVE?`https://i.ytimg.com/vi/${v[0]}/oar2.jpg`:`f/${v[0]}.jpg`}" onerror="this.remove()"><b class="cv">${num(v[1])}</b>${BTN('PL','播放','span')}</a>`}
document.addEventListener('click',e=>{const a=e.target.closest('a.cover');if(!a||!LIVE)return;e.preventDefault();
 const f=document.createElement('iframe');f.src='https://www.youtube-nocookie.com/embed/'+a.dataset.id+'?autoplay=1&playsinline=1&rel=0';f.allow='autoplay; encrypted-media; fullscreen; picture-in-picture';f.allowFullscreen=true;f.referrerPolicy='strict-origin-when-cross-origin';f.className='cover';f.title='YouTube';a.replaceWith(f)});
// 按鈕：每次開頁從 010 烈焰爆發、011 嘉年華煙火抽一款，整頁同款
const SKIN=Math.random()<.5?10:11;
const BI={PL:'M7 4l13 8-13 8z',NX:'M6 5l8 7-8 7zM18 5v14',PV:'M18 5l-8 7 8 7zM6 5v14',FS:'M13 11l7-7M14 4h6v6M11 13l-7 7M4 14v6h6',SH:'M20 4l-7 7M13 5v6h6M4 20l7-7M5 13h6v6',CL:'M5 5l14 14M19 5L5 19'};
function BTN(k,label,tag='button',id='',text=''){return `<${tag} ${tag==='button'?'type="button" ':''}${id?`id="${id}" `:''}class="bx bx${SKIN} k${k}" ${tag==='button'?`aria-label="${label}"`:''}><span>${icon(BI[k],k==='PL'?'fill':'')}${text}</span></${tag}>`}
const TAG=()=>`<a class="code" href="https://button-code.github.io/" target="_blank" rel="noopener" aria-label="按鈕款式 0${SKIN}">0${SKIN}</a>`;

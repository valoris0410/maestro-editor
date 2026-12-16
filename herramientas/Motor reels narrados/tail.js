/* ---------- transiciones de entrada ---------- */
const TR={whipL:.22,whipUp:.22,zoomIn:.3,flash:.12,fade:.4,cut:0,black:0};
function render(i,t){CV=BUF[i%2];x=CV.getContext('2d');reset();x.fillStyle='#000';x.fillRect(0,0,W,H);x.save();S[i][3](t);x.restore();reset();return CV}
window.frame=function(f){const t=warp(f/FPS);let i=S.findIndex(s=>t>=s[0]&&t<s[1]);if(i<0)i=S.length-1;
 const [a,,tr]=S[i],d=TR[tr]||0,u=t-a;M.setTransform(1,0,0,1,0,0);M.filter='none';M.globalAlpha=1;M.fillStyle='#000';M.fillRect(0,0,W,H);
 if(!d||u>=d||i===0&&tr!=='fade'){M.drawImage(render(i,t),0,0);return}
 const p=u/d,prev=i>0?render(i-1,t):null,cur=render(i,t);
 if(tr==='fade'){M.globalAlpha=eo(p);M.drawImage(cur,0,0);M.globalAlpha=1;return}
 if(tr==='whipL'||tr==='whipUp'){const e=eio(p),dx=tr==='whipL'?W:0,dy=tr==='whipUp'?H:0,bl=40*Math.sin(Math.PI*p);
  M.filter=`blur(${bl}px)`;if(prev)M.drawImage(prev,-dx*e,-dy*e);M.drawImage(cur,dx*(1-e),dy*(1-e));M.filter='none';return}
 if(tr==='zoomIn'){const e=eo(p);if(prev&&p<.5){M.save();M.translate(540,960);const s=lerp(1,3.2,ei(p*2));M.scale(s,s);M.translate(-540,-960);M.filter=`blur(${20*p*2}px)`;M.drawImage(prev,0,0);M.restore()}
  M.save();M.globalAlpha=cl((p-.3)/.4);M.translate(540,960);const s2=lerp(.6,1,e);M.scale(s2,s2);M.translate(-540,-960);M.filter=`blur(${18*(1-e)}px)`;M.drawImage(cur,0,0);M.restore();M.filter='none';return}
 if(tr==='flash'){M.drawImage(cur,0,0);M.fillStyle=`rgba(255,255,255,${1-p})`;M.fillRect(0,0,W,H);return}
 M.drawImage(cur,0,0)};
window.ready=document.fonts.load('900 100px Archivo').then(()=>document.fonts.load('100px "Pinyon Script"')).then(()=>document.fonts.ready).then(()=>true);

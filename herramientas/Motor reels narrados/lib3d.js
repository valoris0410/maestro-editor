/* ---------- modo 3D: planos renderizados en Blender (blender/frames/<plano>/0001.jpg ...) ---------- */
const NF={};const IMG={};
function shotImg(name,p){const n=NF[name]||1;const i=Math.min(n,Math.max(1,Math.floor(p*n)+1));const k=name+'/'+String(i).padStart(4,'0');return IMG[k]}
/* dibuja el plano 3D con movimiento de cámara extra (punch-in / temblor / rotación) */
function shot(name,p,{s=1,dx=0,dy=0,sh=0,t=0,r=0}={}){const im=shotImg(name,p);x.save();x.translate(540+dx+(sh?Math.sin(t*41)*sh:0),960+dy+(sh?Math.cos(t*37)*sh:0));x.rotate(r);x.scale(s,s);
 if(im)x.drawImage(im,-540,-960,1080,1920);else{x.fillStyle='#111';x.fillRect(-540,-960,1080,1920)}x.restore()}
function dark(a){x.fillStyle=`rgba(0,0,0,${a})`;x.fillRect(0,0,W,H)}
const S=[],NEED=[];
/* sc(inicio, fin, transición, [planos que usa], (t, u=segundos desde el inicio, p=progreso 0..1) => { ... }) */
function sc(a,b,tr,shots,fn){S.push([a,b,tr,t=>fn(t,t-a,(t-a)/(b-a))]);NEED.push([a,b,shots])}

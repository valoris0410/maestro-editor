/* ---------- modo 2D ---------- */
const S=[];
/* sc(inicio, fin, transición, (t, u=segundos desde el inicio, p=progreso 0..1) => { ... }) */
function sc(a,b,tr,fn){S.push([a,b,tr,t=>fn(t,t-a,(t-a)/(b-a))])}
function dark(a){x.fillStyle=`rgba(0,0,0,${a})`;x.fillRect(0,0,W,H)}

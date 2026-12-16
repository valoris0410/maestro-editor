/* Ejemplo mínimo: 2 escenas, 6 s. Copiá esta carpeta a tu proyecto y reemplazá las escenas.
   Funciones de base.html: glow, beams, dust, layer, profile (silueta con contraluz), phone, cond (condensada), script (cursiva),
   sans, slam (golpe de texto), T (posicionar texto), post (grano, viñeta, cálido/frío, light leak). */
var TOTAL=6;
// 1 · noche fría: silueta con contraluz + título que golpea
sc(0,3,'fade',(t,u,p)=>{x.fillStyle='#0a0d12';x.fillRect(0,0,W,H);
 add(()=>{glow(540,760,700,'150,180,220',.35);beams(540,200,Math.PI/2,260,1300,'150,180,220',.10)});
 profile(540,1180,1.1,t,{light:.9});dust(t,60,'200,220,255',.35);
 const a=slam(t,.4);T(540,420,a,()=>{cond('A LAS 11 DE LA NOCHE',0,0,110,{a:a.a})});
 post(t,{cold:.25,vig:.8})});
// 2 · luz cálida: cambia la emoción + cursiva
sc(3,6,'whipL',(t,u,p)=>{x.fillStyle='#1a1009';x.fillRect(0,0,W,H);
 add(()=>{glow(540,900,800,'255,176,96',.45)});dust(t,40,'255,200,150',.3,3);
 const a=slam(t,3.4);T(540,820,a,()=>{cond('HASTA QUE',0,0,120,{a:a.a});script('cambió algo',0,140,120,{a:a.a,col:'rgb(255,176,96)',glowc:'255,77,31'})});
 post(t,{warm:.3,vig:.7,leak:.1})});

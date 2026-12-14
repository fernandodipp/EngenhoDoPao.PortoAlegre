// Abertura: cinco momentos da padaria e o logo (de referencias/preloader.html).
// A duração (D) precisa bater com o atraso de abertura-sai em css/estilo.css.
(function () {
'use strict';
if (!document.querySelector('.abertura canvas')) return;
const tela=document.querySelector('.abertura canvas'), g=tela.getContext('2d');
const BR='#5A3620',CA='#C9853F',GO='#E9B45A',TE='#B8553A',SA='#8FA58A',WH='#FFF9F0',RO='#DFA08C',NV='#33415A',INK='#2E1B10';
const clamp=v=>Math.max(0,Math.min(1,v)), ease=v=>1-Math.pow(1-clamp(v),3);
// mola amortecida: passa um pouco do ponto e assenta
const mola=(t,f=13,d=7)=>t<=0?0:1-Math.exp(-d*t)*(Math.cos(f*t)+d/f*Math.sin(f*t));
const balanco=(t,f=7,d=2)=>Math.exp(-d*t)*Math.sin(f*t);   // pendulo que perde forca
let T=0;                                                     // tempo dentro da cena, em segundos
function sombra(x,y,rx,ry=rx*.16,a=.26){g.save();g.translate(x,y);g.scale(1,ry/rx);const r=g.createRadialGradient(0,0,0,0,0,rx);r.addColorStop(0,`rgba(46,27,16,${a})`);r.addColorStop(.65,`rgba(46,27,16,${a*.55})`);r.addColorStop(1,'rgba(46,27,16,0)');g.fillStyle=r;g.fillRect(-rx,-rx,2*rx,2*rx);g.restore()}
function luz(x,y,r,c,a){g.save();g.globalCompositeOperation='soft-light';const q=g.createRadialGradient(x,y,0,x,y,r);q.addColorStop(0,c);q.addColorStop(1,'rgba(128,128,128,0)');g.globalAlpha=a;g.fillStyle=q;g.fillRect(-2000,-2000,4600,4600);g.restore()}
function vinheta(a){const q=g.createRadialGradient(300,280,170,300,300,460);q.addColorStop(0,'rgba(46,27,16,0)');q.addColorStop(1,`rgba(46,27,16,${a})`);g.fillStyle=q;g.fillRect(-2000,-2000,4600,4600)}
// volume: um lado claro e outro na sombra, recortado pela propria forma
function volume(d,x0,x1){g.save();const p=new Path2D(d);g.clip(p);const q=g.createLinearGradient(x0,0,x1,0);q.addColorStop(0,'rgba(255,240,210,.22)');q.addColorStop(.45,'rgba(255,240,210,0)');q.addColorStop(1,'rgba(46,27,16,.24)');g.fillStyle=q;g.fill(p);g.restore()}
function P(d,c){g.fillStyle=c;g.fill(new Path2D(d))}
function L(d,c,w){g.strokeStyle=c;g.lineWidth=w;g.lineCap=g.lineJoin='round';g.stroke(new Path2D(d))}
function R(x,y,w,h,c,r=0){g.fillStyle=c;g.beginPath();g.roundRect(x,y,w,h,r);g.fill()}
function E(x,y,a,c,b=a,rot=0){g.fillStyle=c;g.beginPath();g.ellipse(x,y,a,b,rot,0,7);g.fill()}
function em(x,y,s,fn){g.save();g.translate(x,y);g.scale(s,s);fn();g.restore()}
// ---------- pessoa adulta: pes em (x,y), altura ~ 340 ----------
function pessoa(x,y,o){
  const {pele,cabelo,corte='curto',roupa='camisa',cor,baixo=NV,vira=1,bracoA=[-46,-150,-44,-105],bracoB=[46,-150,44,-105],s=1,incl=0,sentado=false}=o;
  if(!sentado)sombra(x,y-3,(roupa==='noiva'?100:54)*s,11);
  const resp=Math.sin(T*5+x)*.004, assenta=(1-mola(T-.03,15,9))*10;
  em(x,y,s,()=>{
    // pernas e sapatos
    if(roupa!=='noiva'&&!sentado){const c=roupa==='vestido'?pele:baixo;
      R(-27,-150,23,146,c,8);R(4,-150,23,146,c,8);E(-19,-4,19,INK,8);E(19,-4,19,INK,8)}
    g.translate(0,-150+assenta);g.rotate(incl*mola(T-.08,9,5));g.scale(1,1+resp);g.translate(0,150);
    if(corte==='longo'){const k=balanco(T,11,4)*9;P(`M-30 -306C-34 -345 34 -345 30 -306L${38+k} -232Q${k} -218 ${-38+k} -232Z`,cabelo)}
    // tronco por tipo de roupa
    if(roupa==='noiva'){P('M-24 -262Q0 -250 24 -262L20 -196C34 -130 72 -50 84 0L-84 0C-72 -50 -34 -130 -20 -196Z',WH);
      L('M-20 -196Q0 -186 20 -196M-30 -130Q-40 -60 -46 -4M26 -120Q38 -60 44 -4','#E5D8C4',3)}
    else if(roupa==='vestido')P('M-34 -256Q0 -276 34 -256L24 -190L52 -88Q0 -70 -52 -88L-24 -190Z',cor);
    else P('M-40 -250Q0 -282 40 -250L32 -146H-32Z',cor);
    volume(roupa==='noiva'?'M-24 -262Q0 -250 24 -262L20 -196C34 -130 72 -50 84 0L-84 0C-72 -50 -34 -130 -20 -196Z':roupa==='vestido'?'M-34 -256Q0 -276 34 -256L24 -190L52 -88Q0 -70 -52 -88L-24 -190Z':'M-40 -250Q0 -282 40 -250L32 -146H-32Z',-42,42);
    R(-9,-278,18,22,pele,4);E(0,-276,11,'rgba(46,27,16,.18)',5);
    if(roupa==='terno'){P('M-14 -264L0 -215L14 -264Z',WH);P('M-4 -258H4L7 -216L0 -206L-7 -216Z',TE);L('M-14 -264L-18 -232L0 -200L18 -232L14 -264','#1F2A3D',3);E(0,-182,3,'#1F2A3D')}
    if(roupa==='noivo'){P('M-15 -264L0 -205L15 -264Z',WH);P('M-12 -257L0 -251L12 -257V-243L0 -249L-12 -243Z',INK);E(-22,-230,8,WH);E(-22,-230,3,GO)}
    if(roupa==='camisa'){L('M-12 -266L0 -252L12 -266',WH,5);L('M0 -250V-150','#00000022',2)}
    if(roupa==='sueter'){L('M-13 -264Q0 -250 13 -264',WH,6);L('M-30 -154H30','#00000022',7)}
    if(roupa==='avental'){P('M-20 -232H20L24 -192L34 -86Q0 -76 -34 -86L-24 -192Z',WH);L('M-20 -232L-10 -266M20 -232L10 -266M-24 -192H24',BR,4);R(-13,-166,26,22,'#EADBC4',4)}
    if(roupa==='casaco'){L('M0 -240V-150','#00000033',3);P('M-20 -268Q0 -250 20 -268L22 -250Q0 -236 -22 -250Z',GO);P('M6 -250L20 -248L18 -200L6 -204Z',GO);for(const i of [-216,-190,-164])E(-10,i,3.5,INK)}
    // cabeca
    const h=-304;
    g.translate(0,-272);g.rotate(balanco(T-.05,10,4)*.09*vira);g.translate(0,272);
    E(-24*vira,h+4,6,pele,9);E(0,h,25,pele,31);volume(`M-25 ${h}a25 31 0 1 0 50 0a25 31 0 1 0 -50 0Z`,-26,26);
    if(corte==='curto')P(`M-27 ${h}C-32 ${h-42} 32 ${h-46} 27 ${h-2}C18 ${h-18} -2 ${h-14} -20 ${h-22}Q-22 ${h-8} -27 ${h}Z`,cabelo);
    else{P(`M-28 ${h+2}C-34 ${h-44} 34 ${h-44} 28 ${h+2}C20 ${h-18} 4 ${h-24} -4 ${h-26}Q-12 ${h-10} -28 ${h+2}Z`,cabelo);if(corte==='coque')E(-22*vira,h-30,15,cabelo)}
    // rosto: olhos fechados e sorriso discreto
    const f=5*vira;
    L(`M${f-13} ${h+1}q4 -4 8 0M${f+5} ${h+1}q4 -4 8 0`,INK,2.4);
    L(`M${f-7} ${h+14}q7 6 14 0`,'#8A3B28',2.6);
    E(f-13,h+10,4.5,'#E8776A55');E(f+13,h+10,4.5,'#E8776A55');
    // bracos (cotovelo, mao)
    const manga=roupa==='noiva'?pele:roupa==='avental'?cor:cor;
    for(const [lado,b] of [[-1,bracoA],[1,bracoB]]){
      const ky=(1-mola(T-.1,12,6))*14;
      L(`M${lado*30} -240L${b[0]+2} ${b[1]-47}L${b[2]+2} ${b[3]-47+ky}`,'rgba(46,27,16,.16)',17);
      L(`M${lado*30} -244L${b[0]} ${b[1]-50}`,manga,19);L(`M${b[0]} ${b[1]-50}L${b[2]} ${b[3]-50+ky}`,manga,15);
      E(b[2],b[3]-50+ky,9.5,pele)}
  });
}
// ---------- comidas e objetos ----------
const croissant=(x,y,s)=>em(x,y,s,()=>{E(-26,4,20,CA,11,-.5);E(26,4,20,CA,11,.5);E(0,-3,23,GO,20);L('M-11 -12Q0 -20 11 -12',CA,4)});
const xic=(x,y,s=1,c=TE)=>em(x,y,s,()=>{L('M12 -18q16 0 10 12q-3 7 -12 6',c,6);P('M-16 -24H16V-10Q16 4 0 4T-16 -10Z',c);E(0,-24,16,'#4A2815',4)});
const vapor=(x,y,t)=>{for(let i=0;i<3;i++){const s=Math.sin(t*9+i*2)*5;g.globalAlpha=.75;L(`M${x+i*11-11} ${y}c${-8+s} -10 ${8+s} -18 0 -30s${4} -14 0 -22`,WH,3)}g.globalAlpha=1};
const mesa=(y,x0=120,x1=480,toalha)=>{sombra(300+(x0+x1-600)/2,545,(x1-x0)*.62,14,.3);if(toalha){P(`M${x0} ${y}H${x1}L${x1+14} 545H${x0-14}Z`,toalha);L(`M${x0+40} ${y+24}L${x0+32} 540M300 ${y+24}V540M${x1-40} ${y+24}L${x1-32} 540`,'#00000014',5)}
  else{R(x0+24,y,14,545-y,'#7A4E30');R(x1-38,y,14,545-y,'#7A4E30')}R(x0,y-4,x1-x0,18,BR,8);R(x0+6,y-3,x1-x0-12,4,'rgba(255,230,190,.28)',2);R(x0+4,y+14,x1-x0-8,8,'rgba(46,27,16,.16)',4)};
const chao=c=>R(-2000,540,4600,2000,c);
const balao=(x,y,c,t,i,px,py)=>{const d=Math.sin(t*3+i)*4+balanco(t,8,3)*12;L(`M${x+d} ${y+34}Q${(x+px)/2-d} ${(y+py)/2+30} ${px} ${py}`,'#8A6A50',2);E(x+d,y,28,c,35);volume(`M${x+d-28} ${y}a28 35 0 1 0 56 0a28 35 0 1 0 -56 0Z`,x+d-28,x+d+28);E(x+d-9,y-11,6,'#FFFFFF66',11,.5)};
const bandeirinhas=y=>{L(`M-10 ${y}Q300 ${y+60} 610 ${y}`,BR,2);for(let i=0;i<11;i++){const x=14+i*57,yy=y+60*2*(x/620)*(1-x/620);P(`M${x-4} ${yy}h30l-15 32z`,[TE,GO,SA,RO][i%4])}};
const planta=(x,y)=>{for(const [a,h] of [[-.7,70],[-.25,100],[.25,88],[.7,66]])E(x+Math.sin(a)*h*.55,y-48-Math.cos(a)*h*.55,12,SA,h*.5,a);P(`M${x-28} ${y-52}H${x+28}L${x+20} ${y}H${x-20}Z`,TE)};
const flor=(x,y,r,c=RO)=>{for(let i=0;i<6;i++)E(x+Math.cos(i*1.05)*r,y+Math.sin(i*1.05)*r,r*.72,c);E(x,y,r*.55,GO)};

// ---------- cinco momentos; u = 0..1 dentro da cena ----------
const cenas=[
 // 1. coffee break no escritorio
 (u,t)=>{R(-2000,-2000,4600,4600,'#DCE1DD');
  R(158,66,300,200,'rgba(46,27,16,.14)',10);R(150,56,300,200,'#33415A',10);R(160,66,280,180,WH,4);
  [[190,60,SA],[240,90,GO],[290,120,TE],[340,150,CA]].forEach(([x,h,c],i)=>{const k=ease(u*2.5-i*.2);R(x,228-h*k,32,h*k,c,4)});
  L('M186 168L256 132L306 138L386 82M366 80H388V102',BR,6);
  E(520,120,30,WH);L('M520 104V120L532 127',BR,4);chao('#C7B29A');planta(48,545);
  pessoa(138,548,{pele:'#D99E73',cabelo:BR,roupa:'terno',cor:NV,bracoB:[60,-168,72,-188+8*(1-u)],incl:.03*u});
  pessoa(462,548,{pele:'#8C5A3C',cabelo:INK,corte:'coque',roupa:'camisa',cor:TE,baixo:'#4A4550',vira:-1,bracoA:[-60,-168,-70,-190+10*(1-u)],incl:-.03*u});
  xic(212,310,.95,WH);xic(392,308,.95,WH);
  for(const x of [138,462]){L(`M${x-13} 286L${x} 336L${x+13} 286`,GO,4);R(x-13,334,26,32,WH,4);R(x-8,340,16,8,NV,2);R(x-8,353,16,4,CA)}
  mesa(420,185,415);xic(228,414);xic(372,414);croissant(300,402,1.05);E(264,408,18,GO,10);E(338,408,17,CA,10);vapor(300,370,t);
  R(352,338,30,78,'#AEBBC0',8);R(357,328,20,14,INK,4);R(352,362,30,18,TE);R(196,372,46,34,'#33415A',4);R(188,404,62,8,'#9AA8AC',3)},
 // 2. aniversario em casa
 (u,t)=>{R(-2000,-2000,4600,4600,'#F3D5C4');for(let x=-1400;x<2000;x+=70)R(x,-2000,22,2540,'#EFCBB8');chao('#B98A66');bandeirinhas(34);
  balao(62,160,TE,T,0,70,486);balao(108,210,GO,T,2,112,508);balao(538,165,SA,T,4,524,490);balao(494,220,RO,T,1,512,490);
  pessoa(170,548,{pele:'#F0BF98',cabelo:'#A65A22',corte:'longo',roupa:'vestido',cor:SA,bracoB:[58,-176,82-6*u,-150],incl:.05*u});
  pessoa(430,548,{pele:'#8C5A3C',cabelo:INK,roupa:'sueter',cor:'#6F7FA0',vira:-1,bracoA:[-62,-168,-72,-232+20*(1-u)],bracoB:[62,-168,44,-236+20*(1-u)],incl:-.04*u});
  for(const [x,c] of [[170,GO],[430,TE]]){g.save();g.translate(x,224+(1-mola(T-.03,15,9))*10);g.rotate(balanco(T-.08,11,4)*.14);g.translate(-x,-224);P(`M${x-24} 222l24 -60 24 60z`,c);volume(`M${x-24} 222l24 -60 24 60z`,x-24,x+24);L(`M${x-15} 200L${x+13} 212`,WH,5);E(x,160,9,x===170?TE:GO);g.restore()}
  mesa(420,150,450,'#FFF9F0');R(240,350,120,68,GO,8);R(258,312,84,42,RO,8);P('M240 362q0 -12 12 -12h96q12 0 12 12q-10 18 -20 2q-10 24 -20 0q-10 14 -20 0q-10 22 -20 0q-10 16 -20 0q-10 14 -24 -2z',WH);
  for(const x of [274,300,326]){R(x-4,284,8,30,x===300?TE:SA,3);E(x,273+Math.sin(t*40+x)*1.5,6,'#F29B2E',11);E(x,276,3,'#FFE08A',5)}
  croissant(195,405,.7);E(402,408,16,TE,11);E(428,410,13,CA,9);
  for(const [x,y,w,h,c] of [[36,486,70,60,SA],[86,508,52,40,TE],[490,490,66,56,GO]]){sombra(x+w/2,y+h,w*.7,7);R(x,y,w,h,c,6);volume(`M${x} ${y}h${w}v${h}h${-w}Z`,x,x+w);R(x+w/2-6,y,12,h,WH);E(x+w/2-10,y-5,12,WH,7,.5);E(x+w/2+10,y-5,12,WH,7,-.5)}
  for(let i=0;i<30;i++){const vx=((i*37)%11-5)*34,vy=-90-((i*67)%230),x=300+vx*(1-Math.exp(-3*T))*1.6,y=230+vy*(1-Math.exp(-3*T))/2.2+190*T*T;g.save();g.translate(x,y);g.rotate(i+T*(6+i%5));g.scale(1,Math.cos(T*11+i));R(-3.5,-6,7,12,[TE,GO,SA,WH][i%4],2);g.restore()}
  L(`M${262-20*(1-u)} 340L${306-20*(1-u)} 388`,'#B9C4C8',7)},
 // 3. casamento
 (u,t)=>{R(-2000,-2000,4600,4600,'#E9E6DC');chao('#CDBFA8');
  L('M70 545V220C70 -10 530 -10 530 220V545',SA,16);for(const [x,y,c] of [[70,400],[72,270,WH],[96,160],[160,82,WH],[240,44],[300,36,WH],[360,44],[440,82,WH],[504,160],[528,270,WH],[530,400]])flor(x,y,13,c);
  L('M80 110Q190 170 300 110T520 110','#B9A586',2);for(let i=0;i<11;i++){const x=100+i*40,y=128+16*Math.sin(i*1.57);E(x,y,11,'#FFD87A55');E(x,y,4.5,'#F5B93E')}
  g.save();g.translate(300,58);g.rotate(balanco(T,7,2.5)*.16);L('M0 0L-18 88M0 0L18 88','#B9A586',2.5);g.lineWidth=8;g.strokeStyle='#D99A2B';for(const x of [-18,18]){g.beginPath();g.arc(x,114,26,0,7);g.stroke();g.lineWidth=2.5;g.strokeStyle='#FFE7A8';g.beginPath();g.arc(x,114,27,3.6,4.9);g.stroke();g.lineWidth=8;g.strokeStyle='#D99A2B'}E(18,86,8,WH);E(18,86,4.5,'#BFD3DA');g.restore();
  pessoa(205,548,{pele:'#F0BF98',cabelo:'#6B3A1C',corte:'coque',roupa:'noiva',cor:WH,bracoA:[-50,-168,-18,-172],bracoB:[48,-170,26,-172],incl:.06*u});
  P('M172 224C130 260 128 330 140 380C164 340 176 290 190 244Z','#FFFFFFB0');
  for(const [x,y,c] of [[190,320],[214,318,WH],[202,306],[202,330,WH]])flor(x,y,9,c);
  pessoa(298,548,{pele:'#C98A5E',cabelo:INK,roupa:'noivo',cor:'#3F3A45',baixo:'#3F3A45',vira:-1,bracoA:[-52,-172,-66,-186],incl:-.06*u});
  mesa(432,372,496,WH);R(392,388,84,42,WH,6);R(404,350,60,40,WH,6);R(416,318,36,34,WH,6);for(const y of [426,386,348])R(394+(426-y)/3.3,y,80-(426-y)/1.6,6,GO,3);flor(434,310,8);flor(396,388,8);flor(462,350,7);
  for(let i=0;i<20;i++){const x=(i*97)%560+20+Math.sin(T*4+i)*14,y=((i*61)%260)+20+T*(70+i%5*14);E(x,y,6,[RO,WH,GO][i%3],1.5+2.5*Math.abs(Math.cos(T*7+i)),i+Math.sin(T*3+i))}},
 // 4. pausa na cafeteria da padaria
 (u,t)=>{R(-2000,-2000,4600,4600,'#8E5A45');R(300,60,240,260,WH,120);R(312,72,216,236,'#F6D79A',108);R(416,72,8,236,WH);R(312,200,216,8,WH);chao('#6E4530');
  R(30,150,200,12,BR,4);R(30,250,200,12,BR,4);for(const [x,c] of [[48,GO],[92,SA],[136,TE],[180,GO]])R(x,108,30,42,c,6);for(const x of [70,130,190]){E(x,232,28,CA,18);L(`M${x-12} 224l6 14M${x+4} 222l6 14`,'#F2CD8C',4)}
  g.save();g.translate(270,-20);g.rotate(balanco(T,6,2)*.1);g.translate(-270,20);L('M270 -2000V80','#2E1B10',3);P('M236 112Q236 76 270 76T304 112Z',GO);volume('M236 112Q236 76 270 76T304 112Z',236,304);E(270,116,14,'#FFF1C0',7);g.restore();
  R(384,330,100,16,'#4A2815',8);R(462,330,16,215,'#4A2815',6);
  sombra(420,546,110,14,.32);R(380,458,110,18,BR,6);R(388,470,13,75,'#4A2815',5);
  R(350,426,76,30,NV,14);R(350,440,24,104,NV,10);E(354,542,21,INK,9);
  pessoa(404,590,{sentado:true,pele:'#D99E73',cabelo:'#3A2014',corte:'longo',roupa:'sueter',cor:GO,vira:-1,bracoA:[-66,-160,-58,-208-8*ease(u)],bracoB:[34,-150,-8,-144],incl:-.05*ease(u)});
  {const k=ease(u);E(346,590-208-8*k-50+(1-mola(T-.1,12,6))*14-4,13,GO,8,-.5);}
  mesa(432,160,396);sombra(226,431,44,6);sombra(326,431,58,6);R(182,426,86,8,WH,4);xic(226,426,1.6);croissant(326,412,1.3);vapor(226,370,t)},
 // 5. o dia a dia no balcao
 (u,t)=>{R(-2000,-2000,4600,4600,'#F4E9DA');for(let i=-16;i<26;i++){R(i*64-20,-2000,64,2080,i%2?WH:TE);E(i*64+12,80,32,i%2?WH:TE,20)}
  for(const y of [190,262]){R(40,y,230,12,'#B9844A',4);for(let x=70;x<260;x+=58){E(x,y-18,27,y<200?GO:CA,18);L(`M${x-12} ${y-27}l7 14M${x+4} ${y-29}l7 14`,'#A45F1B',3)}}chao('#B98A66');
  pessoa(196,520,{pele:'#8C5A3C',cabelo:INK,roupa:'avental',cor:SA,bracoB:[62,-178,108+6*ease(u),-184],bracoA:[-44,-170,-20,-128]});
  R(170,160,52,26,WH,6);E(178,160,16,WH);E(196,150,20,WH);E(214,160,16,WH);
  pessoa(442,548,{pele:'#F0BF98',cabelo:'#A65A22',corte:'coque',roupa:'casaco',cor:'#6F7FA0',vira:-1,bracoA:[-66,-176,-106-6*ease(u),-184],bracoB:[60,-130,19,-180]});
  const bx=316;E(bx-18,262,11,CA,42,-.35);E(bx+18,260,11,CA,42,.35);E(bx,278,22,GO,20);P(`M${bx-38} 280H${bx+38}L${bx+33} 364H${bx-33}Z`,'#D6A66A');R(bx-41,274,82,14,'#B9844A',4);E(bx,322,16,WH);E(bx,320,4,CA,10);
  sombra(205,546,200,14,.32);R(40,420,330,125,BR,8);R(40,428,330,14,'rgba(46,27,16,.22)');R(30,408,350,20,'#B9844A',8);for(let x=62;x<350;x+=74)R(x,444,54,80,'#6E4530',6);
  {const k=(1-mola(T-.1,12,6))*14;g.save();g.translate(0,k);P('M444 290h34l-4 46h-26z',WH);volume('M444 290h34l-4 46h-26z',444,478);R(440,284,42,9,BR,3);R(447,304,28,15,TE);E(461,320,10,'#F0BF98',8);g.restore()}}
];
const N=cenas.length, dur=.68, D=N*dur+1.1, TR=.16;
const LOGO=new Image();LOGO.src='assets/img/abertura-logo.webp';
const NOMES=['Coffee break','Anivers\u00e1rio','Casamento','Pausa para o caf\u00e9','O p\u00e3o de todo dia'];
function legenda(i,a){g.save();g.globalAlpha=a;g.font='600 30px Georgia,serif';g.textAlign='center';g.textBaseline='middle';const w=g.measureText(NOMES[i]).width+56;
  g.translate(0,(1-a)*14);R(300-w/2,536,w,52,BR,26);g.fillStyle=WH;g.fillText(NOMES[i],300,563);g.restore()}
const LUZES=[[160,90,'#ffffff',.9,.16],[300,240,'#ffd9a0',1,.2],[300,90,'#ffe6b0',1,.16],[420,180,'#ffc56a',1,.34],[140,120,'#ffdca0',1,.2]];
function pinta(i,u,t){T=u*1;g.save();const z=1+.035*u;g.translate(300,330);g.scale(z,z);g.translate(-300,-330);cenas[i](u,t);const [x,y,c,a,v]=LUZES[i];luz(x,y,420,c,a);vinheta(v);g.restore()}
function marca(t){ // t = segundos desde a abertura da marca
  const q=g.createRadialGradient(300,280,40,300,300,440);q.addColorStop(0,'#FFFDF8');q.addColorStop(1,'#F3E4C8');g.fillStyle=q;g.fillRect(-2000,-2000,4600,4600);
  const k=mola(t-.05,9,6), w=470*(.9+.1*k), h=w*LOGO.height/LOGO.width;
  g.globalAlpha=ease(t/.3);if(LOGO.naturalWidth)g.drawImage(LOGO,300-w/2,300-h/2,w,h);
  g.globalAlpha=1}
// o canvas ocupa a tela toda; a cena (600x600) fica ao centro, um pouco abaixo do meio
let RAIO=520;
function enquadra(){
  const d=Math.min(2,devicePixelRatio||1), W=Math.round(tela.clientWidth*d), H=Math.round(tela.clientHeight*d);
  if(tela.width!==W||tela.height!==H){tela.width=W;tela.height=H}
  const e=Math.min(W,H)/600;
  g.setTransform(e,0,0,e,(W-600*e)/2,(H-600*e)*.55);
  RAIO=Math.hypot(W,H)/e;
}
function desenha(t){
  const i=Math.min(N-1,Math.floor(t/dur)), loc=t-i*dur, u=Math.min(1,loc/dur);
  enquadra();
  const fim=t-N*dur;
  if(fim>=0){ if(fim<.2){pinta(N-1,1,t);legenda(N-1,1);g.save();g.beginPath();g.arc(300,330,30+RAIO*ease(fim/.2),0,7);g.clip();marca(fim);g.restore()} else marca(fim); return }
  if(i&&loc<TR){ // a cena nova abre a partir do centro
    pinta(i-1,1,t);g.save();g.beginPath();g.arc(300,380,30+RAIO*ease(loc/TR),0,7);g.clip();pinta(i,u,t);g.restore()}
  else pinta(i,u,t);
  legenda(i,ease((loc-.06)/.16));
}
// toca uma vez; para assim que a abertura é pulada
const raiz=document.documentElement, pulou=()=>raiz.classList.contains('sem-abertura');
let t0;function quadro(n){if(pulou())return;t0??=n;const t=Math.min(D,(n-t0)/1000);desenha(t);if(t<D)requestAnimationFrame(quadro)}
if(raiz.classList.contains('com-abertura')&&!pulou())requestAnimationFrame(quadro);
})();

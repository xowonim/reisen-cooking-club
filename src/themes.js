(()=>{
const O='#4a2e26';
const spr=(rows,x,y,C,s=1)=>rows.forEach((r,j)=>[...r].forEach((c,i)=>{if(C[c])R(C[c],x+i*s,y+j*s,s,s)}));
const disc=(x,y,r,c)=>{for(let j=-r;j<=r;j++){const w=Math.round(Math.sqrt(r*r-j*j+r*.8));R(c,x-w,y+j,w*2+1,1)}};
const box=(x,y,w,h,c,o=O)=>{R(o,x+1,y,w-2,h);R(o,x,y+1,w,h-2);R(c,x+1,y+1,w-2,h-2)};
const HEART=['.hh.hh.','hhhhhhh','hhhhhhh','.hhhhh.','..hhh..','...h...'];
const PAW=['.p.p.','p...p','.....','.ppp.','ppppp','.p.p.'];
const BUNNY=['.oo...oo.','owpo.opwo','owpo.opwo','owwooowwo','owwwwwwwo','owowwwowo','opwwpwwpo','owwwwwwwo','.ooooooo.'];
const CAT=['o.......o','oco...oco','occoooocco','occcccccco','ocoCCCcoco','opcccpccpo','occcoocco.','.oooooooo.'];
const CATF=['oo.....oo','oco...oco','occooocco','occccccco','ocoocooco','opccpccpo','occcccco.','.ooooooo.'];
const BEAR=['.oo...oo.','obboooobbo','obbbbbbbbo','obobbbbobo','obbmmmmbbo','opbmoombpo','.obmmmmbo.','..oooooo..'];
const BIRD=['...ooo...','..obbbo..','.obbbobyy','obbbbbbo.','owbbwwbo.','.owwwwo..','..oooo...','..y..y...'];
const FLY=['o.......o','oo.....oo','.oo.o.oo.','..ooooo..','....o....'];
const NOTE=['..nnn','..n.n','..n..','nnn..','nnn..'];
const BOLT=['...yy','..yy.','.yy..','yyyy.','..yy.','.yy..','yy...'];
const STAR=['...y...','..yyy..','yyyyyyy','.yyyyy.','.yy.yy.'];
const splat=(x,y,c)=>{disc(x,y,3,c);for(const [a,b] of [[-6,-1],[5,-3],[4,4],[-3,5],[1,-6]])R(c,x+a,y+b,2,2)};
const grid=(n,m,dx,dy,f)=>{for(let j=0;j<m;j++)for(let i=0;i<n;i++)f(i*dx+(j%2)*(dx>>1),j*dy,i,j)};
const curtainShape=(x,main,dark,light,tie)=>{for(const [a,dir] of [[15,1],[65,-1]]){for(let j=26;j<66;j++){const t=Math.abs(j-50),w=j<50?14-Math.round((j-26)/5):9+Math.round(t/4),px=dir>0?x+a-1:x+a+13-w;R(O,px-1,j,w+2,1);R(main,px,j,w,1);R(dark,px+3,j,2,1);R(light,px+w-3,j,2,1)}
  R(O,dir>0?x+a-2:x+a+2,49,12,5);R(tie,dir>0?x+a-1:x+a+3,50,10,3)}};
const rod=(x,c)=>{R(O,x+11,19,70,9);R(c,x+12,20,68,7)};
const table=(top,cloth,leg,front)=>{for(const lx of [90,144]){R(O,lx-1,164,8,15);R(leg,lx,164,6,14)}
 box(84,145,72,9,top);box(86,153,68,14,cloth);front&&front()};

window.THEMES={
siryu:{name:'시류',
 wall(){R('#e6dafa',0,0,240,200);grid(7,5,40,26,(x,y,i,j)=>{if((i+j)%2)spr(PAW,x+2,y+6,{p:'#c3aceb'});else spr(['.w...w.','.w...w.','.wwwww.','wwwwwww','w.www.w','wwwpwww','.wwwww.'],x,y+4,{w:'#f8f4ff',p:'#ff9ec0'})})},
 curtain(x){curtainShape(x,'#b79af0','#9a7cd8','#d5c2fa','#ffd36b');rod(x,'#a586e4');for(const a of [14,70]){spr(['o.....o','oo...oo','olooolo','ooooooo'],x+a,16,{o:O,l:'#ff9ec0'})}for(let i=0;i<6;i++)disc(x+19+i*11,28,3,'#cdb6f8')},
 decor(x){const frame=(fx,fy,art,C,bg)=>{box(fx,fy,23,23,'#fff');R(bg,fx+3,fy+3,17,17);spr(art,fx+7-1,fy+7,C)};
  R(O,x+84,70,74,4);R('#c9a6e8',x+85,71,72,2);
  frame(x+86,26,CATF,{o:O,c:'#ffc978',p:'#ff9ec0'},'#d9f2e8');frame(x+110,14,BUNNY,{o:O,w:'#fff',p:'#ff9ec0'},'#ffe0ea');frame(x+134,26,BEAR,{o:O,b:'#c99a6b',m:'#f4ddc0',p:'#ff9ec0'},'#dcebff');
  spr(BEAR,x+92,62,{o:O,b:'#f0c08a',m:'#fff0dc',p:'#ff9ec0'});spr(BUNNY,x+116,61,{o:O,w:'#fff',p:'#ff9ec0'});spr(CATF,x+140,63,{o:O,c:'#b9b4c8',p:'#ff9ec0'})},
 cab(x){R('#f3ecff',x,136,56,4);R(O,x,135,56,1);R('#c7b0f2',x,140,56,30);R(O,x,140,1,30);box(x+6,144,44,22,'#d9c8fa','#8e74c4');spr(['.o.o.','ooooo','o.o.o','.ooo.'],x+26,152,{o:'#7a5cb4'})},
 floor(x){for(let r=0;r<3;r++){R((x/20+r)%2?'#f7f0ff':'#d6c4f6',x,GROUND+r*10,20,10);if((x/20+r)%2&&r===1)spr(PAW,x+7,GROUND+r*10+2,{p:'#c3aceb'})}},
 table(){table('#fffaff','#c7aef4','#e8d8c0',()=>{for(let i=0;i<8;i++)disc(91+i*8,167,3,'#c7aef4');spr(BUNNY,115,155,{o:'#6a4c9c',w:'#fff',p:'#ff9ec0'})})}},

atsushi:{name:'아츠시',
 wall(){R('#2f2a36',0,0,240,200);for(let x=0;x<240;x+=20)R('#36303f',x,0,10,140);grid(7,4,40,30,(x,y,i,j)=>{if((i+j)%3===0)spr(BOLT,x+6,y+6,{y:'#ffd34f'});else if((i+j)%3===1)spr(NOTE,x+4,y+10,{n:'#ff5668'});else spr(STAR,x+8,y+14,{y:'#6a6280'})})},
 curtain(x){curtainShape(x,'#c8283c','#8e1426','#f0525e','#ffd34f');rod(x,'#1d1a22');for(let i=0;i<8;i++){R('#e8e8f0',x+15+i*8,22,3,3);R('#8a8a98',x+16+i*8,23,2,2)}},
 decor(x){
  box(x+88,8,66,22,'#17141c','#ff4fa0');g.fillStyle='#ffe45a';g.font='13px '+getComputedStyle(document.querySelector('h1')).fontFamily;g.textAlign='center';g.textBaseline='middle';g.fillText('ROCK!',x+121,20);
  /* electric guitar */
  const gx=x+100;R(O,gx-3,35,8,11);R('#1d1a22',gx-2,36,6,9);for(const d of [37,41]){R('#dfe3ea',gx-4,d,2,2);R('#dfe3ea',gx+4,d,2,2)}R(O,gx-2,45,6,32);R('#c98f5a',gx-1,45,4,32);for(let j=49;j<76;j+=5)R('#f0d8b0',gx-1,j,4,1);
  disc(gx-6,78,7,O);disc(gx+8,78,6,O);disc(gx+1,90,12,O);disc(gx-6,78,6,'#e8334a');disc(gx+8,78,5,'#e8334a');disc(gx+1,90,11,'#e8334a');disc(gx+1,89,6,'#fff4e8');R('#3a3440',gx-3,85,9,3);R('#3a3440',gx-3,92,9,3);R('#cfd4dc',gx,76,1,20);R('#cfd4dc',gx+2,76,1,20);R('#ffd34f',gx+8,94,3,3);
  /* poster */
  box(x+122,38,30,40,'#ffd34f');R('#e8334a',x+125,41,24,16);spr(STAR,x+130,43,{y:'#fff'},2);R(O,x+126,62,22,3);R(O,x+129,68,16,2);R(O,x+126,73,22,2);R('rgba(255,255,255,.75)',x+119,36,9,4);R('rgba(255,255,255,.75)',x+146,36,9,4)},
 cab(x){R('#9aa0ac',x,136,56,4);R(O,x,135,56,1);R('#26222d',x,140,56,30);box(x+4,143,48,25,'#332e3c','#0f0d13');for(let j=147;j<165;j+=3)for(let i=8;i<48;i+=3)R('#1d1a22',x+i,j,2,2);disc(x+28,156,8,'#0f0d13');disc(x+28,156,6,'#4a4456');disc(x+28,156,2,'#cfd4dc');for(const [a,b] of [[5,144],[49,144],[5,165],[49,165]])R('#cfd4dc',x+a,b,2,2)},
 floor(x){for(let r=0;r<3;r++){R((x/20+r)%2?'#f2f0f4':'#2a2630',x,GROUND+r*10,20,10)}R('#e8334a',x,GROUND+1,20,2)},
 table(){for(const lx of [88,142]){R(O,lx,170,12,9);R('#1d1a22',lx+1,171,10,7)}box(84,145,72,8,'#cfd4dc');R('#fff',86,146,68,2);box(86,152,68,20,'#26222d');for(const i of [90,94,98])disc(i+1,156,1,'#ffd34f');R('#e8334a',136,155,14,3);for(let j=161;j<170;j+=3)for(let i=90;i<152;i+=3)R('#55505f',i,j,2,2);box(108,158,24,12,'#e8334a');spr(BOLT,118,160,{y:'#ffe45a'})}},

mamoru:{name:'마모루',
 wall(){const sky=['#9fd2f7','#aedaf9','#bde3fb','#cbebfc','#d9f2fd'];sky.forEach((c,i)=>R(c,0,i*28,240,28));R('#d9f2fd',0,140,240,60);
  const cloud=(x,y)=>{disc(x+7,y+4,4,'#fff');disc(x+15,y+2,6,'#fff');disc(x+23,y+4,4,'#fff');R('#fff',x+4,y+5,22,4)};for(const [a,b] of [[78,4],[196,6],[-6,82],[92,88],[170,86],[40,4]])cloud(a,b);
  for(const [a,b] of [[86,30],[152,48],[200,84],[30,92],[148,6]])spr(FLY,a,b,{o:'#5a86b8'})},
 curtain(x){curtainShape(x,'#ffffff','#cfe6fb','#eef7ff','#ffd34f');rod(x,'#7fb8ea');for(const a of [18,32,46,60]){disc(x+a+6,24,3,'#fff')}spr(BIRD,x+39,10,{o:O,b:'#ffd34f',w:'#fff3b8',y:'#ff9a3c'})},
 decor(x){
  R(O,x+84,62,76,6);R('#a9744a',x+85,63,74,4);for(const [a,b] of [[88,55],[94,66],[150,56],[142,68]]){disc(x+a,b,4,'#4f8f55');disc(x+a,b-1,3,'#7fc877')}
  spr(BIRD,x+92,48,{o:O,b:'#6fa8ff',w:'#fff',y:'#ffb347'},2);spr(BIRD,x+134,50,{o:O,b:'#ff8fa8',w:'#fff',y:'#ffb347'},2);
  /* birdhouse */
  R(O,x+121,4,1,14);for(let j=0;j<13;j++){R(O,x+120-j-2,17+j,j*2+7,1);R('#ff7f6e',x+120-j-1,17+j,j*2+5,1)}box(x+110,29,24,26,'#ffe3b3');disc(x+121,39,6,O);disc(x+121,39,4,'#5a3a28');R('#a9744a',x+118,48,8,3);spr(['.o.o.','ooooo','.ooo.','..o..'],x+119,21,{o:'#fff'})},
 cab(x){R('#fffaf0',x,136,56,4);R(O,x,135,56,1);R('#bfe4f8',x,140,56,30);R(O,x,140,1,30);box(x+6,144,44,22,'#fdfeff','#6fa8d8');spr(['..ee..','.eeee.','eeeeee','eeeeee','.eeee.'],x+25,151,{e:'#ffd98a'})},
 floor(x){R('#8fd07a',x,GROUND,20,30);R('#a8dd90',x,GROUND,20,6);for(const [a,b] of [[2,9],[12,4],[7,22],[16,18]]){R('#6fb85c',x+a,GROUND+b,1,3);R('#6fb85c',x+a+2,GROUND+b+1,1,2)}const f=(x/20)%2?[10,14]:[4,17];spr(['.w.','wyw','.w.'],x+f[0],GROUND+f[1],{w:'#fff',y:'#ffd34f'})},
 table(){table('#e8c08a','#c99060','#a9744a',()=>{for(let i=90;i<150;i+=12){R('#a9744a',i,154,1,12)}R('#d8a874',88,154,64,2);for(const [dx,c] of [[113,'#dff4ff'],[120,'#fff6d8'],[127,'#ffe4ea']]){disc(dx,159,4,O);disc(dx,159,3,c);R('#fff',dx-1,157,1,1)}
  for(let j=0;j<8;j++){const w=15-((j*j)>>3);R(O,120-w-1,161+j,w*2+3,1);R(j%2?'#c9904e':'#a9713a',120-w,161+j,w*2+1,1)}R('#e8c080',107,163,9,1);R('#e8c080',122,165,11,1);R('#6fbf73',105,160,4,2)})}},

art:{name:'아트',
 wall(){R('#f7efe0',0,0,240,200);for(let y=0;y<140;y+=14)for(let x=(y%28)?0:12;x<240;x+=24)R('#efe4d0',x,y,8,1);for(const [a,b,c] of [[90,8,'#ff6b81'],[158,96,'#5aa8ff'],[10,92,'#ffcc3f'],[222,6,'#6fc98a'],[78,86,'#a98be8'],[232,88,'#ff8f4f'],[44,6,'#5aa8ff']])splat(a,b,c)},
 curtain(x){curtainShape(x,'#8a9a7a','#6d7c60','#aab99a','#e0a35a');rod(x,'#a9744a');for(const [a,b,c] of [[18,34,'#ff6b81'],[22,60,'#ffcc3f'],[70,40,'#5aa8ff'],[68,58,'#fff']]){R(c,x+a,b,3,3);R(c,x+a+3,b+2,1,2)}},
 decor(x){
  const paint=(fx,fy,w,h,f)=>{box(fx,fy,w,h,'#d89a52');R(O,fx+3,fy+3,w-6,h-6);g.save();g.beginPath();g.rect(fx+4,fy+4,w-8,h-8);g.clip();f(fx+4,fy+4,w-8,h-8);g.restore()};
  paint(x+84,10,44,32,(a,b,w,h)=>{R('#aee0ff',a,b,w,h);disc(a+28,b+7,4,'#ffd34f');disc(a+8,b+h+3,13,'#5fae68');disc(a+27,b+h+5,12,'#7fc877');});
  paint(x+131,18,26,32,(a,b,w,h)=>{R('#ffe0ea',a,b,w,h);disc(a+9,b+9,5,'#ff6b81');disc(a+9,b+9,2,'#ffd34f');R('#5fae68',a+9,b+15,2,9);R('#5fae68',a+11,b+17,4,2)});
  /* easel */
  for(let j=0;j<60;j++){R('#8a5a30',x+112-j/5,48+j+0,3,1);R('#8a5a30',x+128+j/5,48+j,3,1)}box(x+106,54,32,34,'#fffdf6');disc(x+116,66,5,'#ff6b81');disc(x+127,70,6,'#5aa8ff');disc(x+119,77,5,'#ffcc3f');box(x+103,87,38,5,'#a9744a');R(O,x+121,44,3,10)},
 cab(x){R('#d8a46a',x,136,56,4);R(O,x,135,56,1);R('#b98550',x,140,56,30);R(O,x,140,1,30);['#ff6b81','#ffcc3f','#5aa8ff'].forEach((c,i)=>{box(x+4+i*17,144,15,22,'#e8c08a','#7a4c28');R(c,x+7+i*17,148,9,6);R('#7a4c28',x+9+i*17,158,5,2)})},
 floor(x){for(let r=0;r<3;r++){R(r%2?'#d9a86c':'#cf9a5e',x,GROUND+r*10,20,10);R('#a9744a',x,GROUND+r*10+9,20,1);R('#a9744a',x+(r*7+3)%20,GROUND+r*10,1,10)}const c=['#ff6b81','#5aa8ff','#ffcc3f','#6fc98a'][(x/20)%4];R(c,x+6,GROUND+13+(x/20)%3*4,4,3);R(c,x+11,GROUND+15+(x/20)%3*4,2,2)},
 table(){table('#d8a46a','#fbf6ea','#a9744a',()=>{for(const [a,b,c] of [[92,158,'#ff6b81'],[145,162,'#5aa8ff'],[102,164,'#ffcc3f']])splat(a,b,c);disc(121,160,9,O);disc(121,160,8,'#e8c08a');disc(125,163,2,'#fbf6ea');for(const [a,b,c] of [[116,156,'#ff6b81'],[121,155,'#ffcc3f'],[126,156,'#5aa8ff'],[115,162,'#6fc98a']])disc(a,b,1,c);R('#7a4c28',130,163,14,2);R('#ff6b81',142,162,5,4)})}},

yuta:{name:'유타',
 wall(){R('#ffe3ec',0,0,240,200);for(let x=0;x<240;x+=16)R('#ffd6e3',x,0,8,140);grid(7,5,38,26,(x,y,i,j)=>spr(HEART,x+2,y+6,{h:(i+j)%2?'#ff9ab8':'#fff'}))},
 curtain(x){curtainShape(x,'#ffb3cb','#f58cae','#ffd3e2','#ff4f7b');rod(x,'#ff8fb0');for(let i=0;i<7;i++)disc(x+17+i*10,27,4,'#fff');for(const a of [15,65])spr(HEART,x+a+3,47,{h:'#ff4f7b'})},
 decor(x){
  /* a great big heart frame with Airi in it */
  const heartFill=(cx,cy,s,c)=>{for(let j=-s;j<=s*1.2;j++)for(let i=-s*1.35;i<=s*1.35;i++){const u=i/s,v=-j/s+.15,q=(u*u+v*v-1)**3-u*u*v*v*v;if(q<=0)R(c,Math.round(cx+i),Math.round(cy+j),1,1)}};
  heartFill(x+121,38,28,O);heartFill(x+121,38,26,'#ff5f8a');heartFill(x+121,38,21,'#fff');heartFill(x+121,38,18,'#ffe9f0');
  const m=img.airi;m&&m.width&&g.drawImage(m,Math.round(x+121-18),18,36,36);
  box(x+83,72,76,17,'#fff','#ff5f8a');g.fillStyle='#ff3d70';g.font='10px '+getComputedStyle(document.querySelector('h1')).fontFamily;g.textAlign='center';g.textBaseline='middle';g.fillText('아이리 사랑해',x+121,81);
  for(const [a,b] of [[86,12],[150,10],[84,56],[152,58]])spr(HEART,x+a,b,{h:'#ff5f8a'})},
 cab(x){R('#fff',x,136,56,4);R(O,x,135,56,1);R('#ffc2d6',x,140,56,30);R(O,x,140,1,30);box(x+6,144,44,22,'#ffdbe7','#e86a92');spr(HEART,x+25,151,{h:'#ff4f7b'})},
 floor(x){for(let r=0;r<3;r++){const p=(x/20+r)%2;R(p?'#fff5f8':'#ffbdd2',x,GROUND+r*10,20,10);if(p)spr(HEART,x+7,GROUND+r*10+2,{h:'#ff9ab8'})}},
 table(){table('#fff','#ffb3cb','#f4e0e6',()=>{for(let i=0;i<9;i++)disc(90+i*8,167,4,'#fff');spr(HEART,110,154,{h:'#ff4f7b'},3)})}}};

const base=window.__bg||(window.__bg=bg), bt=window.__bt||(window.__bt=tasteDraw);
window.__theme=null;
bg=()=>{const T=THEMES[window.__theme];if(!T)return base();T.wall();
 loop(0,150,.3,x=>{R(O,x+18,24,56,46);R('#bfe8ff',x+21,27,50,40);R('#fff',x+28,36,14,5);R('#fff',x+32,33,7,4);R(O,x+45,27,2,40);T.curtain(x)});
 T.decor(0);
 loop(0,16,.6,x=>{R('#fffaf6',x,108,15,15);R('#fffaf6',x,124,15,15)});
 loop(0,56,.6,x=>T.cab(x));
 loop(0,20,1,x=>T.floor(x-(x%20)));
 R(O,0,GROUND,240,2)};
tasteDraw=put=>bt((k,x,y,s)=>window.__theme&&k==='table'?THEMES[window.__theme].table():put(k,x,y,s));
})();

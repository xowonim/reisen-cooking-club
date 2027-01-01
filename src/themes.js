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

const blob=(x0,y0,w,h,f,o=O)=>{const P=new Map();for(let y=0;y<h;y++)for(let x=0;x<w;x++){const c=f(x,y);if(c)P.set(x+','+y,c)}
 if(o)for(const k of P.keys()){const [x,y]=k.split(',').map(Number);for(const [a,b] of [[1,0],[-1,0],[0,1],[0,-1]])if(!P.has((x+a)+','+(y+b)))R(o,x0+x+a,y0+y+b,1,1)}
 for(const [k,c] of P){const [x,y]=k.split(',').map(Number);R(c,x0+x,y0+y,1,1)}};
const el=(x,y,cx,cy,rx,ry)=>((x-cx)/rx)**2+((y-cy)/ry)**2<=1;
const tc=new Map();const text=(s,x,y,px,c,base)=>{const key=s+px+c+(base?'b':'');let m=tc.get(key);
 if(!m){m=document.createElement('canvas');const f=px+'px '+getComputedStyle(base?document.body:document.querySelector('h1')).fontFamily;let q=m.getContext('2d');q.font=f;m.width=Math.ceil(q.measureText(s).width)+4;m.height=px+6;q=m.getContext('2d');q.font=f;q.fillStyle=c;q.textBaseline='middle';q.fillText(s,2,m.height/2);
  const d=q.getImageData(0,0,m.width,m.height);for(let k=3;k<d.data.length;k+=4)d.data[k]=d.data[k]>(base?90:100)?255:0;q.putImageData(d,0,0);tc.set(key,m)}
 g.drawImage(m,Math.round(x-m.width/2),Math.round(y-m.height/2))};
// hung crooked without blur (RotSprite): draw straight, enlarge 8x keeping the pixel edges, turn, then pick one pixel
// from the middle of every cell, so no colours get mixed
const rc=new Map();
const scale2x=([p,w,h])=>{const o=new Uint32Array(w*h*4),at=(x,y)=>x<0||y<0||x>=w||y>=h?0:p[y*w+x];
 for(let y=0;y<h;y++)for(let x=0;x<w;x++){const e=at(x,y),b=at(x,y-1),d=at(x-1,y),f=at(x+1,y),n=at(x,y+1),i=y*2*w*2+x*2,edge=b!==n&&d!==f;
  o[i]=edge&&d===b?d:e;o[i+1]=edge&&b===f?f:e;o[i+w*2]=edge&&d===n?d:e;o[i+w*2+1]=edge&&n===f?f:e}
 return[o,w*2,h*2]};
const crooked=(key,cx,cy,ang,draw)=>{let m=rc.get(key);
 if(!m){const W=80,H=64,keep=g.getImageData(0,0,W,H);g.save();g.setTransform(1,0,0,1,0,0);g.clearRect(0,0,W,H);g.translate(W/2,H/2);draw();g.restore();
  let big=[new Uint32Array(g.getImageData(0,0,W,H).data.buffer),W,H];g.putImageData(keep,0,0);for(let k=0;k<3;k++)big=scale2x(big);
  m=document.createElement('canvas');m.width=W;m.height=H;const q=m.getContext('2d'),out=q.createImageData(W,H),px=new Uint32Array(out.data.buffer),C=Math.cos(ang),S=Math.sin(ang);
  for(let y=0;y<H;y++)for(let x=0;x<W;x++){const dx=x+.5-W/2,dy=y+.5-H/2,u=Math.floor((dx*C+dy*S+W/2)*8),v=Math.floor((-dx*S+dy*C+H/2)*8);
   if(u>=0&&v>=0&&u<big[1]&&v<big[2])px[y*W+x]=big[0][v*big[1]+u]}
  q.putImageData(out,0,0);rc.set(key,m)}
 g.drawImage(m,Math.round(cx)-40,cy-32)};
// round animal faces
const face=(x,y,kind)=>{const C={cat:['#ffc978','#ff9ec0'],bunny:['#ffffff','#ffb3cb'],bear:['#c99a6b','#f4ddc0'],gray:['#c4c0d4','#ff9ec0']}[kind];
 blob(x,y,17,17,(i,j)=>{const head=el(i,j,8,10.5,8,6.4);
  const ear=kind==='bunny'?el(i,j,4.5,3.5,2.2,4.6)||el(i,j,11.5,3.5,2.2,4.6):kind==='bear'?el(i,j,2.8,5,3,3)||el(i,j,13.2,5,3,3):(j>=2&&j<=8&&(Math.abs(i-3)<=(j-2)*.6||Math.abs(i-13)<=(j-2)*.6));
  return head||ear?C[0]:null});
 if(kind==='bunny'){R(C[1],x+4,y+2,1,4);R(C[1],x+12,y+2,1,4)}else if(kind==='bear'){R(C[1],x+2,y+4,2,2);R(C[1],x+13,y+4,2,2);disc(x+8,y+13,3,C[1])}else{R(C[1],x+3,y+5,1,2);R(C[1],x+13,y+5,1,2)}
 R(O,x+4,y+9,2,2);R(O,x+11,y+9,2,2);R('#fff',x+4,y+9,1,1);R('#fff',x+11,y+9,1,1);R(O,x+7,y+12,3,1);R(O,x+8,y+13,1,1);R('#ff9ec0',x+2,y+12,2,1);R('#ff9ec0',x+13,y+12,2,1)};

const REISEN={name:'기본',
 wall(){R('#fff1ad',0,0,240,200);for(let x=0;x<240;x+=24){R('#fff6c9',x,0,12,120);heart(x+16,8,'#ffd873')}},
 curtain(x){R('#ff9db5',x+15,22,12,34);R('#ff9db5',x+65,22,12,34);R('#ff7f9f',x+15,20,62,6)},
 decor(x){R('#c98f6a',x+90,58,52,4);[['#a9e3cf',94],['#ffd36b',110],['#cdb6f2',126]].forEach(([c,p])=>{R(O,x+p-1,43,12,15);R(c,x+p,47,10,11);R('#fffaf6',x+p+2,50,6,4);R('#ff7f9f',x+p,44,10,3)})},
 cab(x){R('#c98f6a',x,136,56,4);R('#a9e3cf',x,140,56,30);R(O,x,140,1,30);R('#8fd0ba',x+6,145,44,20);R('#fffaf6',x+25,147,6,3)},
 floor(x){for(let r=0;r<3;r++)R((x/20+r)%2?'#fff0d9':'#ffb9c9',x,GROUND+r*10,20,10)},
 table(){put_('table',84,138)}};
const put_=(k,x,y)=>{const m=img[k];if(m.complete&&m.width)g.drawImage(m,x,y)};
window.clearThemeText=()=>(tc.clear(),rc.clear());
window.THEMES={
school:{name:'낡은 교실',
 wall(){R('#ece3c8',0,0,240,200);R('#9fc2a6',0,110,240,40);R('#7a9e82',0,108,240,3);for(const [a,b] of [[8,8],[206,100],[96,100],[160,2]]){R('#d8ccaa',a,b,9,2);R('#d8ccaa',a+3,b+2,4,3)}},
 curtain(x){R(O,x+12,20,68,3);for(const [a,w] of [[13,17],[66,13]]){box(x+a,22,w,45,'#d9c48e','#8a7448');for(let i=4;i<w-2;i+=5)R('#bda66e',x+a+i,24,2,41);R('#a89058',x+a+2,48,w-4,2)}},
 decor(x){box(x+80,26,82,50,'#a9774a');R('#35604c',x+83,29,76,42);text('떠든 사람',x+115,39,15,'#eef4ee',true);text('레이센',x+109,57,15,'#eef4ee',true);R('#eef4ee',x+91,66,36,1);
  disc(x+148,58,6,'#eef4ee');disc(x+148,58,5,'#35604c');R('#eef4ee',x+145,56,2,1);R('#eef4ee',x+150,56,2,1);R('#eef4ee',x+146,61,5,1);R('#fff',x+90,69,8,2);R('#ffd34f',x+101,69,6,2);R(O,x+85,72,72,2);
  disc(x+121,14,10,O);disc(x+121,14,9,'#fff');R(O,x+121,8,1,7);R(O,x+121,14,5,1)},
 cab(x){R('#c8ccd2',x,136,56,4);R(O,x,135,56,1);R('#9aa2ac',x,140,56,30);for(const a of [0,28]){R(O,x+a,140,1,30);for(let j=0;j<3;j++)R('#6e7680',x+a+9,144+j*3,10,1);R('#4a525c',x+a+22,157,2,5)}},
 floor(x){for(let r=0;r<3;r++)for(let k=0;k<2;k++){const d=((x/20)+r+k)%2;R(d?'#b98a58':'#a87a4a',x+k*10,GROUND+r*10,10,10);for(let i=2;i<10;i+=3)d?R('#9a6c40',x+k*10+i,GROUND+r*10,1,10):R('#946638',x+k*10,GROUND+r*10+i,10,1)}},
 table(){for(const lx of [89,148]){R(O,lx-1,154,5,25);R('#8a929c',lx,154,3,24)}R(O,92,168,56,3);R('#8a929c',92,169,56,1);box(84,145,72,9,'#d8aa6c');R('#b98550',92,149,20,1);R('#b98550',128,148,12,1);box(94,154,52,8,'#a9774a')}},
ramen:{name:'라멘 가게',
 wall(){R('#d9a86c',0,0,240,200);for(let x=0;x<240;x+=16){R('#c08f55',x,0,1,140);R('#e6bb82',x+1,0,1,140)}R('#3a2418',0,112,240,8);R('#5a3a28',0,113,240,2)},
 curtain(x){R(O,x+11,19,70,4);R('#8a5e3a',x+12,20,68,2);for(let i=0;i<4;i++){const a=x+13+i*16,h=23;box(a,22,17,h,'#c8332c','#7a1a16');R('#e0564c',a+2,24,2,h-5)}
  ['라','멘','라','멘'].forEach((c,i)=>text(c,x+21+i*16,33,14,'#fff4e0',true))},
 decor(x){
  /* menu boards */
  [['쇼유',84],['미소',121]].forEach(([s,a])=>{box(x+a,6,36,20,'#f4ead0','#5a3a28');text(s,x+a+18,16,15,'#3a2418',true)});
  /* a red paper lantern */
  for(const a of [100,142]){R(O,x+a,28,1,8);box(x+a-6,35,13,4,'#2a2420');disc(x+a,52,13,O);disc(x+a,52,12,'#e0473c');for(const d of [-7,0,7])R('#b83028',x+a+d,43,1,19);box(x+a-6,63,13,4,'#2a2420')}
  /* a big bowl poster */
  box(x+103,68,36,30,'#fff4d8','#c8332c');for(const a of [115,121,127])R('#c9c0b0',x+a,72,1,5);for(let j=0;j<11;j++){const w=14-((j*j)>>3);R(O,x+121-w-1,82+j,w*2+3,1);R('#c8332c',x+121-w,82+j,w*2+1,1)}R(O,x+106,79,31,4);R('#f4d06a',x+107,80,29,2);disc(x+114,80,2,'#fff');R('#ff9a30',x+114,80,1,1);R('#5aa85a',x+128,79,5,2)},
 cab(x){R('#c99060',x,136,56,4);R(O,x,135,56,1);R('#5a3a28',x,140,56,30);for(let i=4;i<56;i+=8){R('#7a5238',x+i,140,3,30)}R('#3a2418',x,163,56,2)},
 floor(x){for(let r=0;r<3;r++){R((x/20+r)%2?'#8c8884':'#7c7874',x,GROUND+r*10,20,10);R('#66625e',x,GROUND+r*10+9,20,1)}},
 table(){for(const a of [92,143]){R(O,a-1,154,7,25);R('#3a3a40',a,154,5,24);R('#8a8a92',a+1,154,1,23)}box(84,145,72,11,'#c8332c','#7a1a16');R('#e0564c',86,147,68,2);
  box(143,133,10,13,'#f4f0e8');for(const a of [145,148,150])R('#c99060',a,126,1,8);R(O,88,134,5,12);R('#8a2a1a',89,137,3,8);R('#e8c050',89,135,3,2)}},
konbini:{name:'편의점',
 wall(){R('#eef2f4',0,0,240,200);for(let x=0;x<240;x+=30)R('#dbe3e8',x,0,1,140);R('#3aa86a',0,112,240,6);R('#ffffff',0,118,240,2);R('#4a90d8',0,120,240,6)},
 curtain(x){R(O,x+13,19,66,3);R('#c9d2d8',x+14,20,64,1);for(let j=22;j<40;j+=4){R('#f8fafc',x+15,j,62,3);R('#b8c4cc',x+15,j+3,62,1)}R('#8a98a2',x+72,22,1,30);disc(x+72,54,2,'#8a98a2')},
 decor(x){
  box(x+81,2,80,21,'#fff','#2a6a9a');R('#3aa86a',x+83,4,76,3);text('24시 편의점',x+121,15,14,'#2a6a9a',true);
  for(const y of [42,62,82]){R(O,x+82,y,79,4);R('#c9d2d8',x+83,y+1,77,2)}
  const C=['#e8505f','#4a90d8','#ffb028','#5aa85a','#a878d8','#ff8fb0'];
  for(let k=0;k<6;k++){const a=x+85+k*13;box(a,27,9,15,C[k]);R('#fff',a+2,32,5,4);box(a,50,10,12,C[(k+2)%6]);R('#f4ead0',a+1,50,8,3);R('#fff',a+3,66,4,3);box(a+1,68,8,14,C[(k+4)%6]);R('#fff',a+2,73,6,3)}},
 cab(x){R('#f8fafc',x,136,56,4);R(O,x,135,56,1);R('#c9d2d8',x,140,56,30);R(O,x,140,1,30);box(x+4,143,48,23,'#bfe4ee','#6a7a86');R('#fff',x+8,146,2,14);for(let k=0;k<5;k++){const c=['#e8505f','#ffb028','#5aa85a'][k%3];R(c,x+13+k*8,151,5,12);R('#fff',x+14+k*8,149,3,2)}},
 floor(x){R((x/20)%2?'#e4e8ea':'#d2d8dc',x,GROUND,20,30);R('#c0c8cc',x,GROUND+15,20,1);R('#fff',x+4,GROUND+4,5,1)},
 table(){for(const a of [90,147]){R(O,a-1,154,5,25);R('#f4f4f0',a,154,3,24)}R(O,93,168,54,3);R('#d8d8d2',93,169,54,1);box(84,145,72,9,'#fafaf6','#8a98a2');
  box(96,156,20,14,'#e8505f');R('#fff',99,160,14,4);box(122,159,22,11,'#ffb028');R('#fff',126,162,14,3);box(146,135,8,11,'#f4ead0');R('#e8505f',147,139,6,3)}},
box:{name:'골판지',
 wall(){R('#c9a26c',0,0,240,200);for(let x=0;x<240;x+=6)R('#bd955f',x,0,2,140);for(const y of [70,116]){R('#a57e4c',0,y,240,1);R('#dcb985',0,y+1,240,1)}
  const tape=(x,y,w,h)=>{R('#ead9a8',x,y,w,h);for(let j=0;j<h;j+=2){R('#c9a26c',x,y+j,1,1);R('#c9a26c',x+w-1,y+j+1,1,1)}};tape(2,4,22,7);tape(212,108,26,7);tape(76,106,8,20);tape(166,2,9,22);
  for(const [x,y] of [[6,108],[216,6]]){R('#7a5a34',x+5,y,2,12);R('#7a5a34',x+14,y,2,12);for(const a of [5,14]){R('#7a5a34',x+a-2,y+2,6,1);R('#7a5a34',x+a-1,y+1,4,1)}}},
 curtain(x){R('#7a5a34',x+13,21,66,2);
  /* left: an old newspaper, right: a towel that is too short */
  box(x+14,22,15,42,'#e8e4da','#8a857a');for(let j=27;j<60;j+=4)R('#aaa49a',x+17,j,9,1);R('#6a655c',x+17,24,8,2);
  box(x+63,22,16,27,'#9fc7c0','#5f8a84');R('#fff',x+64,40,14,2);R('#fff',x+64,44,14,1);for(let a=65;a<78;a+=3)R('#5f8a84',x+a,49,1,3);
  for(const a of [17,27,66,75]){R(O,x+a,19,3,6);R('#d9a35a',x+a+1,20,1,4)}},
 decor(x){
  /* a crayon drawing, hung crooked */
  crooked('paper',x+108,44,-.1,()=>{box(-22,-20,44,36,'#fffdf4');disc(10,-9,4,'#ffb028');for(const [a,b] of [[-6,0],[6,0],[0,-6],[0,6]])R('#ffb028',10+a,-9+b,2,1);
  R('#e85a4a',-15,-1,14,1);for(let k=0;k<7;k++){R('#e85a4a',-15+k,-1-k,1,1);R('#e85a4a',-2-k,-1-k,1,1)}R('#4a7ad8',-14,0,1,10);R('#4a7ad8',-3,0,1,10);R('#4a7ad8',-14,10,12,1);R('#5aa85a',-20,12,40,1);R('#ead9a8',-7,-24,14,7)});
  /* sign */
  crooked('sign',x+132,76,.08,()=>{box(-30,-12,60,24,'#dcb985','#7a5a34');});
  // the letters are stamped on afterwards, whole, each a step lower than the last
  ['요','리','부'].forEach((c,i)=>text(c,x+132+(i-1)*17,76+i*2-1,14,'#4a2e26'));
  /* a clock that lost a hand */
  disc(x+146,22,11,O);disc(x+146,22,10,'#eee8da');R(O,x+146,15,1,8);R('#9a9488',x+139,22,1,1);R('#9a9488',x+153,22,1,1);R('#9a9488',x+146,30,1,1);R('#8a857a',x+141,16,1,4);R('#8a857a',x+142,20,3,1)},
 cab(x){R('#dcb985',x,136,56,4);R(O,x,135,56,1);R('#b08850',x,140,56,30);R(O,x,140,1,30);R('#8c6a3a',x+28,140,1,30);R('#ead9a8',x+10,140,8,12);R('#ead9a8',x+38,150,14,5);box(x+4,150,20,7,'#7a5a34','#5f4526')},
 floor(x){R('#d8d3c6',x,GROUND,20,30);R('#b6b0a2',x+19,GROUND,1,30);for(let j=4;j<28;j+=5)R('#aaa496',x+3,GROUND+j,12+(j%3),1);if((x/20)%3===0)R('#6a655c',x+3,GROUND+2,10,3)},
 table(){box(90,152,28,27,'#c9a26c');box(122,152,28,27,'#bd955f');for(const a of [101,133])R('#ead9a8',a,153,6,9);box(84,145,72,9,'#dcb985');for(let i=88;i<152;i+=5)R('#bd955f',i,149,2,2);text('깨짐',136,171,14,'#a8322a')}},
siryu:{name:'시류',
 wall(){R('#e6dafa',0,0,240,200);
  // tiny outline-free faces, well spaced
  const A={bunny:['.ff...ff.','.ff...ff.','.ff...ff.','.fffffff.','fffffffff','ffefffeff','fpfffffpf','.fffffff.'],
   cat:['f.......f','ff.....ff','fffffffff','fffffffff','ffefffeff','fpfffffpf','.fffffff.'],
   bear:['.ff...ff.','ffffffffff','.fffffff.','fffffffff','ffefffeff','fpfffffpf','.fffffff.']};
  const K=['bunny','cat','bear'],C={bunny:'#ffffff',cat:'#fff0d4',bear:'#f0dcc8'};
  grid(6,6,40,23,(x,y,i,j)=>{const k=K[(i+j)%3];spr(A[k],x+4,y+5,{f:C[k],e:'#6a5490',p:'#ffabc8'});R('#cdb8f0',x+23,y+17,2,2)})},
 curtain(x){curtainShape(x,'#b79af0','#9a7cd8','#d5c2fa','#ffd36b');rod(x,'#a586e4');for(const a of [14,70]){spr(['o.....o','oo...oo','olooolo','ooooooo'],x+a,16,{o:O,l:'#ff9ec0'})}for(let i=0;i<6;i++)disc(x+19+i*11,28,3,'#cdb6f8')},
 decor(x){
  /* paw print garland */
   const sag=i=>Math.round(6+Math.sin((i/80)*Math.PI)*12);for(let i=0;i<81;i++)R(O,x+82+i,sag(i),1,1);
   ['#ff9ec0','#fff0b8','#b79af0','#c9e9ff','#ff9ec0'].forEach((c,n)=>{const i=2+n*16,y=sag(i+7)+1;blob(x+82+i,y,15,19,(u,v)=>Math.abs(u-7)<=7-v*.4?c:null);spr(['.p.p.','p...p','.....','.ppp.','ppppp'],x+87+i,y+4,{p:n%2?'#c99a6b':'#ffffff'})});
  /* plush shelf */
  box(x+84,86,76,6,'#c9a6e8');for(const a of [90,148]){R(O,x+a,92,6,6);R('#c9a6e8',x+a+1,92,4,5)}
  /* sitting plushies */
   for(const [a,k] of [[86,'bear'],[113,'bunny'],[140,'cat']]){const [c,l]={bear:['#d6a878','#f6e2c6'],bunny:['#ffffff','#ffd6e4'],cat:['#ffd08a','#fff1d6']}[k],X=x+a;
    const ears=(i,j)=>k==='bunny'?el(i,j,4.5,3.5,2,4.5)||el(i,j,11.5,3.5,2,4.5):k==='bear'?el(i,j,3,6,2.8,2.8)||el(i,j,13,6,2.8,2.8):j>=3&&j<=9&&(Math.abs(i-3)<=(j-3)*.7||Math.abs(i-13)<=(j-3)*.7);
    const inner=(i,j)=>k==='bunny'&&(el(i,j,4.5,3.5,.8,3)||el(i,j,11.5,3.5,.8,3));
     blob(X+3,78,11,8,(i,j)=>el(i,j,5,3,4.5,4.5)?(el(i,j,5,4,2,2)?l:c):null);
     blob(X,64,17,17,(i,j)=>el(i,j,8,10.5,8,6)||ears(i,j)?(inner(i,j)?'#ffb3cb':c):null);
     for(const e of [5,10])R(O,X+e,73,2,2);R('#ff9ec0',X+2,76,2,1);R('#ff9ec0',X+13,76,2,1);R(O,X+8,76,1,1);
     for(const e of [2,11]){R(O,X+e,83,4,3);R(l,X+e+1,84,2,1)}}
  spr(HEART,x+86,44,{h:'#ff9ec0'});spr(STAR,x+148,40,{y:'#ffd34f'})},
 cab(x){R('#f3ecff',x,136,56,4);R(O,x,135,56,1);R('#c7b0f2',x,140,56,30);R(O,x,140,1,30);box(x+6,144,44,22,'#d9c8fa','#8e74c4');spr(['.o.o.','ooooo','o.o.o','.ooo.'],x+26,152,{o:'#7a5cb4'})},
 floor(x){for(let r=0;r<3;r++){R((x/20+r)%2?'#f7f0ff':'#d6c4f6',x,GROUND+r*10,20,10);if((x/20+r)%2&&r===1)spr(PAW,x+7,GROUND+r*10+2,{p:'#c3aceb'})}},
 table(){table('#fffaff','#c7aef4','#e8d8c0',()=>{for(let i=0;i<8;i++)disc(91+i*8,167,3,'#c7aef4');spr(BUNNY,115,155,{o:'#6a4c9c',w:'#fff',p:'#ff9ec0'})})}},

atsushi:{name:'아츠시',
 wall(){R('#2f2a36',0,0,240,200);for(let x=0;x<240;x+=20)R('#36303f',x,0,10,140);grid(7,5,40,27,(x,y,i,j)=>{if((i+j)%3===0)spr(BOLT,x+6,y+6,{y:'#ffd34f'});else if((i+j)%3===1)spr(NOTE,x+4,y+10,{n:'#ff5668'});else spr(STAR,x+8,y+14,{y:'#6a6280'})})},
 curtain(x){curtainShape(x,'#c8283c','#8e1426','#f0525e','#ffd34f');rod(x,'#1d1a22');for(let i=0;i<8;i++){R('#e8e8f0',x+15+i*8,22,3,3);R('#8a8a98',x+16+i*8,23,2,2)}},
 decor(x){
  box(x+86,3,70,37,'#17141c','#ff4fa0');R('#ff9ccb',x+89,6,64,1);R('#ff9ccb',x+89,36,64,1);text('ROCK AND',x+121,15,14,'#ffe45a');text('ROLL!',x+121,29,14,'#5ae0ff');
  /* electric guitar, hung at a slant */
  const an=-.78,ca=Math.cos(an),sa=Math.sin(an);
  blob(x+84,40,78,72,(i,j)=>{const dx=i-35,dy=j-42,u=(dx*ca+dy*sa)/1.16,v=(-dx*sa+dy*ca)/1.16;
   const body=el(u,v,-10,0,13,14.5)||el(u,v,4,0,9,10.5),horn=el(u,v,8,-10,9,4)||el(u,v,6,9.5,7,3.6),cut=el(u,v,16,-2,8,6.5)||el(u,v,16,3,8,5);
   if(u>8&&u<34&&Math.abs(v)<=2.6)return Math.abs(v)<.6?'#e8e8f0':((u|0)%4===0?'#fff0d0':'#7a4c28');
   if(u>=34&&u<43&&v>-5&&v<3.5)return (v<-2.5&&(u|0)%3===0)?'#e8e8f0':'#1d1a22';
   if((body||horn)&&!cut){if(el(u,v,-5,1,9,8)){if(Math.abs(u+1)<1.6&&Math.abs(v)<5||Math.abs(u+8)<1.6&&Math.abs(v)<5)return '#2a2630';if(Math.abs(u+14)<1.5&&Math.abs(v)<4)return '#cfd4dc';return Math.abs(v)<.6?'#cfd4dc':'#fff4e8'}
     if(el(u,v,-13,9,1.8,1.8)||el(u,v,-18,6,1.8,1.8))return '#ffd34f';return v<-9||u<-19?'#ff6472':'#d8263c'}
   return null});
  spr(NOTE,x+90,46,{n:'#5ae0ff'});spr(NOTE,x+150,86,{n:'#ff5668'});spr(BOLT,x+86,88,{y:'#ffd34f'});spr(STAR,x+150,48,{y:'#ffd34f'})},
 cab(x){R('#9aa0ac',x,136,56,4);R(O,x,135,56,1);R('#26222d',x,140,56,30);box(x+4,143,48,25,'#332e3c','#0f0d13');for(let j=147;j<165;j+=3)for(let i=8;i<48;i+=3)R('#1d1a22',x+i,j,2,2);disc(x+28,156,8,'#0f0d13');disc(x+28,156,6,'#4a4456');disc(x+28,156,2,'#cfd4dc');for(const [a,b] of [[5,144],[49,144],[5,165],[49,165]])R('#cfd4dc',x+a,b,2,2)},
 floor(x){for(let r=0;r<3;r++){R((x/20+r)%2?'#f2f0f4':'#2a2630',x,GROUND+r*10,20,10)}R('#e8334a',x,GROUND+1,20,2)},
 table(){for(const lx of [88,142]){R(O,lx,170,12,9);R('#1d1a22',lx+1,171,10,7)}box(84,145,72,8,'#cfd4dc');R('#fff',86,146,68,2);box(86,152,68,20,'#26222d');for(const i of [90,94,98])disc(i+1,156,1,'#ffd34f');R('#e8334a',136,155,14,3);for(let j=161;j<170;j+=3)for(let i=90;i<152;i+=3)R('#55505f',i,j,2,2);box(108,158,24,12,'#e8334a');spr(BOLT,118,160,{y:'#ffe45a'})}},

mamoru:{name:'마모루',
 wall(){const sky=['#9fd2f7','#aedaf9','#bde3fb','#cbebfc','#d9f2fd'];sky.forEach((c,i)=>R(c,0,i*28,240,28));R('#d9f2fd',0,140,240,60);
  const cloud=(x,y)=>{disc(x+7,y+4,4,'#fff');disc(x+15,y+2,6,'#fff');disc(x+23,y+4,4,'#fff');R('#fff',x+4,y+5,22,4)};for(const [a,b] of [[78,4],[196,6],[-6,82],[92,88],[170,86],[40,4],[14,110],[66,122],[138,108],[204,118]])cloud(a,b);
  },
 curtain(x){curtainShape(x,'#ffffff','#cfe6fb','#eef7ff','#ffd34f');rod(x,'#7fb8ea');for(const a of [18,32,46,60]){disc(x+a+6,24,3,'#fff')}},
 decor(x){
  R(O,x+84,62,76,6);R('#a9744a',x+85,63,74,4);for(const [a,b] of [[88,55],[94,66],[150,56],[142,68]]){disc(x+a,b,4,'#4f8f55');disc(x+a,b-1,3,'#7fc877')}
  const chick=(bx,by,brown,flip)=>{const main=brown?'#a97850':'#ffffff',wing=brown?'#7c5232':'#d8e3f2',X=i=>bx+(flip?15-i:i),F=(c,i,j,w,h)=>R(c,flip?bx+16-i-w:bx+i,by+j,w,h);
   blob(bx,by,16,11,(i,j)=>{const u=flip?15-i:i;if(el(u,j,8,5,5.8,5.4))return brown&&el(u,j,10,8,4.5,3.6)?'#f3ddc0':main;return u<3&&j>=5&&j<=7&&j>=7-u?wing:null});
   F(wing,4,6,4,2);F(wing,5,8,2,1);F(O,10,3,2,2);F('#ffab3f',14,5,2,2);F('#ffb3c6',10,6,2,1);
   F('#c8813f',7,12,1,1);F('#c8813f',10,12,1,1)};
  chick(x+88,49);chick(x+140,49,false,true);chick(x+114,75);chick(x+48,6,true);
  R(O,x+106,88,32,4);R('#a9744a',x+107,89,30,2);
  /* birdhouse */
  R(O,x+121,4,1,14);for(let j=0;j<13;j++){R(O,x+120-j-2,17+j,j*2+7,1);R('#ff7f6e',x+120-j-1,17+j,j*2+5,1)}box(x+110,29,24,26,'#ffe3b3');disc(x+121,39,6,O);disc(x+121,39,4,'#5a3a28');R('#a9744a',x+118,48,8,3);spr(['.o.o.','ooooo','.ooo.','..o..'],x+119,21,{o:'#fff'})},
 cab(x){R('#fffaf0',x,136,56,4);R(O,x,135,56,1);R('#bfe4f8',x,140,56,30);R(O,x,140,1,30);box(x+6,144,44,22,'#fdfeff','#6fa8d8');spr(['..ee..','.eeee.','eeeeee','eeeeee','.eeee.'],x+25,151,{e:'#ffd98a'})},
 floor(x){R('#8fd07a',x,GROUND,20,30);R('#a8dd90',x,GROUND,20,6);for(const [a,b] of [[2,9],[12,4],[7,22],[16,18]]){R('#6fb85c',x+a,GROUND+b,1,3);R('#6fb85c',x+a+2,GROUND+b+1,1,2)}const f=(x/20)%2?[10,14]:[4,17];spr(['.w.','wyw','.w.'],x+f[0],GROUND+f[1],{w:'#fff',y:'#ffd34f'})},
 table(){table('#e8c08a','#c99060','#a9744a',()=>{for(let i=90;i<150;i+=12){R('#a9744a',i,154,1,12)}R('#d8a874',88,154,64,2);for(const [dx,c] of [[113,'#dff4ff'],[120,'#fff6d8'],[127,'#ffe4ea']]){disc(dx,159,4,O);disc(dx,159,3,c);R('#fff',dx-1,157,1,1)}
  for(let j=0;j<8;j++){const w=15-((j*j)>>3);R(O,120-w-1,161+j,w*2+3,1);R(j%2?'#c9904e':'#a9713a',120-w,161+j,w*2+1,1)}R('#e8c080',107,163,9,1);R('#e8c080',122,165,11,1);R('#6fbf73',105,160,4,2)})}},

art:{name:'아트',
 wall(){R('#f7efe0',0,0,240,200);
  let s=11;const rnd=()=>(s=(s*1103515245+12345)%2147483648)/2147483648;
  const C={r:['#ff5f7e','#ff9aac'],y:['#ffc52e','#ffe07a'],b:['#4a9cf0','#8cc4ff'],g:['#45b98a','#85dab4'],p:['#9a74e0','#bfa2f4'],o:['#ff8a3d','#ffb57e']};
  // broad dry-brush strokes underneath
  for(const [x,y,len,slope,k] of [[0,58,44,-.45,'b'],[74,100,40,-.2,'y'],[150,14,46,.3,'p'],[196,84,44,-.4,'r'],[30,6,34,.25,'g']]){
   for(let q=0;q<9;q++){const off=(rnd()*5)|0,l=len-((rnd()*9)|0);for(let i=off;i<l;i++)if(!(i>l-9&&rnd()<.35))R(C[k][q%3===0?1:0],x+i,Math.round(y+q+i*slope),1,1)}}
  // thrown paint: a lumpy pool, spatter flung outwards, a few runs
  const splat=(x,y,r,k,drips)=>{const [m,l]=C[k],w=[rnd()*6,rnd()*6,rnd()*6];
   for(let j=-r*2;j<=r*2;j++)for(let i=-r*2;i<=r*2;i++){const an=Math.atan2(j,i),e=r*(1+.18*Math.sin(an*3+w[0])+.14*Math.sin(an*5+w[1])+.34*Math.max(0,Math.sin(an*7+w[2]))**6);if(Math.hypot(i,j)<=e)R(m,x+i,y+j,1,1)}
   for(let q=0;q<11;q++){const an=rnd()*6.28,d=r*(1.35+rnd()*1.1),n=rnd()<.3?2:rnd()<.5?1:0,px=Math.round(x+Math.cos(an)*d),py=Math.round(y+Math.sin(an)*d);n?disc(px,py,n,m):R(m,px,py,1,1)}
   for(const [dx,len] of drips){R(m,x+dx,y+r-2,2,len);disc(x+dx+1,y+r+len-2,1,m)}
   disc(x-(r>>1),y-(r>>1),Math.max(1,r>>3),l);R(l,x-(r>>1)+3,y-(r>>1)-1,2,1)};
  splat(7,12,11,'r',[[-5,16],[3,9]]);splat(232,20,10,'b',[[-3,13],[4,22]]);splat(86,8,9,'y',[[-4,10]]);splat(160,58,11,'g',[[-6,12],[2,20]]);
  splat(79,66,8,'p',[[1,14]]);splat(12,86,9,'y',[[-2,8]]);splat(222,96,10,'p',[]);splat(52,94,6,'o',[]);splat(140,2,7,'o',[[2,9]]);splat(188,104,6,'b',[]);splat(104,96,5,'r',[]);splat(68,28,4,'b',[[0,11]]);splat(30,118,7,'g',[]);splat(68,112,5,'o',[[1,8]]);splat(108,122,8,'y',[]);splat(146,110,6,'p',[[-2,9]]);splat(176,124,7,'r',[]);splat(212,116,5,'b',[]);splat(4,126,5,'p',[])},
 curtain(x){curtainShape(x,'#8a9a7a','#6d7c60','#aab99a','#e0a35a');rod(x,'#a9744a');for(const [a,b,c] of [[18,34,'#ff6b81'],[22,60,'#ffcc3f'],[70,40,'#5aa8ff'],[68,58,'#fff']]){R(c,x+a,b,3,3);R(c,x+a+3,b+2,1,2)}},
 decor(x){
  const hang=(fx,fy,w,h,f)=>{const cx=fx+(w>>1);for(let k=0;k<7;k++){R(O,cx-k-1,fy-7+k,1,1);R(O,cx+k,fy-7+k,1,1)}R('#8a8a98',cx-1,fy-9,3,3);
   box(fx,fy,w,h,'#d89a52');R('#f3c583',fx+2,fy+1,w-4,1);R(O,fx+3,fy+3,w-6,h-6);g.save();g.beginPath();g.rect(fx+4,fy+4,w-8,h-8);g.clip();f(fx+4,fy+4,w-8,h-8);g.restore()};
  /* sunset over the mountain */
  hang(x+84,13,48,36,(a,b,w,h)=>{['#6a5acd','#9b7fe0','#f29ac0','#ffc48a'].forEach((c,i)=>R(c,a,b+i*7,w,7));disc(a+30,b+19,5,'#fff0a0');for(let j=0;j<14;j++){R('#4a3f7a',a+14-j*1.3,b+14+j,j*2.6+1,1);R('#5d5296',a+33-j,b+19+j,j*2+1,1)}for(const k of [-1,0,1,2])R('#fff',a+14+k,b+14+Math.abs(k),1,2)});
  /* the pet turtle */
  hang(x+134,20,28,27,(a,b,w,h)=>{R('#bfe8ff',a,b,w,h);R('#e8cf98',a,b+15,w,4);
   blob(a+1,b+3,19,14,(i,j)=>{if(el(i,j,8,8,7,6)&&j<=10)return (i===8||i===5&&j>4||i===11&&j>4||j===6)?'#3f7a48':'#63a86a';
     if(el(i,j,15.5,8,3,3))return '#a8d878';if(j>=11&&j<=12&&(i>=3&&i<=5||i>=11&&i<=13))return '#a8d878';if(j===10&&i>=1&&i<=15)return '#d8b060';return i===1&&j===9?'#a8d878':null});
   R(O,a+17,b+10,1,2);R('#ff9ec0',a+17,b+12,1,1);R('#fff',a+3,b+2,2,2);R('#fff',a+7,b+1,1,1)});
  /* strawberry cake */
  hang(x+90,64,30,27,(a,b,w,h)=>{R('#ffe0ea',a,b,w,h);R('#e8c080',a+3,b+10,16,7);R('#fff8ec',a+3,b+7,16,4);R('#ff9db5',a+3,b+13,16,2);disc(a+11,b+5,2,'#ff4f6b');R('#5fae68',a+10,b+2,3,1)});
  /* flowers */
  hang(x+128,59,28,34,(a,b,w,h)=>{R('#cfe6ff',a,b,w,h);for(const [p,q,c] of [[5,7,'#ff6b81'],[13,4,'#ffcc3f'],[14,12,'#a98be8']]){R('#4f9a5a',a+p,b+q,1,16);disc(a+p,b+q,4,c);disc(a+p,b+q,1,'#fff6c0')}R('#d9825a',a+4,b+19,13,7)})},
 cab(x){R('#d8a46a',x,136,56,4);R(O,x,135,56,1);R('#b98550',x,140,56,30);R(O,x,140,1,30);['#ff6b81','#ffcc3f','#5aa8ff'].forEach((c,i)=>{box(x+4+i*17,144,15,22,'#e8c08a','#7a4c28');R(c,x+7+i*17,148,9,6);R('#7a4c28',x+9+i*17,158,5,2)})},
 floor(x){for(let r=0;r<3;r++){R(r%2?'#d9a86c':'#cf9a5e',x,GROUND+r*10,20,10);R('#a9744a',x,GROUND+r*10+9,20,1);R('#a9744a',x+(r*7+3)%20,GROUND+r*10,1,10)}const c=['#ff6b81','#5aa8ff','#ffcc3f','#6fc98a'][(x/20)%4];R(c,x+6,GROUND+13+(x/20)%3*4,4,3);R(c,x+11,GROUND+15+(x/20)%3*4,2,2)},
 table(){table('#d8a46a','#fbf6ea','#a9744a',()=>{for(const [a,b,c] of [[92,158,'#ff6b81'],[145,162,'#5aa8ff'],[102,164,'#ffcc3f']])splat(a,b,c);disc(121,160,9,O);disc(121,160,8,'#e8c08a');disc(125,163,2,'#fbf6ea');for(const [a,b,c] of [[116,156,'#ff6b81'],[121,155,'#ffcc3f'],[126,156,'#5aa8ff'],[115,162,'#6fc98a']])disc(a,b,1,c);R('#7a4c28',130,163,14,2);R('#ff6b81',142,162,5,4)})}},

yuta:{name:'유타',
 wall(){R('#ffe3ec',0,0,240,200);for(let x=0;x<240;x+=16)R('#ffd6e3',x,0,8,140);const m=img.airi;grid(7,5,40,30,(x,y,i,j)=>{m&&m.width&&g.drawImage(m,x,y+3,18,18);spr(HEART,x+25,y+18,{h:'#ff9ab8'})})},
 curtain(x){curtainShape(x,'#ffb3cb','#f58cae','#ffd3e2','#ff4f7b');rod(x,'#ff8fb0');for(let i=0;i<7;i++)disc(x+17+i*10,27,4,'#fff');for(const a of [15,65])spr(HEART,x+a+3,47,{h:'#ff4f7b'})},
 decor(x){
  /* the huge slogan, two lines */
  R(O,x+96,0,2,4);R(O,x+144,0,2,4);box(x+68,2,106,73,'#ff4f7b');box(x+71,5,100,67,'#fff','#ff9ab8');text('아이리',x+121,23,28,'#ff2f66');text('사랑해',x+121,54,28,'#ff2f66');
  
  /* the airi frame */
  box(x+96,77,50,50,'#ff5f8a');R('#ffd3e2',x+99,80,44,44);R(O,x+101,82,40,40);R('#fff',x+102,83,38,38);for(const [a,b] of [[104,85],[132,85],[104,112],[132,112]])spr(HEART,x+a,b,{h:'#ff9ab8'});
  const m=img.airi;m&&m.width&&g.drawImage(m,x+103,84,36,36);
  for(const [a,b] of [[96,74],[139,74]])spr(['rr...rr','rrr.rrr','rrrrrrr','rrr.rrr','rr...rr'],x+a,b,{r:'#e8335a'})},
 cab(x){R('#fff',x,136,56,4);R(O,x,135,56,1);R('#ffc2d6',x,140,56,30);R(O,x,140,1,30);box(x+6,144,44,22,'#ffdbe7','#e86a92');spr(HEART,x+25,151,{h:'#ff4f7b'})},
 floor(x){for(let r=0;r<3;r++){const p=(x/20+r)%2;R(p?'#fff5f8':'#ffbdd2',x,GROUND+r*10,20,10);if(p)spr(HEART,x+7,GROUND+r*10+2,{h:'#ff9ab8'})}},
 table(){table('#fff','#ffb3cb','#f4e0e6',()=>{for(let i=0;i<9;i++)disc(90+i*8,167,4,'#fff');spr(HEART,110,154,{h:'#ff4f7b'},3)})}}};
const flask=(x,y,c)=>{R(O,x+2,y,5,7);R('#eef8fb',x+3,y+1,3,6);for(let j=0;j<8;j++){const w=2+Math.round(j*.75);R(O,x+4-w-1,y+6+j,w*2+3,1);R(j>2?c:'#eef8fb',x+4-w,y+6+j,w*2+1,1)}R(O,x-3,y+14,15,1);R('#fff',x+2,y+10,1,2)};
THEMES.lab={name:'과학실',
 wall(){R('#dfe8e2',0,0,240,200);for(let x=0;x<240;x+=24)R('#d3dfd8',x,0,1,136);R('#b9ccc2',0,114,240,3);
  for(const [a,b] of [[6,6],[216,86],[78,94],[166,6],[2,92],[150,94]]){disc(a+6,b+6,2,'#a9c4b6');for(const [p,q] of [[0,2],[12,1],[7,13]]){disc(a+p,b+q,1,'#a9c4b6');for(let k=1;k<4;k++)R('#bcd2c6',Math.round(a+6+(p-6)*k/4),Math.round(b+6+(q-6)*k/4),1,1)}}},
 curtain(x){R(O,x+11,19,70,4);R('#8a929c',x+12,20,68,2);for(const a of [13,66]){box(x+a,22,14,46,'#4a5058','#2a2e34');for(let i=3;i<12;i+=4)R('#3a3f46',x+a+i,24,2,42);R('#6a727c',x+a+1,23,1,43)}},
 decor(x){
  /* periodic table poster */
  box(x+84,3,74,40,'#fffdf4');R('#e8505f',x+87,6,6,4);R('#a878d8',x+149,6,6,4);
  const C=['#ffb0b8','#ffd98a','#bfe4a8','#a8d8f0','#d8c0f0'];
  for(let j=0;j<5;j++)for(let i=0;i<11;i++){if(j<1&&i>0&&i<10)continue;if(j<3&&i>1&&i<7)continue;const c=C[i<2?0:i<7?1:i<9?2:i<10?3:4];R(c,x+88+i*6,11+j*6,5,5)}
  for(let i=0;i<9;i++)R('#c9c0b0',x+96+i*6,38,4,2);
  /* skeleton model on its stand */
  R(O,x+120,46,3,8);R('#8a929c',x+121,46,1,8);
  disc(x+121,57,8,O);disc(x+121,57,7,'#fffaf0');R(O,x+117,55,3,4);R(O,x+123,55,3,4);R(O,x+120,60,2,1);box(x+117,63,9,5,'#fffaf0');for(const a of [119,121,123])R(O,x+a,64,1,3);
  R(O,x+120,68,3,27);R('#fffaf0',x+121,68,1,27);
  for(let k=0;k<4;k++){const y=71+k*5,w=10-k;R(O,x+121-w,y-1,w*2+1,3);R('#fffaf0',x+122-w,y,w*2-1,1)}
  for(const s of [-1,1]){for(let j=0;j<22;j++){const a=x+121+s*(12+(j>>3))-1;R(O,a,70+j,3,1);R('#fffaf0',a+1,70+j,1,1)}disc(x+121+s*14,93,2,O);disc(x+121+s*14,93,1,'#fffaf0')}
  box(x+112,92,19,8,'#fffaf0');R(O,x+118,95,7,3);
  /* shelves of glassware */
  for(const a of [82,142]){R(O,x+a,72,20,4);R('#b98550',x+a+1,73,18,2)}flask(x+85,57,'#7fd0c4');flask(x+150,57,'#ff8fb0');R(O,x+95,62,6,11);R('#ffd34f',x+96,67,4,5);R('#eef8fb',x+96,63,4,4)},
 cab(x){R('#4a4e56',x,136,56,4);R(O,x,135,56,1);R('#c99a6b',x,140,56,30);R(O,x,140,1,30);for(const [a,b] of [[4,143],[30,143],[4,156],[30,156]]){box(x+a,b,23,11,'#d8ae7e','#8a5e3a');R('#fffaf6',x+a+7,b+2,9,4);R('#6a4a30',x+a+9,b+8,5,1)}},
 floor(x){const i=x/20;for(let r=0;r<3;r++){R((i+r)%2?'#9fb8aa':'#aac2b4',x,GROUND+r*10,20,10);for(const [a,b] of [[3,2],[11,6],[16,3],[7,8]])R((i+r+a)%3?'#87a295':'#c4d6cb',x+(a+i*3+r*5)%19,GROUND+r*10+b,1,1)}},
 table(){for(const a of [89,148]){R(O,a-1,154,5,25);R('#9aa2ac',a,154,3,24)}R(O,92,168,56,3);R('#9aa2ac',92,169,56,1);box(84,145,72,10,'#32363e','#15171b');R('#565c66',86,146,68,2);
  flask(92,131,'#a878d8');R(O,136,134,11,12);R('#eef8fb',137,135,9,10);R('#6ad08a',137,139,9,6);R('#8aa8b4',138,137,3,1);
  box(112,138,15,8,'#cfe6f0');R(O,117,135,5,4);R('#fff0c0',119,134,1,2);disc(119,131,2,'#ff8a3d');R('#ffd34f',119,131,1,2);R(O,104,155,32,14);R('#fffdf4',105,156,30,12);for(let j=159;j<167;j+=3)R('#aaa49a',108,j,22,1)}};
THEMES.studio={name:'연습실',
 wall(){R('#e9e6e0',0,0,240,200);
  /* perforated acoustic boards, like a school music room */
  R('#f1e7d6',0,0,240,200);for(let y=7;y<134;y+=8)for(let x=5;x<240;x+=8){R('#c8b496',x,y,2,2);R('#fffaf0',x,y+2,2,1)}
  for(let x=0;x<240;x+=48){R('#d8c7a8',x,0,1,136);R('#fffaf0',x+1,0,1,136)}
  /* the barre along the wall */
  R('#8a5e3a',0,102,240,4);R('#c99a6b',0,103,240,2);for(let x=22;x<240;x+=48)R('#8a929c',x,106,2,8)},
 curtain(x){R(O,x+11,19,70,4);R('#c9d2d8',x+12,20,68,2);for(let j=22;j<38;j+=4){R('#f8f8f6',x+15,j,62,3);R('#c4c8cc',x+15,j+3,62,1)}R('#9aa2ac',x+73,22,1,26);disc(x+73,49,2,'#9aa2ac')},
 decor(x){
  /* clock */
  disc(x+92,17,10,O);disc(x+92,17,9,'#fffdf8');R(O,x+92,11,1,7);R(O,x+92,17,5,1);
  /* practice timetable on a whiteboard */
  box(x+106,4,54,40,'#ffffff','#8a98a2');text('연습 일정',x+133,12,14,'#3a4a66',true);for(let j=0;j<3;j++){R('#c4c8cc',x+111,20+j*7,44,1);R(['#e8505f','#4a90d8','#5aa85a'][j],x+112,23+j*7,7,3);R('#6a727c',x+122,24+j*7,20-j*4,1)}R('#e8505f',x+118,42,8,2);R('#4a90d8',x+130,42,8,2);
  /* a towel and a gym bag on the barre */
  g.save();g.translate(0,14);box(x+88,86,14,22,'#ff9db5');R('#fffaf6',x+89,100,12,2);R('#fffaf6',x+89,104,12,1);
  R(O,x+133,83,1,7);R(O,x+147,83,1,7);R(O,x+133,83,15,1);box(x+127,89,28,17,'#4a5a8a');R('#fffaf6',x+129,95,24,2);box(x+136,99,10,5,'#3a4670');g.restore()},
 cab(x){R('#b8bec6',x,136,56,4);R(O,x,135,56,1);R('#dfe2e6',x,140,56,30);for(const a of [0,28]){R('#8a929c',x+a,140,1,30);R('#8a929c',x+a+9,144,10,1);R('#8a929c',x+a+9,147,10,1);R('#6a727c',x+a+21,154,2,6)}},
 floor(x){const i=x/20;for(let r=0;r<3;r++){R((i+r)%2?'#e0b880':'#d6ac72',x,GROUND+r*10,20,10);R('#b88c54',x,GROUND+r*10+9,20,1)}R('#b88c54',x+(i*7)%20,GROUND,1,9);R('#b88c54',x+(i*11+5)%20,GROUND+10,1,9);R('#b88c54',x+(i*3+9)%20,GROUND+20,1,9);if(i%4===1)R('#6fd0b0',x+3,GROUND+13,11,2)},
 table(){for(const a of [90,147]){R(O,a-1,154,5,25);R('#9aa2ac',a,154,3,24)}R(O,93,169,54,3);box(84,145,72,9,'#f4f4f0','#8a929c');
  /* a speaker and water bottles */
  box(90,128,24,18,'#3a3e48','#15171b');disc(97,137,5,'#15171b');disc(97,137,2,'#8a929c');disc(107,137,4,'#15171b');disc(107,137,1,'#8a929c');R('#6ad0ff',92,130,8,1);
  for(const [a,c] of [[125,'#8fd4f8'],[136,'#ffb3cb']]){box(a,132,8,14,c);R('#fffaf6',a+2,129,4,3);R(O,a+2,128,4,1);R('#fffaf6',a+1,137,6,4)}}};
THEMES.shrine={name:'첫 참배 신사',
 wall(){R('#7484d0',0,0,240,200);R('#8496da',0,40,240,160);R('#a4bcec',0,78,240,122);for(let x=0;x<240;x+=2){R('#7484d0',x,40,1,1);R('#8496da',x+1,78,1,1)}
  for(let y=14,r=0;y<76;y+=13,r++)for(let x=r%2*11+5;x<240;x+=22){R('#fff6d0',x,y-1,1,3);R('#fff6d0',x-1,y,3,1)}
  for(let i=0;i<150;i++)R(i%4?'#dce4fc':'#ffffff',(i*67+11)%240,(i*31+9)%100,1,1);
  /* snowy pines along the bottom of the sky */
  for(let x=-6;x<240;x+=30)for(let t=0;t<3;t++)for(let j=0;j<7;j++){const w=3+j*2+t*4;R(j<2?'#fbfaff':'#6ca4a8',x+15-(w>>1),76+t*6+j,w,1)}
  /* shimenawa with paper streamers */
  R('#e8c0a8',0,0,240,6);for(let x=0;x<240;x+=6){R('#b4849c',x,1,2,2);R('#b4849c',x+2,3,2,2)}R('#ffd474',0,6,240,1);
  for(let x=8;x<240;x+=24){R('#ffffff',x,7,4,4);R('#ffffff',x+2,11,4,3);R('#ffffff',x,14,4,3);R('#dce4fc',x+2,11,1,3);R('#ffd474',x+11,7,2,4);R('#ffeaa8',x+10,11,4,2)}
  /* snow-capped stone wall */
  R(O,0,103,240,1);R('#fbfaff',0,104,240,6);for(let x=0;x<240;x+=10)disc(x+5,110,4,'#fbfaff');R('#b4b0dc',0,114,240,22);for(let x=0;x<240;x+=30){box(x+2,116,27,18,'#dce4fc','#b4b0dc');R('#fbfaff',x+5,118,8,1);R('#b4b0dc',x+22,129,3,2)}},
 curtain(x){
  /* paper window glowing under a snowy roof */
  box(x+16,22,60,50,'#ff8c84','#d86478');R('#fff6d0',x+21,27,50,40);R('#ffeaa8',x+21,50,50,17);
  for(const a of [33,45,57])R('#ffc088',x+a,27,1,40);for(const b of [40,53])R('#ffc088',x+21,b,50,1);
  blob(x+8,9,76,17,(i,j)=>{const e=Math.abs(i-37.5);return j<12-e*.02&&e<20+j*1.6?(j<4?'#fbfaff':j<8?(i%6<3?'#fbfaff':'#dce4fc'):i%6<1?'#4c7c94':'#6ca4a8'):j>=12&&j<15&&e<38?(i%8<4?'#fbfaff':'#dce4fc'):null});
  box(x+12,70,68,6,'#fbfaff');
  /* red noren with plum blossoms */
  for(let k=0;k<3;k++){const a=x+20+k*18;box(a,25,17,k===1?14:22,'#ff8c84','#d86478');R('#ffb8a4',a+2,26,2,k===1?11:19);
   const u=a+8,v=k===1?31:36;for(const [p,q] of [[0,-2],[-2,0],[2,0],[-1,2],[1,2]])R('#ffffff',u+p,v+q,2,2);R('#ffd474',u,v,2,2)}
  },
 decor(x){const c=x+118;
  /* torii */
  for(const a of [-27,22]){box(c+a,36,7,68,'#ff8c84','#d86478');R('#ffb8a4',c+a+1,38,1,62);box(c+a-1,97,9,7,'#74587c')}
  box(c-31,42,63,7,'#ff8c84','#d86478');box(c-4,30,9,13,'#74587c');R('#ffd474',c-2,33,5,1);R('#ffd474',c,33,1,7);R('#ffd474',c-2,37,5,1);
  box(c-36,24,73,8,'#ff8c84','#d86478');R('#74587c',c-37,23,75,3);R('#fbfaff',c-36,20,73,3);for(let a=-34;a<36;a+=9)disc(c+a,21,2,'#fbfaff');
  /* bell and rope */
  disc(c,55,6,O);disc(c,55,5,'#ffd474');R('#ffeaa8',c-3,52,3,2);R('#b4849c',c-4,57,9,1);
  for(let k=0;k<20;k++)R(k%4<2?'#ff8c84':'#ffffff',c-1,61+k,3,1);box(c-3,81,7,6,'#ffd474');
  /* offering box */
  box(c-17,86,35,18,'#e8c0a8','#b4849c');R('#74587c',c-15,88,31,4);for(let a=-13;a<16;a+=5)R('#e8c0a8',c+a,88,2,4);box(c-4,94,9,7,'#ffd474');
  /* lucky charms hanging from the lower beam */
  for(const [a,len,col,sh] of [[-15,8,'#ffc4d4','#d86478'],[14,14,'#c8f0c8','#6ca4a8']]){R('#ffffff',c+a,49,1,len);box(c+a-4,49+len+1,10,14,col,sh);R('#ffd474',c+a-1,48+len,4,3);R('#ffffff',c+a-1,49+len+5,4,7);R(sh,c+a,49+len+7,2,1);R(sh,c+a,49+len+10,2,1)}
  for(const [a,d] of [[-36,1],[30,-1]]){blob(c+a,95,12,9,(i,j)=>el(i,j,5.5,4.5,6,4.8)?'#ffffff':null);R('#ff8c84',c+a+(d>0?8:2),98,2,2);R('#ffffff',c+a+(d>0?3:7),91,2,5);R('#ffc4d4',c+a+(d>0?3:7),92,1,3)}
  for(const [a,b] of [[88,36],[97,62],[140,62],[166,32],[92,88],[154,90]]){R('#ffeaa8',x+a-2,b,5,1);R('#ffeaa8',x+a,b-2,1,5);R('#fff',x+a,b,1,1)}
  for(const [a,b] of [[86,50],[100,44],[136,74],[145,36],[168,66],[104,76]]){R('#ffc4d4',x+a,b,2,1);R('#ffc4d4',x+a+1,b+1,2,1)}},
 cab(x){R(O,x,135,56,1);R('#fbfaff',x,136,56,4);R('#ffd474',x,139,56,1);R('#ff8c84',x,140,56,30);R('#d86478',x,140,1,30);
  box(x+5,144,46,22,'#ffb8a4','#d86478');for(let k=9;k<48;k+=4){R('#fff6d0',x+k,147,1,1);R('#fff6d0',x+k,162,1,1)}for(const [a,b] of [[9,152],[9,157],[46,152],[46,157]])R('#ffd474',x+a,b,2,2);
  for(const [p,q] of [[0,-3],[-3,0],[3,0],[-2,3],[2,3]])disc(x+28+p,155+q,1,'#ffffff');R('#ffd474',x+27,154,3,3)},
 floor(x){const i=x/20;R('#dce4fc',x,GROUND,20,30);R('#fbfaff',x,GROUND,20,4);disc(x+10,GROUND+4,3,'#fbfaff');
  for(const [a,b,w] of [[1,11,11],[11,21,8]]){R('#b4b0dc',x+a+1,GROUND+b,w-2,6);R('#b4b0dc',x+a,GROUND+b+1,w,4);R('#c4c4ec',x+a+2,GROUND+b+1,w-5,1)}
  R('#ffffff',x+(i*7)%18,GROUND+8,2,1);R('#b4b0dc',x+(i*11+5)%18,GROUND+27,1,1);R('#ffc4d4',x+(i*13+3)%17,GROUND+19,2,1)},
 table(){for(const a of [92,142]){R(O,a-1,166,8,13);R('#b4849c',a,166,6,12)}
  box(84,147,72,8,'#fbfaff');blob(86,154,68,19,(i,j)=>{const h=14+Math.round(Math.abs(Math.sin(i/68*Math.PI*6))*4);return j>h?null:j>=h-2?'#ffffff':(i%12<2?'#d86478':'#ff8c84')});
  for(let x=92;x<150;x+=12){R('#fff6d0',x,160,3,1);R('#fff6d0',x+1,159,1,3);R('#ffd474',x+1,160,1,1)}
  /* kagami mochi and a daruma */
  box(91,141,24,7,'#e8c0a8','#b4849c');for(const [y,r] of [[136,10],[129,7]]){blob(103-r,y-4,r*2+1,9,(i,j)=>el(i,j,r,4,r+.5,4.5)?(j<3?'#ffffff':'#f0f0fc'):null)}disc(103,121,4,O);disc(103,121,3,'#ffc088');R('#6ca4a8',103,117,4,2);
  /* a small round daruma with bean eyes */
  blob(124,131,21,17,(i,j)=>el(i,j,10,8.5,10.6,8.8)?(el(i,j,10,7,7,5)?'#fff6e8':j>13&&i%5===0?'#ffd474':'#ff8c84'):null);
  for(const a of [130,137]){R('#503040',a,136,2,3);R('#ffffff',a,136,1,1)}
  for(const a of [128,139]){R('#ffb4c0',a,139,2,1)}
  R('#d86478',133,140,1,1);R('#d86478',134,141,1,1);R('#d86478',135,140,1,1);
  for(const [a,b] of [[129,144],[134,145],[139,144]]){R('#ffd474',a,b,2,2)}}};

THEMES.chiri={name:'치리 테마',
 wall(){R('#fdeee6',0,0,240,200);
  for(let y=16,r=0;y<98;y+=14,r++)for(let x=r%2*10+6;x<240;x+=20){R('#f6d3cc',x,y-1,1,3);R('#f6d3cc',x-1,y,3,1)}
  for(let y=23,r=0;y<98;y+=14,r++)for(let x=r%2*10+16;x<240;x+=20){R(r%2?'#f2c66a':'#e8a0a4',x,y,1,1)}
  for(let y=30;y<92;y+=28)for(let x=12;x<240;x+=40){R('#f4b8bc',x,y-1,2,1);R('#f4b8bc',x-1,y,4,1);R('#f4b8bc',x,y+1,2,1);R('#f2c66a',x,y,2,1);R('#b8d4b4',x-3,y+2,2,1);R('#b8d4b4',x+3,y+2,2,1)}
  R('#cf7470',0,0,240,6);R('#f2c66a',0,6,240,2);for(let x=0;x<240;x+=16){disc(x+8,7,5,'#cf7470');R('#fdeee6',x+7,8,2,2);R('#fffaf2',x,2,2,2);R('#f2c66a',x+8,3,1,1);R('#e8a0a4',x+8,15,1,1)}
  /* wainscot */
  R(O,0,103,240,1);R('#fffaf2',0,104,240,32);R('#f2c66a',0,104,240,2);for(let x=3;x<240;x+=30){box(x,111,24,20,'#fff4ea','#ecd2c4');for(const [a,b] of [[3,3],[19,3],[3,15],[19,15]])R('#f2c66a',x+a,111+b,2,2);R('#f4b8bc',x+11,120,2,4);R('#f4b8bc',x+10,121,4,2);R('#f2c66a',x+11,121,2,2)}},
 curtain(x){
  /* arched window */
  blob(x+16,12,60,60,(i,j)=>el(i,Math.min(j,28),29.5,28,30,28)?'#fffaf2':null);
  blob(x+21,17,50,51,(i,j)=>el(i,Math.min(j,23),24.5,23,25,23)?(j<22?'#dcecfc':j<36?'#cfe4fb':'#ffe2e4'):null,'#d8b8b0');
  for(const [a,b,w] of [[30,32,12],[33,29,6],[52,44,13],[55,41,6]])R('#ffffff',x+a,b,w,4);
  for(const [a,b] of [[27,46],[38,21],[63,27],[58,58],[34,57]]){R('#ffffff',x+a-1,b,3,1);R('#ffffff',x+a,b-1,1,3)}
  for(const [a,b] of [[26,62],[41,55],[53,63],[66,48]]){R('#ffb8c2',x+a,b,2,1);R('#ffd4da',x+a+1,b+1,2,1)}
  R('#fffaf2',x+45,17,2,51);R('#fffaf2',x+21,39,50,2);box(x+12,68,68,6,'#fffaf2');
  /* drawn-back brick drapes */
  for(const d of [1,-1])for(let j=14;j<84;j++){const w=j<52?Math.round(19-(j-14)*.3):j<57?7:Math.round(7+(j-57)*.3),px=d>0?x+11:x+81-w;
   R(O,px-1,j,w+2,1);R('#cf7470',px,j,w,1);for(let k=2;k<w-1;k+=5){R('#b45c62',px+k,j,1,1);R('#e59890',px+k+2,j,1,1);if(j%8===2&&k%10===2){R('#ffe6a8',px+k+1,j,1,1)}}}
  for(const a of [11,74]){R(O,x+a-1,83,10,1);box(x+a-2,51,11,6,'#f2c66a');R('#fff0c0',x+a,52,3,1);for(let k=0;k<7;k+=2)R('#f2c66a',x+a+k,57+(k%4?2:0),1,2)}
  /* ribbon tied across the top */
  spr(['bbb.....bbb','bbbbb.bbbbb','bbbbkkkbbbb','bbbbkkkbbbb','bbb.bkb.bbb','...bb.bb...','..bb...bb..','..b.....b..'],x+35,6,{b:'#cf7470',k:'#f2c66a'},2)},
 decor(x){const c=x+118;
  /* dress form with a tutu */
  R(O,c-2,76,5,22);R('#e8b860',c-1,76,3,22);blob(c-10,95,21,7,(i,j)=>el(i,j,10,6,10.5,6)?'#f2c66a':null);
  disc(c,31,4,O);disc(c,31,3,'#f2c66a');R(O,c-3,35,7,7);R('#f8ddd0',c-2,35,5,7);
  blob(c-11,40,23,24,(i,j)=>{const w=j<9?11-Math.max(0,3-j):11-Math.round((j-9)*.3);if(Math.abs(i-11)>w||(j<3&&Math.abs(i-11)<3-j))return null;return i===11&&j>3?(j%4<2?'#f2c66a':'#d8d4f0'):i<7?'#ebe8fa':'#ffffff'});
  for(const [y,w,h,col,sh] of [[68,27,10,'#e8e6f8','#d4d0ee'],[64,25,9,'#f6f5ff','#e2dff4'],[61,21,7,'#ffffff','#ecebfa']])blob(c-w,y,w*2+1,h+3,(i,j)=>{const u=Math.abs(i-w)/w,top=Math.round(u*u*(h-3)),bot=h+(Math.floor(i/5)%2?0:2)-Math.round(u*u*2);return j<top||j>bot?null:(i%6===0&&j>top+2?sh:col)});
  box(c-9,59,19,5,'#f2c66a');for(const a of [-14,-4,6,16])R('#f2c66a',c+a,72,2,2);
  spr(['pp...pp','pppkppp','pp.k.pp','..p.p..'],c-3,45,{p:'#ffd9de',k:'#f2c66a'});
  for(const [a,b] of [[-6,47],[5,51],[-5,55],[-18,70],[-9,74],[0,71],[9,74],[18,70],[-14,66],[13,66],[-3,66],[5,68]])R('#f2c66a',c+a,b,1,1);
  for(const [a,b] of [[-12,69],[12,69],[0,76]]){R('#a8d0f4',c+a,b,2,2);R('#fff',c+a,b,1,1)}
  for(const [a,b] of [[96,28],[140,54],[94,62],[164,48],[104,88],[134,86],[162,88]]){R('#e8a0a4',x+a,b,1,1);R('#e8a0a4',x+a-2,b+2,1,1);R('#f2c66a',x+a+2,b+1,1,1)}
  for(const [a,b] of [[100,99],[130,97],[142,100],[158,96]]){R('#ffb8c2',x+a,b,3,1);R('#ffd4da',x+a+1,b+1,3,1)}
  /* pointe shoes hanging by their ribbons */
  const px=x+154;disc(px,34,3,O);disc(px,34,2,'#f2c66a');
  for(const [d,len] of [[-1,26],[1,32]])for(let k=0;k<len;k++){const u=px+d*Math.round(k/len*5);R('#ffcbd3',u,36+k,2,1)}
  for(const [a,b] of [[-9,60],[1,66]])blob(px+a,b,9,19,(i,j)=>el(i,j,4,9,4.6,9.6)?(j>14?'#ffd0d8':el(i,j,4,6,2,4)?'#f4bcc4':i<3?'#fff6f6':'#ffe4e7'):null);
  for(const [a,b] of [[86,40],[90,84],[146,92],[142,30]]){R('#f2c66a',x+a-2,b,5,1);R('#f2c66a',x+a,b-2,1,5);R('#fff',x+a,b,1,1)}
  /* ballet barre */
  for(const a of [10,85]){R('#e8b860',x+a,113,3,12)}R(O,x,110,150,6);R('#d9a878',x,111,150,4);R('#f0c89c',x,111,150,1)},
 cab(x){R(O,x,135,56,1);R('#fffaf2',x,136,56,4);R('#f2c66a',x,139,56,1);R('#e59890',x,140,56,30);R('#c96e70',x,140,1,30);
  box(x+5,144,46,22,'#eea8a0','#c96e70');for(let k=9;k<48;k+=4){R('#ffd9d4',x+k,147,1,1);R('#ffd9d4',x+k,162,1,1)}for(const [a,b] of [[9,152],[9,157],[46,152],[46,157]])R('#f2c66a',x+a,b,2,2);spr(['ff.....ff','ffff.ffff','ffffkffff','ff.f.f.ff','...f.f...'],x+24,151,{f:'#fffaf2',k:'#f2c66a'})},
 floor(x){const i=x/20;R('#f6dcc0',x,GROUND,20,30);for(let r=0;r<30;r+=8){R('#e6c2a0',x,GROUND+r+7,20,1);R('#e6c2a0',x+((i*7+r)%20),GROUND+r,1,7);R('#fceada',x,GROUND+r,20,1)}},
 table(){for(const a of [92,142]){R(O,a-1,166,8,13);R('#d9a878',a,166,6,12)}
  box(84,147,72,8,'#fffaf2');blob(86,154,68,19,(i,j)=>{const h=14+Math.round(Math.abs(Math.sin(i/68*Math.PI*6))*4);return j>h?null:j>=h-2?'#fffaf2':(i%12<2?'#b45c62':'#cf7470')});
  for(let x=90;x<152;x+=12){R('#fffaf2',x,159,1,3);R('#fffaf2',x-1,160,3,1);R('#f2c66a',x,160,1,1);R('#e8a0a4',x+5,165,2,1)}
  /* rose bouquet and a music box */
  blob(94,134,13,14,(i,j)=>Math.abs(i-6)<=6-Math.round(j/4)?'#cfe4fb':null);
  for(const [a,b,c] of [[95,132,'#ffc4cc'],[106,131,'#cf7470'],[100,126,'#fffaf2']]){disc(a,b,5,O);disc(a,b,4,c);R('#e59890',a-1,b-1,3,1);R('#e59890',a+1,b,1,2)}
  box(122,136,24,12,'#cf7470');box(124,126,20,11,'#eea8a0');R('#dcecfc',126,128,16,7);spr(['..k..','.www.','wwwww','..k..','..k..'],132,129,{w:'#fff',k:'#e59890'});R('#f2c66a',123,141,22,1)}};
const spark=(u,v,r,col)=>{for(let k=-r;k<=r;k++){const w=Math.max(0,Math.round((r-Math.abs(k))**2/r*.75));R(col,u-w,v+k,w*2+1,1)}R(col,u-r,v,r*2+1,1)};
const gem=(u,v,r)=>{for(let k=0;k<=r;k++){R('#d4e8fb',u-r+Math.round(k*.2),v-Math.round(r*.45)+Math.round(k*.45),1,1)}
 blob(u-r,v-Math.round(r*.55),r*2+1,Math.round(r*1.7)+1,(i,j)=>{const h=Math.round(r*.55),a=Math.abs(i-r);const w=j<=h?r*.6+j/h*r*.4:r*(1-(j-h)/(r*1.15));return a>w?null:j<h?(i<r-r*.3?'#ffffff':'#e4f1fd'):a<r*.28?'#ffffff':i<r?'#cfe4fa':'#b4d0f2'});
 R('#ffffff',u-Math.round(r*.55),v,Math.round(r*1.1),1)};
THEMES.kira={name:'키라키라 컴퍼니',
 wall(){const K='#8f8ba1';R('#f4f3f7',0,0,240,200);
  /* tall slim panels with platinum inlays */
  for(let x=0;x<240;x+=24){R('#ffffff',x,0,12,104);R('#dddae4',x+12,0,1,104);R('#ffffff',x+13,0,1,104)}
  R('#b9b5c6',0,0,240,6);R('#8f8ba1',0,6,240,1);R('#ffffff',0,7,240,2);R('#e7d9b2',0,11,240,1);
  R(K,0,103,240,1);R('#d9d6e1',0,104,240,32);R('#ffffff',0,104,240,3);for(let x=0;x<240;x+=8){R('#ebe9f0',x,108,4,28);R('#b9b5c6',x+7,108,1,28)}},
 curtain(x){const K='#8f8ba1';
  /* a window with white layered blinds, let most of the way down */
  box(x+14,14,68,86,'#ffffff',K);R('#cfe2f8',x+17,17,62,80);
  for(const [u,w,t] of [[22,10,82],[34,9,74],[50,11,86],[65,9,78]]){R('#a9b4d4',x+u,t,w,97-t);for(let k=u+2;k<u+w-1;k+=4)R('#f4f7ff',x+k,t+3,1,2)}
  for(let y=19;y<72;y+=9){R('#ffffff',x+16,y,64,6);R('#d9d6e3',x+16,y+5,64,1);R('#eeecf3',x+16,y+6,64,3)}
  box(x+15,72,66,4,'#ffffff',K);
  box(x+11,9,74,8,'#ffffff',K);R('#d9d6e3',x+13,15,70,1);
  R(K,x+74,17,1,42);box(x+72,59,5,6,'#d9d6e3',K)},
 decor(x){const c=x+118,K='#8f8ba1';
  /* a wide panorama window over the city */
  box(c-33,16,67,84,'#ffffff',K);R('#b9d3f4',c-30,19,61,78);R('#cddff7',c-30,40,61,57);R('#e0ebfa',c-30,60,61,37);R('#f4e9f1',c-30,76,61,21);
  disc(c+19,34,6,'#fffaf0');
  for(const [a,w,t,col] of [[-30,8,70,'#c2c8e0'],[-21,9,52,'#a9b4d4'],[-11,8,66,'#c9cfe4'],[-4,10,36,'#8f9cc2'],[7,8,62,'#bcc3dd'],[15,10,48,'#a3aed0'],[25,6,72,'#c2c8e0']]){R(col,c+a,t,w,97-t);R('#ffffff',c+a,t,2,97-t);for(let v=t+4;v<94;v+=4)for(let u=a+4;u<a+w-1;u+=3)R('#f4f7ff',c+u,v,1,2)}
  R('#8f9cc2',c,26,1,10);spark(c,25,3,'#ffffff');
  for(const a of [-11,11])R(K,c+a,19,1,78);for(let k=0;k<20;k++){R('#ffffff',c-27+Math.floor(k*.7),44-k,2,1)}
  box(c-34,97,69,5,'#ffffff',K);R('#e7d9b2',c-32,100,65,1)},
 cab(x){const K='#8f8ba1';R(K,x,135,56,1);R('#ffffff',x,136,56,4);R('#6f6c7e',x,140,56,3);R('#e2e0ea',x,143,56,27);R('#ffffff',x,143,56,1);R(K,x+27,143,1,27);for(const a of [20,32])R('#6f6c7e',x+a,151,3,12);R('#6f6c7e',x,167,56,3)},
 floor(x){const i=x/20;R('#e9e7ef',x,GROUND,20,30);R('#8f8ba1',x,GROUND,20,2);for(let k=0;k<28;k++){const u=(k*7+i*5)%20;R('#f8f7fb',x+u,GROUND+2+k,6,1)}if(i%3===0)R('#c9c6d3',x,GROUND+2,1,28);R('#d9d6e1',x,GROUND+18,20,1)},
 table(){const K='#8f8ba1';
  box(86,147,68,7,'#ffffff',K);box(92,154,56,25,'#d9d6e1',K);for(let a=96;a<146;a+=7)R('#ebe9f0',a,156,3,21);R('#6f6c7e',94,175,52,3);
  /* a laptop, a cup of coffee and the vase of white flowers */
  box(89,128,25,17,'#6f6c7e',K);R('#cfe2f8',92,131,19,11);R('#ffffff',94,133,8,1);R('#ffffff',94,136,13,1);R('#a9b4d4',94,139,10,1);box(86,144,31,4,'#e2e0ea',K);
  box(119,138,10,9,'#ffffff',K);R(K,130,140,2,1);R(K,131,141,1,2);R(K,130,143,2,1);R('#8a6a58',121,140,6,2);
  box(136,129,11,18,'#cfe2f8',K);R('#ffffff',138,131,2,14);for(const [a,b] of [[138,119],[145,122],[141,113]]){R('#7f9a8c',a,b,1,129-b);disc(a,b,3,K);disc(a,b,2,'#ffffff')}
}};
THEMES.val={name:'발렌타인 테마',
 wall(){const H=(x,y,c)=>spr(['a.a','aaa','.a.'],x,y,{a:c});
  R('#fdeaec',0,0,240,200);for(let x=0;x<240;x+=20){R('#fbe1e5',x,0,10,103)}
  for(let y=16,r=0;y<96;y+=14,r++)for(let x=r%2*10+4;x<240;x+=20){H(x,y,(x+r*20)%40<20?'#f4aab4':'#d9a088')}
  for(let y=23,r=0;y<92;y+=14,r++)for(let x=r%2*10+14;x<240;x+=20){R('#fffaf2',x,y-1,1,3);R('#fffaf2',x-1,y,3,1)}
  /* chocolate drip valance with sprinkles */
  R('#a8705c',0,0,240,7);R('#c48f7c',0,1,240,1);for(let x=0;x<240;x+=12){const h=[8,4,11,5,7][(x/12)%5];R('#a8705c',x+2,7,6,h);disc(x+5,7+h,3,'#a8705c');R('#c48f7c',x+3,8,1,h-2)}
  for(let x=4;x<240;x+=9)R(['#ffc4d0','#fffaf2','#ffe09a'][(x%3+x%2)%3],x,2+x%4,2,1);
  /* wainscot: cream panels with little ribbons */
  R(O,0,103,240,1);R('#fffaf2',0,104,240,32);R('#ec98a6',0,104,240,3);for(let x=0;x<240;x+=8)disc(x+4,107,2,'#ec98a6');
  for(let x=3;x<240;x+=30){box(x,113,24,19,'#fff2ee','#ecc8c8');spr(['rr...rr','rrrkrrr','rrrkrrr','..r.r..','.r...r.'],x+9,119,{r:'#f4aab4',k:'#e88496'})}},
 curtain(x){const hb=(cx,cy,r,col,ln)=>blob(cx-r-1,cy-r,r*2+3,r*2+2,(i,j)=>{const u=(i-r-1)/r*1.15,v=(r-j)/r*1.15+.1;return Math.pow(u*u+v*v-1,3)-u*u*v*v*v<=0?col:null},ln);
  /* arched window on an evening-pink sky */
  blob(x+16,13,60,59,(i,j)=>el(i,Math.min(j,28),29.5,28,30,28)?'#fffaf2':null);
  blob(x+21,18,50,50,(i,j)=>el(i,Math.min(j,23),24.5,23,25,23)?(j<18?'#d9d4f6':j<32?'#ecd8f4':j<42?'#ffdbe6':'#ffe8dc'):null,'#d8b0b8');
  for(const [a,b,w] of [[27,52,13],[30,49,6],[53,40,12],[56,37,6]])R('#ffffff',x+a,b,w,4);
  for(const [a,b] of [[30,33],[62,28],[38,62],[64,56]]){R('#ffffff',x+a-1,b,3,1);R('#ffffff',x+a,b-1,1,3)}
  R('#fffaf2',x+45,18,2,50);R('#fffaf2',x+21,42,50,2);box(x+12,68,68,6,'#fffaf2');
  for(const [a,col] of [[27,'#f4aab4'],[34,'#a8705c']])hb(x+a,64,3,col);
  /* strawberry milk drapes with lace edges */
  for(const d of [1,-1])for(let j=14;j<88;j++){const w=j<53?Math.round(19-(j-14)*.3):j<59?7:Math.round(7+(j-59)*.32),px=d>0?x+10:x+82-w;
   R(O,px-1,j,w+2,1);R('#f39dab',px,j,w,1);for(let k=2;k<w-1;k+=6){R('#e47f92',px+k,j,1,1);R('#ffbcc6',px+k+2,j,2,1)}
   R('#fffaf2',d>0?px+w-2:px,j,2,1);if(j%4<2)R('#fffaf2',d>0?px+w:px-1,j,1,1)}
  for(const a of [10,75]){box(x+a,53,11,5,'#a8705c');hb(x+a+5,55,4,'#ffd0d8')}
  /* big ribbon on the rail */
  box(x+9,11,74,6,'#e8b878');spr(['bbb.....bbb','bwbbb.bbbbb','bbbbbkbbbbb','bbbbkkkbbbb','bbbb.k.bbbb','...bb.bb...','..bb...bb..','..b.....b..'],x+35,7,{b:'#e4748a',k:'#c85a74',w:'#ffb8c4'},2)},
 decor(x){const c=x+118;const hb=(cx,cy,r,col,ln)=>blob(cx-r-1,cy-r,r*2+3,r*2+2,(i,j)=>{const u=(i-r-1)/r*1.15,v=(r-j)/r*1.15+.1;return Math.pow(u*u+v*v-1,3)-u*u*v*v*v<=0?col:null},ln);
  const bon=(a,b,k)=>{disc(a,b,4,O);disc(a,b,3,['#8a5a4a','#c08a72','#fff0dc','#f39dab'][k%4]);R(['#c48f7c','#fff0dc','#d9a890','#ffd0d8'][k%4],a-2,b-1,2,1);R(k%4<2?'#fffaf2':'#c85a74',a,b,2,1)};

  const B=[[-20,40,13,'#f39dab'],[20,36,13,'#fffaf2'],[0,28,15,'#e4748a'],[-9,55,10,'#fffaf2'],[12,54,11,'#f39dab']];
  for(const [a,b,r] of B)for(let t=0;t<=1;t+=.012)R('#c89098',Math.round(c+a*(1-t)),Math.round(b+r*.7+(80-b-r*.7)*t),1,1);
  for(const [a,b,r,col] of B){hb(c+a,b,r,col);R(col==='#fffaf2'?'#ffd0d8':'#ffffff',c+a-r+4,b-r+6,3,4)}
  spr(['bb....bb','bbbbkbbbb','bbbkkkbbb','bb..k..bb'],c-8,76,{b:'#e4748a',k:'#c85a74'},2);
  box(c-22,88,21,15,'#f39dab');R('#fffaf2',c-13,88,4,15);box(c+1,84,19,19,'#fffaf2');R('#e4748a',c+9,84,4,19);R('#e4748a',c+1,92,19,3)},
 cab(x){R(O,x,135,56,1);R('#fffaf2',x,136,56,4);R('#e8b878',x,139,56,1);R('#a8705c',x,140,56,30);R('#8a5a4a',x,140,1,30);
  box(x+5,145,46,21,'#c08a72','#8a5a4a');R('#d9a890',x+7,147,42,1);
  R('#fffaf2',x,140,56,2);for(let k=0;k<56;k+=14){const h=k%28?2:4;R('#fffaf2',x+k+2,142,9,h-1);R('#fffaf2',x+k+3,141+h,7,1)}
  R('#f39dab',x+26,145,4,21);spr(['bb...bb','bbbkbbb','bbkkkbb','...k...'],x+21,151,{b:'#f39dab',k:'#e4748a'},2)},
 floor(x){const i=x/20;R((i%2+2)%2?'#fbdde0':'#fff6f0',x,GROUND,20,30);R((i%2+2)%2?'#fff6f0':'#fbdde0',x,GROUND+10,20,10);R('#ecc4c8',x,GROUND,20,1);R('#ecc4c8',x,GROUND+10,20,1);R('#ecc4c8',x,GROUND+20,20,1);R('#ecc4c8',x,GROUND,1,30);
  spr(['a.a','aaa','.a.'],x+9,GROUND+((i%2+2)%2?4:24),{a:'#f4aab4'})},
 table(){for(const a of [92,142]){R(O,a-1,166,8,13);R('#a8705c',a,166,6,12)}
  box(84,147,72,8,'#fffaf2');blob(86,154,68,19,(i,j)=>{const h=14+Math.round(Math.abs(Math.sin(i/68*Math.PI*6))*4);return j>h?null:j>=h-2?'#fffaf2':(i%12<2?'#e47f92':'#f39dab')});
  for(let x=90;x<152;x+=12)spr(['a.a','aaa','.a.'],x-1,159,{a:'#fffaf2'});
  const art=(rows,a,b,pal)=>spr(rows,a,b,pal);
  /* a glass vase and one rose in full bloom */
  blob(131,130,15,17,(i,j)=>{const w=[3,3,3,3,4,5,6,7,7,7,7,7,7,7,6,5,5][j];return Math.abs(i-7)<=w?(i<5&&j>5?'#ffffff':j>7?'#d3e8fa':'#e6f2fc'):null});
  R('#8fbf94',138,120,2,20);box(134,129,9,2,'#f39dab');
  art(['.kk......','kggkk....','kgGggkk..','.kkgGggk.','...kkkkk.'],128,124,{k:'#5c8a66',g:'#9ccca0',G:'#7fac84'});
  art(['.....kk','..kkggk','.kggGgk','kgGggk.','kkkkk..'],140,121,{k:'#5c8a66',g:'#9ccca0',G:'#7fac84'});
  art([
   '....kkkkkkk....',
   '..kkrrrlrrrkk..',
   '.krrldddddlrrk.',
   '.krldrrrrrdlrk.',
   'krrdrldddlrdrrk',
   'krrdrdrrrdrdrrk',
   'kdrdrdrlddrdrdk',
   'klrrdrrddrrdrlk',
   '.klrrddddddrlk.',
   '.krllrrrrrllrk.',
   '..kkrlllllrkk..',
   '....kkkkkkk....'],132,109,{k:O,r:'#ee6e86',l:'#ffa4b4',d:'#c84a66'});
  /* an open box of assorted chocolates */
  box(89,119,38,14,'#e4748a');box(92,122,32,8,'#fff0ee','#d8909c');
  art(['bb...bb','bbbkbbb','bbkkkbb','b..k..b'],105,123,{b:'#f39dab',k:'#c85a74'});
  box(87,133,42,14,'#f39dab');R('#8a5a4a',89,135,38,10);
  const P={k:O,d:'#8a5a4a',D:'#6e4438',m:'#c08a72',w:'#fff0dc',W:'#e8d0b8',p:'#f39dab',P:'#d8647c',h:'#ffffff'};
  const C=[['.kk.kk.','kpPkppk','kphpppk','.kpppk.','..kpk..','...k...'],
   ['.kkkkk.','kmmwmmk','kmwmwmk','kwmmmwk','kmmmmmk','.kkkkk.'],
   ['..kkk..','.kwPwk.','kwhPwwk','kwwwwWk','kWwwWWk','.kkkkk.']];
  const Q=[['kkkkkkk','kmmmmmk','kwwmmmk','kmmwwmk','kmmmmwk','kkkkkkk'],
   ['.kkkkk.','kddhddk','kdmmmdk','kdmdmdk','kddmddk','.kkkkk.'],
   ['.kk.kk.','kwwkwwk','kwhwwwk','.kwwwk.','..kwk..','...k...']];
  C.forEach((r,n)=>art(r,92+n*11,132,P));Q.forEach((r,n)=>art(r,92+n*11,139,P));
  R('#e4748a',87,145,42,2);R('#fffaf2',104,145,8,2)}};

// March: cherry blossom and cheese fondue (limited), strawberry farm (stays)
{
const O='#4a2e26';
const spr=(rows,x,y,C,s=1)=>rows.forEach((r,j)=>[...r].forEach((c,i)=>{if(C[c])R(C[c],x+i*s,y+j*s,s,s)}));
const disc=(x,y,r,c)=>{for(let j=-r;j<=r;j++){const w=Math.round(Math.sqrt(r*r-j*j+r*.8));R(c,x-w,y+j,w*2+1,1)}};
const box=(x,y,w,h,c,o=O)=>{R(o,x+1,y,w-2,h);R(o,x,y+1,w,h-2);R(c,x+1,y+1,w-2,h-2)};
const blob=(x0,y0,w,h,f,o=O)=>{const P=new Map();for(let y=0;y<h;y++)for(let x=0;x<w;x++){const c=f(x,y);if(c)P.set(x+','+y,c)}
 if(o)for(const k of P.keys()){const [x,y]=k.split(',').map(Number);for(const [a,b] of [[1,0],[-1,0],[0,1],[0,-1]])if(!P.has((x+a)+','+(y+b)))R(o,x0+x+a,y0+y+b,1,1)}
 for(const [k,c] of P){const [x,y]=k.split(',').map(Number);R(c,x0+x,y0+y,1,1)}};
const el=(x,y,cx,cy,rx,ry)=>((x-cx)/rx)**2+((y-cy)/ry)**2<=1;
const drapes=(x,main,dk,lt,edge,tie)=>{for(const d of [1,-1])for(let j=16;j<80;j++){const w=j<50?Math.round(17-(j-16)*.28):j<56?7:Math.round(7+(j-56)*.34),px=d>0?x+11:x+81-w;
 R(O,px-1,j,w+2,1);R(main,px,j,w,1);for(let k=2;k<w-1;k+=6){R(dk,px+k,j,1,1);R(lt,px+k+2,j,2,1)}R(edge,d>0?px+w-2:px,j,2,1)}
 for(const a of [10,74])box(x+a,50,12,6,tie)};
const HEART=['.hh.hh.','hhhhhhh','hhhhhhh','.hhhhh.','..hhh..','...h...'];
const curtainShape=(x,main,dark,light,tie)=>{for(const [a,dir] of [[15,1],[65,-1]]){for(let j=26;j<66;j++){const t=Math.abs(j-50),w=j<50?14-Math.round((j-26)/5):9+Math.round(t/4),px=dir>0?x+a-1:x+a+13-w;R(O,px-1,j,w+2,1);R(main,px,j,w,1);R(dark,px+3,j,2,1);R(light,px+w-3,j,2,1)}
  R(O,dir>0?x+a-2:x+a+2,49,12,5);R(tie,dir>0?x+a-1:x+a+3,50,10,3)}};
const rod=(x,c)=>{R(O,x+11,19,70,9);R(c,x+12,20,68,7)};
const table=(top,cloth,leg,front)=>{for(const lx of [90,144]){R(O,lx-1,164,8,15);R(leg,lx,164,6,14)}
 box(84,145,72,9,top);box(86,153,68,14,cloth);front&&front()};


const grid=(n,m,dx,dy,f)=>{for(let j=0;j<m;j++)for(let i=0;i<n;i++)f(i*dx+(j%2)*(dx>>1),j*dy,i,j)};
/* ---- 벚꽃 (5★) ---- */
const flower=(x,y,a='#ffc2d4',b='#ffe3ec')=>spr(['.aa.aa.','abbabba','abbybba','.ayyya.','abbybba','abbabba','.aa.aa.'],x-3,y-3,{a,b,y:'#e8788f'});
const mini=(x,y,a='#ffc2d4')=>spr(['.a.a.','aaaaa','.aya.','aaaaa','.a.a.'],x-2,y-2,{a,y:'#e8788f'});
const petal=(x,y,c='#ff9fba')=>spr(['.pp','ppp','pp.'],x,y,{p:c});
const rnd_=(i,k)=>Math.abs(Math.sin(i*k)*43758.5453)%1;
const cloud=(list,lines)=>{for(const [a,b,r] of list)disc(a,b,r+1,lines);for(const [a,b,r] of list)disc(a,b,r,'#ffbfd2');for(const [a,b,r] of list)disc(a-2,b-2,r-4,'#ffd4e1')};
THEMES.sakura={name:'벚꽃',
 wall(){
  const mix=(a,b,t)=>'#'+[1,3,5].map(i=>Math.round(parseInt(a.substr(i,2),16)*(1-t)+parseInt(b.substr(i,2),16)*t).toString(16).padStart(2,'0')).join('');
  for(let y=0;y<200;y++)R(y<60?mix('#d3e7fb','#f3e6f5',y/60):mix('#f3e6f5','#ffdfe9',Math.min(1,(y-60)/48)),0,y,240,1);
  /* small petals only */
  const L=['...a.a.','..aaaaa','.aaaaaa','.aaaaa.','.aaba..','.ab....','.b.....'],M=L.map(r=>[...r].reverse().join(''));
  grid(8,5,30,19,(x,y,i,j)=>spr((i+j)%2?L:M,x+7,y+8,(i%4<2)?{a:'#ff9cbb',b:'#f0749a'}:{a:'#ffffff',b:'#ffb8cc'}));
  R('#e8707c',0,108,240,5);R('#ff98a0',0,108,240,1);R('#e8707c',0,124,240,3);for(let x=6;x<240;x+=30){box(x,104,7,32,'#e8707c','#a84a58');R('#ffd474',x+1,105,5,3)}},
 curtain(x){const cx=x+46,cy=47;
  /* round paper window with a blossom branch */
  disc(cx,cy,38,O);disc(cx,cy,37,'#c98a70');disc(cx,cy,31,'#e0a888');disc(cx,cy,27,'#fff8ee');disc(cx,cy,24,'#d8ecfc');
  for(let a=-24;a<=24;a+=12){const h=Math.round(Math.sqrt(576-a*a));if(h>2){R('#e8c4ac',cx+a,cy-h,1,h*2);R('#e8c4ac',cx-h,cy+a,h*2,1)}}
  for(let k=0;k<30;k++)R('#9a6a62',cx+22-k,cy-10+Math.round(k*.35+Math.sin(k/4)*2),2,2);for(let k=0;k<10;k++)R('#9a6a62',cx+8-Math.round(k*.3),cy-4+k,2,1);
  for(const [a,b] of [[18,-13],[6,-6],[-4,0],[4,9],[-9,3]])flower(cx+a,cy+b);for(const [a,b] of [[13,-2],[1,-12],[-14,8]])mini(cx+a,cy+b,'#ff9fba');
  /* lantern hung beside it */
  R(O,x+80,8,1,18);box(x+73,25,15,5,'#8a5a5a');blob(x+72,29,17,18,(i,j)=>el(i,j,8,8.5,8,9)?(j%5===4?'#ffd9a0':'#fff0c8'):null);flower(x+80,37,'#ff9fba','#ffc2d4');box(x+75,46,11,4,'#8a5a5a');R('#e8707c',x+80,50,2,8)},
 decor(x){const c=x+118,cy=50;
  /* a pink paper umbrella, open behind the tree rail */
  R('#9a6a5c',c-1,cy,3,62);box(c-3,108,7,12,'#c98a70','#8a5a4a');
  disc(c,cy,40,'#a8506a');disc(c,cy,39,'#ff8fab');disc(c,cy,31,'#ffd4e1');disc(c,cy,29,'#ff9fb8');
  for(let k=0;k<12;k++){const t=k*Math.PI/6;for(let r=7;r<39;r++)R(r<30?'#e87894':'#d86884',Math.round(c+Math.cos(t)*r),Math.round(cy+Math.sin(t)*r),1,1)}
  disc(c,cy,7,'#a8506a');disc(c,cy,6,'#fff4f6');disc(c,cy,3,'#e87894');
  for(let k=0;k<6;k++){const t=k*Math.PI/3+.26;flower(Math.round(c+Math.cos(t)*19),Math.round(cy+Math.sin(t)*19),'#ffffff','#fff0f5')}
  for(const [a,b] of [[-46,30],[44,70],[-40,88],[38,18]])petal(c+a,cy+b-30)},
 cab(x){R(O,x,135,56,1);R('#e8b89c',x,136,56,4);R('#c98a70',x,140,56,30);R('#a86a58',x,140,1,30);box(x+5,144,46,22,'#f6e2d0','#a86a58');
  for(let a=13;a<50;a+=9)R('#d8a890',x+a,146,2,18);R('#d8a890',x+7,154,42,2);flower(x+28,155,'#ff9fba','#ffc2d4')},
 floor(x){const i=((x/20)%2+2)%2;for(let r=0;r<3;r++){R((i+r)%2?'#dcae8c':'#e8c0a0',x,GROUND+r*10,20,10);R('#b8846a',x,GROUND+r*10+9,20,1)}R('#b8846a',x+i*9,GROUND,1,10);petal(x+4+i*9,GROUND+3+i*12);petal(x+13-i*7,GROUND+22,'#ffc2d4')},
 table(){for(const a of [92,142]){R(O,a-1,166,8,13);R('#a86a58',a,166,6,12)}box(84,147,72,8,'#f6e2d0');blob(86,154,68,17,(i,j)=>j>15?null:(j>12?'#fff4f6':(i%14<2?'#ff9fba':'#ff7f9c')));for(let a=93;a<150;a+=14)mini(a,161,'#fff0f5');
  /* hanami bento, dango and tea */
  box(89,130,28,17,'#5a3a42');box(91,132,24,6,'#fff6ea');for(const [a,c] of [[94,'#ffb3c6'],[101,'#ffe09a'],[108,'#b9dba0']]){disc(a,135,2,c)}for(const [a,c] of [[95,'#ff9a70'],[103,'#fff'],[110,'#e8707c']])disc(a,142,3,c);
  R('#d8a060',130,128,1,19);for(const [b,c] of [[130,'#ffb3c6'],[136,'#fff'],[142,'#b9dba0']]){disc(130,b,4,O);disc(130,b,3,c)}
  box(139,135,11,12,'#9ccca0');R('#e4f4e0',141,137,7,2);mini(147,128,'#ff9fba')}};
/* ---- 치즈 나라에 퐁당 빠진 초코 퐁듀 (5★) ---- */
const Y='#fdeec4',P='#b38e84',B='#644d47',Y2='#f8dea4',Y3='#efc980',Y4='#dcad66',P2='#d4b7ae',P3='#967269',B2='#86675d',W='#fffcf0';
const hole=(x,y,r)=>{disc(x,y,r,Y4);if(r>1)disc(x,y+1,r-1,Y3)};
const HB=['.pp.pp.','ppppppp','.ppppp.','..ppp..','...p...'];
const cube=(x,y,w,c=B,t=B2)=>{box(x,y,w,w,c,B);R(t,x+2,y+2,w-4,3);R(t,x+2,y+2,3,w-6);const m=x+(w>>1),e=y+(w>>1);R(W,m-5,e,2,3);R(W,m+3,e,2,3);R(W,m-1,e+4,3,1);R(P,m-8,e+4,2,1);R(P,m+6,e+4,2,1)};
const house=(x,y,w,h,roof)=>{box(x,y,w,h,Y3,B2);for(let j=0;j<9;j++){const v=Math.round(j*(w/2+3)/9);R(B2,x+(w>>1)-v-1,y-9+j,v*2+3,1);R(roof,x+(w>>1)-v,y-9+j,v*2+1,1)}box(x+(w>>1)-3,y+h-9,7,9,B2,B);hole(x+3,y+4,1);hole(x+w-4,y+5,2)};
THEMES.fondue={name:'치즈 나라에 퐁당 빠진 초코 퐁듀',
 wall(){R(Y,0,0,240,200);
  /* tiny cheese wedges and chocolate hearts, all the way down to the drawers */
  grid(8,6,30,22,(x,y,i,j)=>{if((i+j)%2)spr(['.....aa','...aaaa','.aaaaaa','aaaaaaa','aabaaba','aaaaaaa'],x+5,y+8,{a:Y3,b:Y4});else spr(['aa.aa','aaaaa','.aaa.','..a..'],x+6,y+9,{a:P2})})},
 curtain(x){const cx=x+46,HB=['.pp.pp.','ppppppp','.ppppp.','..ppp..','...p...'];
  /* an arched window framed in chocolate squares and cheese */
  blob(x+10,12,72,66,(i,j)=>el(i,Math.min(j,35),35.5,35,36,35)?B2:null,B);
  for(let t=0;t<=12;t++){const a=Math.PI+t*Math.PI/12,px=Math.round(cx+Math.cos(a)*31.5),py=Math.round(47+Math.sin(a)*31.5);box(px-3,py-3,7,7,t%2?B:P3,B);R(P2,px-1,py-1,2,1)}
  for(let j=54;j<74;j+=9)for(const px of [x+11,x+74]){box(px,j,7,7,(j/9)%2?B:P3,B);R(P2,px+2,j+2,2,1)}
  blob(x+18,18,56,56,(i,j)=>el(i,Math.min(j,27),27.5,27,28,27)?Y3:null,B);
  blob(x+21,21,50,53,(i,j)=>el(i,Math.min(j,24),24.5,24,25,24)?(j<18?'#eeddd8':j<32?'#f6e6dc':j<43?'#fbeedc':Y):null,B);
  for(const [a,b,w] of [[29,40,13],[32,37,6],[49,51,14],[53,48,7]])R(W,x+a,b,w,4);
  for(const [a,b] of [[34,30],[59,33],[39,56],[61,61]]){R(W,x+a-1,b,3,1);R(W,x+a,b-1,1,3)}
  R(W,cx-1,21,2,50);R(W,x+22,47,48,2);
  /* sill with a little pot of cheese and two chocolates */
  box(x+10,70,72,6,W,B);R(Y3,x+12,73,68,2);
  blob(x+38,61,17,10,(i,j)=>i>=j*.4&&i<=16-j*.4?(i<4?P2:P):null,B);R(Y3,x+39,60,15,3);disc(x+43,60,2,W);R(Y3,x+44,62,2,4);
  for(const [a,c] of [[27,B],[58,B2]]){spr(['.kk.kk.','kccckck','kcwcccc','kcccccc','.kcccc.','..kcc..','...k...'].map(r=>r),x+a,63,{k:B,c,w:P2})}
  /* long drapes, edged in cream lace */
  for(const d of [1,-1])for(let j=12;j<90;j++){const w=j<53?Math.round(13-(j-12)*.2):j<59?5:Math.round(5+(j-59)*.27),px=d>0?x+4:x+88-w;
   R(B,px-1,j,w+2,1);R(P,px,j,w,1);for(let k=2;k<w-1;k+=6){R(P3,px+k,j,1,1);R(P2,px+k+2,j,2,1)}R(Y,d>0?px+w-2:px,j,2,1);if(j%4<2)R(Y,d>0?px+w:px-1,j,1,1)}
  for(let k=0;k<12;k+=4){disc(x+6+k,90,2,Y);disc(x+75+k,90,2,Y)}
  for(const a of [3,78]){box(x+a,53,11,6,Y3,B);spr(HB,x+a+2,54,{p:P3})}
  /* chocolate dripping along the rail, a big ribbon on top */
  box(x+1,4,90,7,B,B);R(B2,x+3,6,86,2);for(let k=0;k<88;k+=9){const h=[2,4,3,5,2][(k/9)%5];R(B,x+3+k,10,6,h);disc(x+6+k,10+h,3,B)}
  spr(['bbb.....bbb','bwbbb.bbbbb','bbbbbkbbbbb','bbbbkkkbbbb','bbbb.k.bbbb','...bb.bb...','..bb...bb..','..b.....b..'],x+35,2,{b:P,k:P3,w:P2},2)},
 decor(x){const c=x+118;
  /* 퐁당: chocolates taking a bath in the cheese pot */
  for(const [a,b,r] of [[-30,46,4],[-22,32,2],[29,40,3],[35,56,2],[20,24,3],[-36,62,2]]){disc(c+a,b,r+1,Y4);disc(c+a,b,r,Y2);R(W,c+a-1,b-1,1,1)}
  cube(c-10,30,23);for(const [a,b] of [[-15,30],[16,27]]){R(B2,c+a,b,2,6)}
  cube(c-29,49,18,B2,P3);spr(['.p.','pyp','.p.'],c-22,46,{p:P2,y:W},2);
  cube(c+13,51,17,W,Y2);R(B,c+17,59,2,3);R(B,c+24,59,2,3);R(B,c+20,63,3,1);
  blob(c-34,66,69,15,(i,j)=>{const top=5-Math.abs(Math.sin(i/68*Math.PI*7))*4;return j>=top&&el(i,Math.min(j,7),34,7,35,9)?(j<top+3?W:Y3):null},Y4);
  box(c-38,74,77,9,P2,B);
  blob(c-34,82,69,24,(i,j)=>i>=j*.55&&i<=68-j*.55?(j>19?P3:i<10+j*.4?P2:P):null,B);
  for(const d of [-1,1]){box(c+d*42-5,75,11,7,B2,B)}
  for(const [a,h] of [[-28,9],[-19,4],[21,7],[29,3]]){R(Y3,c+a,74,6,h);disc(c+a+3,74+h,3,Y3);R(W,c+a+1,75,1,h-1)}
  spr(HB,c-7,88,{p:Y},2);for(const a of [-24,21]){R(B,c+a,106,5,6);R(B2,c+a+1,106,3,5)}},
 cab(x){R(B,x,135,56,1);R(W,x,136,56,4);R(P,x,140,56,30);R(B,x,140,1,30);box(x+5,144,46,23,P2,P3);
  blob(x+14,147,29,17,(i,j)=>j>=(1-i/28)*9?(j<(1-i/28)*9+3?W:Y3):null,B);for(const [a,b,r] of [[34,156,3],[24,159,2],[38,149,1]])hole(x+a,b,r)},
 floor(x){const i=((x/20)%2+2)%2;for(let r=0;r<3;r++)R((i+r)%2?B:B2,x,GROUND+r*10,20,10);R(Y3,x,GROUND,20,2);spr(HB,x+7,GROUND+((i)?14:22),{p:P})},
 table(){for(const a of [92,142]){R(O,a-1,166,8,13);R(B2,a,166,6,12)}box(84,147,72,8,W);blob(86,154,68,18,(i,j)=>{const h=13+Math.round(Math.abs(Math.sin(i/68*Math.PI*6))*4);return j>h?null:j>=h-2?W:(i%12<2?P3:P)},B);
  /* a little pot and things to dip */
  R('#c99a6b',117,128,2,10);box(113,126,10,9,Y,B);box(103,135,30,4,P2,B);blob(105,138,26,10,(i,j)=>i>=j*.5&&i<=25-j*.5?P:null,B);R(Y3,106,133,24,2);
  for(const [a,c] of [[91,P2],[143,B2]]){R('#c99a6b',a+4,128,1,19);box(a,129,10,10,c,B)}}};
/* ---- 딸기 농장 (4★): drawn like the club members' themes ---- */
const berry=(x,y)=>spr(['..k.k.k..','.kgggggk.','krrrgrrrk','krwrrryrk','krrryrrrk','.kyrrryk.','..krrrk..','...krk...','....k....'],x,y,{k:O,g:'#7fc86a',r:'#ff5f74',w:'#ffd0d8',y:'#ffe09a'});
const bloom=(x,y)=>spr(['.w.w.','wwwww','.wyw.','wwwww','.w.w.'],x,y,{w:'#fff',y:'#ffd34f'});
THEMES.berry={name:'딸기 농장',
 wall(){R('#fff0ee',0,0,240,200);for(let x=0;x<240;x+=16)R('#ffe4e2',x,0,8,140);grid(6,4,40,32,(x,y,i,j)=>{berry(x+4,y+8);bloom(x+24,y+22)})},
 curtain(x){curtainShape(x,'#a8d88c','#86c070','#cfeeb8','#ff5f74');rod(x,'#8fce78');for(let i=0;i<7;i++)disc(x+17+i*10,27,4,'#fff');for(const a of [15,65])berry(x+a+2,46)},
 decor(x){
  /* shelf of strawberry goods under a bunting */
  for(let i=0;i<6;i++){const a=x+84+i*12,b=6+[0,3,5,5,3,0][i];for(let j=0;j<9;j++){const w=10-j;R(i%2?'#ff5f74':'#8fce78',a+(j>>1),b+j,w,1)}R(O,a,b-1,11,1)}
  box(x+86,66,66,6,'#e8bc80');for(const a of [94,140]){R(O,x+a,72,6,10);R('#c99460',x+a+1,72,4,9)}
  /* jam jar, basket, milk */
  box(x+91,50,16,16,'#ff7f90');box(x+90,45,18,6,'#fff');R('#ff5f74',x+92,47,14,1);box(x+94,55,10,8,'#fff');berry(x+95,55);
  for(const [a,b] of [[111,45],[119,42],[127,45],[115,50],[123,50]])berry(x+a,b);box(x+109,55,30,4,'#e8b060');R(O,x+111,59,26,7);R('#dca45c',x+112,59,24,6);for(let a=113;a<136;a+=5)R('#c98a48',x+a,59,2,6);
  box(x+141,48,11,18,'#ffd0d8');R('#fff',x+143,50,2,13);box(x+142,44,9,5,'#8fce78')},
 cab(x){R('#e8bc80',x,136,56,4);R(O,x,135,56,1);R('#c99460',x,140,56,30);R(O,x,140,1,30);box(x+6,144,44,22,'#e8bc80','#8a5a3a');for(let a=17;a<48;a+=11)R('#c08a54',x+a,146,1,18);berry(x+24,150)},
 floor(x){for(let r=0;r<3;r++){const p=((x/20+r)%2+2)%2;R(p?'#c4e8a4':'#a8d88c',x,GROUND+r*10,20,10);if(p)bloom(x+7,GROUND+r*10+2)}},
 table(){table('#fff','#ff8a9a','#f4e0e6',()=>{for(let i=0;i<9;i++)disc(90+i*8,167,4,'#fff');berry(115,155);box(96,130,20,15,'#fff0f4');R('#ff5f74',96,137,21,3);for(const a of [97,106])berry(a,123);box(126,132,12,13,'#ffd0d8');box(128,128,8,5,'#8fce78')})}};
}
{const cache=new Map(),PAD=60,isO=(d,q)=>d[q]===74&&d[q+1]===46&&d[q+2]===38;
const soften=(key,draw)=>{let c=cache.get(key);if(c)return c;
 c=document.createElement('canvas');c.width=240+PAD*2;c.height=200;const q=c.getContext('2d'),plain=g.fillRect;
 g.fillRect=(x,y,w,h)=>{q.fillStyle=g.fillStyle;q.fillRect(x+PAD,y,w,h)};try{draw()}finally{delete g.fillRect}
 const W=c.width,img=q.getImageData(0,0,W,200),d=img.data,src=d.slice();
 for(let y=0;y<200;y++)for(let x=0;x<W;x++){const p=(y*W+x)*4;if(!src[p+3]||!isO(src,p))continue;
  let best=null,score=-1;for(let r=1;r<=3&&!best;r++)for(let j=-r;j<=r;j++)for(let i=-r;i<=r;i++){const u=x+i,v=y+j;if(u<0||v<0||u>=W||v>=200)continue;const n=(v*W+u)*4;if(!src[n+3]||isO(src,n))continue;
    const a=src[n],b=src[n+1],e=src[n+2],s=Math.max(a,b,e)-Math.min(a,b,e)+(255-(a*.3+b*.59+e*.11))*.35;if(s>score){score=s;best=[a,b,e]}}
  if(best){d[p]=best[0]*.74;d[p+1]=best[1]*.66;d[p+2]=best[2]*.7}}
 q.putImageData(img,0,0);cache.set(key,c);return c};
for(const t of ['shrine','chiri','kira','val','sakura','fondue']){const T=THEMES[t],{wall,curtain,decor,cab,floor,table}=T;
 T.wall=()=>g.drawImage(soften(t+'w',wall),-PAD,0);
 for(const [k,f] of [['curtain',curtain],['decor',decor],['cab',cab]])T[k]=x=>g.drawImage(soften(t+k,()=>f(0)),Math.round(x)-PAD,0);
 T.floor=x=>{const n=((x/20)%12+12)%12;g.drawImage(soften(t+'f'+n,()=>floor(n*20)),x-n*20-PAD,0)};
 T.table=()=>g.drawImage(soften(t+'t',table),-PAD,0);T.line=({shrine:'#8884bc',kira:'#a7a3b4'})[t]||'#c98488'}}
THEMES.reisen=REISEN;
})();

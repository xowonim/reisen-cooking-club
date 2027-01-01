// school store: capsule machine, and decorating the club room with the parts won there
(()=>{
const O='#4a2e26';
const disc=(x,y,r,c)=>{for(let j=-r;j<=r;j++){const w=Math.round(Math.sqrt(r*r-j*j+r*.8));R(c,x-w,y+j,w*2+1,1)}};
const box=(x,y,w,h,c,o=O)=>{R(o,x+1,y,w-2,h);R(o,x,y+1,w,h-2);R(c,x+1,y+1,w-2,h-2)};
const PARTS=['wall','floor','table','decor','curtain','cab'],PNAME={wall:'벽지',floor:'바닥재',table:'테이블',decor:'벽장식',curtain:'커튼',cab:'서랍'};
const FOUR=['siryu','atsushi','mamoru','art','yuta',...(new Date()>=new Date(2027,2,1,9)?['berry']:[])],THREE=['box','school','ramen','konbini','lab','studio'],SETS=['reisen','shrine','chiri','val','kira','sakura','fondue',...FOUR,...THREE];
const PRICE=100,TEN=1000,RATE4=.15,BACK={3:10,4:20,5:30};
const FIVE_ALL=['shrine','chiri','val','kira','sakura','fondue'],LIM={5:.1,4:.3},now_=()=>new Date();
// the limited capsule runs January and February, each with its own two 5-star themes; evOn is January alone
const EVENTS=[{from:new Date(2027,0,1,9),to:new Date(2027,1,1),five:['shrine','chiri'],name:'새해 인사',date:'1/1 ~ 1/31',top:'#fff6e0',body:['#f4b4bc','#f08a94','#f8a8b0','#d06a78']},
 {from:new Date(2027,1,1,9),to:new Date(2027,2,1),five:['val','kira'],name:'발렌타인데이',date:'2/1 ~ 2/28',top:'#fff0f4',body:['#f8c4d0','#c97a8c','#e09aaa','#8a4a5c']},
 {from:new Date(2027,2,1,9),to:new Date(2027,3,1),five:['sakura','fondue'],name:'봄 나들이',date:'3/1 ~ 3/31',top:'#fff8ee',body:['#ffc8d8','#e88aa0','#f4a8bc','#a85a72']}];
const event=()=>{const d=now_();return EVENTS.find(e=>d>=e.from&&d<e.to)};
const evOn=()=>event()===EVENTS[0];window.evOn=evOn;window.febOn=()=>event()===EVENTS[1];
// event banners: a popup the first time the game is open during an event, and a small one over the title screen
const BANNERS=[{key:'ny27pop',pre:'ny',name:'새해 인사',date:'1.1 ~ 1.31'},{key:'val27pop',pre:'val',name:'발렌타인데이',date:'2.1 ~ 2.28'},{key:'bom27pop',pre:'bom',name:'봄 나들이',date:'3.1 ~ 3.31'}];
const popped={},seenPop=k=>{try{return !!localStorage.getItem(k)}catch(e){return false}};
function nyView(){const E=event(),B=E&&BANNERS[EVENTS.indexOf(E)],h1=document.querySelector('h1'),st=$('stage');let m=$('nymini');
 if(!B||state!=='title'){if(m)m.hidden=true}
 else{if(!m){m=document.createElement('img');m.id='nymini';m.style.cursor='pointer';m.onclick=()=>{const E=event(),B=E&&BANNERS[EVENTS.indexOf(E)];if(B&&!$('ny'))eventCard(B)};st.appendChild(m)}
  if(m.dataset.pre!==B.pre){m.dataset.pre=B.pre;m.src=B.pre+'-mini.png';m.alt='기간 한정 '+B.name+' '+B.date}
  m.hidden=false;if(innerHeight<=730)h1.style.top='38px';
  m.style.height=Math.max(0,Math.min(44,st.getBoundingClientRect().top-h1.getBoundingClientRect().bottom-9))+'px'}
 if(B&&state==='title'&&!popped[B.key]&&!seenPop(B.key)&&!$('ny')){popped[B.key]=true;eventCard(B)}}
// the card for the running event; its picture leads to that event's capsule machine
function eventCard(B){
 const d=document.createElement('div');d.id='ny';d.setAttribute('role','dialog');d.setAttribute('aria-label',B.name+' 이벤트');
 d.innerHTML='<div><img src="'+B.pre+'-banner.png" alt="'+B.name+' 한정 뽑기로 가기" role="button" tabindex="0" style="cursor:pointer"><button type="button">닫기</button></div>';
 const shut=()=>{try{localStorage.setItem(B.key,'1')}catch(e){}d.remove()};
 d.querySelector('button').onclick=shut;
 d.querySelector('img').onclick=()=>{shut();if(state!=='title'||!event())return;audio();lim=true;go('store')};
 document.body.appendChild(d)}
window.nyView=nyView;
// New Year's money: once, for whoever opens the game on January 1st
function newYearMoney(){
 const d=new Date();if(d.getFullYear()!==2027||d.getMonth()!==0||d.getDate()!==1||$('sebae'))return;
 try{if(localStorage.getItem('ny27money'))return}catch(e){return}
 const v=document.createElement('div');v.id='sebae';v.setAttribute('role','dialog');v.setAttribute('aria-label','세뱃돈');
 v.innerHTML='<div><h3>새해 복 많이 받으세요!</h3><img src="'+A.coin+'" alt=""><p>세뱃돈 5000원</p><button type="button">받기</button></div>';
 v.querySelector('button').onclick=()=>{try{if(!localStorage.getItem('ny27money')){localStorage.setItem('ny27money','1');shop.money+=5000;keepShop();coins()}}catch(e){}v.remove();audio();beep(988);beep(1319,.1,.08);beep(1568,.14,.16)};
 document.body.appendChild(v)}
newYearMoney();document.addEventListener('visibilitychange',()=>{if(!document.hidden)newYearMoney()});
// an app left open across 9 o'clock still gets them
addEventListener('resize',nyView);document.addEventListener('visibilitychange',()=>{if(!document.hidden)nyView()});setInterval(()=>{if(state==='title')nyView()},20000);
let lim=false;
const stars=t=>FIVE_ALL.includes(t)?5:FOUR.includes(t)?4:3;
const deco={own:{},use:{}};
try{Object.assign(deco,JSON.parse(localStorage.getItem('deco1')||'{}'))}catch(e){}
const keep=()=>{try{localStorage.setItem('deco1',JSON.stringify(deco))}catch(e){}};
const has=(t,p)=>t==='reisen'||!!deco.own[t+'.'+p];
// the Valentine's screens are always in the Valentine room, whatever she has set up
const using=p=>window.vroom&&window.vroom()?'val':deco.use[p]&&has(deco.use[p],p)&&THEMES[deco.use[p]]?deco.use[p]:'reisen';
const themeName=t=>THEMES[t].name+(/^(벚꽃|기본|낡은 교실|골판지|시류|아츠시|마모루|아트|유타)$/.test(THEMES[t].name)?' 테마':'');
const partName=(t,p)=>themeName(t)+' '+PNAME[p];

// ---- the room, drawn from whichever parts are in use ----
const walls={};
function wallOf(t){
 if(!walls[t]){const plain=R;
  // things thrown past one side of the wallpaper come back in from the other, so it scrolls without a seam
  R=(c,x,y,w,h)=>{plain(c,x,y,w,h);if(w<240){if(x<0)plain(c,x+240,y,w,h);if(x+w>240)plain(c,x-240,y,w,h)}};
  THEMES[t].wall();R=plain;
  const c=document.createElement('canvas');c.width=240;c.height=200;c.getContext('2d').drawImage($('c'),0,0);walls[t]=c}
 return walls[t]}
const window_=x=>{R(O,x+18,24,56,46);R('#bfe8ff',x+21,27,50,40);R('#fff',x+28,36,14,5);R('#fff',x+32,33,7,4);R(O,x+45,27,2,40)};
bg=()=>{
 const w=wallOf(using('wall'));loop(0,240,.3,x=>g.drawImage(w,Math.round(x),0));
 const C=THEMES[using('curtain')],D=THEMES[using('decor')],B=THEMES[using('cab')],F=THEMES[using('floor')];
 loop(0,150,.3,x=>{window_(x);C.curtain(x)});
 // only the kitchen wallpapers come with tiles
 if(['reisen','siryu'].includes(using('wall')))loop(0,16,.6,x=>{R('#fffaf6',x,108,15,15);R('#fffaf6',x,124,15,15)});
 loop(0,150,.3,x=>D.decor(x));
 loop(0,56,.6,x=>B.cab(x));
 loop(0,20,1,(x,i)=>{g.save();g.translate(Math.round(x)-i*20,0);F.floor(i*20);g.restore()});
 R(F.line||O,0,GROUND,240,2)};
const tableNow=()=>{const t=using('table');t==='reisen'?THEMES.reisen.table():THEMES[t].table()};
const taste0=tasteDraw;
tasteDraw=put=>taste0((k,x,y,s)=>k==='table'&&using('table')!=='reisen'?tableNow():put(k,x,y,s));

// ---- thumbnails of the parts, cut from the drawn themes ----
const thumbs={};
function thumb(t,p){const key=t+'.'+p;if(thumbs[key])return thumbs[key];
 g.save();const T=THEMES[t],c=document.createElement('canvas'),q=c.getContext('2d');
 if(p==='wall'||p==='floor'){ // surfaces fill their picture
  let a;if(p==='wall'){g.drawImage(wallOf(t),0,0);a=t==='art'||t==='lab'?[0,0,60,60]:[84,4,60,60]}else{for(let x=0;x<80;x+=20)T.floor(x);a=[0,170,44,30]}
  c.width=a[2];c.height=a[3];q.drawImage($('c'),...a,0,0,a[2],a[3])}
 else{ // everything else is cut out on its own, with nothing behind it, and centred
  g.clearRect(0,0,240,200);p==='curtain'?T.curtain(0):p==='decor'?T.decor(0):p==='cab'?T.cab(0):T.table();
  const d=g.getImageData(0,0,240,200).data;let l=240,r=0,u=200,v=0;
  for(let y=0;y<200;y++)for(let x=0;x<240;x++)if(d[(y*240+x)*4+3]){l=Math.min(l,x);r=Math.max(r,x);u=Math.min(u,y);v=Math.max(v,y)}
  const w=r-l+1,h=v-u+1,n=Math.max(w,h)+4;c.width=c.height=n;q.drawImage($('c'),l,u,w,h,(n-w)>>1,(n-h)>>1,w,h)}
 g.restore();return thumbs[key]=c.toDataURL()}
const forget=()=>{clearThemeText();for(const k in walls)delete walls[k];for(const k in thumbs)delete thumbs[k]};
// lettering on the themes is cached, so redraw it once the pixel fonts have arrived
if(document.fonts)Promise.all([document.fonts.load('28px PixelFull13','아이리'),document.fonts.load('15px DanpungSaemmul','떠든')]).then(forget,()=>{});

// ---- the store ----
const txt=(s,x,y,px,c)=>{const f=px+"px 'DanpungSaemmul',sans-serif",m=document.createElement('canvas');let q=m.getContext('2d');q.font=f;m.width=Math.ceil(q.measureText(s).width)+4;m.height=px+6;q=m.getContext('2d');q.font=f;q.fillStyle=c;q.textBaseline='middle';q.fillText(s,2,m.height/2);
 const d=q.getImageData(0,0,m.width,m.height);for(let k=3;k<d.data.length;k+=4)d.data[k]=d.data[k]>90?255:0;q.putImageData(d,0,0);g.drawImage(m,Math.round(x-m.width/2),Math.round(y-m.height/2))};
const store=()=>{R('#f4f7fb',0,0,240,200);for(let x=0;x<240;x+=48)R('#e6ecf4',x,0,1,170);
  /* ceiling with downlights */
  R('#cfd8e6',0,0,240,9);R('#aab6c8',0,9,240,1);for(const x of [34,94,154,214]){R('#fffbe0',x-7,6,14,4);R('rgba(255,244,190,.25)',x-10,10,20,3)}
  R('#7fd0c4',0,146,240,4);
  /* glass-door drink fridge */
  box(5,30,54,140,'#dfe6ef','#3a4a66');R('#2f4a70',8,45,48,17);R('#8fe0ff',13,51,38,3);box(8,64,48,100,'#d6f2fa','#6a86a8');
  for(let r=0;r<3;r++){const y=68+r*31;for(let k=0;k<5;k++){const x=11+k*9,c=['#e8505f','#4a90d8','#ffb028','#5aa85a','#a878d8','#ff8fb0'][(r+k)%6];R(c,x,y+4,7,17);R('#fff',x+2,y,3,4);R('#fff',x+1,y+11,5,4)}R('#8aa8c4',9,y+22,46,2);R('#fff',9,y+24,46,1)}
  R('rgba(255,255,255,.55)',13,67,3,94);R('rgba(255,255,255,.35)',20,67,2,94);R('#3a4a66',31,64,2,100);R('#3a4a66',27,105,2,16);R('#3a4a66',35,105,2,16);
  /* wall shelves with lit strips */
  box(68,32,80,92,'#ffffff','#8a98b0');for(const y of [60,90,120]){R('#c9d4e4',70,y,76,3);R('#fff6c0',70,y+3,76,1)}
  for(let k=0;k<4;k++){const x=72+k*18;box(x,44,15,16,'#ffe8c4','#b88a5a');disc(x+7,52,5,['#e8b060','#c6e08a','#d8904a','#f0c070'][k]);R('#fff',x+3,46,9,2)}
  for(let k=0;k<6;k++){const x=72+k*12,c=['#ff8fb0','#7fd0c4','#ffd34f','#8fb8f0'][k%4];box(x,70,11,20,c,'#5a6a86');R('#fff',x+2,76,7,7)}
  for(let k=0;k<4;k++){const x=72+k*18;box(x,103,16,17,['#8fb8f0','#ff8fb0','#7fd0c4','#ffd34f'][k],'#5a6a86');R('#fff',x+3,108,10,5)}
  /* glossy floor */
  R('#dfe5ee',0,170,240,30);for(let x=0;x<240;x+=30)R('#c8d0de',x,170,1,30);R('#c8d0de',0,185,240,1);for(let x=8;x<240;x+=60){R('rgba(255,255,255,.8)',x,174,3,8);R('rgba(255,255,255,.8)',x+5,176,1,6)}R('#8a98b0',0,170,240,1);
  /* a clean counter with a glass showcase and a touch-screen till */
  box(52,140,102,40,'#ffffff','#3a4a66');R('#7fd0c4',53,141,100,5);box(58,150,66,24,'#d6f2fa','#6a86a8');R('#fff',60,152,3,20);
  for(let k=0;k<4;k++){const x=66+k*15;box(x,163,12,8,'#e8b060','#b07830');R(['#e8505f','#5aa85a','#fff6c0','#ff8fb0'][k],x+2,165,8,2);box(x+1,155,10,6,'#ffd9a0','#b07830')}
  R('#3a4a66',136,132,3,9);box(126,116,24,18,'#3a4a66');R('#8fe0ff',129,119,18,12);R('#fff',131,121,8,2);R('#fff',131,125,13,2);
  machines()};
const plainMachine=()=>{
  /* the capsule machine with its sign */
  box(160,28,72,20,'#ffffff','#3a4a66');R('#7fd0c4',162,44,68,2);txt('일반 뽑기',196,36,15,O);R(O,176,48,2,7);R(O,214,48,2,7);
  box(171,55,50,9,'#ff7f9f');disc(196,89,28,O);disc(196,89,26,'#dff4ff');
  const C=['#ff7f9f','#ffd34f','#7fd0b0','#8fb8f0','#c6a6f0'];[[182,103],[196,106],[210,103],[186,91],[200,93],[213,89],[179,86],[193,80],[206,79]].forEach(([x,y],i)=>{disc(x,y,7,O);disc(x,y,6,'#fffaf6');for(let j=0;j<=6;j++){const w=Math.round(Math.sqrt(36-j*j+5));R(C[i%5],x-w,y+j,w*2+1,1)}R('#fff',x-3,y-4,2,2)});R('#fff',177,72,4,8);
  box(166,114,60,62,'#ff7f9f');R('#ff9db5',169,116,54,3);disc(183,134,9,O);disc(183,134,8,'#fffaf6');R('#cfd4dc',177,133,13,3);box(197,142,23,22,'#4a2e26');disc(208,156,5,'#ffd34f');R('#fffaf6',203,151,11,5);box(172,175,48,5,'#d85c7c');};

const tri=(y,d)=>{for(let j=0;j<6;j++){const w=d>0?11-j*2:1+j*2;R(O,196-(w>>1),y+j,w,1)}};
const limMachine=()=>{const E=event()||EVENTS[0],[c1,c2,c3,c4]=E.body;box(160,28,72,20,E.top,'#8a6a5a');R(c1,162,44,68,2);txt(E.name,196,37,15,O);R(O,176,48,2,7);R(O,214,48,2,7);
  box(171,55,50,9,'#ffd34f');disc(196,89,28,O);disc(196,89,26,'#fff1f3');const C=['#f08a94','#ffffff','#ffd34f','#ffb0c4','#8fc8a0'];[[182,103],[196,106],[210,103],[186,91],[200,93],[213,89],[179,86],[193,80],[206,79]].forEach(([x,y],i)=>{disc(x,y,7,O);disc(x,y,6,'#fffaf6');for(let j=0;j<=6;j++){const w=Math.round(Math.sqrt(36-j*j+5));R(C[i%5],x-w,y+j,w*2+1,1)}R('#fff',x-3,y-4,2,2)});R('#fff',177,72,4,8);
  box(166,114,60,62,c2);R(c3,169,116,54,3);disc(183,134,9,O);disc(183,134,8,'#fffaf6');R('#ffd34f',177,133,13,3);box(197,142,23,22,'#4a2e26');disc(208,156,5,'#ffffff');R('#ffd34f',203,151,11,5);box(172,175,48,5,c4);
  for(const [x,y] of [[170,168],[222,126],[172,122]]){R('#fff',x-2,y,5,1);R('#fff',x,y-2,1,5)}
  txt(E.date,196,21,11,O)};
// the two machines slide past each other when she changes them
const SLIDE=360,AREA=[154,16,84,166];let slide=null;
const snap=k=>{g.save();g.clearRect(0,0,240,200);(k?limMachine:plainMachine)();const c=document.createElement('canvas');c.width=240;c.height=200;c.getContext('2d').drawImage($('c'),0,0);g.restore();return c};
const machines=()=>{const on=lim&&event();
 if(slide){const t=Math.min(1,(performance.now()-slide.t0)/SLIDE),e=1-Math.pow(1-t,3),h=AREA[3],d=slide.dir;
  g.save();g.beginPath();g.rect(...AREA);g.clip();g.drawImage(slide.from,0,Math.round(-d*e*h));g.drawImage(slide.to,0,Math.round(d*(1-e)*h));g.restore();
  if(t>=1)slide=null}
 else(on?limMachine:plainMachine)();
 if(event()){tri(9,-1);tri(184,1)}};
// swipe the machine up or down (or tap a triangle) to change it
{const st=$('stage');let y0=null;const flipLim=(dir)=>{if(window.rolling||results||slide||!event())return;const from=snap(lim);lim=!lim;slide={from,to:snap(lim),t0:performance.now(),dir};beep(660,.06);beep(880,.08,.06);draw();ui()};
 st.addEventListener('pointerdown',e=>{y0=state==='store'&&event()?e.clientY:null});
 st.addEventListener('pointerup',e=>{if(y0===null)return;const r=st.getBoundingClientRect(),x=(e.clientX-r.left)/r.width*240,y=(e.clientY-r.top)/r.height*200;
  const dy=e.clientY-y0;if(Math.abs(dy)>24)flipLim(dy<0?1:-1);else if(x>160&&(y<28||y>178))flipLim(y<100?-1:1);y0=null})}
// ---- screens ----
const btn=(id,html,cls='')=>'<button type="button" id="'+id+'" class="'+cls+'">'+html+'</button>';
const lock='<svg width="27" height="30" viewBox="0 0 9 10" shape-rendering="crispEdges" aria-label="잠김"><path fill="#8a7a74" d="M2 0h5v1h1v3h1v6H0V4h1V1h1zM3 1v3h3V1z"/></svg>';
let tab='wall',results=null;
const go=s=>{state=s;art=null;flip=null;results=null;view()};
function ui(){
 const box_=$('martui'),res=$('gres');
 box_.hidden=state!=='store'&&state!=='deco';res.hidden=!(state==='store'&&results);
 if(state==='store'){
  if(results){
   res.innerHTML='<div class="head">'+(results.length>1?'10회 결과':'뽑기 결과')+'</div><div class="cards'+(results.length>1?'':' one')+'">'+results.map(r=>'<div class="gc s'+r.s+'"><img src="'+thumb(r.t,r.p)+'" alt=""><i>'+'★'.repeat(r.s)+'</i><span>'+partName(r.t,r.p)+'</span><b class="'+(r.dup?'dup':'')+'">'+(r.dup?'+'+BACK[r.s]+'원':'NEW')+'</b></div>').join('')+'</div>';
   box_.innerHTML=btn('ok','확인','big main');
   $('ok').onclick=()=>{results=null;window.rolling=false;music();ui();draw()}}
  else{box_.innerHTML=btn('one','1회 뽑기<small>'+PRICE+'원</small>','big')+btn('ten','10회 뽑기<small>'+TEN+'원 · 4성 이상 1개 확정</small>','big main')+'<div class="three">'+btn('godeco','꾸미기')+btn('odds','확률 보기')+btn('out','메인 화면')+'</div>';
   $('one').onclick=()=>pull(1);$('ten').onclick=()=>pull(10);$('godeco').onclick=()=>go('deco');$('odds').onclick=odds;$('out').onclick=()=>go('title')}}
 else if(state==='deco'){
  const scroller=box_.querySelector('.grid'),at=scroller?scroller.scrollTop:0;
  const list=SETS.filter(t=>!FIVE_ALL.includes(t)||(event()&&event().five.includes(t))||has(t,tab));
  box_.innerHTML='<div class="tabs">'+PARTS.map(p=>'<button type="button" data-p="'+p+'" aria-selected="'+(p===tab)+'">'+PNAME[p]+'</button>').join('')+'</div><div class="grid'+(['wall','floor'].includes(tab)?'':' whole')+'">'+list.map(t=>{const mine=has(t,tab),on=using(tab)===t;
   return '<button type="button" data-t="'+t+'" class="'+(on?'on':'')+'">'+(mine?'<img src="'+thumb(t,tab)+'" alt="">'+themeName(t)+(on?' (사용 중)':''):'<em>'+lock+'</em>???')+'</button>'}).join('')+'</div>'+btn('back','돌아가기','big');
  box_.querySelector('.grid').scrollTop=at;
  box_.querySelectorAll('[data-p]').forEach(b=>b.onclick=()=>{tab=b.dataset.p;box_.querySelector('.grid').scrollTop=0;ui()});
  box_.querySelectorAll('[data-t]').forEach(b=>b.onclick=()=>detail(b.dataset.t,tab));
  $('back').onclick=()=>go('store')}}
function detail(t,p){
 const mine=has(t,p),on=using(p)===t,how=t==='reisen'?'기본 지급':FIVE_ALL.includes(t)?'&lt;'+EVENTS.find(e=>e.five.includes(t)).name+'&gt; 한정 뽑기에서 획득':'일반 뽑기에서 획득';
 popup('<div class="part"><div class="pic'+(mine?'':' shut')+'">'+(mine?'<img src="'+thumb(t,p)+'" alt="">':lock)+'</div><div class="txt"><div><i>'+(!mine?'???':t==='reisen'?'':'★'.repeat(stars(t)))+'</i><h3>'+(mine?partName(t,p):'???')+'</h3></div><p><small>획득 방법</small><br>'+how+'</p></div></div><div class="row">'+(mine?'<button type="button" id="use" class="main"'+(on?' disabled':'')+'>'+(on?'사용 중':'사용하기')+'</button>':'')+'<button type="button" id="infox">닫기</button></div>');
 if(mine&&!on)$('use').onclick=()=>{deco.use[p]=t;keep();$('info').hidden=true;beep(988);beep(1319,.1,.08);ui()}}
function odds(){
 const line=(a,b)=>'<li><span>'+a+'</span><span>'+b+'</span></li>',pct=n=>+n.toFixed(2)+'%';
 const sect=(n,list,rate)=>'<h4><span class="s'+n+'">'+'★'.repeat(n)+'</span><span>'+Math.round(rate*100)+'%</span></h4><ul>'+list.map(t=>line(themeName(t),'각 '+pct(rate*100/(list.length*PARTS.length)))).join('')+'</ul>';
 if(lim&&event()){const FIVE=event().five;popup('<div class="odds"><h3>'+event().name+' 뽑기 확률</h3><div class="scroll" tabindex="0">'+sect(5,FIVE,LIM[5])+sect(4,FOUR,LIM[4])+sect(3,THREE,1-LIM[5]-LIM[4])+'<p>10회 뽑기는 4성 이상 1개 확정<br>중복 파츠는 3성 '+BACK[3]+'원, 4성 '+BACK[4]+'원, 5성 '+BACK[5]+'원을 돌려줘요</p></div></div><div class="row"><button type="button" id="infox">닫기</button></div>');return}
 popup('<div class="odds"><h3>일반 뽑기 확률</h3><div class="scroll" tabindex="0">'+sect(4,FOUR,RATE4)+sect(3,THREE,1-RATE4)+'<p>10회 뽑기는 4성 이상 1개 확정<br>중복 파츠는 3성 '+BACK[3]+'원, 4성 '+BACK[4]+'원을 돌려줘요</p></div></div><div class="row"><button type="button" id="infox">닫기</button></div>')}
function pull(n){
 if(window.rolling)return;
 const cost=n>1?TEN:PRICE;
 if(shop.money<cost){popup('<h3>돈이 모자라요</h3><p>'+cost+'원이 필요해요<br>시식 코너에서 요리를 팔면 모을 수 있어요</p><div class="row"><button type="button" id="infox">닫기</button></div>');return}
 shop.money-=cost;
 const E=lim&&event(),ev=!!E,FIVE=ev?E.five:[],count=E===EVENTS[2]?'n5m':E===EVENTS[1]?'n5f':'n5';
 // our own rule, not written anywhere in the game: every 50th limited pull is a 5-star part (repeats allowed)
 const draw1=(high,sure)=>{const r=Math.random(),s=ev?(sure||r<LIM[5]?5:r<LIM[5]+LIM[4]||high?4:3):(high||r<RATE4?4:3),list=s===5?FIVE:s===4?FOUR:THREE,t=list[Math.random()*list.length|0],p=PARTS[Math.random()*PARTS.length|0];return{t,p,s}};
 const got=Array.from({length:n},()=>{if(ev)deco[count]=(deco[count]||0)+1;return draw1(false,ev&&deco[count]%50===0)});
 if(n>=10&&!got.some(r=>r.s>=4))got[n-1]=draw1(true);
 // everything is saved before it is shown, so leaving midway loses nothing
 for(const r of got){r.dup=has(r.t,r.p);if(r.dup)shop.money+=BACK[r.s];else deco.own[r.t+'.'+r.p]=1}
 keep();keepShop();coins();
 // the machine rattles first, with the music off until the result is closed
 window.rolling=true;music();$('martui').style.pointerEvents='none';$('c').classList.add('roll');
 [0,1,2,3,4,5].forEach(i=>beep(i%2?196:165,.035,i*.09));
 [[131,.1,.62],[98,.12,.72],[165,.05,.9],[175,.03,1],[880,.04,1.14],[1760,.09,1.18]].forEach(n=>beep(...n));
 setTimeout(()=>{$('martui').style.pointerEvents='';$('c').classList.remove('roll');results=got;ui();draw();
  [523,659,784].forEach((f,i)=>beep(f,.1,i*.07));if(got.some(r=>r.s>=4))[1047,1319,1568].forEach((f,i)=>beep(f,.14,.28+i*.08))},1400)}
$('mart').onclick=()=>{audio();go('store')};
const view0=view;
view=()=>{view0();const t=state==='title',s=state==='store',d=state==='deco';$('mart').hidden=!t;
 if(s||d){const h=document.querySelector('h1');h.textContent=s?'매점':'꾸미기';h.style.top='80px';h.style.visibility='';
  document.querySelector('.card').style.visibility='hidden';for(const id of ['act','tbtn','home','shelf','menus','snd','intro','order','msg','talk'])$(id).hidden=true;$('coin').hidden=false;coins()}
 ui()};
const draw0=draw;
draw=()=>{if(state==='store'){store();if(results)R('rgba(74,46,38,.45)',0,0,240,200);return}draw0();if(state==='deco')tableNow()};
})();

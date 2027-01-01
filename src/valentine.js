// February: chocolate takes turns with the usual dishes, and a Valentine's corner where only chocolate is handed out
(()=>{
const on=()=>!!(window.febOn&&window.febOn());
Object.assign(NAME,{cacao:'카카오매스',cbutter:'카카오버터',mpowder:'분유',vanilla:'바닐라',cacaopowder:'카카오가루',goldleaf:'금박',cracker:'크래커',heartmold:'하트 틀',animalmold:'동물 틀'});
TOOLS.push('heartmold','animalmold');
// these stay out of MENUS on purpose: not in the recipe book, never a quest or an order
const CHOCOS=[
 ['milk','밀크 초콜릿',{cacao:2,butter:1,sugar:1,mpowder:2,pot:1,ladle:1}],
 ['dark','다크 초콜릿',{cacao:3,butter:1,sugar:1,pot:1,ladle:1}],
 ['white','화이트 초콜릿',{butter:2,sugar:2,mpowder:2,vanilla:1,pot:1,ladle:1}],
 ['heart','하트 모양 초콜릿',{cacao:2,butter:1,sugar:1,mpowder:1,heartmold:1,pot:1}],
 ['animal','동물 모양 초콜릿',{cacao:1,butter:2,sugar:1,mpowder:2,animalmold:1,pot:1}],
 ['cracker','크래커 초콜릿',{cacao:1,butter:1,sugar:1,mpowder:1,cracker:3,pot:1}],
 ['fondue','치즈 퐁듀',{cacao:2,cream:2,cheese:3,pot:1}],
 ['luxury','고급 명품 초콜릿',{cacao:3,cream:2,butter:1,cacaopowder:1,goldleaf:1,pot:1,whisk:1}]
].map(([k,n,need])=>({n,d:'choco_'+k,need,choco:true}));
// on the event stage nothing falls but what goes into chocolate
const POOL=[...new Set(CHOCOS.flatMap(m=>Object.keys(m.need)))];
for(const m of CHOCOS)m.pool=POOL;
const OWN={d:'choco_reisen',n:'레이센표 초콜릿'};
for(const m of CHOCOS)GOOD[m.d]=[];
for(const k of [...CHOCOS.map(m=>m.d),OWN.d])img['x_'+k+'_e']=img.x_friedrice_e;
// any chocolate that goes wrong, for whatever reason, is Reisen's own
const ruin0=ruin;ruin=missing=>menu.choco?{dish:OWN.d,name:OWN.n}:ruin0(missing);
// chocolate is only made from the Valentine's screen; the main game keeps to the usual dishes
let making=false,lastChoco=null;
const intro0=intro;
intro=()=>{if(!on()||!making)return intro0();
 audio();menu=lastChoco=rnd(CHOCOS.filter(m=>m!==lastChoco));reset();state='intro';
 $('intro').innerHTML='<strong>오늘의 요리~!</strong><img class="dish" src="'+A[menu.d]+'" alt=""><div>'+menu.n+'</div><ul>'+Object.entries(menu.need).map(([k,n])=>'<li><img src="'+A[k]+'" alt="">'+NAME[k]+'<br>x '+n+'</li>').join('')+'</ul>';
 $('act').textContent='달리기 시작';view();beep(659);beep(880,.15,.1)};
// chocolate goes on its own shelf
const stock0=stockDish;
stockDish=function(){
 if(!menu.choco)return stock0();
 const name=good?menu.n:OWN.n,m=img[good?menu.d:OWN.d];if(!m||!m.width)return;
 const c=document.createElement('canvas');c.width=48;c.height=32;c.getContext('2d').drawImage(m,0,0);
 const e=shop.stock[name]||(shop.stock[name]={c:0});e.c++;e.src=c.toDataURL();e.d=good?menu.d:OWN.d;e.choco=true;keepShop()};

// ---- the Valentine corner: the tasting corner with another crowd ----
const HATE='레이센표 초콜릿';
// [came, what she likes, anything else, Reisen's own]
const WHO={
 reisen:{like:['밀크 초콜릿'],say:['초콜릿 하나 주면<br>안 잡아 먹지~','아싸','감사요~','너가 먼저 먹어봐']},
 siryu:{like:['동물 모양 초콜릿'],say:['내가 만들어줘야 할 판에..','고마워, 잘 먹을게','고마워','하아..<br>요리부실 1주일 출입 금지야'],own:'angry'},
 atsushi:{like:['치즈 퐁듀'],say:['난 초콜릿 안 받아','와 이걸 구현해내네','에휴.. 이 놈의 인기란','.. 진심이냐, 너?!'],own:'angry'},
 mamoru:{like:['화이트 초콜릿'],say:['초콜릿 교환 하실래요?','정말 감사합니다..!','감사합니다!','.. 부장 선배한테 안 걸리나요?']},
 art:{like:['크래커 초콜릿'],say:['나도 줘','감사','감사','감사'],ownPay:50},
 yuta:{like:['하트 모양 초콜릿'],say:['아이리쨩이 주는 거 아니면<br>관심 없거든? ;','아이리쨩 줘야겠다..!','흥','?']},
 sanae:{like:['동물 모양 초콜릿','하트 모양 초콜릿'],say:['벌써 발렌타인데이군요..!','와아..! 정말 귀여워 보여요..!','감사합니다..!','에.. 어.. 으엇.. ㅜㅜ'],own:'sad'},
 subaru:{like:[],say:['내가 이거 접으라고 했지','','저리 안 치워?!','...... 너희는 학년 전체 깜지야'],all:0,mode:'angry',own:'angry'},
 hiro:{like:[HATE],say:['나도 받아볼 수 있을까~','집 가서 먹을게~','고마워~','']},
 hirashi:{like:[],say:['뭐냐','오','?','......'],all:50,mode:'happy'},
 chiri:{like:[],say:['앗, 발렌타인데이군요','','음.. 일단 감사해요','음.. 마음만 받을게요'],all:50,keep:true},
 izumi:{like:['다크 초콜릿'],say:['우와~ 초콜릿이당','감사합니다 ㅎㅎ','감사합니다~','헉']},
 kitsune:{like:['고급 명품 초콜릿'],say:['한창 바쁜가 보네~','앗, 챙겨줘서 고마워','소중히 간직할게','노력의 흔적이 선명하네']},
 tetsura:{like:[],say:['과도한 당 섭취는<br>몸에 좋지 않다.','','마음만은 고맙게 받겠다.','이건 육안으로 봐도<br>몸에 좋지 않아 보이는군..'],own:'sad',keep:true},
 rukiha:{like:CHOCOS.map(m=>m.n),say:['안녕하세요','<span style="white-space:nowrap">와.. 저 여기서 살아도 되나요</span>','','저 짬처리 당한 건가요..'],own:'sad'}};
function answer(id,name){
 const w=WHO[id],liked=w.like.includes(name);
 if(name===HATE&&!liked)return{mode:w.own||'ok',line:w.say[3],pay:w.ownPay||0,take:!!w.ownPay};  // nobody carries Reisen's home, unless they pay for it
 if(w.all!==undefined)return{mode:w.mode||'ok',line:id==='hirashi'?rnd([w.say[1],w.say[2]]):w.say[2],pay:w.all,take:w.mode!=='angry'};
 return{mode:liked?'happy':'ok',line:w.say[liked?1:2],pay:liked?500:50,take:true}}
let vmode=false,last='',forced=null;
// for the private test page: call a chosen guest into the corner, and list what can go on its shelf
window.vtest={who:Object.keys(WHO),chocos:CHOCOS,own:OWN,call:id=>{forced=id;$('vday').onclick()}};
// the event's own stage: the corner, and the whole of a chocolate run
window.vroom=()=>state==='taste'?vmode:!!(menu&&menu.choco)&&['intro','run','end'].includes(state);
const order0=nextOrder;
nextOrder=()=>{if(!vmode)return order0();
 const id=forced||rnd(Object.keys(WHO).filter(k=>k!==who.id&&k!==last));last=id;forced=null;
 guest={x:250,mode:'come',t:0,dish:null,face:'g_'+id,v:id}};
const ask0=ask;ask=()=>vmode?orderBubble(WHO[guest.v].say[0]):ask0();
const serve0=serve;
serve=name=>{if(!vmode)return serve0(name);
 const e=shop.stock[name];if(!guest||guest.mode!=='wait'||!e||!e.choco||e.c<1)return;
 const dish=new Image();dish.src=e.src;e.c--;if(!e.c)delete shop.stock[name];
 const r=answer(guest.v,name);r.pay=perk(e,r.pay);shop.money+=r.pay;keepShop();
 guest={...guest,mode:r.mode,t:0,dish,take:r.take};
 orderBubble(r.line+(r.pay?'<br>+ '+r.pay+'원':''));coins();shelf();
 if(r.pay){beep(988);beep(1319,.1,.08);beep(1568,.14,.16)}else{beep(220,.18);beep(165,.24,.18)}};
// each corner shows only its own things
const shelf0=shelf;
shelf=()=>{const all=shop.stock;shop.stock=Object.fromEntries(Object.entries(all).filter(([,e])=>!!e.choco===vmode));
 const mine=shop.stock;shelf0();shop.stock=all;
 if(vmode&&!Object.values(mine).some(e=>e.c>0))$('shelf').innerHTML='<p>아직 만들어 둔 초콜릿이 없어요</p>'};
const variants0=variants;
variants=()=>{const v=variants0();for(const [n,e] of Object.entries(shop.stock))if(e.choco)delete v[n];return v};
const open0=openTaste;
openTaste=()=>{vmode=false;open0()};
$('tbtn').onclick=()=>openTaste();
const b=document.createElement('button');b.id='vday';b.type='button';b.textContent='발렌타인데이';b.hidden=true;$('stage').appendChild(b);
b.onclick=()=>{if(!on())return;audio();vmode=true;open0();document.querySelector('h1').textContent='발렌타인데이'};
const mk=document.createElement('button');mk.id='mkchoco';mk.type='button';mk.textContent='초콜릿 만들기!';mk.hidden=true;$('shelf').after(mk);
mk.onclick=()=>{if(!on())return;audio();vmode=false;making=true;$('order').hidden=true;intro()};
const view0=view;
view=()=>{view0();mk.hidden=!(state==='taste'&&vmode);if(state==='title')making=false;b.hidden=!(state==='title'&&on());if(state!=='taste')vmode=false;else if(vmode)document.querySelector('h1').textContent='발렌타인데이'};
// an app left open across the start of February
document.addEventListener('visibilitychange',()=>{if(!document.hidden&&state==='title')b.hidden=!on()});
})();

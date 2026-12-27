// daily quests: three small jobs that pay coins, rolled anew at 9 in the morning, when school starts
(()=>{
const REWARD=[100,100,200];
const today=()=>{const d=new Date(Date.now()-9*36e5);return d.getFullYear()+'-'+(d.getMonth()+1)+'-'+d.getDate()+'@9'}; // the mark drops records saved under the old midnight rule
let q=null;try{q=JSON.parse(localStorage.getItem('daily1')||'null')}catch(e){}
const save=()=>{try{localStorage.setItem('daily1',JSON.stringify(q))}catch(e){}};
function day(){
 if(!q||q.d!==today()){const list=MENUS.filter(m=>m.d!=='ozoni');
  q={d:today(),dish:list[Math.random()*list.length|0].n,n:3+(Math.random()*4|0),made:0,served:0,got:[0,0,0]};save()}
 return q}
const jobs=()=>{const s=day();return[['게임 접속',1,1],[s.dish+' 완성',s.made,1],['학생 '+s.n+'명 시식 완료',s.served,s.n]]};
const ready=i=>{const [,have,need]=jobs()[i];return have>=need&&!day().got[i]};
// one window behind the quest button, with a tab each for the daily gift and today's quests
const GIFT=[100,100,100,100,100,200,300];
const dayNo=()=>{const d=new Date(Date.now()-9*36e5);return Date.UTC(d.getFullYear(),d.getMonth(),d.getDate())/864e5};
let gf={d:0,n:0};try{gf={...gf,...JSON.parse(localStorage.getItem('gift1')||'{}')}}catch(e){}
const gifted=()=>gf.d===dayNo();
// seven days in a row, 1,000원 altogether; a missed day starts over at day 1
const nth=()=>gifted()?gf.n:gf.d===dayNo()-1?gf.n%7+1:1;
const dot=()=>{$('quest').classList.toggle('new',!gifted()||[0,1,2].some(ready))};
const paid=v=>{shop.money+=v;keepShop();coins();dot();beep(988);beep(1319,.1,.08);beep(1568,.14,.16)};
function quests(){
 return '<ul class="quests">'+jobs().map(([name,have,need],i)=>'<li><div>'+name+'<small>+'+REWARD[i]+'원 · '+Math.min(have,need)+'/'+need+'</small></div>'+
  (day().got[i]?'<button type="button" disabled>완료</button>':'<button type="button" data-q="'+i+'"'+(ready(i)?' class="main"':' disabled')+'>받기</button>')+'</li>').join('')+
  '</ul><p><small>매일 아침 9시에 새로 바뀌어요</small></p><div class="row"><button type="button" id="infox">닫기</button></div>'}
function gifts(){const n=nth(),got=gifted();
 return '<ol class="gifts">'+GIFT.map((v,i)=>'<li class="'+(i+1<n||got&&i+1===n?'done':i+1===n?'now':'')+'"><small>'+(i+1)+'일차</small><img src="'+A.coin+'" alt=""><b>+'+v+'원</b></li>').join('')+
  '</ol><div class="row"><button type="button" id="take"'+(got?' disabled>받음':' class="main">받기')+'</button><button type="button" id="infox">닫기</button></div>'}
function board(tab){
 popup('<div class="tabs" role="tablist">'+[['quest','오늘의 퀘스트'],['gift','데일리 기프트']].map(([k,t])=>'<button type="button" role="tab" data-tab="'+k+'" aria-selected="'+(k===tab)+'">'+t+'</button>').join('')+'</div>'+(tab==='gift'?gifts():quests()));
 $('info').querySelectorAll('[data-tab]').forEach(b=>b.onclick=()=>board(b.dataset.tab));
 $('info').querySelectorAll('[data-q]').forEach(b=>b.onclick=()=>{const i=+b.dataset.q;if(!ready(i))return;day().got[i]=1;save();paid(REWARD[i]);board('quest')});
 if($('take'))$('take').onclick=()=>{if(gifted())return;const k=nth();gf={d:dayNo(),n:k};try{localStorage.setItem('gift1',JSON.stringify(gf))}catch(e){}paid(GIFT[k-1]);board('gift')}}
document.addEventListener('visibilitychange',()=>{if(!document.hidden)dot()});
$('quest').onclick=()=>{audio();board(gifted()?'quest':'gift')};
// a successful run of today's dish (any version of it) counts
const stock0=stockDish;stockDish=function(){stock0();if(good&&!flip&&menu.n===day().dish){q.made=1;save();dot()}};
// a classmate who paid counts as one tasting
const serve0=serve;serve=function(name){const before=shop.money;serve0(name);if(shop.money>before){day().served++;save();dot()}};
const view0=view;view=()=>{view0();$('quest').hidden=state!=='title';dot()};
$('quest').hidden=state!=='title';dot();
})();

// settings: music and sound effects on/off, and a backup code that carries the records to another phone
(()=>{
const KEYS=['record2','taste1','deco1','who2','mochi2','daily1','gift1'];
const save=(k,v)=>{try{localStorage.setItem(k,v)}catch(e){}};
const b64=u=>{let s='';for(let i=0;i<u.length;i+=32768)s+=String.fromCharCode(...u.subarray(i,i+32768));return btoa(s)};
const bytes=s=>Uint8Array.from(atob(s),c=>c.charCodeAt(0));
const pipe=async(u,s)=>new Uint8Array(await new Response(new Blob([u]).stream().pipeThrough(s)).arrayBuffer());
const DATA=['record2','taste1','deco1','daily1','gift1'];
// dish pictures the game already has travel as their name, which keeps the code short enough to send in a chat
const swap=(v,f)=>JSON.stringify(JSON.parse(v),(k,x)=>typeof x==='string'?f(x):x);
async function pack(){const d={},names=new Map();for(const k in A)if(!names.has(A[k]))names.set(A[k],k);
 for(const k of KEYS){let v=localStorage.getItem(k);if(v===null)continue;
  if(DATA.includes(k))try{v=swap(v,x=>names.has(x)?'@A:'+names.get(x):x)}catch(e){}
  d[k]=v}
 const u=new TextEncoder().encode(JSON.stringify(d));
 return window.CompressionStream?'RSN3-'+b64(await pipe(u,new CompressionStream('gzip'))):'RSN2-'+b64(u)}
// a code can come from anyone, and its names and pictures end up on the page: strip whatever is not plain data
// (one odd value must not cost the whole backup, so it is cleaned rather than refused)
const clean=x=>x.startsWith('data:')?(/^data:image\/png;base64,[A-Za-z0-9+/=]+$/.test(x)?x:''):x.replace(/[<>"`]/g,'');
const scrub=o=>typeof o==='string'?clean(o):Array.isArray(o)?o.map(scrub):o&&typeof o==='object'?Object.fromEntries(Object.entries(o).map(([k,v])=>[clean(k),scrub(v)])):o;
// (iPhone and iPad read 'RSN3:...' as a web address and paste it back as 'rsn3:...', so either case is taken and new codes use a dash)
// what went wrong, told apart so it can be reported
const WHY={1:'백업 코드가 아니에요. RSN으로 시작하는 코드를 붙여넣어 주세요',2:'코드가 중간에 잘린 것 같아요. 처음부터 끝까지 복사해 주세요',3:'이 기기는 업데이트가 필요해요 (iOS 16.4 이상)',4:'코드 안에 기록이 없어요'};
async function unpack(code){
 const m=code.replace(/[\s\u200B-\u200D\uFEFF]+/g,'').match(/[Rr][Ss][Nn]([0-3])[:-]([A-Za-z0-9+/=]+)/);if(!m)throw 1;
 if(m[1]%2&&!window.DecompressionStream)throw 3;
 let d;try{let u=bytes(m[2]);if(m[1]%2)u=await pipe(u,new DecompressionStream('gzip'));d=JSON.parse(new TextDecoder().decode(u))}catch(e){throw 2}
 const out={};
 for(const k of KEYS){let v=d[k];if(typeof v!=='string')continue;
  if(DATA.includes(k)){try{if(m[1]>1)v=swap(v,x=>x.startsWith('@A:')&&Object.hasOwn(A,x.slice(3))?A[x.slice(3)]:x);
    const o=JSON.parse(v);if(!o||typeof o!=='object')continue;v=JSON.stringify(scrub(o))}catch(e){continue}}
  else if(!/^[a-z0-9_-]*$/i.test(v))continue;
  out[k]=v}
 if(!out.record2&&!out.taste1&&!out.deco1)throw 4;
 return out}
function write(d){const old={};for(const k of KEYS)old[k]=localStorage.getItem(k);
 const put=x=>{for(const k of KEYS)localStorage.removeItem(k);for(const k of KEYS)if(x[k]!=null)localStorage.setItem(k,x[k])};
 try{put(d)}catch(e){put(old);throw e}}

const close='<div class="row"><button type="button" id="infox">닫기</button></div>';
let gone=0;
function flash(text){let t=$('copied');if(!t){t=document.createElement('div');t.id='copied';t.setAttribute('role','status');document.body.appendChild(t)}
 t.textContent=text;t.hidden=false;t.style.animation='none';void t.offsetWidth;t.style.animation='';clearTimeout(gone);gone=setTimeout(()=>t.hidden=true,1400)}
function sounds(){if(ac)unsilence();music()}
function open(){
 // made ahead of the tap, since iPhone only lets a page copy while it is answering the tap itself
 let code='';const made=pack().then(c=>code=c,()=>{});
 const sw=(id,label,on)=>'<div class="set"><span>'+label+'</span><button type="button" id="'+id+'" class="'+(on?'main':'')+'" aria-pressed="'+on+'">'+(on?'ON':'OFF')+'</button></div>';
 popup('<h3>설정</h3>'+sw('sbgm','배경음악',!bgmOff)+sw('ssfx','효과음',!mute)+'<div class="backup"><button type="button" id="scopy">백업 코드 복사</button><button type="button" id="spaste">백업 코드 붙여넣기</button></div>'+close);
 const flip_=(id,on)=>{const b=$(id);b.className=on?'main':'';b.textContent=on?'ON':'OFF';b.setAttribute('aria-pressed',on)};
 $('sbgm').onclick=()=>{bgmOff=!bgmOff;save('bgmoff',bgmOff?'1':'');flip_('sbgm',!bgmOff);audio();sounds()};
 $('ssfx').onclick=()=>{mute=!mute;save('mute',mute?'1':'');flip_('ssfx',!mute);audio();sounds();beep(880)};
 $('scopy').onclick=()=>{
  const byHand=()=>{popup('<h3>백업 코드</h3><p>아래 코드를 전부 선택해서 복사해 주세요</p><textarea id="code" readonly></textarea>'+close);$('code').value=code;$('code').select()};
  if(!code){made.then(()=>flash('잠시 뒤에 다시 눌러 주세요'));return}
  navigator.clipboard&&navigator.clipboard.writeText?navigator.clipboard.writeText(code).then(()=>flash('복사 완료~'),byHand):byHand()};
 $('spaste').onclick=paste}
function paste(){
 popup('<h3>백업 코드 붙여넣기</h3><textarea id="code" placeholder="여기에 코드를 붙여넣어 주세요" aria-label="백업 코드"></textarea><p id="bad" hidden>코드가 올바르지 않아요</p><div class="row"><button type="button" id="load" class="main">불러오기</button><button type="button" id="infox">닫기</button></div>');
 $('code').oninput=()=>$('bad').hidden=true;
 $('load').onclick=async()=>{let d;try{d=await unpack($('code').value)}catch(e){$('bad').textContent=WHY[e]||'불러오지 못했어요 ('+e+')';$('bad').hidden=false;return}
  popup('<h3>불러올까요?</h3><p>지금 기록은 지워지고<br>코드의 기록으로 바뀌어요</p><div class="row"><button type="button" id="yes" class="main">불러오기</button><button type="button" id="infox">취소</button></div>');
  $('yes').onclick=()=>{try{write(d)}catch(e){flash('저장 공간이 부족해요');return}location.reload()}}}
$('snd').onclick=open;
// a little blip for every tap on something that can be pressed (the jump button has its own sound)
document.addEventListener('click',e=>{const b=e.target.closest&&e.target.closest('button,#toast,#shelf li');
 if(!b||b.disabled||b.id==='ssfx'||b.id==='act'&&state==='run')return;audio();beep(1175,.05)},true);
// home-screen apps keep an old copy of the page: ask the server for the newest build number and reload if it differs
const update=()=>{if(state!=='title'||!window.VER)return;
 fetch('version.txt?'+Date.now(),{cache:'no-store'}).then(r=>r.ok?r.text():'').then(v=>{v=v.trim();
  if(!/^[0-9a-f]{12}$/.test(v)||v===window.VER||state!=='title')return;
  if(sessionStorage.getItem('upd')===v)return;sessionStorage.setItem('upd',v);location.replace('?v='+v)}).catch(()=>{})};
document.addEventListener('visibilitychange',()=>{if(!document.hidden)update()});update();
})();

// new releases that stay for good: onigiri from January 2027, plain chocolate and its three kinds from February
const CHOCOBAR={mpowder:['chocomilk','밀크초콜릿'],matcha:['chocomatcha','말차초콜릿'],cacaopowder:['chocodark','다크초콜릿']};
(()=>{
Object.assign(NAME,{umeboshi:'우메보시',matcha:'말차가루',ladle:'주걱'});
TOOLS.push('ladle');
const have=d=>MENUS.some(m=>m.d===d);
const add=(menu,kind,good)=>{MENUS.push(menu);KINDS[kind].push(menu.d);GOOD[menu.d]=good.split(' ');img['x_'+menu.d+'_e']=img.x_friedrice_e};
const stuff=list=>{for(const k of list)if(!STUFF.includes(k))STUFF.push(k)};
function release(now=new Date()){
 if(now>=new Date(2027,0,1,9)&&!have('onigiri')){
  add({n:'오니기리',d:'onigiri',need:{rice:3,nori:2,umeboshi:2}},'rice','spinach carrot salmon tuna meat egg ham shrimp fishcake mayo sesameoil furikake mush salt');
  MISSING.onigiri=['nori'];stuff(['umeboshi'])}
 if(now>=new Date(2027,1,1,9)&&!have('chocobar')){
  add({n:'초콜릿',d:'chocobar',need:{cacao:2,butter:1,sugar:1,pot:1,ladle:1}},'dessert','mpowder matcha cacaopowder cream berry blueberry muscat cheese salt');
  LEAN.siryu[1].push('chocobar');stuff(['cacao','mpowder','matcha','cacaopowder','ladle']);
  SPECIALS.push(...Object.values(CHOCOBAR).map(v=>v[1]));SPECIAL.push(...Object.keys(CHOCOBAR).map(k=>['chocobar',k]))}}
release();
document.addEventListener('visibilitychange',()=>{if(!document.hidden&&state==='title')release()});
})();

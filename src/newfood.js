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
  add({n:'오니기리',d:'onigiri',need:{rice:4,nori:3,umeboshi:1,salt:2,sesameoil:1,ladle:1}},'rice','spinach carrot salmon tuna meat egg ham shrimp fishcake mayo furikake mush');
  MISSING.onigiri=['nori'];stuff(['umeboshi','ladle'])}
 if(now>=new Date(2027,1,1,9)&&!have('chocobar')){
  add({n:'초콜릿',d:'chocobar',need:{cacao:3,butter:2,sugar:2,vanilla:1,pot:1,whisk:1,ladle:1}},'dessert','mpowder matcha cacaopowder cream berry blueberry muscat cheese salt');
  LEAN.siryu[1].push('chocobar');stuff(['cacao','mpowder','matcha','cacaopowder','vanilla','ladle']);
  SPECIALS.push(...Object.values(CHOCOBAR).map(v=>v[1]));SPECIAL.push(...Object.keys(CHOCOBAR).map(k=>['chocobar',k]))}
 // March: miso soup, the three soups that grow out of it, and Reisen's own
 if(now>=new Date(2027,2,1,9)&&!have('miso_soup')){
  Object.assign(NAME,{wakame:'미역',clam:'조개'});PIECE.wakame=['#2f6444','#62a268'];PIECE.clam=['#d8b890','#f4e0c0'];
  add({n:'미소시루',d:'miso_soup',need:{miso:3,tofu:3,leek:2,wakame:2,broth:2,pot:1}},'other','meat carrot soy fishcake clam salt onion mush cabbage potato shrimp egg');
  stuff(['wakame','clam']);
  SPECIALS.push('돈지루','스마시지루','우시오지루');SPECIAL.push(['miso_soup','meat','carrot'],['miso_soup','soy','fishcake'],['miso_soup','clam','salt']);
  BADS.push('토마토시루');BAD.push(['미소시루에 토마토를 먹었을 때','tomato']);
  DISASTER.push({d:'miso_soup',ate:['tomato'],art:'tomato_shiru',name:'토마토시루'})}}
release();
document.addEventListener('visibilitychange',()=>{if(!document.hidden&&state==='title')release()});
})();

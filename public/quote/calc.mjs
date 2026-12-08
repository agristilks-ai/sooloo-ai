// The hotel's own facts and all arithmetic. No AI in this file. The page and the server both use it.
export const HOTEL={name:'Hotel Larkmoor',note:'A made-up hotel',currency:'€',
 menus:[
  {id:'garden',name:'Garden dinner',price:44,courses:['Beetroot, goat cheese, hazelnut','Roast chicken, potatoes, seasonal greens','Lemon tart'],veg:'Baked celeriac, potatoes, seasonal greens'},
  {id:'house',name:'House dinner',price:52,courses:['Smoked trout, cucumber, rye','Slow-cooked beef, root vegetables, red wine sauce','Dark chocolate, cherry, cream'],veg:'Mushroom and barley, root vegetables, herb sauce'},
  {id:'long',name:'Long table',price:68,courses:['Bread, butter and small plates to share','Scallop, brown butter, apple','Venison, celeriac, blackcurrant','Cheese, or almond cake and pear'],veg:'Squash, lentils, sage and walnut'}],
 rooms:[{id:'library',name:'The Library',seats:24,price:120},{id:'orangery',name:'The Orangery',seats:60,price:250}],
 drinks:[{id:'none',name:'No drinks package',price:0},{id:'soft',name:'Water, juice and coffee',price:9},{id:'wine',name:'Wine, water and coffee',price:24}],
 booked:{orangery:['2027-03-20','2027-05-15'],library:['2027-03-13']},
 info:['Free parking for 30 cars','No stairs: the entrance, both rooms and the toilets are on one floor','Dinner is served between 17:00 and 21:00','The evening ends at midnight','18 guest rooms; room prices are confirmed separately']};
const by=(l,id)=>l.find(x=>x.id===id);
const int=(v,max)=>{const n=Math.round(Number(v));return v!==null&&v!==''&&Number.isFinite(n)&&n>=0?Math.min(n,max):null};
export const money=n=>HOTEL.currency+n.toLocaleString('en-GB',{minimumFractionDigits:Number.isInteger(n)?0:2,maximumFractionDigits:2});
export const iso=d=>`${d.getUTCFullYear()}-${String(d.getUTCMonth()+1).padStart(2,'0')}-${String(d.getUTCDate()).padStart(2,'0')}`;
export const longDate=s=>s?new Date(s+'T00:00:00Z').toLocaleDateString('en-GB',{weekday:'long',day:'numeric',month:'long',year:'numeric',timeZone:'UTC'}):'';
// "14 March" without a year means the next 14 March
export function findDate({day,month,year},today){day=int(day,99);month=int(month,99);if(!day||!month||month>12)return null;
 const make=y=>{const d=new Date(Date.UTC(y,month-1,day));return d.getUTCMonth()===month-1&&d.getUTCDate()===day?iso(d):null};
 if(int(year,2100)>=2000)return make(int(year,2100));const y=+today.slice(0,4);for(const k of[y,y+1]){const d=make(k);if(d&&d>=today)return d}return null}
export function total(menu,room,drinks,guests){const lines=[[`${menu.name}, ${guests} × ${money(menu.price)}`,menu.price*guests]];if(drinks.price)lines.push([`${drinks.name}, ${guests} × ${money(drinks.price)}`,drinks.price*guests]);lines.push([`${room.name}, room hire`,room.price]);const sum=lines.reduce((a,l)=>a+l[1],0);return{lines,sum,each:Math.round(sum/guests*100)/100}}
// turns what the AI read into starting choices
export function plan(f,today){const guests=int(f.guests,500),budget=Number(f.budget)>0?Number(f.budget):null,date=findDate(f,today);
 const c={name:String(f.name||'').slice(0,80),date:date||'',time:/^([01]?\d|2[0-3]):[0-5]\d$/.test(f.time||'')?f.time.padStart(5,'0'):'',guests,vegetarian:int(f.vegetarian,500)||0,allergies:String(f.allergies||'').slice(0,200),budget:budget&&guests?(f.budget_for==='total'?Math.round(budget/guests*100)/100:budget):null,drinks:by(HOTEL.drinks,f.drinks)?f.drinks:'none'};
 const n=guests||1,fits=HOTEL.rooms.filter(r=>r.seats>=n),free=fits.filter(r=>!(HOTEL.booked[r.id]||[]).includes(c.date));c.room=(free[0]||fits[0]||HOTEL.rooms.at(-1)).id;
 const room=by(HOTEL.rooms,c.room),dr=by(HOTEL.drinks,c.drinks),ok=c.budget?HOTEL.menus.filter(m=>total(m,room,dr,n).each<=c.budget):[];c.menu=(c.budget?(ok.at(-1)||HOTEL.menus[0]):by(HOTEL.menus,'house')).id;return c}
// everything a person has to look at before sending
export function quote(c,today,email=''){const menu=by(HOTEL.menus,c.menu)||HOTEL.menus[0],room=by(HOTEL.rooms,c.room)||HOTEL.rooms[0],drinks=by(HOTEL.drinks,c.drinks)||HOTEL.drinks[0],check=[],stop=[],note=[];
 if(!c.guests)stop.push('The number of guests is missing.');else if(email&&!new RegExp(`(^|\\D)${c.guests}(\\D|$)`).test(email))check.push(`${c.guests} guests is right. The email does not give it as a number.`);
 if(!c.date)stop.push('The date is missing or unclear.');else if(c.date<today)stop.push('The date has already passed.');else if((HOTEL.booked[room.id]||[]).includes(c.date))stop.push(`${room.name} is already booked on ${longDate(c.date)}.`);
 if(c.guests>room.seats)stop.push(`${room.name} seats ${room.seats}. This group is ${c.guests}.`);
 if(!c.time)note.push('No start time in the email. The guest picks it on the offer page.');else if(c.time<'17:00'||c.time>'21:00')check.push(`${c.time} is fine, although dinner is served between 17:00 and 21:00.`);
 if(c.vegetarian>c.guests)stop.push('There are more vegetarians than guests.');
 if(c.allergies)check.push(`The kitchen can handle this: ${c.allergies}.`);
 const t=c.guests?total(menu,room,drinks,c.guests):null;if(t&&c.budget&&t.each>c.budget)check.push(`${money(t.each)} per person is fine, although the guest’s budget is ${money(c.budget)}.`);
 return{menu,room,drinks,t,check,stop,note}}
// numbers that may appear in the letter
export function letterOk(text,c,q){const ok=new Set();const add=v=>String(v).match(/\d+/g)?.forEach(x=>ok.add(String(+x)));[c.guests,c.vegetarian,c.date,c.time,q.t.sum,q.t.each,q.menu.price,q.drinks.price,q.room.price,q.room.seats,q.menu.courses.length,c.allergies,...HOTEL.info].forEach(add);add(Math.max(0,c.guests-c.vegetarian));
 const nums=(text.replace(/(\d)[.,\s\u00a0\u202f’'](?=\d{3}(\D|$))/g,'$1').match(/\d+/g)||[]).map(x=>String(+x));const bad=nums.filter(x=>!ok.has(x)&&x!=='0');return{ok:!bad.length&&nums.includes(String(Math.floor(q.t.sum))),bad}}

const TITLE={'company dinner':'Company dinner',birthday:'Birthday dinner',wedding:'Wedding dinner',anniversary:'Anniversary dinner','family dinner':'Family dinner',meeting:'Working dinner'};
export const title=(o,n)=>`${TITLE[o]||'Dinner'} for ${n||'…'}`;
// the offer travels inside its own link, so nothing has to be stored
export const pack=o=>btoa(String.fromCharCode(...new TextEncoder().encode(JSON.stringify(o)))).replace(/\+/g,'-').replace(/\//g,'_').replace(/=+$/,'');
export const unpack=t=>{try{return JSON.parse(new TextDecoder().decode(Uint8Array.from(atob(t.replace(/-/g,'+').replace(/_/g,'/')),c=>c.charCodeAt(0))))}catch{return null}};

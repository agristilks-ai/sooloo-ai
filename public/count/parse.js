// Turns what a cook says into stock lines. No network, no dependencies.
// "salmon four kilos cream 12 litres" -> [{name:'salmon',qty:4,unit:'kg'},{name:'cream',qty:12,unit:'l'}]
(function (root) {
  const UNITS = ['kg', 'g', 'l', 'dl', 'cl', 'ml', 'pc', 'box', 'bag', 'bottle', 'can', 'tray', 'pack', 'bunch', 'jar', 'bucket'];
  const UNIT_LABEL = {
    en: { pc: 'pcs', box: 'boxes', bag: 'bags', bottle: 'bottles', can: 'cans', tray: 'trays', pack: 'packs', bunch: 'bunches', jar: 'jars', bucket: 'buckets' },
    lv: { pc: 'gab.', box: 'kastes', bag: 'maisi', bottle: 'pudeles', can: 'bundžas', tray: 'paplātes', pack: 'pakas', bunch: 'saišķi', jar: 'burkas', bucket: 'spaiņi' },
    no: { pc: 'stk', box: 'kasser', bag: 'poser', bottle: 'flasker', can: 'bokser', tray: 'brett', pack: 'pakker', bunch: 'bunter', jar: 'glass', bucket: 'bøtter' }
  };
  const ANY = { kg: /^(kg|kgs|kilo|kilos)$/, g: /^(g|gr)$/, l: /^l$/, dl: /^dl$/, cl: /^cl$/, ml: /^ml$/, pc: /^(pcs|pc|gab|stk)$/ };
  const UNIT_RE = {
    en: { kg: /^kilogram(me)?s?$/, g: /^gram(me)?s?$/, l: /^lit(er|re)s?$/, ml: /^millilit(er|re)s?$/, dl: /^decilit(er|re)s?$/, pc: /^(pieces?|units?|each)$/, box: /^(box|boxes|cases?|cartons?|crates?)$/, bag: /^(bags?|sacks?)$/, bottle: /^bottles?$/, can: /^(cans?|tins?)$/, tray: /^trays?$/, pack: /^(packs?|packets?|packages?)$/, bunch: /^bunch(es)?$/, jar: /^jars?$/, bucket: /^(buckets?|tubs?)$/ },
    lv: { kg: /^(kilogram\w*|kilogrāms?|kilogrām\S*|kil[ai]s?)$/, g: /^gram\S*$/, l: /^litr\S*$/, ml: /^mililitr\S*$/, dl: /^decilitr\S*$/, pc: /^(gabal\S*|gabaliņ\S*)$/, box: /^(kast(e|es|i|ēm|u)|kārb(a|as|u|ām))$/, bag: /^(mais(s|i|us|u|a|iem)|maisiņ\S*)$/, bottle: /^pudel\S*$/, can: /^(bundž\S*|skārden\S*|kann(a|as|u|ām))$/, tray: /^paplāt\S*$/, pack: /^(pak(a|as|u|ām)|paciņ\S*|iepakojum\S*)$/, bunch: /^(saišķ\S*|bunt(e|es|i|ēm))$/, jar: /^(burk(a|as|u|ām)|burciņ\S*)$/, bucket: /^spai(nis|ni|ņi|ņus|ņa|ņu)$/ },
    no: { kg: /^kilogram$/, g: /^gram$/, l: /^liter$/, ml: /^milliliter$/, dl: /^desiliter$/, pc: /^(stykk|stykker|stykke)$/, box: /^(kasser?|esker?|kartong(er)?)$/, bag: /^(poser?|sekk(er)?)$/, bottle: /^flasker?$/, can: /^(boks(er)?|hermetikkboks(er)?)$/, tray: /^brett$/, pack: /^(pakker?|pakk)$/, bunch: /^bunt(er)?$/, jar: /^glass$/, bucket: /^(bøtter?|spann)$/ }
  };
  const LOOSE = { en: { kg: /^(kilo?w?s?|killo?s?|kills?|keylos?|kila|kilowatts?|killers?)$/, l: /^(leaders?|letters?|litters?|liters|lighters?|lit|leters?)$/, g: /^(grahams?|grands?|grams)$/, box: /^(books?|boxers?|foxes|fox|bucks|boxs|bosses|blocks?|boxing)$/, bag: /^(backs?|begs?|bugs?|bikes)$/, bottle: /^(battles?|bottoms?|bottled|models?)$/, can: /^(cons|kens?|gans|10s)$/, tray: /^(trades?|trace|trees|trays)$/, pack: /^(parks?|pecks?|bags?|pax|pac)$/, bunch: /^(branch|branches|punch)$/, jar: /^(jars|charts?|chars?|yards?)$/, bucket: /^(baskets?|pockets?|budgets?)$/, pc: /^(peaces?|peas|pisces)$/ }, lv: {}, no: { kasse: /^$/, l: /^(liten|litter)$/, box: /^(kassen|kassa|kassett)$/, bag: /^(posen|påse)$/ } };
  const WEIGHT = { kg: 1, g: 1, l: 1, ml: 1, dl: 1, cl: 1 }, BASE = { kg: ['w', 1], g: ['w', .001], l: ['v', 1], dl: ['v', .1], cl: ['v', .01], ml: ['v', .001] };

  const M = { en: {}, lv: {}, no: {} };
  const put = (l, words, from, step) => words.split(' ').forEach((w, i) => w.split('/').forEach(x => M[l][x] = from + i * (step || 1)));
  put('en', 'zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen', 0);
  put('en', 'twenty thirty forty/fourty fifty sixty seventy eighty ninety hundred', 20, 10); M.en.dozen = 12;
  put('no', 'null - to tre fire fem seks sju/syv åtte ni ti elleve tolv tretten fjorten femten seksten sytten atten nitten', 0);
  put('no', 'tjue/tyve tretti/tredve førti femti seksti sytti åtti nitti hundre', 20, 10); M.no.halvannen = 1.5; M.no.dusin = 12;
  const NT = ['tjue', 'tretti', 'førti', 'femti', 'seksti', 'sytti', 'åtti', 'nitti'], NU = ['en', 'to', 'tre', 'fire', 'fem', 'seks', 'sju', 'åtte', 'ni'];
  NT.forEach((t, i) => NU.forEach((u, j) => M.no[t + u] = 20 + i * 10 + j + 1)); delete M.no['-'];
  const LS = [['vien', 's/a/u/i/as/am'], ['div', 'i/as/us/iem/ām/u'], ['tr', 'īs/ijas/im/īsi'], ['četr', 'i/as/us/iem/ām/u'], ['piec', 'i/as/us/iem/ām/u'], ['seš', 'i/as/us/iem/ām/u'], ['septiņ', 'i/as/us/iem/ām/u'], ['astoņ', 'i/as/us/iem/ām/u'], ['deviņ', 'i/as/us/iem/ām/u']];
  LS.forEach(([s, e], i) => e.split('/').forEach(x => M.lv[s + x] = i + 1));
  ['vien', 'div', 'trīs', 'četr', 'piec', 'seš', 'septiņ', 'astoņ', 'deviņ'].forEach((s, i) => { M.lv[s + 'padsmit'] = 11 + i; if (i) { M.lv[s + 'desmit'] = 20 + (i - 1) * 10; M.lv[s + 'arpus'] = i + 1.5 } });
  Object.assign(M.lv, { nulle: 0, desmit: 10, simts: 100, simtu: 100, simt: 100, simti: 100, pusotrs: 1.5, pusotra: 1.5, pusotru: 1.5, pusotri: 1.5, ducis: 12, duci: 12 });

  const HALF = { en: /^(half|halves)$/, lv: /^(puse|pusi|pus|puses)$/, no: /^(halv|halvt|halve|halvparten)$/ };
  const AND = { en: /^and$/, lv: /^(un|ar)$/, no: /^og$/ }, POINT = { en: /^(point|comma)$/, lv: /^(komats|komat)$/, no: /^(komma)$/ };
  const ART = { en: /^(a|an)$/, lv: /^$/, no: /^(en|ei|et|ett)$/ }, SOFT = { en: { a: 1, an: 1, for: 4, fore: 4, to: 2, too: 2, won: 1, ate: 8, tree: 3, free: 3, fife: 5, sex: 6, sics: 6, tan: 10, twelf: 12, twelfth: 12, twelves: 12, dwell: 12, fourth: 4, fifth: 5, sixth: 6, third: 3 }, lv: {}, no: { en: 1, ei: 1, et: 1, ett: 1, én: 1 } };
  const ADJ = { en: /^(full|big|small|large|whole|open|opened)$/, lv: /^(piln\S*|liel\S*|maz[aiu]\S*|vesel\S*)$/, no: /^(fulle?|store?|små|liten|hele?|hel)$/ };
  const PER = { en: /^(of|at|by|with|times|x)$/, lv: /^(pa|ar|x)$/, no: /^(på|à|a|av|med|x)$/ }, EACH = { en: /^(each|apiece|every|one)$/, lv: /^(katr\S*|gabalā)$/, no: /^(hver|hvert|stykket)$/ };
  const PCT = /^(%|percent|procent\S*|prosent)$/;
  const STOP = {
    en: /^(of|and|then|next|okay|ok|um|uh|so|the|we|have|got|i|there's|there|is|are|also|plus|with|some|now|please)$/,
    lv: /^(un|tad|vēl|nu|labi|ir|tur|mums|arī|tagad|plus|nākamais|nākamā|ee+|em+)$/,
    no: /^(og|av|så|da|ok|okei|vi|har|det|er|også|neste|pluss|eh+|med)$/
  };
  const NOPE = { en: /^(no|sorry|actually|correction|wait)$/, lv: /^(nē|ne|pareizi|labojums|atvainojiet)$/, no: /^(nei|unnskyld|rettelse|vent)$/ };
  const UNDO = { en: /^(undo|delete|remove|scratch)( (that|it|the last one|last|last one))?$/, lv: /^(dzēs|dzēst|izdzēs|izdzēst|atcel|atcelt|noņem)( (to|šo|pēdējo))?$/, no: /^(angre|slett|fjern)( (den|det|siste|den siste))?$/ };

  function tokens(s) {
    s = s.toLowerCase().normalize('NFC').replace(/[’`]/g, "'").replace(/½/g, ' 1/2 ').replace(/¼/g, ' 0.25 ').replace(/¾/g, ' 0.75 ')
      .replace(/(\d+)\s+1\/2/g, '$1.5').replace(/\b1\/2/g, '0.5').replace(/(\d)[.,](\d)/g, '$1.$2').replace(/(\d)([^\d\s.])/g, '$1 $2').replace(/%/g, ' % ');
    return s.replace(/[.,;:!?"()]+(?=\s|$)/g, ' ').replace(/(^|\s)[.,;:!?"(-]+/g, ' ').split(/\s+/).filter(Boolean);
  }
  function unitOf(w, l, strict) {
    if (!w) return null;
    for (const u in ANY) if (ANY[u].test(w)) return u;
    for (const u in UNIT_RE[l]) if (UNIT_RE[l][u].test(w)) return u;
    if (!strict) for (const u in LOOSE[l]) if (UNIT_LABEL.en[u] || WEIGHT[u]) if (LOOSE[l][u].test(w)) return u;
    return null;
  }
  const isDigit = w => /^\d+(\.\d+)?$/.test(w || '');
  function number(T, i, l) {
    const m = M[l], has = w => w !== undefined && Object.prototype.hasOwnProperty.call(m, w); let v, n = 0, w = T[i];
    if (w === undefined) return null;
    if (isDigit(w)) { v = parseFloat(w); n = 1 }
    else if (HALF[l].test(w)) { n = 1; if (T[i + 1] && ART[l].test(T[i + 1])) n++; return { v: .5, n } }
    else if (has(w)) {
      v = m[w]; n = 1;
      if (Number.isInteger(v)) {
        if (v < 10 && v > 0 && has(T[i + 1]) && m[T[i + 1]] === 100) { v *= 100; n++ }
        if (v >= 100) { let k = i + n; if (AND[l].test(T[k] || '') && has(T[k + 1]) && !HALF[l].test(T[k + 1])) k++; if (has(T[k]) && m[T[k]] < 100) { v += m[T[k]]; n = k - i + 1; if (m[T[k]] >= 20 && m[T[k]] % 10 === 0 && has(T[k + 1]) && m[T[k + 1]] < 10) { v += m[T[k + 1]]; n++ } } }
        else if (v >= 20 && v % 10 === 0) { let k = i + 1; if (l === 'no' && T[k] === 'og' && has(T[k + 1]) && m[T[k + 1]] < 10) k++; if (has(T[k]) && m[T[k]] > 0 && m[T[k]] < 10) { v += m[T[k]]; n = k - i + 1 } }
      }
    }
    else if (SOFT[l][w] !== undefined) { let k = i + 1; if (ADJ[l].test(T[k] || '')) k++; if (ART[l].test(w) && HALF[l].test(T[k] || '')) return { v: .5, n: 2 }; if (unitOf(T[k], l, ART[l].test(w)) || (has(T[k]) && m[T[k]] === 100)) { v = SOFT[l][w]; n = 1; if (m[T[k]] === 100) { v = 100; n = 2 } else if (m[T[k]] === 12) { v = 12; n = 2 } } else return null }
    else return null;
    if (POINT[l].test(T[i + n] || '')) { let k = i + n + 1, d = ''; while (T[k] !== undefined && (isDigit(T[k]) || (has(T[k]) && m[T[k]] < 10)) && d.length < 2) { d += isDigit(T[k]) ? T[k] : m[T[k]]; k++ } if (d) { v = parseFloat(v + '.' + d); n = k - i } }
    else if (AND[l].test(T[i + n] || '')) { let k = i + n + 1; if (ART[l].test(T[k] || '')) k++; if (HALF[l].test(T[k] || '')) { v += .5; n = k - i + 1 } }
    return { v, n };
  }
  function quantity(T, i, l) {
    const a = number(T, i, l); if (!a) return null;
    let k = i + a.n;
    if (PCT.test(T[k] || '')) return { pct: a.v, n: a.n + 1 };
    if (AND[l].test(T[k] || '') || ART[l].test(T[k] || '')) { if (a.v === .5 && ART[l].test(T[k] || '')) k++ }
    while (ADJ[l].test(T[k] || '') && unitOf(T[k + 1], l)) k++;
    // four five kilo bags
    const b = number(T, k, l); if (b) { const u = unitOf(T[k + b.n], l), c = unitOf(T[k + b.n + 1], l); if (u && WEIGHT[u] && c && !WEIGHT[c]) return { qty: a.v, unit: c, pack: b.v + ' ' + u, n: k + b.n + 2 - i } }
    const u = unitOf(T[k], l); if (!u) return { qty: a.v, unit: null, n: a.n };
    k++; let q = a.v, e = k;
    // three cans of two and a half kilos, six trays of thirty
    if (!WEIGHT[u] && u !== 'pc') {
      let z = k; const per = PER[l].test(T[z] || ''); if (per) z++;
      const c = number(T, z, l), w = c && !PCT.test(T[z + c.n] || '') ? unitOf(T[z + c.n], l) : null;
      if (w && (WEIGHT[w] || w === 'pc') && (EACH[l].test(T[z + c.n + 1] || '') || !unitOf(T[z + c.n + 1], l, true))) { k = z + c.n + 1; if (EACH[l].test(T[k] || '')) k++; return { qty: q, unit: u, pack: c.v + ' ' + w, n: k - i } }
      if (per && c && !w && c.v > 1 && Number.isInteger(c.v) && !PCT.test(T[z + c.n] || '')) { k = z + c.n; if (EACH[l].test(T[k] || '')) k++; return { qty: q, unit: u, pack: c.v + ' pc', n: k - i } }
    }
    // one kilo two hundred grams
    if (WEIGHT[u]) { if (AND[l].test(T[e] || '')) e++; const c = number(T, e, l), w = c && unitOf(T[e + c.n], l); if (w && w !== u && BASE[w] && BASE[w][0] === BASE[u][0] && BASE[w][1] < BASE[u][1]) { q = +(q + c.v * BASE[w][1] / BASE[u][1]).toFixed(3); k = e + c.n + 1 } }
    // one and a half is also said after the unit: two kilos and a half
    if (AND[l].test(T[k] || '')) { let h = k + 1; if (ART[l].test(T[h] || '')) h++; if (HALF[l].test(T[h] || '') && !unitOf(T[h + 1], l)) { q += .5; k = h + 1 } }
    return { qty: q, unit: u, n: k - i };
  }
  function trim(words, l) { let a = 0, b = words.length; while (a < b && STOP[l].test(words[a])) a++; while (b > a && STOP[l].test(words[b - 1])) b--; return words.slice(a, b).join(' ') }

  function parse(text, lang) {
    const l = M[lang] ? lang : 'en'; let T = tokens(text || '');
    if (!T.length) return { rows: [] };
    if (UNDO[l].test(T.join(' '))) return { undo: true, rows: [] };
    let fix = false; if (NOPE[l].test(T[0])) { fix = true; T = T.slice(1); while (T.length && NOPE[l].test(T[0])) T = T.slice(1) }
    const seg = []; let w = [], i = 0;
    const flush = () => { const s = trim(w, l); if (s) seg.push({ name: s }); w = [] };
    while (i < T.length) {
      const q = quantity(T, i, l);
      if (q && q.pct !== undefined) { w.push(q.pct + '%'); i += q.n }
      else if (q) { flush(); seg.push(q); i += q.n }
      else w.push(T[i++]);
    }
    flush();
    if (fix && seg.length === 1 && seg[0].qty !== undefined) return { fix: seg[0], rows: [] };
    const rows = [], isQ = s => s && s.qty !== undefined, row = (n, q) => ({ name: n ? n.name : null, qty: q ? q.qty : null, unit: q ? q.unit : null, pack: q && q.pack || null });
    const first = isQ(seg[0]) && seg.length > 1;
    for (let k = 0; k < seg.length; k++) {
      const s = seg[k], t = seg[k + 1];
      if (first ? isQ(s) && t && !isQ(t) : !isQ(s) && isQ(t)) { rows.push(first ? row(t, s) : row(s, t)); k++ }
      else rows.push(isQ(s) ? row(null, s) : row(s, null));
    }
    return { rows };
  }

  // Everyday products, so one cook can speak Latvian and the list still comes out in English or Norwegian.
  const FOOD = `salmon/salmons;lasis/laša/laši/lašu/lasi;laks/laksen
cod;menca/mencas/mencu;torsk
tuna;tuncis/tunča/tunci/tunču;tunfisk
shrimp/shrimps/prawns/prawn;garneles/garnele/garneļu;reker/reke
mussels/mussel;mīdijas/mīdija/mīdiju;blåskjell
chicken/chickens;vista/vistas/vistu;kylling/kyllinger
chicken breast/chicken breasts;vistas fileja/vistas filejas/vistas fileju/vistu fileja;kyllingbryst/kyllingfilet
beef;liellops/liellopa gaļa/liellopu gaļa/liellopa gaļas/liellopu gaļas;storfe/storfekjøtt/oksekjøtt/biff
minced beef/ground beef/mince;maltā gaļa/maltās gaļas/malto gaļu;kjøttdeig
pork;cūkgaļa/cūkgaļas/cūkgaļu/cūkas gaļa;svin/svinekjøtt
lamb;jērs/jēra gaļa/jēra gaļas;lam/lammekjøtt
duck/ducks;pīle/pīles/pīļu;and
bacon;bekons/bekona/bekonu;bacon/beikon
ham;šķiņķis/šķiņķa/šķiņķi;skinke
sausages/sausage;desas/desa/desu/desiņas/desiņu;pølser/pølse
eggs/egg;olas/ola/olu;egg
milk;piens/piena/pienu;melk/mjølk
cream;krējums/krējuma/krējumu/saldais krējums/saldā krējuma;fløte/kremfløte
sour cream;skābais krējums/skābā krējuma/skābo krējumu;rømme
butter;sviests/sviesta/sviestu;smør
cheese;siers/siera/sieru/sieri;ost
parmesan;parmezāns/parmezāna/parmezānu;parmesan
mozzarella;mocarella/mocarellas/mocarellu;mozzarella
yoghurt/yogurt;jogurts/jogurta/jogurtu;yoghurt/jogurt
flour;milti/miltu/miltus;mel/hvetemel
sugar;cukurs/cukura/cukuru;sukker
salt;sāls/sāli;salt
pepper/black pepper;pipari/piparu/melnie pipari/melno piparu;pepper/sort pepper
rice;rīsi/rīsu/rīsus;ris
pasta;pasta/pastas/pastu/makaroni/makaronu;pasta
spaghetti;spageti/spagetti;spagetti/spaghetti
bread;maize/maizes/maizi;brød
olive oil;olīveļļa/olīveļļas/olīveļļu/olīvu eļļa/olīvu eļļas;olivenolje
oil/frying oil;eļļa/eļļas/eļļu;olje/frityrolje
vinegar;etiķis/etiķa/etiķi;eddik
mustard;sinepes/sinepju;sennep
ketchup;kečups/kečupa/kečupu;ketsjup/ketchup
mayonnaise/mayo;majonēze/majonēzes/majonēzi;majones
soy sauce;sojas mērce/sojas mērces/sojas mērci;soyasaus
potatoes/potato;kartupeļi/kartupeļu/kartupeļus/kartupelis;poteter/potet
french fries/fries/chips;frī kartupeļi/frī kartupeļu/frī;pommes frites/pommes
onions/onion;sīpoli/sīpolu/sīpolus/sīpols;løk
red onions/red onion;sarkanie sīpoli/sarkano sīpolu;rødløk
garlic;ķiploki/ķiploku/ķiplokus/ķiploks;hvitløk
carrots/carrot;burkāni/burkānu/burkānus/burkāns;gulrøtter/gulrot
celery;selerija/selerijas/seleriju;selleri/stangselleri
leeks/leek;puravi/puravu/puravs;purre/purreløk
tomatoes/tomato;tomāti/tomātu/tomātus/tomāts;tomater/tomat
cucumbers/cucumber;gurķi/gurķu/gurķus/gurķis;agurker/agurk
peppers/bell peppers/bell pepper;paprika/paprikas/papriku;paprika
mushrooms/mushroom;sēnes/sēņu/šampinjoni/šampinjonu;sopp/sjampinjong
spinach;spināti/spinātu/spinātus;spinat
lettuce/salad;salāti/salātu/salātus/lapu salāti;salat
cabbage/cabbages;kāposti/kāpostu/kāpostus/kāposts;kål/hodekål
cauliflower;ziedkāposti/ziedkāpostu/ziedkāposts;blomkål
broccoli;brokoļi/brokoļu/brokoļus/brokolis;brokkoli
beetroot/beets;bietes/biešu/biete;rødbeter/rødbete
peas;zirņi/zirņu/zirņus;erter
beans;pupas/pupu/pupiņas/pupiņu;bønner
corn/sweetcorn;kukurūza/kukurūzas/kukurūzu;mais
avocado/avocados;avokado;avokado/avokadoer
lemons/lemon;citroni/citronu/citronus/citrons;sitroner/sitron
limes/lime;laimi/laimu/laims;lime/limer
oranges/orange;apelsīni/apelsīnu/apelsīnus/apelsīns;appelsiner/appelsin
apples/apple;āboli/ābolu/ābolus/ābols;epler/eple
bananas/banana;banāni/banānu/banānus/banāns;bananer/banan
strawberries/strawberry;zemenes/zemeņu/zemene;jordbær
blueberries/blueberry;mellenes/melleņu/mellene;blåbær
parsley;pētersīļi/pētersīļu/pētersīļus;persille
dill;dilles/diļļu/dille;dill
basil;baziliks/bazilika/baziliku;basilikum
thyme;timiāns/timiāna/timiānu;timian
rosemary;rozmarīns/rozmarīna/rozmarīnu;rosmarin
chocolate;šokolāde/šokolādes/šokolādi;sjokolade
coffee;kafija/kafijas/kafiju;kaffe
tea;tēja/tējas/tēju;te
water;ūdens/ūdeni;vann
beer;alus/alu;øl
white wine;baltvīns/baltvīna/baltvīnu;hvitvin
red wine;sarkanvīns/sarkanvīna/sarkanvīnu;rødvin
ice cream;saldējums/saldējuma/saldējumu;is/iskrem`.split('\n').map(r => { const [en, lv, no] = r.split(';').map(x => x.split('/')); return { en, lv, no } });
  const IDX = { en: {}, lv: {}, no: {} };
  FOOD.forEach((f, i) => { for (const l in IDX) f[l].forEach(a => { if (IDX[l][a] === undefined) IDX[l][a] = i }) });
  const food = (name, l) => { const i = IDX[l] && IDX[l][(name || '').toLowerCase()]; return i === undefined ? null : i };
  const foodName = (i, l) => FOOD[i][l][0];
  // Products a browser often writes when someone speaks English with an accent.
  const MIS = { en: { salmon: 'some on/someone/sermon/simon/salman/salmond/seaman/solomon/summon/saloon', butter: 'better/batter/but a/butler/bata/water butter', cream: 'green/crime/grim/creme/scream/dream/krim/crim', flour: 'flower/flowers/floor', eggs: 'x/ex/acts/legs/axe/eks/aches', pork: 'fork/park/bork', leeks: 'leaks/legs of leek', peas: 'peace/piece/pies', beans: 'beings/bins/beams', thyme: 'time/taim', dill: 'deal/till/dil', cod: 'cold/caught/god/cot/code', beef: 'beaf/biff/beeth/brief', ham: 'him/hum/hem', milk: 'mil/malik/milky/mill', cheese: 'she is/jeez/cheers/chess/tease', chicken: 'kitchen/checking/chichen/checkin', rice: 'rise/rights/price/raise', onions: 'unions/onion s/opinions', carrots: 'characters/carats/parrots', potatoes: 'potato s/but a toes', bread: 'bred/breath/red', lemons: 'lemon s/le mans/limits', oil: 'oy/all/or ill', sugar: 'shooter/shuga/suger', salt: 'sold/sort/salts', shrimp: 'shrink/trim/shrimpy', mushrooms: 'mash rooms/mushroom s/marshrooms', lettuce: 'let us/letters', lamb: 'lamp/lam', duck: 'dock/dark', tuna: 'tunnel/tuner/toona', parsley: 'partially/parcel', garlic: 'gothic/garlick' }, lv: {}, no: {} };
  const MISI = { en: {}, lv: {}, no: {} };
  for (const l in MIS) for (const n in MIS[l]) MIS[l][n].split('/').forEach(a => { const i = IDX[l][n]; if (i !== undefined && IDX[l][a] === undefined) MISI[l][a] = i });
  const snd = s => s.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, '').replace(/ø/g, 'o').replace(/æ/g, 'e').replace(/ph/g, 'f').replace(/th/g, 't').replace(/sch|sh|ch/g, 's').replace(/[cq]/g, 'k').replace(/z/g, 's').replace(/w/g, 'v').replace(/y/g, 'i').replace(/[h\s-]/g, '').replace(/(.)\1+/g, '$1');
  const bone = s => s[0] + s.slice(1).replace(/[aeiou]/g, '');
  function dist(a, b) { let p = Array.from({ length: b.length + 1 }, (_, i) => i); for (let i = 1; i <= a.length; i++) { const c = [i]; for (let j = 1; j <= b.length; j++) c[j] = Math.min(p[j] + 1, c[j - 1] + 1, p[j - 1] + (a[i - 1] === b[j - 1] ? 0 : 1)); p = c } return p[b.length] }
  const SOUND = {}; for (const l in IDX) SOUND[l] = Object.keys(IDX[l]).map(a => { const s = snd(a); return [s, bone(s), IDX[l][a]] });
  // nearest product by sound; the screen always asks before trusting it
  function near(name, l) {
    const a = snd(name || ''); if (a.length < 3) return null; const ab = bone(a); let best = null, bd = 9;
    for (const [s, b, i] of SOUND[l]) { if (Math.abs(s.length - a.length) > 3) continue; const d = dist(a, s) + .5 * dist(ab, b), lim = Math.min(a.length, s.length) < 5 ? 1 : Math.min(a.length, s.length) < 8 ? 2 : 3; if (d <= lim && d < bd) { bd = d; best = i } }
    return best;
  }
  // which product is it: known, learned from an earlier correction, a usual mishearing, or a guess by sound
  function which(name, l, learned) {
    const k = key(name); if (!k) return {}; const t = learned && learned[k];
    if (t) return typeof t.food === 'number' ? { food: t.food, sure: true } : { name: t.name, sure: true };
    const f = food(k, l); if (f !== null) return { food: f, sure: true };
    if (MISI[l][k] !== undefined) return { food: MISI[l][k], sure: true, swapped: true };
    const n = near(k, l); return n === null ? { name } : { food: n, sure: false };
  }
  // browsers offer several versions of one sentence: take the one that makes sense as a stock count
  function choose(list, l, learned) {
    let best = list[0], bs = -1e9;
    list.forEach((t, i) => { const p = parse(t, l); let v = -i * .3; if (p.undo || p.fix) v += 4; for (const r of p.rows) { const w = which(r.name, l, learned); v += (w.sure && !w.swapped ? 3 : w.food !== undefined ? 1.5 : 0) + (r.qty !== null && r.unit ? 2 : r.qty !== null ? .5 : -2) + (r.name ? 0 : -1.5) } v /= Math.max(1, Math.sqrt(p.rows.length)); if (v > bs) { bs = v; best = t } });
    return best;
  }
  const key = s => (s || '').toLowerCase().trim();
  const ONE = { en: { pc: 'pc', box: 'box', bag: 'bag', bottle: 'bottle', can: 'can', tray: 'tray', pack: 'pack', bunch: 'bunch', jar: 'jar', bucket: 'bucket' }, lv: { box: 'kaste', bag: 'maiss', bottle: 'pudele', can: 'bundža', tray: 'paplāte', pack: 'paka', bunch: 'saišķis', jar: 'burka', bucket: 'spainis' }, no: { box: 'kasse', bag: 'pose', bottle: 'flaske', can: 'boks', pack: 'pakke', bunch: 'bunt', bucket: 'bøtte' } };
  const unitLabel = (u, l, q) => u && q === 1 && ONE[l][u] ? ONE[l][u] : u ? (UNIT_LABEL[l][u] || (u === 'l' ? 'L' : u)) : '';
  const HOLDS = { box: 1, bag: 1, bottle: 1, can: 1, tray: 1, pack: 1, jar: 1, bucket: 1 };
  // how much product a line really is: 3 cans of 2.5 kg = 7.5 kg
  function total(r) {
    if (r.qty === null || !r.unit) return null; let v = r.qty, u = r.unit;
    if (r.pack) { const p = r.pack.split(' '); v *= parseFloat(p[0]); u = p[1] } else if (HOLDS[u] || u === 'bunch') return null;
    if (BASE[u]) { v *= BASE[u][1]; u = BASE[u][0] === 'w' ? 'kg' : 'l' }
    return { v: +v.toFixed(3), u };
  }
  const api = { total, HOLDS, parse, food, foodName, which, choose, key, UNITS, unitLabel };
  if (typeof module !== 'undefined' && module.exports) module.exports = api; else root.Count = api;
})(typeof self !== 'undefined' ? self : this);

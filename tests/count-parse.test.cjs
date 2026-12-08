const { parse, food, foodName, which, choose, total } = require('../public/count/parse.js');
const test = require('node:test'), assert = require('node:assert');
const f = (t, l) => parse(t, l).rows.map(r => `${r.name}|${r.qty}|${r.unit}${r.pack ? '|' + r.pack : ''}`).join(' ; ');
const C = [
  ['en', 'Salmon four kilos, cream twelve litres, butter three boxes', 'salmon|4|kg ; cream|12|l ; butter|3|box'],
  ['en', 'four kilos of salmon and twelve litres of cream', 'salmon|4|kg ; cream|12|l'],
  ['en', 'Salmon 4 kg cream 12 L butter 3 boxes', 'salmon|4|kg ; cream|12|l ; butter|3|box'],
  ['en', 'salmon 4.5kg', 'salmon|4.5|kg'], ['en', 'potatoes twenty five kilos', 'potatoes|25|kg'],
  ['en', 'flour two and a half kilos', 'flour|2.5|kg'], ['en', 'half a box of lemons', 'lemons|0.5|box'],
  ['en', 'salmon for kilos', 'salmon|4|kg'], ['en', 'cream to litres', 'cream|2|l'],
  ['en', 'cream thirty five percent twelve litres', 'cream 35%|12|l'], ['en', 'eggs one hundred and eighty', 'eggs|180|null'],
  ['en', 'beef one kilo two hundred grams', 'beef|1.2|kg'], ['en', 'flour four 10 kilo bags', 'flour|4|bag|10 kg'],
  ['en', 'a box of tomatoes', 'tomatoes|1|box'], ['en', 'olive oil six full bottles', 'olive oil|6|bottle'],
  ['en', 'two point five litres of milk', 'milk|2.5|l'], ['en', 'salmon', 'salmon|null|null'], ['en', 'four kilos', 'null|4|kg'],
  ['lv', 'Lasis četri kilogrami, krējums divpadsmit litri, sviests trīs kastes', 'lasis|4|kg ; krējums|12|l ; sviests|3|box'],
  ['lv', 'četri kilogrami laša un divpadsmit litri krējuma', 'laša|4|kg ; krējuma|12|l'],
  ['lv', 'lasis 4 kg krējums 12 l', 'lasis|4|kg ; krējums|12|l'], ['lv', 'milti pusotrs kilograms', 'milti|1.5|kg'],
  ['lv', 'kartupeļi divdesmit pieci kilogrami', 'kartupeļi|25|kg'], ['lv', 'sīpoli divarpus kilogrami', 'sīpoli|2.5|kg'],
  ['lv', 'olas simts astoņdesmit gabali', 'olas|180|pc'], ['lv', 'citroni puse kastes', 'citroni|0.5|box'], ['lv', 'milti divi ar pusi kilogrami', 'milti|2.5|kg'],
  ['no', 'Laks fire kilo, fløte tolv liter, smør tre kasser', 'laks|4|kg ; fløte|12|l ; smør|3|box'],
  ['no', 'fire kilo laks og tolv liter fløte', 'laks|4|kg ; fløte|12|l'], ['no', 'poteter tjuefem kilo', 'poteter|25|kg'],
  ['no', 'melk en liter', 'melk|1|l'], ['no', 'mel halvannen kilo', 'mel|1.5|kg'], ['no', 'mel to og en halv kilo', 'mel|2.5|kg'], ['no', 'en halv kasse sitroner', 'sitroner|0.5|box'], ['no', 'løk 12,5 kg', 'løk|12.5|kg']
];
for (const [l, t, e] of C) test(`${l}: ${t}`, () => assert.equal(f(t, l), e));
test('undo', () => { assert.ok(parse('undo', 'en').undo); assert.ok(parse('Dzēs to', 'lv').undo); assert.ok(parse('angre', 'no').undo) });
test('fix', () => { assert.equal(parse('no, five kilos', 'en').fix.qty, 5); assert.equal(parse('nē pieci', 'lv').fix.qty, 5); assert.equal(parse('nei fem kilo', 'no').fix.qty, 5) });
test('one list language', () => { assert.equal(foodName(food('laša', 'lv'), 'en'), 'salmon'); assert.equal(foodName(food('fløte', 'no'), 'lv'), 'krējums'); assert.equal(food('smoked salmon', 'en'), null) });

const w = (n, l, m) => { const r = which(n, l || 'en', m); return (r.food !== undefined ? foodName(r.food, 'en') : r.name) + (r.sure ? '' : '?') };
test('accent: units and numbers', () => { assert.equal(f('salmon for kills', 'en'), 'salmon|4|kg'); assert.equal(f('cream twelve leaders', 'en'), 'cream|12|l'); assert.equal(f('better tree books', 'en'), 'better|3|box'); assert.equal(f('green 12 letters better 3 boxers', 'en'), 'green|12|l ; better|3|box') });
test('accent: products', () => { assert.equal(w('some on'), 'salmon'); assert.equal(w('green'), 'cream'); assert.equal(w('better'), 'butter'); assert.equal(w('tomatos'), 'tomatoes?'); assert.equal(w('brokoli'), 'broccoli?'); assert.equal(w('smoked salmon'), 'smoked salmon?'); assert.equal(w('foie gras'), 'foie gras?'); assert.equal(w('veal'), 'veal?'); assert.equal(w('burkani', 'lv'), 'carrots?') });
test('learned correction wins', () => { assert.equal(w('samurai', 'en', { samurai: { food: food('salmon', 'en') } }), 'salmon'); assert.equal(w('turbo', 'en', { turbo: { name: 'Turbot' } }), 'Turbot') });
test('best version of a sentence', () => assert.equal(choose(['sermon for killers', 'salmon for kilos', 'salmon four kilos'], 'en'), 'salmon for kilos'));

test('pack sizes', () => {
  assert.equal(f('tomatoes three cans of two and a half kilos', 'en'), 'tomatoes|3|can|2.5 kg');
  assert.equal(f('tomatoes 3 cans 2.5 kg each beans 4 cans 800 g', 'en'), 'tomatoes|3|can|2.5 kg ; beans|4|can|800 g');
  assert.equal(f('three cans of tomatoes and two boxes of butter', 'en'), 'tomatoes|3|can ; butter|2|box');
  assert.equal(f('eggs six trays of thirty', 'en'), 'eggs|6|tray|30 pc');
  assert.equal(f('two boxes of 35% cream', 'en'), '35% cream|2|box');
  assert.equal(f('tomāti trīs bundžas pa divarpus kilogramiem', 'lv'), 'tomāti|3|can|2.5 kg');
  assert.equal(f('eļļa divas kannas', 'lv').split('|')[1], '2');
  assert.equal(f('olas sešas paplātes pa trīsdesmit', 'lv'), 'olas|6|tray|30 pc');
  assert.equal(f('tomater tre bokser på 2,5 kilo løk en kasse', 'no'), 'tomater|3|can|2.5 kg ; løk|1|box');
  assert.equal(f('salmon 4 kg cream 12 L butter 3 boxes', 'en'), 'salmon|4|kg ; cream|12|l ; butter|3|box');
  assert.deepEqual(total({ qty: 4, unit: 'can', pack: '800 g' }), { v: 3.2, u: 'kg' }); assert.equal(total({ qty: 4, unit: 'can', pack: null }), null);
});

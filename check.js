// Self-check for the pure logic in index.html: node check.js
const assert = require('assert');
const src = require('fs').readFileSync(__dirname + '/index.html', 'utf8').match(/<script>([\s\S]*)<\/script>/)[1];
const cut = (a, b) => src.slice(src.indexOf(a), src.indexOf(b));
eval(cut('const GRADES', 'const KEY') + cut('const norm', 'const cur') +
  cut('function score', 'async function loadSet') + cut('function parsePaste', "$('import')") + cut('function wrGrade', 'const TIER_COLS'));

assert.equal(score('A+'), 12);
assert.equal(score('3.5'), 8.4);
assert.equal(score('58.2%'), 58.2);
assert.equal(spearman([1, 2, 3, 4], [10, 20, 30, 40]), 1);
assert.equal(spearman([1, 2, 3, 4], [4, 3, 2, 1]), -1);
const p = parsePaste('Llanowar Elves: B- solid playable\nFire // Ice\tA');
assert.deepEqual(p['llanowar elves'], { g: 'B-', n: 'solid playable' });
assert.equal(p['fire'].g, 'A');
assert.equal(parsePaste('70,000 Light-Years from Home\tD+')['70,000 light-years from home'].g, 'D+');
assert.equal(parsePaste('Name\tColor\tGIH WR\nShock\tR\t57.3%')['shock'].g, '57.3%');
assert.equal(wrGrade(0), 'C');
assert.equal(wrGrade(0.17), 'C+');
assert.equal(wrGrade(-0.17), 'C-');
assert.equal(wrGrade(2.1), 'A');
assert.equal(wrGrade(2.2), 'A+');
assert.equal(wrGrade(-1.9), 'F');
console.log('ok');

// The rules of the workbook, read out of the page itself. Run: node --test
import { test } from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';

const page = readFileSync(new URL('../docs/workbook.html', import.meta.url), 'utf8');
const between = (a, b) => page.slice(page.indexOf(a), page.indexOf(b));

function workbook() {
  const code = between('const CATALOG', '// ---------- header + tabs')
    + '\nreturn { CATALOG, state, eachControl, eachSub, subControls, subCompliance, maxMaturity, subMaturity, domainCompliance, overall, subKey, domKey };';
  return new Function('localStorage', code)({ getItem: () => null, setItem() {} });
}
const find = (w, code, num) => { let hit; w.eachSub((b, d, s) => { if (b.code === code && s.num === num) hit = [b, d, s]; }); return hit; };
const mark = (w, controls, status) => controls.forEach((c) => { w.state.controls[c.key] = { status }; });

test('the list holds the 875 controls the document numbers, each with a key of its own', () => {
  const w = workbook(); const keys = new Set(); let n = 0;
  w.eachControl((b, d, s, a, c) => { n++; keys.add(c.key); });
  assert.equal(n, 875); assert.equal(keys.size, 875);
});

test('one control short of complete holds a subdomain at level 2, whatever level was chosen', () => {
  const w = workbook(); const at = find(w, 'CRB', '5.5'); const list = w.subControls(at[2]);
  assert.equal(list.length, 7);
  mark(w, list.slice(0, 6), 'compliant');
  w.state.maturity[w.subKey(at[0], at[2])] = { level: 4 };
  assert.equal(Math.round(w.subCompliance(...at) * 100), 86);
  assert.equal(w.maxMaturity(...at), 2); assert.equal(w.subMaturity(...at), 2);
  mark(w, list, 'compliant');
  assert.equal(w.maxMaturity(...at), 5); assert.equal(w.subMaturity(...at), 4);
});

test('a control that does not apply leaves the count, and so does a subdomain', () => {
  const w = workbook(); const at = find(w, 'CRB', '8.4'); const list = w.subControls(at[2]);
  mark(w, list.slice(0, 3), 'compliant'); mark(w, list.slice(3), 'na');
  assert.equal(w.subCompliance(...at), 1);
  w.state.soa[w.subKey(at[0], at[2])] = 'na';
  assert.equal(w.subCompliance(...at), null);
});

test('every domain weighs the same in the overall figure, whatever the number of its controls', () => {
  const share = (code, section) => {
    const w = workbook(); let n = 0;
    w.eachControl((b, d, s, a, c) => { if (b.code === code && d.section === section) { w.state.controls[c.key] = { status: 'compliant' }; n++; } });
    return [n, w.overall('c')];
  };
  assert.deepEqual(share('TPRM', '10'), [2, 1 / 25]);
  assert.deepEqual(share('CRB', '5'), [248, 1 / 25]);
});

test('a press puts the keyboard back on the same button after the page is drawn again', () => {
  const code = between('function again(', 'function refreshHeader()');
  const draw = () => ['a', 'b', 'c'].map((name) => ({ name, focus(o) { doc.activeElement = this; this.how = o; } }));
  let list = draw(); const doc = { activeElement: list[1] };
  const again = new Function('qsa', '$', 'document', code + '\nreturn again;')(() => list, () => null, doc);
  again('any', () => { list = draw(); doc.activeElement = null; });
  assert.equal(doc.activeElement, list[1]); assert.deepEqual(list[1].how, { preventScroll: true });
  doc.activeElement = null;
  again('any', () => { list = draw(); });
  assert.equal(doc.activeElement, null);
});

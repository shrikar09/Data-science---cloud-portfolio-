import assert from 'node:assert/strict';
import {readFileSync} from 'node:fs';
import {predict} from '../public/inference.mjs';
const m=JSON.parse(readFileSync(new URL('../public/model.json',import.meta.url)));
for(const x of m.samples){const r=predict(m,x.pixels);assert.equal(r.ranking.length,10);assert.ok(Math.abs(r.ranking.reduce((s,p)=>s+p.probability,0)-1)<1e-10);assert.equal(r.label,r.ranking[0].label);}
assert.throws(()=>predict(m,Array(64).fill(0)));assert.throws(()=>predict(m,Array(64).fill(17)));assert.throws(()=>predict(m,[1]));
assert.throws(()=>predict(m,Array(64).fill(NaN)));
console.log("Inference validation and probability checks passed");

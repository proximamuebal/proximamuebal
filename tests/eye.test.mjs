import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import vm from 'node:vm';
const html=readFileSync(new URL('../docs/eye/index.html',import.meta.url),'utf8');
const code=html.match(/<script>([\s\S]*?)<\/script>/)[1];
new vm.Script(code);
assert.doesNotMatch(html,/<button\b/i);
assert.match(html,/stage\.addEventListener\('pointerdown'/);
assert.match(html,/nextBlink = time \+ blinkInterval\(time\)/);
assert.match(html,/drift \* outer/);
const logic=html.match(/\/\* LOGIC START \*\/([\s\S]*?)\/\* LOGIC END \*\//)[1];
const c={};vm.createContext(c);vm.runInContext('const blinkFrames=18, centers=[[140,88],[178,89],[102,89]];'+logic+';globalThis.e={blinkIndex,blinkInterval,easePoint,pick}',c);
const e=c.e;
assert.equal(e.blinkIndex(999,1000),-1);
assert.equal(e.blinkIndex(1000,1000),0);
assert.equal(e.blinkIndex(1290,1000),17);
assert.equal(e.blinkIndex(1300,1000),-1);
for(let t=0;t<50000;t+=500){assert.ok(e.blinkInterval(t)>=3200&&e.blinkInterval(t)<=5400);}
assert.equal(e.pick([178,89])[0],1);
const p=e.easePoint([140,88],[178,89],16);assert.ok(p[0]>140&&p[0]<178);
assert.equal(e.easePoint([140,88],[178,89],0)[0],140);
const readme=readFileSync(new URL('../README.md',import.meta.url),'utf8');
assert.doesNotMatch(readme,/lycoris/i);
assert.match(readme,/https:\/\/t\.me\/dddeeesssvv/);
assert.match(readme,/Discord-proxx1ma/);
console.log('PASS: existing atlas, pointer click, autonomous blink, motion interpolation, contacts, no buttons or flowers');

assert.match(html,/pointerPresent \|\| time - lastMotion/);
assert.match(html,/following && time >= nextBlink/);

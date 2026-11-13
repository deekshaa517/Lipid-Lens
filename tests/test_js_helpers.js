// Extract and execute the mathematical routines from the frozen app, without rewriting them.
// Run from project root: node tests/test_js_helpers.js ../index.html
const fs=require('fs'),vm=require('vm'),assert=require('assert');
const p=process.argv[2]||'index.html';
const html=fs.readFileSync(p,'utf8');
function between(a,b){const start=html.indexOf(a),end=html.indexOf(b,start);if(start<0||end<0)throw Error('Source markers not found: '+a);return html.slice(start,end);}
const stat=between('function gammln(', '// QR-independent normal-equation');
const welch=between('function welchTest(', 'function runRobustWelch(');
const context=vm.createContext({Math,Number,Array});vm.runInContext(stat+'\n'+welch,context);
const tests=[];
function test(name,run){try{run();tests.push([name,'PASS']);}catch(e){tests.push([name,'FAIL',e.message]);}}
test('BH adjustment standard vector',()=>{const result=context.bh([.01,.04,.03,.20]);const target=[.04,.05333333333333334,.05333333333333334,.20];result.forEach((x,i)=>assert.ok(Math.abs(x-target[i])<1e-10));});
test('Holm adjustment standard vector',()=>{const result=context.holm([.01,.04,.03,.20]);const target=[.04,.09,.09,.20];result.forEach((x,i)=>assert.ok(Math.abs(x-target[i])<1e-10));});
test('Undefined F does not imply significance',()=>{assert.ok(Number.isNaN(context.pF(NaN,2,12)),`pF(NaN) returned ${context.pF(NaN,2,12)}; expected NaN`);});
test('Positive infinite F implies p=0',()=>assert.strictEqual(context.pF(Infinity,2,12),0));
test('Zero F implies p=1',()=>assert.ok(Math.abs(context.pF(0,2,12)-1)<1e-10));
test('Welch one-way null same mean',()=>{const r=context.welchTest([[1,2,3,4],[1,2,3,4],[1,2,3,4]]);assert.ok(Math.abs(r.F)<1e-10&&Math.abs(r.p-1)<1e-10);});
console.log('Lipid Lens source:',p);for(const row of tests)console.log(row.join(' | '));console.log(`${tests.filter(x=>x[1]==='PASS').length}/${tests.length} passed`);if(tests.some(x=>x[1]==='FAIL'))process.exitCode=1;

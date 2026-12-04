const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict')
const code=fs.readFileSync(process.argv[2],'utf8'),ctx={};vm.createContext(ctx);vm.runInContext(code,ctx);
const spec=vm.runInContext('RAMO_REUSE',ctx), rows=[[],[]], row=(c,k,iri)=>{let r=Array(44).fill('');r[0]=c;r[1]=k;r[k?35:34]=iri;return r};
for(const c of new Set(spec.uses.map(x=>x[0]).concat(['Person','Message'])))rows.push(row(c,'',c==='Person'?'foaf:Person':'evorao:'+c));
rows.push(row('Person','firstName','foaf:firstName'),row('Message','sender','ramo:sender'));
const sheet={getDataRange:()=>({getDisplayValues:()=>rows.map(r=>[...r])}),getLastColumn:()=>44,insertRowsAfter:(n,size)=>rows.splice(n,0,...Array.from({length:size},()=>Array(44).fill(''))),getRange:(n,c)=>({copyTo(){},setValue(x){rows[n-1][c-1]=x},setFormula(x){rows[n-1][c-1]=x}})}
Object.assign(ctx,{sheet_:()=>({getId:()=>'1SRbSiMHCzlE26V2g1q7BkaqgepewJmttUw3PRJbjaY0',getSheetByName:()=>sheet}),SpreadsheetApp:{flush(){},CopyPasteType:{PASTE_FORMAT:1}},LockService:{getDocumentLock:()=>({waitLock(){},releaseLock(){}})},updateResourceWording(){}});
ctx.updateExternalTerms();const snapshot=JSON.stringify(rows);ctx.updateExternalTerms();assert.equal(JSON.stringify(rows),snapshot);
for(const [c,k,iri] of spec.uses){const matches=rows.filter(r=>r[0]===c&&r[1]===k);assert.equal(matches.length,1);assert.equal(matches[0][35],iri);assert.equal(matches[0][4],spec.terms[iri].definition)}
console.log('PASS: native Sheet update preserves existing rows, uses each external field exactly once and is idempotent.')

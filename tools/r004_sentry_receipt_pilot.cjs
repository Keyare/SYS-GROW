'use strict';
const {generateKeyPairSync,sign,verify,createHash}=require('node:crypto');
const assert=require('node:assert/strict');
const hash=x=>createHash('sha256').update(x).digest('hex');
const keys=Array.from({length:4},()=>generateKeyPairSync('ed25519'));
const ids=['A','B','C','D'];
const roster=Object.fromEntries(ids.map((id,i)=>[id,{key:keys[i].publicKey,owner:id,active:true}]));
const ctx={project:'SYS-GROW-test',epoch:7,snapshot:hash('fictional-snapshot'),task:'task-24',now:100};
const base={project:ctx.project,epoch:ctx.epoch,snapshot:ctx.snapshot,task:ctx.task,expires:120,digest:hash('synthetic result')};
// Fixed ordered primitive fields; not a general JSON canonicalization standard.
function bytes(r){return Buffer.from(JSON.stringify(['SYS-GROW-RECEIPT-v1',r.project,r.epoch,r.snapshot,r.task,r.expires,r.digest,r.id]));}
function receipt(i,changes={}){const r={...base,id:ids[i],...changes};return {...r,sig:sign(null,bytes(r),keys[i].privateKey).toString('hex')};}
function valid(r,context,members){try{const m=members[r.id];return !!m?.active&&r.project===context.project&&r.epoch===context.epoch&&r.snapshot===context.snapshot&&r.task===context.task&&Number.isSafeInteger(r.expires)&&context.now<r.expires&&/^[a-f0-9]{64}$/.test(r.digest)&&/^[a-f0-9]{128}$/.test(r.sig)&&verify(null,bytes(r),m.key,Buffer.from(r.sig,'hex'));}catch{return false;}}
function certificate(rs,context,members){if(rs.length!==3||!rs.every(r=>valid(r,context,members)))return false;return new Set(rs.map(r=>r.id)).size===3&&new Set(rs.map(r=>members[r.id].owner)).size===3&&new Set(rs.map(r=>r.digest)).size===1;}
const a=receipt(0),b=receipt(1),c=receipt(2),d=receipt(3);
const revoked={...roster,B:{...roster.B,active:false}},concentrated={...roster,B:{...roster.B,owner:'A'}};
const checks=[['valid 3-of-4',certificate([a,b,c],ctx,roster)],['alternate valid quorum',certificate([a,c,d],ctx,roster)],['insufficient quorum',!certificate([a,b],ctx,roster)],['duplicate signer',!certificate([a,a,c],ctx,roster)],['tampered result',!valid({...a,digest:hash('altered')},ctx,roster)],['forged signature',!valid({...a,sig:b.sig},ctx,roster)],['wrong project',!valid(receipt(0,{project:'other'}),ctx,roster)],['wrong task',!valid(receipt(0,{task:'other'}),ctx,roster)],['stale epoch',!valid(receipt(0,{epoch:6}),ctx,roster)],['wrong snapshot',!valid(receipt(0,{snapshot:hash('other')}),ctx,roster)],['expired',!valid(a,{...ctx,now:120},roster)],['revoked signer',!certificate([a,b,c],ctx,revoked)],['shared owner',!certificate([a,b,c],ctx,concentrated)],['conflicting evidence',!certificate([a,b,receipt(2,{digest:hash('different')})],ctx,roster)]];
for(const [name,pass] of checks)assert(pass,name);
console.log(JSON.stringify({checks:checks.map(([name,pass])=>({name,pass})),total:checks.length,passed:checks.filter(x=>x[1]).length,signature_bytes:Buffer.from(a.sig,'hex').length,limitations:'Local ephemeral keys; trusted synthetic roster, owner labels and clock; not consensus, proof of ownership, or scientific validation.'},null,2));

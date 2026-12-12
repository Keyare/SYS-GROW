function experiment(){
 const window=3, blocks=[["a"],["a","b"],[],[]], presence=new Set(),counts=new Map(),rows=[];
 for(let i=0;i<blocks.length;i++){
   if(i>=window)for(const h of blocks[i-window]){presence.delete(h);let n=counts.get(h)-1;if(n===0)counts.delete(h);else counts.set(h,n);}
   for(const h of blocks[i]){presence.add(h);counts.set(h,(counts.get(h)||0)+1);}
   rows.push({height:i+1,legacyA:presence.has("a"),countedA:counts.has("a"),legacyB:presence.has("b"),countedB:counts.has("b")});
 }
 const cases=[rows[0].legacyA&&rows[0].countedA,rows[1].legacyB&&rows[1].countedB,rows[2].legacyA&&rows[2].countedA,!rows[3].legacyA&&rows[3].countedA,rows[3].legacyB&&rows[3].countedB];
 if(cases.some(x=>!x))throw Error("unexpected synthetic model");
 return {window,blocks,rows,assertions:cases.length,nominalIndexDays:50001*150/86400,nominalPayloadHours:6,gasExamples:[1,100,1000].map(n=>({n,precompileOnly:1400*n,individualColdStorageWriteAndRead:(22100+2100)*n})),limitations:"Abstract membership model, not upstream execution. Gas components exclude posting, call overhead, calldata, batching, proofs, gas-price conversion, deployment, and state lifetime equivalence."};
}
console.log(JSON.stringify(experiment(),null,2));

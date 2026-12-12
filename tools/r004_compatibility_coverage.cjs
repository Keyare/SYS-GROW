function model(){
 const k=5,v=3,all=Array.from({length:v**k},(_,n)=>Array.from({length:k},(_,i)=>Math.floor(n/v**i)%v));
 function pairs(a){const p=[];for(let i=0;i<k;i++)for(let j=i+1;j<k;j++)p.push(`${i}:${j}:${a[i]}:${a[j]}`);return p}
 const target=new Set(all.flatMap(pairs)),remaining=new Set(target),selected=[];
 while(remaining.size){let best=null,score=0;for(const a of all){const s=pairs(a).filter(x=>remaining.has(x)).length;if(s>score){score=s;best=a}}if(!best)throw Error("no progress");selected.push(best);for(const p of pairs(best))remaining.delete(p)}
 const control=all.slice(0,selected.length), coverage=a=>new Set(a.flatMap(pairs)).size;
 const triples=a=>a.map((x,i)=>a.slice(i+1).flatMap((y,j)=>a.slice(i+j+2).map((z,l)=>`${i}:${i+j+1}:${i+j+l+2}:${x}:${y}:${z}`))).flat();
 const coveredTriples=new Set(selected.flatMap(triples));const missing=all.flatMap(triples).find(t=>!coveredTriples.has(t));
 const result={full:all.length,pairs:target.size,selected:selected.length,covered:coverage(selected),naiveFirstN:coverage(control),tripleCoverage:coveredTriples.size,totalTriples:new Set(all.flatMap(triples)).size,missingTriple:missing,selectedConfigurations:selected,assertions:5};
 if(result.full!==243||result.pairs!==90||result.covered!==90||result.selected>30||!missing)throw Error("assertion failed");return result;
}
console.log(JSON.stringify(model(),null,2));

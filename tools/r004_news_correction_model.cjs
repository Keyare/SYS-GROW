function model(){
 const clients=[{name:"always-online",interval:15,outages:[]},{name:"overnight",interval:15,outages:[[0,480]]},{name:"weekend",interval:30,outages:[[0,2880]]},{name:"weekly-reader",interval:60,outages:[[0,10080]]}];
 const events=[{id:"original",minute:0},{id:"correction",minute:30},{id:"retraction",minute:120}];
 const windows=[360,1440,10080,43200];
 const results=windows.map(retention=>({retention,clients:clients.map(c=>{
   const seen={};for(let t=0;t<=10140;t+=c.interval){if(c.outages.some(([a,b])=>a<=t&&t<b))continue;for(const e of events){if(e.minute<=t&&t-e.minute<=retention&&seen[e.id]===undefined)seen[e.id]=t-e.minute;}}
   return {name:c.name,received:Object.keys(seen).length,delay:seen};
 })}));
 const assert=(x)=>{if(!x)throw Error("assertion failed")};assert(results[0].clients[0].received===3);assert(results[0].clients[1].received===1);assert(results[0].clients[2].received===0);assert(results[1].clients[1].received===3);assert(results[2].clients[3].received===3);assert(results[3].clients.every(c=>c.received===3));assert(results.every((r,i)=>i===0||r.clients.every((c,j)=>c.received>=results[i-1].clients[j].received)));return {clients,events,results,assertions:7};
}
console.log(JSON.stringify(model(),null,2));

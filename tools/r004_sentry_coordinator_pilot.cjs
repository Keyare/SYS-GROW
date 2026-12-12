function experiment(){
 const assert=(x,m)=>{if(!x)throw Error(m)};
 function run(mode){
  const tasks=Array.from({length:24},(_,i)=>({id:i,owner:null,lease:0,epoch:0,done:false,review:null}));
  let tick=0,accepted=0,recovered=0,conflicts=0;
  const online=t=>t<8||t>=16;
  const available=t=>mode!=="central"||online(t);
  function claim(j,w,t){if(!available(t)||j.done||(j.owner!==null&&t<j.lease))return null;if(j.owner!==null)recovered++;j.owner=w;j.lease=t+2;j.epoch++;return j.epoch}
  function finish(j,w,e,t){if(!available(t)||j.done||j.owner!==w||j.epoch!==e||t>=j.lease)return false;j.done=true;accepted++;return true}
  for(;tick<24;tick++){
   const j=tasks[tick],w=tick%6,e=claim(j,w,tick);
   if(e!==null){if(claim(j,(w+1)%6,tick)!==null)conflicts++;if(tick!==3){assert(finish(j,w,e,tick),"completion");j.review=(w+1)%6}}
  }
  const by24=accepted;
  for(const j of tasks.filter(j=>!j.done)){
   const t=24+j.id,w=(j.id+1)%6,old=j.epoch,e=claim(j,w,t);
   if(e!==null){if(old)assert(!finish(j,j.id%6,old,t),"stale completion");assert(finish(j,w,e,t),"recovery");j.review=(w+1)%6}
  }
  return {mode,completed_by_tick24:by24,eventual_completed:accepted,reassigned_expired_claims:recovered,conflicting_claims:conflicts,review_assignments:tasks.filter(j=>j.review!==null&&j.review!==j.owner).length}
 }
 function subsets(n,q){let s=[];for(let mask=0;mask<(1<<n);mask++){let a=[];for(let i=0;i<n;i++)if(mask&(1<<i))a.push(i);if(a.length===q)s.push(a)}return s}
 function quorum(n,q,f){const sets=subsets(n,q);let min=n,witness=null;for(const a of sets)for(const b of sets){let overlap=a.filter(x=>b.includes(x));if(overlap.length<min){min=overlap.length;witness=[a,b]}}return {n,q,f,min_intersection:min,safe_intersection:min>f,available_after_f_crashes:n-f>=q,witness}}
 const runs=["central","federated_ideal","sentry_overlay_ideal"].map(run);
 const quorums=[quorum(3,2,1),quorum(4,3,1),quorum(7,5,2)];
 const checks=[
 ["central loses eight available scheduling slots",runs[0].completed_by_tick24===15],
 ["ideal federation completes 23 of 24 by deadline",runs[1].completed_by_tick24===23],
 ["ideal Sentry overlay equals federation",JSON.stringify({...runs[1],mode:"same"})===JSON.stringify({...runs[2],mode:"same"})],
 ["all tasks eventually complete",runs.every(x=>x.eventual_completed===24)],
 ["no duplicate accepted claims in serialized model",runs.every(x=>x.conflicting_claims===0)],
 ["expired claim recovered",runs.every(x=>x.reassigned_expired_claims===1)],
 ["distinct worker review assigned",runs.every(x=>x.review_assignments===24)],
 ["3-node majority unsafe under one equivocation",!quorums[0].safe_intersection],
 ["4-node 3-quorum meets intersection for f=1",quorums[1].safe_intersection&&quorums[1].available_after_f_crashes],
 ["7-node 5-quorum meets intersection for f=2",quorums[2].safe_intersection&&quorums[2].available_after_f_crashes]
 ];
 for(const [m,x] of checks)assert(x,m);
 return {runs,quorums,checks:checks.map(([name,pass])=>({name,pass})),limitations:"Single-process abstract serialized queue; ideal availability oracle; no real distributed protocol, cryptographic identity, actual independent review, resource or network measurements. Quorum intersection is necessary, not sufficient for Byzantine consensus."}
}
console.log(JSON.stringify(experiment(),null,2));

function model(){
 const payloadGB=10, rates=[10,20,100,1000];
 const transfer=rates.map(mbps=>({mbps,minutes:payloadGB*8000/mbps/60}));
 const jobs=12,minutesPerJob=10,workers=4;
 const local=jobs*minutesPerJob, parallel=Math.ceil(jobs/workers)*minutesPerJob;
 const batch=rates.map(mbps=>({mbps,uncachedParallelMinutes:parallel+payloadGB*8000/mbps/60,cachedParallelMinutes:parallel,localMinutes:local}));
 const energy=[100,250,400].map(watts=>({watts,usdPerHour:watts/1000*0.12}));
 const checks=[local===120,parallel===30,transfer[2].minutes>13&&transfer[2].minutes<14,batch[0].uncachedParallelMinutes>local,energy[1].usdPerHour===0.03];
 if(checks.some(x=>!x))throw Error("fixture mismatch");
 return {assumptions:{payloadGB,rates,jobs,minutesPerJob,workers,electricityUSDPerKWh:0.12},transfer,batch,energy,assertions:checks.length,limitations:"Hypothetical equal workers, one parallel transfer per worker at assumed effective link speed, no shared uplink contention or download/verification/retry overhead. No measured runtime, real electricity tariff, or like-for-like cloud cost comparison."};
}
console.log(JSON.stringify(model(),null,2));

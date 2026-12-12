function simulate(ttl, outage=0) {
  // A cached snapshot at t=0; revocation at t=1; issuer unavailable until t=outage.
  // A request arrives every integer second. Fail closed once the cached snapshot expires.
  let acceptedAfterRevocation=0,deniedStale=0,deniedRevoked=0,lastRefresh=0,knownRevoked=false;
  for(let t=1;t<=600;t++){
    if(t-lastRefresh>=ttl && t>=outage){lastRefresh=t;knownRevoked=true}
    if(t-lastRefresh>=ttl)deniedStale++;
    else if(knownRevoked)deniedRevoked++;
    else acceptedAfterRevocation++;
  }
  return {ttl,outage,acceptedAfterRevocation,deniedStale,deniedRevoked};
}
const assert=require('node:assert/strict');
const scenarios=[5,30,60,300].flatMap(t=>[simulate(t),simulate(t,120)]);
assert.equal(simulate(5).acceptedAfterRevocation,4);assert.equal(simulate(30).acceptedAfterRevocation,29);assert.equal(simulate(60,120).deniedStale,60);assert.equal(simulate(300,120).acceptedAfterRevocation,299);assert(scenarios.every(s=>s.acceptedAfterRevocation+s.deniedStale+s.deniedRevoked===600));console.log(JSON.stringify(scenarios,null,2));

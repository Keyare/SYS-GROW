function experiment(){
 const records={bank:"bank.example",clinic:"clinic.example"};
 const cases=[
 ["known genuine endpoint","bank","bank.example","web",true,true,true,false,"listed"],
 ["new lookalike","bank","bank-lookalike.example","web",true,true,true,false,"unverified"],
 ["known phishing endpoint","bank","bad.example","web",true,true,true,true,"unverified"],
 ["spoofed caller ID","bank","bank.example","inbound",true,true,true,false,"callback_only"],
 ["expired directory","bank","bank.example","web",true,false,true,false,"unavailable"],
 ["invalid signature","bank","bank.example","web",false,true,true,false,"unavailable"],
 ["unregistered organization","unknown","unknown.example","web",true,true,true,false,"unverified"],
 ["revoked old domain","bank","old-bank.example","web",true,true,true,false,"unverified"],
 ["conflicting signed view","bank","bank.example","web",true,true,false,false,"unavailable"],
 ["authorized site compromised","bank","bank.example","web",true,true,true,false,"listed"],
 ["genuine clinic","clinic","clinic.example","web",true,true,true,false,"listed"],
 ["freshness source unreachable","bank","bank.example","web",true,true,null,false,"unavailable"]
 ];
 const outputs=cases.map(([name,org,endpoint,channel,signed,fresh,consistent,blocked,expected])=>{
  const directory=(!signed||!fresh)?"unavailable":records[org]!==endpoint?"unverified":channel==="inbound"?"callback_only":"listed";
  const witnessed=consistent!==true?"unavailable":directory;
  const hypotheticalAnchor=consistent!==true?"unavailable":directory;
  return {name,denylist:blocked?"blocked":"not_listed",directory,witnessed,hypotheticalAnchor,expected};
 });
 if(outputs.some(x=>x.witnessed!==x.expected))throw Error("fixture outcome mismatch");
 if(outputs.some(x=>x.witnessed!==x.hypotheticalAnchor))throw Error("equivalent consistency models diverged");
 return {cases:outputs,metrics:{fixtures:outputs.length,witnessedExpectedMatches:outputs.filter(x=>x.witnessed===x.expected).length,anchorDifferences:outputs.filter(x=>x.witnessed!==x.hypotheticalAnchor).length,directoryDifferences:outputs.filter(x=>x.directory!==x.witnessed).length},limitations:"Boolean signature, expiry and consistency oracle; no actual crypto, network, fraud-detection rates or latency; listed is identity binding only, not safety."};
}
console.log(JSON.stringify(experiment(),null,2));

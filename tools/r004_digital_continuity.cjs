function continuity(){
 const cases=[["normal",1,1,1,1,1],["vendor offline; offline installer",0,1,1,1,1],["vendor offline; missing installer",0,0,1,1,1],["vendor offline; server-only executable",0,1,0,1,1],["receipt lost",0,1,1,0,1],["license prohibits transfer",0,1,1,1,0],["store database missing purchase",1,1,1,1,1]];
 const rows=cases.map(([name,vendor,bytes,offline,proof,transfer])=>({name,centralOnline:!!(vendor&&bytes&&proof&&name!=="store database missing purchase"),offlineSigned:!!(bytes&&offline&&proof),chainPortable:!!(bytes&&offline&&proof),transferPermitted:!!transfer}));
 const checks=[rows[1].offlineSigned&&rows[1].chainPortable&&!rows[1].centralOnline,!rows[2].chainPortable,!rows[3].chainPortable,!rows[4].chainPortable,!rows[5].transferPermitted,rows[6].chainPortable&&!rows[6].centralOnline,rows.every(x=>x.offlineSigned===x.chainPortable)];
 if(checks.some(x=>!x))throw Error("fixture mismatch");
 return {rows,assertions:checks.length,limitations:"Assumes equivalent surviving proof and compatible executable; no chain, digital signature, DRM, network, legal or user test. Nontransferable licenses can remain usable by original owner; transfer is separate."};
}
console.log(JSON.stringify(continuity(),null,2));

// Synthetic cost arithmetic only; no network calls or actual chain fees.
function batchModel(records,batchSize,anchorCost,perRecordCost){
  if(!Number.isSafeInteger(records)||records<1||!Number.isSafeInteger(batchSize)||batchSize<1||!Number.isFinite(anchorCost)||anchorCost<0||!Number.isFinite(perRecordCost)||perRecordCost<0) throw new RangeError("Invalid model input");
  const anchors=Math.ceil(records/batchSize);
  return {anchors,totalCost:anchors*anchorCost+records*perRecordCost,costPerRecord:(anchors*anchorCost+records*perRecordCost)/records};
}
function testModel(){
 const tests=[
  ["one per record",()=>batchModel(1000,1,1,0).anchors===1000],
  ["full batch",()=>batchModel(1000,1000,1,0).costPerRecord===0.001],
  ["partial batch",()=>batchModel(101,100,1,0).anchors===2],
  ["offchain overhead",()=>batchModel(1000,1000,1,0.01).totalCost===11],
  ["invalid size",()=>{try{batchModel(1,0,1,0);return false}catch(e){return e instanceof RangeError}}],
  ["negative cost",()=>{try{batchModel(1,1,-1,0);return false}catch(e){return e instanceof RangeError}}]
 ];
 return tests.map(([name,check])=>({name,passed:check()}));
}
if(require.main===module){const tests=testModel();console.log(JSON.stringify({tests,scenarios:[1,10,100,1000].map(b=>({records:1000,batchSize:b,anchorCost:1,perRecordCost:0.01,...batchModel(1000,b,1,0.01)}))},null,2));if(tests.some(t=>!t.passed))process.exitCode=1;}
module.exports={batchModel,testModel};

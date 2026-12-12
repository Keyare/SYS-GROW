function model(){
 const rows=[1,10,100,1000,10000].map(n=>({events:n,individual_commitment_bytes:32*n,batched_commitment_bytes:32,proof_sibling_bytes:32*Math.ceil(Math.log2(n)),anchor_transactions_individual:n,anchor_transactions_batch:1}));
 if(rows[3].proof_sibling_bytes!==320||rows[4].proof_sibling_bytes!==448||rows[0].proof_sibling_bytes!==0)throw Error("arithmetic");
 return {rows,ratio_range_percent:[366.2/1007*100,396/963*100],mainnet_target_seconds:150,daily_expected_blocks:86400/150,limitations:"Synthetic batch payload counts only; no fees, tx size, actual Merkle generation, live RPC, finality or retrieval measured."}
}
console.log(JSON.stringify(model(),null,2));

function model(){
 const inline=64726,ref=740,delta=inline-ref;
 const min=4*inline-16*ref,max=16*inline-4*ref;
 const scenarios=[0,250000,500000,1000000,1250000].map(extraGas=>({extraGas,netGasSavingsMin:min-extraGas,netGasSavingsMax:max-extraGas}));
 if(delta!==63986||min!==247064||max!==1032656||scenarios[4].netGasSavingsMax>=0)throw Error("arithmetic mismatch");
 return {inline,ref,delta,percentReduction:100*delta/inline,min,max,scenarios,assertions:4};
}
console.log(JSON.stringify(model(),null,2));

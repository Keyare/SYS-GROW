function gas(n){if(!Number.isSafeInteger(n)||n<1)throw new RangeError("positive integer required");return 4500*Math.ceil(n/100)+1000*n}
const assert=require('node:assert/strict');assert.equal(gas(1),5500);assert.equal(gas(100),104500);assert.equal(gas(101),110000);assert.equal(gas(200),209000);console.log('4 arithmetic checks passed');

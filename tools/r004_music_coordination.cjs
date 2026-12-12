'use strict';
const assert = require('node:assert/strict');
const MAX_BLOB = 2097152;
function audioBytes(seconds, channels, rate=48000, bits=24) {
  return seconds*channels*rate*bits/8;
}
function jobMachine() {
  const jobs=new Map();
  return {
    create(id,expires){if(jobs.has(id))return false; jobs.set(id,{expires,owner:null,lease:0,done:false});return true;},
    reserve(id,provider,now,lease){const j=jobs.get(id);if(!j||j.done||now>=j.expires||lease<=0||(j.owner!==null&&now<j.lease))return false;j.owner=provider;j.lease=Math.min(now+lease,j.expires);return true;},
    complete(id,provider,now){const j=jobs.get(id);if(!j||j.done||j.owner!==provider||now>=j.lease||now>=j.expires)return false;j.done=true;return true;}
  };
}
function scenarios(factory) {
  const q=factory();
  const outcomes=[];
  q.create('a',100);
  outcomes.push(q.reserve('a','p1',0,10)===true);
  outcomes.push(q.reserve('a','p2',1,10)===false);
  outcomes.push(q.reserve('a','p2',10,10)===true);
  outcomes.push(q.complete('a','p1',11)===false);
  outcomes.push(q.complete('a','p2',11)===true);
  outcomes.push(q.complete('a','p2',12)===false);
  outcomes.push(q.reserve('a','p1',13,10)===false);
  q.create('b',15);
  outcomes.push(q.reserve('b','p1',10,20)===true);
  outcomes.push(q.complete('b','p1',15)===false);
  outcomes.push(q.reserve('b','p2',15,20)===false);
  outcomes.push(q.create('b',100)===false);
  return outcomes;
}
// Both designs intentionally share ideal serialized semantics.
// This is NOT a blockchain, SQL engine, replication or distributed consensus simulation.
function run(){
  const rows=[1,8,24,48].map(stems=>{const bytes=audioBytes(240,2)*stems;return {stereo_stems:stems,bytes,MiB:bytes/1048576,minimum_blobs:Math.ceil(bytes/MAX_BLOB),minimum_full_blocks:Math.ceil(bytes/(32*MAX_BLOB)),ideal_upload_seconds_at_20Mbps:bytes*8/20000000};});
  const conventional=scenarios(jobMachine), shared=scenarios(jobMachine);
  assert.equal(audioBytes(240,2),69120000);
  assert.equal(rows[0].minimum_blobs,33);
  assert.equal(rows[2].minimum_blobs,792);
  assert(conventional.every(Boolean));assert(shared.every(Boolean));assert.deepEqual(conventional,shared);
  return {audio:rows,ideal_serialized_queue:{passed:conventional.filter(Boolean).length,total:conventional.length},ideal_serialized_registry:{passed:shared.filter(Boolean).length,total:shared.length},limitation:'Same abstract state machine; no measured implementation, network, finality or security advantage.'};
}
if(require.main===module)console.log(JSON.stringify(run(),null,2));
module.exports={run,jobMachine,audioBytes};

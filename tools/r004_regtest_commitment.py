"""Local-only native Core test of a synthetic coinbase commitment and active-chain proof."""
import argparse
import json
import subprocess
from r004_regtest_identity import main, fixture_checks

ROOT = 'f705e0aa52d96ab6f9ec1f7e594490261cad25d6099b180768b102dce3de4f00'
SCRIPT = '6a20' + ROOT

def checks(call):
    out = fixture_checks(call)
    if not all(out.values()):
        raise AssertionError('identity or isolation fixture failed')
    start = call('getblockcount')
    descriptor = call('getdescriptorinfo', 'raw(' + SCRIPT + ')')['descriptor']
    blocks = call('generatetodescriptor', '1', descriptor)
    if len(blocks) != 1:
        raise AssertionError('expected one isolated block')
    block = call('getblock', blocks[0], '2')
    tx = block['tx'][0]
    txid = tx['txid']
    out['one local block generated'] = call('getblockcount') == start + 1
    out['commitment present in coinbase output'] = any(v['scriptPubKey']['hex'] == SCRIPT for v in tx['vout'])
    proof = call('gettxoutproof', json.dumps([txid]), blocks[0])
    out['native transaction inclusion proof'] = call('verifytxoutproof', proof) == [txid]
    call('invalidateblock', blocks[0])
    out['block removed from active chain'] = call('getbestblockhash') != blocks[0]
    try:
        call('verifytxoutproof', proof)
        out['stale inclusion proof rejected'] = False
    except subprocess.CalledProcessError as exc:
        out['stale inclusion proof rejected'] = 'Block not found in chain' in (exc.stderr or '')
    call('reconsiderblock', blocks[0])
    out['inclusion proof valid after reconsideration'] = call('verifytxoutproof', proof) == [txid]
    return out

if __name__ == '__main__':
    p = argparse.ArgumentParser()
    p.add_argument('--bin-dir', required=True)
    main(p.parse_args().bin_dir, checks)

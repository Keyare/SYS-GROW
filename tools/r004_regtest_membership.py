"""Native empty-roster and stale-snapshot fixture, walletless regtest only."""
import argparse
import re
from r004_regtest_identity import main, witness_address, OWNER, MESSAGE, SIGNATURE
from r004_regtest_commitment import checks as commitment_checks, SCRIPT

HEX64 = re.compile(r'[0-9a-f]{64}')

def snapshot(call):
    before = call('protx_capabilities')
    height = before['height']
    if before['network'] != 'regtest' or type(height) is not int or height < 1:
        raise ValueError('invalid fixture network or height')
    tip = before['blockHash']
    if not HEX64.fullmatch(tip) or call('getblockhash', str(height)) != tip:
        raise ValueError('inconsistent initial tip')
    valid = call('protx_list', 'valid', 'false', str(height))
    if type(valid) is not list or any(type(x) is not str or not HEX64.fullmatch(x) for x in valid) or len(set(valid)) != len(valid):
        raise ValueError('malformed roster')
    after = call('protx_capabilities')
    if after != before or call('getbestblockhash') != tip:
        raise ValueError('snapshot changed during read')
    return {'height':height, 'hash':tip, 'valid':valid}

def eligible_at_tip(call, snap, node_id):
    # Membership only: not sufficient authorization. No owner binding or delegation.
    try:
        current = snapshot(call)
        return current == snap and node_id in current['valid']
    except (ValueError, KeyError, TypeError, OSError):
        return False

def checks(call):
    out = commitment_checks(call)
    if not all(out.values()):
        raise AssertionError('previous native fixtures failed')
    snap = snapshot(call)
    out['snapshot is current native tip'] = snap['hash'] == call('getbestblockhash')
    out['empty valid native roster'] = snap['valid'] == []
    out['empty registered native roster'] = call('protx_list', 'registered', 'true', str(snap['height'])) == []
    out['synthetic signature remains valid'] = call('verifymessage', witness_address(OWNER), SIGNATURE, MESSAGE) is True
    out['signature alone grants no membership'] = not eligible_at_tip(call, snap, '11'*32)
    desc = call('getdescriptorinfo', 'raw(' + SCRIPT + ')')['descriptor']
    new_blocks = call('generatetodescriptor', '1', desc)
    if len(new_blocks) != 1:
        raise AssertionError('expected single regtest block')
    newer = snapshot(call)
    out['native membership snapshot advances'] = newer['height'] == snap['height'] + 1 and newer['hash'] != snap['hash']
    out['old snapshot no longer current'] = newer != snap
    out['old membership snapshot grants no access'] = not eligible_at_tip(call, snap, '11'*32)
    call('invalidateblock', new_blocks[0])
    out['original snapshot restored on rollback'] = snapshot(call) == snap
    call('reconsiderblock', new_blocks[0])
    out['newer snapshot restored on reconsideration'] = snapshot(call) == newer
    return out

if __name__ == '__main__':
    p = argparse.ArgumentParser()
    p.add_argument('--bin-dir', required=True)
    main(p.parse_args().bin_dir, checks)

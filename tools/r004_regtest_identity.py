"""Wallet-disabled, local-only Syscoin release integration fixture."""
import argparse
import json
import os
from pathlib import Path
import socket
import subprocess
import tempfile
import time

MESSAGE = 'SYS-GROW:fixture:v1|network=regtest|node=synthetic-001|scope=research-review|expires=120'
SIGNATURE = 'ILoY5+7pvsIFTrd9h2ITm4lhJRy8xuAZDTGyVR+2mr8rODTEbgeTieJN8tW/hLfBJqHJUWnKHzv7bdmX92B/XeE='
OWNER = '751e76e8199196d454941c45d1b3a323f1433bd6'
ALPHABET = 'qpzry9x8gf2tvdw0s3jn54khce6mua7l'


def witness_address(payload):
    hrp = 'bcrt'
    v = int(payload, 16)
    data = [0] + [(v >> shift) & 31 for shift in range(155, -1, -5)]
    values = [ord(c) >> 5 for c in hrp] + [0] + [ord(c) & 31 for c in hrp] + data + [0] * 6
    state = 1
    for x in values:
        top = state >> 25
        state = ((state & 0x1ffffff) << 5) ^ x
        for i, g in enumerate([0x3b6a57b2, 0x26508e6d, 0x1ea119fa, 0x3d4233dd, 0x2a1462b3]):
            if (top >> i) & 1:
                state ^= g
    checksum = state ^ 1
    return hrp + '1' + ''.join(ALPHABET[x] for x in data + [(checksum >> (5*i)) & 31 for i in range(5, -1, -1)])


def fixture_checks(call):
    a = witness_address(OWNER)
    return {
        'regtest network': call('getblockchaininfo')['chain'] == 'regtest',
        'P2P disabled': call('getnetworkinfo')['networkactive'] is False,
        'valid native signature': call('verifymessage', a, SIGNATURE, MESSAGE) is True,
        'modified scope rejected': call('verifymessage', a, SIGNATURE, MESSAGE.replace('research-review', 'admin')) is False,
        'wrong owner rejected': call('verifymessage', witness_address('00'*20), SIGNATURE, MESSAGE) is False,
        'modified expiry rejected': call('verifymessage', a, SIGNATURE, MESSAGE.replace('120', '121')) is False,
        'native registry RPC network': call('protx_capabilities')['network'] == 'regtest',
    }


def main(bindir, checks=fixture_checks):
    bindir = Path(bindir).resolve()
    with tempfile.TemporaryDirectory(prefix='sysgrow-regtest-') as tmp:
        with socket.socket() as sock:
            sock.bind(('127.0.0.1', 0))
            port = sock.getsockname()[1]
        common = ['-regtest', f'-datadir={tmp}', f'-rpcport={port}']
        args = [str(bindir/'syscoind'), *common, '-server=1', '-disablewallet=1', '-networkactive=0', '-connect=0', '-listen=0', '-dnsseed=0', '-fixedseeds=0', '-discover=0', '-btcheadermanaged=0', '-btcheaderwatchdog=0', '-zmqpubnevm=']
        def call(method, *params):
            cmd = [str(bindir/'syscoin-cli'), *common, '-rpcconnect=127.0.0.1', method, *params]
            p = subprocess.run(cmd, capture_output=True, text=True, timeout=10, check=True)
            if method in {'gettxoutproof', 'getbestblockhash', 'getblockhash'}:
                return p.stdout.strip()
            return json.loads(p.stdout) if p.stdout.strip() else None
        log = Path(tmp)/'startup.log'
        with log.open('w') as out:
            daemon = subprocess.Popen(args, stdout=out, stderr=subprocess.STDOUT)
            try:
                deadline = time.monotonic()+60
                while True:
                    if daemon.poll() is not None:
                        raise RuntimeError('regtest daemon exited during startup')
                    try:
                        info = call('getblockchaininfo')
                        break
                    except (subprocess.CalledProcessError, subprocess.TimeoutExpired):
                        if time.monotonic() >= deadline:
                            raise RuntimeError('regtest startup timeout')
                        time.sleep(1)
                if info['chain'] != 'regtest' or call('getnetworkinfo')['networkactive'] is not False:
                    raise RuntimeError('isolation assertion failed')
                results = checks(call)
                print(json.dumps(results, indent=2))
                if not all(results.values()):
                    raise AssertionError('native RPC fixture mismatch')
            finally:
                if daemon.poll() is None:
                    try:
                        subprocess.run([str(bindir/'syscoin-cli'),*common,'-rpcconnect=127.0.0.1','stop'],capture_output=True,timeout=10)
                        daemon.wait(timeout=15)
                    except (subprocess.TimeoutExpired, OSError):
                        daemon.kill()
                        daemon.wait()

if __name__ == '__main__':
    p = argparse.ArgumentParser()
    p.add_argument('--bin-dir', required=True)
    main(p.parse_args().bin_dir)

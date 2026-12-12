"""Read-only developer preflight: Python 3.10+, no wallet or dependencies."""
import argparse
import json
import re
from urllib.request import Request, urlopen

NETWORKS = {'tanenbaum': ('https://rpc.tanenbaum.io', 5700),
            'genesis': ('https://rpc-zk.tanenbaum.io', 57057)}


def quantity(value):
    if not isinstance(value, str) or not re.fullmatch(r'0x(?:0|[1-9a-fA-F][0-9a-fA-F]*)', value):
        raise ValueError('Invalid RPC quantity')
    return int(value, 16)


def check(network, response):
    if not isinstance(response, list):
        raise ValueError('Expected batch response')
    results = {}
    for item in response:
        if not isinstance(item, dict) or item.get('jsonrpc') != '2.0' or type(item.get('id')) is not int or item['id'] not in (1, 2) or item['id'] in results or 'error' in item or 'result' not in item:
            raise ValueError('Invalid, duplicate or failed RPC response')
        results[item['id']] = quantity(item['result'])
    if set(results) != {1, 2}:
        raise ValueError('Incomplete batch response')
    if results[1] != NETWORKS[network][1]:
        raise ValueError('Unexpected chain ID; stop')
    return {'network': network, 'chain_id': results[1], 'height': results[2]}


def probe(network):
    endpoint, _ = NETWORKS[network]
    payload = [{'jsonrpc': '2.0', 'id': i, 'method': method, 'params': []}
               for i, method in [(1, 'eth_chainId'), (2, 'eth_blockNumber')]]
    request = Request(endpoint, data=json.dumps(payload).encode(),
                      headers={'Content-Type': 'application/json', 'User-Agent': 'SYS-GROW-preflight'})
    with urlopen(request, timeout=10) as response:
        body = response.read(65537)
    if len(body) > 65536:
        raise ValueError('RPC response too large')
    return check(network, json.loads(body))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('network', choices=NETWORKS)
    args = parser.parse_args()
    try:
        print(json.dumps(probe(args.network)))
    except (OSError, ValueError) as exc:
        parser.exit(1, f'Preflight failed: {exc}\n')


if __name__ == '__main__':
    main()

"""Independent synthetic archive completeness screen; no blockchain interaction."""
import hashlib
import json

EXPECTED = 'f705e0aa52d96ab6f9ec1f7e594490261cad25d6099b180768b102dce3de4f00'

def h(data):
    return hashlib.sha256(data).digest()

def encoded(obj):
    return json.dumps(obj, ensure_ascii=False, separators=(',', ':')).encode('utf-8')

def levels(events):
    n = len(events)
    row = [h(b'\x00' + encoded(e)) for e in events]
    row += [h(b'\x02')] * ((1 << (n-1).bit_length()) - n)
    out = [row]
    while len(row) > 1:
        row = [h(b'\x01' + row[i] + row[i+1]) for i in range(0,len(row),2)]
        out.append(row)
    return out

def commitment(events):
    return h(b'SYS-GROW/archive/v1\x00' + len(events).to_bytes(8,'big') + levels(events)[-1][0]).hex()

def validate_complete(records, n, trusted):
    if type(n) is not int or not 0 < n < 2**64 or len(records) != n:
        return False
    ordered = {}
    for record in records:
        if type(record) is not dict or set(record) != {'index','event'}:
            return False
        i, e = record['index'], record['event']
        if type(i) is not int or not 0 <= i < n or i in ordered:
            return False
        if type(e) is not list or len(e) != 5 or any(type(s) is not str for s in e):
            return False
        ordered[i] = e
    return commitment([ordered[i] for i in range(n)]) == trusted

def run():
    n = 1000
    events = [['SYS-GROW-test','result',str(i),h(f'evidence-{i}'.encode()).hex(),'synthetic'] for i in range(n)]
    records = [{'index':i,'event':e} for i,e in enumerate(events)]
    lv = levels(events)
    proofs = []
    for i,r in enumerate(records):
        k=i; path=[]
        for row in lv[:-1]:
            path.append(row[k^1].hex()); k//=2
        proofs.append({'event':r['event'],'index':i,'proof':path})
    changed = dict(records[0],event=events[0][:-1]+['changed'])
    checks = {
        'independent root matches prior fixture':commitment(events)==EXPECTED,
        'complete archive accepted':validate_complete(records,n,EXPECTED),
        'reordered transport accepted':validate_complete(records[::-1],n,EXPECTED),
        'missing record rejected':not validate_complete(records[:-1],n,EXPECTED),
        'duplicate replacing missing index rejected':not validate_complete(records[:-1]+[records[0]],n,EXPECTED),
        'extra entry rejected':not validate_complete(records+[records[0]],n,EXPECTED),
        'altered record rejected':not validate_complete([changed]+records[1:],n,EXPECTED),
        'boolean index rejected':not validate_complete([dict(records[0],index=False)]+records[1:],n,EXPECTED),
        'out-of-range index rejected':not validate_complete([dict(records[0],index=n)]+records[1:],n,EXPECTED),
        'incorrect trusted root rejected':not validate_complete(records,n,'00'*32),
    }
    for name, passed in checks.items():
        assert passed,name
    sizes={'per_record_proofs_json':len(encoded(proofs)), 'indexed_records_json':len(encoded(records)), 'shared_tree_raw_bytes':sum(len(row)*32 for row in lv)}
    sizes['indexed_records_plus_raw_tree_bytes']=sizes['indexed_records_json']+sizes['shared_tree_raw_bytes']
    return {'events':n,'root':EXPECTED,'checks':checks,'passed':sum(checks.values()),'sizes':sizes,'reduction_without_per_record_proofs':1-sizes['indexed_records_json']/sizes['per_record_proofs_json']}

if __name__ == '__main__':
    print(json.dumps(run(),indent=2))

"""Offline research-event commitment experiment; no chain writes or live keys."""
import hashlib, json, time, tempfile
from pathlib import Path

def h(b): return hashlib.sha256(b).digest()
def encode(event):
    # Fixed schema: array of strings only, UTF-8, compact JSON. Not general JCS.
    if type(event) is not list or len(event)!=5 or any(type(s) is not str for s in event):
        raise ValueError('invalid event')
    return json.dumps(event, ensure_ascii=False, separators=(',', ':')).encode('utf-8')
def leaf(event): return h(b'\x00'+encode(event))
def node(a,b): return h(b'\x01'+a+b)
def root_commit(n,r): return h(b'SYS-GROW/archive/v1\x00'+n.to_bytes(8,'big')+r)
def tree(events):
    if not events: raise ValueError('empty batch')
    n=len(events); size=1<<(n-1).bit_length()
    levels=[[leaf(e) for e in events]+[h(b'\x02')]*(size-n)]
    while len(levels[-1])>1:
        l=levels[-1]; levels.append([node(l[i],l[i+1]) for i in range(0,len(l),2)])
    return root_commit(n,levels[-1][0]),levels

def proof(levels,i):
    out=[]
    for l in levels[:-1]: out.append(l[i^1].hex()); i//=2
    return out

def verify(event,i,n,siblings,commitment):
    try:
        if type(n) is not int or type(i) is not int or not 0<=i<n or not 0<n<2**64 or len(siblings)!=(n-1).bit_length():return False
        r=leaf(event)
        for s in siblings:
            b=bytes.fromhex(s)
            if len(b)!=32:return False
            r=node(b,r) if i&1 else node(r,b); i//=2
        return root_commit(n,r).hex()==commitment
    except (ValueError,TypeError,OverflowError):return False

def run():
    events=[['SYS-GROW-test','result',str(i),h(f'evidence-{i}'.encode()).hex(),'synthetic'] for i in range(1000)]
    start=time.perf_counter(); root,levels=tree(events); build=time.perf_counter()-start
    with tempfile.TemporaryDirectory() as d:
        original=Path(d)/'original.json'; mirror=Path(d)/'mirror.json'
        original.write_text(json.dumps(events),encoding='utf-8')
        mirror.write_text(json.dumps([{'event':e,'index':i,'proof':proof(levels,i)} for i,e in enumerate(events)]),encoding='utf-8')
        trusted=root.hex(); n=len(events); del events,levels,root
        original.unlink(); assert not original.exists()
        archive=json.loads(mirror.read_text(encoding='utf-8'))
    missing={x['index'] for x in archive[:-1]}
    absent=set(range(n))-missing
    start=time.perf_counter(); recovered=sum(verify(x['event'],x['index'],n,x['proof'],trusted) for x in archive); elapsed=time.perf_counter()-start
    x=archive[321]; e=x['event']; p=x['proof']; i=x['index']; altered=e.copy(); altered[3]='0'*64
    q=p.copy();q[0]='0'*64
    single,sl=tree([e]); two,tl=tree([e,e]); odd,ol=tree([e,e,e])
    checks={'all records recovered':recovered==n,'changed evidence rejected':not verify(altered,i,n,p,trusted),'changed position rejected':not verify(e,i+1,n,p,trusted),'wrong count rejected':not verify(e,i,n+1,p,trusted),'wrong root rejected':not verify(e,i,n,p,'0'*64),'changed sibling rejected':not verify(e,i,n,q,trusted),'short path rejected':not verify(e,i,n,p[:-1],trusted),'extra path rejected':not verify(e,i,n,p+['0'*64],trusted),'negative index rejected':not verify(e,-1,n,p,trusted),'padding index rejected':not verify(e,n,n,p,trusted),'singleton verified':verify(e,0,1,proof(sl,0),single.hex()),'duplicate count bound':single!=two,'odd-size proof verified':verify(e,2,3,proof(ol,2),odd.hex()),'missing archive record detected':absent=={999}}
    for name,ok in checks.items():assert ok,name
    return {'events':n,'verified_after_original_deleted':recovered,'checks':checks,'passed':sum(checks.values()),'root':trusted,'sibling_bytes':len(p)*32,'archive_json_bytes':len(json.dumps(archive,separators=(',',':')).encode()),'build_seconds':build,'verify_all_seconds':elapsed,'limitations':'Synthetic data, temporary on-disk mirror, independently trusted root assumed. No chain anchoring, signatures, actual repository deletion, finality or remote archive tested. Missing data not restored.'}
if __name__=='__main__':print(json.dumps(run(),indent=2))

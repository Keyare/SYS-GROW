"""Offline compact-signature fixture verifier; research only, not production crypto."""
import hashlib, base64
P=2**256-2**32-977
N=0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEBAAEDCE6AF48A03BBFD25E8CD0364141
G=(0x79BE667EF9DCBBAC55A06295CE870B07029BFCDB2DCE28D959F2815B16F81798,0x483ADA7726A3C4655DA4FBFC0E1108A8FD17B448A68554199C47D08FFB10D4B8)
def add(a,b):
    if a is None:return b
    if b is None:return a
    x,y=a; u,v=b
    if x==u and (y+v)%P==0:return None
    k=((3*x*x)*pow(2*y,-1,P) if x==u else (v-y)*pow(u-x,-1,P))%P
    z=(k*k-x-u)%P
    return z,(k*(x-z)-y)%P
def mul(k,a):
    r=None
    while k:
        if k&1:r=add(r,a)
        a=add(a,a);k>>=1
    return r
def compact_size(n):
    if n<253:return bytes([n])
    if n<=65535:return b'\xfd'+n.to_bytes(2,'little')
    if n<=4294967295:return b'\xfe'+n.to_bytes(4,'little')
    return b'\xff'+n.to_bytes(8,'little')
def message_hash(message,magic=b'Syscoin Signed Message:\n'):
    m=message.encode('utf-8'); data=compact_size(len(magic))+magic+compact_size(len(m))+m
    return hashlib.sha256(hashlib.sha256(data).digest()).digest()
def recover(digest,sig):
    if len(sig)!=65 or not 27<=sig[0]<=34:return None
    flag=sig[0]-27; r=int.from_bytes(sig[1:33],'big');s=int.from_bytes(sig[33:],'big')
    if not (1<=r<N and 1<=s<N):return None
    x=r+(flag&2)//2*N
    if x>=P:return None
    y=pow((x*x*x+7)%P,(P+1)//4,P)
    if (y*y-x*x*x-7)%P:return None
    if y%2 != flag%2:y=P-y
    R=(x,y)
    if mul(N,R) is not None:return None
    Q=mul(pow(r,-1,N),add(mul(s,R),mul((-int.from_bytes(digest,'big'))%N,G)))
    if Q is None:return None
    qx,qy=Q
    if flag&4:return bytes([2+(qy%2)])+qx.to_bytes(32,'big')
    return b'\x04'+qx.to_bytes(32,'big')+qy.to_bytes(32,'big')
def hash160(b):return hashlib.new('ripemd160',hashlib.sha256(b).digest()).hexdigest()
def verify(message,encoded,owner_hash,magic=b'Syscoin Signed Message:\n'):
    try:
        pub=recover(message_hash(message,magic),base64.b64decode(encoded,validate=True))
        return pub is not None and hash160(pub)==owner_hash
    except (ValueError,TypeError):return False

MESSAGE='SYS-GROW:fixture:v1|network=regtest|node=synthetic-001|scope=research-review|expires=120'
SIGNATURE='ILoY5+7pvsIFTrd9h2ITm4lhJRy8xuAZDTGyVR+2mr8rODTEbgeTieJN8tW/hLfBJqHJUWnKHzv7bdmX92B/XeE='
OWNER='751e76e8199196d454941c45d1b3a323f1433bd6'
if __name__=='__main__':
    checks={
        'expected message digest':message_hash(MESSAGE).hex()=='2bd382aae833d776f1e68e19ac00e3c5968cbb4cacb57a98e4cc2d4b7b16debe',
        'valid compact signature':verify(MESSAGE,SIGNATURE,OWNER),
        'changed scope rejected':not verify(MESSAGE.replace('research-review','admin'),SIGNATURE,OWNER),
        'changed network rejected':not verify(MESSAGE.replace('regtest','main'),SIGNATURE,OWNER),
        'changed expiry rejected':not verify(MESSAGE.replace('120','121'),SIGNATURE,OWNER),
        'wrong owner rejected':not verify(MESSAGE,SIGNATURE,'00'*20),
        'Bitcoin magic rejected':not verify(MESSAGE,SIGNATURE,OWNER,b'Bitcoin Signed Message:\n'),
        'malformed base64 rejected':not verify(MESSAGE,'!'+SIGNATURE,OWNER),
        'invalid header rejected':not verify(MESSAGE,base64.b64encode(b'\x00'+base64.b64decode(SIGNATURE)[1:]).decode(),OWNER),
        'truncated signature rejected':not verify(MESSAGE,base64.b64encode(base64.b64decode(SIGNATURE)[:-1]).decode(),OWNER),
        'compact size boundaries':compact_size(252)==b'\xfc' and compact_size(253)==b'\xfd\xfd\x00' and compact_size(65536)==b'\xfe\x00\x00\x01\x00',
    }
    for name,ok in checks.items():assert ok,name
    import json
    print(json.dumps({'checks':checks,'passed':sum(checks.values()),'total':len(checks)},indent=2))

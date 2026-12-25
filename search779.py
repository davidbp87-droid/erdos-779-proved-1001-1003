import sys,time,json
import gmpy2
from gmpy2 import mpz
def primes_upto(N):
    bs=bytearray(b'\x01')*(N+1); bs[0:2]=b'\x00\x00'
    for i in range(2,int(N**0.5)+1):
        if bs[i]: bs[i*i::i]=b'\x00'*len(bs[i*i::i])
    return [i for i in range(N+1) if bs[i]]
PR=primes_upto(2000000)
def find_bases(x,Q,qs):
    bases=[]; xm1=x-1
    cands=[p for p in PR if 2687<p<500000]
    for a in cands:
        if all(b is not None for b in bases) and len(bases)==len(qs): break
        if not bases: bases=[None]*len(qs)
        if gmpy2.powmod(a,xm1,x)!=1: continue
        for i,q in enumerate(qs):
            if bases[i] is not None: continue
            v=gmpy2.powmod(a,xm1//q,x)
            if v!=1 and gmpy2.gcd(v-1,x)==1: bases[i]=a
        print('candidate',a,'got',sum(b is not None for b in bases),'/',len(qs),flush=True)
        if all(b is not None for b in bases): break
    return bases
def search_range(n,kmin,kmax,sieve_q=2000000):
    t0=time.time(); P=mpz(1)
    for p in PR[:n]: P*=p
    Q=mpz(1);j=0
    while Q**3<=P+Q*kmax: Q*=PR[j]; j+=1
    print(f"n={n} k={kmin}..{kmax} j={j} pj={PR[j-1]}",flush=True)
    W=kmax-kmin+1; bad=bytearray(W)
    for q in PR:
        if q<=PR[j-1]: continue
        if q>sieve_q: break
        inv=pow(int(Q%q),-1,q)
        for r in ((-inv)%q, (-(int((P+1)%q))*inv)%q):
            s=r
            if s<kmin: s+=((kmin-s+q-1)//q)*q
            if s<=kmax: bad[s-kmin::q]=b'\x01'*(((kmax-s)//q)+1)
    print(f"  sieve {time.time()-t0:.1f}s survivors={W-sum(bad)}",flush=True)
    tested=0
    for kk in range(W):
        if bad[kk]: continue
        k=kmin+kk; tested+=1
        if tested%5000==0: print(f"  tested={tested} k={k} t={time.time()-t0:.0f}s",flush=True)
        p=Q*k+1
        if gmpy2.powmod(2,p-1,p)!=1: continue
        N=P+p
        if gmpy2.powmod(2,N-1,N)!=1: continue
        if gmpy2.powmod(3,p-1,p)!=1 or gmpy2.powmod(3,N-1,N)!=1: continue
        print(f"  FOUND n={n} k={k} tested={tested} t={time.time()-t0:.1f}s",flush=True)
        return {"n":n,"j":j,"k":k}
    print("  none in range",flush=True); return None
if __name__=="__main__":
    n,kmin,kmax=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]); out=sys.argv[4]
    rec=search_range(n,kmin,kmax)
    if rec:
        with open(out,"a") as f: f.write(json.dumps(rec)+"\n")

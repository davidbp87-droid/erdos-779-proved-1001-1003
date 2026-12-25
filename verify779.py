#!/usr/bin/env python3
"""Independent verifier for Erdős #779 proved witnesses.

Record {n, j, k, bases_p, bases_N}: let P = product of first n primes,
Q = product of first j primes, p = Q*k+1, N = P+p.
For x in {p, N} and each prime q dividing Q, the stored base a satisfies
a^(x-1) = 1 mod x and gcd(a^((x-1)/q)-1, x) = 1.  Hence every prime
divisor r of x has Q | r-1 (the order of a mod r has full q-part of
x-1 for every q|Q, and Q is squarefree with Q | x-1).
p: k < Q gives p < Q^2+1, so p has no prime divisor <= sqrt(p) that is
   1 mod Q; p is prime.
N: Q^3 > N, so N has at most two prime factors.  If N = (Qa+1)(Qb+1)
   then s=(N-1)/Q = a+b+Qab with 1<=a<=b, ab<Q, a+b<2Q; the verifier
   checks the at most two possible values of c=a+b and that
   c^2-4ab is never a suitable perfect square.  Hence N is prime.
Also p > p_n by inspection.  This proves the #779 statement for n.
"""
import json, math, sys
try:
    import gmpy2
    def powmod(a, e, m): return int(gmpy2.powmod(a, e, m))
except ImportError:
    def powmod(a, e, m): return pow(a, e, m)

def primes_upto(N):
    bs = bytearray(b'\x01')*(N+1); bs[0:2] = b'\x00\x00'
    for i in range(2, int(N**0.5)+1):
        if bs[i]: bs[i*i::i] = b'\x00'*len(bs[i*i::i])
    return [i for i in range(N+1) if bs[i]]
PR = primes_upto(100000)

def check_bases(x, Q, qs, bases):
    if len(bases) != len(qs): return False
    if (x-1) % Q != 0: return False
    for q, a in zip(qs, bases):
        if powmod(a, x-1, x) != 1: return False
        if math.gcd(powmod(a, (x-1)//q, x)-1, x) != 1: return False
    return True

def check_record(rec):
    n, j, k = rec['n'], rec['j'], rec['k']
    P = 1
    for p in PR[:n]: P *= p
    Q = 1
    for p in PR[:j]: Q *= p
    p = Q*k+1; N = P+p
    if not (PR[n-1] < p < P): return False
    if not (k < Q and Q**3 > N): return False
    if not check_bases(p, Q, PR[:j], rec['bases_p']): return False
    if not check_bases(N, Q, PR[:j], rec['bases_N']): return False
    # exclude N = (Qa+1)(Qb+1)
    s = (N-1)//Q
    cands = []
    c0 = s % Q
    for c in (c0, c0+Q):
        if 2 <= c < 2*Q: cands.append(c)
    for c in cands:
        if (s-c) % Q != 0: continue
        ab = (s-c)//Q
        if ab < 1 or ab >= Q: continue
        disc = c*c-4*ab
        if disc < 0: continue
        d = math.isqrt(disc)
        if d*d == disc and (c-d) % 2 == 0 and c-d >= 2:
            return False  # composite factorisation exists
    return True

def main():
    recs = [json.loads(line) for line in open('witnesses.jsonl') if line.strip()]
    # negative controls
    bad = dict(recs[0]); bad['k'] = bad['k']+1
    assert not check_record(bad), "tampered k accepted"
    bad2 = json.loads(json.dumps(recs[0])); bad2['bases_p'][0] = 2
    assert not check_record(bad2), "tampered base accepted"
    print("negative controls: OK", flush=True)
    for rec in recs:
        assert check_record(rec), f"record failed n={rec['n']}"
        print(f"n={rec['n']} k={rec['k']} j={rec['j']}: p and P_n+p proved prime", flush=True)
    print(f"RESULT: ALL {len(recs)} WITNESSES VERIFIED")
if __name__ == '__main__':
    main()

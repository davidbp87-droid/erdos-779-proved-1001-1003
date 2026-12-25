# Erdős Problem #779 — proved witnesses for n = 1001, 1002, 1003

**Author:** David Balsa <davidbp87@gmail.com> · **Date:** 2026-12-25
**Outcome class:** PARTIAL (finite advance). This does not solve
Erdős Problem #779 for all n. No prize is attached to this problem
as far as we found, and nothing here would be prize-eligible.

## Problem

Let P_n = p_1…p_n be the primorial. Does there always exist a prime
p with p_n < p < P_n such that P_n + p is prime? (Deaconescu's
problem; Erdős expected the least such p to be n^{O(1)}.)

## Exact result

For each n ∈ {1001, 1002, 1003} there is a prime p with
p_n < p < P_n and P_n + p prime, with **primality proofs** (not
probable-prime tests) for both p and P_n + p.  Witnesses, in the
form p = Qk + 1 with Q = p_1…p_j:

| n | j | k |
|---|---|---|
| 1001 | 390 | 408104 |
| 1002 | 390 | 528497 |
| 1003 | 390 | 506833 |

`witnesses.jsonl` contains one record per n with the bases used in
the primality proofs.  Together with the previously published proved
range 2 ≤ n ≤ 1000 (see Novelty), this extends the proved range to
2 ≤ n ≤ 1003.  Here p ≈ P_n^{1/3}, so nothing is said about the
least such p or Erdős's n^{O(1)} expectation.

## Method

Same idea as the December 2026 proved-range work cited below.
Take Q = p_1…p_j with Q^3 > P_n + Qk (j = 390 here) and search k
such that p = Qk+1 and N = P_n+p are both prime.  Then Q divides
both p−1 and N−1.  For each prime q | Q a base a is stored with
a^{x−1} ≡ 1 (mod x) and gcd(a^{(x−1)/q}−1, x) = 1 for x ∈ {p, N};
hence every prime divisor r of x satisfies Q | r−1.
For p: k < Q gives p < Q^2+1, so p is prime.
For N: Q^3 > N, so N has at most two prime factors; writing a
hypothetical factorisation N = (Qa+1)(Qb+1) gives
s := (N−1)/Q = a+b+Qab with a+b < 2Q and ab < Q, and the verifier
checks the at most two possible values of c = a+b and that
c^2−4ab is never a suitable perfect square.  Hence N is prime.
This is the Brillhart–Lehmer–Selfridge N−1 test in the form used
by the prior work; `verify779.py` contains the full argument.

Search (`search779.py`, requires gmpy2): sieve k by primes
q ≤ 2,000,000, discarding k with q | Qk+1 or q | P_n+Qk+1, then
Fermat tests base 2 and 3 on survivors.  Bases (`bases779.py`):
candidate bases are primes > 2687 (small bases are quadratic
residues modulo p by reciprocity, since p ≡ 1 modulo every small
prime, so they cannot serve for q = 2).

## Novelty check (2026-12-25)

Checked before computing and again before packaging.  Erdős Problem
a Day: proved witnesses for 2 ≤ n ≤ 600 (submission qj375y), then
801 ≤ n ≤ 1000 completing 2 ≤ n ≤ 1000 (submission ryq3v2, reviewed
December 2026); ECPP-proved least witnesses for n ≤ 488 and
probable-prime least witnesses to n ≤ 5315 (submission hppg6d).
OEIS A005235 (Fortunate numbers) gives least offsets, probable-prime
based at this size, without primality certificates for P_n+p.
Deaconescu reportedly checked n ≤ 1000.  No proved witness for any
n ≥ 1001 was found in these sources or in web search on 2026-12-25.
Bounded search, not a proof of absence.

## Verification

`verify779.py` is an independent implementation of the proof above
(it shares no code with the search; it uses gmpy2 if available and
falls back to Python's built-in `pow`).  It recomputes P_n, Q, p, N
from (n, j, k), checks p_n < p < P_n, k < Q, Q^3 > N, all base
conditions, and the discriminant exclusion, and runs negative
controls (tampered k and tampered base are rejected).
See `verification.log`.  Runtime is minutes per record under load.

Clean-copy test: copy this directory elsewhere and run
`python3 verify779.py` (gmpy2 optional but much faster).

## Caveats

- Only n = 1001, 1002, 1003 are new here; the range 2..1000 is
  prior work cited above, not recomputed here.
- p is not the least witness; no information about Erdős's
  n^{O(1)} expectation.
- Finite advance only; the problem for all n remains open.

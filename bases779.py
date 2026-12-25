import sys,json,time
sys.path.insert(0,'/tmp/batch25a')
from search779 import PR,find_bases
import gmpy2
from gmpy2 import mpz
n=int(sys.argv[1]); k=int(sys.argv[2]); out=sys.argv[3]
P=mpz(1)
for p in PR[:n]: P*=p
Q=mpz(1);j=0
while Q**3<=P+Q*8000000: Q*=PR[j];j+=1
print('n',n,'k',k,'j',j,flush=True)
p=Q*k+1; N=P+p
print('p bases...',flush=True); bp=find_bases(p,Q,PR[:j]); print('bp',bp[:5],'complete',all(b is not None for b in bp),flush=True)
print('N bases...',flush=True); bN=find_bases(N,Q,PR[:j]); print('bN',bN[:5],'complete',all(b is not None for b in bN),flush=True)
rec={"n":n,"j":j,"k":k,"bases_p":bp,"bases_N":bN}
with open(out,'a') as f: f.write(json.dumps(rec)+'\n')

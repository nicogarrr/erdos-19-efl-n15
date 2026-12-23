from itertools import combinations
from collections import defaultdict
from verify_one_sided import literal_domain,lines,bits,proper
E,T,OWN,_=literal_domain(8,sorted,4)

def search(L,pair,special,iso):
  h=9; a=[0]*8; out=[-1]*len(L); C=0; i,j=pair
  for k in range(h):
    if k==j: out[k]=out[i]
    else: out[k]=C; C+=1
    for v in bits(L[k]):a[v]|=1<<out[k]
  for v in bits(iso): a[v]|=1<<out[special]
  assert C==8
  vert=list(map(bits,L)); deg=[sum(bool(x&y) for y in L) for x in L]
  def rec(todo):
    if not todo:return True
    k0=-1;sc=1000;allowed=0
    for k in todo:
      used=0
      for v in vert[k]:used|=a[v]
      sc2=(9-used.bit_count())*32-deg[k]
      if sc2<sc:sc=sc2; k0=k; allowed=511^used
    remain=todo-{k0}
    while allowed:
      b=allowed&-allowed;allowed^=b; out[k0]=b.bit_length()-1
      for v in vert[k0]:a[v]^=b
      if rec(remain):return True
      for v in vert[k0]:a[v]^=b
    out[k0]=-1
    return False
  return ''.join(map(str,out)) if rec(set(range(h,len(L)))) else None

def main():
  U=set()
  for l in open('h9_merge_nine_log.txt'):
    if l.startswith('UNRESOLVED'):
      _,q,h,p,m,b,d=l.split(); U.add(tuple(map(int,(q,p,m)))); assert h=='9' and b=='0' and d=='1'
  good=defaultdict(set)
  for l in open('h9_merge_nine_cert.tsv'):
    q,h,p,m,n,c=l.split();k=tuple(map(int,(q,p,m)))
    if k in U and c!='-':good[k].add(tuple(i for i in range(9) if c[:9].count(c[i])==2))
  n=0
  for (q,p,m) in sorted(U):
    L=lines(p,m,T,E,OWN); p2=[(i,j) for i,j in combinations(range(9),2) if not L[i]&L[j]]; covered=0
    for e in L[:9]:covered|=e
    bad22=[(a,b) for a,b in combinations(p2,2) if not set(a)&set(b) and good[q,p,m]<={a,b}]
    for a,b in bad22:
      found=False
      for pair in p2:
        if pair in (a,b):continue
        for k in sorted((set(a)|set(b))-set(pair)):
          C=search(L,pair,k,covered^255)
          if C:
            print(q,p,m,*a,*b,k,C);n+=1;found=True;break
        if found:break
      if not found: print('FAIL',q,p,m,a,b,file=__import__('sys').stderr)
  print('REPAIRED',n,file=__import__('sys').stderr)
if __name__=='__main__':main()

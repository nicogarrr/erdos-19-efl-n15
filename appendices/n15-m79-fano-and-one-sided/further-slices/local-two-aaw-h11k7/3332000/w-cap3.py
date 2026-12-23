from itertools import combinations,permutations
E=list(combinations(range(8),2));ind={e:i for i,e in enumerate(E)};bits=[(1<<a)|(1<<b) for a,b in E];C=set()
for p in permutations(range(1,8)):
 l=(0,*p);seen={};C.add(tuple(seen.setdefault(l[a]^l[b],len(seen)) for a,b in E))
C=sorted(C);assert len(C)==30

def row(ids):
 ok=0;uses=[0]*7
 for i,c in enumerate(C):
  s={c[j] for j in ids}
  if len(s)<len(ids):continue
  ok|=1<<i
  for u in s:uses[u]|=1<<i
 return sum(1<<j for j in ids),ok,uses

doubles=[x for x in combinations(range(28),2) if not bits[x[0]]&bits[x[1]]]
for n in (2,3):
 base=tuple(ind[(j,j+1)] for j in range(0,2*n,2));m0,o0,h0=row(base);D=[row(x) for x in doubles if not any(i in base for i in x)];ncase=0;nfail=0;minimum=30
 for i,(a,oa,ha) in enumerate(D):
  bb=[h0[j]&ha[j] for j in range(7)];ga=o0&oa
  for j in range(i+1,len(D)):
   b,ob,hb=D[j]
   if a&b:continue
   g=ga&ob;ab=a|b;cb=[bb[k]&hb[k] for k in range(7)];c0,c1,c2,c3,c4,c5,c6=cb
   for q in range(j+1,len(D)):
    c,oc,hc=D[q]
    if ab&c:continue
    ok=g&oc&~((c0&hc[0])|(c1&hc[1])|(c2&hc[2])|(c3&hc[3])|(c4&hc[4])|(c5&hc[5])|(c6&hc[6]));ncase+=1;nfail+=not ok;minimum=min(minimum,ok.bit_count())
 print(f'{n}222: {ncase} normalized states; {nfail} failures; min {minimum} factorizations');assert not nfail

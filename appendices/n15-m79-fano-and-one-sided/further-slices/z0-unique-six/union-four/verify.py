from collections import Counter
from itertools import combinations
import sys

P=list(combinations(range(15),2)); index={p:i for i,p in enumerate(P)}
pointpairs=[sum(1<<i for i,p in enumerate(P) if u in p) for u in range(15)]
ends=[(1<<u)|(1<<v) for u,v in P]
owned={sum(1<<u for u in t):sum(1<<index[p] for p in combinations(t,2)) for t in combinations(range(15),3)}
base=tuple((3<<(2*i))|(1<<14) for i in range(6))
basemask=sum(owned[m] for m in base)
full=(1<<105)-1

def need(c,m):
    if not c: raise ValueError(m)

def verify(words,data,expected):
    need(len(words)==7 and tuple(sorted(set(words)))==words,'triple sorting/count')
    taken=basemask
    for word in words:
        own=owned.get(word,0)
        need(0<word<16384 and own and not (taken&own),'triple domain/pair-linearity')
        taken|=own
    counts=[sum(bool(w&(1<<i)) for w in words) for i in range(14)]
    signature=(counts[12],counts[13],sum(w>>12==3 for w in words))
    need(signature==expected and max(counts[:12])<=4,'scope and degree caps')
    pos=13;palette=tuple(data[:pos]);co=Counter(palette);need(sorted(co.values())==[1]+[2]*6,'repair palette')
    need(len(palette)==13,'palette length')
    used=[0]*7
    for w,c in zip(base+words,palette):
        need(c<7 and not (used[c]&w),'overlapping triples in occupied colour')
        used[c]|=w
    for c in range(7):
        need(pos<len(data),'missing matching')
        size=data[pos];pos+=1
        need(pos+size<=len(data),'truncated matching')
        for i in data[pos:pos+size]:
            need(i<105 and not (taken>>i&1) and not (ends[i]&used[c]),'bad genuine pair')
            taken|=1<<i;used[c]|=ends[i]
        pos+=size
    need(pos==len(data),'record length')
    left=full^taken; top=max((left&ms).bit_count() for ms in pointpairs)
    need(top<=7,'residual too large')
    return top

def rec(f):
    n=f.read(1);need(bool(n),'missing record');data=f.read(n[0]);need(len(data)==n[0],'short record');return data


if __name__=='__main__':
    expected=tuple(map(int,sys.argv[3:6]));hist=Counter();prev=();test=None
    with open(sys.argv[1]) as src,open(sys.argv[2],'rb') as cert:
        for i,line in enumerate(src):
            words=tuple(map(int,line.split()));need(prev<words,'duplicate or unsorted row');prev=words
            data=rec(cert)
            if test is None:test=(words,data)
            try:hist[verify(words,data,expected)]+=1
            except ValueError as err:raise ValueError(f'row {i}: {err}') from err
        need(not cert.read(1),'extra data')
    need(sum(hist.values())==int(sys.argv[6]),'wrong full proof totals')
    print('PASS',sum(hist.values()),'histogram',dict(sorted(hist.items())))
    w,d=test
    for bad in (d[:-1],d+b'\0',b'\x07'+d[1:]):
        try:verify(w,bad,expected)
        except ValueError as err:print('REJECT',err)
        else:raise ValueError('corrupted certificate accepted')

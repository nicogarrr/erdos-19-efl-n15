#!/usr/bin/env python3
import argparse, collections, csv, itertools, json
from pathlib import Path

def profiles(src):
    return tuple(sorted(src, reverse=True))

def predicates(n,h,k,p,q,e,T,prof):
    given=[]; public=[]; optimistic=[]; transfer=[]
    if n==0:
        if k<=1: given.append('u-base')
        if k==2 and 3<=h<=8 and T: given.append('u-k2-h3..8-cap')
        if k==3 and 4<=h<=6 and T: given.append('u-k3-h4..6-cap')
        if k==4:
            if ((h==6 and q>=1 and prof in [(4,2),(3,3)]) or
                (h==7 and prof in [(4,2,1),(3,3,1),(3,2,2)])):
                optimistic.append('u-k4-h6..7-even-without-T')
                if T: given.append('u-k4-h6..7-cap')
            if h==8 and prof==(3,2,2,1) and T: given.append('u-k4-h8-3221-cap')
            caps={9:[(2,2,2,2,1),(3,2,2,1,1),(3,3,1,1,1),(4,2,1,1,1)],
                  10:[(2,2,2,2,1,1),(3,2,2,1,1,1)],
                  11:[(2,2,2,2,1,1,1),(3,2,2,1,1,1,1)]}
            if T and prof in caps.get(h,[]): given.append('u-k4-h9..11-cap')
        if k==2 and h==9 and T: public.append('u-extra-k2-h9-cap')
        if k==3 and 7<=h<=10 and T: public.append('u-extra-k3-h7..10-cap')
    if n==1:
        if h<=5 and k<=3 and T: given.append('o-low-cap')
        if e==2 and 6<=h<=8 and k<=1: given.append('o-bridge-base')
        if e==2 and h==9 and k==4 and T and prof in [(2,2,2,2,1),(3,2,2,1,1),(3,3,1,1,1),(4,2,1,1,1)]: given.append('o-bridge-h9-k4-cap')
        if e==2 and T and ((h,k)==(6,3) or ((h,k)==(6,4) and q>=1 and prof in [(4,2),(3,3)]) or
           ((h,k)==(7,4) and prof in [(4,2,1),(3,3,1),(3,2,2)]) or ((h,k)==(8,4) and prof==(3,2,2,1))):
            public.append('o-extra-bridge-virtual-cap')
        if h==8 and k==3 and prof==(2,2,2,1,1) and (p,q,e)==(3,1,1): given.append('o-h8-k3-22211')
        if h==9 and k==3 and prof==(2,2,2,1,1,1) and (p,q,e)==(2,1,2): given.append('o-h9-k3-222111')
        if h==10 and k==3 and (prof in [(2,2,2,1,1,1,1),(3,2,1,1,1,1,1)] or (T and prof==(4,1,1,1,1,1,1))): given.append('o-h10-k3')
        if e==2 and T and ((k==2 and 6<=h<=8) or (k==3 and 7<=h<=9)):
            transfer.append('o-bridge-transfer-8c')
    return given,public,optimistic,transfer

def replay(triples, f=None):
    U=set(range(15)); triples=sorted(tuple(sorted(l)) for l in triples); assert len(triples)==13
    pairs=[s for l in triples for s in itertools.combinations(l,2)]; assert len(pairs)==len(set(pairs))==39
    genuine=set(itertools.combinations(range(15),2))-set(pairs); assert len(genuine)==66
    assert all(len(l)==3 and set(l)<=U for l in triples)
    degrees=[sum(v in l for l in triples) for v in sorted(U)]
    writer=csv.writer(f,delimiter='\t',lineterminator='\n') if f else None
    col=('A','W','AAW','AWW','AAA','WWW','h_a','tA_a','h','k','p','q','e','T','profile','given','public_extra','optimistic_extra','transfer_extra','bridge_raw','bridge_necessary')
    if writer: writer.writerow(col)
    lit=collections.Counter(); frontier=collections.Counter(); hits=collections.Counter(); first={}
    for a in itertools.combinations(sorted(U),7):
        A=set(a); W=U-A; by=[[],[],[],[]]
        for l in triples: by[sum(v in A for v in l)].append(l)
        q,h,n,p=map(len,by)
        ha={v:sum(v in l for l in by[1]) for v in a}; ta={v:sum(v in l for l in by[3]) for v in a}
        profile=profiles(x for x in ha.values() if x); k=h-len(profile); e=sum(ha.get(v,0)>0 for v in by[2][0]) if n==1 else None
        T=all(ha[v]<=2+ta[v] for v in a)
        sig=(h,k,p,q,e,T,profile); lit[n]+=1
        given,public,optimistic,transfer=predicates(n,*sig)
        bridge=(n==1 and h>=2 and e==2); possible=bridge and T
        hits.update(given+public+optimistic+transfer)
        for name,true in [('defined_matrix',bool(given)),('public_expanded_union',bool(given or public)),('upper_explicit_union',bool(given or public or optimistic)),('explicit_plus_transfer',bool(given or public or optimistic or transfer)),('bridge_transfer_only',bool(transfer)),('bridge_raw',bridge),('bridge_necessary',possible)]:
            hits[name]+=true
            if true and name not in first: first[name]={'A':a,'h':h,'k':k,'p':p,'q':q,'e':e,'T':T,'profile':profile}
        if possible: frontier[sig]+=1
        if writer:
            row=(a,sorted(W),by[2],by[1],by[3],by[0],list(ha.values()),list(ta.values()),h,k,p,q,e,T,profile,given,public,optimistic,transfer,bridge,possible)
            writer.writerow([json.dumps(v,separators=(',',':')) for v in row])
    assert sum(lit.values())==6435
    fano=sum(all(sum(v in pack for pack in dt)==3 for v in set().union(*map(set,dt))) and len(set().union(*map(set,dt)))==7 for dt in itertools.combinations(triples,7))
    return {'triples':triples,'genuine_pairs':len(genuine),'degrees':degrees,'z':degrees.count(0),'d':max(degrees),'fano':fano,'aaw_histogram':dict(sorted(lit.items())),'counts':dict(sorted(hits.items())),'first':first,'bridge_necessary_signatures':[{'sig':sig,'cuts':frontier[sig]} for sig in sorted(frontier)]}

def main():
    p=argparse.ArgumentParser();p.add_argument('model',type=Path);p.add_argument('--cuts',type=Path);a=p.parse_args();src=json.loads(a.model.read_text());
    if a.cuts:
        with a.cuts.open('w') as f: result=replay(src,f)
    else: result=replay(src)
    print(json.dumps(result,indent=2))
if __name__=='__main__':main()

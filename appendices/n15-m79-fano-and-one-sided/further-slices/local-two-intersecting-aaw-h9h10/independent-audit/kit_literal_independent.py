import json,pathlib,itertools,collections
P=pathlib.Path('.worktmp/r2-intersect-kit-231346/m79-r2-intersect-input-v1')
A=set(range(7));W=set(range(7,15));V=A|W
F={r['id']:r for r in map(json.loads,(P/'fixtures.jsonl').read_text().splitlines())}
R={r['id']:r for r in map(json.loads,(P/'bridge-witnesses.jsonl').read_text().splitlines())}
assert set(F)==set(R) and len(F)==10
counts=collections.Counter()
for name,f in F.items():
 T=list(map(lambda x:tuple(sorted(x)),f['triples']));assert len(T)==13 and all(len(set(t))==3 and set(t)<=V for t in T)
 owned=[e for t in T for e in itertools.combinations(t,2)];assert len(owned)==len(set(owned))==39
 pairs=set(itertools.combinations(range(15),2))-set(owned);assert len(pairs)==66
 ex=sorted(t for t in T if len(A&set(t))==2);assert len(ex)==2 and len(set(ex[0])&set(ex[1]))==1
 h=[t for t in T if len(A&set(t))==1];profile=tuple(sorted((sum(a in t for t in h) for a in A),reverse=True));assert min(profile)>0
 typ= 'A' if set(ex[0])&set(ex[1])&A else 'W'
 assert name==f'{typ}-{len(h)}-'+''.join(map(str,profile))
 p=sum(set(t)<=A for t in T);q=sum(set(t)<=W for t in T);assert p+q==11-len(h)
 defer=sorted(map(lambda x:tuple(sorted(x)),f['defer_AWW']));assert set(defer)<=set(h)
 R0=R[name];L=[tuple(sorted(t)) for t in R0['lines']];C=R0['colours'];assert len(L)==len(C)==79 and len(set(L))==79 and set(L)==set(T)|pairs and all(0<=c<15 for c in C)
 assert len({(v,c) for l,c in zip(L,C) for v in l})==171
 colour=dict(zip(L,C));stage={t for t in T if t not in ex+defer}|{e for e in pairs if set(e)<=A or set(e)<=W}
 assert all(colour[l]<8 for l in stage)
 assert all(colour[l]==8 for l in [ex[0],*defer[:1]]) and all(colour[l]==9 for l in [ex[1],*defer[1:]])
 G={e for e in pairs if e[0] in A and e[1] in W}
 M8=set(map(tuple,R0['match8']));M9=set(map(tuple,R0['match9']))
 assert M8|M9<=G and M8.isdisjoint(M9) and all(colour[e]==8 for e in M8) and all(colour[e]==9 for e in M9)
 rem=G-M8-M9
 assert max(sum(v in e for e in rem) for v in V)==R0['residual_max']<=5 and all(10<=colour[e]<15 for e in rem)
 counts[typ,len(h)]+=1
print('PASS independent all ten immutable kit controls; full 79 lines, pair owners1050, incidences1710, matching colours and Δ residual checked',dict(counts))

#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <set>
#include <string>
#include <vector>
#include <nauty/nauty.h>
using U=uint16_t;
struct Key {
    std::array<U,13> m{};
    bool operator<(const Key& g) const {return m<g.m;}
    bool operator==(const Key& g) const {return m==g.m;}
};
static int pc(U x) {return __builtin_popcount(unsigned(x));}
static Key canon(const Key& g,int k) {
    const int n=18+k; const int mm=SETWORDSNEEDED(n); assert(mm==1);
    graph G[25], H[25]; EMPTYGRAPH(G,mm,n);
    int lab[25],ptn[25],orb[25];
    for(int i=0;i<n;++i){lab[i]=i;ptn[i]=(i!=11 && i!=17 && i!=n-1);}
    for(int e=0;e<6+k;++e) {
        assert(pc(g.m[e])==(e<6?2:3));
        for(int v=0;v<12;++v) if(g.m[e]&(1u<<v)) {ADDONEEDGE(G,v,12+e,mm);}
    }
    DEFAULTOPTIONS_GRAPH(opt); opt.defaultptn=FALSE; opt.getcanon=TRUE;
    statsblk stats;
    densenauty(G,lab,ptn,orb,&opt,&stats,mm,n,H);
    assert(stats.errstatus==0);
    Key ret;
    for(int e=0;e<6+k;++e) for(int v=0;v<12;++v) if(ISELEMENT(GRAPHROW(H,12+e,mm),v)) ret.m[e]|=U(1u<<v);
    return ret;
}
static std::vector<U> all3, cuts;
static std::set<Key> children(const Key& g,int k,bool canonical_parent=true) {
    assert(k<7);
    std::set<Key> candidates, accepted;
    Key gp=g;
    for(U t:all3) {
        bool free=true;
        for(int e=0;e<6+k;++e) if(pc(t&g.m[e])>1){free=false;break;}
        if(!free) continue;
        gp.m[6+k]=t;
        candidates.insert(canon(gp,k+1));
    }
    for(const auto& child:candidates) {
        auto deletion=child; deletion.m[6+k]=0;
        if(!canonical_parent || canon(deletion,k)==g) accepted.insert(child);
    }
    return accepted;
}
static std::vector<Key> seed_list(int s,bool prune=true) {
    Key g;
    for(int i=0;i<6;++i) g.m[i]=U(3u<<(2*i));
    std::set<Key> here={canon(g,0)};
    for(int k=0;k<s;++k) {
        std::set<Key> next;
        for(const auto& p:here) for(const auto& c:children(p,k,prune)) {
            const bool unique=next.insert(c).second;
            assert(!prune || unique);
        }
        here.swap(next);
    }
    return {here.begin(),here.end()};
}
static void validate(const Key& g) {
    U support=0;
    for(int e=0;e<6;++e) {assert(pc(g.m[e])==2 && !(support&g.m[e]));support|=g.m[e];}
    assert(support==4095);
    for(int e=6;e<13;++e) {
        assert((g.m[e]&~4095u)==0 && pc(g.m[e])==3);
        for(int f=0;f<e;++f)assert(pc(g.m[e]&g.m[f])<=1);
    }
}
static std::array<uint64_t,14> dist{};
static std::array<uint64_t,8> nodes{};
static bool emit=false;
static void terminal(const Key& g) {
    validate(g);
    // Labels 0..11 are partners, 12 is the marked center, 13 and 14 are isolates.
    std::array<U,13> triples=g.m;
    for(int e=0;e<6;++e) triples[e]|=(1u<<12);
    int opt=14; U wit=0;
    for(U a:cuts) {
        int q=0;
        for(U t:triples){q+=(pc(a&t)==2);if(q>=opt)break;}
        if(q<opt){opt=q;wit=a;}
        if(opt==0)break;
    }
    int literal=0;
    for(U t:triples) {
        int q=0;
        for(int v=0;v<15;++v) if((t&(1u<<v)) && (wit&(1u<<v))) ++q;
        literal+=(q==2);
    }
    assert(literal==opt && pc(wit)==7);
    ++dist[opt];
    if(emit || opt>=2) {
        for(U t:triples) std::cout<<t<<'\t';
        std::cout<<wit<<'\t'<<opt<<'\n';
    }
}
static void dfs(const Key& g,int k) {
    ++nodes[k];
    if(k==7){terminal(g);return;}
    for(const auto& c:children(g,k)) dfs(c,k+1);
}
static void print_key(const Key& g,int k) {
    for(int e=0;e<6+k;++e)std::cout<<'\t'<<g.m[e];
    std::cout<<'\n';
}
int main(int argc,char**argv) {
    assert(argc>=2);
    nauty_check(WORDSIZE,1,25,NAUTYVERSIONID);
    for(unsigned x=0; x<4096;++x) if(pc(x)==3) all3.push_back(x);
    for(unsigned x=0; x<32768;++x) if(pc(x)==7) cuts.push_back(x);
    assert(cuts.size()==6435);
    std::stable_sort(cuts.begin(),cuts.end(),[](U a,U b){return (a>>13)>(b>>13);});
    const int k=4; const auto seeds=seed_list(k); assert(!seeds.empty());
    const std::string mode=argv[1];
    if(mode=="seed-list") {
        for(size_t i=0;i<seeds.size();++i){std::cout<<i;print_key(seeds[i],k);}
        std::cerr<<"seeds="<<seeds.size()<<" depth="<<k<<'\n';
        return 0;
    }
    if(mode=="full-bfs") {
        const auto bfs=seed_list(7,false);
        for(size_t i=0;i<bfs.size();++i){std::cout<<i; print_key(bfs[i],7);}
        std::cerr<<"bfs-terminal="<<bfs.size()<<'\n';
        return 0;
    }
    if(mode=="selfcheck") {
        for(int d=0;d<=k;++d) {
            const auto canonical=seed_list(d), bfs=seed_list(d,false);
            assert(canonical==bfs);
            std::cout<<"depth="<<d<<" classes="<<bfs.size()<<'\n';
        }
        return 0;
    }
    assert(mode=="run" && (argc==4 || argc==5));
    const size_t a=std::stoul(argv[2]), b=std::stoul(argv[3]);
    assert(a<b && b<=seeds.size());
    if(argc==5){assert(std::string(argv[4])=="--witnesses");emit=true;}
    for(size_t i=a;i<b;++i) dfs(seeds[i],k);
    std::cerr<<"range="<<a<<':'<<b<<" seeds="<<seeds.size();
    for(int j=k;j<=7;++j)std::cerr<<" depth"<<j<<'='<<nodes[j];
    for(int j=0;j<14;++j)if(j<=2 || dist[j])std::cerr<<" min"<<j<<'='<<dist[j];
    std::cerr<<'\n';
    for(size_t i=3;i<dist.size();++i)if(dist[i])return 3;
    return dist[2]?2:0;
}

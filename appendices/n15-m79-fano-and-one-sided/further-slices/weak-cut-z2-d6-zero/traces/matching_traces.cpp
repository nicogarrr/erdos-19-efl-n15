#define main original_main_not_invoked
#include "marked.cpp"
#undef main
#undef TLS_ATTR
#define TLS_ATTR thread_local
#include <nauty/traces.h>
#include <nauty/nausparse.h>

// Here the pencil is an ordinary point-point matching, not pair vertices.
// There are only two color blocks, point and residual-triple vertices.
static Key canon_tr(const Key& g,int k) {
    const int n=12+k;
    std::array<std::vector<int>,19> nbr;
    const auto connect=[&](int a,int b){nbr[a].push_back(b);nbr[b].push_back(a);};
    for(int j=0;j<6;++j) {
        const U x=g.m[j]; assert(pc(x)==2);
        connect(__builtin_ctz(unsigned(x)),__builtin_ctz(unsigned(x&(x-1))));
    }
    for(int j=0;j<k;++j) for(U x=g.m[j+6];x;x&=x-1) connect(__builtin_ctz(unsigned(x)),12+j);
    SG_DECL(H);
    sparsegraph G{};
    size_t offsets[19];int degrees[19], edges[54];
    G.nv=n;G.v=offsets;G.d=degrees;G.e=edges;G.vlen=G.dlen=19;G.elen=54;
    int used=0;
    for(int j=0;j<n;++j) {
        std::sort(nbr[j].begin(),nbr[j].end());
        degrees[j]=nbr[j].size();offsets[j]=used;
        for(int u:nbr[j]) {assert(used<54); edges[used++]=u;}
    }
    G.nde=used;assert(used==12+6*k);
    int lab[19],ptn[19],orb[19];
    for(int j=0;j<n;++j){lab[j]=j;ptn[j]=(j!=11&&j!=n-1);}
    DEFAULTOPTIONS_TRACES(opt);opt.getcanon=TRUE;opt.defaultptn=FALSE;
    TracesStats stats;
    Traces(&G,lab,ptn,orb,&opt,&stats,&H);
    assert(stats.errstatus==0 && H.nv==n);
    Key ret;
    int p=0;
    for(int v=0;v<12;++v) for(int j=0;j<H.d[v];++j) {
        int u=H.e[H.v[v]+j];
        if(u<12 && v<u){assert(p<6);ret.m[p++]=U((1u<<v)|(1u<<u));}
    }
    assert(p==6);
    for(int j=0;j<k;++j) {
        const int r=12+j;assert(H.d[r]==3);
        for(int e=0;e<H.d[r];++e){const int v=H.e[H.v[r]+e];assert(v<12);ret.m[j+6]|=U(1u<<v);}
    }
    SG_FREE(H);
    return ret;
}
int main() {
    nauty_check(WORDSIZE,1,25,NAUTYVERSIONID);
    Key fixed;
    for(int j=0;j<6;++j)fixed.m[j]=U(3u<<(2*j));
    std::set<Key> prev={canon_tr(fixed,0)};
    for(int k=0;k<7;++k) {
        std::set<Key> next;
        for(const auto& key:prev) {
            std::array<U,12> nb{};
            for(int e=0;e<6+k;++e)for(U p=key.m[e];p;p&=p-1) {
                const int v=__builtin_ctz(unsigned(p)); nb[v]|=key.m[e]^(1u<<v);
            }
            Key ext=key;
            for(int x=0;x<12;++x) for(int y=x+1;y<12;++y) if(!(nb[x]&(1u<<y)))
                for(int z=y+1;z<12;++z) if(!((nb[x]|nb[y])&(1u<<z))) {
                    ext.m[6+k]=U((1u<<x)|(1u<<y)|(1u<<z));
                    next.insert(canon_tr(ext,k+1));
                }
        }
        std::cerr<<"traces depth="<<k+1<<" classes="<<next.size()<<'\n';
        prev.swap(next);
    }
    // Only here translate into the original dense key format, to match sets.
    std::set<Key> normalized;
    for(const auto& key:prev) assert(normalized.insert(canon(key,7)).second);
    size_t i=0;
    for(const auto& key:normalized){std::cout<<i++;print_key(key,7);}
}

// Stand-alone exact orbit and witness verifier. No producer headers or search.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <numeric>
#include <set>
#include <vector>
using U=uint32_t;
int pop(U x){return __builtin_popcount(x);}
struct Action {std::array<U,28> image;};
U move(U x,const Action&g){U z=0;while(x){int u=__builtin_ctz(x);x&=x-1;z|=g.image[u];}return z;}
using P=std::array<int,28>;
uint64_t choose(int n,int k){uint64_t a=1,b=1;while(k){a*=n--;b*=k--;}return a/b;}
bool matching(U s,const std::array<U,28>&E){U pts=0;for(int j=0;j<28;++j)if(s>>j&1){if(pts&E[j])return false;pts|=E[j];}return true;}
template<class Fn> void choose_seq(U domain,int s,const Fn&fn){
    std::vector<int> elements;for(int j=0;j<28;++j)if(domain>>j&1)elements.push_back(j);
    int n=elements.size();if(s==0){fn(0);return;}std::vector<int> idx(s);std::iota(idx.begin(),idx.end(),0);
    for(;;){U x=0;for(int j:idx)x|=1u<<elements[j];fn(x);int j=s-1;while(j>=0&&idx[j]==n-s+j)--j;if(j<0)return;++idx[j];for(++j;j<s;++j)idx[j]=idx[j-1]+1;}
}
int main(int argc,char**argv){
    assert(argc==3||argc==5);int band=std::stoi(argv[1]);assert(band==0||band==1);std::ifstream in(argv[2],std::ios::binary);assert(in);
    std::array<int,256> I{};std::array<U,28>E{};std::array<std::array<int,2>,28>pts{};int n=0;
    for(int a=0;a<8;++a)for(int b=a+1;b<8;++b){U x=(1u<<a)|(1u<<b);E[n]=x;I[x]=n;pts[n]={a,b};++n;}
    U whole=(1u<<28)-1,root=(1u<<I[3])|(1u<<I[12])|(1u<<I[48]);if(band)root|=1u<<I[192];
    std::array<int,8> p{0,1,2,3,4,5,6,7};std::vector<Action> grp;std::set<P> canon;
    do{
        Action g{};P c;std::array<int,7> rename;rename.fill(-1);int id=0;
        for(int j=0;j<28;++j){auto [a,b]=pts[j];int u=p[a],v=p[b];g.image[j]=1u<<I[(1u<<u)|(1u<<v)];
            int index;if(u==7||v==7)index=std::min(u,v);else{index=(u+v)%7;if(index%2)index+=7;index/=2;}
            if(rename[index]<0)rename[index]=id++;
            c[j]=rename[index];
        }
        if(move(root,g)==root)grp.push_back(g);
        canon.insert(c);
    }while(std::next_permutation(p.begin(),p.end()));
    std::vector<P> factors(canon.begin(),canon.end());assert(factors.size()==960&&grp.size()==(band?384:96));
    for(auto&c:factors){std::array<U,7> incidence{};for(int j=0;j<28;++j){assert(0<=c[j]&&c[j]<7&&!(incidence[c[j]]&E[j]));incidence[c[j]]|=E[j];}for(U s:incidence)assert(s==255);}
    auto enumerate=[&](U forbid,int h)->std::set<U>{std::set<U>S;choose_seq(whole^forbid,h,[&](U x){if(matching(x,E))assert(S.insert(x).second);});return S;};
    std::set<U> q1raw=enumerate(root,3),q1covered;int shape=-1;uint64_t total=0,weighted=0,heavypairs=0,used=0;
    int from=argc==5?std::stoi(argv[3]):0,to=argc==5?std::stoi(argv[4]):100000;
    for(U q1:q1raw)if(!q1covered.count(q1)){
        std::vector<const Action*>g1;std::set<U>o1;
        for(auto&g:grp){U x=move(q1,g);o1.insert(x);if(x==q1)g1.push_back(&g);}assert(*o1.begin()==q1&&o1.size()*g1.size()==grp.size());
        for(U x:o1){assert(q1raw.count(x));assert(q1covered.insert(x).second);}
        auto q2raw=enumerate(root|q1,band?2:3);std::set<U>q2covered;heavypairs+=o1.size()*q2raw.size();
        for(U q2:q2raw)if(!q2covered.count(q2)){
            ++shape;std::set<U>o2;std::vector<const Action*>g2;
            for(auto*g:g1){U x=move(q2,*g);o2.insert(x);if(x==q2)g2.push_back(g);}assert(*o2.begin()==q2&&o2.size()*g2.size()==g1.size());
            for(U x:o2){assert(q2raw.count(x));assert(q2covered.insert(x).second);}
            if(shape<from||shape>=to)continue;++used;
            std::vector<std::array<U,3>> trims;
            choose_seq(root,band?2:1,[&](U a){choose_seq(q1,1,[&](U b){choose_seq(q2,band?0:1,[&](U c){trims.push_back({a,b,c});});});});
            assert(trims.size()==(band?18:27));
            U heavy=root|q1|q2;assert(pop(heavy)==9);std::array<int,8> hd{};
            for(int j=0;j<28;++j)if(heavy>>j&1)for(int v:pts[j])++hd[v];
            uint64_t labelled=0,lit=0;
            choose_seq(whole^heavy,4,[&](U s){
                int fix=0;for(auto*g:g2){U x=move(s,*g);if(x<s)return;fix+=x==s;}
                assert(fix&&g2.size()%fix==0);labelled+=g2.size()/fix;++lit;
                U code=0;for(int i=0;i<32;i+=8){int byte=in.get();assert(byte>=0);code|=U(byte)<<i;}assert(!(code>>29));
                unsigned fi=code&1023,ti=(code>>10)&31,r=(code>>15)&1023,fp=(code>>25)&3,gp=(code>>27)&3;
                assert(fi<factors.size()&&ti<trims.size()&&fp<3&&gp<3&&fp!=gp&&r>0);
                auto [a,b,c]=trims[ti];U dd=a|b|c;assert(pop(dd)==3);std::array<int,3>D{};int j=0;
                for(int e=0;e<28;++e)if(dd>>e&1)D[j++]=e;
                assert(!(E[D[fp]]&E[D[gp]])&&((root|q1|(band?0:q2))>>D[gp]&1));
                auto deg=hd;for(int j=0;j<28;++j)if(s>>j&1)for(int v:pts[j])++deg[v];
                auto [x,y]=pts[D[gp]];assert(std::max(deg[x],deg[y])>=3&&deg[x]+deg[y]<=13);
                U kept=(heavy|s)^dd, repainted=0;std::array<int,8> cnt{};std::array<U,3> usedc{};int j0=0;
                for(int j=0;j<28;++j)if(kept>>j&1){int col=factors[fi][j];if(r>>j0&1){assert(!(repainted&E[j]));repainted|=E[j];col=7;}++j0;++cnt[col];
                    int k=root>>j&1?0:q1>>j&1?1:q2>>j&1?2:-1;
                    if(k>=0){assert(!(usedc[k]>>col&1));usedc[k]|=1u<<col;}
                }
                assert(j0==10&&repainted&&std::all_of(cnt.begin(),cnt.end(),[](int n){return n>=1&&n<=3;}));
            });
            assert(labelled==choose(19,4));total+=lit;weighted+=labelled;
            std::cout<<"band="<<band<<" shape="<<shape<<" q1="<<q1<<" q2="<<q2<<" group="<<g2.size()<<" orbits="<<lit<<" labelled="<<labelled<<'\n';
        }
        assert(q2raw==q2covered);
    }
    assert(q1raw==q1covered&&in.peek()==EOF);
    assert(shape+1==(band?102:681));
    if(argc==3)assert(total==(band?330394:2537918));
    std::cout<<"PASS band="<<band<<" root-stabilizer="<<grp.size()<<" second="<<q1raw.size()<<" labelled-heavy-pairs-at-fixed-root="<<heavypairs<<" shape-orbits="<<(shape+1)<<" replayed-shapes="<<used<<" W-palettes="<<total<<" labelled-singleton-mass-over-normalized-shapes="<<weighted<<'\n';
}

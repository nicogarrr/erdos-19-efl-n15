#include "domain.hpp"
#include <fstream>
#include <set>
#include <string>
using Colours=std::array<int,28>;
int main(int argc,char**argv){
    assert(argc==2);std::ofstream out(argv[1]);assert(out);Domain d;
    U Q0=0;for(U e:{3u,12u,48u,192u})Q0|=1u<<d.ix[e];
    std::vector<Relabel> group;std::set<Colours> base;Perm p{0,1,2,3,4,5,6,7};
    do {
        auto at=[&](U m){return (1u<<p[low(m)])|(1u<<p[low(m&(m-1))]);};
        U target=0;for(U q=Q0;q;q&=q-1)target|=1u<<d.ix[at(d.ed[low(q)])];
        if(target==Q0){Relabel z{};for(int j=0;j<28;++j)z.edge[j]=d.ix[at(d.ed[j])];group.push_back(z);}
        Colours co{};std::array<int,7> newc;newc.fill(-1);int next=0;
        for(int j=0;j<28;++j){int a=p[low(d.ed[j])],b=p[low(d.ed[j]&(d.ed[j]-1))];int c=a==7?b:b==7?a:((a+b)*4)%7;if(newc[c]<0)newc[c]=next++;co[j]=newc[c];}
        base.insert(co);
    }while(std::next_permutation(p.begin(),p.end()));
    std::cerr<<"four-row stabilizer "<<group.size()<<" distinct cyclic factors "<<base.size()<<'\n';assert(group.size()==384);
    std::vector<U> Qs;
    Domain::subsets(((1u<<28)-1)^Q0,4,0,[&](U q){U pts=0;for(U x=q;x;x&=x-1)pts|=d.ed[low(x)];if(pts!=255)return;for(auto&z:group)if(Domain::epa(q,z)<q)return;Qs.push_back(q);});
    std::sort(Qs.begin(),Qs.end());assert(Qs.size()==2);
    std::vector<U> a0;Domain::subsets(Q0,2,0,[&](U x){a0.push_back(x);});
    for(U q1:Qs){
        std::vector<const Relabel*> stab;for(auto&z:group)if(Domain::epa(q1,z)==q1)stab.push_back(&z);
        std::vector<U>a1;Domain::subsets(q1,2,0,[&](U x){a1.push_back(x);});
        uint64_t seen=0,lab=0;
        Domain::subsets(((1u<<28)-1)^(q1|Q0),5,0,[&](U sm){
            int fix=0;for(auto*z:stab){U t=Domain::epa(sm,*z);if(t<sm)return;fix+=t==sm;}
            assert(fix>0&&stab.size()%fix==0);++seen;lab+=stab.size()/fix;
            for(const auto&c:base)for(U r0:a0)for(U r1:a1){
                U M=sm|r0|r1;std::array<U,7>b{};
                for(U z=M;z;z&=z-1){int j=low(z);b[c[j]]|=1u<<j;}
                if(std::any_of(b.begin(),b.end(),[](U x){return !x;}))continue;
                for(U z=M;z;z&=z-1){int j=low(z);if(pop(b[c[j]])<2)continue;
                    auto t=b;t[c[j]]^=1u<<j;
                    if(std::any_of(t.begin(),t.end(),[&](U x){return pop(x&r0)>1||pop(x&r1)>1;}))continue;
                    out<<q1<<' '<<sm<<' '<<r0<<' '<<r1<<' ';for(int k=0;k<28;++k)out<<(k==j?7:c[k]);out<<'\n';return;
                }
                // If both old doubletons used copies in their own row, split
                // one from each into the eighth hue if their W pairs avoid.
                for(U z=r0;z;z&=z-1)for(U y=r1;y;y&=y-1){int j=low(z),k=low(y);
                    if(c[j]==c[k]||(d.ed[j]&d.ed[k])||pop(b[c[j]])!=2||pop(b[c[k]])!=2)continue;
                    out<<q1<<' '<<sm<<' '<<r0<<' '<<r1<<' ';for(int t=0;t<28;++t)out<<(t==j||t==k?7:c[t]);out<<'\n';return;
                }
            }
            std::cerr<<"no cyclic witness q="<<q1<<" singles="<<sm<<'\n';std::exit(2);
        });
        assert(lab==Domain::choose(20,5));std::cerr<<"Q1="<<q1<<" group="<<stab.size()<<" canonical="<<seen<<" labelled="<<lab<<'\n';
    }
}

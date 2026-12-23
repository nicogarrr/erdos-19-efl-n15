#pragma once
#include "graph-base.hpp"
#include <set>
#include <string>
using Pal=std::array<uint8_t,28>;
struct Shape {U q0,q1,q2;std::vector<const Relabel*> stab;};
struct Hunt {
    Domain d;
    std::array<std::vector<Relabel>,2> basegroups;
    std::array<std::vector<Shape>,2> shapes;
    std::vector<Pal> factors;
    Hunt(){
        std::array<U,2> Q{};for(int i=0;i<2;++i){for(U x:{3u,12u,48u})Q[i]|=1u<<d.ix[x];if(i)Q[i]|=1u<<d.ix[192];}
        Perm p{0,1,2,3,4,5,6,7};std::set<Pal> fs;
        do{
            auto at=[&](U m){return (1u<<p[low(m)])|(1u<<p[low(m&(m-1))]);};
            std::array<U,2> roots{};for(int i=0;i<2;++i)for(U q=Q[i];q;q&=q-1)roots[i]|=1u<<d.ix[at(d.ed[low(q)])];
            for(int i=0;i<2;++i)if(roots[i]==Q[i]){Relabel z{};for(int j=0;j<28;++j)z.edge[j]=d.ix[at(d.ed[j])];basegroups[i].push_back(z);}
            Pal co{};std::array<int,7> newc;newc.fill(-1);int next=0;
            for(int j=0;j<28;++j){int a=p[low(d.ed[j])],b=p[low(d.ed[j]&(d.ed[j]-1))];int c=a==7?b:b==7?a:((a+b)*4)%7;if(newc[c]<0)newc[c]=next++;co[j]=newc[c];}
            fs.insert(co);
        }while(std::next_permutation(p.begin(),p.end()));
        assert(basegroups[0].size()==96&&basegroups[1].size()==384&&fs.size()==960);factors.assign(fs.begin(),fs.end());
        for(int j=0;j<2;++j){
            U free=((1u<<28)-1)^Q[j];std::vector<U> seconds;
            Domain::subsets(free,3,0,[&](U x){if(!matching(x))return;for(const auto&z:basegroups[j])if(Domain::epa(x,z)<x)return;seconds.push_back(x);});
            std::sort(seconds.begin(),seconds.end());
            for(U q1:seconds){
                std::vector<const Relabel*> st1;for(auto&z:basegroups[j])if(Domain::epa(q1,z)==q1)st1.push_back(&z);
                std::vector<U> third;
                Domain::subsets(free^q1,j?2:3,0,[&](U x){if(!matching(x))return;for(auto*z:st1)if(Domain::epa(x,*z)<x)return;third.push_back(x);});
                std::sort(third.begin(),third.end());
                for(U q2:third){std::vector<const Relabel*> st2;for(auto*z:st1)if(Domain::epa(q2,*z)==q2)st2.push_back(z);shapes[j].push_back({Q[j],q1,q2,st2});}
            }
        }
    }
    bool matching(U x)const{U u=0;while(x){U q=d.ed[low(x)];x&=x-1;if(u&q)return false;u|=q;}return true;}
    template<class F> uint64_t records(int j,int t,const F&fn)const{
        auto& sh=shapes[j][t];U free=((1u<<28)-1)^(sh.q0|sh.q1|sh.q2);uint64_t witnessed=0,lab=0;
        Domain::subsets(free,4,0,[&](U sm){int fix=0;for(auto*z:sh.stab){U x=Domain::epa(sm,*z);if(x<sm)return;fix+=x==sm;}
            assert(fix&&sh.stab.size()%fix==0);lab+=sh.stab.size()/fix;++witnessed;fn(sm);
        });
        assert(lab==Domain::choose(19,4));return witnessed;
    }
};

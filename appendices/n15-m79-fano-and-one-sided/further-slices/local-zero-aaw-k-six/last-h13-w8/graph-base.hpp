#pragma once
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <map>
#include <numeric>
#include <utility>
#include <vector>
using U=uint32_t;
static inline int pop(U x){return __builtin_popcount(x);}
static inline int low(U x){return __builtin_ctz(x);}
using EdgeList=std::array<U,28>;
using Perm=std::array<int,8>;
struct Relabel {std::array<int,28> edge;std::array<U,256> point;};
struct Type {U b;std::vector<Relabel> group;};
struct Domain {
    std::array<int,256> ix{}; EdgeList ed{}; U fixed;
    std::vector<Relabel> first;
    std::vector<Type> types;
    Domain(){
        int i=0;
        for (int a=0;a<8;++a) for (int b=a+1;b<8;++b){U m=(1u<<a)|(1u<<b);ed[i]=m;ix[m]=i++;}
        fixed=(1u<<ix[3])|(1u<<ix[12]);
        Perm p{0,1,2,3,4,5,6,7};
        do {
            auto at=[&](U m){return (1u<<p[low(m)])|(1u<<p[low(m&(m-1))]);};
            U f=(1u<<ix[at(3)])|(1u<<ix[at(12)]);
            if(f!=fixed) continue;
            Relabel z{};
            for (int j=0;j<28;++j) z.edge[j]=ix[at(ed[j])];
            for (U j=1;j<256;++j) z.point[j]=z.point[j&(j-1)]|(1u<<p[low(j)]);
            first.push_back(z);
        }while(std::next_permutation(p.begin(),p.end()));
        assert(first.size()==192);
        for(int i=0;i<28;++i)for(int j=i+1;j<28;++j){
            U b=(1u<<i)|(1u<<j);
            if((b&fixed)||(ed[i]&ed[j]))continue;
            bool ok=true; for(const auto&z:first)if(epa(b,z)<b){ok=false;break;}
            if(ok){Type t{b,{}};for(const auto&z:first)if(epa(b,z)==b)t.group.push_back(z); types.push_back(std::move(t));}
        }
        std::sort(types.begin(),types.end(),[](const Type&a,const Type&b){return a.b<b.b;});
    }
    static U epa(U m,const Relabel&z){U ans=0;while(m){ans|=1u<<z.edge[low(m)];m&=m-1;}return ans;}
    static uint64_t choose(int n,int k){uint64_t x=1;for(int j=1;j<=k;++j)x=x*(n-j+1)/j;return x;}
    template<class Fn> static void subsets(U avail,int left,U mask,const Fn &fn){
        if(!left){fn(mask);return;}
        while(pop(avail)>=left){U x=avail&(-avail);avail^=x;subsets(avail,left-1,mask|x,fn);}
    }
    template<class Fn> void records(int ti,int s,const Fn&fn)const{
        const Type &t=types.at(ti);U free=((1u<<28)-1)^(fixed|t.b);uint64_t covered=0,canon=0;
        subsets(free,s,0,[&](U sm){
            std::vector<const Relabel*> keep;keep.reserve(t.group.size());
            for(const auto&z:t.group){U dest=epa(sm,z);if(dest<sm)return;if(dest==sm)keep.push_back(&z);}
            for(U r=0;r<256;++r){if(pop(r)!=5-s)continue;
                int fix=0;bool ok=true;for(auto z:keep){U rr=z->point[r];if(rr<r){ok=false;break;}fix+=rr==r;}
                if(!ok)continue;
                assert(fix>0&&t.group.size()%fix==0);covered+=t.group.size()/fix;++canon;
                fn(sm,r);
            }
        });
        assert(covered==choose(24,s)*choose(8,5-s));
        std::cerr<<"type="<<ti<<" b="<<t.b<<" group="<<t.group.size()<<" s="<<s<<" orbits="<<canon<<" labelled="<<covered<<'\n';
    }
    std::array<U,4> ban(int ti)const{
        U b=types.at(ti).b;return {3,12,ed[low(b)],ed[low(b&(b-1))]};
    }
    std::array<U,5> exists(U sm,U r)const{
        std::array<U,5> out{};int j=0;
        while(r){U p=r&(-r);r^=p;out[j++]=255u^p;}
        while(sm){out[j++]=255u^ed[low(sm)];sm&=sm-1;}
        assert(j==5);return out;
    }
};

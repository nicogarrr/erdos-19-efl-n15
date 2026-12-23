// Independent exact-domain checker for the eight-colour h13 W supplement.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <map>
#include <set>
#include <string>
#include <vector>
using U=uint32_t;
int pop(U x){return __builtin_popcount(x);}
struct Action{std::array<U,28> e;};
U apply(U b,const Action&g){U out=0;while(b){int j=__builtin_ctz(b);b&=b-1;out|=g.e[j];}return out;}
uint64_t choose(int n,int k){uint64_t a=1,b=1;for(int j=0;j<k;++j){a*=n-j;b*=j+1;}return a/b;}
int main(int argc,char**argv){
    assert(argc==2);std::ifstream in(argv[1]);assert(in);std::array<U,28>E{};std::array<int,256>I{};int m=0;
    for(int a=0;a<8;++a)for(int b=a+1;b<8;++b){U mask=(1u<<a)|(1u<<b);I[mask]=m;E[m++]=mask;}
    U root=0;for(U x:{3u,12u,48u,192u})root|=1u<<I[x];std::array<int,8> p{0,1,2,3,4,5,6,7};std::vector<Action> syms;
    do{
        Action g{};for(int j=0;j<28;++j){U t=0;for(int a=0;a<8;++a)if(E[j]>>a&1)t|=1u<<p[a];g.e[j]=1u<<I[t];}
        if(apply(root,g)==root)syms.push_back(g);
    }while(std::next_permutation(p.begin(),p.end()));
    assert(syms.size()==384);
    std::set<U> support,checked;
    for(int a=0;a<28;++a)for(int b=a+1;b<28;++b)for(int c=b+1;c<28;++c)for(int d=c+1;d<28;++d){
        U x=(1u<<a)|(1u<<b)|(1u<<c)|(1u<<d);if((x&root)||(E[a]|E[b]|E[c]|E[d])!=255)continue;support.insert(x);
    }
    assert(support.size()==105-4*15+6*3-4+1); // Inclusion-exclusion by edges of the fixed perfect matching.
    std::map<U,std::set<U>> lit;U q,sm,r0,r1;std::string pal;uint64_t count=0;
    while(in>>q>>sm>>r0>>r1>>pal){
        assert(support.count(q)&&pop(sm)==5&&sm<(1u<<28)&&!(sm&(q|root)));
        assert(pop(r0)==2&&pop(r1)==2&&(r0&root)==r0&&(r1&q)==r1&&pal.size()==28);
        assert(lit[q].insert(sm).second);++count;
        std::array<U,8> used{};std::array<int,8> n{},a{},b{};
        for(int j=0;j<28;++j){int k=pal[j]-'0';assert(0<=k&&k<8);assert(!(used[k]&E[j]));used[k]|=E[j];n[k]+=bool((sm|r0|r1)>>j&1);a[k]+=bool(r0>>j&1);b[k]+=bool(r1>>j&1);}
        for(int k=0;k<8;++k)assert(1<=n[k]&&n[k]<=2&&a[k]<=1&&b[k]<=1);
        assert(std::count(n.begin(),n.end(),2)==1);
    }
    assert(in.eof());
    for(U b:support)if(!checked.count(b)){
        std::set<U> orbit;std::vector<Action> stabilizer;
        for(const auto&g:syms){U q=apply(b,g);orbit.insert(q);if(q==b)stabilizer.push_back(g);}
        assert(*orbit.begin()==b);for(U q:orbit){assert(support.count(q));assert(checked.insert(q).second);}
        auto rec=lit.find(b);assert(rec!=lit.end());uint64_t labelled=0;
        for(U sm:rec->second){
            int fix=0;for(const auto&g:stabilizer){U t=apply(sm,g);assert(t>=sm);fix+=t==sm;}
            assert(fix>0&&stabilizer.size()%fix==0);labelled+=stabilizer.size()/fix;
        }
        assert(labelled==choose(20,5));std::cout<<"Q1="<<b<<" group="<<stabilizer.size()<<" orbits="<<rec->second.size()<<" labelled="<<labelled<<'\n';
    }
    assert(checked.size()==support.size()&&lit.size()==2);
    std::cout<<"PASS "<<count<<" literal 8-colour W palettes, "<<lit.size()<<" deferred-quad types covering "<<checked.size()<<" choices for second full quad\n";
}

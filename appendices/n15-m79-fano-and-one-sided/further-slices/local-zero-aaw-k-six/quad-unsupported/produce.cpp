#include "domain.hpp"
#include <cstring>
#include <fstream>
#include <stdexcept>
struct Solver {
    std::array<U,4> bw;
    std::array<U,5> re;
    U rm[5],cm[4]; int need[8];
    uint8_t sol[20];
    U cells;long nodes=0;int v;
    bool rec(U left,int debt){
        if(!left)return !debt;
        if(++nodes>50000)return false;
        if(pop(left)<debt)return false;
        int k=-1,best=9;U choices=0, lefts=left;
        U accept[8]={0}; // Union of eligible rows and hues packed as two bit sets.
        while(lefts){
            int j=low(lefts),a=j/4,h=j%4;lefts&=lefts-1;
            U el=re[a]&~(bw[h]|rm[a]|cm[h]);int n=pop(el);if(!n)return false;
            if(n<best){k=j;best=n;choices=el;}
            if(debt){U c=el;while(c){int w=low(c);c&=c-1;if(need[w]>0)accept[w]|=(1u<<a)|(1u<<(5+h));}}
        }
        U forced=0;int a=k/4,c=k%4;
        if(debt)for(int w=0;w<8;++w)if(need[w]>0){
            U d=accept[w];int rr=pop(d&31),hh=pop(d>>5);
            if(std::min(rr,hh)<need[w])return false;
            if(choices&(1u<<w))forced|=1u<<w;
        }
        left^=1u<<k;
        while(choices){
            int w=low(forced?forced:choices);U b=1u<<w;choices^=b;forced&=~b;
            int delta=need[w]>0;--need[w];rm[a]|=b;cm[c]|=b;sol[k]=w;
            if(rec(left,debt-delta))return true;
            ++need[w];rm[a]^=b;cm[c]^=b;sol[k]=8;
        }
        return false;
    }
    bool run(const std::array<U,5>&r,const std::array<U,4>&b,int s){
        re=r;bw=b;v=5-s;
        for(int shift=0;shift<4;++shift){
            int delta=0;std::memset(rm,0,sizeof rm);std::memset(cm,0,sizeof cm);std::memset(sol,8,sizeof sol);
            for(int w=0;w<8;++w){int d=0;for(U row:r)d+=bool(row&(1u<<w));need[w]=std::max(0,d-3);delta+=need[w];}
            cells=(1u<<20)-1;for(int a=v;a<5;++a)cells^=1u<<(4*a+((a-v+shift)&3));
            nodes=0;if(rec(cells,delta))return true;
        }
        for(int plan=0;plan<(1<<(2*s));++plan){
            int delta=0;std::memset(rm,0,sizeof rm);std::memset(cm,0,sizeof cm);std::memset(sol,8,sizeof sol);
            for(int w=0;w<8;++w){int d=0;for(U row:r)d+=bool(row&(1u<<w));need[w]=std::max(0,d-3);delta+=need[w];}
            cells=(1u<<20)-1;for(int a=v;a<5;++a)cells^=1u<<(4*a+((plan>>(2*(a-v)))&3));
            nodes=0;if(rec(cells,delta))return true;
        }
        return false;
    }
};
int main(int argc,char**argv){
    assert(argc==2||argc==4); Domain d; const int a=argc==4?std::stoi(argv[2]):0,b=argc==4?std::stoi(argv[3]):d.types.size();
    std::ofstream out(argv[1],std::ios::binary);assert(out);Solver solver;
    for(int i=a;i<b;++i)for(int s=1;s<=5;++s)d.records(i,s,[&](U sm,U r){
        if(!solver.run(d.exists(sm,r),d.ban(i),s)){
            std::cerr<<"no assignment "<<i<<' '<<d.types.at(i).b<<' '<<s<<' '<<sm<<' '<<r<<'\n';std::exit(2);
        }
        for(int j=0;j<20;j+=2)out.put(solver.sol[j]|(solver.sol[j+1]<<4));
    });
}

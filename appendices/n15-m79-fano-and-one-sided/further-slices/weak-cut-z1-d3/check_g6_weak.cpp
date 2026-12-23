#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <string>
#include <vector>
using U=uint16_t;
int main(int argc,char**argv) {
    assert(argc >= 3 && argc <= 4);
    const int z=std::stoi(argv[1]), d=std::stoi(argv[2]), n=15-z;
    const bool quiet=argc==4 && std::string(argv[3])=="--quiet";
    std::vector<U> cuts;
    for(int a=0; a<(1<<15); ++a) if(__builtin_popcount((unsigned)a)==7) cuts.push_back(a);
    assert(cuts.size()==6435);
    std::array<uint64_t,14> h{}; uint64_t total=0; uint64_t passed=0;
    std::string line;
    while(std::getline(std::cin,line)) {
        ++total;
        assert(line.size()==size_t(1+((n+13)*(n+12)/2+5)/6));
        assert(line[0]-63==n+13);
        std::array<U,13> t{}; std::array<int,15> degree{};
        int j=0;
        for(int v=1; v<n+13; ++v) for(int u=0;u<v;++u,++j) {
            const int byte=line[1+j/6]-63;
            assert(byte>=0 && byte<=63);
            if (!((byte>>(5-j%6))&1)) continue;
            assert(u<n && v>=n);
            t[v-n] |= U{1}<<u;
            ++degree[u];
        }
        const int mx=*std::max_element(degree.begin(),degree.end());
        for(int v=0;v<n;++v) assert(degree[v]>=1 && degree[v]<=d);
        for(int i=0;i<13;++i) {
            assert(__builtin_popcount(t[i])==3);
            for(int k=0;k<i;++k) assert(__builtin_popcount(t[i]&t[k])<=1);
        }
        if(mx!=d) continue;
        int score=14; U witness=0;
        for(U a:cuts) {
            int q=0;
            for(U e:t) { q+=(__builtin_popcount(a&e)==2); if(q>=score) break; }
            if(q<score) { score=q; witness=a; }
            if(score==0) break;
        }
        ++h[score];
        assert(__builtin_popcount(witness)==7);
        int verify=0;
        for(U e:t) {
            int ct=0;
            for(int u=0; u<15; ++u) if((witness&(1<<u))&&(e&(1<<u))) ++ct;
            verify+=(ct==2);
        }
        assert(verify==score);
        if(score>=2) {
            std::cerr<<"COUNTEREXAMPLE z="<<z<<" d="<<d<<" min="<<score<<" graph6="<<line<<"\n";
            return 1;
        }
        ++passed;
        if(!quiet) std::cout<<line<<'\t'<<witness<<'\t'<<score<<'\n';
    }
    std::cerr<<"seen="<<total<<" checked="<<passed<<" min0="<<h[0]<<" min1="<<h[1]<<"\n";
    assert(passed);
}

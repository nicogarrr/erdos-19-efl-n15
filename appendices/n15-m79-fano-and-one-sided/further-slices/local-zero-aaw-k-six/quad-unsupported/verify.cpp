// Pure checker: reconstructs canonical records, checks orbit coverage and
// consumes literal schedules. Does not include the search or its domain code.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <map>
#include <set>
#include <vector>
using U=uint32_t;
int bits(U x){return __builtin_popcount(x);}
using Perm=std::array<int,8>;
struct PMap {std::array<U,28> e;std::array<U,256>w;};
U relabel(U x,const PMap &p){ U y=0;for(int j=0;j<28;++j)if(x>>j&1)y|=p.e[j];return y;}
uint64_t choose(int n,int k){uint64_t a=1,b=1;for(int j=0;j<k;++j){a*=n-j;b*=j+1;}return a/b;}
int main(int argc,char**argv){
    assert(argc==2||argc==4);std::ifstream in(argv[1],std::ios::binary);assert(in);
    std::array<U,28>E{}; std::array<int,256>I{};int n=0;
    for(int u=0;u<8;++u)for(int v=u+1;v<8;++v){U m=(1u<<u)+(1u<<v);E[n]=m;I[m]=n++;}
    U B0=(1u<<I[3])|(1u<<I[12]);std::vector<PMap>group;
    Perm p{0,1,2,3,4,5,6,7};do{
        PMap z{};for(U w=1;w<256;++w){for(int j=0;j<8;++j)if(w>>j&1)z.w[w]|=1u<<p[j];}
        for(int j=0;j<28;++j)z.e[j]=1u<<I[z.w[E[j]]];
        if(relabel(B0,z)==B0)group.push_back(z);
    }while(std::next_permutation(p.begin(),p.end()));
    assert(group.size()==192);
    std::map<U,std::array<U,2>> raw;
    for(int j=0;j<28;++j)for(int k=j+1;k<28;++k)if(!(E[j]&E[k])&&!(B0&((1u<<j)|(1u<<k))))raw[(1u<<j)|(1u<<k)]={E[j],E[k]};
    assert(raw.size()==3*choose(8,4)-(2*choose(6,2)-1));
    std::set<U> checked;std::vector<U> types;
    for(auto [b,pair]:raw)if(!checked.count(b)){
        std::set<U> orbit;for(auto&z:group)orbit.insert(relabel(b,z));
        assert(*orbit.begin()==b);for(U x:orbit){assert(raw.count(x));assert(checked.insert(x).second);}
        types.push_back(b);
    }
    assert(checked.size()==raw.size()&&types.size()==7);
    int from=argc==4?std::stoi(argv[2]):0,to=argc==4?std::stoi(argv[3]):types.size();
    assert(0<=from&&from<to&&to<=int(types.size()));
    uint64_t total=0,weighted=0;
    for(int i=from;i<to;++i){
        U b=types[i]; auto bp=raw.at(b);std::array<U,4> ban{3,12,bp[0],bp[1]};
        std::vector<PMap> stabilizer;for(auto&z:group)if(relabel(b,z)==b)stabilizer.push_back(z);
        std::array<int,24> free{};int j=0;for(int k=0;k<28;++k)if(!((B0|b)>>k&1))free[j++]=k;assert(j==24);
        for(int s=1;s<=5;++s){
            int vacancies=5-s;uint64_t band=0,expanded=0;
            std::vector<int> c(s);for(int j=0;j<s;++j)c[j]=j;
            for(;;){
                U sm=0;std::array<U,5> gm{};for(int j=0;j<s;++j){int k=free[c[j]];sm|=1u<<k;gm[vacancies+j]=255u^E[k];}
                std::vector<const PMap*> same;bool min=true;
                for(const auto &z:stabilizer){U a=relabel(sm,z);if(a<sm){min=false;break;}if(a==sm)same.push_back(&z);}
                if(min)for(U r=0;r<256;++r)if(bits(r)==vacancies){
                    int fix=0;bool smallest=true;for(auto z:same){U a=z->w[r];if(a<r){smallest=false;break;}fix+=a==r;}
                    if(!smallest)continue;
                    assert(fix&&stabilizer.size()%fix==0);++band;expanded+=stabilizer.size()/fix;
                    int at=0;for(int v=0;v<8;++v)if(r>>v&1)gm[at++]=255u^(1u<<v);assert(at==vacancies);
                    int sol[5][4];
                    for(int k=0;k<20;k+=2){int packed=in.get();assert(packed>=0);sol[k/4][k%4]=packed&15;sol[(k+1)/4][(k+1)%4]=packed>>4;}
                    U used[4]={0};int remaining[8]={0};
                    for(int a=0;a<5;++a){
                        U row=gm[a];for(int h=0;h<4;++h){int w=sol[a][h];assert(w<=8);if(w==8)continue;
                            U z=1u<<w;assert((row&z)&&!((used[h]|ban[h])&z));row^=z;used[h]|=z;
                        }
                        assert(bits(row)==3);for(int w=0;w<8;++w)if(row>>w&1)++remaining[w];
                    }
                    for(int w=0;w<8;++w)assert(remaining[w]<=3);
                }
                int j=s-1;while(j>=0&&c[j]==24-s+j)--j;if(j<0)break;
                ++c[j];for(++j;j<s;++j)c[j]=c[j-1]+1;
            }
            assert(expanded==choose(24,s)*choose(8,vacancies));total+=band;weighted+=expanded;
            std::cout<<"type="<<i<<" b="<<b<<" group="<<stabilizer.size()<<" s="<<s<<" orbits="<<band<<" labelled="<<expanded<<'\n';
        }
    }
    assert(in.peek()==EOF);
    std::cout<<"PASS "<<total<<" literal crossing schedules, "<<weighted<<" labelled (with normalized deferred types), "<<types.size()<<" deferred orbit types covering "<<raw.size()<<" second matching choices\n";
}

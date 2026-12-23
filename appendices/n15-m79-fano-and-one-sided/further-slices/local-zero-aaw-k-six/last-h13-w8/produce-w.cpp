#include "h13-domain.hpp"
#include <fstream>
struct Trim {std::array<U,3> kept;std::array<int,3> d;std::array<int,3> f; U marks;};
static std::vector<Trim> trims(const EdgeList &E,const Shape&s,int j){
    std::vector<Trim> res;
    Domain::subsets(s.q0,j?2:1,0,[&](U a){Domain::subsets(s.q1,1,0,[&](U b){Domain::subsets(s.q2,j?0:1,0,[&](U c){
        Trim t{};t.kept={s.q0^a,s.q1^b,s.q2^c};t.marks=t.kept[0]|t.kept[1]|t.kept[2];
        U D=a|b|c;for(int k=0;k<3;++k){t.d[k]=low(D);D&=D-1;}
        t.f.fill(-1);for(int g=0;g<3;++g)for(int f=0;f<3;++f)if(!(E[t.d[g]]&E[t.d[f]])){t.f[g]=f;break;}
        res.push_back(t);
    });});});
    return res;
}
struct CP{U used;std::array<U,3> twice;int n;};
struct Recolour {
    const Pal &p;const EdgeList &E;std::array<int,7> cnt;const CP &c;
    U step(int n,U support,U marks){
        if(n==c.n)return marks;
        U x=c.twice[n];while(x){int j=low(x);x&=x-1;if((support&E[j])||cnt[p[j]]<2)continue;
            --cnt[p[j]];U m=step(n+1,support|E[j],marks|(1u<<j));++cnt[p[j]];if(m)return m;
        }
        return 0;
    }
};
static void wr(std::ostream&out,U x){for(int i=0;i<32;i+=8)out.put((x>>i)&255);}
int main(int argc,char**argv){
    assert(argc==3||argc==5);int band=std::stoi(argv[1]); assert(band==0||band==1);Hunt h;const auto&E=h.d.ed;
    std::ofstream out(argv[2],std::ios::binary);assert(out);
    int first=argc==5?std::stoi(argv[3]):0,last=argc==5?std::stoi(argv[4]):h.shapes[band].size();uint64_t n=0,miss=0;
    for(int si=first;si<last;++si){
        const auto &s=h.shapes[band][si];auto opts=trims(E,s,band);std::vector<std::vector<CP>> sums(960);
        std::array<int,8> db{};for(U q=s.q0|s.q1|s.q2;q;q&=q-1){U x=E[low(q)];++db[low(x)];++db[low(x&(x-1))];}
        for(int i=0;i<960;++i){const auto&p=h.factors[i];for(const auto&t:opts){CP b{};
            for(U k=t.marks;k;k&=k-1)b.used|=1u<<p[low(k)];
            for(U r:t.kept)if(p[low(r)]==p[low(r&(r-1))])b.twice[b.n++]=r;
            sums[i].push_back(b);
        }}
        std::array<int,960> order{};std::iota(order.begin(),order.end(),0);
        std::stable_sort(order.begin(),order.end(),[&](int x,int y){
            int a=0,b=0;for(const auto&k:sums[x])a+=pop(k.used)*pop(k.used)-2*k.n;for(const auto&k:sums[y])b+=pop(k.used)*pop(k.used)-2*k.n;return a>b;
        });
        int prev=order[0];
        auto count=h.records(band,si,[&](U sm){
            int singles[4],k=0;auto dg=db;
            for(U b=sm;b;b&=b-1){int j=low(b);singles[k++]=j;U x=E[j];++dg[low(x)];++dg[low(x&(x-1))];}
            std::vector<int> eligible;std::array<int,27> gchoice{};
            for(int q=0;q<(int)opts.size();++q){const auto&t=opts[q];for(int g=0;g<3;++g){if(t.f[g]<0)continue;
                U x=E[t.d[g]];int a=dg[low(x)],b=dg[low(x&(x-1))];if(std::max(a,b)<3||a+b>13)continue;
                eligible.push_back(q);gchoice[q]=g;break;
            }}
            auto tryfactor=[&](int fi)->bool{
                const auto&p=h.factors[fi];U colourset=0;for(int j:singles)colourset|=1u<<p[j];
                for(int q:eligible){const auto&pre=sums[fi][q];if((colourset|pre.used)!=127)continue;
                    const auto&t=opts[q];U M=t.marks|sm,repaint=0;std::array<int,7> cnt{};
                    for(U x=M;x;x&=x-1)++cnt[p[low(x)]];
                    if(!pre.n){for(U x=M;x;x&=x-1)if(cnt[p[low(x)]]>1){repaint=1u<<low(x);break;}}
                    else {Recolour solver{p,E,cnt,pre};repaint=solver.step(0,0,0);}
                    if(!repaint)continue;
                    U mask=0;int z=0;for(U x=M;x;x&=x-1){if(repaint&(1u<<low(x)))mask|=1u<<z;++z;}
                    U bits=fi|(q<<10)|(mask<<15)|(t.f[gchoice[q]]<<25)|(gchoice[q]<<27);
                    wr(out,bits);prev=fi;return true;
                }
                return false;
            };
            if(tryfactor(prev))return;
            for(int i:order)if(i!=prev&&tryfactor(i))return;
            ++miss;std::cerr<<"MISS band="<<band<<" shape="<<si<<" q1="<<s.q1<<" q2="<<s.q2<<" sm="<<sm<<" eligible="<<eligible.size()<<'\n';std::exit(2);
        });
        n+=count;
        std::cerr<<"band="<<band<<" shape="<<si<<" q1="<<s.q1<<" q2="<<s.q2<<" group="<<s.stab.size()<<" orbits="<<count<<'\n';
    }
    std::cerr<<"PASS band="<<band<<" cases="<<n<<" misses="<<miss<<'\n';
}

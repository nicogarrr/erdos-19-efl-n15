#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <numeric>
#include <random>
#include <set>
#include <cstdlib>
#include <string>
#include <string>
#include <vector>

// v is point 0..14, a Mask marks points, a Tag marks any of 27 transversals.
using Mask = unsigned;
using Tag = unsigned;
using P = std::array<int,15>;
using R = std::array<int,3>;
constexpr Mask all_points = (1u<<15)-1;
constexpr Mask exterior = (1u<<12)|(1u<<13)|(1u<<14);
unsigned bit(int v){return 1u<<v;}
int size(unsigned m){return __builtin_popcount(m);}
Mask mask(std::initializer_list<int> v){Mask m=0;for(int u:v)m|=bit(u);return m;}
const std::array<Mask,3> anchors{mask({0,1,2,10,11}),mask({3,4,5,9,11}),mask({6,7,8,9,10})};
Mask transform(Mask m,const P& p){Mask t=0;while(m){int v=__builtin_ctz(m);m&=m-1;t|=bit(p[v]);}return t;}
std::array<Mask,27> transversals(){
    std::array<Mask,27> A{};
    for(int a=0;a<3;a++)for(int b=0;b<3;b++)for(int c=0;c<3;c++)
        A[9*a+3*b+c]=bit(a)|bit(3+b)|bit(6+c);
    return A;
}
const auto trans=transversals();
struct Action{P points;std::array<int,27> tags;};
std::vector<R> perms(){
    R p{0,1,2}; std::vector<R> ans;
    do{ans.push_back(p);}while(std::next_permutation(p.begin(),p.end()));
    return ans;
}
const auto s3=perms();
std::vector<Action> actions(){
    std::vector<Action> ans;
    for(const R& axes:s3)for(const R& a:s3)for(const R& b:s3)for(const R& c:s3){
        const R local[3]={a,b,c}; Action A{};
        for(int g=0;g<3;g++){
            for(int i=0;i<3;i++)A.points[3*g+i]=3*axes[g]+local[g][i];
            A.points[9+g]=9+axes[g]; A.points[12+g]=12+g;
        }
        for(int t=0;t<27;t++){
            const auto m=transform(trans[t],A.points);
            const auto it=std::find(trans.begin(),trans.end(),m);
            assert(it!=trans.end());A.tags[t]=int(it-trans.begin());
        }
        ans.push_back(A);
    }
    return ans;
}
Tag transform_tag(Tag t,const Action& a){Tag r=0;while(t){int i=__builtin_ctz(t);t&=t-1;r|=bit(a.tags[i]);}return r;}
void latin(int k,R& rows,R& cols,Tag t,std::set<Tag>& out){
    if(k==9){out.insert(t);return;}
    const int a=k/3,b=k%3;
    latin(k+1,rows,cols,t,out);
    for(int c=0;c<3;c++)if(!((rows[a]|cols[b])&bit(c))){
        rows[a]^=bit(c);cols[b]^=bit(c);
        latin(k+1,rows,cols,t|bit(3*k+c),out);
        rows[a]^=bit(c);cols[b]^=bit(c);
    }
}
std::vector<Tag> reps(const std::vector<Action>& acts){
    std::set<Tag> pending;R rows{},cols{};latin(0,rows,cols,0,pending);
    assert(pending.size()==11776);
    std::vector<Tag> r;
    while(!pending.empty()){
        auto t=*pending.begin();r.push_back(t);
        for(const auto& a:acts)pending.erase(transform_tag(t,a));
    }
    assert(r.size()==39);return r;
}
std::vector<Mask> candidates(Tag t){
    std::vector<Mask> ans;
    for(unsigned m=0;m<=all_points;m++)if((m&exterior)&&(size(m)==3||size(m)==4)){
        bool ok=true;
        for(auto a:anchors)if(size(a&m)>1)ok=false;
        for(int i=0;i<27;i++)if((t&bit(i))&&size(trans[i]&m)>1)ok=false;
        if(ok)ans.push_back(m);
    }
    return ans;
}
std::vector<P> stabilizer(Tag t,const std::vector<Action>& acts){
    std::vector<P> ans;
    for(const auto& a:acts)if(transform_tag(t,a)==t)for(const auto& ep:s3){
        P p=a.points;for(int j=0;j<3;j++)p[12+j]=12+ep[j];ans.push_back(p);
    }
    return ans;
}
// Deterministic local construction; every success is later checked literally.
int checked_coloring(Tag t,const std::vector<Mask>& extra,std::mt19937& rng){
    std::vector<Mask> L(anchors.begin(),anchors.end());
    for(int i=0;i<27;i++)if(t&bit(i))L.push_back(trans[i]);
    L.insert(L.end(),extra.begin(),extra.end());
    Mask covered[15]{};
    for(Mask m:L)for(int v=0;v<15;v++)if(m&bit(v))covered[v]|=m^bit(v);
    for(int v=0;v<15;v++)for(int w=v+1;w<15;w++)if(!(covered[v]&bit(w)))L.push_back(bit(v)|bit(w));
    const int n=int(L.size());
    std::vector<int> neighbor[105];
    for(int i=0;i<n;i++)for(int j=i+1;j<n;j++)if(L[i]&L[j]){
        neighbor[i].push_back(j);neighbor[j].push_back(i);
    }
    for(int trial=0;trial<256;trial++){
        std::array<Mask,105> forbidden{};
        std::array<int,105> colors{}, rank{};
        colors.fill(-1);
        for(int i=0;i<n;i++)rank[i]=int(rng()&65535);
        auto color=[&](int i,int c){colors[i]=c;for(int j:neighbor[i])forbidden[j]|=bit(c);};
        color(0,0);color(1,1);color(2,2);
        bool done=true;
        for(int k=3;k<n;k++){
            int i=-1; unsigned key=0;
            for(int j=3;j<n;j++)if(colors[j]<0){
                unsigned score=(unsigned(size(forbidden[j]))<<24)|(unsigned(neighbor[j].size()/4)<<16)|unsigned(rank[j]);
                if(i<0||score>key){i=j;key=score;}
            }
            const Mask avail=all_points&~forbidden[i];
            if(!avail){done=false;break;}
            unsigned m=avail;
            int r=int(rng()%size(m));while(r--)m&=m-1;
            color(i,__builtin_ctz(m));
        }
        if(!done)continue;
        Mask at[15]{}, again[15]{};
        int npairs=0;
        for(int i=0;i<n;i++){
            assert(colors[i]>=0&&colors[i]<15);
            unsigned line=L[i];
            while(line){
                int v=__builtin_ctz(line);line&=line-1;
                assert(!(at[v]&bit(colors[i]))&&!(again[v]&line));
                at[v]|=bit(colors[i]);again[v]|=line;npairs+=size(line);
            }
        }
        assert(npairs==105);
        return trial;
    }
    std::cerr << "NO COLOURING: " << t; for(Mask m:extra) std::cerr<<' '<<m; std::cerr<<'\n';
    return -1;
}

using Family = std::vector<Mask>;
Family image(const Family& L,const P& p){Family r;for(Mask m:L)r.push_back(transform(m,p));std::sort(r.begin(),r.end());return r;}
bool compatible(Mask m,const Family& L){for(auto v:L)if(size(v&m)>1)return false;return true;}
std::vector<Family> multi_reps(const std::vector<Mask>& candidates,const std::vector<P>& actions){
    std::vector<Family> ans;
    Family current;
    auto visit=[&](auto&& visit,int i)->void{
        bool canonical=true;
        for(const P& p:actions) if(image(current,p)<current){canonical=false;break;}
        if(canonical)ans.push_back(current);
        if(current.size()==3)return;
        for(int j=i;j<int(candidates.size());j++)if(compatible(candidates[j],current)){
            current.push_back(candidates[j]);visit(visit,j+1);current.pop_back();
        }
    };
    visit(visit,0);
    return ans;
}
std::vector<Family> one_group(int i,const Family& multi){
    std::vector<Family> ans;
    Family chosen;
    auto visit=[&](auto&& visit,int j,int used)->void{
        if(j==3){ans.push_back(chosen);return;}
        visit(visit,j+1,used);
        for(int y=0;y<3;y++)if(!(used&bit(y))){
            Mask m=bit(9+i)|bit(3*i+j)|bit(12+y);
            if(compatible(m,multi)){
                chosen.push_back(m);visit(visit,j+1,used|bit(y));chosen.pop_back();
            }
        }
    };
    visit(visit,0,0);
    return ans;
}

int main(int argc,char** argv){
    const auto A=actions();
    const auto roots=reps(A);
    int want=argc>1?std::stoi(argv[1]):8;
    int which=argc>2?std::stoi(argv[2]):0;
    assert(want==8||want==9);
    std::vector<Tag> dense;for(auto t:roots)if(size(t)==want)dense.push_back(t);
    assert(dense.size()==1 && which==0);
    const auto t=dense[which];
    const auto H=stabilizer(t,A);
    std::vector<Mask> multi_choices, private_choices;
    const Mask intersects=bit(9)|bit(10)|bit(11);
    for(Mask m:candidates(t)){
        if(size(m&exterior)>=2)multi_choices.push_back(m);
        else if(!(m&intersects))private_choices.push_back(m);
    }
    const auto multis=multi_reps(multi_choices,H);
    std::cout<<"Tau "<<want<<", mask "<<t<<", stabilizer "<<H.size()<<"; M/P candidates "<<multi_choices.size()<<'/'<<private_choices.size()<<"; M representatives "<<multis.size()<<std::endl;
    uint64_t count[25]{}, retries[25]{};
    const int start=argc>3?std::stoi(argv[3]):0;
    const int stop=argc>4?std::stoi(argv[4]):int(multis.size());
    assert(start>=0&&start<=stop&&stop<=int(multis.size()));
    uint64_t mps=0;
    for(int i=start;i<stop;i++){
        const auto& M=multis[i];
        std::vector<P> K;for(const P& p:H)if(image(M,p)==M)K.push_back(p);
        std::mt19937 rng(17701+i);
        Family private_family;
        auto run=[&](){
            for(const P& p:K)if(image(private_family,p)<private_family)return;
            std::vector<P> L;for(const P& p:K)if(image(private_family,p)==private_family)L.push_back(p);
            Family MP=M;MP.insert(MP.end(),private_family.begin(),private_family.end());
            const auto a=one_group(0,MP),b=one_group(1,MP),c=one_group(2,MP);
            ++mps;
            for(const auto& x:a)for(const auto& y:b)for(const auto& z:c){
                Family single=x;single.insert(single.end(),y.begin(),y.end());single.insert(single.end(),z.begin(),z.end());
                std::sort(single.begin(),single.end());
                bool canonical=true;
                for(const P& p:L)if(image(single,p)<single){canonical=false;break;}
                if(!canonical)continue;
                Family both=MP;both.insert(both.end(),single.begin(),single.end());
                assert(both.size()<25);
                const auto r=checked_coloring(t,both,rng);if(r<0)std::exit(1);
                count[both.size()]++;retries[both.size()]+=r;
            }
        };
        auto extend=[&](auto&& extend,int lo)->void{
            run();
            for(int j=lo;j<int(private_choices.size());j++){
                Mask m=private_choices[j];
                if(compatible(m,M)&&compatible(m,private_family)){
                    private_family.push_back(m);extend(extend,j+1);private_family.pop_back();
                }
            }
        };
        extend(extend,0);
    }
    std::cout<<"M/P compatible representative families "<<mps<<'\n';
    for(int k=0;k<25;k++)if(count[k])std::cout<<k<<' '<<count[k]<<' '<<retries[k]<<'\n';
    const auto total=std::accumulate(count,count+25,uint64_t(0));
    const auto again=std::accumulate(retries,retries+25,uint64_t(0));
    std::cout<<"profiles "<<total<<" retries "<<again<<'\n';
    if(start==0&&stop==int(multis.size())){
        assert(total==(want==8?1834288u:21578u));
        assert(again==(want==8?1u:0u));
        std::cout << "PASS: every exterior family on this private core has a checked colouring.\n";
    }
}

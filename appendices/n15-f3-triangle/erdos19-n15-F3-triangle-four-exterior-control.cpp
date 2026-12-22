#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <numeric>
#include <random>
#include <set>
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
int checked_coloring(Tag t,Mask f,Mask g,Mask h,Mask j,std::mt19937& rng){
    std::vector<Mask> L(anchors.begin(),anchors.end());
    for(int i=0;i<27;i++)if(t&bit(i))L.push_back(trans[i]);
    L.insert(L.end(),{f,g,h,j});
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
    std::cerr<<"NO COLOURING: "<<t<<' '<<f<<' '<<g<<' '<<h<<' '<<j<<'\n';
    return -1;
}

struct Marks{
    std::vector<Mask> F;
    std::vector<std::vector<int>> maps;
    std::vector<std::vector<int>> inverses;
    std::vector<std::vector<int>> fixes;
    std::vector<int> rep, transporter;

    Marks(std::vector<Mask> fs,const std::vector<P>& acts):F(std::move(fs)){
        const int n=F.size();
        std::vector<int> index(all_points+1,-1);
        for(int i=0;i<n;i++)index[F[i]]=i;
        for(auto& p:acts){
            std::vector<int> m(n),iv(n);
            for(int i=0;i<n;i++){
                m[i]=index[transform(F[i],p)];assert(m[i]>=0);iv[m[i]]=i;
            }
            maps.push_back(std::move(m));inverses.push_back(std::move(iv));
        }
        rep.assign(n,-1);transporter.resize(n);fixes.resize(n);
        for(int f=0;f<n;f++)if(rep[f]<0){
            for(int a=0;a<int(maps.size());a++){
                int g=maps[a][f];rep[g]=f;transporter[g]=a;
                if(g==f)fixes[f].push_back(a);
            }
        }
    }
    R canon_triple(int f,R rest)const{
        R best=rest;
        std::sort(best.begin(),best.end());
        for(int p:fixes[f]){
            R q{maps[p][rest[0]],maps[p][rest[1]],maps[p][rest[2]]};
            std::sort(q.begin(),q.end());
            if(q<best)best=q;
        }
        return best;
    }
    bool least(int f,int g,int h,int j)const{
        const R rest{g,h,j};
        if(canon_triple(f,rest)<rest)return false;
        for(int i=0;i<3;i++)if(rep[rest[i]]==f){
            const auto& inv=inverses[transporter[rest[i]]];
            if(canon_triple(f,{inv[f],inv[rest[(i+1)%3]],inv[rest[(i+2)%3]]})<rest)return false;
        }
        return true;
    }

};

int main(int argc,char** argv){
    auto A=actions();assert(A.size()==1296);
    auto roots=reps(A);
    const int start=argc>1?std::stoi(argv[1]):0;
    const int stop=argc>2?std::stoi(argv[2]):int(roots.size());
    assert(start>=0 && start<=stop && stop<=int(roots.size()));
    std::cout << "index private_mask private_triples checked retries largest_retry_index\n";
    unsigned total=0, again=0;
    for(int i=start;i<stop;i++){
        Tag t=roots[i];
        Marks M(candidates(t),stabilizer(t,A));
        std::mt19937 rng(12345+t);
        int count=0,retries=0,maxtrial=0;
        const int n=M.F.size();
        for(int f=0;f<n;f++)if(M.rep[f]==f){
            std::vector<int> other;
            for(int i=0;i<n;i++)if(M.rep[i]>=f&&size(M.F[f]&M.F[i])<=1)other.push_back(i);
            for(int g:other)for(int h:other)if(h>g&&size(M.F[g]&M.F[h])<=1){
                for(int j:other)if(j>h&&size(M.F[g]&M.F[j])<=1&&size(M.F[h]&M.F[j])<=1&&M.least(f,g,h,j)){
                    int trial=checked_coloring(t,M.F[f],M.F[g],M.F[h],M.F[j],rng);
                    if(trial<0)return 1;
                    ++count;retries+=trial;maxtrial=std::max(maxtrial,trial);
                }
            }
        }
        total+=count; again+=retries;
        std::cout<<i<<' '<<t<<' '<<size(t)<<' '<<count<<' '<<retries<<' '<<maxtrial<<std::endl;
    }
    std::cout << "Literal colourings checked: " << total << '\n';
    std::cout << "Rejected greedy attempts before verified success: " << again << '\n';
    if (start==0 && stop==int(roots.size())) {
        assert(total==11328629 && again==124);
        std::cout << "PASS: every four-exterior-mark representative has a checked colouring.\n";
    }
}

// Independent n=13 m=53, six small line profiles. C++17, no external generator.
#include <algorithm>
#include <array>
#include <cstdint>
#include <iostream>
#include <numeric>
#include <set>
#include <stdexcept>
#include <string>
#include <vector>
using U=uint16_t;
using Row=std::vector<int>;
constexpr int N=13, M=53;
constexpr long long CAP=100000;
int pop(U m){return __builtin_popcount(unsigned(m));}
void demand(bool ok,const char* msg){if(!ok) throw std::runtime_error(msg);}

// A key is the sorted multiset of the 13 point membership signatures. Allow
// all and only permutations of block positions of the same prescribed size.
using Relabelling=std::array<uint8_t,64>;
std::vector<Relabelling> transforms(const Row& profile,int len){
    Row p(len); std::iota(p.begin(),p.end(),0);
    std::vector<Relabelling> out;
    do {
        bool good=true;
        for(int i=0;i<len;++i) good&=(profile[i]==profile[p[i]]);
        if(!good) continue;
        Relabelling t{};
        for(int m=1;m<(1<<len);++m){int i=__builtin_ctz(unsigned(m));t[m]=t[m^(1<<i)]|(1<<p[i]);}
        out.push_back(t);
    }while(std::next_permutation(p.begin(),p.end()));
    return out;
}
std::string canon(const std::array<int,N>& labels,const std::vector<Relabelling>& T){
    std::string best;
    for(const auto& t:T){
        std::string cur(N,'0');
        for(int q=0;q<N;++q) cur[q]=char('0'+t[labels[q]]);
        std::sort(cur.begin(),cur.end());
        if(best.empty()||cur<best) best=cur;
    }
    return best;
}
std::vector<U> blocks(const std::string& key,int len){
    std::vector<U> b(len);
    for(int q=0;q<N;++q)for(int i=0;i<len;++i)if((key[q]-'0')&(1<<i))b[i]|=U(1)<<q;
    return b;
}
std::vector<U> complete(const std::vector<U>& big){
    U cov[N]={};std::vector<U> all=big;
    for(U S:big)for(int q=0;q<N;++q)if(S&(U(1)<<q)){
        demand(!(cov[q]&S),"duplicate point-pair in big blocks");cov[q]|=S^(U(1)<<q);
    }
    for(int i=0;i<N;++i)for(int j=i+1;j<N;++j)if(!(cov[i]&(U(1)<<j)))all.push_back((U(1)<<i)|(U(1)<<j));
    demand(all.size()==M,"wrong final m");return all;
}

struct Color {
    std::vector<int> adj[M]; int col[M], forb[M][N]={}, bits[M]={};long long nodes=0;
    bool dfs(int left,int ncolor){
        if(!left)return true;
        if(++nodes>CAP)return false;
        int best=-1;
        for(int i=0;i<M;++i) if(col[i]<0&&(best<0||std::make_pair(pop(bits[i]),adj[i].size())>std::make_pair(pop(bits[best]),adj[best].size())))best=i;
        for(int c=0;c<std::min(N,ncolor+1);++c) if(!(bits[best]&(1<<c))){
            col[best]=c;
            for(int j:adj[best]){++forb[j][c];bits[j]|=1<<c;}
            if(dfs(left-1,std::max(ncolor,c+1)))return true;
            for(int j:adj[best])if(!--forb[j][c])bits[j]^=1<<c;
            if(nodes>CAP)break;
        }
        col[best]=-1;return false;
    }
    bool run(const std::vector<U>& L){
        std::fill(col,col+M,-1);
        for(int i=0;i<M;++i)for(int j=0;j<i;++j)if(L[i]&L[j]){adj[i].push_back(j);adj[j].push_back(i);}
        return dfs(M,0);
    }
};
int main() try {
    const std::vector<Row> profiles={{5,4,4,3,3,3},{6,4,3,3,3},{5,5,4,3},{4,4,4,4,4},{6,5,3},{7,4}};
    std::array<std::vector<U>,14> bysize;
    for(int S=1;S<(1<<N);++S)bysize[pop(S)].push_back(S);
    for(const Row& profile:profiles){
        std::string name;
        for(int s:profile){if(!name.empty())name+=',';name+=std::to_string(s);}
        std::set<std::string> parents{std::string(N,'0')};
        for(int k=0;k<int(profile.size());++k){
            std::set<std::string> child;
            const auto T=transforms(profile,k+1);
            unsigned long long tests=0,compatible=0;
            for(const auto& p:parents){
                auto B=blocks(p,k);
                for(U S:bysize[profile[k]]){
                    ++tests;
                    if(std::any_of(B.begin(),B.end(),[&](U A){return pop(A&S)>1;}))continue;
                    ++compatible;
                    std::array<int,N> sig{};
                    for(int q=0;q<N;++q)sig[q]=(p[q]-'0')|((S&(U(1)<<q))?(1<<k):0);
                    child.insert(canon(sig,T));
                }
            }
            std::cout<<"P "<<name<<' '<<k+1<<' '<<parents.size()<<' '<<tests<<' '<<compatible<<' '<<child.size()<<'\n';
            for(const auto& s:child)std::cout<<"K "<<name<<' '<<k+1<<' '<<s<<'\n';
            parents=std::move(child);
        }
        long long fail=0,maxnodes=0;
        for(const auto& x:parents){
            const auto L=complete(blocks(x,profile.size()));
            Color solver;
            if(!solver.run(L)) {
                ++fail;
                std::cout<<"U "<<name<<' '<<x<<' '<<solver.nodes;
                for(U mask:L)std::cout<<' '<<mask;
                std::cout<<'\n';
            } else {
                maxnodes=std::max(maxnodes,solver.nodes);
                std::cout<<"W "<<name<<' '<<x;
                for(int i=0;i<M;++i)std::cout<<' '<<L[i]<<' '<<solver.col[i];
                std::cout<<'\n';
            }
        }
        std::cout<<"T "<<name<<' '<<parents.size()<<' '<<fail<<' '<<maxnodes<<'\n';
    }
} catch(const std::exception& e){std::cerr<<e.what()<<'\n';return 1;}

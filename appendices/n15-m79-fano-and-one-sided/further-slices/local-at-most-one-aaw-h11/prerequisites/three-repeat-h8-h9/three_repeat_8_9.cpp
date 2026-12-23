#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <functional>
#include <iostream>
#include <set>
#include <unordered_set>
#include <vector>
using namespace std;
using U = uint64_t;
using W = uint32_t;
struct Perm {array<int,56> t; array<int,28> e;};
vector<int>T,E; vector<Perm>P; array<W,56> owns;
int ipow(unsigned i){return 1<<i;}
U transform(U s, const array<int,56>& p){U r=0;while(s){int i=__builtin_ctzll(s);s&=s-1;r|=U(1)<<p[i];}return r;}
W transform(W s, const array<int,28>& p){W r=0;while(s){int i=__builtin_ctz(s);s&=s-1;r|=W(1)<<p[i];}return r;}
U canon(U s){U best=s;for(const auto& p:P)best=min(best,transform(s,p.t));return best;}
W used(U s){W r=0;while(s){int i=__builtin_ctzll(s);s&=s-1;r|=owns[i];}return r;}
vector<int> lines(U pack,W m){vector<int> L;for(int i=0;i<28;i++) if((m>>i)&1)L.push_back(E[i]);for(int i=0;i<56;i++)if((pack>>i)&1)L.push_back(T[i]);W o=used(pack);for(int i=0;i<28;i++)if(!((o|m)>>i&1))L.push_back(E[i]);return L;}
vector<int> colour(const vector<int>& L,int h,const vector<array<int,3>>& groups){
 const int hcol=h-2;
 const int n=L.size();array<int,8> active{};
 auto star=[&](){ if(h==10)return true; array<int,8> owner; owner.fill(-1);
    function<bool(int,int&)> aug=[&](int col,int& vis){for(int v=0;v<8;v++)if(!(active[v]>>col&1)&&!(vis>>v&1)){vis|=1<<v; if(owner[v]<0||aug(owner[v],vis)){owner[v]=col;return true;}}return false;};
    int ok=0;for(int col=hcol;col<8;col++){int vis=0;ok+=aug(col,vis);if(ok==10-h)return true;} return false;
 };vector<int> c(n,-1),weight(n);
 for(int i=0;i<n;i++)for(int j=0;j<n;j++)if(i!=j&&(L[i]&L[j]))++weight[i];
 auto change=[&](int i,int col){for(int v=0;v<8;v++)if(L[i]>>v&1)active[v]^=1<<col;};
 vector<int> repl(h);for(int i=0;i<h;i++)repl[i]=i;
 for(auto g:groups)for(int n=1;n<3;n++)if(g[n]>=0)repl[g[n]]=g[0];
 int cc=0; for(int i=0;i<h;i++){c[i]=(i==repl[i]?cc++:c[repl[i]]);change(i,c[i]);}
 assert(cc==hcol);
 function<bool(int,int)> rec=[&](int rem,int visited){
    if(!rem)return star();
    int sel=-1,best=-1,forbid=0;
    for(int i=h;i<n;i++) if(c[i]<0){int f=0;for(int v=0;v<8;v++)if(L[i]>>v&1)f|=active[v];int k=__builtin_popcount(f)*32+weight[i];if(k>best){sel=i;best=k;forbid=f;}}
    assert(sel>=h);
    for(int col=0;col<min(visited+1,8);col++) if(!((forbid>>col)&1)){
      c[sel]=col; change(sel,col);
      if(rec(rem-1,max(visited,col+1)))return true;
      change(sel,col);c[sel]=-1;
    }
    return false;
 };
 if(rec(n-h,hcol))return c;
 return {};
}
int main(int argc,char** argv){
 int qtarget=argc>1?stoi(argv[1]):-1; if(qtarget>5)return 2;
 for(int s=0;s<256;s++)if(__builtin_popcount(s)==2)E.push_back(s);else if(__builtin_popcount(s)==3)T.push_back(s);
 for(int j=0;j<56;j++)for(int i=0;i<28;i++)if((T[j]&E[i])==E[i])owns[j]|=W(1)<<i;
 array<int,8>a{0,1,2,3,4,5,6,7};do{
   int xs[256]={0};for(int i=1;i<256;i++){int k=__builtin_ctz(i);xs[i]=xs[i&(i-1)]|(1<<a[k]);}
   Perm p;for(int i=0;i<56;i++)p.t[i]=find(T.begin(),T.end(),xs[T[i]])-T.begin();for(int i=0;i<28;i++)p.e[i]=find(E.begin(),E.end(),xs[E[i]])-E.begin();P.push_back(p);
 }while(next_permutation(a.begin(),a.end()));
 assert(P.size()==40320);
 set<U> packs{0};
 for(int q=0;q<=5;q++){
   set<U> next;
   if(qtarget<0||q==qtarget)for(int h=8;h<=9 && h+q<=13;h++){
   uint64_t total=0,fail=0,raw=0,repaired=0;
   for(U s:packs){
     W o=used(s);vector<int> available,autos;
     for(int i=0;i<28;i++)if(!(o>>i&1))available.push_back(i);
     for(int j=0;j<(int)P.size();j++)if(transform(s,P[j].t)==s)autos.push_back(j);
     cerr.flush();
     unordered_set<W> done;
     uint64_t possibilities=0;
     function<void(int,int,W)> rec=[&](int off,int rem,W m){
       if(rem){for(int i=off;i+rem<=(int)available.size();i++)rec(i+1,rem-1,m|(W(1)<<available[i]));return;}
       ++possibilities;
       if(done.count(m))return;
       W m0=m; const auto old=done.size();
       for(int j:autos){W img=transform(m,P[j].e); done.insert(img); m0=min(m0,img);}
       ++total;
       auto L=lines(s,m0);
       struct Pair{int i,j;U bit;}; vector<Pair> all;
       U pb[10][10]={}; int nq=0;
       for(int i=0;i<h;i++)for(int j=i+1;j<h;j++)if(!(L[i]&L[j])){U bit=U(1)<<nq++;all.push_back({i,j,bit});pb[i][j]=bit;}
       struct Tri{int i,j,k;U bit;};vector<Tri> tri;
       for(int i=0;i<h;i++)for(int j=i+1;j<h;j++)for(int k=j+1;k<h;k++)if(pb[i][j]&&pb[i][k]&&pb[j][k])tri.push_back({i,j,k,pb[i][j]|pb[i][k]|pb[j][k]});
       auto disp=[](Pair a,Pair b){return a.i!=b.i&&a.i!=b.j&&a.j!=b.i&&a.j!=b.j;};
       vector<U> left;
       for(auto [i,j,k,t]:tri){
          for(int l=k+1;l<h;l++)if(pb[i][l]&&pb[j][l]&&pb[k][l])left.push_back(t|pb[i][l]|pb[j][l]|pb[k][l]);
          for(auto b:all)if(b.i!=i&&b.i!=j&&b.i!=k&&b.j!=i&&b.j!=j&&b.j!=k)left.push_back(t|b.bit);
       }
       for(int ai=0;ai<(int)all.size();ai++)for(int bi=ai+1;bi<(int)all.size();bi++)if(disp(all[ai],all[bi]))
          for(int ci=bi+1;ci<(int)all.size();ci++)if(disp(all[ai],all[ci])&&disp(all[bi],all[ci]))left.push_back(all[ai].bit|all[bi].bit|all[ci].bit);
       auto emit=[&](const vector<int>& c){cout<<q<<' '<<h<<' '<<s<<' '<<m0<<' '<<done.size()-old<<' ';if(c.empty())cout<<'-';for(int v:c)cout<<v;cout<<'\n';};
       if(left.empty()){emit({});return;}
       int good=0;
       auto tryit=[&](U conflict,const vector<array<int,3>>& groups){
          if(none_of(left.begin(),left.end(),[&](U p){return !(p&conflict);}))return;
          auto C=colour(L,h,groups);if(C.empty())return;
          emit(C);++good;left.erase(remove_if(left.begin(),left.end(),[&](U p){return !(p&conflict);}),left.end());
       };
       for(auto [i,j,k,t]:tri)if(!left.empty())tryit(t,{{i,j,k}});
       for(int ai=0;ai<(int)all.size()&&!left.empty();ai++)for(int bi=ai+1;bi<(int)all.size()&&!left.empty();bi++)if(disp(all[ai],all[bi])){
          auto a=all[ai],b=all[bi];tryit(a.bit|b.bit,{{a.i,a.j,-1},{b.i,b.j,-1}});
       }
       if(!good)emit({});
       if(!left.empty()){++fail;cerr<<"UNRESOLVED "<<q<<' '<<h<<' '<<s<<' '<<m0<<' '<<left.size()<<'\n';}
     };rec(0,h,0);
     assert(possibilities==done.size());raw+=possibilities;
   }
   cerr<<q<<" h="<<h<<" pure-packs="<<packs.size()<<" marked-orbits="<<total<<" conditional-labelled="<<raw<<" repaired="<<repaired<<" fail="<<fail<<'\n';


   }
   if(q==qtarget)break;
   if(q<5)for(auto s:packs)for(int j=0;j<56;j++)if(!(used(s)&owns[j]))next.insert(canon(s|(U(1)<<j)));
   packs.swap(next);
 }
}

// Independent all-T count for Q3/z1, from coefficient polynomials of the
// transversal compatibility graph after fixing each nontransversal family.
// Build g++ -O3 -std=c++17; arguments BASES ORIENTATION
#include <array>
#include <cassert>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <string>
#include <unordered_map>
#include <vector>
using namespace std;
using M=__uint128_t;
using U=uint64_t;
constexpr int K=16;
using Poly=array<long long,K>;
struct Hash{size_t operator()(M m)const{return hash<U>{}(U(m)^((U(m>>64)*0x9e3779b97f4a7c15ULL)));}};
struct L{int v;M e;};
array<array<M,14>,14> mask{};
L mk(int x){M m=0;for(int i=0;i<14;i++)if(x>>i&1)for(int j=i+1;j<14;j++)if(x>>j&1)m|=mask[i][j];return{x,m};}
int bit(M m){assert(m);return U(m)?__builtin_ctzll(U(m)):64+__builtin_ctzll(U(m>>64));}
struct Base{
 vector<L> tr,nt; vector<M> g,nx;
 unordered_map<M,Poly,Hash> memo;
 array<array<long long,K>,K> total{};
 Poly f(M s){
  if(!s){Poly p{};p[0]=1;return p;}
  auto it=memo.find(s);if(it!=memo.end())return it->second;
  int j=bit(s); M tail=s^(M(1)<<j);
  Poly ans=f(tail), add=f(tail&g[j]);
  for(int i=1;i<K;i++)ans[i]+=add[i-1];
  memo.emplace(s,ans);return ans;
 }
 void run(int from,int k,M used,M trused){
  auto answer=f(trused);
  for(int i=0;i+k<K;i++)total[i+k][k]+=answer[i];
  if(k+1<K)for(unsigned j=from;j<nt.size();j++)if(!(nt[j].e&used))run(j+1,k+1,used|nt[j].e,trused&nx[j]);
 }
};
int main(int argc,char**argv){
 assert(argc==5);ifstream in(argv[1]);assert(in.good());string shape=argv[2];assert(shape=="secant"||shape=="disjoint");
 int lo=stoi(argv[3]),hi=stoi(argv[4]);assert(lo>=0&&lo<hi);
 int A=15,B=240,W=7936,X=8192;
 if(shape=="disjoint"){A=31;B=992;W=15360;X=0;}
 int slot=0;for(int a=0;a<14;a++)for(int b=a+1;b<14;b++)mask[a][b]=M(1)<<slot++;
 vector<L> tris; for(int a=0;a<14;a++)for(int b=a+1;b<14;b++)for(int c=b+1;c<14;c++)tris.push_back(mk(1<<a|1<<b|1<<c));
 int id,u,qa,qb,qc,seen=0;
 while(in>>id>>u>>qa>>qb>>qc){
  assert(id==seen++); if(id<lo||id>=hi)continue;
  M used=0; for(int l:{A|X,B|X,qa,qb,qc}){auto p=mk(l).e;assert(!(p&used));used|=p;}
  Base b; for(auto t:tris)if(!(t.e&used))((t.v&A)&&(t.v&B)&&(t.v&W)?b.tr:b.nt).push_back(t);
  assert(b.tr.size()<128);b.g.resize(b.tr.size()); b.nx.resize(b.nt.size());
  for(unsigned i=0;i<b.tr.size();i++)for(unsigned j=i+1;j<b.tr.size();j++)if(!(b.tr[i].e&b.tr[j].e))b.g[i]|=M(1)<<j;
  for(unsigned i=0;i<b.nt.size();i++)for(unsigned j=0;j<b.tr.size();j++)if(!(b.nt[i].e&b.tr[j].e))b.nx[i]|=M(1)<<j;
  b.run(0,0,used,(M(1)<<b.tr.size())-1);
  for(int t=0;t<K;t++){
   long long sum=0;for(auto x:b.total[t])sum+=x;
   cout<<t<<' '<<id<<' '<<u<<' '<<sum;for(auto x:b.total[t])cout<<' '<<x;cout<<'\n';
  }
 }
 assert(hi<=seen);
}

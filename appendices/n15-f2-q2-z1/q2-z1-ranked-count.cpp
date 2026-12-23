// Independent Q2/z1 high-T count: rank-ordered clique enumeration with a
// greedy independent-set partition as an upper bound. No colour witnesses used.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <numeric>
#include <string>
#include <vector>
using namespace std;
using M=__uint128_t;
int nbits(M a){return __builtin_popcountll(uint64_t(a))+__builtin_popcountll(uint64_t(a>>64));}
int first(M a){assert(a); return uint64_t(a)?__builtin_ctzll(uint64_t(a)):64+__builtin_ctzll(uint64_t(a>>64));}
array<array<M,14>,14> edge;
M pairs(int v){M p=0;for(int a=0;a<14;a++)if(v>>a&1)for(int b=a+1;b<14;b++)if(v>>b&1)p|=edge[a][b];return p;}
struct C{int non;M used;};
struct Run{
 vector<M> adj;
 vector<int> non;
 array<long long,18> bins{};
 bool at_least(M a,int cap){
  for(int n=0;a;++n){
   if(n+1==cap)return true;
   M same=a;
   while(same){int i=first(same);M bit=M(1)<<i;a^=bit;same=(same^bit)&~adj[i];}
  }
  return false;
 }
 void add(M a,int n,int k){
  if(n==0){++bins[k];return;}
  if(nbits(a)<n||(n>3&&!at_least(a,n)))return;
  while(nbits(a)>=n){
   int j=first(a);a^=M(1)<<j;add(a&adj[j],n-1,k+non[j]);
  }
 }
};
int main(int argc,char **argv){
 assert(argc==6);ifstream in(argv[1]);assert(in.good());int t=stoi(argv[2]),lo=stoi(argv[3]),hi=stoi(argv[4]);string o=argv[5];
 assert(lo>=0&&lo<hi&&t>=0&&t<=17&&(o=="secant"||o=="disjoint"));
 int A=15,B=240,W=7936,X=8192;if(o=="disjoint"){A=31;B=992;W=15360;X=0;}
 int bit=0;for(int b=13;b>=0;b--)for(int a=b-1;a>=0;a--)edge[a][b]=M(1)<<bit++;
 vector<pair<int,M>> all;for(int a=13;a>=0;a--)for(int b=a-1;b>=0;b--)for(int c=b-1;c>=0;c--){int z=1<<a|1<<b|1<<c;all.push_back({z,pairs(z)});}
 int id,u,qa,qb,seen=0;
 while(in>>id>>u>>qa>>qb){
  assert(id==seen++);if(id<lo||id>=hi)continue;
  M used=0;for(int v:{A|X,B|X,qa,qb}){auto p=pairs(v);assert(!(p&used));used|=p;}
  vector<C> eligible;for(auto [v,p]:all)if(!(p&used))eligible.push_back({!(v&A)||!(v&B)||!(v&W),p});
  assert(eligible.size()<128);
  vector<int> rank(eligible.size()),conflicts(eligible.size());iota(rank.begin(),rank.end(),0);
  for(unsigned i=0;i<eligible.size();i++)for(unsigned j=0;j<eligible.size();j++)if(i!=j&&(eligible[i].used&eligible[j].used))++conflicts[i];
  stable_sort(rank.begin(),rank.end(),[&](int i,int j){return conflicts[i]>conflicts[j];});
  Run r;r.adj.assign(rank.size(),0);
  for(unsigned i=0;i<rank.size();i++){
   r.non.push_back(eligible[rank[i]].non);
   for(unsigned j=0;j<rank.size();j++)if(i!=j&&!(eligible[rank[i]].used&eligible[rank[j]].used))r.adj[i]|=M(1)<<j;
  }
  r.add((M(1)<<rank.size())-1,t,0);
  cout<<t<<' '<<id<<' '<<u<<' '<<accumulate(r.bins.begin(),r.bins.end(),0LL);
  for(auto n:r.bins)cout<<' '<<n;
  cout<<'\n';
 }
 assert(hi<=seen);
}

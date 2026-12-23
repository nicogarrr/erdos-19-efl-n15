// Q5/z1 secant alternative replay, C++17. All assertions must remain active.
// Usage: ./q5-mid q5-z1-bases.tsv T first_base exclusive_end_base [count|paint]
// Modes use different enumeration: paint = triple compatibility cliques;
// count = partition by transversality, recursively testing occupied pairs.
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
using U=uint64_t;
constexpr int N=15,Y=14,P=105,ALLC=32767;
const M ALLP=(M(1)<<P)-1;
struct Line {int points; M pairs;};
array<Line,P> edges;
array<array<M,N>,N> eb;
array<int,P> ea,ebv;
vector<Line> triplets;
int pct(U u) {return __builtin_popcountll(u);}
int ix(U u) {assert(u); return __builtin_ctzll(u);}
Line mk(int m){M p=0; for(int i=0;i<N;i++)if(m>>i&1)for(int j=i+1;j<N;j++)if(m>>j&1)p|=eb[i][j];return {m,p};}
void setup(){
 int k=0; for(int a=0;a<N;a++)for(int b=a+1;b<N;b++){
  eb[a][b]=M(1)<<k; edges[k]=mk((1<<a)|(1<<b)); ea[k]=a;ebv[k]=b;k++;
 }
 assert(k==P);
 for(int a=0;a<Y;a++)for(int b=a+1;b<Y;b++)for(int c=b+1;c<Y;c++)triplets.push_back(mk((1<<a)|(1<<b)|(1<<c)));
}
bool istrans(Line t){return (t.points&15)&&(t.points&240)&&(t.points&7936);}
struct Case {
 int t,u,id; vector<Line> base,tri,tr,nt;
 vector<U> adj; M basepair=0; array<int,9> selected{};
 long long total=0,worst=0,pairnodes=0,tries=0; array<long long,10> bynt{};
 array<int,N> occ{};
 array<int,N> yf{};
 array<int,P> edge_colour{};
 array<int,16> lc{}; vector<Line> L;
 bool aug(int v,int &seen){
  int choices=ALLC&~occ[v];
  while(choices){int c=ix(choices),bit=1<<c;choices^=bit;if(seen&bit)continue;seen|=bit;
   if(yf[c]<0||aug(yf[c],seen)){yf[c]=v;return true;}
  }
  return false;
 }
 bool pairpaint(int *remain,int n){
  ++pairnodes; if(pairnodes>200000)return false;
  if(!n)return true;
  int j=-1,len=16,choices=0,score=-1;
  for(int i=0;i<n;i++){
   int a=remain[i],x=ea[a],y=ebv[a],c=ALLC&~(occ[x]|occ[y]); if(!c)return false;
   int z=pct(c),s=pct(occ[x])+pct(occ[y]);
   if(z<len||(z==len&&s>score)){j=i;choices=c;len=z;score=s;}
  }
  assert(j>=0); swap(remain[j],remain[n-1]);int k=remain[n-1],x=ea[k],y=ebv[k];
  while(choices){int c=ix(choices),bit=1<<c;choices^=bit;
   occ[x]|=bit;occ[y]|=bit;edge_colour[k]=c;
   if(pairpaint(remain,n-1))return true;
   occ[x]^=bit;occ[y]^=bit;
  }
  swap(remain[j],remain[n-1]);return false;
 }
 void verify(M pairs){
  // Re-check each incidence and each colour without using search masks.
  array<int,15> hits{}; M unionpairs=0;
  auto add=[&](Line E,int c){assert(c>=0&&c<15);assert(!(hits[c]&E.points));hits[c]|=E.points;
   assert(!(unionpairs&E.pairs)); unionpairs|=E.pairs;};
  for(unsigned i=0;i<L.size();i++) add(L[i],lc[i]);
  for(int k=0;k<P;k++)if(!(pairs&edges[k].pairs))add(edges[k],edge_colour[k]);
  assert(unionpairs==ALLP);
 }
 bool colour(M pairs,int share_a,int share_b){
  occ.fill(0); int next=0;
  for(int i=0;i<int(L.size());i++){
   int col=i==share_b?lc[share_a]:next++; lc[i]=col; assert(col<15);
   for(int m=L[i].points;m;m&=m-1)occ[ix(m)]|=1<<col;
  }
  auto initial=occ; array<int,14> order{};iota(order.begin(),order.end(),0);
  stable_sort(order.begin(),order.end(),[&](int a,int b){return pct(occ[a])>pct(occ[b]);});
  // Try the deterministic Hall matching first; only rotate the vertex order if needed.
  for(int step=0;step<14;step++){
   occ=initial; yf.fill(-1); bool ok=true;
   for(int i=0;i<14;i++){int seen=0; if(!aug(order[(i+step)%14],seen)){ok=false;break;}}
   if(!ok)continue;
   for(int c=0;c<15;c++)if(yf[c]>=0)occ[yf[c]]|=1<<c;
   int n=0,remain[P]; edge_colour.fill(-1);
   for(int k=0;k<P;k++) if(!(pairs&edges[k].pairs)) {
    if(ebv[k]!=Y)remain[n++]=k;
    else for(int c=0;c<15;c++)if(yf[c]==ea[k]){edge_colour[k]=c;break;}
   }
   pairnodes=0;
   if(pairpaint(remain,n)){
    ++tries; worst=max(worst,pairnodes);verify(pairs);return true;
   }
  }
  return false;
 }
 void witness(M p,int k){
  L=base; for(int i=0;i<t;i++)L.push_back(tri[selected[i]]);
  bool ok=false;
  if(L.size()<=15)ok=colour(p,-1,-1);
  else for(int i=2;i<int(L.size())&&!ok;i++)for(int j=i+1;j<int(L.size())&&!ok;j++){
   if(!(L[i].points&L[j].points))ok=colour(p,i,j);
  }
  if(!ok){cerr<<"COLOUR_FAIL base "<<id<<" T "<<t;for(Line l:L)cerr<<' '<<l.points;cerr<<'\n';}
  assert(ok);++total;++bynt[k];
 }
 void cliques(U allowed,int need,M pairs,int k){
  if(!need){witness(pairs,k);return;}
  while(pct(allowed)>=need){
   int j=ix(allowed);allowed&=allowed-1;selected[t-need]=j;
   assert(!(pairs&tri[j].pairs));
   cliques(allowed&adj[j],need-1,pairs|tri[j].pairs,k+!istrans(tri[j]));
  }
 }
 void combinations_tr(unsigned from,int need,M p,int k){
  if(!need){++total;++bynt[k];return;}
  for(unsigned j=from;j+need<=tr.size();j++)if(!(tr[j].pairs&p))combinations_tr(j+1,need-1,p|tr[j].pairs,k);
 }
 void combinations_nt(unsigned from,int k,M p){
  combinations_tr(0,t-k,p,k);
  if(k<t)for(unsigned j=from;j<nt.size();j++)if(!(nt[j].pairs&p))combinations_nt(j+1,k+1,p|nt[j].pairs);
 }
 void run(bool paint){
  for(Line q:base){assert(!(basepair&q.pairs));basepair|=q.pairs;}
  for(Line e:triplets)if(!(basepair&e.pairs)){tri.push_back(e);(istrans(e)?tr:nt).push_back(e);}
  if(paint){
   assert(tri.size()<64);adj.assign(tri.size(),0);
   for(unsigned i=0;i<tri.size();i++)for(unsigned j=i+1;j<tri.size();j++)if(!(tri[i].pairs&tri[j].pairs))adj[i]|=U(1)<<j;
   cliques((U(1)<<tri.size())-1,t,basepair,0);assert(total==tries);
  }else combinations_nt(0,0,basepair);
 }
};
int main(int argc,char **argv){
 assert(argc==6);setup();ifstream in(argv[1]);assert(in.good());
 int t=stoi(argv[2]),lo=stoi(argv[3]),hi=stoi(argv[4]);string mode=argv[5];
 assert(t>=0&&t<=9&&lo>=0&&lo<hi&&hi<=248&& (mode=="paint"||mode=="count"));
 int id,u,q[5],seen=0;long long rows=0;
 while(in>>id>>u>>q[0]>>q[1]>>q[2]>>q[3]>>q[4]){
  assert(id==seen++&&u>=3&&u<=5);if(id<lo||id>=hi)continue;
  Case c{};c.t=t;c.u=u;c.id=id;c.base={mk(8207),mk(8432)};
  for(int m:q){assert(pct(m)==4&&(m>>Y)==0);c.base.push_back(mk(m));}
  c.run(mode=="paint");rows+=c.total;
  cout<<c.id<<' '<<c.u<<' '<<c.total;for(long long n:c.bynt)cout<<' '<<n;cout<<'\n';
 }
 assert(seen==248);
 cerr<<mode<<" T="<<t<<" ["<<lo<<","<<hi<<") total="<<rows<<'\n';
}

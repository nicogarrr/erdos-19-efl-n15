// Q2/z1 exact replay for both orientations, C++17. Assertions must remain active.
// Usage: ./q2-replay q2-bases.tsv T first_base exclusive_end_base [count|paint] [secant|disjoint]
// Modes use different enumeration: paint = triple compatibility cliques;
// count = partition by transversality, recursively testing occupied pairs.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <iomanip>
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
array<array<int,N>,N> eno;
array<int,P> ea,ebv;
vector<Line> triplets;
int pct(U u) {return __builtin_popcountll(u);}
int ix(U u) {assert(u); return __builtin_ctzll(u);}
int cix(M a){U lo=U(a);return lo?ix(lo):64+ix(U(a>>64));}
int cpct(M a){return pct(U(a))+pct(U(a>>64));}
Line mk(int m){M p=0; for(int i=0;i<N;i++)if(m>>i&1)for(int j=i+1;j<N;j++)if(m>>j&1)p|=eb[i][j];return {m,p};}
void setup(){
 int k=0; for(int a=0;a<N;a++)for(int b=a+1;b<N;b++){
  eno[a][b]=k; eb[a][b]=M(1)<<k; edges[k]=mk((1<<a)|(1<<b)); ea[k]=a;ebv[k]=b;k++;
 }
 assert(k==P);
 for(int a=0;a<Y;a++)for(int b=a+1;b<Y;b++)for(int c=b+1;c<Y;c++)triplets.push_back(mk((1<<a)|(1<<b)|(1<<c)));
}
int pa=15,pb=240,pu=7936,px=8192;
bool istrans(Line t){return (t.points&pa)&&(t.points&pb)&&(t.points&pu);}
struct Case {
 int t,u,id,keep; vector<Line> base,tri,tr,nt;
 vector<M> adj; M basepair=0; array<int,18> selected{};
 long long total=0,worst=0,pairnodes=0,tries=0; array<long long,18> bynt{};
 array<int,N> occ{};
 array<int,N> yf{};
 array<int,P> edge_colour{};
 array<int,22> lc{}; vector<Line> L;
 struct State {array<uint16_t,N> used; array<uint8_t,P> ec; array<uint8_t,22> ll;};
 array<array<long long,18>,18> hist{};
 array<long long,18> inherited{}, fallback{};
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
 bool colour(M pairs,const array<int,22>& share){
  occ.fill(0); int next=0;
  for(int i=0;i<int(L.size());i++){
   int col=share[i]>=0?lc[share[i]]:next++; lc[i]=col; assert(col<15);
   for(int m=L[i].points;m;m&=m-1)occ[ix(m)]|=1<<col;
  }
  auto initial=occ; array<int,14> order{};iota(order.begin(),order.end(),0);
  stable_sort(order.begin(),order.end(),[&](int a,int b){return pct(occ[a])>pct(occ[b]);});
  // Try the deterministic Hall matching first; only rotate the vertex order if needed.
  for(int step=0;step<14;step++){
   occ=initial; yf.fill(-1); bool ok=true;
   for(int i=0;i<14;i++){int seen=0; if(!aug(order[(i+step)%14],seen)){ok=false;break;}}
   if(!ok)continue;
   for(int c=0;c<15;c++)if(yf[c]>=0){occ[yf[c]]|=1<<c;occ[Y]|=1<<c;}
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
 bool merge(M p,int from,int need,int used,array<int,22>& share){
  if(!need)return colour(p,share);
  for(int i=from;i<int(L.size());i++)if(!(used>>i&1))for(int j=i+1;j<int(L.size());j++){
   if((used>>j&1)||(L[i].points&L[j].points))continue;
   share[j]=i;
   if(merge(p,i+1,need-1,used|(1<<i)|(1<<j),share))return true;
   share[j]=-1;
  }
  return false;
 }
 State fresh(M p,int level){
  L=base; for(int i=0;i<level;i++)L.push_back(tri[selected[i]]);
  array<int,22> share;share.fill(-1);
  bool ok=merge(p,2,max(0,int(L.size())-15),0,share);
  if(!ok){cerr<<"COLOUR_FAIL base "<<id<<" at depth "<<level;for(Line l:L)cerr<<' '<<l.points;cerr<<'\n';}
  assert(ok); ++fallback[level];
  State s{};
  for(int i=0;i<N;i++)s.used[i]=occ[i];
  for(int k=0;k<P;k++)if(!(edges[k].pairs&p))s.ec[k]=edge_colour[k];
  for(unsigned i=0;i<L.size();i++)s.ll[i]=lc[i];
  return s;
 }
 bool local(State &s,Line triangle,int level,M prior){
  int x=ix(triangle.points),z=ix(triangle.points^(1<<x)),y=ix(triangle.points^(1<<x)^(1<<z));
  auto rm=[&](int a,int b){
   const int k=eno[a][b],c=s.ec[k]; assert(c<15);
   const int bit=1<<c;assert((s.used[a]&bit)&&(s.used[b]&bit));
   s.used[a]^=bit;s.used[b]^=bit;s.ec[k]=255;
  };
  rm(x,z);rm(x,y);rm(z,y);
  int options=ALLC&~(s.used[x]|s.used[z]|s.used[y]);
  if(!options){
   // Try a single proper recoloring of a genuine pair before fresh search.
   const int a=s.used[x], b=s.used[z], d=s.used[y];
   int once=(a^b^d)&~(a&b&d);
   M blocked=prior|triangle.pairs;
   while(once){
    int c=ix(once),bit=1<<c;once^=bit;
    int p=(a&bit)?x:(b&bit)?z:y;
    for(int w=0;w<N;w++)if(w!=p){
     int l=min(p,w),h=max(p,w); if(eb[l][h]&blocked)continue;
     int i=eno[l][h];if(s.ec[i]!=c)continue;
     assert(s.used[p]&bit);assert(s.used[w]&bit);
     int free=ALLC&~(s.used[p]|s.used[w]);
     if(free){
      int nc=ix(free),newbit=1<<nc;
      s.used[p]=(s.used[p]^bit)|newbit; s.used[w]=(s.used[w]^bit)|newbit;
      s.ec[i]=uint8_t(nc); options=bit;
     }
     break; // the old proper colour occurs at p on at most one genuine pair
    }
    if(options)break;
   }
  }
  if(!options)return false;
  const int c=ix(options),bit=1<<c;
  assert(!(bit&(s.used[x]|s.used[z]|s.used[y])));
  s.used[x]|=bit;s.used[z]|=bit;s.used[y]|=bit;
  s.ll[base.size()+level-1]=uint8_t(c);
  return true;
 }
 void verify_state(const State &s,M p,int depth){
  L=base;for(int i=0;i<depth;i++)L.push_back(tri[selected[i]]);
  for(unsigned i=0;i<L.size();i++)lc[i]=s.ll[i];
  for(int k=0;k<P;k++)if(!(edges[k].pairs&p))edge_colour[k]=s.ec[k];
  verify(p);
 }
 bool colour_bound(M left,int need){
  if(need<=1)return left!=0;
  int colours=0;
  while(left){
   if(++colours>=need)return true;
   M same=left;
   while(same){
    int j=cix(same); const M b=M(1)<<j;
    left^=b; same=(same^b)&~adj[j];
   }
  }
  return false;
 }
 void cliques_all(M allowed,int depth,M p,int k,const State &s){
  if(depth>=keep){
   auto prev=hist[depth][k]++;
   // A sparse full spot check in addition to the inductive local validation.
   if((prev&65535)==0)verify_state(s,p,depth);
  }
  if(depth==t)return;
  if(keep-depth>=4&&!colour_bound(allowed,keep-depth))return;
  while(cpct(allowed)>=max(1,keep-depth)){
   int j=cix(allowed);allowed&=allowed-1;selected[depth]=j;
   const Line g=tri[j]; assert(!(p&g.pairs));
   M tail=allowed&adj[j];
   if(cpct(tail)<max(0,keep-depth-1))continue;
   State child=s;
   if(local(child,g,depth+1,p))++inherited[depth+1]; else child=fresh(p|g.pairs,depth+1);
   cliques_all(tail,depth+1,p|g.pairs,k+!istrans(g),child);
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
   assert(tri.size()<128);adj.assign(tri.size(),0);
   for(unsigned i=0;i<tri.size();i++)for(unsigned j=i+1;j<tri.size();j++)if(!(tri[i].pairs&tri[j].pairs))adj[i]|=M(1)<<j;
   const auto s=fresh(basepair,0);cliques_all((M(1)<<tri.size())-1,0,basepair,0,s);
  }else combinations_nt(0,0,basepair);
 }
};
int main(int argc,char **argv){
 assert(argc==8);setup();ifstream in(argv[1]);assert(in.good());
 int t=stoi(argv[2]),lo=stoi(argv[3]),hi=stoi(argv[4]);string mode=argv[5],orientation=argv[6]; assert(orientation=="secant"||orientation=="disjoint");
 if(orientation=="disjoint"){pa=31;pb=992;pu=15360;px=0;}
 int keep=stoi(argv[7]); assert(0<=keep&&keep<=t);
 assert(t>=0&&t<=17&&lo>=0&&lo<hi&& (mode=="paint"||mode=="count"));
 int id,u,q[2],seen=0;long long rows=0;
 while(in>>id>>u>>q[0]>>q[1]){
  assert(id==seen++&&u>=0&&u<=2);if(id<lo||id>=hi)continue;
  Case c{};c.t=t;c.keep=keep;c.u=u;c.id=id;c.base={mk(pa|px),mk(pb|px)};
  for(int m:q){assert(pct(m)==4&&(m>>Y)==0);c.base.push_back(mk(m));}
  c.run(mode=="paint");rows+=c.total;
  if(mode=="paint")for(int depth=keep;depth<=t;depth++){
   cout<<depth<<' '<<c.id<<' '<<c.u<<' '<<accumulate(c.hist[depth].begin(),c.hist[depth].end(),0LL);
   for(long long n:c.hist[depth])cout<<' '<<n;
   cout<<'\n';
  }else{cout<<c.id<<' '<<c.u<<' '<<c.total;for(long long n:c.bynt)cout<<' '<<n;cout<<'\n';}
  if(mode=="paint"){
   long long a=accumulate(c.inherited.begin(),c.inherited.end(),0LL),b=accumulate(c.fallback.begin(),c.fallback.end(),0LL);
   rows+=a+b; if((id+1)%16==0)cerr<<"done base "<<id<<" incremental="<<a<<" fresh="<<b<<'\n';
  }
 }
 assert(hi<=seen);
 cerr<<mode<<" T="<<t<<" ["<<lo<<","<<hi<<") total="<<rows<<'\n';
}

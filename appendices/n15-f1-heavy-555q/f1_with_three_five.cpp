#include <unordered_set>
#include <unordered_map>
#include <algorithm>
#include <array>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <fstream>
#include <numeric>
#include <random>
#include <vector>
using namespace std;
using U=uint64_t;
int pc(int a){return __builtin_popcount((unsigned)a);}int lo(int a){return __builtin_ctz((unsigned)a);}
int low64(U a){return __builtin_ctzll(a);}
using Ar=array<int,10>;
struct Variant{vector<int> c;Ar pick;};
struct Group{U mask;int uncovered;};
struct Third{U mask;int uncovered;};

U pack(const Ar& p){U m=0;for(int x=0;x<10;x++)m|=U(p[x])<<(4*x);return m;}
int get(U p,int x){return (p>>(4*x))&15;}
U comp(U a,U b){U p=0;for(int x=0;x<10;x++)p|=U(get(a,get(b,x)))<<(4*x);return p;}
U inv(U a){U p=0;for(int x=0;x<10;x++)p|=U(x)<<(4*get(a,x));return p;}
struct Cut {int X,small,slack;};
struct Table {vector<U> bad;};
int main(int argc,char** argv){
 const int Q=argc>1?atoi(argv[1]):2,final=argc>2?atoi(argv[2]):4919,start=argc>3?atoi(argv[3]):0;
 if(Q<2||Q>5||start<0||final>4919||final<start)return 2;
 ifstream autfile(argc>4?argv[4]:"f1_exterior_automorphisms.txt");int an,n;
 if(!(cin>>n)||n!=4919||!(autfile>>an)||an!=n)return 2;
 long long pairs=0,orbits=0,left=0;int processed=0;
 for(int idx=0;idx<final;idx++){
  int e,k;if(!(cin>>e>>k)||e<1||e>45||k<1)return 2;
  vector<int> line(e);for(auto &m:line)cin>>m;
  vector<Variant> V(k);for(auto &v:V){v.c.resize(e);for(auto &c:v.c)cin>>c;for(auto &p:v.pick)cin>>p;}
  int na;if(!(autfile>>na)||na<0||na>10)return 2;
  vector<Ar> ap(na);for(auto &p:ap){int used=0;for(auto &x:p){if(!(autfile>>x)||x<0||x>=10||(used>>x&1))return 2;used|=1<<x;}}
  if(idx<start)continue;
  processed++;
  if(e<15+Q)continue;
  auto generate=[&](int c){vector<Group> G;
   auto rec=[&](auto&& me,int next,int free,U m,int l)->void{
    if(!l){G.push_back({m,free});return;}
    if(pc(free)<2*l)return;
    for(int i=next;i<=e-l;i++)if((free&line[i])==line[i])me(me,i+1,free^line[i],m|(U(1)<<i),l-1);
   };
   rec(rec,0,1023,0,c);return G;
  };
  auto F=generate(5),G=Q==5?F:generate(Q);
  const int nf=F.size(),ng=G.size();if(nf<3||ng<1)continue;
  vector<int> line_ix(1024,-1);unordered_map<U,int> full_ix;
  for(int i=0;i<e;i++)line_ix[line[i]]=i;
  for(int j=0;j<nf;j++)full_ix[F[j].mask]=j;
  vector<vector<int>> images;vector<U> point_generators;
  const U identity=pack({0,1,2,3,4,5,6,7,8,9});
  for(auto &p:ap){
   vector<int> mapl(e),mapg(nf);
   for(int i=0;i<e;i++){int im=0;for(int z=line[i];z;z&=z-1)im|=1<<p[lo(z)];if(line_ix[im]<0)return 2;mapl[i]=line_ix[im];}
   for(int j=0;j<nf;j++){
    U im=0;for(U z=F[j].mask;z;z&=z-1)im|=U(1)<<mapl[low64(z)];auto it=full_ix.find(im);if(it==full_ix.end())return 2;mapg[j]=it->second;
   }
   images.push_back(move(mapg));point_generators.push_back(pack(p));
  }
  int words=(ng+63)/64,nw=(k+63)/64,fw=(nf+63)/64;
  vector<Table> T(k);vector<vector<U>> fpass(nf,vector<U>(nw)),badmark(e,vector<U>(words));
  vector<U> keep(words,~U(0)), fkeep(fw,~U(0));if(ng%64)keep.back()=(U(1)<<(ng%64))-1;if(nf%64)fkeep.back()=(U(1)<<(nf%64))-1;
  vector<vector<U>> fmark(e,vector<U>(fw));
  for(int j=0;j<nf;j++)for(U z=F[j].mask;z;z&=z-1)fmark[low64(z)][j>>6]|=U(1)<<(j&63);
  for(int j=0;j<ng;j++)for(U z=G[j].mask;z;z&=z-1)badmark[low64(z)][j>>6]|=U(1)<<(j&63);
  for(int vi=0;vi<k;vi++){
   auto &v=V[vi];T[vi].bad=keep;
   auto distinct=[&](U m)->int {int f=0;for(U z=m;z;z&=z-1){int c=v.c[low64(z)],b=1<<c;if(f&b)return -1;f|=b;}return f;};
   for(int j=0;j<nf;j++)if(distinct(F[j].mask)>=0)fpass[j][vi>>6]|=U(1)<<(vi&63);
   int support[14]={};for(int x=0;x<10;x++)for(int z=v.pick[x];z;z&=z-1)support[lo(z)]|=1<<x;
   // Only T subset of U with t>=4 can need an explicit q=1 cut test.
   int colours_at[1024]={};
   for(int x=1;x<1024;x++)colours_at[x]=colours_at[x&(x-1)]|v.pick[lo(x)];
   unordered_map<int,bool> cache;

   for(int j=0;j<ng;j++){
    int f=distinct(G[j].mask);if(f<0)continue;int Ux=G[j].uncovered,key=(Ux<<14)|f;
    auto hit=cache.find(key);
    if(hit==cache.end()){
     int chosen[10]={};
     auto dfs=[&](auto&& me,int free,int used)->bool{
      if(!free){
       for(int T=Ux;T;T=(T-1)&Ux)if(pc(T)>=4){
        if(pc(colours_at[T])>=pc(T)+1+pc(T))continue;
        int seen=0;for(int z=T;z;z&=z-1){int x=lo(z);seen|=v.pick[x]&~chosen[x];}
        if(pc(seen)<=pc(T))return false;
       }
       return true;
      }
      int x=lo(free);for(int z=v.pick[x]&~(f|used);z;z&=z-1){int b=z&-z;chosen[x]=b;if(me(me,free&(free-1),used|b))return true;}
      return false;
     };
     hit=cache.emplace(key,dfs(dfs,Ux,0)).first;
    }
    if(hit->second)T[vi].bad[j>>6]^=U(1)<<(j&63);
   }
  }
  vector<bool> done(nf*nf,false);vector<U> transport; if(!images.empty())transport.resize(nf*nf);vector<int> fifo;
  vector<int> lw(words);vector<U> live(words),base(words);
  long long before=left;
  for(int a=0;a<nf;a++)for(int b=0;b<a;b++){
   if(F[a].mask&F[b].mask)continue;
   pairs++;int ni=a*nf+b;if(done[ni])continue;
   orbits++;done[ni]=true;fifo.assign(1,ni);
   if(!images.empty())transport[ni]=identity;
   unordered_set<U> stab;
   for(size_t p=0;p<fifo.size();p++){
    int x=fifo[p]/nf,y=fifo[p]%nf;
    for(int j=0;j<(int)images.size();j++){
     auto &M=images[j];int u=M[x],v=M[y];if(u<v)swap(u,v);int im=u*nf+v;
     if(!done[im]){done[im]=true;fifo.push_back(im);transport[im]=comp(point_generators[j],transport[fifo[p]]);}
     else if(stab.size()<8){
      U s=comp(inv(transport[im]),comp(point_generators[j],transport[fifo[p]]));if(s!=identity)stab.insert(s);
     }
    }
   }
   vector<vector<int>> stmap;
   for(U p:stab){
    vector<int> mapl(e),mapg(nf);
    for(int i=0;i<e;i++){int im=0;for(int z=line[i];z;z&=z-1)im|=1<<get(p,lo(z));if(line_ix[im]<0)return 2;mapl[i]=line_ix[im];}
    for(int j=0;j<nf;j++){
     U im=0;for(U z=F[j].mask;z;z&=z-1)im|=U(1)<<mapl[low64(z)];auto it=full_ix.find(im);if(it==full_ix.end())return 2;mapg[j]=it->second;
    }
    if(!((mapg[a]==a&&mapg[b]==b)||(mapg[a]==b&&mapg[b]==a)))return 2;
    stmap.push_back(move(mapg));
   }
   vector<bool> seen(nf,false);vector<int> trip;
   U both=F[a].mask|F[b].mask;
   for(int w=0;w<words;w++){U t=keep[w];for(U m=both;m;m&=m-1)t&=~badmark[low64(m)][w];base[w]=t;}
   for(int w0=0;w0<fw;w0++){
    U thirds=fkeep[w0];for(U m=both;m;m&=m-1)thirds&=~fmark[low64(m)][w0];
    for(U z=thirds;z;z&=z-1){
     int d=w0*64+low64(z),live_count=0;if(seen[d])continue;
     if(!stmap.empty()){
      seen[d]=true;trip.assign(1,d);
      for(size_t p=0;p<trip.size();p++)for(auto &M:stmap){int im=M[trip[p]];if(!seen[im]){seen[im]=true;trip.push_back(im);}}
     }
     U third=F[d].mask;
     int first=Q==5?d>>6:0;
     for(int w=first;w<words;w++){
      U t=base[w];for(U m=third;m;m&=m-1)t&=~badmark[low64(m)][w];
      if(Q==5&&w==first)t&=~U(0)<<(d&63);
      live[w]=t;if(t)lw[live_count++]=w;
     }
     for(int i=0;i<nw&&live_count;i++)for(U fl=fpass[a][i]&fpass[b][i]&fpass[d][i];fl&&live_count;fl&=fl-1){
      auto &bad=T[i*64+low64(fl)].bad;int m=0;
      for(int tt=0;tt<live_count;tt++){int w=lw[tt];live[w]&=bad[w];if(live[w])lw[m++]=w;}live_count=m;
     }
     for(int t=0;t<live_count;t++)for(U fl=live[lw[t]];fl;fl&=fl-1){
      left++;if(left<=1000000){int j=lw[t]*64+low64(fl);cerr<<"FAIL "<<idx<<" "<<F[a].mask<<" "<<F[b].mask<<" "<<F[d].mask<<" "<<G[j].mask<<"\n";}
     }
    }
   }

  }
  if(idx<20||idx%200==0)cerr<<"CORE "<<idx<<" gap "<<left-before<<"\n";
 }
 cout<<"TOTAL CORES "<<processed<<" PAIRS "<<pairs<<" ORBITS "<<orbits<<" FAILURES "<<left<<"\n";
 if(processed!=final-start)return 2;
 return left!=0;
}

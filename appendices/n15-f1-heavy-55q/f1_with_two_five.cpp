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
  if(e<10+Q)continue;
  auto generate=[&](int c){vector<Group> G;
   auto rec=[&](auto&& me,int next,int free,U m,int l)->void{
    if(!l){G.push_back({m,free});return;}
    if(pc(free)<2*l)return;
    for(int i=next;i<=e-l;i++)if((free&line[i])==line[i])me(me,i+1,free^line[i],m|(U(1)<<i),l-1);
   };
   rec(rec,0,1023,0,c);return G;
  };
  auto F=generate(5),G=Q==5?F:generate(Q);
  const int nf=F.size(),ng=G.size();if(nf<2||ng<1)continue;
  vector<int> line_ix(1024,-1);unordered_map<U,int> full_ix;
  for(int i=0;i<e;i++)line_ix[line[i]]=i;
  for(int j=0;j<nf;j++)full_ix[F[j].mask]=j;
  vector<vector<int>> images;
  for(auto &p:ap){
   vector<int> mapl(e),mapg(nf);
   for(int i=0;i<e;i++){int im=0;for(int z=line[i];z;z&=z-1)im|=1<<p[lo(z)];if(line_ix[im]<0)return 2;mapl[i]=line_ix[im];}
   for(int j=0;j<nf;j++){
    U im=0;for(U z=F[j].mask;z;z&=z-1)im|=U(1)<<mapl[low64(z)];auto it=full_ix.find(im);if(it==full_ix.end())return 2;mapg[j]=it->second;
   }
   images.push_back(move(mapg));
  }
  int words=(ng+63)/64,nw=(k+63)/64;
  vector<Table> T(k);vector<vector<U>> fpass(nf,vector<U>(nw)),badmark(e,vector<U>(words));
  vector<U> keep(words,~U(0));if(ng%64)keep.back()=(U(1)<<(ng%64))-1;
  for(int j=0;j<ng;j++)for(U z=G[j].mask;z;z&=z-1)badmark[low64(z)][j>>6]|=U(1)<<(j&63);
  for(int vi=0;vi<k;vi++){
   auto &v=V[vi];T[vi].bad=keep;
   auto distinct=[&](U m)->int {int f=0;for(U z=m;z;z&=z-1){int c=v.c[low64(z)],b=1<<c;if(f&b)return -1;f|=b;}return f;};
   for(int j=0;j<nf;j++)if(distinct(F[j].mask)>=0)fpass[j][vi>>6]|=U(1)<<(vi&63);
   int support[14]={};for(int x=0;x<10;x++)for(int z=v.pick[x];z;z&=z-1)support[lo(z)]|=1<<x;
   vector<Cut> cuts;
   if(Q<5)for(int X=0;X<1024;X++)if(4<=pc(X)&&pc(X)<=9){
    int small=0,total=0;
    for(int c=0;c<14;c++){
     int d=pc(support[c]&X);if(d<=2&&d>0)small|=1<<c;total+=min(2,d);
    }
    int slack=total-2*pc(X)-2;
    if(slack<min(10-2*Q,pc(X)))cuts.push_back({X,small,slack});
   }
   unordered_map<int,bool> cache;
   array<vector<Cut>,1024> byU;array<bool,1024> hasU{};
   for(int j=0;j<ng;j++){
    int f=distinct(G[j].mask);if(f<0)continue;int Ux=G[j].uncovered,key=(Ux<<14)|f;
    auto hit=cache.find(key);
    if(hit==cache.end()){
     if(!hasU[Ux]){for(auto z:cuts)if(pc(Ux&z.X)>z.slack)byU[Ux].push_back(z);hasU[Ux]=true;}
     const auto &must=byU[Ux];
     int chosen[10]={};
     auto dfs=[&](auto&& me,int free,int used)->bool{
      if(!free){
       for(auto z:must){int loss=0;for(int p=Ux&z.X;p;p&=p-1)loss+=(chosen[lo(p)]&z.small)!=0;if(loss>z.slack)return false;}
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
  vector<bool> done(nf*nf,false);vector<int> fifo;
  vector<int> lw(words);vector<U> live(words);
  long long before=left;
  for(int a=0;a<nf;a++)for(int b=0;b<a;b++){
   if(F[a].mask&F[b].mask)continue;
   pairs++;int ni=a*nf+b;if(done[ni])continue;
   orbits++;done[ni]=true;fifo.assign(1,ni);
   for(size_t p=0;p<fifo.size();p++){
    int x=fifo[p]/nf,y=fifo[p]%nf;
    for(auto &M:images){int u=M[x],v=M[y];if(u<v)swap(u,v);int im=u*nf+v;if(!done[im]){done[im]=true;fifo.push_back(im);}}
   }
   int live_count=0;
   U both=F[a].mask|F[b].mask;
   for(int w=0;w<words;w++){
    U z=keep[w];for(U m=both;m;m&=m-1)z&=~badmark[low64(m)][w];live[w]=z;if(z)lw[live_count++]=w;
   }
   for(int i=0;i<nw&&live_count;i++)for(U z=fpass[a][i]&fpass[b][i];z&&live_count;z&=z-1){
    auto &bad=T[i*64+low64(z)].bad;int m=0;
    for(int t=0;t<live_count;t++){int w=lw[t];live[w]&=bad[w];if(live[w])lw[m++]=w;}live_count=m;
   }
   for(int t=0;t<live_count;t++)for(U z=live[lw[t]];z;z&=z-1){
    left++;if(left<=1000000){int j=lw[t]*64+low64(z);cerr<<"FAIL "<<idx<<" "<<F[a].mask<<" "<<F[b].mask<<" "<<G[j].mask<<"\n";}
   }
  }
  if(idx<20||idx%200==0)cerr<<"CORE "<<idx<<" gap "<<left-before<<"\n";
 }
 cout<<"TOTAL CORES "<<processed<<" PAIRS "<<pairs<<" ORBITS "<<orbits<<" FAILURES "<<left<<"\n";
 if(processed!=final-start)return 2;
 return left!=0;
}

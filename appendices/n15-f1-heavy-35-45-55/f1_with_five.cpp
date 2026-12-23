#include <algorithm>
#include <array>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <fstream>
#include <unordered_map>
#include <numeric>
#include <random>
#include <vector>
using namespace std;
using U=uint64_t;
int pc(int a){return __builtin_popcount((unsigned)a);}int lo(int a){return __builtin_ctz((unsigned)a);}
int low64(U a){return __builtin_ctzll(a);}
using Ar=array<int,10>;
struct Variant{vector<int> c;Ar pick;};
struct Group{U marks;int uncovered;};
int main(int argc,char**argv){
 const int R=5,Q=argc>1?atoi(argv[1]):3,limit=argc>2?atoi(argv[2]):4919,start=argc>3?atoi(argv[3]):0;
 const int heavy=Q+R;
 if(start<0||limit>4919||limit<start||Q<3||R<Q) return 3;
 int L,k,total; if(!(cin>>total)||total!=4919)return 2;
 ifstream autfile(argc>4?argv[4]:"f1_exterior_automorphisms.txt");int atot; if(!(autfile>>atot)||atot!=total)return 2;
 int processed=0;long long tests=0,left=0,orbits=0;
 for(int ix=0;cin>>L>>k;ix++){
  if(ix>=limit)break;
  vector<int> lines(L), eligible;for(int j=0;j<L;j++){cin>>lines[j];if(pc(lines[j])<=3)eligible.push_back(j);}
  vector<Variant> V(k);
  for(auto &v:V){v.c.resize(L);for(auto &c:v.c)cin>>c;for(auto &x:v.pick)cin>>x;}
  int na;if(!(autfile>>na)||na<0||na>10)return 2;
  vector<Ar> ap(na);for(auto &p:ap){int used=0;for(auto &x:p){if(!(autfile>>x)||x<0||x>=10||(used>>x&1))return 2;used|=1<<x;}}
  if(ix<start)continue;
  processed++;int E=eligible.size();
  if(E<heavy)continue;
  vector<Group> G;
  auto gen=[&](int k){
   auto rec=[&](auto&& self,int next,int avail,U marks,int needed)->void {
    if(!needed){G.push_back({marks,avail});return;}
    if(pc(avail)<2*needed)return;
    for(int a=next;a<=E-needed;a++){
     int line=lines[eligible[a]];if((line&avail)!=line)continue;
     self(self,a+1,avail^line,marks|(U(1)<<a),needed-1);
    }
   };
   rec(rec,0,1023,0,k);
  };
  gen(Q);const int n2=G.size();if(R!=Q)gen(R);
  const int nG=G.size();
  if(n2==0||(R!=Q&&n2==nG))continue;
  vector<int> lineIx(1024,-1);unordered_map<U,int> groupIx;
  for(int i=0;i<E;i++)lineIx[lines[eligible[i]]]=i;
  for(int g=0;g<nG;g++)groupIx[G[g].marks]=g;
  vector<vector<int>> gmaps;
  for(auto &p:ap){
   vector<int> lmap(E),gmap(nG);for(int i=0;i<E;i++){int im=0;for(int z=lines[eligible[i]];z;z&=z-1)im|=1<<p[lo(z)];lmap[i]=lineIx[im];if(lmap[i]<0)return 2;}
   for(int g=0;g<nG;g++){U image=0;for(U z=G[g].marks;z;z&=z-1)image|=U(1)<<lmap[low64(z)];auto it=groupIx.find(image);if(it==groupIx.end())return 2;gmap[g]=it->second;}
   gmaps.push_back(move(gmap));
  }
  vector<bool> done(nG*nG,false);vector<int> fifo;
  // For genuine columns U of one row and a choice of distinct removed
  // colours, test Hall for all three singleton demands with one full row.
  int words=(k+63)/64;
  vector<vector<U>> pass(nG,vector<U>(words));
  for(int vi=0;vi<k;vi++){
   auto &v=V[vi];int support[14]={};
   for(int x=0;x<10;x++)for(int c=v.pick[x];c;c&=c-1)support[lo(c)]|=1<<x;
   vector<pair<int,int>> cuts;
   for(int X=0;X<1024;X++)if(4<=pc(X)&&pc(X)<=6){
    int d=0;for(int c=0;c<14;c++)if(pc(support[c])==4&&(support[c]&X)==support[c])d|=1<<c;
    if(pc(d)>pc(X)-3)cuts.push_back({X,d});
   }
   unordered_map<int,bool> cache;
   for(int g=0;g<nG;g++){
    int forbidden=0;bool distinct=true;
    for(U z=G[g].marks;z;z&=z-1){int b=1<<v.c[eligible[low64(z)]];if(forbidden&b){distinct=false;break;}forbidden|=b;}
    if(!distinct)continue;
    int Ux=G[g].uncovered;
    int key=(Ux<<14)|forbidden;
    auto hit=cache.find(key);
    if(hit==cache.end()){
     vector<pair<int,int>> must;
     for(auto [X,d]:cuts){int s=pc(X&Ux);int deficit=pc(d)-2*pc(X)+s+3;if(deficit>0)must.push_back({d,deficit});}
     auto dfs=[&](auto&& self,int slots,int used)->bool{
      if(!slots){for(auto [d,n]:must)if(pc(used&d)<n)return false;return true;}
      int col=lo(slots);for(int u=v.pick[col]&~(used|forbidden);u;u&=u-1)if(self(self,slots&(slots-1),used|(u&-u)))return true;
      return false;
     };
     hit=cache.emplace(key,dfs(dfs,Ux,0)).first;
    }
    if(hit->second)pass[g][vi>>6]|=U(1)<<(vi&63);
   }
  }
  auto pre_orbits=orbits;
  for(int a=(R==Q?0:n2);a<nG;a++)for(int b=0;b<(R==Q?a:n2);b++){
   if(G[a].marks&G[b].marks)continue;
   tests++;
   int ixab=a*nG+b;
   if(done[ixab])continue;
   orbits++;
   done[ixab]=true;fifo.assign(1,ixab);
   for(size_t j=0;j<fifo.size();j++){
    int ga=fifo[j]/nG,gb=fifo[j]%nG;
    for(auto &p:gmaps){int aa=p[ga],bb=p[gb];if(aa<bb)swap(aa,bb);int ni=aa*nG+bb;if(!done[ni]){done[ni]=true;fifo.push_back(ni);}}
   }
   bool yes=false;for(int j=0;j<words;j++)if(pass[a][j]&pass[b][j]){yes=true;break;}
   if(yes)continue;
   left++;
   if(left<=200000){auto g=G[a],h=G[b];cerr<<"FAIL "<<ix<<" "<<g.marks<<" "<<h.marks<<" (eligible order)\n";}

  }
 
  if(ix<50||ix%100==0)cerr<<"CORE "<<ix<<" orbits "<<orbits-pre_orbits<<" failures "<<left<<"\n";
 }
 cout<<"TOTAL CORES "<<processed<<" TESTS "<<tests<<" ORBITS "<<orbits<<" FAILURES "<<left<<"\n";
 if(processed!=limit-start)return 2;
 return left!=0;
}

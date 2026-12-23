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
mt19937 rng(32019);
// Saturate the current maximum-degree colours, then saturate all columns.
bool factor(Ar avail, vector<Ar>& rows) {
 for(int r=5;r>0;r--) {
  int tx[14]={}, xm[10], cm[14], seenx=0, seenc=0;
  fill(xm,xm+10,-1);fill(cm,cm+14,-1);
  for(int x=0;x<10;x++)for(int t=avail[x];t;t&=t-1)tx[lo(t)]|=1<<x;
  unsigned xo=rng()%10, co=rng()%14;
  auto augc=[&](auto&& fn,int c)->bool{
   for(unsigned i=0;i<10;i++){int x=(i+xo)%10,b=1<<x;if(!(tx[c]&b)||seenx&b)continue;seenx|=b;if(xm[x]<0||fn(fn,xm[x])){xm[x]=c;cm[c]=x;return true;}}
   return false;
  };
  for(int c=0;c<14;c++)if(pc(tx[c])==r){seenx=0;if(!augc(augc,c))return false;}
  auto augx=[&](auto&& fn,int x)->bool{
   for(unsigned i=0;i<14;i++){int c=(i+co)%14,b=1<<c;if(!(avail[x]&b)||seenc&b)continue;seenc|=b;if(cm[c]<0||fn(fn,cm[c])){xm[x]=c;cm[c]=x;return true;}}
   return false;
  };
  for(int x=0;x<10;x++)if(xm[x]<0){seenc=0;if(!augx(augx,x))return false;}
  Ar selected;
  for(int x=0;x<10;x++){int b=1<<xm[x];if(!(avail[x]&b))return false;avail[x]^=b;selected[x]=xm[x];}
  rows.push_back(selected);
 
 }
 return true;
}

#include "f1_two_heavy_adaptive.inc"
struct Triple{int a,b,c;};
struct Table {vector<int> allowed; array<vector<U>,10> bad;};
int main(int argc,char**argv){
 int limit=argc>1?atoi(argv[1]):4919,start=argc>2?atoi(argv[2]):0,reps=argc>3?atoi(argv[3]):2,S=argc>4?atoi(argv[4]):2;
 const int R=argc>6?atoi(argv[6]):3, Q=argc>7?atoi(argv[7]):3; const int heavy=Q+R;
 if(start<0||limit>4919||limit<start||reps<1||Q<3||R<Q||R>5||S<0||S>3) return 3;
 int L,k,total; if(!(cin>>total)||total!=4919)return 2;
 ifstream autfile(argc>5?argv[5]:"f1_exterior_automorphisms.txt");int atot; if(!(autfile>>atot)||atot!=total)return 2;
 int bad=0,processed=0;long long tests=0,left=0,fallback=0,exact_cases=0,orbits=0,skipped=0,triple_total=0;
 array<int,32> map;
 vector<int> masks;for(int m=0;m<32;m++)if(pc(m)==3){map[m]=masks.size();masks.push_back(m);}
 array<array<int,32>,32> select{};
 for(int a=0;a<32;a++)for(int b=0;b<32;b++)for(int x=a;x;x&=x-1)for(int y=b;y;y&=y-1)if(lo(x)!=lo(y))select[a][b]|=1<<map[31^(x&-x)^(y&-y)];
 // Fixed 3-row Hall test on masks restricted to these rows.
 bool good[8][8][8];for(int a=0;a<8;a++)for(int b=0;b<8;b++)for(int c=0;c<8;c++)good[a][b][c]=a&&b&&c&&pc(a|b)>=2&&pc(a|c)>=2&&pc(b|c)>=2&&pc(a|b|c)==3;
 for(int ix=0;cin>>L>>k;ix++){
  if(ix>=limit)break;
  vector<int> lines(L), eligible;for(int j=0;j<L;j++){cin>>lines[j];if(pc(lines[j])<=3)eligible.push_back(j);}
  vector<Variant> V(k);
  for(auto &v:V){v.c.resize(L);for(auto &c:v.c)cin>>c;for(auto &x:v.pick)cin>>x;}
  int na;if(!(autfile>>na)||na<0||na>10)return 2;
  vector<Ar> ap(na);for(auto &p:ap){int used=0;for(auto &x:p){if(!(autfile>>x)||x<0||x>=10||(used>>x&1))return 2;used|=1<<x;}}
  if(ix<start)continue;
  rng.seed(32019u+ix*30971u);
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
  // Three blank requests handle ranges with too few real eligible marks, and certify all smaller S directly.
  vector<Triple> choices;
  for(int a=0;a<E+3;a++)for(int b=a+1;b<E+3;b++)for(int c=b+1;c<E+3;c++)if((a<E)+(b<E)+(c<E)==min(S,E-heavy))choices.push_back({a,b,c});
  int words=(choices.size()+63)/64;
  vector<vector<U>> badmark(E,vector<U>(words));
  for(int i=0;i<(int)choices.size();i++){auto t=choices[i];for(int u:{t.a,t.b,t.c})if(u<E)badmark[u][i>>6]|=U(1)<<(i&63);}
  vector<U> keep(words,~U(0));if(words&&choices.size()%64)keep.back()=(U(1)<<(choices.size()%64))-1;
  vector<Table> T;
  auto extend=[&](int N){
   for(int rep=0;rep<N;rep++)for(auto &v:V){
    vector<Ar> rows;if(!factor(v.pick,rows))abort();
    int sup[5][14]={};auto avail=v.pick;
    for(int r=0;r<5;r++)for(int x=0;x<10;x++){
     int c=rows[r][x],b=1<<c;if(!(avail[x]&b)||sup[r][c])abort();avail[x]^=b;sup[r][c]=1<<x;
    }
    Table t;
    for(auto a:G){int col=0,m=0;bool dist=true;for(U p=a.marks;p;p&=p-1){int c=v.c[eligible[low64(p)]];if(col>>c&1){dist=false;break;}col|=1<<c;}
     if(dist)for(int r=0;r<5;r++){int u=0;for(int z=col;z;z&=z-1)u|=sup[r][lo(z)];if(!(u&a.uncovered))m|=1<<r;}
     t.allowed.push_back(m);
    }
    for(int j=0;j<10;j++){
     int cap[15]={};for(int c=0;c<14;c++){cap[c]=3;for(int z=masks[j];z;z&=z-1)if(sup[lo(z)][c])cap[c]--;}
     cap[14]=3;
     vector<int> marks(E+3,14);for(int i=0;i<E;i++)marks[i]=v.c[eligible[i]];
     vector<int> mr(E+3,7);int m=masks[j];for(int u=0;u<E;u++){int c=v.c[eligible[u]],b=1023^lines[eligible[u]],pos=1;mr[u]=0;for(int z=m;z;z&=z-1,pos<<=1)if(!(sup[lo(z)][c]&b))mr[u]|=pos;}
     auto &vec=t.bad[j];vec.assign(words,0);
     for(int i=0;i<(int)choices.size();i++){auto q=choices[i];if(!good[mr[q.a]][mr[q.b]][mr[q.c]]){
       int a=marks[q.a],b=marks[q.b],c=marks[q.c];
       if(cap[a]<1+(a==b)+(a==c)||cap[b]<1+(b==c)||cap[c]<1)vec[i>>6]|=U(1)<<(i&63);
      }}
    }
    T.push_back(move(t));
   }
  };
  extend(reps);
  bool extra=false;
  vector<int> residual, live_indices(words);
  vector<U> live_words(words);
  auto covered=[&](int a,int b,bool slow)->int{
   const U both=G[a].marks|G[b].marks;
   int forbidden[10],size=0;for(U t=both;t;t&=t-1)forbidden[size++]=low64(t);
   if(size!=heavy)abort();
   int live_count=0;
   for(int w=0;w<words;w++){
    U dead=0;for(int i=0;i<heavy;i++)dead|=badmark[forbidden[i]][w];
    U live=keep[w]&~dead;
    live_words[w]=live;
    if(live)live_indices[live_count++]=w;
   }
   if(!live_count)return -1;
   for(auto &t:T)for(int s=select[t.allowed[a]][t.allowed[b]];s;s&=s-1){
    const auto &bad=t.bad[lo(s)];int k=0;
    for(int i=0;i<live_count;i++){
     int w=live_indices[i];live_words[w]&=bad[w];
     if(live_words[w])live_indices[k++]=w;
    }
    live_count=k;if(!live_count)return -1;
   }
   if(!slow){int w=live_indices[0];return w*64+low64(live_words[w]);}
   residual.clear();
   for(int i=0;i<live_count;i++){int w=live_indices[i];for(U live=live_words[w];live;live&=live-1)residual.push_back(w*64+low64(live));}
   triple_total+=residual.size();
   auto g=G[a],h=G[b];U ga=g.marks,ha=h.marks;
   while(!residual.empty()){
     int i=residual.back();auto t=choices[i];int ss[3]={t.a,t.b,t.c},ns=0;for(int q:ss)ns+=(q<E);int cap[14];const Variant* witness=nullptr;exact_cases++;
     for(auto &v:V)if(exact(v,eligible,ga,g.uncovered,ha,h.uncovered,ns,ss,cap)){witness=&v;break;}
     if(!witness)return i;
     auto &col=witness->c;auto can=[&](Triple tr){
      int a=tr.a<E?col[eligible[tr.a]]:14,b=tr.b<E?col[eligible[tr.b]]:14,c=tr.c<E?col[eligible[tr.c]]:14;
      return (a==14||cap[a]>(a==b)+(a==c))&&(b==14||cap[b]>(b==c))&&(c==14||cap[c]>0);
     };
     if(!can(t))abort();
     size_t q=0;for(auto z:residual)if(!can(choices[z]))residual[q++]=z;residual.resize(q);
   }
   return -1;
  };
  auto pre_exact=exact_cases,pre_orbits=orbits;
  bool thisbad=false;
  for(int a=(R==Q?0:n2);a<nG;a++)for(int b=0;b<(R==Q?a:n2);b++){
   if(G[a].marks&G[b].marks)continue;
   tests++;
   int ixab=a*nG+b;
   if(done[ixab]){skipped++;continue;}orbits++;
   done[ixab]=true;fifo.assign(1,ixab);
   for(size_t j=0;j<fifo.size();j++){
    int ga=fifo[j]/nG,gb=fifo[j]%nG;
    for(auto &p:gmaps){int aa=p[ga],bb=p[gb];if(aa<bb)swap(aa,bb);int ni=aa*nG+bb;if(!done[ni]){done[ni]=true;fifo.push_back(ni);}}
   }
   if(!extra){int c=covered(a,b,false);if(c<0)continue;fallback++;extend(3);extra=true;}
   int c=covered(a,b,true);if(c<0)continue;
   if(!thisbad)bad++;
   thisbad=true;left++;
   if(left<=100000){auto g=G[a],h=G[b];auto t=choices[c];cerr<<"FAIL "<<ix<<" "<<g.marks<<" "<<h.marks<<" singles "<<t.a<<","<<t.b<<","<<t.c<<" (eligible order)"<<"\n";}
  }
 
  if(ix<50||ix%100==0)cerr<<"CORE "<<ix<<" orbits "<<orbits-pre_orbits<<" exact "<<exact_cases-pre_exact<<" failures "<<left<<"\n";
 }
 cout<<"TOTAL CORES "<<processed<<" TESTS "<<tests<<" ORBITS "<<orbits<<" FAILURES "<<left<<" EXACT "<<exact_cases<<" RAW "<<triple_total<<" EXTRA "<<fallback<<"\n";
 if(processed!=limit-start)return 2;
 return left!=0;
}

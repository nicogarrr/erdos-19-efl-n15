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
struct Group{int a,b,uncovered;};
struct Third{U mask;int uncovered;};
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


#include "f1_three_heavy_exact.inc"
struct Table {vector<int> allowed,single; array<vector<U>,32> bad; vector<vector<uint8_t>> response;};
int main(int argc,char**argv){
 int limit=argc>1?atoi(argv[1]):4919,start=argc>2?atoi(argv[2]):0,reps=argc>3?atoi(argv[3]):2;
 const int R=argc>5?atoi(argv[5]):3;
 if(start<0||limit>4919||limit<start||reps<1||R<3||R>4)return 3;
 int L,k,total; if(!(cin>>total)||total!=4919)return 2;
 ifstream autfile(argc>4?argv[4]:"f1_exterior_automorphisms.txt");int atot; if(!(autfile>>atot)||atot!=total)return 2;
 int bad=0,processed=0;long long tests=0,left=0,fallback=0,orbits=0,skipped=0,exact_calls=0,requests=0;
 uint8_t select[32][32][32]={};
 for(int a=0;a<32;a++)for(int b=0;b<32;b++)for(int x=a;x;x&=x-1)for(int y=b&~(x&-x);y;y&=y-1){
  int m=31^(x&-x)^(y&-y);
  for(int c=1;c<32;c++)for(int z=c&m;z;z&=z-1)select[a][b][c]|=m^(z&-z);
 }
 int signature[32][32]={};vector<pair<int,int>> sig{{0,0}};
 for(int a=1;a<32;a++)for(int b=1;b<32;b++){
  bool trivial=true;for(int c=1;c<32;c++)if(select[a][b][c]){trivial=false;break;}
  if(trivial)continue;
  int id=-1;for(int i=1;i<(int)sig.size();i++){
   auto [u,v]=sig[i];if(equal(begin(select[a][b]),end(select[a][b]),begin(select[u][v]))){id=i;break;}
  }
  if(id<0){id=sig.size();sig.push_back({a,b});}signature[a][b]=id;
 }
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
  if(E<5+R)continue;
  vector<Group> G;for(int a=0;a<E;a++)for(int b=a+1;b<E;b++)if(!(lines[eligible[a]]&lines[eligible[b]]))G.push_back({a,b,1023^(lines[eligible[a]]|lines[eligible[b]])});
  if(G.size()<2)continue;
  const int nG=G.size();
  vector<int> lineIx(1024,-1),groupIx(E*E,-1);
  for(int i=0;i<E;i++)lineIx[lines[eligible[i]]]=i;
  for(int g=0;g<nG;g++){auto p=G[g];groupIx[p.a*E+p.b]=groupIx[p.b*E+p.a]=g;}
  vector<vector<int>> gmaps;
  for(auto &p:ap){
   vector<int> lmap(E),gmap(nG);for(int i=0;i<E;i++){int im=0;for(int z=lines[eligible[i]];z;z&=z-1)im|=1<<p[lo(z)];lmap[i]=lineIx[im];if(lmap[i]<0)return 2;}
   for(int g=0;g<nG;g++){auto q=G[g];gmap[g]=groupIx[lmap[q.a]*E+lmap[q.b]];if(gmap[g]<0)return 2;}
   gmaps.push_back(move(gmap));
  }
  vector<bool> done(nG*nG,false);vector<int> fifo;
  vector<Third> third;
  auto groups=[&](auto&& self,int next,int free,U m,int left)->void{
   if(!left){third.push_back({m,free});return;}
   if(pc(free)<2*left)return;
   for(int a=next;a<=E-left;a++){
    int bits=lines[eligible[a]];if((bits&free)!=bits)continue;
    self(self,a+1,free^bits,m|(U(1)<<a),left-1);
   }
  };
  groups(groups,0,1023,0,R);
  const int nT=third.size();if(!nT)continue;
  const int words=(nT+63)/64;
  vector<vector<U>> badmark(E,vector<U>(words));
  for(int i=0;i<nT;i++)for(U b=third[i].mask;b;b&=b-1)badmark[low64(b)][i>>6]|=U(1)<<(i&63);
  vector<U> keep(words,~U(0));if(nT%64)keep.back()=(U(1)<<(nT%64))-1;
  vector<Table> T;
  auto extend=[&](int N){
   for(int rep=0;rep<N;rep++)for(auto &v:V){
    vector<Ar> rows;if(!factor(v.pick,rows))abort();
    int sup[5][14]={};auto avail=v.pick;
    for(int r=0;r<5;r++)for(int x=0;x<10;x++){
     int c=rows[r][x],b=1<<c;if(!(avail[x]&b)||sup[r][c])abort();avail[x]^=b;sup[r][c]=1<<x;
    }
    Table t;
    for(auto a:G){int c=v.c[eligible[a.a]],d=v.c[eligible[a.b]],m=0;if(c!=d)for(int r=0;r<5;r++)if(!((sup[r][c]|sup[r][d])&a.uncovered))m|=1<<r;t.allowed.push_back(m);}
    for(int u=0;u<E;u++){
     int m=0,c=v.c[eligible[u]],un=1023^lines[eligible[u]];
     for(int r=0;r<5;r++)if(!(sup[r][c]&un))m|=1<<r;
     t.single.push_back(m);
    }
    vector<int> a3;
    for(auto g:third){int forbidden=0,m=0;bool distinct=true;
     for(U z=g.mask;z;z&=z-1){int c=v.c[eligible[low64(z)]],b=1<<c;if(forbidden&b){distinct=false;break;}forbidden|=b;}
     if(distinct)for(int r=0;r<5;r++){
      int u=0;for(int z=forbidden;z;z&=z-1)u|=sup[r][lo(z)];
      if(!(u&g.uncovered))m|=1<<r;
     }
     a3.push_back(m);
    }
    for(int m=0;m<32;m++){
     auto &bv=t.bad[m];bv.assign(words,0);
     for(int g=0;g<nT;g++)if(!(a3[g]&m))bv[g>>6]|=U(1)<<(g&63);
    }
    t.response.resize(sig.size());
    for(int s=1;s<(int)sig.size();s++){
      auto [a,b]=sig[s];for(int z:t.single)t.response[s].push_back(select[a][b][z]);
    }
    T.push_back(move(t));
   }
  };
  extend(reps);
  bool extra=false;
  vector<int> live_indices(E*words), req_single(E*words), req_word(E*words);
  vector<U> live_words(E*words), base_word(words);
  for(int i=0;i<E*words;i++){req_single[i]=i/words;req_word[i]=i%words;}
  auto covered=[&](int a,int b,bool slow)->pair<int,int>{
   auto a1=G[a].a,a2=G[a].b,b1=G[b].a,b2=G[b].b;
   int live_count=0;
   for(int w=0;w<words;w++)base_word[w]=keep[w]&~(badmark[a1][w]|badmark[a2][w]|badmark[b1][w]|badmark[b2][w]);
   for(int u=0;u<E;u++)if(u!=a1&&u!=a2&&u!=b1&&u!=b2)for(int w=0;w<words;w++){
    int i=u*words+w;U z=base_word[w]&~badmark[u][w];live_words[i]=z;if(z)live_indices[live_count++]=i;
   }
   if(!live_count)return {-1,-1};
   for(auto &t:T){int sid=signature[t.allowed[a]][t.allowed[b]];if(!sid)continue;
    const auto &response=t.response[sid];int k=0;
    for(int qi=0;qi<live_count;qi++){
     int i=live_indices[qi];auto m=response[req_single[i]];if(m)live_words[i]&=t.bad[m][req_word[i]];
     if(live_words[i])live_indices[k++]=i;
    }
    live_count=k;if(!live_count)return {-1,-1};
   }
   if(!slow){int i=live_indices[0];return {req_single[i],req_word[i]*64+low64(live_words[i])};}
   auto m=[&](Group g){return (U(1)<<g.a)|(U(1)<<g.b);};
   auto g=G[a],h=G[b];
   for(int wi=0;wi<live_count;wi++){
    int i=live_indices[wi],u=req_single[i],w=req_word[i];for(U bits=live_words[i];bits;bits&=bits-1){
     int c=w*64+low64(bits);auto l=third[c];exact_calls++;bool yes=false;
     for(auto &v:V)if(exact(v,eligible,{m(g),m(h),l.mask},{g.uncovered,h.uncovered,l.uncovered},1,&u,nullptr)){yes=true;break;}
     if(!yes)return {u,c};
    }
   }
   return {-1,-1};
  };
  bool thisbad=false;
  auto pre_orbits=orbits;
  for(int a=0;a<(int)G.size();a++)for(int b=0;b<a;b++){
   if(G[a].a==G[b].a||G[a].a==G[b].b||G[a].b==G[b].a||G[a].b==G[b].b)continue;
   tests++;
   int ixab=a*nG+b;
   if(done[ixab]){skipped++;continue;}orbits++;
   done[ixab]=true;fifo.assign(1,ixab);
   for(size_t j=0;j<fifo.size();j++){
    int ga=fifo[j]/nG,gb=fifo[j]%nG;
    for(auto &p:gmaps){int aa=p[ga],bb=p[gb];if(aa<bb)swap(aa,bb);int ni=aa*nG+bb;if(!done[ni]){done[ni]=true;fifo.push_back(ni);}}
   }
   requests+=E-4;
   if(!extra){auto [u,c]=covered(a,b,false);if(c<0)continue;fallback++;extend(12);extra=true;}
   auto [singleton,c]=covered(a,b,true);if(c<0)continue;
   if(!thisbad)bad++;
   thisbad=true;left++;
   if(left<=100000){auto g=G[a],h=G[b];auto t=third[c];cerr<<"FAIL "<<ix<<" "<<((U(1)<<g.a)|(U(1)<<g.b))<<" "<<((U(1)<<h.a)|(U(1)<<h.b))<<" "<<t.mask<<" "<<(U(1)<<singleton)<<"\n";}

  }
 
  if(ix<50||ix%100==0)cerr<<"CORE "<<ix<<" orbits "<<orbits-pre_orbits<<" failures "<<left<<"\n";
 }
 cout<<"TOTAL CORES "<<processed<<" TESTS "<<tests<<" ORBITS "<<orbits<<" FAILURES "<<left<<" REQUESTS "<<requests<<" EXACT "<<exact_calls<<" EXTRA "<<fallback<<"\n";
 if(processed!=limit-start)return 2;
 return left!=0;
}

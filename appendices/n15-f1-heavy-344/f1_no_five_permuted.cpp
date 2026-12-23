// F1 with three heavy rows and no row of five, reference checker/pilot.
// Usage: checker A B C STOP START AUTOMORPHISMS [factorizations=2] [gap_limit=0]
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <cstdlib>
#include <fstream>
#include <iostream>
#include <random>
#include <unordered_map>
#include <vector>
using namespace std;
using U=uint64_t;
using Ar=array<int,10>;
int pc(int a){return __builtin_popcount((unsigned)a);}
int lo(int a){return __builtin_ctz((unsigned)a);}
int low64(U a){return __builtin_ctzll(a);}
struct Variant {vector<int> c;Ar pick;};
struct Group{U mask;int genuine;};
#include "factor.inc"
#include "starter/f1_three_heavy_exact.inc"
#ifdef GROW
#include "augment.inc"
#endif
struct FTab {vector<unsigned char> a,b,c; array<U,5> single{}; array<unsigned char,45> sm{}; vector<U> accepts;};
struct Counts {long long pair=0, orbit=0, triple=0, request=0, exact=0, fail=0;};
static U upper(int n){return (((U(1)<<n)-1));}
static U image(U m,const vector<int>& p){U r=0;for(;m;m&=m-1)r|=U(1)<<p[low64(m)];return r;}
static int cols(const Variant &v,U m){int f=0;for(;m;m&=m-1){int bit=1<<v.c[low64(m)];if(f&bit)return -1;f|=bit;}return f;}
int main(int argc,char** argv){
#ifdef GROW
 if(argc!=11)return 2;
 ifstream rawgeo(argv[9]);int gn;if(!(rawgeo>>gn)||gn!=4919)return 2;
 vector<Geometry> GG(gn);
 for(auto &g:GG){int e;if(!(rawgeo>>e)||e<1||e>45)return 2;g.line.resize(e);for(int i=0;i<e;i++){if(!(rawgeo>>g.line[i]))return 2;if(pc(g.line[i])<=3)g.eligible.push_back(i);}}
 ofstream extension(argv[10]);if(!extension)return 2;
#else
 if(argc<7||argc>9)return 2;
#endif
 const int A=atoi(argv[1]),B=atoi(argv[2]),C=atoi(argv[3]),end=atoi(argv[4]),start=atoi(argv[5]);
 const int reps=argc>7?atoi(argv[7]):2;
 const long long gap_limit=argc>8?atoll(argv[8]):0;
 if(A<2||B<A||B>4||C<2||C>4||start<0||end>4919||start>end||reps<1||gap_limit<0)return 2;
 ifstream aut(argv[6]);int num,na;
 if(!(cin>>num)||num!=4919||!(aut>>na)||na!=num)return 2;
 static unsigned char allow[32][32][32][32]={};
 unsigned feasible_pair[32][32]={};
 for(int a=1;a<32;a++)for(int b=1;b<32;b++)for(int x=a;x;x&=x-1)for(int y=b&~(x&-x);y;y&=y-1)feasible_pair[a][b]|=1u<<((x&-x)|(y&-y));
 for(int a=1;a<32;a++)for(int b=1;b<32;b++){
  array<unsigned,5> good{};
  for(unsigned pairs=feasible_pair[a][b];pairs;pairs&=pairs-1){int q=31^lo(pairs);for(int f=q;f;f&=f-1)good[lo(f)]|=1u<<(q^(f&-f));}
  for(int u=1;u<32;u++)for(int v=1;v<32;v++){unsigned p=feasible_pair[u][v];int o=0;for(int f=0;f<5;f++)if(p&good[f])o|=1<<f;allow[a][b][u][v]=o;}
 }
 Counts s;
 for(int ix=0;ix<end;ix++){
  int e,k;if(!(cin>>e>>k)||e<1||e>45||k<1)return 2;
  vector<int> line(e),eligible(e);iota(eligible.begin(),eligible.end(),0);
  for(int &x:line)if(!(cin>>x)||pc(x)<2||pc(x)>3)return 2;
  vector<Variant> V(k);
  for(auto&v:V){v.c.resize(e);for(int &x:v.c)if(!(cin>>x)||x<0||x>=14)return 2;for(int &x:v.pick)if(!(cin>>x)||x<0||x>=16384||pc(x)!=5)return 2;}
  vector<Ar> ap;if(!(aut>>na)||na<0||na>10)return 2;
  for(int i=0;i<na;i++){Ar p;int seen=0;for(int& x:p){if(!(aut>>x)||x<0||x>=10||(seen>>x&1))return 2;seen|=1<<x;}ap.push_back(p);}
  if(ix<start)continue;
  const Counts prior=s;
  struct Trace{int ix;Counts& s;Counts p;~Trace(){cerr<<"TRACE "<<ix<<' '<<s.pair-p.pair<<' '<<s.orbit-p.orbit<<' '<<s.triple-p.triple<<' '<<s.request-p.request<<' '<<s.exact-p.exact<<' '<<s.fail-p.fail<<'\n';}} trace{ix,s,prior};
  if(e<A+B+C)continue;
  auto generate=[&](int n){vector<Group> out;auto dfs=[&](auto&& me,int first,int avail,U m,int t)->void{if(!t){out.push_back({m,avail});return;}if(pc(avail)<2*t)return;for(int h=first;h<=e-t;h++)if((line[h]&avail)==line[h])me(me,h+1,avail^line[h],m|(U(1)<<h),t-1);};dfs(dfs,0,1023,0,n);return out;};
  auto X=generate(A),Y=A==B?X:generate(B),Z=B==C?Y:generate(C);
  int nx=X.size(),ny=Y.size(),nz=Z.size();if(!nx||!ny||!nz)continue;
  vector<int> li(1024,-1);for(int i=0;i<e;i++){if(li[line[i]]>=0)return 2;li[line[i]]=i;}
  vector<vector<int>> mx,my,mz;
  auto maps=[&](const vector<int>& p,const vector<Group>& g){unordered_map<U,int> idx;for(int i=0;i<(int)g.size();i++)idx.emplace(g[i].mask,i);vector<int> v;for(auto q:g)v.push_back(idx.at(image(q.mask,p)));return v;};
  for(auto p:ap){vector<int> l(e);for(int j=0;j<e;j++){int z=0;for(int m=line[j];m;m&=m-1)z|=1<<p[lo(m)];if(li[z]<0)return 2;l[j]=li[z];}mx.push_back(maps(l,X));my.push_back(A==B?mx.back():maps(l,Y));mz.push_back(B==C?my.back():maps(l,Z));}
  // Each fast table is literally a factorization of the verified selections.
  const int w=(nz+63)/64;
  vector<vector<FTab>> tab(k);vector<vector<int>> fc(k);
  rng.seed(44019u+30971u*unsigned(ix));
  auto tabularize=[&](int v){
   fc[v].reserve(nz);for(auto g:Z)fc[v].push_back(cols(V[v],g.mask));
   for(int r=0;r<reps;r++){
    vector<Ar> chosen;if(!factor(V[v].pick,chosen))return 2;
    int sup[5][14]={};Ar aval=V[v].pick;
    for(int r=0;r<5;r++)for(int x=0;x<10;x++){
     int c=chosen.at(r)[x];if(c<0||c>=14||!(aval[x]>>c&1)||sup[r][c])return 2;aval[x]^=1<<c;sup[r][c]=1<<x;
    }
    auto make=[&](const vector<Group>& g){vector<unsigned char> mask;for(auto q:g){int ans=0,f=cols(V[v],q.mask);if(f>=0)for(int r=0;r<5;r++){bool ok=true;for(int c=f;c;c&=c-1)if(sup[r][lo(c)]&q.genuine)ok=false;if(ok)ans|=1<<r;}mask.push_back(ans);}return mask;};
    FTab t;t.a=make(X);t.b=A==B?t.a:make(Y);t.c=B==C?t.b:make(Z);
    for(int m=0;m<e;m++)for(int r=0;r<5;r++)if(!(sup[r][V[v].c[m]]&(1023^line[m])))t.single[r]|=U(1)<<m;
    for(int m=0;m<e;m++)for(int r=0;r<5;r++)if(t.single[r]>>m&1)t.sm[m]|=1<<r;
    t.accepts.assign(32*w,0);
    for(int q=0;q<nz;q++)for(int m=1;m<32;m++)if(t.c[q]&m)t.accepts[m*w+(q>>6)]|=U(1)<<(q&63);
    tab[v].push_back(move(t));
   }
   return 0;
  };
  for(int v=0;v<k;v++)if(tabularize(v))return 2;
  vector<uint32_t> earliest(size_t(nx)*ny,0);vector<size_t> todo;vector<int> ztodo,stabilizer;
  vector<int> va;
  vector<vector<U>> grouped(e,vector<U>(w));vector<U> whole(w,~U(0));if(nz%64)whole.back()=upper(nz%64);
  for(int i=0;i<nz;i++)for(U m=Z[i].mask;m;m&=m-1)grouped[low64(m)][i>>6]|=U(1)<<(i&63);
  vector<U> possible(w), live(size_t(e)*e*w);
  vector<array<U,45>> pending(nz);
  vector<unsigned char> pending_other(nz);
  vector<int> requests,active,remaining;
  array<int,2025> r1{},r2{};
  for(int a=0;a<nx;a++)for(int b=0;b<(A==B?a:ny);b++){
   U ab=X[a].mask|Y[b].mask;if(X[a].mask&Y[b].mask)continue;
   ++s.pair;size_t id=size_t(a)*ny+b;if(earliest[id])continue;
   uint32_t representative=uint32_t(id+1);earliest[id]=representative;todo.assign(1,id);
   for(size_t t=0;t<todo.size();t++)for(size_t j=0;j<ap.size();j++){
    int x=mx[j][todo[t]/ny],y=my[j][todo[t]%ny];if(A==B&&x<y)swap(x,y);
    size_t h=size_t(x)*ny+y;if(!earliest[h]){earliest[h]=representative;todo.push_back(h);}
   }
   ++s.orbit;va.clear();
   for(int j=0;j<k;j++)if(cols(V[j],X[a].mask)>=0&&cols(V[j],Y[b].mask)>=0)va.push_back(j);
   stabilizer.clear();
   for(int j=0;j<(int)ap.size();j++){
    int x=mx[j][a],y=my[j][b];if(A==B&&x<y)swap(x,y);
    if(x==a&&y==b)stabilizer.push_back(j);
   }
   for(int iw=0;iw<w;iw++){
    U mask=whole[iw];for(U m=ab;m;m&=m-1)mask&=~grouped[low64(m)][iw];
    possible[iw]=mask;
   }
   if(B==C){
    // On a triple, choose the lexicographically least representative of
    // all possible initial pair orbits (only same-size roles interchange).
    auto earlier=[&](int x,int y){if(A==B&&x<y)swap(x,y);uint32_t f=earliest[size_t(x)*ny+y];return f&&f<representative;};
    for(int iw=0;iw<w;iw++)for(U m=possible[iw];m;m&=m-1){int q=iw*64+low64(m);if(earlier(a,q)||(A==B&&earlier(b,q)))possible[iw]^=m&-m;}
   }
   int ntris=0;
   for(int iw=0;iw<w;iw++)for(U mask=possible[iw];mask;mask&=mask-1){
    int z=iw*64+low64(mask);U bit=U(1)<<(z&63);if(!(possible[iw]&bit))continue;
    ++ntris;pending[z].fill(0);pending_other[z]=0;
    if(!stabilizer.empty()){
     // Fix the ordered pair or its unordered equivalent when A=B.
     possible[iw]^=bit;ztodo.assign(1,z);
     for(size_t n=0;n<ztodo.size();n++)for(int h:stabilizer){int x=mz[h][ztodo[n]];U q=U(1)<<(x&63);if(possible[x>>6]&q){possible[x>>6]^=q;ztodo.push_back(x);}}
     possible[iw]|=bit;
    }
   }
   if(!ntris)continue;
   const int nleft=e-A-B-C;
   s.triple+=ntris;s.request+=1LL*ntris*max(1,nleft*(nleft-1)/2);
   U al=upper(e)&~ab;
   requests.clear();active.clear();
   auto add=[&](int u,int v){int id=requests.size();requests.push_back(id);r1[id]=u;r2[id]=v;bool used=false;
    for(int i=0;i<w;i++){
     U m=possible[i];if(u>=0)m&=~grouped[u][i];if(v>=0)m&=~grouped[v][i];
     live[id*w+i]=m;if(m)used=true;
    }
    if(used)active.push_back(id);
   };
   if(nleft==0)add(-1,-1);
   if(nleft==1)for(U u=al;u;u&=u-1)add(low64(u),-1);
   if(nleft>=2)for(U u=al;u;u&=u-1)for(U v=u&(u-1);v;v&=v-1)add(low64(u),low64(v));
   for(int v:va){
    if(active.empty())break;
    for(const FTab &t:tab[v]){
     if(!t.a[a]||!t.b[b])continue;
     auto &choices=allow[t.a[a]][t.b[b]];
     size_t next=0;
     for(int ri:active){int u=r1[ri],v=r2[ri];int mask=choices[u<0?31:t.sm[u]][v<0?31:t.sm[v]];
      if(!mask){active[next++]=ri;continue;}
      U any=0;
      for(int iw=0;iw<w;iw++){auto &entry=live[ri*w+iw];entry&=~t.accepts[mask*w+iw];any|=entry;}
      if(any)active[next++]=ri;
     }
     active.resize(next);
     if(active.empty())break;
    }
   }
   remaining.clear();
   for(int ri:active){int u=r1[ri],v=r2[ri];
    for(int iw=0;iw<w;iw++)for(U m=live[ri*w+iw];m;m&=m-1){int z=iw*64+low64(m);
     if(!pending_other[z])remaining.push_back(z);
     pending_other[z]=1;
     if(u>=0)pending[z][u]|=v>=0?U(1)<<v:U(1)<<63;
    }
   }
   sort(remaining.begin(),remaining.end());
   for(int z:remaining){
     U pending_rows=0,pending_one=0;bool pending_zero=nleft==0;
     auto &req=pending[z];
     for(int l=0;l<e;l++)if(req[l]){if(nleft==1)pending_one|=U(1)<<l;else pending_rows|=U(1)<<l;}
     array<U,3> marks{X[a].mask,Y[b].mask,Z[z].mask};array<int,3> genuine{X[a].genuine,Y[b].genuine,Z[z].genuine};
     auto pending_any=[&](){return pending_rows||pending_one||pending_zero;};
     // A singleton request influences the quota test only through its colour.
     // All colour-pair and single-colour answers are cached for this variant
     // and this fixed, fully determined triple of heavy groups.
     for(int j:va){
      if(!pending_any())break;
      if(fc[j][z]<0)continue;
      const auto &v=V[j];signed char cache[225]={};
      auto ask=[&](int a,int b){int req[2]={a,b};int ca=a<0?14:v.c[a],cb=b<0?14:v.c[b];if(ca>cb)swap(ca,cb);int id=ca*15+cb;if(!cache[id]){s.exact++;cache[id]=exact(v,eligible,marks,genuine,(a>=0)+(b>=0),req,nullptr)?1:-1;}return cache[id]>0;};
      if(pending_zero&&ask(-1,-1))pending_zero=false;
      for(U ps=pending_one;ps;ps&=ps-1)if(ask(low64(ps),-1))pending_one^=ps&-ps;
      for(U ls=pending_rows;ls;ls&=ls-1){int l=low64(ls);U m=req[l];for(;m;m&=m-1){int r=low64(m);if(ask(l,r))req[l]^=U(1)<<r;}if(!req[l])pending_rows^=U(1)<<l;}
     }
#ifdef GROW
     auto augment=[&](int u,int l)->bool{
      auto &geo=GG[ix];if(geo.eligible.size()!=line.size())return false;
      for(int i=0;i<e;i++)if(geo.line[geo.eligible[i]]!=line[i])abort();
      Variant exterior,v;Target target{ix,marks};int reqs[2]={u,l};
      auto vr=rng;
      for(int it=0;it<4000;it++){
       if(!draw(geo,target,exterior))continue;
       v.c.clear();for(int t:geo.eligible)v.c.push_back(exterior.c[t]);v.pick=exterior.pick;
       if(!exact(v,eligible,marks,genuine,(u>=0)+(l>=0),reqs,nullptr))continue;
       // The final replay consumes these only after the independent verifier.
       extension<<'['<<ix<<",[";
       for(size_t i=0;i<exterior.c.size();i++){if(i)extension<<',';extension<<exterior.c[i];}extension<<"],[";
       for(int x=0;x<10;x++){if(x)extension<<',';extension<<'[';for(int q=exterior.pick[x];q;q&=q-1){if(q!=exterior.pick[x])extension<<',';extension<<lo(q);}extension<<']';}
       extension<<"]]"<<endl;if(!extension)abort();
       cerr<<"REPAIR "<<ix<<' '<<marks[0]<<' '<<marks[1]<<' '<<marks[2]<<' '<<u<<' '<<l<<' '<<it<<'\n';
       V.push_back(v);tab.emplace_back();fc.emplace_back();if(tabularize(k))abort();va.push_back(k++);
       return true;
      }
      rng=vr;return false;
     };
     const int nchecked=k;
     auto repair=[&](int u,int l){
      int reqs[2]={u,l};
      for(int j=nchecked;j<k;j++)if(exact(V[j],eligible,marks,genuine,(u>=0)+(l>=0),reqs,nullptr))return true;
      return augment(u,l);
     };
     if(pending_zero&&repair(-1,-1))pending_zero=false;
     for(U ps=pending_one;ps;ps&=ps-1)if(repair(low64(ps),-1))pending_one^=ps&-ps;
     for(U ls=pending_rows;ls;ls&=ls-1){int l=low64(ls);for(U m=req[l];m;m&=m-1)if(repair(l,low64(m)))req[l]^=m&-m;if(!req[l])pending_rows^=U(1)<<l;}
#endif
     auto fail=[&](int u,int v){++s.fail;cerr<<"FAIL "<<ix<<' '<<marks[0]<<' '<<marks[1]<<' '<<marks[2]<<' '<<u<<' '<<v<<'\n';};
     if(pending_zero)fail(-1,-1);
     for(U ls=pending_one;ls;ls&=ls-1)fail(low64(ls),-1);
     for(U ls=pending_rows;ls;ls&=ls-1){int l=low64(ls);for(U m=req[l];m;m&=m-1)fail(l,low64(m));}
     if(gap_limit&&s.fail>=gap_limit){trace.ix=-1;cerr<<"INCOMPLETE at "<<ix<<'\n';return 3;}
   }
  }
 }
 cout<<"TOTAL CORES "<<end-start<<" PAIRS "<<s.pair<<" ORBITS "<<s.orbit<<" TRIPLES "<<s.triple<<" REQUESTS "<<s.request<<" EXACT "<<s.exact<<" FAILURES "<<s.fail<<'\n';
 return s.fail!=0;
}

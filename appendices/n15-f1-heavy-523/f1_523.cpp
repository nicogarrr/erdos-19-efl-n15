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
 const int Q=argc>1?atoi(argv[1]):2, R=argc>5?atoi(argv[5]):3,final=argc>2?atoi(argv[2]):4919,start=argc>3?atoi(argv[3]):0;
 if(Q<2||Q>4||R<2||R>4||Q>R||start<0||final>4919||final<start)return 2;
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
  if(e<5+Q+R)continue;
  auto generate=[&](int c){vector<Group> G;
   auto rec=[&](auto&& me,int next,int free,U m,int l)->void{
    if(!l){G.push_back({m,free});return;}
    if(pc(free)<2*l)return;
    for(int i=next;i<=e-l;i++)if((free&line[i])==line[i])me(me,i+1,free^line[i],m|(U(1)<<i),l-1);
   };
   rec(rec,0,1023,0,c);return G;
  };
  auto F=generate(5),G=generate(Q),J=Q==R?G:generate(R);
  const int nf=F.size(),ng=G.size();if(nf<1||ng<1||J.empty())continue;
  vector<int> line_ix(1024,-1);unordered_map<U,int> full_ix;
  for(int i=0;i<e;i++)line_ix[line[i]]=i;
  for(int j=0;j<nf;j++)full_ix[F[j].mask]=j;
  vector<vector<int>> images;vector<U> point_generators;
  unordered_map<U,int> gix;for(int j=0;j<ng;j++)gix.emplace(G[j].mask,j);
  U identity=pack({0,1,2,3,4,5,6,7,8,9});
  for(auto &p:ap){
   vector<int> mapl(e),mapg(nf);
   for(int i=0;i<e;i++){int im=0;for(int z=line[i];z;z&=z-1)im|=1<<p[lo(z)];if(line_ix[im]<0)return 2;mapl[i]=line_ix[im];}
   for(int j=0;j<nf;j++){
    U im=0;for(U z=F[j].mask;z;z&=z-1)im|=U(1)<<mapl[low64(z)];auto it=full_ix.find(im);if(it==full_ix.end())return 2;mapg[j]=it->second;
   }
   images.push_back(move(mapg));point_generators.push_back(pack(p));
  }
  int nj=J.size(),words=(nj+63)/64,nw=(k+63)/64,jw=(ng+63)/64;
  vector<vector<U>> fpass(nf,vector<U>(nw)),jpass(ng,vector<U>(nw)),jrob(ng,vector<U>(nw)),badmark(e,vector<U>(words)),jmark(e,vector<U>(jw));
  vector<U> safe(nw);
  vector<vector<Cut>> cuts(k);
  vector<array<int,14>> supports(k);
  vector<vector<U>> bad(k,vector<U>(words,~U(0))),badrob=bad;
  vector<U> keep(words,~U(0)), jkeep(jw,~U(0));if(nj%64)keep.back()=(U(1)<<(nj%64))-1;if(ng%64)jkeep.back()=(U(1)<<(ng%64))-1;
  for(int j=0;j<nj;j++)for(U z=J[j].mask;z;z&=z-1)badmark[low64(z)][j>>6]|=U(1)<<(j&63);
  for(int j=0;j<ng;j++)for(U z=G[j].mask;z;z&=z-1)jmark[low64(z)][j>>6]|=U(1)<<(j&63);
  auto distinct=[&](const Variant &v,U m)->int {int f=0;for(U z=m;z;z&=z-1){int c=v.c[low64(z)],b=1<<c;if(f&b)return -1;f|=b;}return f;};
  auto more=[&](const Variant &v,int f,int ux,int one){
   
   auto dfs=[&](auto&& me,int open,int used)->bool{
    if(!open)return true;
    int m=0,x=-1,best=6;
    for(int zz=open;zz;zz&=zz-1){int y=lo(zz),o=v.pick[y]&~(f|used),p=pc(o);if(!p)return false;if(p<best){best=p;m=o;x=y;}}
    for(int z=m;z;z&=z-1)if(me(me,open^(1<<x),used|(z&-z)))return true;
    return false;
   };
   if(!dfs(dfs,ux,0))return 0;
   if(!one)return 1;
   if(pc(ux)==0)return 2;
   for(int t=ux;t;t=(t-1)&ux){
    int n=pc(t),C=0,sp[14]={};
    for(int z=t;z;z&=z-1){int x=lo(z),l=v.pick[x]&~f;C|=l;for(int u=l;u;u&=u-1)sp[lo(u)]|=1<<x;}
    if(pc(C)>=2*n)continue;
    int target=pc(C)-n+1;if(target<=0)return 1;
    int a[14],na=0;
    for(int c=C;c;c&=c-1){int w=sp[lo(c)];if(find(a,a+na,w)==a+na)a[na++]=w;}
    sort(a,a+na,[](int a,int b){return pc(a)<pc(b);});
    auto pack=[&](auto&& rec,int i,int blocked,int demand)->bool{
     if(!demand)return true;
     if(pc(t&~blocked)<demand)return false;
     for(;i+demand<=na;i++)if(!(a[i]&blocked)&&rec(rec,i+1,blocked|a[i],demand-1))return true;
     return false;
    };
    if(pack(pack,0,0,target))return 1;
   }
   return 2;
  };
  for(int vi=0;vi<k;vi++){
   auto &v=V[vi];
   auto &support=supports[vi];support.fill(0);for(int x=0;x<10;x++)for(int z=v.pick[x];z;z&=z-1)support[lo(z)]|=1<<x;
   for(int t=0;t<1024;t++){
    int size=pc(t),budget=min(size,10-2*Q)+min(size,10-2*R);if(size<3)continue;
    int ab[5]={};for(int col=0;col<14;col++)ab[pc(t&support[col])]++;
    int total=ab[1]+2*(ab[2]+ab[3]+ab[4]);
    int must=budget+1;
    for(int r=0;r<=budget;r++){
     int simple=min(r,ab[1]+2*ab[2]),loss=simple+min(ab[3],(r-simple)/2);
     if(total-loss<2*size+2){must=r;break;}
    }
    if(must<=budget)cuts[vi].push_back({t,size,must});
   }
   if(cuts[vi].empty())safe[vi>>6]|=U(1)<<(vi&63);
   for(int j=0;j<nf;j++)if(distinct(v,F[j].mask)>=0)fpass[j][vi>>6]|=U(1)<<(vi&63);
   unordered_map<int,int> memo;
   auto with_cache=[&](int f,int u){int key=(u<<14)|f;auto k=memo.find(key);if(k==memo.end())k=memo.emplace(key,more(v,f,u,1)).first;return k->second;};
   for(int j=0;j<ng;j++){
    int f=distinct(v,G[j].mask);if(f<0)continue;int ans=with_cache(f,G[j].uncovered);
    if(ans)jpass[j][vi>>6]|=U(1)<<(vi&63);
    if(ans==2)jrob[j][vi>>6]|=U(1)<<(vi&63);
   }
   for(int j=0;j<nj;j++){
    int f=distinct(v,J[j].mask);if(f<0)continue;int ans=with_cache(f,J[j].uncovered);
    if(ans)bad[vi][j>>6]^=U(1)<<(j&63);
    if(ans==2)badrob[vi][j>>6]^=U(1)<<(j&63);
   }
  }
  vector<unordered_map<U,bool>> answers(k);
  int ncached=0;
  auto exact=[&](int vi,Group g,Group j,bool robust){
   const auto &v=V[vi];
   int f[2]={distinct(v,g.mask),distinct(v,j.mask)};if(f[0]<0||f[1]<0)return false;
   U key=U(g.uncovered)|(U(j.uncovered)<<10)|(U(f[0])<<20)|(U(f[1])<<34);
   auto &ans=answers[vi];auto prior=ans.find(key);if(prior!=ans.end())return prior->second;
   int used[2]={},taken[10]={};
   vector<pair<int,int>> risk;
   for(auto [t,size,must]:cuts[vi])if(must<=pc(t&g.uncovered)+pc(t&j.uncovered))risk.push_back({t,size});
   if(risk.empty()&&robust){if(ncached<1000000){ans.emplace(key,true);ncached++;}return true;}
   auto dfs=[&](auto&& me,array<int,2> rem)->bool{
    int todo=pc(rem[0])+pc(rem[1]);
    if(todo<=3)for(auto [t,size]:risk){
     int d[14]={};for(int z=t;z;z&=z-1){int x=lo(z);for(int m=taken[x];m;m&=m-1)d[lo(m)]++;}
     int total=0;for(int c=0;c<14;c++)total+=min(2,pc(t&supports[vi][c])-d[c]);
     if(total<2*size+2)return false;
    }
    if(!todo)return true;
    int m=0,x=-1,r=-1,best=6;
    for(int i=0;i<2;i++)for(int t=rem[i];t;t&=t-1){int y=lo(t),o=v.pick[y]&~(f[i]|used[i]|taken[y]),p=pc(o);if(!p)return false;if(p<best){best=p;m=o;x=y;r=i;}}
    rem[r]^=1<<x;
    for(;m;m&=m-1){int b=m&-m;used[r]|=b;taken[x]|=b;bool ok=me(me,rem);used[r]^=b;taken[x]^=b;if(ok)return true;}
    return false;
   };
   bool result=dfs(dfs,{g.uncovered,j.uncovered});
   if(ncached<1000000){ans.emplace(key,result);ncached++;}
   return result;
  };
  struct CachedMatch {vector<U> pass, fail;};
  vector<CachedMatch> matches(size_t(k)*ng);
  vector<bool> done(nf,false);vector<int> fifo;vector<U> transport(nf);
  vector<int> lw(words);vector<U> live(words),base(words);
  long long before=left;
  for(int a=0;a<nf;a++){
   pairs++;if(done[a])continue;
   orbits++;done[a]=true;fifo.assign(1,a);transport[a]=identity;
   unordered_set<U> st;
   for(size_t p=0;p<fifo.size();p++)for(size_t j=0;j<images.size();j++){
    int x=fifo[p],im=images[j][x];U candidate=comp(point_generators[j],transport[x]);
    if(!done[im]){done[im]=true;transport[im]=candidate;fifo.push_back(im);}
    else if(st.size()<8){U g=comp(inv(transport[im]),candidate);if(g!=identity)st.insert(g);}
   }
   vector<vector<int>> GM;
   for(U sp:st){
    vector<int> li(e),gg(ng);
    for(int i=0;i<e;i++){int im=0;for(int z=line[i];z;z&=z-1)im|=1<<get(sp,lo(z));li[i]=line_ix[im];if(li[i]<0)return 2;}
    U mm=0;for(U b=F[a].mask;b;b&=b-1)mm|=U(1)<<li[low64(b)];if(mm!=F[a].mask)return 2;
    for(int j=0;j<ng;j++){U m=0;for(U z=G[j].mask;z;z&=z-1)m|=U(1)<<li[low64(z)];auto hit=gix.find(m);if(hit==gix.end())return 2;gg[j]=hit->second;}
    GM.push_back(move(gg));
   }
   vector<bool> gd(ng,false);vector<int> gf;
   U both=F[a].mask;
   for(int w=0;w<words;w++){U t=keep[w];for(U m=both;m;m&=m-1)t&=~badmark[low64(m)][w];base[w]=t;}
   for(int ww=0;ww<jw;ww++){
    U ff=jkeep[ww];for(U m=both;m;m&=m-1)ff&=~jmark[low64(m)][ww];
    for(;ff;ff&=ff-1){
     int u=ww*64+low64(ff),live_count=0;
     if(gd[u])continue;
     if(!GM.empty()){
      gd[u]=true;gf.assign(1,u);
      for(size_t i=0;i<gf.size();i++)for(const auto &M:GM){int im=M[gf[i]];if(!gd[im]){gd[im]=true;gf.push_back(im);}}
     }
     int first=Q==R?u>>6:0;
     for(int w=first;w<words;w++){
      U t=base[w];for(U m=G[u].mask;m;m&=m-1)t&=~badmark[low64(m)][w];
      if(Q==R&&w==first)t&=~U(0)<<(u&63);
      live[w]=t;if(t)lw[live_count++]=w;
     }
     for(int i=0;i<nw&&live_count;i++)for(U fl=fpass[a][i]&jpass[u][i];fl&&live_count;fl&=fl-1){
      int p=low64(fl),vi=i*64+p;bool spec=(safe[i]>>p)&1;
      auto &mem=matches[size_t(vi)*ng+u];bool got=!mem.pass.empty();
      if(!spec&&!got)continue;
      auto &bv=(jrob[u][i]>>p&1)?bad[vi]:badrob[vi];int m=0;
      for(int tt=0;tt<live_count;tt++){
       int w=lw[tt];if(spec)live[w]&=bv[w];if(got)live[w]&=~mem.pass[w];if(live[w])lw[m++]=w;
      }live_count=m;
     }
     for(int t=0;t<live_count;t++)for(U fl=live[lw[t]];fl;fl&=fl-1){
      int j=lw[t]*64+low64(fl),w=j>>6;U bit=U(1)<<(j&63);bool ok=false;
      for(int i=0;i<nw&&!ok;i++)for(U g=fpass[a][i]&jpass[u][i];g&&!ok;g&=g-1){
       int p=low64(g),vi=i*64+p;if(bad[vi][w]&bit)continue;
       auto &mem=matches[size_t(vi)*ng+u];
       if(!mem.pass.empty()){
        if(mem.pass[w]&bit){ok=true;break;}
        if(mem.fail[w]&bit)continue;
       }else{mem.pass.assign(words,0);mem.fail.assign(words,0);}
       ok=exact(vi,G[u],J[j],(jrob[u][i]>>p&1)||!(badrob[vi][w]&bit));
       (ok?mem.pass:mem.fail)[w]|=bit;
      }
      if(!ok){left++;if(left<=1000000)cerr<<"FAIL "<<idx<<" "<<F[a].mask<<" "<<G[u].mask<<" "<<J[j].mask<<"\n";}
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

#include <unordered_map>
#include <unordered_set>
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

// Only the four active rows consume genuine selections.
bool exact4(const Variant &v,const vector<int> &eli,const array<Group,4> &groups){
 int ban[4]={},chosen[10]={},used[4]={};array<int,4> open;
 for(int r=0;r<4;r++){
  open[r]=groups[r].uncovered;
  for(U z=groups[r].mask;z;z&=z-1){int bit=1<<v.c[eli[low64(z)]];if(ban[r]&bit)return false;ban[r]|=bit;}
 }
 auto dfs=[&](auto&& me,array<int,4> todo)->bool{
  int x=-1,row=-1,poss=0,small=6;
  for(int r=0;r<4;r++)for(int z=todo[r];z;z&=z-1){int y=lo(z),m=v.pick[y]&~(ban[r]|chosen[y]|used[r]),p=pc(m);if(!p)return false;if(p<small){x=y;row=r;poss=m;small=p;}}
  if(x<0)return true;
  todo[row]^=1<<x;
  for(int z=poss;z;z&=z-1){int bit=z&-z;chosen[x]|=bit;used[row]|=bit;
   bool ans=me(me,todo);chosen[x]^=bit;used[row]^=bit;if(ans)return true;
  }
  return false;
 };
 return dfs(dfs,open);
}
struct Table{int vi;vector<uint8_t> f,a;array<vector<U>,32> bad;};
int main(int argc,char **argv){
 const int stop=argc>1?atoi(argv[1]):4919,start=argc>2?atoi(argv[2]):0,reps=argc>3?atoi(argv[3]):1;
 const int flo=argc>5?atoi(argv[5]):0,fhi=argc>6?atoi(argv[6]):65536;
 const int alo=argc>7?atoi(argv[7]):0,ahi=argc>8?atoi(argv[8]):65536;
 if(start<0||stop<start||stop>4919||reps<1||flo<0||fhi<=flo||fhi>65536||alo<0||ahi<=alo||ahi>65536||argc>10)return 3;
 vector<bool> selected(4919,argc<=9);
 if(argc==10){ifstream pick(argv[9]);int n;if(!pick)return 2;while(pick>>n){if(n<start||n>=stop||selected[n])return 2;selected[n]=true;}if(!pick.eof())return 2;}
 ifstream autos(argc>4?argv[4]:"f1_exterior_automorphisms.txt");int n1,n2;
 if(!(cin>>n1)||!(autos>>n2)||n1!=4919||n1!=n2)return 2;
 uint8_t perm3[32][32][32]={};
 for(int a=1;a<32;a++)for(int b=1;b<32;b++)for(int c=1;c<32;c++)for(int x=a;x;x&=x-1)for(int y=b&~(x&-x);y;y&=y-1)for(int z=c&~((x&-x)|(y&-y));z;z&=z-1)perm3[a][b][c]|=31^((x&-x)|(y&-y)|(z&-z));
 auto enc=[](const Ar &a){U p=0;for(int x=0;x<10;x++)p|=U(a[x])<<(4*x);return p;};
 auto at=[](U p,int x){return int((p>>(4*x))&15);};
 auto compose=[&](U p,U q){Ar a;for(int x=0;x<10;x++)a[x]=at(p,at(q,x));return enc(a);};
 auto inverse=[&](U p){Ar a;for(int x=0;x<10;x++)a[at(p,x)]=x;return enc(a);};
 auto record=[](vector<U> &p,U x,size_t cap){if(p.size()<cap&&find(p.begin(),p.end(),x)==p.end())p.push_back(x);};
 Ar a0;iota(a0.begin(),a0.end(),0);const U ident=enc(a0);
 const bool trace=getenv("F1_TRACE_CORE"), receipt=getenv("F1_CORE_RECEIPT");
 long long sums[6]={};int checked=0;
 for(int ix=0;ix<stop;ix++){
  int E,k;if(!(cin>>E>>k)||E<0||E>45||k<1)return 2;
  vector<int> lines(E),eli(E);iota(eli.begin(),eli.end(),0);
  for(int &l:lines)if(!(cin>>l)||l<=0||l>=1024||pc(l)<2||pc(l)>3)return 2;
  vector<Variant> V(k);for(auto &v:V){v.c.resize(E);for(int &c:v.c)if(!(cin>>c)||c<0||c>=14)return 2;for(int &s:v.pick)if(!(cin>>s)||s<0||s>=16384||pc(s)!=5)return 2;}
  int n;if(!(autos>>n)||n<0||n>10)return 2;
  vector<U> P;for(int j=0;j<n;j++){Ar p;int used=0;for(int &x:p){if(!(autos>>x)||x<0||x>=10||(used>>x&1))return 2;used|=1<<x;}P.push_back(enc(p));}
  if(ix<start||!selected[ix])continue;
  checked++;long long stat[6]={}; // full groups, full representatives, first pair, triple, exact, gaps
  auto done=[&](){for(int j=0;j<6;j++)sums[j]+=stat[j];if(receipt){cout<<"DONE "<<ix;for(auto x:stat)cout<<" "<<x;cout<<endl;}};
  if(trace)cerr<<"BEGIN "<<ix<<"\n";
  if(E<21){done();continue;}
  rng.seed(70037u+ix*32387u);
  auto gen=[&](int d){vector<Group> out;auto loop=[&](auto&& self,int i,int d,int left,U mask)->void{
   if(!d){out.push_back({mask,left});return;}if(pc(left)<2*d)return;
   for(;i<=E-d;i++)if((lines[i]&left)==lines[i])self(self,i+1,d-1,left^lines[i],mask|(U(1)<<i));
  };loop(loop,0,d,1023,0);return out;};
  auto F=gen(5),A=gen(4);int nf=F.size(),ng=A.size();
  if(!nf||ng<4){done();continue;}if(nf>=65536||ng>=65536)return 2;
  const int words=(ng+63)/64;vector<U> universe(words,~U(0));if(ng%64)universe.back()=(U(1)<<(ng%64))-1;
  vector<int> li(1024,-1);for(int i=0;i<E;i++){if(li[lines[i]]>=0)return 2;li[lines[i]]=i;}
  unordered_map<U,int> fi,ai;for(int j=0;j<nf;j++)fi.emplace(F[j].mask,j);for(int j=0;j<ng;j++)ai.emplace(A[j].mask,j);
  auto lineperm=[&](U p,vector<int> &m){m.resize(E);for(int i=0;i<E;i++){int l=0;for(int z=lines[i];z;z&=z-1)l|=1<<at(p,lo(z));m[i]=li[l];if(m[i]<0)return false;}return true;};
  auto im=[](U x,const vector<int> &m){U z=0;for(;x;x&=x-1)z|=U(1)<<m[low64(x)];return z;};
  auto maps_of=[&](const vector<U> &Ps,const vector<Group> &G,const unordered_map<U,int> &index,vector<vector<int>> &M){
   M.clear();for(U p:Ps){vector<int> l;if(!lineperm(p,l))return false;vector<int> g;g.reserve(G.size());for(auto x:G){auto t=index.find(im(x.mask,l));if(t==index.end())return false;g.push_back(t->second);}M.push_back(move(g));}return true;
  };
  auto keys_of=[](int n,const vector<vector<int>> &M){vector<int> k(n);iota(k.begin(),k.end(),0);
   auto root=[&](int v){while(k[v]!=v){k[v]=k[k[v]];v=k[v];}return v;};
   for(auto &p:M)for(int j=0;j<n;j++){int a=root(j),b=root(p[j]);if(a!=b)k[max(a,b)]=min(a,b);}
   for(int j=0;j<n;j++)k[j]=root(j);
   return k;
  };
  auto orbit=[&](int root,const vector<U>&p,const vector<vector<int>>&map,vector<U>&tr,vector<U>&stab,int cap){
   tr[root]=ident;vector<int> q{root};stab.clear();
   for(size_t i=0;i<q.size();i++)for(size_t j=0;j<p.size();j++){
    int x=q[i],y=map[j][x];
    if(!tr[y]){tr[y]=compose(p[j],tr[x]);q.push_back(y);}
    else if(stab.size()<(size_t)cap){U s=compose(inverse(tr[y]),compose(p[j],tr[x]));if(s!=ident)record(stab,s,cap);}
   }
  };
  vector<vector<int>> fmaps;if(!maps_of(P,F,fi,fmaps))return 2;
  vector<vector<U>> has(E,vector<U>(words));
  for(int a=0;a<ng;a++)for(U s=A[a].mask;s;s&=s-1)has[low64(s)][a>>6]|=U(1)<<(a&63);
  auto neg=[&](U avoid,int w,U v){for(U s=avoid;s;s&=s-1)v&=~has[low64(s)][w];return v;};
  vector<U> compatible(size_t(ng)*words);
  for(int a=0;a<ng;a++)for(int w=0;w<words;w++)compatible[size_t(a)*words+w]=neg(A[a].mask,w,universe[w]);
  vector<Table> tabs;auto add=[&](int r){for(int j=0;j<r;j++)for(int vi=0;vi<k;vi++){
   auto &v=V[vi];vector<Ar> m;if(!factor(v.pick,m))return false;
   auto check=v.pick;int supp[5][14]={};
   for(int f=0;f<5;f++)for(int x=0;x<10;x++){int c=m[f][x],b=1<<c;if(!(check[x]&b)||supp[f][c])return false;check[x]^=b;supp[f][c]=1<<x;}
   auto admit=[&](const Group &g){int marks=0;for(U s=g.mask;s;s&=s-1){int b=1<<v.c[low64(s)];if(marks&b)return 0;marks|=b;}
    if(!g.uncovered)return 31;
    int ok=0;for(int f=0;f<5;f++){int used=0;for(int s=g.uncovered;s;s&=s-1)used|=1<<m[f][lo(s)];if(!(used&marks))ok|=1<<f;}
    return ok;
   };
   Table t;t.vi=vi;for(auto g:F)t.f.push_back(admit(g));for(auto g:A)t.a.push_back(admit(g));
   t.bad[0]=universe;
   for(int j=0;j<5;j++){auto &x=t.bad[1<<j];x=universe;for(int g=0;g<ng;g++)if(t.a[g]&(1<<j))x[g>>6]^=U(1)<<(g&63);}
   for(int j=1;j<32;j++)if(pc(j)>1){auto &x=t.bad[j];auto &s=t.bad[j&-j];auto &y=t.bad[j&(j-1)];x.resize(words);for(int w=0;w<words;w++)x[w]=s[w]&y[w];}
   tabs.push_back(move(t));
  }return true;};
  if(!add(reps))return 2;
  vector<U> tf(nf),ta(ng),st1,st2,outer(words),aftera(words),afterb(words),live(words),keymask(words);
  vector<int> nonzero(words),ftabs,fvariants,bcandidates,keyorder; array<int,1024> stamps{},counts{},offsets{};int epoch=0;vector<pair<int,U>> packet;vector<vector<int>> m1,m2;
  unordered_map<U,int> saved;bool extra=false;
  for(int f=0;f<nf;f++){
   stat[0]++;if(tf[f])continue;
   orbit(f,P,fmaps,tf,st1,20);if(f<flo||f>=fhi)continue;stat[1]++;
   if(getenv("F1_TRACE_FULL"))cerr<<"FULL_BEGIN "<<ix<<" "<<f<<" "<<nf<<" "<<ng<<"\n";
   for(U p:st1){vector<int> lm;if(!lineperm(p,lm)||im(F[f].mask,lm)!=F[f].mask)return 2;}
   if(!maps_of(st1,A,ai,m1))return 2;
   auto key1=keys_of(ng,m1);
   auto reindex=[&](){ftabs.clear();fvariants.clear();for(int t=0;t<(int)tabs.size();t++)if(tabs[t].f[f]){ftabs.push_back(t);if(t<k)fvariants.push_back(t);}};
   reindex();int hot=-1;
   for(int w=0;w<words;w++)outer[w]=neg(F[f].mask,w,universe[w]);
   for(int a=alo;a<ng&&a<ahi;a++)if(key1[a]==a&&((outer[a>>6]>>(a&63))&1)){
    const U *ca=compatible.data()+size_t(a)*words;
    fill(aftera.begin(),aftera.end(),0);bcandidates.clear();
    for(int w=a>>6;w<words;w++)for(U bits=outer[w]&ca[w];bits;bits&=bits-1){int h=64*w+low64(bits);if(key1[h]>=a){aftera[w]|=U(1)<<(h&63);bcandidates.push_back(h);}}
    if(bcandidates.size()<3)continue;
    fill(ta.begin(),ta.end(),0);orbit(a,st1,m1,ta,st2,12);
    for(U p:st2){vector<int> lm;if(!lineperm(p,lm)||im(F[f].mask,lm)!=F[f].mask||im(A[a].mask,lm)!=A[a].mask)return 2;}
    if(!maps_of(st2,A,ai,m2))return 2;
    auto key2=keys_of(ng,m2);
    keyorder=bcandidates;
    if(!st2.empty())sort(keyorder.begin(),keyorder.end(),[&](int x,int y){return key2[x]<key2[y];});
    keymask=aftera;size_t cursor=0;
    for(int b:bcandidates)if(key2[b]==b){
     stat[2]++;
     while(cursor<keyorder.size()&&key2[keyorder[cursor]]<b){int i=keyorder[cursor++];keymask[i>>6]&=~(U(1)<<(i&63));}
     const U *cb=compatible.data()+size_t(b)*words;
     int count=0;
     for(int w=b>>6;w<words;w++){afterb[w]=keymask[w]&cb[w];count+=__builtin_popcountll(afterb[w]);}
     if(count<2)continue;
     int t0=ftabs.empty()?-1:ftabs[0],t1=ftabs.size()<2?-1:ftabs[1];
     ++epoch;packet.clear();
     for(int wc=b>>6;wc<words;wc++)for(U co=afterb[wc];co;co&=co-1){
      int c=64*wc+low64(co);stat[3]++;const U *cc=compatible.data()+size_t(c)*words;
      auto filter=[&](){int nz=0,w0=c>>6;
       int u=t0<0?0:perm3[tabs[t0].a[a]][tabs[t0].a[b]][tabs[t0].a[c]];
       int v=t1<0?0:perm3[tabs[t1].a[a]][tabs[t1].a[b]][tabs[t1].a[c]];
       int code=u|(v<<5);
       if(stamps[code]!=epoch){
        stamps[code]=epoch;offsets[code]=packet.size();
        const U *bad0=u?tabs[t0].bad[u].data():universe.data();
        const U *bad1=v?tabs[t1].bad[v].data():universe.data();
        for(int w=b>>6;w<words;w++){U s=afterb[w]&bad0[w]&bad1[w];if(s)packet.emplace_back(w,s);}
        counts[code]=packet.size()-offsets[code];
       }
       for(int j=offsets[code],end=j+counts[code];j<end;j++){
        auto [w,mask]=packet[j];if(w<w0)continue;
        U l=mask&cc[w];if(w==w0)l&=~U(0)<<(c&63);
        live[w]=l;if(l)nonzero[nz++]=w;
       }
       for(size_t j=0;j<ftabs.size()&&nz;j++){
        int ti=ftabs[j];if(ti==t0||ti==t1)continue;
        auto &t=tabs[ti];int p=perm3[t.a[a]][t.a[b]][t.a[c]];if(!p)continue;
        const U *bad=t.bad[p].data();int m=0;
        for(int i=0;i<nz;i++){int w=nonzero[i];if((live[w]&=bad[w]))nonzero[m++]=w;}
        nz=m;if(!nz&&j)swap(ftabs[0],ftabs[j]);
       }return nz;
      };
      int nz=filter();
      if(nz&&!extra){if(!add(3))return 2;extra=true;reindex();nz=filter();}
      for(int j=0;j<nz;j++){int w=nonzero[j];for(U bits=live[w];bits;bits&=bits-1){
       int d=64*w+low64(bits);stat[4]++;
       array<int,4> id{a,b,c,d};sort(id.begin(),id.end());U key=0;for(int q=0;q<4;q++)key|=U(id[q])<<(q*16);
       int win=-1;auto prior=saved.find(key);if(prior!=saved.end()&&tabs[prior->second].f[f])win=prior->second;
       auto run=[&](int vi){return exact4(V[vi],eli,{A[a],A[b],A[c],A[d]});};
       if(win<0&&hot>=0&&run(hot))win=hot;
       if(win<0)for(int vi:fvariants)if(vi!=hot&&run(vi)){win=vi;break;}
       if(win>=0){hot=win;if(saved.size()<1000000)saved.emplace(key,win);}
       else {stat[5]++;if(sums[5]+stat[5]<=100000)cerr<<"FAIL "<<ix<<" "<<F[f].mask<<" "<<A[a].mask<<" "<<A[b].mask<<" "<<A[c].mask<<" "<<A[d].mask<<"\n";}
      }}
     }
    }
   }
  }
  if(stat[5])cerr<<"CORE "<<ix<<" gaps "<<stat[5]<<"\n";
  done();
 }
 if(checked!=std::count(selected.begin()+start,selected.begin()+stop,true))return 2;
 cout<<"TOTAL CORES "<<checked<<" FULL "<<sums[0]<<" ORBITS "<<sums[1]<<" PAIRS "<<sums[2]<<" TRIPLES "<<sums[3]<<" EXACT "<<sums[4]<<" FAILURES "<<sums[5]<<"\n";
 return sums[5]!=0;
}

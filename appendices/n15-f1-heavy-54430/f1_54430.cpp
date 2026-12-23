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
int pop64(U a){return __builtin_popcountll(a);}
using Ar=array<int,10>;
struct Variant{vector<int> c;Ar pick;};
struct Group{U mask;int uncovered;};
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

// Flow of fictitious removals with demand to leave a matching after the 4 heavy rows.
bool exact4(const Variant &v,const vector<int> &eli,const array<Group,4>& group,int single){
 int ban[4]={},genuine[4],req[14]={},support[14]={},chosen[10]={},used[4]={},absorb[10]={};
 for(int r=0;r<4;r++){
  genuine[r]=group[r].uncovered;
  for(U z=group[r].mask;z;z&=z-1){int b=1<<v.c[eli[low64(z)]];if(ban[r]&b)return false;ban[r]|=b;}
 }
 for(int x=0;x<10;x++){
  for(int z=v.pick[x];z;z&=z-1)support[lo(z)]|=1<<x;
  for(int r=0;r<4;r++)if(!(genuine[r]>>x&1))absorb[x]++;
 }
 for(int c=0;c<14;c++)req[c]=max(0,pc(support[c])-1+(single>=0&&v.c[eli[single]]==c));
 auto fill=[&](){
  int take[10]={},left[10];copy(absorb,absorb+10,left);int sc=0,sx=0;
  auto aug=[&](auto&& me,int c)->bool{
   if(sc>>c&1)return false;
   sc|=1<<c;
   for(int b=support[c];b;b&=b-1){int x=lo(b);if(!absorb[x]||((chosen[x]|take[x])>>c&1)||(sx>>x&1))continue;sx|=1<<x;
    if(left[x]){left[x]--;take[x]|=1<<c;return true;}
    for(int p=take[x];p;p&=p-1){int d=lo(p);if(me(me,d)){take[x]^=(1<<c)|(1<<d);return true;}}
   }return false;
  };
  for(int c=0;c<14;c++)for(int j=0;j<req[c];j++){sc=sx=0;if(!aug(aug,c))return false;}
  return true;
 };
 auto dfs=[&](auto&& me,array<int,4> open)->bool{
  int x=-1,row=-1,poss=0,small=6;
  for(int r=0;r<4;r++)for(int z=open[r];z;z&=z-1){int y=lo(z),m=v.pick[y]&~(ban[r]|chosen[y]|used[r]),p=pc(m);if(!p)return false;if(p<small){x=y;row=r;poss=m;small=p;}}
  if(x<0)return fill();
  open[row]^=1<<x;
  for(int z=poss;z;z&=z-1){int c=lo(z),bit=1<<c;bool need=req[c]>0;
   if(need)req[c]--;
   chosen[x]|=bit;used[row]|=bit;bool ans=me(me,open);chosen[x]^=bit;used[row]^=bit;
   if(need)req[c]++;
   if(ans)return true;
  }
  return false;
 };
 return dfs(dfs,{genuine[0],genuine[1],genuine[2],genuine[3]});
}
struct Table {int vi;vector<uint8_t> f,a;array<vector<U>,32> bad;};
int main(int argc,char**argv){
 int limit=argc>1?atoi(argv[1]):4919,start=argc>2?atoi(argv[2]):0,reps=argc>3?atoi(argv[3]):2;
 if(argc>5||start<0||limit>4919||limit<start||reps<1)return 3;
 int total,L,k;if(!(cin>>total)||total!=4919)return 2;
 ifstream autos(argc>4?argv[4]:"f1_exterior_automorphisms.txt");int wtot;if(!(autos>>wtot)||wtot!=total)return 2;
 uint8_t permit[32][32][32]={};
 for(int f=0;f<32;f++)for(int a=0;a<32;a++)for(int b=0;b<32;b++)for(int x=f;x;x&=x-1){int i=x&-x;
  for(int y=a&~i;y;y&=y-1){int j=y&-y;for(int z=b&~(i|j);z;z&=z-1)permit[f][a][b]|=31^(i|j|(z&-z));}
 }
 int checked=0;long long count=0,orbits=0,pairs=0,requests=0,exacts=0,fails=0;
 for(int ix=0;cin>>L>>k&&ix<limit;ix++){
  vector<int> all(L),eli,lines;for(int j=0;j<L;j++){cin>>all[j];if(pc(all[j])<=3){eli.push_back(j);lines.push_back(all[j]);}}
  vector<Variant> V(k);for(auto &v:V){v.c.resize(L);for(auto &c:v.c)cin>>c;for(auto &x:v.pick)cin>>x;}
  int n;if(!(autos>>n)||n<0||n>10)return 2;
  vector<Ar> P(n);for(auto &p:P){int used=0;for(auto &x:p){if(!(autos>>x)||x<0||x>=10||(used>>x&1))return 2;used|=1<<x;}}
  if(ix<start)continue;
  checked++;int E=lines.size();if(E>45)return 2;
  const array<long long,6> before={count,orbits,pairs,requests,exacts,fails};
  auto trace=[&](){
   cout<<"CORE\t"<<ix;array<long long,6> totals={count,orbits,pairs,requests,exacts,fails};
   for(int i=0;i<6;i++)cout<<'\t'<<totals[i]-before[i];
   cout<<'\n';
  };
  if(E<16){trace();continue;}
  rng.seed(70037u+ix*32387u);
  auto gen=[&](int d){vector<Group> out;auto rec=[&](auto&& me,int i,int left,int x,U mask)->void{
   if(!left){out.push_back({mask,x});return;}if(pc(x)<2*left)return;
   for(;i<=E-left;i++)if((lines[i]&x)==lines[i])me(me,i+1,left-1,x^lines[i],mask|(U(1)<<i));
  };rec(rec,0,d,1023,0);return out;};
  auto F=gen(5),A=gen(4),B=gen(3);if(F.empty()||A.size()<2||B.empty()){trace();continue;}
  int nf=F.size(),na=A.size(),nb=B.size(),wa=(na+63)/64,words=(nb+63)/64;
  auto contains_of=[&](const vector<Group>& groups,int nw){vector<vector<U>> contains(E,vector<U>(nw));
   for(int i=0;i<(int)groups.size();i++)for(U z=groups[i].mask;z;z&=z-1)contains[low64(z)][i>>6]|=U(1)<<(i&63);
   return contains;};
  auto conA=contains_of(A,wa),conB=contains_of(B,words);
  vector<U> universe(words,~U(0)),univA(wa,~U(0));if(nb%64)universe.back()=(U(1)<<(nb%64))-1;if(na%64)univA.back()=(U(1)<<(na%64))-1;
  vector<int> li(1024,-1);for(int i=0;i<E;i++)li[lines[i]]=i;
  unordered_map<U,int> fi,ai;for(int i=0;i<nf;i++)fi[F[i].mask]=i;for(int i=0;i<na;i++)ai[A[i].mask]=i;
  auto permcode=[](Ar p){U z=0;for(int x=0;x<10;x++)z|=U(p[x])<<(4*x);return z;};
  auto at=[](U p,int x){return int(p>>(4*x)&15);};
  auto compperm=[&](U p,U q){Ar a;for(int x=0;x<10;x++)a[x]=at(p,at(q,x));return permcode(a);};
  auto inv=[&](U p){Ar a;for(int x=0;x<10;x++)a[at(p,x)]=x;return permcode(a);};
  Ar ar; iota(ar.begin(),ar.end(),0);U ident=permcode(ar);
  vector<U> perm;for(auto p:P)perm.push_back(permcode(p));
  vector<vector<int>> maps;
  for(const auto &p:P){vector<int> image(E),dest(nf);for(int i=0;i<E;i++){int m=0;for(int z=lines[i];z;z&=z-1)m|=1<<p[lo(z)];image[i]=li[m];if(image[i]<0)return 2;}
   for(int i=0;i<nf;i++){U m=0;for(U z=F[i].mask;z;z&=z-1)m|=U(1)<<image[low64(z)];auto it=fi.find(m);if(it==fi.end())return 2;dest[i]=it->second;}
   maps.push_back(move(dest));
  }
  vector<Table> tables;
  auto add=[&](int repeat){for(int rep=0;rep<repeat;rep++)for(int vi=0;vi<k;vi++){const auto &v=V[vi];
   vector<Ar> rows;if(!factor(v.pick,rows))return false;
   int support[5][14]={};auto av=v.pick;
   for(int r=0;r<5;r++)for(int x=0;x<10;x++){int c=rows[r][x],b=1<<c;if(!(av[x]&b)||support[r][c])return false;av[x]^=b;support[r][c]=1<<x;}
   auto fm=[&](Group g){int m=0;for(U z=g.mask;z;z&=z-1){int b=1<<v.c[eli[low64(z)]];if(m&b)return 0;m|=b;}
    int p=0;for(int r=0;r<5;r++){int used=0;for(int z=m;z;z&=z-1)used|=support[r][lo(z)];if(!(used&g.uncovered))p|=1<<r;}return p;
   };
   Table t;t.vi=vi;for(auto f:F)t.f.push_back(fm(f));for(auto a:A)t.a.push_back(fm(a));
   vector<uint8_t> bmask;for(auto b:B)bmask.push_back(fm(b));
   for(int j=0;j<32;j++){auto &b=t.bad[j];b=universe;for(int c=0;c<nb;c++)if(bmask[c]&j)b[c>>6]^=U(1)<<(c&63);}
   tables.push_back(move(t));
  }return true;};
  if(!add(reps))return 2;
  bool extra=false;vector<int> fifo,idx(words),comp;
  vector<U> baseA(wa),base(words),after(words),live(words);
  vector<bool> done(nf,false);vector<U> tr(nf);
  auto maskword=[&](const vector<vector<U>> &con,U avoid,int w,U value){for(U z=avoid;z;z&=z-1)value&=~con[low64(z)][w];return value;};
  for(int f=0;f<nf;f++){
   count++;if(done[f])continue;orbits++;done[f]=true;fifo.assign(1,f);tr[f]=ident;
   unordered_set<U> st;
   for(size_t t=0;t<fifo.size();t++)for(size_t j=0;j<maps.size();j++){
    int x=fifo[t],y=maps[j][x];U cand=compperm(perm[j],tr[x]);
    if(!done[y]){done[y]=true;tr[y]=cand;fifo.push_back(y);}
    else if(st.size()<10){U g=compperm(inv(tr[y]),cand);if(g!=ident)st.insert(g);}
   }
   vector<int> key(na);iota(key.begin(),key.end(),0);
   auto root=[&](int x){while(key[x]!=x){key[x]=key[key[x]];x=key[x];}return x;};
   for(U sp:st){vector<int> lm(E);for(int i=0;i<E;i++){int m=0;for(int z=lines[i];z;z&=z-1)m|=1<<at(sp,lo(z));lm[i]=li[m];if(lm[i]<0)return 2;}
    auto image=[&](U z){U m=0;for(;z;z&=z-1)m|=U(1)<<lm[low64(z)];return m;};
    if(image(F[f].mask)!=F[f].mask)return 2;
    for(int i=0;i<na;i++){auto it=ai.find(image(A[i].mask));if(it==ai.end())return 2;int x=root(i),y=root(it->second);if(x!=y)key[max(x,y)]=min(x,y);}
   }
   for(int a=0;a<na;a++)key[a]=root(a);
   comp.clear();for(int w=0;w<wa;w++){baseA[w]=maskword(conA,F[f].mask,w,univA[w]);for(U z=baseA[w];z;z&=z-1)comp.push_back(w*64+low64(z));}
   for(int w=0;w<words;w++)base[w]=maskword(conB,F[f].mask,w,universe[w]);
   for(int a:comp){
    if(key[a]!=a)continue;
    for(int w=0;w<words;w++)after[w]=maskword(conB,A[a].mask,w,base[w]);
    for(int b:comp){
     if(key[b]<a||(A[a].mask&A[b].mask))continue;
     pairs++;
      auto look=[&](bool count_requests){int nlive=0;
       for(int w=0;w<words;w++){U p=maskword(conB,A[b].mask,w,after[w]);live[w]=p;if(p){idx[nlive++]=w;if(count_requests)requests+=pop64(p);}}
       for(const auto &t:tables){if(!nlive)break;int m=permit[t.f[f]][t.a[a]][t.a[b]];if(!m)continue;
        int j=0;
        for(int i=0;i<nlive;i++){int w=idx[i];if((live[w]&=t.bad[m][w]))idx[j++]=w;}
        nlive=j;
       }return nlive;
      };
      int nlive=look(true);if(nlive&&!extra){if(!add(8))return 2;extra=true;nlive=look(false);}
      for(int i=0;i<nlive;i++){int w=idx[i];for(U z=live[w];z;z&=z-1){int c=w*64+low64(z);exacts++;bool pass=false;
       for(int vi=0;vi<k;vi++)if(exact4(V[vi],eli,{F[f],A[a],A[b],B[c]},-1)){
        pass=true;
#ifdef F1_TRACE_EXACT
        cerr<<"EXACTPASS "<<ix<<" "<<F[f].mask<<" "<<A[a].mask<<" "<<A[b].mask<<" "<<B[c].mask<<" -1 "<<vi<<"\n";
#endif
        break;
       }
       if(!pass){fails++;cerr<<"FAIL "<<ix<<" "<<F[f].mask<<" "<<A[a].mask<<" "<<A[b].mask<<" "<<B[c].mask<<" -1\n";}
      }}
    }
   }
  }
  trace();
 }
 cout<<"TOTAL CORES "<<checked<<" FULL "<<count<<" ORBITS "<<orbits<<" PAIRS "<<pairs<<" QUADS "<<requests<<" EXACT "<<exacts<<" FAILURES "<<fails<<"\n";
 if(checked!=limit-start)return 2;
 return fails!=0;
}

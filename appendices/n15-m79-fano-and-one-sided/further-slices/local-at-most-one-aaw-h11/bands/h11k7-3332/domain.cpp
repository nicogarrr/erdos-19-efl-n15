#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <unordered_set>
#include <vector>
using namespace std;
using U=uint32_t; using M=uint16_t;
struct Row{U edges;int inc;};
vector<Row> R; vector<M> rows[5][2]; // second index: if contact 0 must be avoided
vector<array<int,8>> perms;
vector<vector<M>> img;
vector<array<int,7>> AP;
vector<int>E[2],T[2];
vector<U> own[2];
int rid[1<<0];
vector<int> findrow[5];
array<vector<int>,2> PG;
struct Group{int d,exc,n;};
int h,r; vector<Group> spec;
vector<M> allrows; int exception_mode;
uint64_t cases[2][3][3]{};
void make_rows(int m,U e,int i,int n){
  M j=R.size();assert(j<65535);
  R.push_back({e,m});rows[n][0].push_back(j);if(!(m&1))rows[n][1].push_back(j);
  if(n==4)return;
  for(;i<28;i++)if(!(E[1][i]&m))make_rows(m|E[1][i],e|(1u<<i),i+1,n+1);
}
struct Keyhash{size_t operator()(const vector<M>&v)const{size_t s=0;for(M x:v)s=(s*40009)^(x+0x989fe7);return s;}};
struct Candidate{
 const vector<int>& G;const vector<M>& allowed;
 vector<M> minval; vector<vector<int>> mins;
 Candidate(const vector<int>&g,const vector<M>&a):G(g),allowed(a),minval(R.size(),65535),mins(R.size()) {
  for(M x:a){M best=65535;auto& z=mins[x];for(int p:G){M u=img[p][x];if(u<best){best=u;z.clear();}if(u==best)z.push_back(p);}minval[x]=best;}
 }
 vector<M> normal(vector<M> v)const{
   M first=65535;for(M x:v)first=min(first,minval[x]);
   vector<M> b(v.size(),65535),w(v.size());
   for(M x:v)if(minval[x]==first)for(int p:mins[x]){
    for(int i=0;i<(int)v.size();i++)w[i]=img[p][v[i]];
    sort(w.begin(),w.end());if(w<b)b=w;
   }
   return b;
 }
};
vector<pair<int,int>> pack(int side,int n,U forbid){
 if(!n)return {{-1,-1}};
 auto & ts=T[side];auto& os=own[side];vector<pair<int,int>> v;
 for(int i=0;i<(int)ts.size();i++)if(!(os[i]&forbid)){
  if(n==1){v.emplace_back(i,-1);continue;}
  for(int j=i+1;j<(int)ts.size();j++)if(!(os[j]&(forbid|os[i])))v.emplace_back(i,j);
 }
 return v;
}
vector<int> fp[3];
vector<pair<int,int>> aw[3];
array<int,7> rowex{};
void setup_left(){
 int ptr=0;
 for(auto [d,ex,n]:spec)for(int j=0;j<n;j++)rowex[ptr++]=ex;
 assert(ptr==7);
 int em=0;for(int j=0;j<7;j++)if(rowex[j])em|=1<<j;
 assert(__builtin_popcount(em)==2*r);
 fp[0].clear();fp[1].clear();fp[2].clear();aw[0].clear();aw[1].clear();aw[2].clear();
 int j=0;array<pair<int,int>,7>sig;for(auto [d,ex,n]:spec)for(int i=0;i<n;i++)sig[j++]={d,ex};
 vector<array<int,7>> xyz;
 for(auto a:AP){bool ok=true;for(j=0;j<7;j++)if(a[j]!=j && (sig[j].first!=0||sig[a[j]]!=sig[j])){ok=false;break;}if(ok)xyz.push_back(a);}
 auto move=[](int s,const auto&p){int a=0;for(;s;s&=s-1)a|=1<<p[__builtin_ctz(s)];return a;};
 U forbid=0;for(j=0;j<(int)E[0].size();j++)if(E[0][j]==em)forbid=1u<<j;
 for(int p=0;p<=13-h-r;p++)for(auto [x,y]:pack(0,p,forbid)){
  int a=(x<0?0:T[0][x]),b=(y<0?0:T[0][y]);if(b&&a>b)swap(a,b);
  bool ok=true;for(auto g:xyz){int u=move(a,g),v=move(b,g);if(v&&u>v)swap(u,v);if(pair(u,v)<pair(a,b)){ok=false;break;}}
  if(ok)aw[p].emplace_back(a,b);
 }
}
void emit(U edges,const vector<int>&G){
  if(exception_mode){
   vector<vector<int>> m;
   for(M u:allrows)if(R[u].edges){vector<int> v;for(U s=R[u].edges;s;s&=s-1)v.push_back(E[1][__builtin_ctz(s)]);m.push_back(v);}
   bool easy=false;
   if(!r)easy=true;
   else for(int i=0;i<(int)m.size();i++)if(!rowex[i])for(int j=i+1;j<(int)m.size();j++)if(!rowex[j])
    for(int a:m[i])if(!(a&1))for(int b:m[j])if(!(b&1)&&!(a&b))easy=true;
   if(easy)return;
  }
  vector<int>Z;
  for(int i=0;i<7;i++)for(U s=R[allrows[i]].edges;s;s&=s-1)Z.push_back((1<<i)|(E[1][__builtin_ctz(s)]<<7));
  if(r){int x=128;for(int i=0;i<7;i++)if(rowex[i])x|=1<<i;Z.push_back(x);}
  array<int,56> ids{};array<int,256> idx{};for(int k=0;k<(int)T[1].size();k++)idx[T[1][k]]=k;
  for(int q=0;q<=13-h-r;q++)for(auto [x,y]:pack(1,q,edges)){
   auto test=[&](int p,int t){int u=0;for(int s=t;s;s&=s-1)u|=1<<perms[p][__builtin_ctz(s)];return u;};
   int a=x<0?0:T[1][x],b=y<0?0:T[1][y];if(b&&a>b)swap(a,b);
   bool ok=true;for(int g:G){int u=test(g,a),v=test(g,b);if(v&&u>v)swap(u,v);if(pair(u,v)<pair(a,b)){ok=false;break;}}
   if(!ok)continue;
   int p=13-h-r-q;
   for(auto [ta,tb]:aw[p]){
    auto L=Z;
    if(a)L.push_back(a<<7);if(b)L.push_back(b<<7);if(ta)L.push_back(ta);if(tb)L.push_back(tb);
    assert(L.size()==13);sort(L.begin(),L.end());for(int x:L)cout<<x<<' ';cout<<'\n';cases[r][q][p]++;
   }
  }
}
void scan_groups(int at,U used,const vector<int>& G){
 if(at==(int)spec.size()){emit(used,G);return;}
 auto [d,ex,n]=spec[at];
 if(d==0){for(int i=0;i<n;i++)allrows.push_back(0);scan_groups(at+1,used,G);for(int i=0;i<n;i++)allrows.pop_back();return;}
 vector<M> all;for(M x:rows[d][ex])if(!(R[x].edges&used))all.push_back(x);
 Candidate c(G,all);
 unordered_set<vector<M>,Keyhash> old,next;old.insert(vector<M>{});
 for(int i=0;i<n;i++){
  next.clear();
  for(auto& v:old){U s=0;for(M x:v)s|=R[x].edges;
   for(M x:all)if(!(R[x].edges&s)){
    auto w=v;w.push_back(x);next.insert(c.normal(w));
   }
  }
  old.swap(next);
 }
 vector<vector<M>> vfs(old.begin(),old.end());sort(vfs.begin(),vfs.end());
 for(auto& v:vfs){
  vector<int> H;vector<M> u(v.size());
  for(int g:G){for(int i=0;i<n;i++)u[i]=img[g][v[i]];sort(u.begin(),u.end());if(u==v)H.push_back(g);}
  unsigned U=used;for(M x:v){allrows.push_back(x);U|=R[x].edges;}
  scan_groups(at+1,U,H);for(int i=0;i<n;i++)allrows.pop_back();
 }
}
int main(int argc,char**argv){
 ios::sync_with_stdio(false);cin.tie(nullptr);
 assert(argc==3 || argc==4);string counts=argv[1];assert(counts.size()==7);r=atoi(argv[2]);exception_mode=argc==4;
 for(auto x:counts){assert('0'<=x&&x<='4');h+=x-'0';}
 assert(0<=r&&r<=1&&h>=11&&13-h-r>=0);
 for(int n=7;n<=8;n++)for(int i=0;i<n;i++)for(int j=i+1;j<n;j++){
  E[n-7].push_back((1<<i)|(1<<j));
  for(int k=j+1;k<n;k++)T[n-7].push_back((1<<i)|(1<<j)|(1<<k));
 }
 for(int s=0;s<2;s++)for(int t:T[s]){U x=0;for(int i=0;i<(int)E[s].size();i++)if((E[s][i]&t)==E[s][i])x|=1u<<i;own[s].push_back(x);}
 make_rows(0,0,0,0);
 vector<pair<U,M>> index;for(M i=0;i<R.size();i++)index.emplace_back(R[i].edges,i);sort(index.begin(),index.end());
 array<int,8>a{0,1,2,3,4,5,6,7};do{if(!r||a[0]==0)perms.push_back(a);}while(next_permutation(a.begin(),a.end()));
 for(auto p:perms){vector<M> t(R.size());U f[28];for(int j=0;j<28;j++){int e=E[1][j],a=__builtin_ctz(e),b=__builtin_ctz(e&(e-1));f[j]=1u<<(find(E[1].begin(),E[1].end(),(1<<p[a])|(1<<p[b]))-E[1].begin());}
  for(M j=0;j<R.size();j++){U o=0;for(U s=R[j].edges;s;s&=s-1)o|=f[__builtin_ctz(s)];auto k=lower_bound(index.begin(),index.end(),pair<U,M>{o,0});assert(k->first==o);t[j]=k->second;}
  img.push_back(move(t));
 }
 array<int,7>A{0,1,2,3,4,5,6};do{AP.push_back(A);}while(next_permutation(A.begin(),A.end()));
 vector<int> G;for(int p=0;p<(int)perms.size();p++)G.push_back(p);
 auto run=[&](int x,int y){spec.clear();for(int s=4;s>=0;s--)for(int ex=1;ex>=0;ex--){int m=0;for(int i=0;i<7;i++)if(counts[i]-'0'==s && (i==x||i==y)==ex)m++;if(m)spec.push_back({s,ex,m});}setup_left();scan_groups(0,0,G);};
 if(!r)run(-1,-1);else for(int i=0;i<7;i++)if(counts[i]<'4'&&(i==0||counts[i]!=counts[i-1]))for(int j=i+1;j<7;j++)if(j==i+1||counts[j]!=counts[j-1])run(i,j);
 for(int q=0;q<=13-h-r;q++){int p=13-h-r-q;cerr<<r<<' '<<q<<' '<<p<<' '<<cases[r][q][p]<<'\n';}
}

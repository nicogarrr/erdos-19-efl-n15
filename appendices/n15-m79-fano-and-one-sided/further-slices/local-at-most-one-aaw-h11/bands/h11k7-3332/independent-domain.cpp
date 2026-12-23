#include <algorithm>
#include <array>
#include <cassert>
#include <iostream>
#include <map>
#include <set>
#include <vector>
using namespace std;
using Word=unsigned;
using Row=vector<int>;
using Key=vector<Row>;
vector<int> e;
vector<array<int,8>> perm;
vector<array<int,28>> emap;
vector<Row> row[5];
vector<int> apure,wpure;
vector<array<int,7>> aperms;
int h,r;bool exceptions;
string sizes;
struct Lay{
 vector<int> d,x;vector<vector<int>> block;
 set<Key> seen;set<array<int,13>> out;
 Key rows;
 static Word m(const Row&S){Word u=0;for(int v:S)u|=1u<<v;return u;}
 Row act(const Row&v,int p){Row t;for(int j:v)t.push_back(emap[p][j]);sort(t.begin(),t.end());return t;}
 vector<Row> images(const Key&Z,const vector<int>&b,int p){vector<Row> z;for(int i:b)z.push_back(act(Z[i],p));sort(z.begin(),z.end());return z;}
 bool standard_has_deferral(){
  if(!r)return true;
  for(int i=0;i<4;i++)for(int j=i+1;j<4;j++)if(!x[i]&&!x[j]){
   vector<int> rest;for(int z=0;z<4;z++)if(z!=i&&z!=j)rest.push_back(z);
   bool late=false;for(int a:rows[rest[0]])for(int b:rows[rest[1]])if(!(e[a]&e[b]))late=true;
   if(late)for(int a:rows[i])for(int b:rows[j])if(!(1&(e[a]|e[b]))&&!(e[a]&e[b]))return true;
  }
  return false;
 }
 template<size_t N> int move(int m,const array<int,N>&p){int z=0;for(int i=0;i<(int)N;i++)if(m>>i&1)z|=1<<p[i];return z;}
 Word proj(int t){Word q=0;for(int j=0;j<28;j++)if((e[j]&t)==e[j])q|=1u<<j;return q;}
 vector<vector<int>> packs(const vector<int>&T,int k,Word forbid){
  vector<vector<int>> A;if(!k){A.push_back({});return A;}
  for(size_t i=0;i<T.size();i++)if(!(proj(T[i])&forbid)){
   if(k==1){A.push_back({T[i]});continue;}
   for(size_t j=i+1;j<T.size();j++)if(!(proj(T[j])&(forbid|proj(T[i]))))A.push_back({T[i],T[j]});
  }
  return A;
 }
 bool canonicalA(const vector<int>&z){
  for(auto g:aperms){bool ok=true;
   for(int i=0;i<7;i++)if(i!=g[i]&&(d[i]||d[g[i]]||x[i]!=x[g[i]])){ok=false;break;}
   if(ok){vector<int> v;for(int t:z)v.push_back(move(t,g));sort(v.begin(),v.end());if(v<z)return false;}
  }
  return true;
 }
 void complete(){
  if(exceptions&&standard_has_deferral())return;
  // Canonicalize the larger (unordered-row) orbits independently from the
  // generator: enumerate labeled row orbits first, then take images here.
  vector<int> G(perm.size());for(int i=0;i<(int)G.size();i++)G[i]=i;
  Key C(7);
  for(auto b:block){
   vector<Row> best=images(rows,b,G[0]);vector<int> H;
   for(int p:G){auto z=images(rows,b,p);if(z<best){best=z;H.clear();}if(z==best)H.push_back(p);}
   for(int j=0;j<(int)b.size();j++)C[b[j]]=best[j];G.swap(H);
  }
  if(!seen.insert(C).second)return;
  G.clear();for(int p=0;p<(int)perm.size();p++){
   bool ok=true;for(auto b:block){vector<Row> Z;for(int j:b)Z.push_back(C[j]);if(images(C,b,p)!=Z){ok=false;break;}}
   if(ok)G.push_back(p);
  }
  Word wd=0;int aaw=0;vector<int> base;
  for(int i=0;i<7;i++){
   if(x[i])aaw|=1<<i;
   for(int j:C[i]){base.push_back((e[j]<<7)|(1<<i));wd|=1u<<j;}
  }
  if(aaw)base.push_back(aaw|128);
  Word ad=aaw?proj(aaw):0;
  for(int q=0;q<=13-h-r;q++){
   int p=13-h-r-q;vector<vector<int>> ap;
   for(const auto& z:packs(apure,p,ad))if(canonicalA(z))ap.push_back(z);
   for(const auto& w:packs(wpure,q,wd)){
    bool ok=true;for(int g:G){vector<int> ww;for(int t:w)ww.push_back(move(t,perm[g]));sort(ww.begin(),ww.end());if(ww<w){ok=false;break;}}
    if(ok)for(const auto& a:ap){auto L=base;L.insert(L.end(),a.begin(),a.end());for(int t:w)L.push_back(t<<7);sort(L.begin(),L.end());assert(L.size()==13);array<int,13> key;copy(L.begin(),L.end(),key.begin());assert(out.insert(key).second);}
   }
  }
 }
 void rec(int i,Word busy,const vector<int>&G){
  if(i==7){complete();return;}
  if(!d[i]){rec(i+1,busy,G);return;}
  for(const auto& v:row[d[i]]){
   if(m(v)&busy)continue;
   bool ok=true;if(x[i])for(int v0:v)if(e[v0]&1)ok=false;
   if(!ok)continue;
   vector<int>K;
   for(int p:G){auto w=act(v,p);if(w<v){ok=false;break;}if(w==v)K.push_back(p);}
   if(ok){rows[i]=v;rec(i+1,busy|m(v),K);}
  }
 }
 void run(int u,int v,vector<int> const&G){
  d.clear();x.clear();block.clear();seen.clear();out.clear();rows=Key(7);
  for(int s=4;s>=0;s--)for(int b=1;b>=0;b--){vector<int>B;for(int i=0;i<7;i++)if(sizes[i]-'0'==s&&int(i==u||i==v)==b){B.push_back(d.size());d.push_back(s);x.push_back(b);}if(!B.empty())block.push_back(B);}
  rec(0,0,G);
  for(const auto& Z:out){for(int i:Z)cout<<i<<' ';cout<<'\n';}
  cerr<<"projection "<<u<<' '<<v<<": "<<seen.size()<<" W mark blocks, "<<out.size()<<" full cases\n";
 }
};
void matchings(int i,int M,Row&S){
 row[S.size()].push_back(S);
 if(S.size()==4)return;
 for(;i<28;i++)if(!(e[i]&M)){S.push_back(i);matchings(i+1,M|e[i],S);S.pop_back();}
}
int main(int argc,char**argv){
 assert(argc==3||argc==4);sizes=argv[1];assert(sizes.size()==7);for(char x:sizes)h+=x-'0';r=atoi(argv[2]);exceptions=argc==4;
 for(int i=0;i<8;i++)for(int j=i+1;j<8;j++)e.push_back(1<<i|1<<j);
 for(int m=0;m<256;m++)if(__builtin_popcount(unsigned(m))==3){wpure.push_back(m);if(m<128)apure.push_back(m);}
 array<int,7>a{0,1,2,3,4,5,6};do{aperms.push_back(a);}while(next_permutation(a.begin(),a.end()));
 array<int,8>b{0,1,2,3,4,5,6,7};do{if(r&&b[0]!=0)continue;perm.push_back(b);array<int,28>im{};for(int i=0;i<28;i++){int q=0;for(int j=0;j<8;j++)if(e[i]>>j&1)q|=1<<b[j];im[i]=find(e.begin(),e.end(),q)-e.begin();}emap.push_back(im);}while(next_permutation(b.begin(),b.end()));
 Row t;matchings(0,0,t);vector<int> G(perm.size());for(int i=0;i<(int)G.size();i++)G[i]=i;
 Lay L;
 if(!r)L.run(-1,-1,G);
 else{set<pair<char,char>> S;for(int i=0;i<7;i++)for(int j=i+1;j<7;j++)if(sizes[i]!='4'&&S.emplace(sizes[i],sizes[j]).second)L.run(i,j,G);}
}

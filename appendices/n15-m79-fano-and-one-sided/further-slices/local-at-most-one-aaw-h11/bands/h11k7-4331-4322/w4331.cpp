#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <functional>
#include <iostream>
#include <vector>
using namespace std;
using U=uint64_t;
int A[4]={3,12,48,192};int B[2][4]={{9,6,144,96},{129,6,24,96}};
// B[1] fourth is the final pair (5,6); entries are unordered row marks.
vector<int>E,T;
struct Result{int a,b,c;vector<int>C;array<int,8>R;};
struct Case{U pure;int S;array<int,3>F,G;array<int,8>R;
 vector<int>L,Col,D,adj,grp;array<int,8>used,M;
 Case(U p,const array<int,3>& f,const array<int,3>& g,int s):pure(p),S(s),F(f),G(g){R.fill(-1);}
 bool reserve(){
  vector<int>W;for(int w=1;w<8;w++)W.push_back(w);
  sort(W.begin(),W.end(),[&](int u,int v){return __builtin_popcount(used[u])>__builtin_popcount(used[v]);});
  M.fill(0);int in=0;for(int i=0;i<8;i++){M[Col[i]]++;in|=1<<Col[i];}
  R.fill(-1);const int need=3,minh=7;
  function<bool(int,int,int)> go=[&](int i,int n,int h){
   if(n==need)return __builtin_popcount(h|in)>=minh;
   if((int)W.size()-i<need-n)return false;
   int w=W[i],can=255^used[w];
   for(int fresh=1;fresh>=0;fresh--)for(unsigned x=can;x;x&=x-1){int c=__builtin_ctz(x);if(bool(!((h|in)>>c&1))!=fresh||M[c]>=4)continue;
    M[c]++;R[w]=c;if(go(i+1,n+1,h|1<<c))return true;M[c]--;R[w]=-1;
   }
   return go(i+1,n,h);
  };
  return go(0,0,0);
 }
 bool colour(unsigned left,int top){
  if(!left)return reserve();int k=-1,best=10000,allow=0;
  for(unsigned x=left;x;x&=x-1){int i=__builtin_ctz(x),no=0;for(unsigned s=L[i];s;s&=s-1)no|=used[__builtin_ctz(s)];if(i<8)for(int j=0;j<8;j++)if(grp[j]==grp[i]&&Col[j]>=0)no|=1<<Col[j];int pos=255^no;if(!pos)return false;int score=__builtin_popcount(pos)*32-D[i];if(score<best){best=score;k=i;allow=pos;}}
  allow&=(1<<min(8,top+1))-1;
  for(;allow;allow&=allow-1){int bit=allow&-allow,c=__builtin_ctz(bit);Col[k]=c;for(unsigned s=L[k];s;s&=s-1)used[__builtin_ctz(s)]^=bit;
   if(colour(left^(1U<<k),max(top,c+1)))return true;
   for(unsigned s=L[k];s;s&=s-1)used[__builtin_ctz(s)]^=bit;Col[k]=-1;
  }
  return false;
 }
 bool solve(Result&ret){
  for(int a=0;a<4;a++)if(!(A[a]&1))for(int b=0;b<4;b++)if(a!=b)for(int c=0;c<3;c++)if(!(A[b]&G[c])){
   L.clear();for(int i=0;i<4;i++)if(i!=a&&i!=b)L.push_back(A[i]);for(int f:F)L.push_back(f);for(int i=0;i<3;i++)if(i!=c)L.push_back(G[i]);L.push_back(S);grp={0,0,1,1,1,2,2,3};
   vector<int>Q;for(U x=pure;x;x&=x-1){int t=T[__builtin_ctzll(x)];Q.push_back(t);L.push_back(t);}
   for(int e:E)if(e!=S&&find(A,A+4,e)==A+4&&find(F.begin(),F.end(),e)==F.end()&&find(G.begin(),G.end(),e)==G.end()&&none_of(Q.begin(),Q.end(),[&](int t){return (e&t)==e;}))L.push_back(e);
   Col.assign(L.size(),-1);D.assign(L.size(),0);used.fill(0);for(unsigned i=0;i<L.size();i++)for(int l:L)D[i]+=bool(l&L[i]);
   if(colour((1U<<L.size())-1,0)){ret={a,b,c,Col,R};return true;}
  }
  return false;
 }
};
int main(){for(int a=0;a<8;a++)for(int b=a+1;b<8;b++){E.push_back((1<<a)|(1<<b));for(int c=b+1;c<8;c++)T.push_back((1<<a)|(1<<b)|(1<<c));}U p;int s;array<int,3>F,G;int good=0,bad=0;while(cin>>p>>F[0]>>F[1]>>F[2]>>G[0]>>G[1]>>G[2]>>s){Case C(p,F,G,s);Result R{};cout<<p;for(int v:F)cout<<' '<<v;for(int v:G)cout<<' '<<v;cout<<' '<<s<<' ';if(C.solve(R)){good++;cout<<R.a<<R.b<<R.c<<' ';for(int x:R.C)cout<<x;cout<<' ';for(int x:R.R)if(x<0)cout<<'-';else cout<<x;cout<<endl;}else{bad++;cout<<"FAIL"<<endl;}}cerr<<"good="<<good<<" fail="<<bad<<endl;return bad!=0;}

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
struct Result{int a,b,c,d;vector<int>C;array<int,8>R;};
struct Case{int type,contact,q,extra,extra2,extra3;U pure;int G;array<int,8>R;
 vector<int>L,Col,D,adj;array<int,8>used,M;
 Case(int type,U pure,int q,int contact,int extra,int extra2,int extra3):type(type),contact(contact),q(q),extra(extra),extra2(extra2),extra3(extra3),pure(pure){R.fill(-1);}
 bool reserve(){
  vector<int>W;for(int w=0;w<8;w++)if(w!=contact&&!((contact==8?extra:((extra&extra2)|(extra&extra3)|(extra2&extra3)))>>w&1))W.push_back(w);
  sort(W.begin(),W.end(),[&](int u,int v){return __builtin_popcount(used[u])>__builtin_popcount(used[v]);});
  M.fill(0);int in=0;for(int i=0;i<7;i++){M[Col[i]]++;in|=1<<Col[i];}
  R.fill(-1);const int need=2,minh=6;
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
  for(unsigned x=left;x;x&=x-1){int i=__builtin_ctz(x),no=0;for(unsigned s=L[i];s;s&=s-1)no|=used[__builtin_ctz(s)];if(i<4&&Col[i^1]>=0)no|=1<<Col[i^1];int pos=255^no;if(!pos)return false;int score=__builtin_popcount(pos)*32-D[i];if(score<best){best=score;k=i;allow=pos;}}
  allow&=(1<<min(8,top+1))-1;
  for(;allow;allow&=allow-1){int bit=allow&-allow,c=__builtin_ctz(bit);Col[k]=c;for(unsigned s=L[k];s;s&=s-1)used[__builtin_ctz(s)]^=bit;
   if(colour(left^(1U<<k),max(top,c+1)))return true;
   for(unsigned s=L[k];s;s&=s-1)used[__builtin_ctz(s)]^=bit;Col[k]=-1;
  }
  return false;
 }
 bool solve(Result&ret){
  auto Rb=B[type];int forbidden=(contact==8?0:1<<contact);
  for(int a=0;a<4;a++)for(int b=0;b<4;b++)if(!(A[a]&Rb[b])&&!((A[a]|Rb[b])&forbidden)&&(contact==8||!((extra&extra2&extra3)&~(A[a]|Rb[b]|forbidden))))
   for(int c=0;c<4;c++)for(int d=0;d<4;d++)if(a!=c&&b!=d&&!(A[c]&Rb[d])){
    L.clear();for(int i=0;i<4;i++)if(i!=a&&i!=c)L.push_back(A[i]);for(int i=0;i<4;i++)if(i!=b&&i!=d)L.push_back(Rb[i]);L.push_back(extra);L.push_back(extra2);L.push_back(extra3);
    vector<int>Q;for(U x=pure;x;x&=x-1){int t=T[__builtin_ctzll(x)];Q.push_back(t);L.push_back(t);}
    for(int e:E)if(e!=extra&&e!=extra2&&e!=extra3&&find(A,A+4,e)==A+4&&find(Rb,Rb+4,e)==Rb+4&&none_of(Q.begin(),Q.end(),[&](int t){return (e&t)==e;}))L.push_back(e);
    Col.assign(L.size(),-1);D.assign(L.size(),0);used.fill(0);for(unsigned i=0;i<L.size();i++)for(int l:L)D[i]+=bool(l&L[i]);
    if(colour((1U<<L.size())-1,0)){ret={a,b,c,d,Col,R};return true;}
   }
  return false;
 }
};
int main(){for(int a=0;a<8;a++)for(int b=a+1;b<8;b++){E.push_back((1<<a)|(1<<b));for(int c=b+1;c<8;c++)T.push_back((1<<a)|(1<<b)|(1<<c));}int t,q,c,e,f,m;U p;int good=0,bad=0;while(cin>>t>>p>>q>>c>>e>>f>>m){Case C(t,p,q,c,e,f,m);Result R{};cout<<t<<' '<<p<<' '<<q<<' '<<c<<' '<<e<<' '<<f<<' '<<m<<' ';if(C.solve(R)){good++;cout<<R.a<<R.b<<R.c<<R.d<<' ';for(int x:R.C)cout<<x;cout<<' ';for(int x:R.R)if(x<0)cout<<'-';else cout<<x;cout<<endl;}else{bad++;cout<<"FAIL"<<endl;}}cerr<<"good="<<good<<" fail="<<bad<<endl;return bad!=0;}

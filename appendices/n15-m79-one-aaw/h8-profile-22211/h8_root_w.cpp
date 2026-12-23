#include <algorithm>
#include <array>
#include <cstdint>
#include <iostream>
#include <string>
#include <vector>
using namespace std;
using U=uint64_t;
vector<int>E,T;vector<unsigned> own;
vector<int> L,C,weight; array<int,8> occ;
long nodes;
int root;
void setcol(int l,int c){while(l){int i=__builtin_ctz(l);l&=l-1;occ[i]^=1<<c;}}
int forb(int l){int f=0;while(l){int i=__builtin_ctz(l);l&=l-1;f|=occ[i];}return f;}
bool rec(int n){
  if(++nodes>500000)return false;
  int free=0;for(int v=0;v<8;v++)if(v!=root&&!(occ[v]&128))free++;
  if(!free)return false; if(!n)return true;
  int ix=-1,mx=-1, F=0;
  for(int i=8;i<(int)L.size();i++)if(C[i]<0){int f=forb(L[i]);if(f==255)return false;
    int sc=32*__builtin_popcount((unsigned)f)+weight[i];if(sc>mx){ix=i;mx=sc;F=f;}}
  for(int c=0;c<8;c++)if(!(F>>c&1)){
    C[ix]=c;setcol(L[ix],c);if(rec(n-1))return true;setcol(L[ix],c);C[ix]=-1;
  }
  return false;
}
int main(){
 for(int l=0;l<256;l++)if(__builtin_popcount((unsigned)l)==2)E.push_back(l);else if(__builtin_popcount((unsigned)l)==3)T.push_back(l);
 for(int t:T){unsigned o=0;for(int i=0;i<28;i++)if((t&E[i])==E[i])o|=1u<<i; own.push_back(o);}
 int q,h,n; U pack;unsigned marks;string ignored;long maxn=0;array<int,5> counts{};
 while(cin>>q>>h>>pack>>marks>>n>>ignored){
  L.clear();unsigned used=0;
  for(int i=0;i<28;i++)if(marks>>i&1)L.push_back(E[i]);
  for(int i=0;i<56;i++)if(pack>>i&1){L.push_back(T[i]);used|=own[i];}
  for(int i=0;i<28;i++)if(!((marks|used)>>i&1))L.push_back(E[i]);
  weight.assign(L.size(),0);for(size_t i=0;i<L.size();i++)for(size_t j=0;j<i;j++)if(L[i]&L[j]){weight[i]++;weight[j]++;}
  for(root=0;root<8;root++){
   int k=0;
   for(int i=0;i<8&&k<4;i++)for(int j=i+1;j<8&&k<4;j++)if(!(L[i]&L[j])){
    occ.fill(0);occ[root]|=128;C.assign(L.size(),-1);int slot=0;
    for(int b=0;b<8;b++){C[b]=(b==j?C[i]:slot++);setcol(L[b],C[b]);}nodes=0;
    if(rec((int)L.size()-8)){k++;cout<<pack<<' '<<marks<<' '<<root<<' '<<i<<' '<<j<<' ';for(int c:C)cout<<c;cout<<'\n';}
    maxn=max(maxn,nodes);
   }
   counts[k]++;
   if(k<4)cerr<<"SHORT "<<pack<<' '<<marks<<' '<<root<<' '<<k<<'\n';
  }
 }
 for(int i=0;i<=4;i++)cerr<<i<<' '<<counts[i]<<'\n';cerr<<"maxnodes "<<maxn<<'\n';
}

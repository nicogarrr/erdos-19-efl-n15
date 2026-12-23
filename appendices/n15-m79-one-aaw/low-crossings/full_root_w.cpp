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
int root,h;
void setcol(int l,int c){while(l){int i=__builtin_ctz(l);l&=l-1;occ[i]^=(1<<c);}}
int forb(int l){int f=0;while(l){int i=__builtin_ctz(l);l&=l-1;f|=occ[i];}return f;}
int missing_global(){int m=0;for(int c:occ)m|=255^c;return m;}
bool rec(int n){
  nodes++;
  if(__builtin_popcount(missing_global() & ((127<<h)&127))<7-h)return false;
  if(n==0){int free=0;for(int v=0;v<8;v++)if(v!=root&&!(occ[v]&128))free++;return free>=max(1,h-2);}
  int ix=-1,mx=-1, F=0;
  for(int i=h;i<(int)L.size();i++)if(C[i]<0){int f=forb(L[i]);if(f==255)return false;
    int sc=32*__builtin_popcount((unsigned)f)+weight[i];if(sc>mx){ix=i;mx=sc;F=f;}}
  for(int c=0;c<8;c++)if(!(F>>c&1)){
    C[ix]=c;setcol(L[ix],c);if(rec(n-1))return true;setcol(L[ix],c);C[ix]=-1;
  }
  return false;
}
int main(){
 for(int l=0;l<256;l++)if(__builtin_popcount((unsigned)l)==2)E.push_back(l);else if(__builtin_popcount((unsigned)l)==3)T.push_back(l);
 for(int t:T){unsigned o=0;for(int i=0;i<28;i++)if((t&E[i])==E[i])o|=1u<<i; own.push_back(o);}
 int q,n; U pack;unsigned marks;string orig;array<long,9> ct{},fix{},fail{};long maxn=0;
 while(cin>>q>>h>>pack>>marks>>n>>orig){
  L.clear();unsigned used=0;
  for(int i=0;i<28;i++)if(marks>>i&1)L.push_back(E[i]);
  for(int i=0;i<56;i++)if(pack>>i&1){L.push_back(T[i]);used|=own[i];}
  for(int i=0;i<28;i++)if(!((marks|used)>>i&1))L.push_back(E[i]);
  weight.assign(L.size(),0);for(size_t i=0;i<L.size();i++)for(size_t j=0;j<i;j++)if(L[i]&L[j]){weight[i]++;weight[j]++;}
  int markcols=0;occ.fill(0);
  for(size_t i=0;i<L.size();i++){
    if((int)i<h)markcols|=1<<(orig[i]-'0');setcol(L[i],orig[i]-'0');
  }
  auto standard=occ;
  for(root=0;root<8;root++){
   ct[q]++;occ=standard;int m=missing_global()&~markcols; int f=m&~occ[root];
   bool base_ok=false;for(int i=0;i<8;i++)if((f>>i&1)&&__builtin_popcount((unsigned)m)==8-h){int misses=0;for(int v:occ)misses+=!(v>>i&1);if(misses>=max(2,h-1))base_ok=true;}if(base_ok)continue;
   occ.fill(0);occ[root]|=128;C.assign(L.size(),-1);for(int i=0;i<h;i++){C[i]=i;setcol(L[i],i);}nodes=0;
   if(rec((int)L.size()-h)){fix[q]++;cout<<q<<' '<<h<<' '<<pack<<' '<<marks<<' '<<root<<' ';for(int c:C)cout<<c;cout<<'\n';}
   else {fail[q]++;cerr<<"FAIL "<<q<<' '<<h<<' '<<pack<<' '<<marks<<' '<<root<<'\n';}
   maxn=max(maxn,nodes);
  }
 }
 for(int q=1;q<=8;q++)cerr<<q<<' '<<ct[q]<<' '<<fix[q]<<' '<<fail[q]<<'\n';cerr<<"maxnodes "<<maxn<<'\n';
 return any_of(fail.begin(),fail.end(),[](long v){return v>0;})?3:0;
}

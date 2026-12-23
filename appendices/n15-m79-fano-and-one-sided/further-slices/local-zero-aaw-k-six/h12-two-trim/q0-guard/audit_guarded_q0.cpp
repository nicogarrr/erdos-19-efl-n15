// Stand-alone replay for q=0, four double rows and two singleton rows.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <map>
#include <set>
#include <string>
#include <vector>
using namespace std;
using U=uint32_t; using V=uint64_t;
struct W {V equal; U fused;};
int main(int argc,char**argv){
 assert(argc==2); ifstream in(argv[1]);assert(in);
 array<int,28> e{};array<int,256> idx{};
 for(int x=0,j=0;x<256;x++)if(__builtin_popcount(unsigned(x))==2){e[j]=x;idx[x]=j++;}
 map<U,vector<W>> table;map<U,int> sizes;int q,h,n;U pure,m;string s;long witnessed=0,patterns=0;
 while(in>>q>>h>>pure>>m>>n>>s){
  assert(q==0&&h==10&&pure==0&&m<(1u<<28)&&__builtin_popcount(m)==10&&n>0);
  if(sizes.count(m))assert(sizes.at(m)==n);else sizes[m]=n;
  auto &table_m=table[m];if(s=="-")continue;
  assert(s.size()==28); int line[28],i=0; U support=0;
  for(int k=0;k<28;k++)if(m>>k&1){line[i++]=e[k];support|=e[k];}
  for(int k=0;k<28;k++)if(!(m>>k&1))line[i++]=e[k];
  int used[8]{},num[9]{},first[9]{};V equal=0;U fused=0;
  for(int k=0;k<28;k++){
   int c=s[k]-'0';assert(0<=c&&c<=8);
   for(int v=0;v<8;v++)if(line[k]>>v&1){assert(!(used[v]>>c&1));used[v]|=1<<c;}
   if(k<10){ if(num[c]==0)first[c]=k;else{assert(num[c]==1);int j=first[c];equal|=1ull<<(9*j-j*(j-1)/2+k-j-1);fused|=(1u<<j)|(1u<<k);}num[c]++; }
  }
  assert(__builtin_popcountll(equal)==2&&__builtin_popcount(fused)==4);
  int special=-1;for(int c=0;c<9;c++)if(num[c]==0){assert(special==-1);special=c;}
  assert(special>=0); int abs=0;for(int v=0;v<8;v++)if(!(used[v]>>special&1))abs|=1<<v;
  assert(abs&&(abs|support)==255);table_m.push_back({equal,fused});witnessed++;
 }
 assert(in.eof());
 vector<array<U,28>> transforms;array<int,8> p={0,1,2,3,4,5,6,7};
 do{array<U,28> a{};for(int j=0;j<28;j++){int out=0;for(int v=0;v<8;v++)if(e[j]>>v&1)out|=1<<p[v];a[j]=1u<<idx[out];}transforms.push_back(a);}while(next_permutation(p.begin(),p.end()));
 vector<bool> seen(1u<<28);long labelled=0;
 for(auto &[m,ws]:table){
  vector<int> marked;vector<int> src;for(int j=0;j<28;j++)if(m>>j&1){marked.push_back(e[j]);src.push_back(j);}
  vector<U> orbit;orbit.reserve(transforms.size());for(const auto&a:transforms){U x=0;for(int j:src)x|=a[j];orbit.push_back(x);}
  sort(orbit.begin(),orbit.end());orbit.erase(unique(orbit.begin(),orbit.end()),orbit.end());
  assert(int(orbit.size())==sizes.at(m));for(U z:orbit){assert(!seen[z]);seen[z]=true;} labelled+=orbit.size();
  array<array<V,10>,10> pair{};int pos=0;
  for(int i=0;i<10;i++)for(int j=i+1;j<10;j++,pos++)if(!(marked[i]&marked[j]))pair[i][j]=1ull<<pos;
  // At a complete four-pair pattern both remaining marks are singles,
  // whether visited before the final pair or not.
  auto signed_visit=[&](auto&& self,int i,int n,U done,U singles,V conflict)->void{
   if(n==4){singles|=1023u^done;assert(__builtin_popcount(singles)==2);assert(any_of(ws.begin(),ws.end(),[&](W w){return !(w.equal&conflict)&&__builtin_popcount(w.fused&singles)<=1;}));patterns++;return;}
   while(i<10&&(done>>i&1))i++;
   if(i==10)return;
   if(__builtin_popcount(singles)<2)self(self,i+1,n,done|(1u<<i),singles|(1u<<i),conflict);
   for(int j=i+1;j<10;j++)if(!(done>>j&1)&&pair[i][j])self(self,i+1,n+1,done|(1u<<i)|(1u<<j),singles,conflict|pair[i][j]);
  };
  signed_visit(signed_visit,0,0,0,0,0);
 }
 assert(labelled==13123110&&table.size()==663);
 cout<<"PASS: "<<table.size()<<" distinct orbits, "<<labelled<<" labelled marked sets, "<<patterns<<" row patterns with guard, "<<witnessed<<" literal W palettes\n";
}

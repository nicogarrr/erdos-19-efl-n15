// Literal controls for negative/positive supplement contrasts.
// Usage: control A B C fixtures.txt expected_pass {0,1} < CAP4_BANK
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <cstdlib>
#include <fstream>
#include <iostream>
#include <numeric>
#include <vector>
using namespace std;
using U=uint64_t;using Ar=array<int,10>;
int pc(int a){return __builtin_popcount((unsigned)a);}
int lo(int a){return __builtin_ctz((unsigned)a);}
int low64(U a){return __builtin_ctzll(a);}
struct Variant{vector<int> c;Ar pick;};
#include "starter/f1_three_heavy_exact.inc"
struct Fixture {array<U,3> g;array<int,2> r;};
int main(int argc,char**argv){
 if(argc!=6)return 2;
 const array<int,3> counts={atoi(argv[1]),atoi(argv[2]),atoi(argv[3])};
 for(int r:counts)if(r<2||r>4)return 2;
 int expected=atoi(argv[5]);if(expected<0||expected>1)return 2;
 ifstream file(argv[4]);if(!file)return 2;
 vector<vector<Fixture>> fixtures(4919);
 int ix,F=0;
 while(file>>ix){
  Fixture f;if(ix<0||ix>=4919||!(file>>f.g[0]>>f.g[1]>>f.g[2]>>f.r[0]>>f.r[1]))return 2;
  fixtures[ix].push_back(f);F++;
 }
 if(!file.eof()||!F)return 2;
 int n;if(!(cin>>n)||n!=4919)return 2;
 int have=0,checked=0;
 for(ix=0;ix<n;ix++){
  int e,k;if(!(cin>>e>>k)||e<1||e>45||k<1)return 2;
  vector<int> line(e),eligible(e);iota(eligible.begin(),eligible.end(),0);
  for(int& l:line)if(!(cin>>l)||l<0||l>1023||pc(l)<2||pc(l)>3)return 2;
  vector<Variant> V(k);
  for(auto &v:V){v.c.resize(e);for(int &x:v.c)if(!(cin>>x)||x<0||x>=14)return 2;for(int &x:v.pick)if(!(cin>>x)||x<0||x>=16384||pc(x)!=5)return 2;}
  for(const Fixture& f:fixtures[ix]){
   U taken=0;array<int,3> genuine={1023,1023,1023};
   for(int r=0;r<3;r++){
    U m=f.g[r];
    if(m>>e||__builtin_popcountll(m)!=counts[r]||(m&taken))return 2;
    taken|=m;
    for(;m;m&=m-1){int l=line[low64(m)];if((genuine[r]&l)!=l)return 2;genuine[r]^=l;}
   }
   if(f.r[0]<0 && f.r[1]>=0)return 2;
   int requests=0;
   for(int i:f.r){if(i< -1 || i>=e)return 2;if(i>=0){U bit=U(1)<<i;if(taken&bit)return 2;taken|=bit;requests++;}}
   bool ok=false;for(const auto &v:V)if(exact(v,eligible,f.g,genuine,requests,f.r.data(),nullptr)){ok=true;break;}
   checked++;have+=ok;
   if(ok!=bool(expected)){cerr<<"MISMATCH "<<ix<<' '<<f.g[0]<<' '<<f.g[1]<<' '<<f.g[2]<<' '<<f.r[0]<<' '<<f.r[1]<<' '<<ok<<'\n';}
  }
 }
 cout<<"FIXTURES "<<checked<<" COVERED "<<have<<" EXPECTED "<<expected<<'\n';
 return checked!=F||have!=(expected?F:0);
}

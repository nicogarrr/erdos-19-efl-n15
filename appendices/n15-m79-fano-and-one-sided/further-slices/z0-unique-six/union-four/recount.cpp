#include <algorithm>
#include <array>
#include <bit>
#include <chrono>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <unordered_map>
#include <unordered_set>
#include <vector>
#include <traces.h>
using Row=std::array<uint16_t,7>;
using Key=std::array<uint16_t,13>;
struct KH { size_t operator()(Key const& k) const { uint64_t h=0;for(auto q:k)h=(h<<6)^(h>>2)^q^0x9e3779b9u;return h;} };

Key key(Row row, int k){
  // Independent canonical labelling: sparse Traces, roles ordered pair/extra/point,
  // adjacency extracted from the actual coloured incidence graph.
  int n=20+k, off=6+k;
  sparsegraph sg={},canon={};
  size_t v[32];int d[32], edges[128];
  sg.nv=n; sg.v=v; sg.d=d; sg.e=edges;sg.vlen=sg.dlen=32;sg.elen=128;
  int lab[32],ptn[32],orbits[32];int p=0;
  for(int i=0;i<n;i++){
   lab[i]=i;ptn[i]=1;v[i]=p;
   if(i<6){edges[p++]=off+2*i;edges[p++]=off+2*i+1;}
   else if(i<off){auto r=row[i-6];for(int j=0;j<14;j++)if(r>>j&1)edges[p++]=off+j;}
   else{int j=i-off;if(j<12)edges[p++]=j/2;for(int u=0;u<k;u++)if(row[u]>>j&1)edges[p++]=6+u;}
   d[i]=p-v[i];
  }
  ptn[5]=ptn[off-1]=ptn[n-3]=ptn[n-2]=ptn[n-1]=0;sg.nde=p;
  DEFAULTOPTIONS_TRACES(options);options.getcanon=TRUE;options.defaultptn=FALSE;TracesStats st={};
  Traces(&sg,lab,ptn,orbits,&options,&st,&canon);
  if(st.errstatus)throw std::runtime_error("Traces failed");
  Key z{};
  for(int a=0;a<off;a++)for(int j=0;j<canon.d[a];j++){
   int x=canon.e[canon.v[a]+j]-off;if(x<0||x>=14)throw std::runtime_error("role partition lost");z[a]|=1u<<x;
  }
  std::sort(z.begin(),z.begin()+6);std::sort(z.begin()+6,z.begin()+off);SG_FREE(canon);
  return z;
}


int main(int argc,char** argv){
 if(argc!=5)return 2;int A=std::stoi(argv[1]),B=std::stoi(argv[2]),S=std::stoi(argv[3]),left=7-A-B+S;
 if(A<1||A>5||B<1||B>A||(S!=0&&S!=1)||left<0||left>3)return 2;
 std::vector<int> phase;for(int i=0;i<B-S;i++)phase.push_back(2);
 for(int i=0;i<left;i++)phase.push_back(0);
 for(int i=0;i<A-S;i++)phase.push_back(1);
 if(S)phase.push_back(3);
 std::vector<int> options[4];
 for(int m=1;m<16384;m++)if(std::popcount(unsigned(m))==3){bool good=true;for(int j=0;j<6;j++)if(((m>>(2*j))&3)==3){good=false;break;}if(good)options[m>>12].push_back(m);}
 if(phase.size()!=7)return 3;
 std::unordered_map<Key,Row,KH> C;C.emplace(key(Row{},0),Row{});
 for(int i=0;i<7;i++){
  auto started=std::chrono::steady_clock::now(); std::unordered_map<Key,Row,KH>N;size_t kcount=0;
  for(auto [unneeded,r]:C){
   int d[14]{},p[14]{};
   for(int u=0;u<i;u++)for(int j=0;j<14;j++)if(r[u]>>j&1){d[j]++;p[j]|=r[u]^(1<<j);}
   for(int w:options[phase[i]]){
    int bad=0;for(int x=w;x;x&=x-1){int m=std::countr_zero(unsigned(x));bad|=((m<12&&d[m]==4)||((p[m]&w)!=0));}
    if(bad)continue;
    Row child=r; child[i]=w;auto h=key(child,i+1);N.try_emplace(h,child);kcount++;
   }
  }
  C.swap(N);
  std::cout<<"Traces depth="<<i+1<<" extensions="<<kcount<<" orbits="<<C.size()<<" seconds="<<std::chrono::duration<double>(std::chrono::steady_clock::now()-started).count()<<std::endl;
 }
 std::ifstream src(argv[4]);if(!src)return 2; Row row{};size_t raw=0;
 while(src>>row[0]>>row[1]>>row[2]>>row[3]>>row[4]>>row[5]>>row[6]){
  auto K=key(row,7); if(C.erase(K)!=1){std::cerr<<"duplicate or out-of-domain row "<<raw<<"\n";return 1;}raw++;
 }
 if(!C.empty()){std::cerr<<"omitted orbit count="<<C.size()<<"\n";return 1;}
 std::cout<<"Exact equality after independently canonicalizing "<<raw<<" ordered-root representatives\n";
}

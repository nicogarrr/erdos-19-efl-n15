#include <algorithm>
#include <array>
#include <bit>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <fstream>
#include <iostream>
#include <random>
#include <vector>
using R=std::array<uint16_t,7>;
struct P { int u,v; };
static P edges[105]; static int ei[15][15];
using rng_t=std::mt19937;
static int singleton_root=14;
struct MW {
 int verts[14],nn=0,adj[14]{},wt[14][14]{}; std::vector<int> best,choice;
 MW(unsigned inside, bool const* remain, int const* d, rng_t& rng){
  for(int u=0;u<15;u++)if(!(inside>>u&1))verts[nn++]=u;
  int nstates=1<<nn;best.assign(nstates,-1);choice.assign(nstates,-1);best[0]=0;
  for(int u=0;u<nn;u++)for(int v=u+1;v<nn;v++)if(remain[ei[verts[u]][verts[v]]]){
   adj[u]|=1<<v;int a=std::max(0,d[verts[u]]-6),b=std::max(0,d[verts[v]]-6);
   wt[u][v]=100+(a*a*a+b*b*b)*100+int(rng()%100);
  }
 }
 int f(int m){
  int& b=best[m];if(b>=0)return b;
  int u=std::countr_zero(unsigned(m)), r=m^(1<<u); b=f(r);
  for(int a=adj[u]&r;a; a&=a-1){int v=std::countr_zero(unsigned(a));int y=f(r^(1<<v))+wt[u][v];if(y>b){b=y;choice[m]=v;}}
  return b;
 }
 std::vector<int> get(){int m=(1<<nn)-1;f(m);std::vector<int> pairs;
  while(m){int v=choice[m],u=std::countr_zero(unsigned(m));m^=1<<u;if(v>=0){m^=1<<v;pairs.push_back(ei[verts[u]][verts[v]]);}}
  return pairs;
 }
};
static bool place(int i,int used,int skip,int const* forb,std::array<uint8_t,7>& pal, rng_t& rng){
 if(i==7)return true;if(i==skip){pal[i]=6;return place(i+1,used,skip,forb,pal,rng);} std::array<int,6> order{0,1,2,3,4,5};std::shuffle(order.begin(),order.end(),rng);
 for(auto q:order)if(!((used|forb[i])>>q&1)){pal[i]=q;if(place(i+1,used|(1<<q),skip,forb,pal,rng))return true;}
 return false;
}
static int run(R const& ms, uint32_t seed, int cap, std::vector<uint8_t>& cert, int& used_attempt){
 bool leave[105];int forb[7]{};
 for(int i=0;i<7;i++)for(int u=0;u<12;u++)if(ms[i]>>u&1)forb[i]|=1<<(u/2);
 int ds[15]{};
 for(int j=0;j<105;j++){
  auto [u,v]=edges[j];int mask=(1<<u)|(1<<v);
  bool e=!(v<12&&u/2==v/2)&&!(v==singleton_root&&u<12);
  if(e)for(auto M:ms)if((M&mask)==mask){e=false;break;}
  leave[j]=e;if(e){ds[u]++;ds[v]++;}
 }
 rng_t rng(seed);std::array<uint8_t,7> pal;
 for(int a=1;a<=cap;a++){
  bool remain[105];std::copy(leave,leave+105,remain);int d[15];std::copy(ds,ds+15,d);
  std::array<int,7> skipped{0,1,2,3,4,5,6};std::shuffle(skipped.begin(),skipped.end(),rng); bool ok=false;for(int skip:skipped)if(place(0,0,skip,forb,pal,rng)){ok=true;break;} if(!ok)return -1;
  int U[7]{};for(int j=0;j<6;j++)U[j]=(1<<14)|(3<<(2*j));for(int i=0;i<7;i++)U[pal[i]]|=ms[i];
  std::array<int,7> order{0,1,2,3,4,5,6};std::shuffle(order.begin(),order.end(),rng);
  std::vector<int> matched[7];
  for(int c:order){
   matched[c]=MW(U[c],remain,d,rng).get();
   for(int e:matched[c]){remain[e]=false;auto [u,v]=edges[e];d[u]--;d[v]--;}
  }
  int top=*std::max_element(d,d+15);
  if(top<=7 || (top==8&&std::count(d,d+15,8)<=2)){
   cert.insert(cert.end(),pal.begin(),pal.end());
   for(int c=0;c<7;c++){
    cert.push_back(matched[c].size());
    std::sort(matched[c].begin(),matched[c].end());
    for(int e:matched[c])cert.push_back(e);
   }
   used_attempt=a;return top;
  }
 }
 return -1;
}
int main(int argc,char**argv){
 if(argc<3||argc>5)return 2;
 int cap=argc>=4?atoi(argv[3]):32;size_t limit=argc==5?strtoull(argv[4],nullptr,10):99999999;
 int idx=0;for(int u=0;u<15;u++)for(int v=u+1;v<15;v++){edges[idx]={u,v};ei[u][v]=idx++;}
 std::ifstream in(argv[1]);std::ofstream output(argv[2],std::ios::binary);if(!in||!output)return 2;
 size_t hist[9]{},ats[129]{},Rcount=0,failed=0;R r{};
 if(cap<1||cap>128)return 2;
 while(Rcount<limit && (in>>r[0]>>r[1]>>r[2]>>r[3]>>r[4]>>r[5]>>r[6])){
  int att=0;std::vector<uint8_t> record;
  int t=run(r,712623u+639287u*uint32_t(Rcount),cap,record,att);
  if(t>=0){hist[t]++;ats[att]++;}else{failed++;std::cerr<<"OPEN index="<<Rcount<<'\n';}
  if(record.size()>255)return 2;
  output.put(char(record.size()));output.write(reinterpret_cast<char const*>(record.data()),record.size());
  Rcount++;
 }
 for(int d=0;d<=8;d++)if(hist[d])std::cout<<"residual_max_degree="<<d<<" count="<<hist[d]<<'\n';
 for(int a=1;a<=cap;a++)if(ats[a])std::cout<<"attempt="<<a<<" count="<<ats[a]<<'\n';
 std::cout<<"rows="<<Rcount<<" OPEN="<<failed<<'\n';
 return failed?1:0;
}

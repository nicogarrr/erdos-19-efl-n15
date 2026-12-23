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

using T=std::array<unsigned,13>;
static bool match(unsigned masks,bool sing,T const&t,std::array<int,13>& palette,int color,rng_t& gen){
 if(!masks)return true;
 int a=std::countr_zero(masks); const unsigned left=masks^(1<<a);
 std::vector<int> hits;
 for(unsigned q=left;q;q&=q-1){int b=std::countr_zero(q);if(!(t[a]&t[b]))hits.push_back(b);}
 std::shuffle(hits.begin(),hits.end(),gen);
 for(int b:hits){palette[a]=palette[b]=color;if(match(left^(1<<b),sing,t,palette,color+1,gen))return true;}
 if(sing){palette[a]=color;if(match(left,false,t,palette,color+1,gen))return true;}
 return false;
}
int main(int argc,char**argv){
 if(argc!=4)return 2;
 int ix=0;for(int a=0;a<15;++a)for(int b=a+1;b<15;++b){ei[a][b]=ix;edges[ix++]={a,b};}
 std::ifstream rs(argv[1]), cs(argv[2],std::ios::binary);std::ofstream out(argv[3],std::ios::binary);
 if(!rs||!cs||!out)return 2;
 size_t checked=0,fail=0;std::array<int,9> hist{};
 T t{};for(int i=0;i<6;i++)t[i]=(3<<(2*i))|(1<<14);
 for(size_t id=0;rs>>t[6]>>t[7]>>t[8]>>t[9]>>t[10]>>t[11]>>t[12];id++){
  int n=cs.get();if(n<0)return 2;cs.ignore(n);if(n)continue;
  ++checked;bool leave[105];int deg[15]{};
  for(int i=0;i<105;i++){auto [a,b]=edges[i];unsigned ab=(1<<a)|(1<<b);leave[i]=std::none_of(t.begin(),t.end(),[ab](auto m){return (m&ab)==ab;});if(leave[i]){deg[a]++;deg[b]++;}}
  rng_t rng(48223+uint32_t(id)*71837);bool pass=false;
  for(int att=0;att<100&&!pass;att++){
   std::array<int,13> pal{};if(!match((1<<13)-1,true,t,pal,0,rng))break;
   unsigned used[7]{}; for(int i=0;i<13;i++)used[pal[i]]|=t[i];
   std::array<int,7> order{0,1,2,3,4,5,6}; std::shuffle(order.begin(),order.end(),rng);
   bool rem[105];std::copy(leave,leave+105,rem);int d[15];std::copy(deg,deg+15,d);std::vector<int> groups[7];
   for(int j:order){groups[j]=MW(used[j],rem,d,rng).get();for(int e:groups[j]){rem[e]=false;auto [a,b]=edges[e];d[a]--;d[b]--;}}
   int top=*std::max_element(d,d+15);if(top>7)continue;
   ++hist[top];pass=true;
   int size=20;for(auto& g:groups)size+=g.size();out.put(char(size));
   for(int q:pal)out.put(char(q));
   for(auto& g:groups){std::sort(g.begin(),g.end()); out.put(char(g.size()));for(int e:g)out.put(char(e));}
  }
  if(!pass){++fail;out.put(0);std::cerr<<"OPEN "<<id<<'\n';}
 }
 for(int i=0;i<9;i++)if(hist[i])std::cout<<"Delta="<<i<<" count="<<hist[i]<<'\n';
 std::cout<<"checked="<<checked<<" remains="<<fail<<'\n';
 return fail?1:0;
}

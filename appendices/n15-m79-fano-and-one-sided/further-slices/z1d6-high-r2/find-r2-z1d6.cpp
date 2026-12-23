#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <numeric>
#include <random>
#include <vector>
using namespace std;
int pc(unsigned x){return __builtin_popcount(x);}
int main(int argc,char**argv){
 assert(argc==5);ifstream input(argv[1]);ofstream wit(argv[2]);assert(input&&wit);const int expect=stoi(argv[3]), u=stoi(argv[4]);
 vector<unsigned> cuts, marks;array<int,8192> loc;loc.fill(-1);
 auto rt=[](int i){return 1u|(3u<<(2*i+1));};
 auto tally=[](unsigned a,unsigned b){unsigned n=pc(a&b);return n==1?1:n==2?16:0;};
 vector<unsigned> base;
 for(unsigned a=0;a<32768;a++)if(pc(a)==7){unsigned r=0;for(int i=0;i<6;i++)r+=tally(a,rt(i)); if((r>>4)<=2 && (r&15)+7-(2-(r>>4))>=8){cuts.push_back(a);base.push_back(r);}}
 for(unsigned z=0;z<8192;z++)if(pc(z)==3){
  bool ok=true;for(int i=0;i<6;i++)if(pc((z<<1)&rt(i))>1)ok=false;
  if(ok){loc[z]=marks.size();marks.push_back(z);}
 }
 vector<vector<uint8_t>> bin(marks.size(),vector<uint8_t>(cuts.size()));
 for(size_t t=0;t<marks.size();t++)for(size_t j=0;j<cuts.size();j++)bin[t][j]=tally(cuts[j],marks[t]<<1);
 vector<int> order(cuts.size());iota(order.begin(),order.end(),0);mt19937 rng(397128);shuffle(order.begin(),order.end(),rng);stable_sort(order.begin(),order.end(),[&](int i,int j){return (base[i]&15)>(base[j]&15);});
 int n=0,bad=0;long long checks=0;array<unsigned,7> raw{},prev{};array<const uint8_t*,7> b;array<unsigned,13> T;for(int i=0;i<6;i++)T[i]=rt(i);
 while(input>>raw[0]){
  for(int i=1;i<7;i++){assert(input>>raw[i]);}
  assert(prev<raw && is_sorted(raw.begin(),raw.end()));prev=raw;
  int deg[15]={};bool pair[15][15]={};int own=0;
  for(int i=0;i<7;i++){assert(raw[i]<8192&&loc[raw[i]]>=0);b[i]=bin[loc[raw[i]]].data();T[i+6]=raw[i]<<1;}
  for(unsigned e:T){assert(pc(e)==3);for(int i=0;i<15;i++)if(e>>i&1){deg[i]++;for(int j=i+1;j<15;j++)if(e>>j&1){assert(!pair[i][j]); pair[i][j]=true;own++;}}}
  assert(own==39&&deg[0]==6&&deg[13]==u&&deg[14]==0);for(int i=1;i<=13;i++)assert(1<=deg[i]&&deg[i]<=6);
  n++;int j=0;
  for(;j<(int)order.size();j++){
   unsigned p=order[j];unsigned h=base[p]+b[0][p]+b[1][p]+b[2][p]+b[3][p]+b[4][p]+b[5][p]+b[6][p];
   if((h>>4)==2&&(h&15)>=8){
    unsigned a=cuts[p];int r=0,h=0;for(unsigned e:T){int v=pc(a&e);r+=v==2;h+=v==1;}assert(pc(a)==7&&r==2&&h>=8);
    wit<<a<<'\n';if(j)swap(order[j],order[j/4]);break;
   }
  }
  checks+=j+1;
  if(j==(int)order.size()){bad++;wit<<0<<'\n';cerr<<"NO HIGH R2 "<<n;for(unsigned e:raw)cerr<<' '<<e;cerr<<'\n';}
 }
 assert(input.eof()&&n==expect);cout<<"rows="<<n<<" bad="<<bad<<" candidates="<<cuts.size()<<" checks="<<checks<<" u="<<u<<'\n';return bad!=0;
}

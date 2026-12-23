#include <algorithm>
#include <array>
#include <cassert>
#include <iostream>
#include <vector>
#include <random>
#include <numeric>
using namespace std;
int pc(unsigned x){return __builtin_popcount(x);}

vector<unsigned> A, structured, tp, pick, pencil; array<int,56> count{}; int pairg[8][8]={}, dg[8]={};
vector<array<int,3>> ptypes; vector<vector<unsigned>> lifts; vector<vector<unsigned char>> val(32768);
array<unsigned,13> T; array<unsigned,15> N{}; array<int,15> D{}; array<int,8> occ{};
long long projections=0, weakproj=0, lifted=0, invalid=0, checks=0; vector<int> order; vector<unsigned> base;
int ax, bx, cx, ex;
struct Table { unsigned base; array<unsigned char,56> row; };
vector<Table> quick;
unsigned code(unsigned a,unsigned t){int k=pc(a&t);return k==1?1:k==2?16:0;}
void leaf(){++lifted;
 for(size_t j=0;j<order.size();++j){int a=order[j];unsigned s=base[a];for(int t=5;t<13;t++)s+=val[T[t]][a];checks++;if((s>>4)==2 && (s&15)>=8){if(j)swap(order[j],order[j/3]);return;}}
 cerr<<"BAD";for(auto t:T)cerr<<' '<<t;cerr<<'\n';exit(1);
}
void lift(int i){
 if(i==8){leaf();return;}
 int k=pick[i];unsigned lower=i&&pick[i-1]==(unsigned)k?T[4+i]:0;
 for(unsigned t:lifts[k]){
  if(t<=lower)continue;
  unsigned mm=t; bool ok=true; for(int j=0;j<3;j++){int x=__builtin_ctz(mm);mm&=mm-1;if((N[x]&t)||D[x]>=5){ok=false;break;}}
  if(!ok)continue;
  for(unsigned mm=t;mm;mm&=mm-1){int x=__builtin_ctz(mm);D[x]++;N[x]|=t^(1u<<x);}
  T[5+i]=t;lift(i+1);
  for(unsigned mm=t;mm;mm&=mm-1){int x=__builtin_ctz(mm);D[x]--;N[x]^=t^(1u<<x);}
 }
}
void projected(){
 if(!dg[5]||!dg[6]||!dg[7])return;
 ++projections;
 for(auto &tab:quick){unsigned s=tab.base;for(unsigned k:pick)s+=tab.row[k];if((s>>4)==2&&(s&15)>=8)return;}
 ++weakproj;
 lift(0);
}
void gen(int lo, int a,int b,int c,int e){
 if(a+b+c+e==0){projected();return;}
 for(int k=lo;k<(int)tp.size();k++){
  int typ=pc(tp[k]&224u);if((typ==0&&!a)||(typ==1&&!b)||(typ==2&&!c)||(typ==3&&!e))continue;
  auto [x,y,z]=ptypes[k];
  if(dg[x]==(x<5?8:5)||dg[y]==(y<5?8:5)||dg[z]==(z<5?8:5))continue;
  auto full=[](int x,int y){return pairg[x][y]==(x<5?2:1)*(y<5?2:1);};
  if(full(x,y)||full(x,z)||full(y,z))continue;
  dg[x]++;dg[y]++;dg[z]++;pairg[x][y]++;pairg[x][z]++;pairg[y][z]++;pick.push_back(k);
  gen(k,a-(typ==0),b-(typ==1),c-(typ==2),e-(typ==3));
  pick.pop_back();dg[x]--;dg[y]--;dg[z]--;pairg[x][y]--;pairg[x][z]--;pairg[y][z]--;
 }
}
int main(int argc,char**argv){
 assert(argc==5);ax=stoi(argv[1]);bx=stoi(argv[2]);cx=stoi(argv[3]);ex=stoi(argv[4]);assert(ax+bx+cx+ex==8);
 for(int i=0;i<5;i++){unsigned t=1|(3u<<(1+2*i));T[i]=t;pencil.push_back(t);for(unsigned mm=t;mm;mm&=mm-1){int x=__builtin_ctz(mm);D[x]++;N[x]|=t^(1u<<x);}}
 for(unsigned a=0;a<32768;a++)if(pc(a)==7){unsigned s=0;bool full=true;for(unsigned t:pencil){s+=code(a,t);full&=pc(a&t&~1u)!=1;}if(full)structured.push_back(a);if((s>>4)<=2){A.push_back(a);base.push_back(s);}}
 for(int i=0;i<8;i++)for(int j=i+1;j<8;j++)for(int k=j+1;k<8;k++){
  tp.push_back((1u<<i)|(1u<<j)|(1u<<k));ptypes.push_back({i,j,k});vector<unsigned> v{0};
  for(int x:{i,j,k}){vector<unsigned>w;int lo=x<5?1+2*x:6+x;for(unsigned a:v){w.push_back(a|(1u<<lo));if(x<5)w.push_back(a|(1u<<(lo+1)));}v=move(w);}
  sort(v.begin(),v.end());for(unsigned t:v){for(unsigned a:A)val[t].push_back(code(a,t));}lifts.push_back(move(v));
 }
 for(unsigned a:structured){Table tab{};for(unsigned t:pencil)tab.base+=code(a,t);if((tab.base>>4)>2)continue; for(unsigned k=0;k<tp.size();k++)tab.row[k]=code(a,lifts[k][0]);quick.push_back(tab);}
 order.resize(A.size());iota(order.begin(),order.end(),0);mt19937 mt(795);shuffle(order.begin(),order.end(),mt);
 gen(0,ax,bx,cx,ex);cout<<"projected="<<projections<<" needs-lifts="<<weakproj<<" lifts="<<lifted<<" tested="<<checks<<'\n';
}

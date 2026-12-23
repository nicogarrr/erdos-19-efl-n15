#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <cstdlib>
#include <string>
#include <iostream>
#include <vector>
#include <random>
#include <numeric>
using namespace std;
int pc(unsigned x){return __builtin_popcount(x);}

vector<unsigned> A, structured, tp, pick, pencil; int pairg[9][9]={}, dg[9]={};
vector<array<int,3>> ptypes; vector<vector<unsigned>> lifts; vector<vector<unsigned char>> val(32768);
array<unsigned,13> T; array<unsigned,15> N{}; array<int,15> D{};
long long projections=0, weakproj=0, lifted=0, checks=0; vector<int> order; vector<unsigned> base;
int ax, bx, cx, ex;
struct Table { unsigned shore; unsigned base; array<unsigned char,84> row; };
vector<Table> quick;
vector<array<unsigned char,84>> perms;
array<uint64_t,6> state{};
vector<int> hot;
int anchor=-1;
int sym=1;
bool dump_hard=false, negative=false, slow=false;
long long prefix_nodes=0;
unsigned code(unsigned a,unsigned t){int k=pc(a&t);return k==1?1:k==2?16:0;}
void literal(unsigned a, const array<unsigned,13>& triples){
 if(negative)a=0;
 int r=0,h=0;
 for(unsigned t:triples){
    unsigned x=t;int k=0;
    while(x){const unsigned v=__builtin_ctz(x); k+=(a>>v)&1u; x&=x-1;}
    r+=k==2;h+=k==1;
 }
 if(pc(a)!=7||r!=2||h<8){cerr<<"INVALID literal witness\n";exit(2);}
}
void leaf(){++lifted;
 for(size_t j=0;j<order.size();++j){int a=order[j];unsigned s=base[a];for(int t=4;t<13;t++)s+=val[T[t]][a];checks++;if((s>>4)==2 && (s&15)>=8){literal(A[a],T);if(j)swap(order[j],order[j/3]);return;}}
 cerr<<"BAD";for(auto t:T)cerr<<' '<<t;cerr<<'\n';exit(1);
}
void lift(int i){
 if(i==9){leaf();return;}
 int k=pick[i];unsigned lower=i&&pick[i-1]==(unsigned)k?T[3+i]:0;
 for(unsigned t:lifts[k]){
  if(t<=lower)continue;
  unsigned mm=t; bool ok=true; for(int j=0;j<3;j++){int x=__builtin_ctz(mm);mm&=mm-1;if((N[x]&t)||D[x]>=4){ok=false;break;}}
  if(!ok)continue;
  if(sym){
    bool centered=true;
    for(unsigned mm=t;mm;mm&=mm-1){int x=__builtin_ctz(mm);if(x>0&&x<=8&&!(x%2)&&D[x-1]==1&&D[x]==1){centered=false;break;}}
    if(!centered)continue;
  }
  for(unsigned mm=t;mm;mm&=mm-1){int x=__builtin_ctz(mm);D[x]++;N[x]|=t^(1u<<x);}
  T[4+i]=t;lift(i+1);
  for(unsigned mm=t;mm;mm&=mm-1){int x=__builtin_ctz(mm);D[x]--;N[x]^=t^(1u<<x);}
 }
}
void projected(){
 for(int k=4;k<9;k++)if(!dg[k])return;
 ++projections;
 for(size_t j=0;j<hot.size();j++){auto& tab=quick[hot[j]];unsigned s=tab.base;for(unsigned k:pick)s+=tab.row[k];if((s>>4)==2&&(s&15)>=8){array<unsigned,13> check{};for(int i=0;i<4;i++)check[i]=pencil[i];
 for(int i=0;i<9;i++)check[4+i]=lifts[pick[i]][0];
 literal(tab.shore,check);if(j)swap(hot[j],hot[j/4]);return;}}
 ++weakproj;
 if(dump_hard){cerr<<ax<<' '<<bx<<' '<<cx<<' '<<ex;for(auto k:pick)cerr<<' '<<tp[k];cerr<<'\n';}
 lift(0);
}
bool canonical(unsigned last){
 for(const auto& px:perms){
   if(slow){
      array<unsigned,9> q{};for(size_t j=0;j<pick.size();j++)q[j]=px[pick[j]];
      sort(q.begin(),q.begin()+pick.size());
      if(lexicographical_compare(q.begin(),q.begin()+pick.size(),pick.begin(),pick.end()))return false;
      continue;
   }
   if(px[last]>last)continue;
   array<uint64_t,6> trans{};
   for(auto k:pick){const unsigned i=px[k];trans[i/16]+=1ull<<(60-4*(i%16));}
   if(trans>state)return false;
 }
 return true;
}
void gen(int lo, int a,int b,int c,int e){
 ++prefix_nodes;
 if(a+b+c+e==0){projected();return;}
 for(int k=lo;k<(int)tp.size();k++){
  if(sym&&pick.empty()&&k!=anchor)continue;
  int typ=pc(tp[k]&496u);if((typ==0&&!a)||(typ==1&&!b)||(typ==2&&!c)||(typ==3&&!e))continue;
  auto [x,y,z]=ptypes[k];
  if(dg[x]==(x<4?6:4)||dg[y]==(y<4?6:4)||dg[z]==(z<4?6:4))continue;
  auto full=[](int x,int y){return pairg[x][y]==(x<4?2:1)*(y<4?2:1);};
  if(full(x,y)||full(x,z)||full(y,z))continue;
  dg[x]++;dg[y]++;dg[z]++;pairg[x][y]++;pairg[x][z]++;pairg[y][z]++;pick.push_back(k);
  state[k/16]+=1ull<<(60-4*(k%16));
  if(!sym||canonical(k))gen(k,a-(typ==0),b-(typ==1),c-(typ==2),e-(typ==3));
  state[k/16]-=1ull<<(60-4*(k%16));
  pick.pop_back();dg[x]--;dg[y]--;dg[z]--;pairg[x][y]--;pairg[x][z]--;pairg[y][z]--;
 }
}
int main(int argc,char**argv){
 assert(argc==5||argc==6);if(argc==6){const string mode=argv[5];if(mode=="raw")sym=0;else if(mode=="slow")slow=true;else if(mode=="negative")negative=true;else return 2;}dump_hard=getenv("DUMP_HARD")!=nullptr;ax=stoi(argv[1]);bx=stoi(argv[2]);cx=stoi(argv[3]);ex=stoi(argv[4]);assert(ax+bx+cx+ex==9);
 for(int i=0;i<4;i++){unsigned t=1|(3u<<(1+2*i));T[i]=t;pencil.push_back(t);for(unsigned mm=t;mm;mm&=mm-1){int x=__builtin_ctz(mm);D[x]++;N[x]|=t^(1u<<x);}}
 for(unsigned a=0;a<32768;a++)if(pc(a)==7){unsigned s=0;bool full=true;for(unsigned t:pencil){s+=code(a,t);full&=pc(a&t&~1u)!=1;}if(full)structured.push_back(a);if((s>>4)<=2){A.push_back(a);base.push_back(s);}}
 for(int i=0;i<9;i++)for(int j=i+1;j<9;j++)for(int k=j+1;k<9;k++){
  tp.push_back((1u<<i)|(1u<<j)|(1u<<k));ptypes.push_back({i,j,k});vector<unsigned> v{0};
  for(int x:{i,j,k}){vector<unsigned>w;int lo=x<4?1+2*x:5+x;for(unsigned a:v){w.push_back(a|(1u<<lo));if(x<4)w.push_back(a|(1u<<(lo+1)));}v=move(w);}
  sort(v.begin(),v.end());for(unsigned t:v){for(unsigned a:A)val[t].push_back(code(a,t));}lifts.push_back(move(v));
 }
 for(unsigned a:structured){Table tab{};tab.shore=a;for(unsigned t:pencil)tab.base+=code(a,t);if((tab.base>>4)>2)continue; for(unsigned k=0;k<tp.size();k++)tab.row[k]=code(a,lifts[k][0]);quick.push_back(tab);}
 order.resize(A.size());iota(order.begin(),order.end(),0);mt19937 mt(795);shuffle(order.begin(),order.end(),mt);
 hot.resize(quick.size());iota(hot.begin(),hot.end(),0);
 if(sym){
   const int t0=ax?0:bx?1:cx?2:3;
   for(size_t i=0;i<tp.size();i++)if(pc(tp[i]&496u)==t0){anchor=i;break;}
   assert(anchor>=0);
   array<int,512> id;id.fill(-1);for(size_t k=0;k<tp.size();k++)id[tp[k]]=k;
   array<int,4> P={0,1,2,3};
   do {
    array<int,5> Q={4,5,6,7,8};
    do {
      auto map=[&](unsigned t){unsigned m=0;for(unsigned j=0;j<9;j++)if(t>>j&1)m|=1u<<(j<4?P[j]:Q[j-4]);return id[m];};
      if(map(tp[anchor])!=anchor)continue;
      if(P==array<int,4>{0,1,2,3}&&Q==array<int,5>{4,5,6,7,8})continue;
      array<unsigned char,84> v{};for(size_t k=0;k<tp.size();k++)v[k]=map(tp[k]);perms.push_back(v);
    }while(next_permutation(Q.begin(),Q.end()));
   }while(next_permutation(P.begin(),P.end()));
 }
 gen(0,ax,bx,cx,ex);cout<<"projected="<<projections<<" needs-lifts="<<weakproj<<" lifts="<<lifted<<" tested="<<checks<<" prefix="<<prefix_nodes<<" perms="<<perms.size()<<'\n';
}

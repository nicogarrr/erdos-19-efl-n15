#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <map>
#include <numeric>
#include <sstream>
#include <string>
#include <vector>
using namespace std;
using Line=array<int,3>;
using V=vector<int>;
static bool prof(const V& p,initializer_list<V> xs){return find(xs.begin(),xs.end(),p)!=xs.end();}
static int classify(const array<Line,13>& lines, unsigned mask){
 auto A=[&](int v){return bool(mask&(1u<<v));};
 array<int,15> loads{},local{}; Line reverse{};
 int h=0,n=0,p=0,q=0;
 for(auto l:lines){
  int s=int(A(l[0]))+int(A(l[1]))+int(A(l[2]));
  switch(s){
   case 0: q++; break;
   case 1: h++; for(int x:l) if(A(x)) ++loads[x]; break;
   case 2: n++; reverse=l; break;
   case 3: p++; for(int x:l) ++local[x]; break;
  }
 }
 if(n>1)return 0;
 V profile; bool T=true; for(int v=0;v<15;v++){
  if(loads[v])profile.push_back(loads[v]);
  if(loads[v]>local[v]+2)T=false;
 }
 sort(profile.begin(),profile.end(),greater<int>());
 int k=h-int(profile.size());
 if(n==0){
  if(k<=1)return 1;
  if(k==2&&3<=h&&h<=9&&T)return 2;
  if(k==3&&4<=h&&h<=10&&T)return 3;
  if(k!=4||!T)return 0;
  if(h==6&&q>=1&&prof(profile,{{4,2},{3,3}}))return 4;
  if(h==7&&prof(profile,{{4,2,1},{3,3,1},{3,2,2}}))return 4;
  if(h==8&&prof(profile,{{3,2,2,1}}))return 4;
  if(h==9&&prof(profile,{{2,2,2,2,1},{3,2,2,1,1},{3,3,1,1,1},{4,2,1,1,1}}))return 4;
  if(h==10&&prof(profile,{{2,2,2,2,1,1},{3,2,2,1,1,1}}))return 4;
  if(h==11&&prof(profile,{{2,2,2,2,1,1,1},{3,2,2,1,1,1,1}}))return 4;
  return 0;
 }
 int e=0;for(int x:reverse)e+=loads[x]>0;
 if(h<=5&&T&&0<=k&&k<=3)return 5;
 if(h==8&&k==3&&p==3&&q==1&&e==1&&prof(profile,{{2,2,2,1,1}}))return 6;
 if(h==9&&k==3&&p==2&&q==1&&e==2&&prof(profile,{{2,2,2,1,1,1}}))return 7;
 if(h==10&&k==3&&(prof(profile,{{2,2,2,1,1,1,1},{3,2,1,1,1,1,1}})||(T&&prof(profile,{{4,1,1,1,1,1,1}}))))return 8;
 if(e!=2||!T)return 0;
 if(6<=h&&h<=8&&k<=1)return 9;
 if(h==6&&k==3)return 9;
 if(h==6&&k==4&&q>=1&&prof(profile,{{4,2},{3,3}}))return 9;
 if(h==7&&k==4&&prof(profile,{{4,2,1},{3,3,1},{3,2,2}}))return 9;
 if(h==8&&k==4&&prof(profile,{{3,2,2,1}}))return 9;
 if(h==9&&k==4&&prof(profile,{{2,2,2,2,1},{3,2,2,1,1},{3,3,1,1,1},{4,2,1,1,1}}))return 9;
 if((k==2&&6<=h&&h<=8)||(k==3&&7<=h&&h<=9))return 10;
 return 0;
}
int main(int argc,char**argv){
 assert(argc==5);ifstream geom(argv[1]), witnesses(argv[2]);assert(geom&&witnesses);size_t n=0;map<int,size_t> groups;
 unsigned expected=stoul(argv[3]);int unmatched=stoi(argv[4]);array<Line,13> lines;for(int r=0;r<6;r++)lines[r]={0,2*r+1,2*r+2};
 array<unsigned,7> prior{};string row;
 while(getline(geom,row)){
  istringstream in(row);array<unsigned,7> base{};
  for(unsigned &x:base){assert(in>>x);assert(x>0&&x<8192&&__builtin_popcount(x)==3);}
  string extra;assert(!(in>>extra));assert(is_sorted(base.begin(),base.end()));assert(prior<base);prior=base;
  for(int j=0;j<7;j++){int i=0;for(int v=0;v<13;v++)if(base[j]&(1u<<v))lines[j+6][i++]=v+1;assert(i==3);}
  array<int,15> d{}; bool adj[15][15]={};int np=0;
  for(Line l:lines){for(int v:l)d[v]++;for(int j=0;j<3;j++)for(int k=j+1;k<3;k++){
   assert(l[j]<l[k]);assert(!adj[l[j]][l[k]]);adj[l[j]][l[k]]=true;np++;
  }}
  assert(np==39&&d[0]==6&&d[14]==0&&d[13]==unmatched);
  for(int v=1;v<=12;v++)assert(1<=d[v]&&d[v]<=6);
  unsigned cut=0;assert(witnesses>>cut);assert(cut<(1u<<15)&&__builtin_popcount(cut)==7);
  int cat=classify(lines,cut);
  if(!cat){cerr<<"nonqualifying witness row "<<n+1<<'\n';return 3;}
  groups[cat]++;n++;
 }
 witnesses>>ws;
 if(witnesses.peek()!=char_traits<char>::eof()){cerr<<"trailing witness data\n";return 4;}
 assert(n==expected);
 cout<<"verified="<<n<<" category_counts=";for(auto [x,y]:groups)cout<<' '<<x<<':'<<y;cout<<'\n';
}

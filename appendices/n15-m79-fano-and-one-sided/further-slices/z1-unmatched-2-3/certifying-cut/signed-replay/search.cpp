#include <algorithm>
#include <array>
#include <cassert>
#include <cstdio>
#include <random>
#include <vector>
#include <map>
using namespace std;
using P=pair<int,int>;
struct Triple{int mask; array<int,3> vs;};
vector<Triple> tr;
vector<int> cut; vector<array<short,6435>> table;
int pop(int a){return __builtin_popcount(a);}
int bit(int a){return __builtin_ctz(a);}
struct Score{int lower=0, bridgeover=0, upper=0; int miss2=0;};
int pred(const array<int,13>& m,int c){
 int h=0,aa=0,p=0,q=0, occupied=0, aaw=0; int ha[15]={},ta[15]={};
 for(int j:m){int ab=table[j][c];if(!ab)q++;else if((ab&(ab-1))==0){h++;occupied|=ab;ha[bit(ab)]++;}else if(ab==tr[j].mask){p++;for(auto a:tr[j].vs)ta[a]++;}else{aa++;aaw=ab;if(aa>2)return 0;}}
 if(aa==2)return 8;
 int k=h-pop(occupied); if(aa==0&&k<=1)return 7;
 bool T=true; int profile=0;
 for(int a=0;a<15;a++)if(ha[a]){if(ha[a]>2+ta[a])T=false;profile+=1<<(3*ha[a]);}
 auto is=[&](int n1,int n2,int n3,int n4){return profile==(n1<<3)+(n2<<6)+(n3<<9)+(n4<<12);};
 if(aa==0){
  if(k==2&&h>=3&&h<=9&&T)return 7;
  if(k==3&&h>=4&&h<=10&&T)return 7;
  if(k==4){
   if(h==6&&q>=1&&T)return 7;
   if(h==7&&T)return 7;
   if(h==8&&is(1,2,1,0)&&T)return 7;
   if(h==9&&T&&(is(1,4,0,0)||is(2,2,1,0)||is(3,0,2,0)||is(3,1,0,1)))return 7;
   if(h==10&&T&&(is(2,4,0,0)||is(3,2,1,0)))return 7;
   if(h==11&&T&&(is(3,4,0,0)||is(4,2,1,0)))return 7;
   if(h==6&&q>=1)return 4; // deliberately broaden beyond source
   if(h==7)return 4; // deliberately broaden beyond source
  }
 }else{
  int e=pop(occupied&aaw);
  if(h<=5&&k<=3&&T)return 7;
  if(e==2&&((h>=6&&h<=8&&k<=1)||(h>=6&&h<=9&&k==3&&T)||(h>=6&&h<=8&&k==2&&T)||
   (h==6&&k==4&&T&&q>=1)||(h==7&&k==4&&T)||
   (h==8&&k==4&&T&&is(1,2,1,0))||
   (h==9&&k==4&&T&&(is(1,4,0,0)||is(2,2,1,0)||is(3,0,2,0)||is(3,1,0,1)))))return 7;
  if(h==8&&k==3&&p==3&&q==1&&e==1&&is(2,3,0,0))return 7;
  if(h==9&&k==3&&p==2&&q==1&&e==2&&is(3,3,0,0))return 7;
  if(h==10&&k==3&&(is(4,3,0,0)||is(5,1,1,0)||(T&&is(6,0,0,1))))return 7;
  if(h>=2&&e==2&&T)return 6;
 }
 return 0;
}
Score score(const array<int,13>& m){Score s;for(int c=0;c<6435;c++){int f=pred(m,c);s.lower+=bool(f&1);s.bridgeover+=bool(f&2);s.upper+=bool(f&4);s.miss2+=bool(f&8);}return s;}
bool valid(const array<int,13>& m){int deg[15]={};int seen[15]={};for(int j:m){auto &v=tr[j];for(int a:v.vs){int other=v.mask^(1<<a);if(seen[a]&other)return false;seen[a]|=other;deg[a]++;}}if(deg[14])return false;for(int i=0;i<14;i++)if(deg[i]<1||deg[i]>6)return false;return deg[0]==6;}
int main(int argc,char**argv){int seed=argc>1?atoi(argv[1]):1,iters=argc>2?atoi(argv[2]):100000,mode=argc>3?atoi(argv[3]):0;mt19937 rng(seed);for(int a=0;a<15;a++)for(int b=a+1;b<15;b++)for(int c=b+1;c<15;c++)tr.push_back({(1<<a)|(1<<b)|(1<<c),{a,b,c}});for(int c=0;c<(1<<15);c++)if(pop(c)==7)cut.push_back(c);table.resize(tr.size());for(unsigned j=0;j<tr.size();j++)for(int c=0;c<6435;c++)table[j][c]=cut[c]&tr[j].mask;
 array<int,13> m;vector<int> eligible;for(unsigned j=0;j<tr.size();j++){auto [a,b,c]=tr[j].vs;if(a==0&&b%2==1&&b<=11&&c==b+1)m[(b-1)/2]=j;if(a&&c<14&&((a-1)/2!=(b-1)/2)&&((a-1)/2!=(c-1)/2)&&((b-1)/2!=(c-1)/2))eligible.push_back(j);}auto randomize=[&](){do {int used[15]={};for(int i=6;i<13;i++){bool good;do {good=true;m[i]=eligible[rng()%eligible.size()];for(int a:tr[m[i]].vs)if(used[a]&(tr[m[i]].mask^(1<<a)))good=false;}while(!good);for(int a:tr[m[i]].vs)used[a]|=tr[m[i]].mask^(1<<a);} }while(!valid(m));};
 auto print=[&](int i,Score s){printf("%d %d %d %d %d :",i,s.lower,s.bridgeover,s.upper,s.miss2);for(int j:m){const auto [a,b,c]=tr[j].vs;printf(" %d,%d,%d",a,b,c);}puts("");fflush(stdout);};
 int best=1000000,cur=1000000; auto val=[&](Score s){return (mode==1?s.lower*180+s.bridgeover:mode==2?s.bridgeover*180+s.lower:s.upper*180+s.lower)*2+s.miss2/10;};
 for(int i=0;i<iters;i++){
  if(i%2500==0){randomize();auto s=score(m);cur=val(s);if(cur<best){best=cur;print(i,s);}}
  int a=6+rng()%7,b=(rng()%100<12?6+rng()%7:a);int olda=m[a],oldb=m[b];m[a]=eligible[rng()%eligible.size()];if(a!=b)m[b]=eligible[rng()%eligible.size()];if(!valid(m)){m[a]=olda;m[b]=oldb;continue;}auto s=score(m);int v=val(s);if(v<best){best=v;print(i,s);} double temp=40.0*(1.0-double(i%2500)/2500)+0.4;
  if(v<=cur||generate_canonical<double,30>(rng)<exp((cur-v)/temp))cur=v;else{m[a]=olda;m[b]=oldb;}
 }
 return 0;
}

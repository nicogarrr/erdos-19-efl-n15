#define main search_main_unused
#include "search.cpp"
#undef main
#include <fstream>
#include <iostream>
#include <string>
int main(int argc,char**argv){
 if(argc!=4)return 2;
 array<int,32768> idx;idx.fill(-1);
 for(int a=0;a<15;a++)for(int b=a+1;b<15;b++)for(int c=b+1;c<15;c++){
  int v=(1<<a)|(1<<b)|(1<<c);idx[v]=tr.size();tr.push_back({v,{a,b,c}});
 }
 for(int c=0;c<32768;c++)if(pop(c)==7)cut.push_back(c);
 mt19937 rng(0xC30E);shuffle(cut.begin(),cut.end(),rng);
 table.resize(tr.size());for(unsigned j=0;j<tr.size();j++)for(int c=0;c<6435;c++)table[j][c]=cut[c]&tr[j].mask;
 ifstream f(argv[1]);ofstream good(argv[2]),bad(argv[3]);if(!f||!good||!bad)return 2;array<int,13> m;int solved=0,holes=0;
 for(int v=0;v<6;v++)m[v]=idx[1|(6<<(2*v))];
 for(int x;f>>x;){
  for(int j=6;j<13;j++){
   if(j>6&&!(f>>x))return 3;
   if(x<=0||x>=8192||idx[x<<1]<0)return 3;
   m[j]=idx[x<<1];
  }
  if(!valid(m))return 4;
  int c=0;for(;c<6435;++c)if(pred(m,c)&1)break;
  if(c<6435){good<<cut[c]<<'\n';solved++;}else{
   good<<0<<'\n';bad<<'[';
   for(int j=0;j<13;j++){auto[a,b,c]=tr[m[j]].vs;if(j)bad<<',';bad<<'['<<a<<','<<b<<','<<c<<']';}
   bad<<"]\n";holes++;
  }
 }
 printf("WITH_CUT=%d WITHOUT_CUT=%d TOTAL=%d\n",solved,holes,solved+holes);
}

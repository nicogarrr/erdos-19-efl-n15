#include <algorithm>
#include <array>
#include <iostream>
#include <unordered_set>
#include <vector>
using namespace std;
int main(int argc,char** argv){
 int q=argc>1?atoi(argv[1]):0;
 vector<unsigned>E;for(unsigned l=0;l<256;l++)if(__builtin_popcount(l)==2)E.push_back(l);
 vector<array<unsigned,28>> G; array<int,3>a{0,1,2};array<int,5>b{3,4,5,6,7};
 auto add=[&](array<int,8> p){array<unsigned,28>g;
   for(int i=0;i<28;i++){unsigned img=0;for(int j=0;j<8;j++)if(E[i]>>j&1)img|=1u<<p[j];g[i]=1u<<(find(E.begin(),E.end(),img)-E.begin());} G.push_back(g);};
 if(q){do{do{array<int,8>p;copy(a.begin(),a.end(),p.begin());copy(b.begin(),b.end(),p.begin()+3);add(p);}while(next_permutation(b.begin(),b.end()));}while(next_permutation(a.begin(),a.end()));}
 else {array<int,8> p{0,1,2,3,4,5,6,7};do{add(p);}while(next_permutation(p.begin(),p.end()));}
 vector<int> legal;for(int i=0;i<28;i++)if(!q||(E[i]&7)!=E[i])legal.push_back(i);
 vector<bool> seen(1u<<28);long nr=0,N=0;
 auto visit=[&](auto self,unsigned mask,int start,int todo)->void{
  if(todo){for(int j=start;j+todo<=(int)legal.size();j++)self(self,mask|(1u<<legal[j]),j+1,todo-1);return;}
  if(seen[mask])return;
  vector<int> idx;for(unsigned m=mask;m;m&=m-1)idx.push_back(__builtin_ctz(m));
  unsigned rep=mask;auto base=N;
  for(auto &g:G){unsigned z=0;for(int i:idx)z|=g[i];if(!seen[z]){seen[z]=true;N++;}rep=min(rep,z);}
  cout<<q<<' '<<rep<<' '<<N-base<<'\n';nr++;
 };visit(visit,0,0,10);
 cerr<<q<<' '<<nr<<' '<<N<<'\n';
}

#include <algorithm>
#include <array>
#include <cstring>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <vector>
using namespace std;
using U=uint64_t;
struct Rng{U s=0x4a59534817209657ull;uint32_t next(){s^=s>>12;s^=s<<25;s^=s>>27;return (s*2685821657736338717ULL)>>32;}};
struct Search{
 static constexpr int N=79,K=15;
 array<int,N> L,c{};array<vector<int>,N> adj;
 unsigned char use[N][K]{};int tab[N][K]{};
 Rng rng;int errors=0,best=N*N;
 Search(array<int,N> a):L(a){for(int i=0;i<N;++i){rng.s=rng.s*0x9e3779b185ebca87ull+L[i];for(int j=0;j<N;++j)if(i!=j&&(L[i]&L[j]))adj[i].push_back(j);}}
 void init(){
  memset(use,0,sizeof use);memset(tab,0,sizeof tab);c.fill(-1);errors=0;
  for(int k=0;k<N;k++){
   int idx=-1,top=-1;
   for(int i=0;i<N;i++)if(c[i]<0){int sat=0;for(int co=0;co<K;co++)sat+=use[i][co]!=0;int key=sat*8192+adj[i].size()*128+(rng.next()&127);if(key>top){top=key;idx=i;}}
   int col=0,bs=1000000;for(int co=0;co<K;co++){int key=use[idx][co]*4096+(rng.next()&4095);if(key<bs){bs=key;col=co;}}
   c[idx]=col;errors+=use[idx][col];for(auto j:adj[idx])use[j][col]++;
  }
 }
 bool solve(){
  for(int t=0;t<50;t++){
   init();best=min(best,errors);
   if(!errors)return true;
   for(int itr=1;itr<=5000;itr++){
    int move=-1,alt=-1,delta=100,ties=0;
    for(int i=0;i<N;i++)if(int cf=use[i][c[i]])for(int j=0;j<K;j++)if(j!=c[i]){
     int d=int(use[i][j])-cf;if(d>delta||(tab[i][j]>itr&&errors+d>=best))continue;
     if(d<delta||rng.next()%++ties==0){if(d<delta)ties=1;delta=d;move=i;alt=j;}
    }
    if(move<0)break;
    int old=c[move];tab[move][old]=itr+5+(rng.next()%11)+errors;
    c[move]=alt;errors+=delta;for(int j:adj[move]){--use[j][old];++use[j][alt];}
    if(!errors)return true;best=min(best,errors);
   }
  }
  return false;
 }
};
int main(){
 ios::sync_with_stdio(false);cin.tie(nullptr);
 int n=0,nf=0;
 array<int,13> T;array<int,79>L;
 while(cin>>T[0]){
  for(int i=1;i<13;i++)cin>>T[i];assert(cin);
  sort(T.begin(),T.end());copy(T.begin(),T.end(),L.begin());int k=13;
  for(int a=0;a<15;a++)for(int b=a+1;b<15;b++){
   int p=(1<<a)|(1<<b),owner=0;for(int x:T)owner+=((x&p)==p);assert(owner<=1);if(!owner)L.at(k++)=p;
  }
  assert(k==79);Search s(L);++n;
  for(int l:T)cout<<l<<' ';
  if(s.solve()){for(int x:s.c)cout<<"0123456789abcde"[x];cout<<'\n';}
  else{++nf;cout<<"FAIL\n";cerr<<"FAIL at "<<n<<" best "<<s.best<<'\n';}
 }
 cerr<<"PASS "<<n-nf<<" FAIL "<<nf<<'\n';
 return nf!=0;
}

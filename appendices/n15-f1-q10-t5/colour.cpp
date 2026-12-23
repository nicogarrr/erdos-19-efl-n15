#include <algorithm>
#include <array>
#include <cstdint>
#include <iostream>
#include <numeric>
#include <random>
#include <vector>
using namespace std;
constexpr int K=15;
using Row=array<int,K>;
int main(){
 ios::sync_with_stdio(false); cin.tie(nullptr);
 int total; if(!(cin>>total)) return 1;
 mt19937 rng(775231);
 for(int id=0;id<total;++id){
  int V; if(!(cin>>V)||V<1||V>105) return 5;
  vector<vector<int>> pts(V),adj(V);
  vector<int> mask(V);
  for(int i=0;i<V;++i){int s; if(!(cin>>s)||s<2||s>5) return 2; for(int j=0;j<s;++j){int x;if(!(cin>>x)||x<0||x>=K||mask[i]&(1<<x))return 2;pts[i].push_back(x);mask[i]|=1<<x;}}
  for(int i=0;i<V;++i) for(int j=0;j<i;++j) if(mask[i]&mask[j]){adj[i].push_back(j);adj[j].push_back(i);}
  vector<int> color(V); bool ok=false;
  for(int restart=0;restart<24&&!ok;++restart){
   vector<Row> counts(V),tabu(V);
   array<int,K> p; iota(p.begin(),p.end(),0); shuffle(p.begin(),p.end(),rng);
   for(int i=0;i<V;++i){
    if(pts[i].size()==2)color[i]=(p[pts[i][0]]+p[pts[i][1]])%K;
    else color[i]=rng()%K;
   }
   int cost=0;
   for(int i=0;i<V;++i){for(int j:adj[i])++counts[i][color[j]];cost+=counts[i][color[i]];}
   cost/=2;int best=cost;
   for(int step=1;step<=16000&&cost;++step){
    int delta=V,pos=-1,cnew=-1,ties=0;
    for(int i=0;i<V;++i){int c=color[i],nc=counts[i][c];if(!nc)continue;
     for(int q=0;q<K;++q)if(q!=c){
      int d=counts[i][q]-nc;
      if(tabu[i][q]>step&&cost+d>=best)continue;
      if(d<delta){delta=d;pos=i;cnew=q;ties=1;}
      else if(d==delta&&rng()%++ties==0){pos=i;cnew=q;}
     }
    }
    if(pos<0)break;
    int prev=color[pos]; color[pos]=cnew;
    for(int j:adj[pos]){--counts[j][prev];++counts[j][cnew];}
    cost+=delta; best=min(best,cost);
    tabu[pos][prev]=step+3+rng()%10+(3*cost)/5;
   }
   ok=(cost==0);
  }
  if(!ok){cerr<<"not found for case "<<id<<'\n';return 3;}
  for(int i=0;i<V;++i) for(int j:adj[i]) if(color[i]==color[j]) return 4;
  for(int i=0;i<V;++i) cout<<char('a'+color[i]);
  cout<<'\n';
 }
}

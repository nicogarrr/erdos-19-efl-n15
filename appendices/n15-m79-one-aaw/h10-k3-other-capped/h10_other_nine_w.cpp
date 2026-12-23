#include <algorithm>
#include <array>
#include <cstdint>
#include <iostream>
#include <string>
#include <vector>
using namespace std;
using U=uint64_t;
vector<int>E,L,C,weight; vector<pair<int,int>> pe; array<int,8> occ;
struct Profile{U pairs;array<int,10> own;};vector<Profile> profile;
long nodes;int root,mode;
void setcol(int l,int c){while(l){int i=__builtin_ctz(l);l&=l-1;occ[i]^=1<<c;}}
int forb(int l){int f=0;while(l){int i=__builtin_ctz(l);l&=l-1;f|=occ[i];}return f;}
bool rec(int n){
 if(++nodes>500000)return false;
 if(!n)return true;
 int ix=-1,mx=-1,F=0;
 for(int i=10;i<(int)L.size();i++)if(C[i]<0){int f=forb(L[i]);if(f==511)return false;
  int s=32*__builtin_popcount((unsigned)f)+weight[i];if(s>mx){ix=i;mx=s;F=f;}}
 for(int c=0;c<9;c++)if(!(F>>c&1)){ C[ix]=c;setcol(L[ix],c);if(rec(n-1))return true;setcol(L[ix],c);C[ix]=-1; }
 return false;
}
int cover(int idx){auto [x,y]=pe[idx];return (1<<x)|(1<<y);}
int main(){
  for(int a=0;a<10;a++)for(int b=a+1;b<10;b++)pe.push_back({a,b});
  for(int a=0;a<10;a++)for(int b=a+1;b<10;b++)for(int c=b+1;c<10;c++){
    int P=(1<<a)|(1<<b)|(1<<c); U clique=0;
    for(int x=0;x<45;x++) if((cover(x)&P)==cover(x))clique|=1ull<<x;
    for(int x=0;x<45;x++)if(!(cover(x)&P)){Profile v{};v.pairs=clique|(1ull<<x);profile.push_back(v);}
    for(int d=c+1;d<10;d++){int Q=P|(1<<d);U m=0;for(int x=0;x<45;x++)if((cover(x)&Q)==cover(x))m|=1ull<<x;Profile v{};v.pairs=m;profile.push_back(v);}
  }
  vector<int> all(profile.size());for(int i=0;i<(int)all.size();i++)all[i]=i;
  for(int l=0;l<256;l++)if(__builtin_popcount((unsigned)l)==2)E.push_back(l);
  unsigned marks;int fixedroot,q;
  long failures=0, roots=0,maxn=0;array<long,4> wits{}, only{};
  while(cin>>q>>marks>>fixedroot){
    L.clear();for(int i=0;i<28;i++)if(marks>>i&1)L.push_back(E[i]);if(q)L.push_back(7);for(int i=0;i<28;i++)if((!q||(E[i]&7)!=E[i])&&!(marks>>i&1))L.push_back(E[i]);
    vector<int> legal;for(int i=0;i<45;i++){auto[a,b]=pe[i];if(!(L[a]&L[b]))legal.push_back(i);}
    vector<U> two,three;
    for(int x:legal)for(int y:legal)if(x<y&&!(cover(x)&cover(y))){
     U m=(1ull<<x)|(1ull<<y);two.push_back(m);
     for(int z:legal)if(y<z&&!((cover(x)|cover(y))&cover(z)))three.push_back(m|(1ull<<z));
    }
    weight.assign(L.size(),0);for(size_t i=0;i<L.size();i++)for(size_t j=0;j<i;j++)if(L[i]&L[j]){weight[i]++;weight[j]++;}
    auto attempt=[&](U m,int d){
     int follow[10];fill(follow,follow+10,-1);
     for(U b=m;b;b&=b-1){auto[i,j]=pe[__builtin_ctzll(b)];follow[j]=i;}
     occ.fill(0);int touched=1<<root;for(int j=0;j<10;j++)touched|=L[j];for(int j=0;j<8;j++)if(j==root||!(touched>>j&1))occ[j]=256;C.assign(L.size(),-1);int slot=0;
     for(int i=0;i<10;i++){C[i]= i==d ? 7 : (follow[i]>=0 ? C[follow[i]] : slot++);setcol(L[i],C[i]);}
     nodes=0;bool yes=rec((int)L.size()-10);maxn=max(maxn,nodes);
     if(yes){wits[mode]++;cout<<q<<' '<<marks<<' '<<root<<' '<<mode<<' '<<m<<' '<<d<<' ';for(int c:C)cout<<c;cout<<'\n';}
     return yes;
    };
    for(root=fixedroot;root==fixedroot;root++){
     roots++;vector<int> rem=all;
     auto reduce=[&](U m){rem.erase(remove_if(rem.begin(),rem.end(),[&](int p){return !(profile[p].pairs&m);}),rem.end());};
     mode=1;
     for(U m:three){if(rem.empty())break;if(none_of(rem.begin(),rem.end(),[&](int p){return !(profile[p].pairs&m);}))continue;if(attempt(m,-1))reduce(m);}
     if(rem.empty()){only[1]++;continue;}
     failures++;cerr<<"FAIL "<<q<<' '<<marks<<' '<<root<<' '<<rem.size()<<'\n';
    }
  }
  cerr<<"profiles "<<profile.size()<<" roots "<<roots<<" failures "<<failures<<" maxnodes "<<maxn<<'\n';
  for(int m=1;m<=3;m++)cerr<<m<<' '<<wits[m]<<' '<<only[m]<<'\n';
  return failures?3:0;
}

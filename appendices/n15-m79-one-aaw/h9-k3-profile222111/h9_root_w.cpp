#include <algorithm>
#include <array>
#include <cstdint>
#include <iostream>
#include <string>
#include <vector>
using namespace std;
using U=uint64_t;
vector<int>E,L,C,weight; vector<pair<int,int>> pe; array<int,8> occ;
struct Profile{U pairs;array<int,9> own;};vector<Profile> profile;
long nodes;int root,mode;
void setcol(int l,int c){while(l){int i=__builtin_ctz(l);l&=l-1;occ[i]^=1<<c;}}
int forb(int l){int f=0;while(l){int i=__builtin_ctz(l);l&=l-1;f|=occ[i];}return f;}
bool rec(int n){
 if(++nodes>500000)return false;
 bool avail=false;for(int v=0;v<8;v++)if(mode==1 ? (v!=root&&!(occ[v]&128)) : !(occ[v]&64)){avail=true;break;}
 if(!avail)return false;if(!n)return true;
 int ix=-1,mx=-1,F=0;
 for(int i=9;i<(int)L.size();i++)if(C[i]<0){int f=forb(L[i]);if(f==255)return false;
  int s=32*__builtin_popcount((unsigned)f)+weight[i];if(s>mx){ix=i;mx=s;F=f;}}
 for(int c=0;c<8;c++)if(!(F>>c&1)){ C[ix]=c;setcol(L[ix],c);if(rec(n-1))return true;setcol(L[ix],c);C[ix]=-1; }
 return false;
}
int cover(int idx){auto [x,y]=pe[idx];return (1<<x)|(1<<y);}
int main(){
  for(int a=0;a<9;a++)for(int b=a+1;b<9;b++)pe.push_back({a,b});
  for(int i=0;i<36;i++)for(int j=i+1;j<36;j++)if(!(cover(i)&cover(j)))for(int k=j+1;k<36;k++){
    if((cover(i)|cover(j))&cover(k))continue;
    Profile v{};v.pairs=(1ull<<i)|(1ull<<j)|(1ull<<k);v.own.fill(-1);int z=0;
    for(int f:{i,j,k}){auto[a,b]=pe[f];v.own[a]=v.own[b]=z++;}for(int &a:v.own)if(a<0)a=z++;
    profile.push_back(v);
  }
  vector<int> all(profile.size());for(int i=0;i<(int)all.size();i++)all[i]=i;
  for(int l=0;l<256;l++)if(__builtin_popcount((unsigned)l)==2)E.push_back(l);
  unsigned marks;unsigned orbit;
  long failures=0, roots=0,maxn=0;array<long,4> wits{}, only{};
  while(cin>>marks>>orbit){
    L.clear();for(int i=0;i<28;i++)if(marks>>i&1)L.push_back(E[i]);L.push_back(7);for(int i=0;i<28;i++)if(((E[i]&7)!=E[i])&&!(marks>>i&1))L.push_back(E[i]);
    vector<int> legal;for(int i=0;i<36;i++){auto[a,b]=pe[i];if(!(L[a]&L[b]))legal.push_back(i);}
    vector<U> two,three;
    for(int x:legal)for(int y:legal)if(x<y&&!(cover(x)&cover(y))){
     U m=(1ull<<x)|(1ull<<y);two.push_back(m);
     for(int z:legal)if(y<z&&!((cover(x)|cover(y))&cover(z)))three.push_back(m|(1ull<<z));
    }
    weight.assign(L.size(),0);for(size_t i=0;i<L.size();i++)for(size_t j=0;j<i;j++)if(L[i]&L[j]){weight[i]++;weight[j]++;}
    auto attempt=[&](U m,int d){
     int follow[9];fill(follow,follow+9,-1);
     for(U b=m;b;b&=b-1){auto[i,j]=pe[__builtin_ctzll(b)];follow[j]=i;}
     occ.fill(0);occ[root]=128;C.assign(L.size(),-1);int slot=0;
     for(int i=0;i<9;i++){C[i]= i==d ? 7 : (follow[i]>=0 ? C[follow[i]] : slot++);setcol(L[i],C[i]);}
     nodes=0;bool yes=rec((int)L.size()-9);maxn=max(maxn,nodes);
     if(yes){wits[mode]++;cout<<marks<<' '<<root<<' '<<mode<<' '<<m<<' '<<d<<' ';for(int c:C)cout<<c;cout<<'\n';}
     return yes;
    };
    for(root=0;root<8;root++){
     roots++;vector<int> rem=all;
     auto reduce=[&](U m){rem.erase(remove_if(rem.begin(),rem.end(),[&](int p){return !(profile[p].pairs&m);}),rem.end());};
     mode=1;
     for(U m:two){if(rem.empty())break;if(none_of(rem.begin(),rem.end(),[&](int p){return !(profile[p].pairs&m);}))continue;if(attempt(m,-1))reduce(m);}
     if(rem.empty()){only[1]++;continue;}
     mode=3;
     for(U m:three){if(rem.empty())break;if(none_of(rem.begin(),rem.end(),[&](int p){return !(profile[p].pairs&m);}))continue;if(attempt(m,-1))reduce(m);}
     if(rem.empty()){only[3]++;continue;}
     struct Pending{int p,a,b;};vector<Pending> rem2;
     for(int k:rem)for(int a=0;a<6;a++)for(int b=a+1;b<6;b++)rem2.push_back({k,a,b});
     mode=2;
     for(U m:two){
      int covered=0;for(U b=m;b;b&=b-1)covered|=cover(__builtin_ctzll(b));
      for(int d=0;d<9;d++)if(!rem2.empty()&&!(covered>>d&1)&&!(L[d]>>root&1)){
       auto fits=[&](Pending x){const auto &p=profile[x.p];return !(p.pairs&m)&&p.own[d]!=x.a&&p.own[d]!=x.b;};
       if(none_of(rem2.begin(),rem2.end(),fits))continue;
       if(attempt(m,d))rem2.erase(remove_if(rem2.begin(),rem2.end(),fits),rem2.end());
      }
      if(rem2.empty())break;
     }
     if(rem2.empty())only[2]++;
     else failures++,cerr<<"FAIL "<<marks<<' '<<root<<' '<<rem.size()<<' '<<rem2.size()<<'\n';
    }
  }
  cerr<<"profiles "<<profile.size()<<" roots "<<roots<<" failures "<<failures<<" maxnodes "<<maxn<<'\n';
  for(int m=1;m<=3;m++)cerr<<m<<' '<<wits[m]<<' '<<only[m]<<'\n';
  return failures?3:0;
}

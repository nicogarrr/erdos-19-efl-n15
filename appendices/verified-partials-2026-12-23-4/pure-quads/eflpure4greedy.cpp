#include <bits/stdc++.h>
using namespace std;
static const int FULL=(1<<15)-1;
uint32_t randstep(uint32_t &x){x^=x<<13; x^=x>>17; x^=x<<5; return x;}
struct Instance{
 vector<int> L; vector<vector<int>> LE; vector<int> deg;
 Instance(vector<int>S,vector<int>a){
  for(int q=0;q<(int)a.size();q++)for(int k=0;k<a[q];k++)S.push_back(1<<q);
  if(S.size()>15)throw runtime_error("n");
  for(int q=0;q<(int)a.size();q++){int v=0;for(int i=0;i<(int)S.size();i++)if(S[i]>>q&1)v|=1<<i;L.push_back(v);}
  int own[15][15]={};
  for(int l:L){assert(__builtin_popcount((unsigned)l)>=3);for(int i=0;i<15;i++)for(int j=i+1;j<15;j++)if((l>>i&1)&&(l>>j&1))assert(own[i][j]++==0);}
  for(int i=0;i<15;i++)for(int j=i+1;j<15;j++)if(!own[i][j])L.push_back((1<<i)|(1<<j));
  LE.resize(L.size()); deg.resize(L.size());
  for(int i=0;i<(int)L.size();i++){
    for(int p=0;p<15;p++)if(L[i]>>p&1)LE[i].push_back(p);
    for(int j=0;j<(int)L.size();j++)if(i!=j&&(L[i]&L[j]))deg[i]++;
  }
 }
 bool verify(const vector<int>& col){
  int point[15]={},own[15][15]={}; assert(col.size()==L.size());
  for(size_t i=0;i<L.size();i++){
   int c=col[i]; if(c<0||c>=15)return false;
   int mark=1<<c;
   for(int a:LE[i]){if(point[a]&mark)return false;point[a]|=mark;for(int b:LE[i])if(a<b)own[a][b]++;}
  }
  for(int i=0;i<15;i++)for(int j=i+1;j<15;j++)if(own[i][j]!=1)return false;
  return true;
 }
 bool solve(vector<int>&col,int seed){
  int N=L.size();uint32_t rng=12345+seed*654323;col.assign(N,-1);
  int point[15]={}; vector<int> tie(N); for(int i=0;i<N;i++)tie[i]=seed?randstep(rng)%4096:0;
  // permutation of hue preference, no backtrack
  for(int t=0;t<N;t++){
    int best=-1,bscore=-1,bmask=0;
    for(int i=0;i<N;i++)if(col[i]<0){
      int forb=0;for(int p:LE[i])forb|=point[p];
      int sat=__builtin_popcount((unsigned)forb);
      if(sat==15)return false;
      int score=sat*(4096*128)+deg[i]*4096+tie[i];
      if(score>bscore){bscore=score;best=i;bmask=forb;}
    }
    int avail=FULL^bmask;
    // prefer tint already used frequently, default smallest; alternate random
    int c=__builtin_ctz((unsigned)avail);
    if(seed>0){
      int n=randstep(rng)%__builtin_popcount((unsigned)avail);
      while(n--)avail&=avail-1;
      c=__builtin_ctz((unsigned)avail);
    }
    col[best]=c;for(int p:LE[best])point[p]|=1<<c;
  }
  return verify(col);
 }
};
int main(int argc,char**argv){
 int n,m; long long ok=0,bad=0,total=0; vector<long long> tried(21);
 int limit=atoi(argv[1]);
 while(cin>>n>>m){assert(n>=1&&n<=15);vector<int>C(m),a(n);for(int&i:C)cin>>i;for(int&i:a)cin>>i;
  Instance I(C,a);vector<int>col;bool solved=false;
  for(int i=0;i<limit;i++){
   if(I.solve(col,i)){solved=true;tried[min(i,20)]++;break;}
  }
  total++;
  if(solved){ok++;for(int c:col)cout<<c<<' ';cout<<'\n';}
  else {bad++;cout<<"FAIL\n";}
  if(total%10000==0)cerr<<"progress "<<total<<" ok="<<ok<<" bad="<<bad<<'\n';
 }
 cerr<<"total="<<total<<" ok="<<ok<<" bad="<<bad<<'\n';for(int i=0;i<=20;i++)if(tried[i])cerr<<i<<':'<<tried[i]<<' ';cerr<<'\n';
}

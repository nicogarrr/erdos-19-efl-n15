#include <bits/stdc++.h>
using namespace std;
using U=__uint128_t; using S=uint32_t;
using Sig=vector<S>;
struct Case {int z; Sig sig;bool operator==(const Case&o)const{return z==o.z&&sig==o.sig;}};
struct H { size_t operator()(Case const&a)const {size_t h=a.z+0x9e3779b9;for(S x:a.sig)h^=size_t(x)+0x9e3779b9+(h<<6)+(h>>2);return h;}};
int n,t; const int Q=10;
Sig canonical(const Sig& s){
  vector<pair<S,vector<int>>> ps;
  for(S p:s){vector<int> vs;for(S v=p;v;v&=v-1)vs.push_back(__builtin_ctz(v));ps.emplace_back(p,vs);}
  function<Sig(vector<int>)> visit=[&](vector<int> c)->Sig {
    for(;;){
      vector<vector<uint64_t>> keys(n);
      for(const auto& point:ps){
        auto& vs=point.second; int g[8],nc=0;for(int j:vs)g[nc++]=c[j]+1;
        sort(g,g+nc); uint64_t key=0; for(int i=0;i<nc;i++)key|=uint64_t(g[i])<<(5*(7-i));
        for(int j:vs)keys[j].push_back(key);
      }
      for(auto& key:keys)sort(key.begin(),key.end());
      vector<int> order(n);iota(order.begin(),order.end(),0);
      auto lt=[&](int a,int b){return c[a]!=c[b]?c[a]<c[b]:keys[a]<keys[b];};
      sort(order.begin(),order.end(),lt);
      vector<int> newc(n);for(int i=1;i<n;i++)newc[order[i]]=newc[order[i-1]]+lt(order[i-1],order[i]);
      if(newc==c)break;
      c=newc;
    }
    vector<vector<int>> cells(*max_element(c.begin(),c.end())+1);
    for(int i=0;i<n;i++)cells[c[i]].push_back(i);
    int idx=-1;for(int i=0;i<(int)cells.size();i++)if(cells[i].size()>1&&(idx<0||cells[i].size()<cells[idx].size()))idx=i;
    if(idx<0){Sig res;for(auto& point:ps){S v=0;for(int j:point.second)v|=S(1)<<c[j];res.push_back(v);}sort(res.begin(),res.end());return res;}
    Sig best;for(int v:cells[idx]){auto x=c;for(int i=0;i<n;i++)x[i]+=c[i]>idx||(c[i]==idx&&i!=v);auto opt=visit(x);if(best.empty()||opt<best)best=move(opt);}return best;
  };
  vector<int> c(n,2);c[0]=0;for(int i=1;i<=Q;i++)c[i]=1;
  return visit(c);
}
struct Tri {int a,b,c;U E;};
int bits(U x){return __builtin_popcountll(uint64_t(x))+__builtin_popcountll(uint64_t(x>>64));}
int bit(U x){auto a=uint64_t(x);return a?__builtin_ctzll(a):64+__builtin_ctzll(uint64_t(x>>64));}
int main(int argc,char**argv){
  if(argc<2||argc>4)return 1;
  t=atoi(argv[1]);n=11+t;
  int l=argc>=3?atoi(argv[2]):0,h=argc>=4?atoi(argv[3]):5021;
  if(t<5||t>11||l<0||l>=h||h>5021)return 2;
  U e[15][15]={},star[15]={};int ord=0;
  for(int i=0;i<15;i++)for(int j=i+1;j<15;j++){U b=U(1)<<ord++;e[i][j]=b;star[i]|=b;star[j]|=b;}
  vector<Tri> all;
  for(int i=0;i<15;i++)for(int j=i+1;j<15;j++)for(int k=j+1;k<15;k++)all.push_back({i,j,k,e[i][j]|e[i][k]|e[j][k]});
  unordered_set<Case,H> out; vector<Tri> chosen;
  size_t raw=0; string ss,col;int z,tt,qq,id=0;
  while(cin>>tt>>qq>>z>>ss>>col){
    if(id++<l)continue;if(id>h)break;
    if(tt!=0||qq!=Q)return 3;
    vector<S> points;while(!ss.empty()){auto j=ss.find('.');points.push_back(stoul(ss.substr(0,j)));if(j==string::npos)break;ss.erase(0,j+1);}
    for(int i=0;i<=Q;i++){int missing=i?4:5;for(S p:points)missing-=bool(p&(S(1)<<i));if(missing<0)return 4;while(missing--)points.push_back(S(1)<<i);}
    if(points.size()+z!=15)return 5;points.resize(15,0);
    U R=0;for(int i=0;i<15;i++)for(int j=i+1;j<15;j++)if(!(points[i]&points[j]))R|=e[i][j];
    if(bits(R)!=35)return 6;
    vector<Tri> T;for(Tri a:all)if((a.E&R)==a.E)T.push_back(a);
    function<void(U,int)> run=[&](U R,int k){
      if(!k){raw++;auto child=points;for(int i=0;i<t;i++){auto a=chosen[i];S b=S(1)<<(11+i);child[a.a]|=b;child[a.b]|=b;child[a.c]|=b;}
        Sig sig;int zz=0;for(S p:child){zz+=!p;if(__builtin_popcount(p)>=2)sig.push_back(p);}
        out.insert(Case{zz,canonical(sig)});return;}
      if(bits(R)<3*k)return;
      U covered=0;array<int,105> count{};
      for(auto a:T)if((a.E&R)==a.E){covered|=a.E;for(U x=a.E;x;x&=x-1)++count[bit(x)];}
      int loss=bits(covered)-3*k;if(loss<0)return;
      int odd=0;for(U s:star)odd+=bits(s&covered)%2;if(odd>2*loss)return;
      int p=bit(covered);for(U x=covered;x;x&=x-1){int b=bit(x);if(count[b]<count[p])p=b;}
      U b=U(1)<<p;if(loss)run(covered^b,k);
      for(auto a:T)if((a.E&b)&&(a.E&covered)==a.E){chosen.push_back(a);run(covered^a.E,k-1);chosen.pop_back();}
    };
    run(R,t);
  }
  vector<const Case*> sorted; map<int,int> zs;
  for(auto& a:out){sorted.push_back(&a);++zs[a.z];}
  sort(sorted.begin(),sorted.end(),[](const Case*a,const Case*b){return tie(a->z,a->sig)<tie(b->z,b->sig);});
  for(auto pp:sorted){auto& a=*pp;cout<<t<<' '<<Q<<' '<<a.z<<' ';bool first=true;for(auto s:a.sig){if(!first)cout<<'.';first=false;cout<<s;}cout<<'\n';}
  cerr<<"t="<<t<<" q=10 range="<<l<<','<<h<<" packs="<<raw<<" orbits="<<out.size();for(auto [k,v]:zs)cerr<<" z"<<k<<'='<<v;cerr<<'\n';
}

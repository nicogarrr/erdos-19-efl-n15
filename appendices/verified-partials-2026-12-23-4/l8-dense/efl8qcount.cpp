#include <bits/stdc++.h>
using namespace std;
using C=vector<int>;
using Key=string;
int pop(int x){return __builtin_popcount((unsigned)x);}
Key key(const C &c){Key k;for(int s:c)k.push_back((char)s);return k;}
C decode(const Key &k){C c;for(unsigned char s:k)c.push_back(s);return c;}
vector<vector<int>> groups(const C &c,int n){
 map<vector<int>,vector<int>> M;
 for(int i=0;i<n;i++){vector<int>s;for(int v:c)if(v>>i&1)s.push_back(pop(v));sort(s.begin(),s.end());M[s].push_back(i);}
 vector<vector<int>> G;for(auto &p:M)G.push_back(p.second);return G;
}
template<class F> void permutations_groups(const vector<vector<int>>&G,int n,bool into_ordered,F f){
 int pi[8],start[8]={};
 for(int g=1;g<(int)G.size();g++)start[g]=start[g-1]+G[g-1].size();
 auto rec=[&](auto &self,int g)->void{
  if(g==(int)G.size()){f(pi);return;}
  auto a=G[g];if(into_ordered)iota(a.begin(),a.end(),start[g]);
  do{for(int j=0;j<(int)a.size();j++)pi[G[g][j]]=a[j];self(self,g+1);}
  while(next_permutation(a.begin(),a.end()));
 };
 rec(rec,0);
}
C permute_collection(const C&c,const int*pi){
 C b; b.reserve(c.size());
 for(int s:c){int v=0;while(s){int i=__builtin_ctz((unsigned)s);s&=s-1;v|=1<<pi[i];}b.push_back(v);}
 sort(b.begin(),b.end());return b;
}
Key canon(const C&c,int n){
 auto G=groups(c,n);C best; bool first=true;
 permutations_groups(G,n,true,[&](const int*pi){C b=permute_collection(c,pi);if(first||b<best){best=move(b);first=false;}});
 return key(best);
}
int main(int argc,char**argv){
 int N=argc>1?atoi(argv[1]):8; int qmin=argc>2?atoi(argv[2]):1;unordered_set<Key> old={Key()}; 
 for(int n=0;n<N;n++){
  unordered_set<Key> next;long long aug=0;int newbit=1<<n,full=newbit-1;
  for(auto &k:old){
   C c=decode(k),d(n); for(int s:c)for(int i=0;i<n;i++)if(s>>i&1)d[i]++;
   int eligible=0;for(int i=0;i<n;i++)if(d[i]<4)eligible|=1<<i;
   auto rec=[&](auto&self,int idx,int used,int joined,C&cur)->void{
    if(idx==(int)c.size()){
     int left=(full^used)&eligible;
     for(int subset=left;;subset=(subset-1)&left){
      if(joined+pop(subset)<=4){C ext=cur;for(int i=0;i<n;i++)if(subset>>i&1)ext.push_back(newbit|1<<i);sort(ext.begin(),ext.end());next.insert(canon(ext,n+1));aug++;}
      if(subset==0)break;
     }return;
    }
    int s=c[idx];cur.push_back(s);self(self,idx+1,used,joined,cur);cur.pop_back();
    if(joined<4&&!(s&used)){cur.push_back(s|newbit);self(self,idx+1,used|s,joined+1,cur);cur.pop_back();}
   };
   C temp;rec(rec,0,0,0,temp);
  }
  old=move(next);cerr<<"C level "<<n+1<<" augmented "<<aug<<" canon orbits "<<old.size()<<endl;
 }
 vector<Key> K(old.begin(),old.end());sort(K.begin(),K.end(),[](const Key&a,const Key&b){return decode(a)<decode(b);});
 long long total=0;map<pair<int,int>,long long> strata;vector<array<int,8>> st;
 for(auto&k:K){
  C c=decode(k);vector<int>d(N);for(int s:c)for(int i=0;i<N;i++)if(s>>i&1)d[i]++;
  int to4=0;for(int i=0;i<N;i++)if(d[i]==4)to4|=1<<i;
  // size choices by bitmask b indicating quads. d<=4.
  auto G=groups(c,N);st.clear();
  permutations_groups(G,N,false,[&](const int*pi){
    if(permute_collection(c,pi)==c){array<int,8>a{};for(int i=0;i<N;i++)a[i]=pi[i];st.push_back(a);}
  });
  assert(st.size());
  for(int b=1;b<(1<<N);b++){
    if((b&to4)!=to4||pop(b)<qmin)continue;int support=c.size();
    vector<int>a(N);for(int i=0;i<N;i++){a[i]=3+((b>>i)&1)-d[i];assert(a[i]>=0);support+=a[i];}
    if(support<11||support>15)continue;
    bool canon=true;for(auto&pi:st){int x=0;for(int i=0;i<N;i++)if((b>>i)&1)x|=1<<pi[i];if(x<b){canon=false;break;}}
    if(!canon)continue;
    total++;strata[{pop(b),support}]++;
    if(argc>2){cout<<N<<' '<<c.size(); for(int s:c)cout<<' '<<s;for(int q:a)cout<<' '<<q;cout<<'\n';}
  }
 }
 cerr<<"N="<<N<<" max4 mixed total="<<total<<endl;
 for(auto [k,v]:strata)cerr<<k.first<<' '<<k.second<<' '<<v<<'\n';
}

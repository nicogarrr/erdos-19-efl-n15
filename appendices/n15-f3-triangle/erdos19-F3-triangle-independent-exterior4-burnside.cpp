// Independent joint Burnside calculation, exactly four exterior marks.
#include <algorithm>
#include <array>
#include <bitset>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <unordered_map>
#include <vector>
using namespace std;
using U=unsigned;using N=uint64_t;using P=array<int,3>;using S=bitset<346>;
U b(int i){return 1u<<i;}
int count(U m){return __builtin_popcount(m);}
int low(U m){return __builtin_ctz(m);}
vector<P> perm(){P p{0,1,2};vector<P> r;do{r.push_back(p);}while(next_permutation(p.begin(),p.end()));return r;}
vector<U> I,O;vector<S> toO,oa,upper;vector<U> ia;array<int,32768> ii,oi;
struct PC{int len;U own,adj;S oadj;};
struct OC{int len;S own,adj;};
U im(U m,const array<U,15>& a){U r=0;while(m){r|=a[low(m)];m &=m-1;}return r;}
int main(){
  const auto pp=perm();ii.fill(-1);oi.fill(-1);
  array<U,3> Q{b(0)|b(1)|b(2)|b(10)|b(11),b(3)|b(4)|b(5)|b(9)|b(11),b(6)|b(7)|b(8)|b(9)|b(10)};
  for(int a=0;a<3;++a)for(int d=3;d<6;++d)for(int c=6;c<9;++c){U m=b(a)|b(d)|b(c);ii[m]=I.size();I.push_back(m);}
  for(U m=0;m<32768;++m)if((m>>12)&&(count(m)==3||count(m)==4)&&all_of(Q.begin(),Q.end(),[&](U q){return count(q&m)<=1;})){oi[m]=O.size();O.push_back(m);}
  assert(O.size()==346);
  for(U m:I){U i=0;S s;for(int j=0;j<int(I.size());++j)if(count(m&I[j])<=1)i|=b(j);for(int j=0;j<int(O.size());++j)if(count(m&O[j])<=1)s.set(j);ia.push_back(i);toO.push_back(s);}
  for(int i=0;i<int(O.size());++i){S s,u;for(int j=0;j<int(O.size());++j)if(count(O[i]&O[j])<=1){s.set(j);if(i<j)u.set(j);}oa.push_back(s);upper.push_back(u);}
  array<N,10> fixed{};int group=0;
  for(auto p:pp)for(auto a:pp)for(auto d:pp)for(auto c:pp){
    array<U,15> act{};array<P,3> w{a,d,c};for(int g=0;g<3;g++){act[9+g]=b(9+p[g]);for(int j=0;j<3;++j)act[3*g+j]=b(3*p[g]+w[g][j]);}
    vector<PC> pi;U seen=0;for(int i=0;i<int(I.size());++i)if(!(seen&b(i))){int j=i,n=0;U own=0,adj=(b(27)-1);S s;s.set();do{++n;own|=b(j);adj&=ia[j];s&=toO[j];j=ii[im(I[j],act)];assert(j>=0);}while(j!=i);seen|=own;
      bool good=true;for(U r=own;r;r&=r-1)if(((own^b(low(r)))&ia[low(r)])!=(own^b(low(r))))good=false;if(good)pi.push_back({n,own,adj,s});}
    for(auto e:pp){++group;for(int i=0;i<3;++i)act[12+i]=b(12+e[i]);
      vector<OC> o2,o3,o4;S single,closed;
      for(int i=0;i<int(O.size());++i)if(!closed.test(i)){int j=i,n=0;S own,adj;adj.set();vector<int> ch;bool good=true;
        do{++n;own.set(j);for(int k:ch)if(!oa[j].test(k))good=false;ch.push_back(j);adj&=oa[j];j=oi[im(O[j],act)];assert(j>=0);}while(j!=i);closed|=own;
        if(good){if(n==1)single.set(i);if(n==2)o2.push_back({n,own,adj});if(n==3)o3.push_back({n,own,adj});if(n==4)o4.push_back({n,own,adj});}}
      auto pairs=[&](const S& s){N z=0;for(size_t i=s._Find_first();i<s.size();i=s._Find_next(i))z+=(s&upper[i]).count();return z;};
      auto four=[&](const S& allowed){S s=allowed&single;N z=0;
        for(size_t i=s._Find_first();i<s.size();i=s._Find_next(i)){S v=s&upper[i];for(size_t j=v._Find_first();j<v.size();j=v._Find_next(j))z+=pairs(v&upper[j]);}
        for(size_t i=0;i<o2.size();++i)if((allowed&o2[i].own)==o2[i].own){z+=pairs(s&o2[i].adj);for(size_t j=i+1;j<o2.size();++j)if((allowed&o2[i].adj&o2[j].own)==o2[j].own)++z;}
        for(auto& x:o3)if((allowed&x.own)==x.own)z+=(s&x.adj).count();
        for(auto& x:o4)if((allowed&x.own)==x.own)++z;
        return z;
      };
      unordered_map<S,N> memo;
      auto visit=[&](auto&& self,size_t start,int t,U allow,const S& s)->void{
        auto [it,added]=memo.emplace(s,0);if(added)it->second=four(s);fixed[t]+=it->second;
        for(size_t j=start;j<pi.size();++j)if((allow&pi[j].own)==pi[j].own)self(self,j+1,t+pi[j].len,allow&pi[j].adj,s&pi[j].oadj);
      };
      S all;all.set();visit(visit,0,0,b(27)-1,all);
    }
  }
  assert(group==7776);cout<<"Anchor group "<<group<<"; exterior candidates "<<O.size()<<'\n';N all=0;for(int i=0;i<10;++i){assert(fixed[i]%group==0);cout<<i<<' '<<fixed[i]/group<<'\n';all+=fixed[i]/group;}cout<<"Total: "<<all<<'\n';
}

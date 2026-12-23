#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <cstdlib>
#include <functional>
#include <iostream>
#include <set>
#include <unordered_set>
#include <vector>
using namespace std;
using U=uint64_t;
using Sig=array<uint8_t,8>;
struct Perm{array<uint8_t,128>x;array<uint8_t,35>t;};
vector<Perm>P;vector<array<int,2>>Omit;
vector<int>E,T;array<unsigned,35>pairs;
vector<pair<U,unsigned>>packs;
set<Sig> raw;
vector<int> slots;
void make(Sig&s,int i,int n){if(i==(int)slots.size()){if(n<6)return;auto t=s;sort(t.begin(),t.end());raw.insert(t);return;}
 int e=1<<slots[i];for(int j=0;j<n;j++)if(!(s[j]&e)&&__builtin_popcount(s[j])<4){s[j]|=e;make(s,i+1,n);s[j]^=e;}
 if(n<8){s[n]=e;make(s,i+1,n+1);s[n]=0;}}
Sig perm_sig(const Sig&s,const Perm&p){Sig t;for(int i=0;i<8;i++)t[i]=p.x[s[i]];sort(t.begin(),t.end());return t;}
U poly(U m,const Perm&p){U u=0;for(;m;m&=m-1)u|=U(1)<<p.t[__builtin_ctzll(m)];return u;}
void pure(U m,unsigned o,int i,int n){packs.push_back({m,o});if(n==5)return;for(;i<35;i++)if(!(pairs[i]&o))pure(m|(U(1)<<i),o|pairs[i],i+1,n+1);}
struct Lines{array<int,21>L,D;int n;};
Lines lines(U m,unsigned o){Lines l{};for(;m;m&=m-1)l.L[l.n++]=T[__builtin_ctzll(m)];for(int i=0;i<21;i++)if(!(o>>i&1))l.L[l.n++]=E[i];for(int i=0;i<l.n;i++)for(int j=0;j<l.n;j++)l.D[i]+=bool(l.L[i]&l.L[j]);return l;}
struct Search{array<int,7>colors;const Lines&l;array<unsigned,21>linebits;int rem;
 Search(const array<int,7>&cs,const Lines&L):colors(cs),l(L){rem=(1<<l.n)-1;}
 bool go(unsigned rem){if(!rem)return true;int ix=-1,best=1000,allow=0;
  for(unsigned r=rem;r;r&=r-1){int i=__builtin_ctz(r),no=0;for(unsigned x=l.L[i];x;x&=x-1)no|=colors[__builtin_ctz(x)];int a=255^no;if(!a)return false;int z=__builtin_popcount(a)*32-l.D[i];if(z<best){best=z;ix=i;allow=a;}}
  int rest=rem^(1<<ix);for(;allow;allow&=allow-1){int bit=allow&-allow;for(unsigned x=l.L[ix];x;x&=x-1)colors[__builtin_ctz(x)]^=bit;if(go(rest))return true;for(unsigned x=l.L[ix];x;x&=x-1)colors[__builtin_ctz(x)]^=bit;}
  return false;}
};
int main(int argc,char**argv){assert(argc==5);int r=atoi(argv[1]),tag=atoi(argv[2]),beg=atoi(argv[3]),end=atoi(argv[4]);assert(0<=tag&&tag<=3&&0<=r&&r<=1);
 array<int,7>F{1,1,1,1,1,1,1};F[0]=(tag==1||tag==3)?3:2;F[1]=(tag==0||tag==3)?2:1;for(int i=0;i<7;i++)for(int k=0;k<F[i];k++)slots.push_back(i);
 for(int a=0;a<7;a++)for(int b=a+1;b<7;b++){E.push_back((1<<a)|(1<<b));for(int c=b+1;c<7;c++)T.push_back((1<<a)|(1<<b)|(1<<c));}
 for(int i=0;i<35;i++)for(int j=0;j<21;j++)if((T[i]&E[j])==E[j])pairs[i]|=1<<j;
 array<int,7>Q{0,1,2,3,4,5,6};do{bool ok=true;for(int k=0;k<7;k++)if(F[k]!=F[Q[k]]){ok=false;break;}if(!ok)continue;Perm p{};for(int i=1;i<128;i++){int k=__builtin_ctz(i);p.x[i]=p.x[i&(i-1)]|(1<<Q[k]);}for(int i=0;i<35;i++)p.t[i]=find(T.begin(),T.end(),p.x[T[i]])-T.begin();P.push_back(p);}while(next_permutation(Q.begin(),Q.end()));
 if(r==0) {
  if(tag==0||tag==2) Omit.push_back({0,0});
 } else {
  for(int a:E){if(tag==1&&!(a&1))continue;if(tag==3&&a!=3)continue;
   int m=a;for(auto&p:P)m=min(m,(int)p.x[a]);if(m==a)Omit.push_back({0,a});
  }
 }
 sort(Omit.begin(),Omit.end());cerr<<"DOMAIN "<<r<<' '<<tag<<" omitted="<<Omit.size()<<endl;if(end<0)end=Omit.size();
 Sig tmp{};make(tmp,0,0);pure(0,0,0,0);
 for(int t=beg;t<end;t++){
  auto [a,b]=Omit.at(t);vector<int>G;for(int i=0;i<(int)P.size();i++)if(P[i].x[b]==b)G.push_back(i);
  unsigned o=b?(1<<int(find(E.begin(),E.end(),b)-E.begin())):0;vector<pair<U,Lines>>PP;
  for(auto [m,oc]:packs)if(!(o&oc)&&__builtin_popcountll(m)<=5-r)PP.push_back({m,lines(m,o|oc)});
  long long checks=0,fail=0,pat=0,actual=0;for(auto s:raw){vector<int>H;bool canonical=true;for(int i:G){auto z=perm_sig(s,P[i]);if(z<s){canonical=false;break;}if(z==s&&i)H.push_back(i);}if(!canonical)continue;pat++;
   array<int,7>colors{};for(int c=0;c<8;c++)for(unsigned x=s[c];x;x&=x-1)colors[__builtin_ctz(x)]|=1<<c;
   for(auto&[m,l]:PP){bool first=true;int stab=1;for(int j:H){U img=poly(m,P[j]);if(img<m){first=false;break;}if(img==m)stab++;}if(!first)continue;checks++;assert((H.size()+1)%stab==0);actual+=(H.size()+1)/stab;Search S(colors,l);
    if(!S.go(S.rem)){fail++;cout<<t<<' '<<a<<' '<<b<<' '<<m;for(int v:s)cout<<' '<<v;cout<<endl;}}
  }
  assert(actual==pat*(long long)PP.size());cerr<<t<<' '<<a<<' '<<b<<' '<<pat<<' '<<PP.size()<<' '<<checks<<' '<<fail<<endl;
 }
}

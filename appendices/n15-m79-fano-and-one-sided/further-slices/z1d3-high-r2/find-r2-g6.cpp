#include <algorithm>
#include <array>
#include <cassert>
#include <iostream>
#include <numeric>
#include <random>
#include <string>
#include <vector>
using namespace std;
int pc(unsigned x){return __builtin_popcount(x);}
int main(int argc,char**argv){assert(argc==3);int z=stoi(argv[1]),n=15-z;bool verify=string(argv[2])=="verify";assert(z>=0&&z<=2);
vector<unsigned> A;for(unsigned a=0;a<32768;a++)if(pc(a)==7)A.push_back(a);vector<int> ord(A.size());iota(ord.begin(),ord.end(),0);mt19937 g(730419);shuffle(ord.begin(),ord.end(),g);vector<vector<uint8_t>> B;array<int,32768> ix;ix.fill(-1);
if(!verify)for(unsigned t=0;t<(1u<<n);t++)if(pc(t)==3){ix[t]=B.size();vector<uint8_t> L;for(unsigned a:A){int k=pc(t&a);L.push_back(k==1?1:k==2?16:0);}B.push_back(move(L));}
long long seen=0,tests=0,bad=0;unsigned N=n+13,m=1+(N*(N-1)/2+5)/6;string line;while(getline(cin,line)){
 assert(line.size()>=m&&line[0]-63==(int)N);if(verify)assert(line[m]=='\t');else if(line.size()>m)assert(line[m]=='\t');
 array<unsigned,13>T{};vector<int>d(N);for(unsigned v=1,i=0;v<N;v++)for(unsigned u=0;u<v;u++,i++){unsigned h=line[1+i/6]-63;assert(h<=63);if(h>>(5-i%6)&1){assert(u<(unsigned)n&&v>=(unsigned)n);T[v-n]|=1u<<u;d[u]++;}}
 for(int j=0;j<n;j++)assert(1<=d[j]&&d[j]<=3);
 for(int i=0;i<13;i++){assert(pc(T[i])==3);for(int j=0;j<i;j++)assert(pc(T[i]&T[j])<=1);}
 auto good=[&](unsigned a){int r=0,h=0;for(unsigned e:T){int k=pc(a&e);r+=k==2;h+=k==1;}return pc(a)==7&&r==2&&h>=8;};
 seen++; if(verify){unsigned a=stoul(line.substr(m+1));assert(a<32768&&good(a));continue;}
 array<const uint8_t*,13>L;for(int i=0;i<13;i++){assert(ix[T[i]]>=0);L[i]=B[ix[T[i]]].data();}
 bool hit=false;for(size_t j=0;j<ord.size();j++){auto p=ord[j];unsigned k=0;for(auto l:L)k+=l[p];tests++;if((k>>4)==2&&(k&15)>=8){unsigned a=A[p];assert(good(a));cout<<a<<'\n';if(j)swap(ord[j],ord[j/3]);hit=true;break;}}
 if(!hit){bad++;cout<<0<<'\n';cerr<<"GAP "<<line.substr(0,m)<<'\n';}
}assert(cin.eof()&&seen);cerr<<"seen="<<seen<<" tests="<<tests<<" bad="<<bad<<" verify="<<verify<<'\n';return bad!=0;}

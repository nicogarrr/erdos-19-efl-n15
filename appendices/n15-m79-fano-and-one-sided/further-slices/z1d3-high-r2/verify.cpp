#include <array>
#include <charconv>
#include <cstdint>
#include <iostream>
#include <string>
using namespace std;
static constexpr unsigned N=27, points=14;
static constexpr unsigned bits=N*(N-1)/2, chars=(bits+5)/6;
static constexpr uint64_t expected=729322;
static const char* check(const string& row) {
 if(row.size()<=chars+2 || row[0]!=char(63+N) || row[1+chars]!='\t') return "shape";
 for(unsigned k=1;k<=chars;k++) if(row[k]<'?'||row[k]>'~') return "graph6 character";
 if((row[chars]-63) & ((1u<<(6*chars-bits))-1)) return "graph6 padding";
 unsigned a=0; const char *first=row.data()+chars+2, *last=row.data()+row.size();
 auto ret=from_chars(first,last,a);
 if(ret.ec!=errc()||ret.ptr!=last||a>=32768||__builtin_popcount(a)!=7) return "invalid shore mask";
 array<array<bool,points>,points> owned{};
 array<unsigned,points> degrees{};
 unsigned h=0,r=0;
 for(unsigned n=1,i=0;n<N;n++){
   array<unsigned,3> v{}; unsigned count=0,s=0;
   for(unsigned p=0;p<n;p++,i++){
     if(!((row[1+i/6]-63) & (1u<<(5-i%6)))) continue;
     if(n<points||p>=points||count==3) return "nonincidence edge or oversized line";
     degrees[p]++; s+=(a>>p)&1u;
     for(unsigned l=0;l<count;l++){
       if(owned[v[l]][p]) return "pair owned twice";
       owned[v[l]][p]=true;
     }
     v[count++]=p;
   }
   if(n>=points){if(count!=3)return "line size"; h+=(s==1); r+=(s==2);}
 }
 unsigned maxdeg=0;
 for(unsigned d:degrees){if(!d||d>3)return "point degree";if(d>maxdeg)maxdeg=d;}
 if(maxdeg!=3)return "maximum degree";
 if(r!=2||h<8)return "cut predicate";
 return nullptr;
}
int main(){
 string row; uint64_t n=0;
 while(getline(cin,row)){++n;if(auto err=check(row)){cerr<<"row "<<n<<": "<<err<<'\n';return 1;}}
 if(!cin.eof()||n!=expected){cerr<<"row count "<<n<<", expected "<<expected<<'\n';return 1;}
 cout<<"OK "<<n<<" cuts with r=2, h>=8\n";
}

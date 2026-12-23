#include <algorithm>
#include <array>
#include <bit>
#include <cassert>
#include <charconv>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <sstream>
#include <string>
#include <vector>
using namespace std;
using P=array<unsigned,15>;
struct Row {int t,q,z; vector<unsigned> shared; string colours;};
static unsigned num(const string_view s){unsigned v;auto [p,e]=from_chars(s.data(),s.data()+s.size(),v);assert(e==errc{}&&p==s.data()+s.size());return v;}
static Row rowread(const string&row){Row r;istringstream in(row);string sig,trailer;assert(in>>r.t>>r.q>>r.z>>sig>>r.colours);assert(!(in>>trailer));assert(r.q==10&&(r.t==3||r.t==4)&&r.z>=0&&r.z<=15);size_t a=0,b;do {b=sig.find('.',a);unsigned m=num(string_view(sig).substr(a,b==string::npos?b:b-a));assert(m<(1u<<(1+r.q+r.t))&&popcount(m)>=2&&(r.shared.empty()||r.shared.back()<m));r.shared.push_back(m);a=b+1;}while(b!=string::npos);return r;}
static P geometry(const Row&r){P p{};int n=0;array<int,15> degree{};for(auto s:r.shared){assert(n<15);p[n++]=s;for(auto b=s;b;b&=b-1)degree[countr_zero(b)]++;}for(int k=0;k<1+r.t+r.q;k++){int cap=k==0?5:k<=r.q?4:3;assert(degree[k]<=cap);for(int i=degree[k];i<cap;i++){assert(n<15);p[n++]=1u<<k;}}assert(n+r.z==15);return p;}
static pair<int,int> check(const Row&r){P p=geometry(r);array<unsigned,15> at{};array<array<unsigned,15>,15> owner{};int i=0,inc=0,pairs=0;
 auto use=[&](unsigned line){assert(i<(int)r.colours.size());char col=r.colours[i++];assert(col>='a'&&col<='o');unsigned c=1u<<(col-'a');for(unsigned a=line;a;a&=a-1){int x=countr_zero(a);assert(!(at[x]&c));at[x]|=c;inc++;for(unsigned b=a&(a-1);b;b&=b-1){int y=countr_zero(b);assert(owner[x][y]++==0);pairs++;}}};
 for(int k=0;k<1+r.q+r.t;k++){unsigned line=0;for(int x=0;x<15;x++)if(p[x]&(1u<<k))line|=1u<<x;use(line);}
 for(int x=0;x<15;x++)for(int y=x+1;y<15;y++){if(!owner[x][y])use((1u<<x)|(1u<<y));assert(owner[x][y]==1);}
 assert(i==96-2*r.t-5*r.q&&i==(int)r.colours.size());assert(pairs==105);return {pairs,inc};}
#ifndef NO_MAIN
int main(int argc,char**argv){assert(argc==3);unsigned target=num(argv[1]);ifstream in(argv[2]);assert(in);string line;uint64_t n=0,pp=0,inc=0;array<int,16> z{};while(getline(in,line)){auto r=rowread(line);assert(unsigned(r.t)==target);auto [p,c]=check(r);n++;pp+=p;inc+=c;z[r.z]++;}assert(in.eof()&&n);cout<<n<<' '<<pp<<' '<<inc;for(unsigned i=0;i<z.size();i++)if(z[i])cout<<' '<<i<<':'<<z[i];cout<<'\n';}
#endif

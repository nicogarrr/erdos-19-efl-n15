#include <array>
#include <charconv>
#include <fstream>
#include <iostream>
#include <sstream>
#include <string>
using namespace std;
static bool parse(const string& s,unsigned& v){
 auto p=from_chars(s.data(),s.data()+s.size(),v);
 return p.ec==errc()&&p.ptr==s.data()+s.size();
}
static const char* check(const string& g,const string& w,unsigned u,array<unsigned,7>& prev){
 unsigned a=0;
 if(!parse(w,a)||a>=32768||__builtin_popcount(a)!=7)return "invalid shore mask";
 array<unsigned,7> raw{};
 istringstream s(g); string word;
 for(auto& m:raw)if(!(s>>word)||!parse(word,m)||m>=8192||__builtin_popcount(m)!=3)return "invalid residual triple";
 if(s>>word || raw<=prev)return "geometry shape or row order";
 prev=raw;
 for(unsigned i=1;i<7;i++)if(raw[i]<=raw[i-1])return "residual triple order";
 array<unsigned,13> T{};
 for(unsigned j=0;j<6;j++)T[j]=1u|(3u<<(2*j+1));
 for(unsigned j=0;j<7;j++)T[6+j]=raw[j]<<1;
 array<unsigned,15> deg{};
 array<array<bool,15>,15> owned{};
 unsigned h=0,r=0;
 for(unsigned e:T){
   array<unsigned,3> points{}; unsigned cnt=0,k=0;
   for(unsigned i=0;i<15;i++)if(e>>i&1u)points[cnt++]=i;
   for(unsigned i=0;i<3;i++){
     const unsigned x=points[i];deg[x]++;k+=(a>>x)&1u;
     for(unsigned j=i+1;j<3;j++){
       bool& seen=owned[x][points[j]];if(seen)return "pair owned twice";seen=true;
     }
   }
   h+=(k==1);r+=(k==2);
 }
 if(deg[0]!=6||deg[13]!=u||deg[14]!=0)return "root or singleton degree";
 for(unsigned j=1;j<=13;j++)if(deg[j]==0||deg[j]>6)return "support or maximum degree";
 if(r!=2||h<8)return "cut predicate";
 return nullptr;
}
int main(int argc,char** argv){
 if(argc!=5)return 2;
 ifstream G(argv[1]),W(argv[2]);unsigned n=0,u=0;
 if(!G||!W||!parse(argv[3],n)||!n||!parse(argv[4],u)||u<1||u>6)return 2;
 string g,w; unsigned i=0; array<unsigned,7> prev{};
 while(getline(G,g)){
   ++i;
   if(!getline(W,w)){cerr<<"row "<<i<<": missing mask\n";return 1;}
   if(auto e=check(g,w,u,prev)){cerr<<"row "<<i<<": "<<e<<'\n';return 1;}
 }
 if(getline(W,w)||!G.eof()||!W.eof()||i!=n){cerr<<"unexpected stream length at row "<<i<<'\n';return 1;}
 cout<<"OK "<<i<<" cuts with r=2, h>=8\n";
}

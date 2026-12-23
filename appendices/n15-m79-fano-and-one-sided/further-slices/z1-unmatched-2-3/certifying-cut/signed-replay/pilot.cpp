#include <array>
#include <algorithm>
#include <bit>
#include <chrono>
#include <cstdio>
#include <cstdlib>
#include <unordered_set>
#include <vector>
#include <fstream>
#include <nauty.h>
using R=std::array<uint16_t,7>;
struct RH { size_t operator()(R const& a) const { uint64_t h=923; for(auto x:a) h=(h^x)*1099511628211ULL; return h; } };
R canon(R const&r,int k){
  int n=19+k,m=SETWORDSNEEDED(n),lab[32],ptn[32],orbits[32];
  graph g[32*2],can[32*2];
  DEFAULTOPTIONS_GRAPH(options); options.getcanon=TRUE; options.defaultptn=FALSE;
  statsblk stats; EMPTYGRAPH(g,m,n);
  for(int i=0;i<n;i++){lab[i]=i;ptn[i]=1;}
  ptn[11]=ptn[12]=ptn[18]=ptn[n-1]=0;
  for(int i=0;i<12;i++) ADDONEEDGE(g,i,13+i/2,m);
  for(int i=0;i<k;i++) for(int j=0;j<13;j++) if((r[i]>>j)&1) ADDONEEDGE(g,j,19+i,m);
  densenauty(g,lab,ptn,orbits,&options,&stats,m,n,can);
  R out{}; int map[13];for(int i=0;i<13;i++)map[lab[i]]=i;
  // The nauty canonical vertex order need not keep each matched pair adjacent.
  // Order the matching nodes canonically and recover adjacent labels through the original scaffold.
  int orig[13]; orig[12]=12; for(int i=0;i<6;i++){int j=lab[13+i]-13; bool swap=map[2*j]>map[2*j+1];orig[2*j]=2*i+swap;orig[2*j+1]=2*i+!swap;}
  for(int i=0;i<k;i++)for(int j=0;j<13;j++)if((r[i]>>j)&1)out[i]|=1u<<orig[j];
  std::sort(out.begin(),out.begin()+k);return out;
}

std::string topology(R const&r,int d) {
  int blue[12]; std::fill(blue,blue+12,-1);
  for(int i=0;i<d;i++)if(r[i]&4096){unsigned q=r[i]^4096;int a=std::countr_zero(q);int b=std::countr_zero(q&(q-1));blue[a]=b;blue[b]=a;}
  unsigned seen=0; std::vector<std::string> labels;
  for(int i=0;i<12;i++)if(!(seen>>i&1)){
    unsigned visit=1u<<i; int nb=0,missing=0;
    while(visit){int v=std::countr_zero(visit);visit&=visit-1;if(seen>>v&1)continue;seen|=1u<<v;visit|=1u<<(v^1);
      if(blue[v]>=0){visit|=1u<<blue[v];nb++;}else missing++;
    }
    if(nb) labels.push_back(std::string(missing?"P":"C")+std::to_string(nb/2));
  }
  std::sort(labels.begin(),labels.end());std::string key;for(auto x:labels)key+=x;return key;
}
int main(int argc,char** argv){
  if(argc<3||argc>4)return 2;
  int anchored=atoi(argv[1]);if(anchored<2||anchored>3)return 2;
  std::string wanted=argv[2];
  bool listing=wanted=="list";
  std::vector<uint16_t> all;
  for(int a=0;a<13;a++)for(int b=a+1;b<13;b++)for(int c=b+1;c<13;c++) if(a/2!=b/2&&b/2!=c/2)all.push_back((1u<<a)|(1u<<b)|(1u<<c));
  std::unordered_set<R,RH> curr;curr.insert(R{});
  for(int d=0;d<7;d++){
    std::unordered_set<R,RH> nxt;uint64_t tested=0;auto t=std::chrono::steady_clock::now();
    for(auto const&r:curr){
      unsigned capped=0;for(int u=0;u<12;u++){int deg=0;for(int i=0;i<d;i++)deg+=((r[i]>>u)&1);if(deg>=4)capped|=1u<<u;}
      for(auto edge:all){
        if(bool(edge&4096)!=(d<anchored)||edge&capped)continue;
        bool ok=true;for(int i=0;i<d;i++)if(std::popcount(unsigned(edge&r[i]))>1){ok=false;break;}
        if(!ok)continue;R s=r;s[d]=edge;
        if(d+1==anchored&&!listing&&topology(s,d+1)!=wanted)continue;
        nxt.insert(canon(s,d+1));tested++;
      }
    }
    auto sec=std::chrono::duration<double>(std::chrono::steady_clock::now()-t).count();
    printf("traversal-depth=%d parents=%zu canonical-calls=%llu rooted-orbits=%zu seconds=%.2f\n",d+1,curr.size(),(unsigned long long)tested,nxt.size(),sec);fflush(stdout);
    curr.swap(nxt);
    if(d+1==anchored){
      if(listing){for(auto& r:curr){printf("%s",topology(r,d+1).c_str());for(int j=0;j<=d;j++)printf(" %u",unsigned(r[j]));puts("");}return 0;}
      if(curr.size()!=1)return 3;
    }
  }
  if(argc==4){
   std::vector<R> rows(curr.begin(),curr.end());std::sort(rows.begin(),rows.end());std::ofstream z(argv[3]);if(!z)return 4;
   for(auto const& r:rows){for(int j=0;j<7;j++){if(j)z<<' ';z<<r[j];}z<<'\n';}
  }
  return 0;
}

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
  int n=20+k,m=SETWORDSNEEDED(n),lab[32],ptn[32],orbits[32];
  graph g[32*2],can[32*2];
  DEFAULTOPTIONS_GRAPH(options); options.getcanon=TRUE; options.defaultptn=FALSE;
  statsblk stats; EMPTYGRAPH(g,m,n);
  for(int i=0;i<n;i++){lab[i]=i;ptn[i]=1;}
  ptn[11]=ptn[12]=ptn[13]=ptn[19]=ptn[n-1]=0;
  for(int i=0;i<12;i++) ADDONEEDGE(g,i,14+i/2,m);
  for(int i=0;i<k;i++) for(int j=0;j<14;j++) if((r[i]>>j)&1) ADDONEEDGE(g,j,20+i,m);
  densenauty(g,lab,ptn,orbits,&options,&stats,m,n,can);
  R out{}; int map[14];for(int i=0;i<14;i++)map[lab[i]]=i;
  // The nauty canonical vertex order need not keep each matched pair adjacent.
  // Order the matching nodes canonically and recover adjacent labels through the original scaffold.
  int orig[14]; orig[12]=12; orig[13]=13; for(int i=0;i<6;i++){int j=lab[14+i]-14; bool swap=map[2*j]>map[2*j+1];orig[2*j]=2*i+swap;orig[2*j+1]=2*i+!swap;}
  for(int i=0;i<k;i++)for(int j=0;j<14;j++)if((r[i]>>j)&1)out[i]|=1u<<orig[j];
  std::sort(out.begin(),out.begin()+k);return out;
}


int main(int argc,char** argv){
 if(argc!=5)return 2;
 int a=atoi(argv[1]),b=atoi(argv[2]),e=atoi(argv[3]),r=7-a-b+e;
 if(a<1||a>5||b<1||b>a||(e!=0&&e!=1)||r<0||r>3)return 2;
 std::vector<unsigned> phases; if(e)phases.push_back(3);
 for(int i=0;i<a-e;i++)phases.push_back(1);
 for(int i=0;i<b-e;i++)phases.push_back(2);
 for(int i=0;i<r;i++)phases.push_back(0);
 std::vector<uint16_t> options[4];
 for(int x=0;x<14;x++)for(int y=x+1;y<14;y++)for(int z=y+1;z<14;z++){
  if(x<12&&y<12&&x/2==y/2)continue;
  if(y<12&&z<12&&y/2==z/2)continue;
  unsigned w=(1<<x)|(1<<y)|(1<<z);options[w>>12].push_back(w);
 }
 if(phases.size()!=7||options[0].size()!=160||options[1].size()!=60||options[2].size()!=60||options[3].size()!=12)return 3;
 std::unordered_set<R,RH> curr;curr.insert(R{});
 for(int k=0;k<7;k++){
  std::unordered_set<R,RH> nxt;size_t calls=0; auto started=std::chrono::steady_clock::now();
  for(auto const& row:curr){
   unsigned saturated=0;
   for(int x=0;x<12;x++){int d=0;for(int j=0;j<k;j++)d+=row[j]>>x&1;if(d==4)saturated|=1<<x;}
   for(auto t:options[phases[k]]){
    if(t&saturated)continue;
    bool ok=true;for(int j=0;j<k;j++)if(std::popcount(unsigned(t&row[j]))>1){ok=false;break;}
    if(!ok)continue;R w=row;w[k]=t;nxt.insert(canon(w,k+1));calls++;
   }
  }
  curr.swap(nxt);
  const double sec=std::chrono::duration<double>(std::chrono::steady_clock::now()-started).count();
  printf("nauty depth=%d calls=%zu orbits=%zu sec=%.2f\n",k+1,calls,curr.size(),sec);fflush(stdout);
 }
 std::vector<R> rows(curr.begin(),curr.end());std::sort(rows.begin(),rows.end());std::ofstream out(argv[4]);if(!out)return 4;
 for(auto const& row:rows){for(int j=0;j<7;j++){if(j)out<<' ';out<<row[j];}out<<'\n';}
 return 0;
}

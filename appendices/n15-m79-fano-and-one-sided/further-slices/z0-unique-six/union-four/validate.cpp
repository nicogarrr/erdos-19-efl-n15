#include <algorithm>
#include <array>
#include <bit>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <stdexcept>
#include <vector>
using Row=std::array<unsigned,7>;
constexpr int N=15;
static std::array<std::pair<int,int>,105> pairs;
static int index1[N][N];
void need(bool x,const char*msg){if(!x)throw std::runtime_error(msg);}
int verify(Row const&words,std::vector<uint8_t> const& bytes,int a,int b,int e){
  std::array<unsigned,13> ts{}; for(int i=0;i<6;i++)ts[i]=(1u<<14)|(3u<<(2*i)); std::copy(words.begin(),words.end(),ts.begin()+6);
  unsigned used[7]={}; int pal[7]={};bool left[105]; std::fill_n(left,105,true);int td[N]={};int cross=0;
  need(bytes.size()>=20,"record truncated");
  for(int j=0;j<13;j++){
    auto t=ts[j];int c=bytes[j];need(std::popcount(t)==3&&t<(1u<<15)&&!(j>=6&&(t>>14)),"invalid triple");
    need(c<7&&!(used[c]&t),"triple colour conflict"); used[c]|=t;pal[c]++;
    if(j>=6&&t>>12==3)cross++;
    for(unsigned u=t;u;u&=u-1){int v=std::countr_zero(u);td[v]++;
      for(unsigned w=u&(u-1);w;w&=w-1){int q=std::countr_zero(w);int i=index1[v][q];need(left[i],"owned pair repeated");left[i]=false;}
    }
  }
  need(td[12]==a&&td[13]==b&&cross==e&&td[14]==6,"wrong geometric signature");
  need(*std::min_element(td,td+N)>=1&&*std::max_element(td,td+14)<=5,"outside the support or degree scope");
  std::sort(pal,pal+7);need(pal[0]==1&&pal[1]==2&&pal[6]==2,"wrong group multiplicities");
  size_t p=13;
  for(int j=0;j<7;j++){
    need(p<bytes.size(),"missing genuine pair matching");int len=bytes[p++];need(p+len<=bytes.size(),"truncated matching");
    for(int v=0;v<len;v++){
      int id=bytes[p++];need(id<105&&left[id],"not an uncoloured genuine pair");
      auto [a,b]=pairs[id];unsigned uv=(1u<<a)|(1u<<b);need(!(uv&used[j]),"genuine pair colour conflict");used[j]|=uv;left[id]=false;
    }
  }
  need(p==bytes.size(),"trailing bytes");int rd[N]={};
  for(int i=0;i<105;i++)if(left[i]){auto [u,v]=pairs[i];rd[u]++;rd[v]++;}
  int d=*std::max_element(rd,rd+N);need(d<=7,"residual Delta violates bound");return d;
}
int main(int argc,char**argv){
 if(argc!=7)return 2;int a=std::stoi(argv[3]),b=std::stoi(argv[4]),e=std::stoi(argv[5]);size_t expected=std::stoull(argv[6]);
 int k=0;for(int i=0;i<N;i++)for(int j=i+1;j<N;j++){pairs[k]={i,j};index1[i][j]=k++;}
 std::ifstream rows(argv[1]),cert(argv[2],std::ios::binary);if(!rows||!cert)return 2;
 Row r{},p{},first{};std::vector<uint8_t> buf,first_cert;size_t count=0;std::array<size_t,8> hist{};
 try{
  while(rows>>r[0]){
   for(int i=1;i<7;i++)need(bool(rows>>r[i]),"incomplete last row");
   need(p<r&&std::is_sorted(r.begin(),r.end())&&std::adjacent_find(r.begin(),r.end())==r.end(),"row order or repeated triple");p=r;
   int length=cert.get();need(length>0,"missing matching record");buf.resize(length);cert.read(reinterpret_cast<char*>(buf.data()),length);need(bool(cert),"short matching record");
   if(count++==0){first=r;first_cert=buf;}hist[verify(r,buf,a,b,e)]++;
  }
  need(rows.eof()&&cert.get()<0&&count==expected,"extra records or wrong totals");
  for(int i=0;i<8;i++)if(hist[i])std::cout<<"Delta="<<i<<" count="<<hist[i]<<'\n';std::cout<<"PASS "<<count<<'\n';
  for(unsigned bad=0;bad<3;bad++){
   auto mutated=first_cert;if(bad==0)mutated[0]=7;else if(bad==1)mutated.pop_back();else mutated.push_back(0);
   try{verify(first,mutated,a,b,e);}catch(std::runtime_error const&err){std::cout<<"REJECT "<<err.what()<<'\n';continue;}
   throw std::runtime_error("bad control passed");
  }
 }catch(std::runtime_error const& err){std::cerr<<"row="<<count<<' '<<err.what()<<'\n';return 1;}
}

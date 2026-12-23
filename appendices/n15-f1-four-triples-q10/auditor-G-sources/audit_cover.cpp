#define NO_MAIN
#include "literal.cpp"
#include <unordered_set>
#include <set>
#include <numeric>
using U=uint64_t;
using A=array<uint8_t,15>;
struct Sig {uint8_t z,n; array<uint16_t,15> s{}; bool operator<(const Sig& x)const{return z!=x.z?z<x.z:s<x.s;} bool operator==(const Sig& x)const{return z==x.z&&s==x.s;}};
struct H{size_t operator()(const Sig& x) const {U h=0x517cc1b727220a95ULL+x.z;for(int j=0;j<x.n;j++){h=rotl(h,11)^x.s[j];h*=0x9e3779b185ebca87ULL;}return h;}};
struct Canon {
 Sig input;array<array<uint8_t,5>,15> at{};A k{};
 explicit Canon(Sig s):input(s){for(unsigned j=0;j<s.n;j++)for(unsigned m=s.s[j];m;m&=m-1){int p=countr_zero(m);assert(k[p]<5);at[p][k[p]++]=j;}}
 A refine(A cols)const {
    A order{};iota(order.begin(),order.end(),uint8_t(0));
    for(;;){
      array<U,15> sk{};for(int j=0;j<input.n;j++){A a{};int n=0;for(unsigned m=input.s[j];m;m&=m-1)a[n++]=cols[countr_zero(m)]+1;sort(a.begin(),a.begin()+n);for(int i=0;i<n;i++)sk[j]|=U(a[i])<<(60-4*i);}
      array<array<U,5>,15> keys{};for(int v=0;v<15;v++){for(int i=0;i<k[v];i++)keys[v][i]=sk[at[v][i]];sort(keys[v].begin(),keys[v].begin()+k[v]);rotate(keys[v].begin(),keys[v].begin(),keys[v].begin()+k[v]);}
      auto lt=[&](int a,int b){return cols[a]!=cols[b]?cols[a]<cols[b]:keys[a]<keys[b];};
      sort(order.begin(),order.end(),lt);A nc;int rank=0;nc[order[0]]=rank;for(int i=1;i<15;i++){rank+=lt(order[i-1],order[i]);nc[order[i]]=rank;}
      if(nc==cols)return cols;
      cols=nc;
    }
 }
 Sig visit(A cols)const{
    cols=refine(cols);A count{};for(auto c:cols)count[c]++;
    int pick=-1;for(int i=0;i<15;i++)if(count[i]>1&&(pick==-1||count[pick]>count[i]))pick=i;
    if(pick==-1){Sig res=input;for(int j=0;j<input.n;j++){unsigned im=0;for(unsigned m=input.s[j];m;m&=m-1)im|=1u<<cols[countr_zero(m)];res.s[j]=im;}sort(res.s.begin(),res.s.begin()+res.n);return res;}
    Sig best{};best.z=input.z;best.s.fill(65535);
    for(int i=0;i<15;i++)if(cols[i]==pick){A nc;for(int j=0;j<15;j++)nc[j]=cols[j]+(cols[j]>pick||(cols[j]==pick&&j!=i));auto s=visit(nc);if(s<best)best=s;}
    return best;
 }
 Sig get()const{A c={0,1,1,1,1,1,1,1,1,1,1,2,2,2,2};return visit(c);}
};
static void print(Sig s){cout<<"4 10 "<<int(s.z)<<' ';for(int x=0;x<s.n;x++){if(x)cout<<'.';cout<<s.s[x];}cout<<'\n';}
int main(int argc,char**argv){assert(argc==4);auto lo=num(argv[2]),hi=num(argv[3]);assert(lo<hi);ifstream p(argv[1]);assert(p);string l;unsigned i=0;unordered_set<Sig,H> signatures;auto reserve=(hi-lo)/10*70;signatures.reserve(reserve);uint64_t proposals=0;
 while(i<hi&&getline(p,l)){if(i++<lo)continue;Row r=rowread(l);assert(r.t==3);P v=geometry(r);array<unsigned,15> free{};for(int a=0;a<15;a++)for(int b=a+1;b<15;b++)if(!(v[a]&v[b]))free[a]|=1u<<b;array<Sig,80> uniq;unsigned ns=0;
  for(int a=0;a<15;a++)for(unsigned bs=free[a];bs;bs&=bs-1){int b=countr_zero(bs);for(unsigned cs=free[a]&free[b];cs;cs&=cs-1){int c=countr_zero(cs);Sig s{};for(int x=0;x<15;x++){unsigned m=v[x]|((x==a||x==b||x==c)?1u<<14:0u);if(popcount(m)>=2)s.s[s.n++]=m;else if(m==0)s.z++;}sort(s.s.begin(),s.s.begin()+s.n);if(find(uniq.begin(),uniq.begin()+ns,s)!=uniq.begin()+ns)continue;assert(ns<uniq.size());uniq[ns++]=s;}}
  proposals+=ns;
  for(unsigned j=0;j<ns;j++)signatures.insert(Canon(uniq[j]).get());
 }
 assert(i==hi);vector<Sig>s(signatures.begin(),signatures.end());sort(s.begin(),s.end());for(auto x:s)print(x);cerr<<"parents="<<hi-lo<<" proposals="<<proposals<<" unique="<<s.size()<<'\n';
}

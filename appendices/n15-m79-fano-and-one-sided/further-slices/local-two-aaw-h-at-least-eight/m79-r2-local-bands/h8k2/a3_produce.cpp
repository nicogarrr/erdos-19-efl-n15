// Enumerate A slot partitions as multisets of row masks; certificate is seven
// bytes per palette (13 four-bit colours, followed by zero in the last nibble).
#include <array>
#include <algorithm>
#include <cstdint>
#include <cstdlib>
#include <fstream>
#include <iostream>
#include <vector>

using I=uint32_t;
using namespace std;
struct Solve{
    array<int,7> r{};
    array<int,13> L{}, col{};
    array<I,13> nbr{};
    int slot[8]{};
    long rows=0, fails=0;
    ostream &output;
    explicit Solve(ostream& os):output(os){}
    bool dfs(I M,array<I,13> avail){
        if (!M) return true;
        int u=-1,mn=9,wn=-1;
        for(I t=M;t;t&=t-1){int v=__builtin_ctz(t);int n=__builtin_popcount(avail[v]);if(!n)return false;
            int w=__builtin_popcount(nbr[v]&M);if(n<mn || (n==mn&&w>wn)){u=v;mn=n;wn=w;}}
        for(I z=avail[u];z;z&=z-1){ const I c=z&-z; auto b=avail;
            for(I t=nbr[u]&M;t;t&=t-1)b[__builtin_ctz(t)] &=~c;
            col[u]=__builtin_ctz(c);
            if(dfs(M^(1u<<u),b))return true;
        }return false;
    }
    void leaf(int dep){
        ++rows; array<I,13> avail{};
        for(int i=0;i<13;i++){
            avail[i]=255;for(int j=0;j<dep;j++)if (L[i]&slot[j])avail[i]^=1u<<j;
        }
        if(!dfs((1u<<13)-1,avail)){
            ++fails;
            cerr<<"FAIL A pattern:";for(int j=0;j<dep;j++)cerr<<" "<<slot[j];cerr<<"\n";
            for(int i=0;i<7;i++)output.put(255);
        }else{
            for(int i=0;i<13;i+=2)output.put(col[i]|(i+1<13 ? col[i+1]<<4 : 0));
        }
    }
    void enumerate(int minmask=1, int dep=0, int left=9){
        if(!left){leaf(dep);return;}
        if(dep==8 || left>4*(8-dep))return;
        int n=0;for(int i=0;i<7;i++) if (r[i]) n|=1<<i;
        for(int x=minmask;x<128;x++){
            if((x&~n)||__builtin_popcount(x)>4)continue;
            slot[dep]=x;for(int i=0;i<7;i++)r[i]-=(x>>i)&1;
            enumerate(x,dep+1,left-__builtin_popcount(x));
            for(int i=0;i<7;i++)r[i]+=(x>>i)&1;
        }
    }
    bool read(istream& in){
        if(!(in>>r[0]))return false;
        for(int i=1;i<7;i++)in>>r[i];for(int i=0;i<13;i++)in>>L[i];
        if(!in)abort();
        for(int i=0;i<13;i++){
            nbr[i]=0;for(int j=0;j<13;j++)if(i!=j&&(L[i]&L[j]))nbr[i]|=1u<<j;
        }
        return true;
    }
};
int main(int argc,char**argv){
    if(argc!=3)return 2;
    ifstream in(argv[1]);ofstream out(argv[2],ios::binary);if(!in||!out)return 3;
    long n=0,R=0,F=0; Solve s(out);
    while(s.read(in)){
        s.rows=s.fails=0;s.enumerate();R+=s.rows;F+=s.fails;
        ++n;
    }
    cout<<"orbits="<<n<<" palettes="<<R<<" negatives="<<F<<"\n";
    return (bool)out&&n==688&&R==2197947&&F==0?0:4;
}

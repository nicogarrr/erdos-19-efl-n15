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
    array<int,7> r{}; array<int,15> L{},col{}; array<I,15> nbr{};
    int slot[8]{}, count=0, singles=0; long rows=0,fails=0; ostream &output;
    explicit Solve(ostream& os):output(os){}
    bool dfs(I M,array<I,15> avail){
        if (!M) return true;
        int u=-1,mn=9,wn=-1;
        for(I t=M;t;t&=t-1){int v=__builtin_ctz(t);int n=__builtin_popcount(avail[v]);if(!n)return false;
            int w=__builtin_popcount(nbr[v]&M);if(n<mn || (n==mn&&w>wn)){u=v;mn=n;wn=w;}}
        for(I z=avail[u];z;z&=z-1){ I c=z&-z; auto b=avail;
            for(I t=nbr[u]&M;t;t&=t-1)b[__builtin_ctz(t)] &=~c;
            col[u]=__builtin_ctz(c);if(dfs(M^(1u<<u),b))return true;
        }return false;
    }
    void leaf(int dep){
        bool matches=false;
        for(int i=0;i<dep;i++)if(__builtin_popcount((I)slot[i])==3 && !(slot[i]&~singles))matches=true;
        if(!matches)return;
        ++rows;array<I,15> avail{};
        for(int i=0;i<count;i++){
            avail[i]=255;for(int j=0;j<dep;j++)if (L[i]&slot[j])avail[i]^=1u<<j;
        }
        if(!dfs((1u<<count)-1,avail)){
            ++fails;cerr<<"FAIL A pattern:";for(int j=0;j<dep;j++)cerr<<" "<<slot[j];cerr<<"\n";
            for(int i=0;i<(count+1)/2;i++)output.put(255);
        }else{
            for(int i=0;i<count;i+=2)output.put(col[i]|(i+1<count ? col[i+1]<<4 : 0));
        }
    }
    void enumerate(int minmask=1,int dep=0,int left=10){
        if(!left){leaf(dep);return;}
        if(dep==8 || left>4*(8-dep))return;
        int n=0;for(int i=0;i<7;i++)if(r[i])n|=1<<i;
        for(int x=minmask;x<128;x++){
            if((x&~n)||__builtin_popcount((I)x)>4)continue;
            slot[dep]=x;for(int i=0;i<7;i++)r[i]-=(x>>i)&1;
            enumerate(x,dep+1,left-__builtin_popcount((I)x));
            for(int i=0;i<7;i++)r[i]+=(x>>i)&1;
        }
    }
    bool read(istream& in){
        if(!(in>>count))return false;
        if(count!=13&&count!=15)abort();singles=0;
        for(int i=0;i<7;i++){in>>r[i];if(r[i]==1)singles|=1<<i;}
        for(int i=0;i<count;i++)in>>L[i];if(!in)abort();
        for(int i=0;i<count;i++){
            nbr[i]=0;for(int j=0;j<count;j++)if(i!=j&&(L[i]&L[j]))nbr[i]|=1u<<j;
        }
        return true;
    }
};
int main(int argc,char**argv){
    if(argc!=3)return 2;
    ifstream in(argv[1]);ofstream out(argv[2],ios::binary);if(!in||!out)return 3;
    long n=0,R=0,F=0; Solve s(out);
    while(s.read(in)){s.rows=s.fails=0;s.enumerate();R+=s.rows;F+=s.fails;++n;}
    cout<<"orbits="<<n<<" palettes="<<R<<" negatives="<<F<<"\n";
    return (bool)out&&n==1237&&R==326568&&F==0?0:4;
}

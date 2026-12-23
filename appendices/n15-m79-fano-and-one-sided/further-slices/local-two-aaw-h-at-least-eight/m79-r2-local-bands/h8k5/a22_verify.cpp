// Independent literal A palette checker. Generate RGS on labelled slots,
// deduplicate only after sorting their row masks. No colouring search.
#include <algorithm>
#include <array>
#include <fstream>
#include <iostream>
#include <map>
#include <set>
#include <stdexcept>
#include <vector>
using namespace std;
using P=array<int,7>;
using Part=set<vector<int>>;
void get(const vector<int>&slots, int at, vector<int>&blk,Part& out){
    if(at==(int)slots.size()){auto v=blk;sort(v.begin(),v.end());out.insert(v);return;}
    int bit=slots[at];
    for(auto j=0u;j<blk.size();++j)if(!(blk[j]&bit)&&__builtin_popcount((unsigned)blk[j])<4){blk[j]|=bit;get(slots,at+1,blk,out);blk[j]^=bit;}
    if(blk.size()<8){blk.push_back(bit);get(slots,at+1,blk,out);blk.pop_back();}
}
int main(int argc,char**argv){
    if(argc!=3)return 2;
    ifstream dom(argv[1]), wit(argv[2],ios::binary);if(!dom||!wit)return 3;
    map<P,Part> cache;P p;long no=0, rows=0;int A[15], n=0;
    while(dom>>n){
        if(n!=13&&n!=15)return 8;
        dom>>p[0];
        for(int j=1;j<7;++j)dom>>p[j];for(int j=0;j<n;j++)dom>>A[j];if(!dom)return 4;
        if(!cache.count(p)){
            vector<int> s,b;b.reserve(8);
            for(int j=0;j<7;++j)for(int r=0;r<p[j];++r)s.push_back(1<<j);
            get(s,0,b,cache[p]);
        }
        ++no;
        int one=0; for(int j=0;j<7;j++)if(p[j]==1)one|=1<<j;
        for(auto const& partition:cache.at(p)){
            bool accept=false;
            for(auto x:partition)if(__builtin_popcount((unsigned)x)==3 && (x&one)==x)accept=true;
            if(!accept)continue;
            array<int,8> hues{};
            for(auto j=0u;j<partition.size();++j)hues[j]=partition[j];
            int v=0;
            for(int k=0;k<n;++k){
                if(k%2==0){v=wit.get();if(v<0)return 5;}
                int c=(v>>(4*(k%2)))&15;
                if(c>=8||(hues[c]&A[k])||(k==n-1&&(v>>4))){cerr<<"Invalid palette "<<rows<<" orbit "<<no<<" line "<<k<<"\n";return 6;}
                hues[c]|=A[k];
            }
            ++rows;
        }
    }
    if(wit.get()!=EOF||!dom.eof()||no!=1237||rows!=326568)return 7;
    cout<<"PASS "<<no<<" A orbits, "<<rows<<" literal palettes, "<<cache.size()<<" row templates\n";
}

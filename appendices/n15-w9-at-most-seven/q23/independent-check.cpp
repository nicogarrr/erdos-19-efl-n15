#include <algorithm>
#include <array>
#include <cassert>
#include <cmath>
#include <fstream>
#include <iostream>
#include <set>
#include <sstream>
#include <string>
#include <unordered_map>
#include <vector>
extern "C" {
#include "nauty.h"
}
using namespace std;
using Pack=vector<unsigned>;
using Census=unordered_map<string,Pack>;
const int FULL=(1<<15)-1, ANCHOR=(1<<6)-1;
int pop(unsigned a){return __builtin_popcount(a);}
string canon(const Pack& H,int q,long long *aut=nullptr){
    int n=15+H.size(),m=SETWORDSNEEDED(n);assert(m==1);
    graph g[22],h[22];EMPTYGRAPH(g,m,n);
    int lab[22],ptn[22],orb[22];
    for(int i=0;i<n;i++){lab[i]=i;ptn[i]=(i!=5 && i!=14 && i!=14+q && i!=n-1);}
    for(unsigned j=0;j<H.size();j++)for(int x=0;x<15;x++)if(H[j]&(1<<x)){ADDELEMENT0(g+x,15+j);ADDELEMENT0(g+15+j,x);}
    DEFAULTOPTIONS_GRAPH(options);options.defaultptn=FALSE;options.getcanon=TRUE;
    statsblk stats;densenauty(g,lab,ptn,orb,&options,&stats,m,n,h);assert(stats.errstatus==0);
    if(aut)*aut=llround(stats.grpsize1*pow(10.,stats.grpsize2));
    string code;for(int i=0;i<15;i++){unsigned q=0;for(int j=15;j<n;j++)if(ISELEMENT0(h+i,j))q|=1u<<(j-15);code.push_back(static_cast<char>(q));}
    return code;
}
void valid_pack(const Pack& H,int k,int q){
    assert(static_cast<int>(H.size())==k);
    for(int j=0;j<k;j++){
        assert(pop(H[j])==(j<q?4:3) && pop(H[j]&ANCHOR)<=1);
        for(int i=0;i<j;i++)assert(pop(H[i]&H[j])<=1);
    }
}
Pack decode(const int (&p)[15],int k,int q){
    Pack H(k,0);assert(is_sorted(p,p+6) && is_sorted(p+6,p+15));
    for(int i=0;i<15;i++){assert(0<=p[i] && p[i]<(1<<k));for(int j=0;j<k;j++)if(p[i]&(1<<j))H[j]|=1u<<i;}
    valid_pack(H,k,q);return H;
}
struct Counts{long long rows=0,lines=0,pairs=0;};
void literal(Pack H,const string& colors,Counts& r,int q){
    assert(colors.size()==static_cast<size_t>(77-3*q));
    int owners[15][15]={};unsigned seen[15]={};size_t pos=0;
    auto put=[&](unsigned L){
        assert(pos<colors.size());char h=colors[pos++];int c=('0'<=h&&h<='9')?h-'0':('a'<=h&&h<='e')?h-'a'+10:-1;
        assert(0<=c && c<15 && !(seen[c]&L));seen[c]|=L;r.lines++;
        while(L){int x=__builtin_ctz(L);L&=L-1;for(unsigned U=L;U;U&=U-1){int y=__builtin_ctz(U);assert(++owners[x][y]==1);r.pairs++;}}
    };
    put(ANCHOR);for(unsigned L:H)put(L);
    for(int x=0;x<15;x++)for(int y=x+1;y<15;y++)if(!owners[x][y])put((1u<<x)|(1u<<y));
    assert(pos==colors.size());for(int x=0;x<15;x++)for(int y=x+1;y<15;y++)assert(owners[x][y]==1);
    r.rows++;
}
long long fact(int n){long long f=1;while(n>0)f*=n--;return f;}
int main(int argc,char** argv){
    assert(argc==2);nauty_check(WORDSIZE,1,22,NAUTYVERSIONID);
    vector<unsigned> opts[5];for(int u=0;u<=FULL;u++)if((pop(u)==3 || pop(u)==4) && pop(u&ANCHOR)<=1)opts[pop(u)].push_back(u);
    Census all[8][8];all[0][0].emplace(string(15,'\0'),Pack{});long long props[8][8]={};
    for(int k=1;k<=7;k++)for(int q=(k==7?2:0);q<=(k==7?3:k);q++){
        int size=(q==k?4:3);
        for(const auto& row:all[k-1][q-(size==4)])for(unsigned t:opts[size]){
            const auto& H=row.second;bool ok=true;for(unsigned u:H)if(pop(u&t)>1){ok=false;break;}if(!ok)continue;
            auto G=H;G.push_back(t);props[k][q]++;
            auto key=canon(G,q);all[k][q].emplace(move(key),move(G));
        }
    }
    std::set<string> seen[8];Counts stats[8];long long mass[8]={};
    ifstream in(argv[1]);assert(in.good());string s;vector<int> prev;
    while(getline(in,s)){
        istringstream ss(s);int k,q,p[15];string colors,extra;
        assert(ss>>k>>q && k==7 && 2<=q && q<=3);for(int &i:p)assert(ss>>i);
        assert((ss>>colors) && !(ss>>extra));vector<int> order={q};order.insert(order.end(),p,p+15);assert(prev<order);prev=move(order);
        auto H=decode(p,k,q);long long aut;string key=canon(H,q,&aut);
        assert(all[7][q].count(key) && seen[q].insert(key).second);
        long long group=fact(6)*fact(9)*fact(q)*fact(7-q);assert(aut>0 && group%aut==0);mass[q]+=group/aut;
        literal(H,colors,stats[q],q);
    }
    long long rows=0,lines=0,pairs=0,numbered=0;
    cout<<"{\n  \"columns\": [\"Q\",\"T\",\"orbits\",\"augmentation_proposals\",\"lines\",\"pair_owners\",\"numbered_labelled_mass\"],\n  \"strata\": [\n";
    for(int q=2;q<=3;q++){
        const auto& z=stats[q];assert(seen[q].size()==all[7][q].size());
        rows+=z.rows;lines+=z.lines;pairs+=z.pairs;numbered+=mass[q];
        cout<<"    ["<<q<<","<<7-q<<","<<z.rows<<","<<props[7][q]<<","<<z.lines<<","<<z.pairs<<","<<mass[q]<<"]"<<(q==3?"":",")<<"\n";
    }
    cout<<"  ],\n  \"orbits\":"<<rows<<",\n  \"line_assignments\":"<<lines<<",\n  \"pair_owners\":"<<pairs<<",\n  \"numbered_labelled_mass\":"<<numbered<<"\n}\n";
}

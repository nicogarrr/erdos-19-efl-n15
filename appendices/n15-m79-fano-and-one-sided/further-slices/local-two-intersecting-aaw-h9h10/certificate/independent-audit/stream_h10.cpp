#include <bits/stdc++.h>
using namespace std;
long long ways[1024][11];
int slotrow[10], slotsmask[1024];
long long expected(int rem,int groups){
 if(!rem)return groups==0;
 if(groups<=0)return 0;
 auto &memo=ways[rem][groups];if(memo!=-1)return memo;
 int first=rem&-rem;memo=0;
 for(int subset=rem;subset;subset=(subset-1)&rem){
  if(!(subset&first))continue;
  if(__builtin_popcount(subset)>4)continue;
  if(__builtin_popcount(subset)!=__builtin_popcount(slotsmask[subset]))continue;
  memo+=expected(rem^subset,groups-1);
 }
 return memo;
}
int main(int argc,char**argv){
 assert(argc==2);ifstream in(argv[1]); int id,prof,p,T,orb;
 long long all=0,fail=0;map<int,long long> neg;int oldid=-1;string s,w;
 assert(cin>>oldid>>s>>w);
 while(in>>id>>prof>>p>>T>>orb){
  assert(id>=0&&oldid==id&&(prof>=0&&prof<=2));
  vector<int>L,B;int e,f;
  for(int j=0;j<p;j++){int t;in>>t;assert(__builtin_popcount(t)==3);L.push_back(t);B.push_back(t);}
  in>>e>>f;assert(__builtin_popcount(e)==2&&__builtin_popcount(f)==2&&__builtin_popcount(e&f)==1);
  for(int a=0;a<7;a++)for(int b=a+1;b<7;b++){
   int m=(1<<a)|(1<<b),owned=0;for(int t:B)owned+=(m&t)==m;assert(owned<=1);
   if(m==e||m==f){assert(!owned);continue;}if(!owned)L.push_back(m);
  }
  int j=0;for(int a=0;a<7;a++){int h=prof==0?(a<=2?2:1):prof==1?(a==0?3:a==1?2:1):(a==0?4:1); for(int k=0;k<h;k++)slotrow[j++]=a;}assert(j==10);
  for(int m=0;m<1024;m++){slotsmask[m]=0;for(int k=0;k<10;k++)if(m>>k&1)slotsmask[m]|=1<<slotrow[k];}
  memset(ways,-1,sizeof ways);long long nExpected=0;for(int k=1;k<=8;k++)nExpected+=expected(1023,k);
  unordered_set<int> seen;seen.reserve(nExpected);
  do {
   assert(s.size()==10);if(w=="-"){neg[id]++;fail++;cerr<<id<<" "<<s<<endl;}else assert(w.size()==L.size());
   int n=0,key=0,colrows[8]={},csize[8]={};
   for(int k=0;k<10;k++){
    int c=s[k]-'0';assert(0<=c&&c<=n&&c<8);n=max(n,c+1);
    assert(csize[c]<4&&!(colrows[c]>>slotrow[k]&1));colrows[c]|=1<<slotrow[k];csize[c]++;key=key*8+c;
   }
   assert(seen.insert(key).second);
   if(w!="-")for(size_t k=0;k<L.size();k++){
    int c=w[k]-'0';assert(0<=c&&c<8&&!(colrows[c]&L[k]));colrows[c]|=L[k];
   }
  }while((cin>>oldid>>s>>w)&&oldid==id);
  assert((long long)seen.size()==nExpected);all+=nExpected;
 }
 assert(cin.eof());
 cout<<"PASS independent subset-partition DP + unordered set normalized witnesses "<<all<<"; negative rows="<<fail<<"; zero missing/duplicate/conflicting positives\n";
}

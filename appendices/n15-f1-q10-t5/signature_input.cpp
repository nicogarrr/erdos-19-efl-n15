// Turn ASCII t,q,z,signature rows into the existing colouring producer's stdin.
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <sstream>
#include <string>
#include <vector>
using namespace std;
int main() {
  ios::sync_with_stdio(false); cin.tie(nullptr);
  int cases;
  if (!(cin>>cases) || cases<0) return 1;
  cout<<cases<<'\n';
  for(int c=0;c<cases;++c){
    int t,q,z; string signature;
    if (!(cin>>t>>q>>z>>signature) || t<0 || q<0 || t+q>=30 || z<0 || z>10) return 2;
    int n=1+t+q; vector<uint32_t> masks;
    if (signature!="-") {
      istringstream s(signature); string a;
      while(getline(s,a,'.')) {
        char* end=nullptr; unsigned long raw=strtoul(a.c_str(),&end,10);
        if(a.empty() || *end!='\0' || raw>=(1UL<<n) || __builtin_popcountl(raw)<2 || (!masks.empty() && masks.back()>=raw)) return 3;
        masks.push_back(uint32_t(raw));
      }
    }
    for(int i=0;i<n;++i){
      uint32_t bit=uint32_t(1)<<i;
      int left=(i==0?5:(i<=q?4:3));
      for(uint32_t m:masks) if(m&bit) --left;
      if(left<0) return 4;
      while(left--) masks.push_back(bit);
    }
    if(int(masks.size())+z!=15) return 5;
    masks.resize(15,0);
    int m=96-2*t-5*q;
    cout<<m<<'\n';
    for(int i=0;i<n;++i){
      uint32_t bit=uint32_t(1)<<i;
      cout<<(i==0?5:(i<=q?4:3));
      for(int j=0;j<15;++j) if(masks[j]&bit) cout<<' '<<j;
      cout<<'\n';
    }
    int pairs=0;
    for(int i=0;i<15;++i) for(int j=i+1;j<15;++j){
      int nowner=__builtin_popcount(masks[i]&masks[j]);
      if(nowner>1) return 6;
      if(!nowner) { cout<<"2 "<<i<<' '<<j<<'\n'; ++pairs; }
    }
    if(m!=n+pairs) return 7;
  }
  string extra;
  if(cin>>extra) return 8;
}

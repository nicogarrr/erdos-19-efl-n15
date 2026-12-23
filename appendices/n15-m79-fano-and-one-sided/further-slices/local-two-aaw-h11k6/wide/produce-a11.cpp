#include <algorithm>
#include <array>
#include <cassert>
#include <iostream>
#include <sstream>
#include <string>
#include <vector>
using namespace std;
struct row {int id;string profile;vector<int> pure,lines,slots;int e0,e1,orb;};
struct machine{
 row a; array<int,7> used{};array<int,8> multiplicity{};vector<int> pat,C;long total=0,skip=0;
 bool colour(int left){
  if(!left)return true;
  int idx=-1,best=-1,forbid=0;
  for(int j=0;j<(int)a.lines.size();j++)if(C[j]<0){int f=0;for(int v=0;v<7;v++)if(a.lines[j]>>v&1)f|=used[v];int s=__builtin_popcount(f);if(s==8)return false;if(s>best){idx=j;best=s;forbid=f;}}
  for(int c=0;c<8;c++)if(!(forbid>>c&1)){C[idx]=c;for(int v=0;v<7;v++)if(a.lines[idx]>>v&1)used[v]^=1<<c;if(colour(left-1)){for(int v=0;v<7;v++)if(a.lines[idx]>>v&1)used[v]^=1<<c;return true;}for(int v=0;v<7;v++)if(a.lines[idx]>>v&1)used[v]^=1<<c;C[idx]=-1;}
  return false;
 }
 bool visit(int slot,int nc){
  if(slot==(int)a.slots.size()){
   if(a.profile=="2221111" && pat[6]==pat[7] && pat[7]==pat[8] && pat[8]==pat[9])return true;
   if(a.profile=="2222111"){array<int,64> reps{};for(int i=0;i<8;i+=2){int x=pat[i],y=pat[i+1];if(x>y)swap(x,y);if(++reps[8*x+y]>=3){++skip;return true;}}}
   ++total;C.assign(a.lines.size(),-1);bool ok=colour(C.size());if(ok){cout<<a.id<<' ';for(int x:pat)cout<<x;cout<<' ';for(int x:C)cout<<x;cout<<'\n';}else {cerr<<"ERROR "<<a.id<<' ';for(int x:pat)cerr<<x;cerr<<'\n';}return ok;
  }
  int v=a.slots[slot];for(int c=0;c<min(nc+1,8);c++)if((slot<9 || (slot==9 && c==nc) || (slot==10 && c==pat[9])) && multiplicity[c]<4&&!(used[v]>>c&1)) {used[v]^=1<<c;++multiplicity[c];pat.push_back(c);bool ok=visit(slot+1,max(nc,c+1));pat.pop_back();--multiplicity[c];used[v]^=1<<c;if(!ok)return false;}
  return true;
 }
};
int main(){row a;int p;while(cin>>a.id>>a.profile>>p){a.pure.clear();a.slots.clear();for(int i=0,t;i<p;i++){cin>>t;a.pure.push_back(t);}cin>>a.e0>>a.e1>>a.orb;a.lines=a.pure;for(int i=0;i<7;i++){for(int c=0;c<a.profile[i]-'0';c++)a.slots.push_back(i);for(int j=i+1;j<7;j++){int x=(1<<i)|(1<<j);if(x==a.e0||x==a.e1||any_of(a.pure.begin(),a.pure.end(),[x](int y){return (x&y)==x;}))continue;a.lines.push_back(x);}}machine m;m.a=a;bool ok=m.visit(0,0);cerr<<a.id<<' '<<m.total<<' '<<m.skip<<' '<<ok<<'\n';if(!ok)return 1;}}

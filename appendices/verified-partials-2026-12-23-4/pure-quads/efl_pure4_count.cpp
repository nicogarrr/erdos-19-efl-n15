#include <bits/stdc++.h>
using namespace std;
using C=vector<int>;
using Key=string;
int pop(int x){return __builtin_popcount((unsigned)x);}
Key key(const C &c){Key k;for(int s:c){k.push_back((char)(s>>8));k.push_back((char)(s&255));}return k;}
C decode(const Key &k){C c;for(int i=0;i<(int)k.size();i+=2)c.push_back(((unsigned char)k[i]<<8)|(unsigned char)k[i+1]);return c;}
vector<int> compress(const vector<vector<int>>& sig){
 vector<vector<int>> s=sig;sort(s.begin(),s.end());s.erase(unique(s.begin(),s.end()),s.end());
 vector<int> out;for(auto&v:sig)out.push_back(lower_bound(s.begin(),s.end(),v)-s.begin());return out;
}
void refine(const C &c,int n,vector<int>&lc,vector<int>&pc){
 while(true){
  vector<vector<int>> ls(n),ps(c.size());
  for(int i=0;i<n;i++){ls[i].push_back(lc[i]);vector<int> ne;for(int j=0;j<(int)c.size();j++)if(c[j]>>i&1)ne.push_back(pc[j]);sort(ne.begin(),ne.end());ls[i].insert(ls[i].end(),ne.begin(),ne.end());}
  for(int j=0;j<(int)c.size();j++){ps[j].push_back(pc[j]);vector<int>ne;for(int i=0;i<n;i++)if(c[j]>>i&1)ne.push_back(lc[i]);sort(ne.begin(),ne.end());ps[j].insert(ps[j].end(),ne.begin(),ne.end());}
  auto a=compress(ls), b=compress(ps);
  if(a==lc&&b==pc)return;
  lc=move(a);pc=move(b);
 }
}
C can_rec(const C&c,int n,vector<int>lc,vector<int>pc){
 refine(c,n,lc,pc);
 map<int,vector<int>> cls;for(int i=0;i<n;i++)cls[lc[i]].push_back(i);
 if((int)cls.size()==n){
  C out;for(int s:c){int v=0;while(s){int i=__builtin_ctz((unsigned)s);s&=s-1;v|=1<<lc[i];}out.push_back(v);}
  sort(out.begin(),out.end());return out;
 }
 vector<int> choice;for(auto &p:cls)if(p.second.size()>1&&(choice.empty()||p.second.size()<choice.size()))choice=p.second;
 C best;bool first=true;
 // Identical incidence columns in same colour class are graph twins; swapping is automorphism.
 set<vector<int>> seen;
 for(int i:choice){
  vector<int>ne;for(int j=0;j<(int)c.size();j++)if(c[j]>>i&1)ne.push_back(j);if(!seen.insert(ne).second)continue;
  auto l=lc; l[i]=cls.size(); C b=can_rec(c,n,l,pc);if(first||b<best){best=move(b);first=false;}
 }
 assert(!first);return best;
}
Key canon(const C&c,int n){vector<int>lc(n,0),pc(c.size(),0);return key(can_rec(c,n,lc,pc));}
int support(const C&c,int n){int s=4*n;for(int v:c)s-=pop(v)-1;return s;}
int main(int argc,char**argv){
 int N=argc>1?atoi(argv[1]):15;unordered_set<Key> old={Key()};cerr<<"Q=0 classes=1"<<endl;
 for(int n=0;n<N;n++){
  unordered_set<Key> next;long long aug=0;int newbit=1<<n,full=newbit-1;
  for(auto &k:old){
   C c=decode(k),d(n); for(int s:c)for(int i=0;i<n;i++)if(s>>i&1)d[i]++;
   int eligible=0;for(int i=0;i<n;i++)if(d[i]<4)eligible|=1<<i;
   int olds=support(c,n); assert(olds<=15);
   auto rec=[&](auto&self,int idx,int used,int joined,C&cur)->void{
    if(idx==(int)c.size()){
     int left=(full^used)&eligible;
     for(int subset=left;;subset=(subset-1)&left){
      if(joined+pop(subset)<=4&&olds+4-joined-pop(subset)<=15){C ext=cur;for(int i=0;i<n;i++)if(subset>>i&1)ext.push_back(newbit|1<<i);sort(ext.begin(),ext.end());assert(support(ext,n+1)==olds+4-joined-pop(subset));next.insert(canon(ext,n+1));aug++;}
      if(subset==0)break;
     }return;
    }
    int s=c[idx];cur.push_back(s);self(self,idx+1,used,joined,cur);cur.pop_back();
    if(joined<4&&!(s&used)){cur.push_back(s|newbit);self(self,idx+1,used|s,joined+1,cur);cur.pop_back();}
   };
   C temp;rec(rec,0,0,0,temp);
  }
  old=move(next);map<int,long long> strata;
  vector<Key>K(old.begin(),old.end());sort(K.begin(),K.end(),[](auto&a,auto&b){return decode(a)<decode(b);});
  for(auto&k:K){
    C c=decode(k);int N=n+1,sup=support(c,N);assert(sup<=15);strata[sup]++;
    vector<int>d(N);for(int s:c)for(int i=0;i<N;i++)if(s>>i&1)d[i]++;
    assert(*max_element(d.begin(),d.end())<=4);
    if(argc>2){cout<<N<<' '<<c.size(); for(int s:c)cout<<' '<<s;for(int q:d)cout<<' '<<4-q;cout<<'\n';}
  }
  cerr<<"Q="<<n+1<<" augmented "<<aug<<" classes "<<old.size()<<" support";for(auto [s,v]:strata)cerr<<' '<<s<<':'<<v;cerr<<endl;
  if(old.empty())break;
 }
}

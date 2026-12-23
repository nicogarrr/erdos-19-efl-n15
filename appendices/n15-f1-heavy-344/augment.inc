struct Geometry {vector<int> line,eligible;};
struct Target {int ix;array<U,3> g;int a=-1,b=-1;};


bool draw(const Geometry &geo,const Target &t,Variant &v){
 int n=geo.line.size(), sat[45]={},adj_count[45]={};U adj[45]={};
 v.c.assign(n,-1); v.pick.fill(0);
 int L[45],C[14],X[10];for(int i=0;i<n;i++)L[i]=i;for(int i=0;i<14;i++)C[i]=i;for(int i=0;i<10;i++)X[i]=i;
 shuffle(L,L+n,rng);shuffle(C,C+14,rng);shuffle(X,X+10,rng);
 for(int i=0;i<n;i++)for(int j=i+1;j<n;j++)if(geo.line[i]&geo.line[j]){adj[i]|=U(1)<<j;adj[j]|=U(1)<<i;}
 for(U g:t.g){U s=0;for(U z=g;z;z&=z-1)s|=U(1)<<geo.eligible[low64(z)];for(U z=s;z;z&=z-1)adj[low64(z)]|=s^(z&-z);}
 for(int i=0;i<n;i++)adj_count[i]=__builtin_popcountll(adj[i]);
 int used[10]={},pop[14]={};
 for(int j=0;j<n;j++){
  int a=-1,best=-1;
  for(int i=0;i<n;i++){int x=L[i];if(v.c[x]>=0)continue;int sc=64*pc(sat[x])+adj_count[x];if(sc>best){best=sc;a=x;}}
  int color=-1,cost=1000;assert(a>=0);
  for(int c:C)if(!(sat[a]>>c&1)){int score=3*pop[c]+int(rng()%11);if(score<cost){cost=score;color=c;}}
  if(color<0)return false;
  pop[color]+=pc(geo.line[a]);v.c[a]=color;int bit=1<<color;
  for(U z=adj[a];z;z&=z-1)sat[low64(z)]|=bit;
  for(int z=geo.line[a];z;z&=z-1)used[lo(z)]|=bit;
 }
 int count[14]={};int vis_c=0,vis_x=0;
 auto aug=[&](auto&& me,int x)->bool{
  if(vis_x>>x&1)return false;
  vis_x|=1<<x;
  int offset=rng()%14;
  for(int j=0;j<14;j++){
   int c=C[(offset+j)%14],bit=1<<c;if((vis_c|used[x]|v.pick[x])&bit)continue;vis_c|=bit;
   if(count[c]<4){v.pick[x]|=bit;count[c]++;return true;}
   for(int y:X)if(v.pick[y]&bit&&me(me,y)){v.pick[y]^=bit;v.pick[x]|=bit;return true;}
  }
  return false;
 };
 for(int r=0;r<5;r++)for(int x:X){vis_c=vis_x=0;if(!aug(aug,x))return false;}
 return true;
}

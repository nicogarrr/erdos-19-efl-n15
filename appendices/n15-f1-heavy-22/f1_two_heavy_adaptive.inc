// Exact extension with two heavy rows. q_c gives deletions needed to make
// space for the singleton dummy edges after removing two edges at each X.
bool exact(const Variant &v,const vector<int>& eligible,U a,int ua,U b,int ub,int ns,const int* singles,int* capacity){
 int f[2]={};
 for(int row=0;row<2;row++)for(U m=(row==0?a:b);m;m&=m-1){int c=v.c[eligible[low64(m)]],bit=1<<c;if(f[row]&bit)return false;f[row]|=bit;}
 int support[14]={}, req[14]={};
 for(int x=0;x<10;x++)for(int t=v.pick[x];t;t&=t-1)support[lo(t)]|=1<<x;
 for(int i=0;i<ns;i++)req[v.c[eligible[singles[i]]]]++;
 for(int c=0;c<14;c++)req[c]=max(0,pc(support[c])+req[c]-3);
 int chosen[10]={};const int abs0=1023^ua,abs1=1023^ub;
 int used[2]={};
 auto fill=[&]()->bool {
  
  // Max flow: source to colors, color to absorbed column (capacity one
  // per actual incidence), column to sink for its number of fictitious slots.
  int taken[10]={},rem[10];
  for(int x=0;x<10;x++)rem[x]=((abs0>>x)&1)+((abs1>>x)&1);
  int seenv=0,seenc=0;
  auto aug=[&](auto&& me,int c)->bool {
   int cbit=1<<c;if(seenc&cbit)return false;seenc|=cbit;
   for(int xs=(support[c]&(abs0|abs1));xs;xs&=xs-1){int q=xs&-xs,x=lo(q);if(seenv&q||(chosen[x]|taken[x])&cbit)continue;seenv|=q;
    if(rem[x]){rem[x]--;taken[x]|=cbit;return true;}
    for(int z=taken[x];z;z&=z-1){int d=lo(z);if(me(me,d)){taken[x]^=(1<<d)|cbit;return true;}}
   }
   return false;
  };
  for(int c=0;c<14;c++)for(int i=0;i<req[c];i++){seenv=seenc=0;if(!aug(aug,c))return false;}
  if(capacity){
   for(int c=0;c<14;c++)capacity[c]=3-pc(support[c]);
   for(int x=0;x<10;x++){
    int m=chosen[x]|taken[x];
    for(int z=v.pick[x]&~m;pc(m)<2&&z;z&=z-1)m|=z&-z;
    if(pc(m)!=2)abort();
    for(int z=m;z;z&=z-1)capacity[lo(z)]++;
   }
   for(int c=0;c<14;c++)if(capacity[c]<0)abort();
  }
  return true;
 };
 auto dfs=[&](auto&& me,int u0,int u1)->bool {
  if(!(u0|u1))return fill();
  int best=6,x=-1,r=-1,options=0;
  for(int row=0;row<2;row++)for(int xs=(row?u1:u0);xs;xs&=xs-1){int j=lo(xs),m=v.pick[j]&~(f[row]|used[row]|chosen[j]),k=pc(m);if(k<best){if(!k)return false;best=k;x=j;r=row;options=m;}}
  if(r)u1^=1<<x;else u0^=1<<x;
  // Useful deletions first, then the other genuine choices.
  int active=0;for(int c=0;c<14;c++)if(req[c])active|=1<<c;
  while(options){auto q=options&active;if(!q)q=options;int c=lo(q),bit=1<<c;options^=bit;bool need=req[c]>0;
   if(need)req[c]--;
   used[r]|=bit;chosen[x]|=bit;
   bool yes=me(me,u0,u1);
   used[r]^=bit;chosen[x]^=bit;
   if(need)req[c]++;
   if(yes)return true;
  }
  return false;
 };
 return dfs(dfs,ua,ub);
}

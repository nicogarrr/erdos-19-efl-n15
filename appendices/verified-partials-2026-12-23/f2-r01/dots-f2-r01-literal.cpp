// Muse propio: F2 (dos quintetos disjuntos A,B; L6=0), m=19 transversales,
// R in {0,1}.  R = 50 - 2*19 - (2s+3t+4q)  =>  R=1: 2s+3t+4q=11,
// R=0: 2s+3t+4q=12.  s=(1,0,2)/(0,1,2), t=(1,0,3)/(0,1,3), q=(1,1,2).
// Por tipo se fija una linea elevada distinguida (t si t>=1, si no q, si no s)
// llevada por el grupo raiz a forma canonica; se enumeran TODOS los conjuntos
// etiquetados de elevadas con esa linea, se parten en orbitas bajo el
// estabilizador (BFS con generadores explicitos; las orbitas del estabilizador
// refinan las del grupo raiz, luego los representantes agotan el tipo), y para
// cada representante se enumeran TODAS las rejillas de 19 transversales y
// TODAS las completaciones de torso W, coloreando cada configuracion completa
// con 15 colores (voraz + DSATUR exacto con cap; cap = no resuelto, nunca
// incoloreable). Asertos por configuracion: particion de 105 pares, m=19,
// R literal.
#include <bits/stdc++.h>
using namespace std;
typedef unsigned __int128 u128;

int pidx(int x,int y){ if(x>y) swap(x,y); return x*15-x*(x+1)/2+(y-x-1); }
u128 pairMaskPts(const vector<int>& L){ u128 m=0; for(size_t i=0;i<L.size();i++)for(size_t j=i+1;j<L.size();j++) m|=(u128)1<<pidx(L[i],L[j]); return m; }
int pop128(u128 m){ return __builtin_popcountll((unsigned long long)m)+__builtin_popcountll((unsigned long long)(m>>64)); }
uint16_t pmask(const vector<int>& L){ uint16_t m=0; for(int p:L)m|=1u<<p; return m; }
vector<int> ptsOf(uint16_t m){ vector<int>v; for(int p=0;p<15;p++) if(m>>p&1)v.push_back(p); return v; }

struct Cand{ vector<int>p; uint16_t pm; u128 pairm; int kind; }; //0 s,1 t,2 q,3 torso
vector<Cand> ELEV, TORSO;
Cand mk(vector<int>p,int k){ return {p,pmask(p),pairMaskPts(p),k}; }

// clave conjunto elevadas: mascaras ordenadas 15 bits c/u en u128 (<=6 lineas)
struct U128Hash{ size_t operator()(const u128& x) const noexcept {
  unsigned long long lo=(unsigned long long)x, hi=(unsigned long long)(x>>64);
  return std::hash<unsigned long long>{}(lo*1000000007ULL^hi); } };
u128 keyOf(vector<uint16_t> ms){ sort(ms.begin(),ms.end()); u128 k=0; for(size_t i=0;i<ms.size();i++) k|=(u128)ms[i]<<(15*i); return k; }
vector<uint16_t> masksOfKey(u128 k,int n){ vector<uint16_t>v; for(int i=0;i<n;i++) v.push_back((uint16_t)((k>>(15*i))&0x7fff)); return v; }

// ---------- coloreo ----------
struct Line{ int pts[5]; int sz; };
static long long nGreedy=0,nDS=0,nUnres=0,nUncol=0,maxNodes=0;
int colorConfig(const vector<Line>& lines, vector<int>& out){
  int n=lines.size(); int nLong=0; while(nLong<n&&lines[nLong].sz>=3)nLong++;
  { // voraz: A,B, largas por tamano desc, parejas
    int ord[128],no=0; ord[no++]=0; ord[no++]=1;
    for(int s=5;s>=3;s--) for(int i=2;i<nLong;i++) if(lines[i].sz==s) ord[no++]=i;
    for(int i=nLong;i<n;i++) ord[no++]=i;
    unsigned pointCol[15]={0}; out.assign(n,-1); bool ok=true;
    for(int oi=0;oi<no;oi++){ int v=ord[oi]; unsigned forb=0;
      for(int i=0;i<lines[v].sz;i++) forb|=pointCol[lines[v].pts[i]];
      int c=-1;
      if(v==0)c=0; else if(v==1)c=1;
      else for(int cc=0;cc<15;cc++) if(!(forb>>cc&1)){c=cc;break;}
      if(c<0||(forb>>c&1)){ok=false;break;}
      out[v]=c; for(int i=0;i<lines[v].sz;i++) pointCol[lines[v].pts[i]]|=1u<<c;
    }
    if(ok) return 1;
  }
  // DSATUR exacto
  vector<unsigned> pm(n,0);
  for(int i=0;i<n;i++) for(int j=0;j<lines[i].sz;j++) pm[i]|=1u<<lines[i].pts[j];
  vector<vector<int>> adj(n);
  for(int i=0;i<n;i++)for(int j=0;j<n;j++) if(i!=j&&(pm[i]&pm[j])) adj[i].push_back(j);
  vector<int> col(n,-1); col[0]=0; col[1]=1;
  long long nodes=0; const long long cap=2000000;
  function<bool(int)> dfs=[&](int done)->bool{
    if(done==n) return true;
    if(++nodes>cap) return false;
    int best=-1,bestSat=-1; unsigned bestForb=0;
    for(int v=0;v<n;v++) if(col[v]<0){
      unsigned forb=0; for(int u:adj[v]) if(col[u]>=0) forb|=1u<<col[u];
      int sat=__builtin_popcount(forb);
      if(sat>bestSat){bestSat=sat;best=v;bestForb=forb;}
    }
    for(int c=0;c<15;c++) if(!(bestForb>>c&1)){
      col[best]=c; if(dfs(done+1)) return true; col[best]=-1;
      if(nodes>cap) return false;
    }
    return false;
  };
  bool ok=dfs(2); if(nodes>maxNodes)maxNodes=nodes;
  if(ok){out=col;return 2;}
  return nodes>cap?0:-1;
}

// ---------- por representante ----------
static vector<vector<int>> curE;       // elevadas
static vector<vector<int>> torsoOpts;  // indices TORSO
static int grid_[5][5], forbidA[5], forbidB[5];
static bool cellBlocked[5][5];
static int rowSym[5], colSym[5];
static long long repGrids=0, repComp=0, repCol=0;
static int targetR=0; static string caseName; static int repId=0;
static bool haveWit=false; static vector<pair<vector<int>,int>> witness;

void processGrid(){
  repGrids++;
  vector<Line> base; auto add=[&](vector<int>pts){ Line L;L.sz=pts.size();for(size_t i=0;i<pts.size();i++)L.pts[i]=pts[i];base.push_back(L); };
  add({0,1,2,3,4}); add({5,6,7,8,9});
  u128 covered=pairMaskPts({0,1,2,3,4})|pairMaskPts({5,6,7,8,9});
  for(auto&e:curE){add(e);covered|=pairMaskPts(e);}
  int nTrans=0;
  for(int a=0;a<5;a++)for(int b=0;b<5;b++) if(grid_[a][b]>=0){
    add({a,5+b,10+grid_[a][b]}); covered|=pairMaskPts({a,5+b,10+grid_[a][b]}); nTrans++; }
  for(auto&torso:torsoOpts){
    vector<Line> lines=base; u128 cov=covered;
    for(int ti:torso){ Line L;L.sz=TORSO[ti].p.size();for(size_t i=0;i<TORSO[ti].p.size();i++)L.pts[i]=TORSO[ti].p[i];lines.push_back(L);cov|=TORSO[ti].pairm; }
    int nLong=lines.size();
    for(int x=0;x<15;x++)for(int y=x+1;y<15;y++) if(!(cov>>pidx(x,y)&1)){
      Line L;L.sz=2;L.pts[0]=x;L.pts[1]=y;lines.push_back(L); }
    long long sumPairs=0; for(int i=0;i<nLong;i++) sumPairs+=lines[i].sz*(lines[i].sz-1)/2;
    int residual=0; for(int x=0;x<10;x++)for(int y=10;y<15;y++) if(!(cov>>pidx(x,y)&1)) residual++;
    if(sumPairs!=pop128(cov)||pop128(cov)+(int)lines.size()-nLong!=105||nTrans!=19||residual!=targetR){
      fprintf(stderr,"FALLO asertos caso=%s rep=%d sum=%lld union=%d m=%d R=%d targetR=%d\n",
        caseName.c_str(),repId,sumPairs,pop128(cov),nTrans,residual,targetR); exit(3); }
    repComp++;
    vector<int> col; int r=colorConfig(lines,col);
    if(r==1||r==2){
      assert(lines.size()==col.size());
      int own[15][15]={}; bool hue[15][15]={};
      for(size_t i=0;i<lines.size();++i){
        const auto &l=lines[i]; int c=col[i];
        assert(2<=l.sz&&l.sz<=5&&0<=c&&c<15);
        for(int j=0;j<l.sz;++j){
          int u=l.pts[j]; assert(0<=u&&u<15&&!hue[u][c]); hue[u][c]=true;
          for(int k=j+1;k<l.sz;++k){
            int v=l.pts[k]; assert(0<=v&&v<15&&v!=u);
            ++own[min(u,v)][max(u,v)];
          }
        }
      }
      for(int u=0;u<15;++u)for(int v=u+1;v<15;++v)assert(own[u][v]==1);
    }

    if(r==1){nGreedy++;repCol++;}
    else if(r==2){nDS++;repCol++;}
    else if(r==0){nUnres++;fprintf(stderr,"NO RESUELTO %s rep=%d\n",caseName.c_str(),repId);}
    else {nUncol++;fprintf(stderr,"INCOLOREABLE %s rep=%d\n",caseName.c_str(),repId);}
    if(!haveWit&&(r==1||r==2)){
      haveWit=true; witness.clear();
      for(size_t i=0;i<lines.size();i++){ vector<int>pts(lines[i].pts,lines[i].pts+lines[i].sz); witness.push_back({pts,col[i]}); }
    }
  }
}
// MRV: celda desconocida con menos simbolos disponibles; presupuesto 6 huecos.
// grid_ -1 desconocida, -2 hueco, >=0 simbolo. Poda por capacidad fila/col/simbolo.
void gridDFS(int filled,int empties){
  if(filled==19){ processGrid(); return; }
  int unknown=25-filled-empties;
  if(filled+unknown<19||empties>6) return;
  // cota superior por filas / columnas / simbolos
  {
    int addR=0,addC=0,addS=0;
    for(int a=0;a<5;a++){ int unk=0; for(int b=0;b<5;b++) if(grid_[a][b]==-1&&!cellBlocked[a][b]) unk++;
      int symAvail=5-__builtin_popcount(rowSym[a]|forbidA[a]); addR+=min(unk,symAvail); }
    if(filled+addR<19) return;
    for(int b=0;b<5;b++){ int unk=0; for(int a=0;a<5;a++) if(grid_[a][b]==-1&&!cellBlocked[a][b]) unk++;
      int symAvail=5-__builtin_popcount(colSym[b]|forbidB[b]); addC+=min(unk,symAvail); }
    if(filled+addC<19) return;
    for(int s=0;s<5;s++){ int rows=0,cols=0,cells=0;
      for(int a=0;a<5;a++) if(!(rowSym[a]>>s&1)&&!(forbidA[a]>>s&1)){
        bool any=false; for(int b=0;b<5;b++) if(grid_[a][b]==-1&&!cellBlocked[a][b]&&!(colSym[b]>>s&1)&&!(forbidB[b]>>s&1)){any=true;cells++;}
        if(any)rows++; }
      for(int b=0;b<5;b++) if(!(colSym[b]>>s&1)&&!(forbidB[b]>>s&1)){
        bool any=false; for(int a=0;a<5;a++) if(grid_[a][b]==-1&&!cellBlocked[a][b]&&!(rowSym[a]>>s&1)&&!(forbidA[a]>>s&1)) any=true;
        if(any)cols++; }
      addS+=min({rows,cols,cells}); }
    if(filled+addS<19) return;
  }
  int bestA=-1,bestB=-1,bestAvail=99,bestMask=0;
  for(int a=0;a<5;a++)for(int b=0;b<5;b++) if(grid_[a][b]==-1){
    int mask=0;
    if(!cellBlocked[a][b]){
      int used=rowSym[a]|colSym[b]|forbidA[a]|forbidB[b];
      mask=(~used)&31;
    }
    int av=__builtin_popcount(mask);
    if(av<bestAvail){bestAvail=av;bestA=a;bestB=b;bestMask=mask; if(av==0)break;}
  }
  if(bestA<0) return;
  int a=bestA,b=bestB;
  for(int s=0;s<5;s++) if(bestMask>>s&1){
    grid_[a][b]=s; rowSym[a]|=1<<s; colSym[b]|=1<<s;
    gridDFS(filled+1,empties);
    rowSym[a]&=~(1<<s); colSym[b]&=~(1<<s); grid_[a][b]=-1;
  }
  if(empties<6 && filled+unknown-1>=19){
    grid_[a][b]=-2; gridDFS(filled,empties+1); grid_[a][b]=-1;
  }
}

// generadores del estabilizador de la linea fijada
vector<array<int,15>> generators(int fixedKind){
  vector<array<int,15>> gens;
  auto transp=[&](int x,int y){ array<int,15>p; iota(p.begin(),p.end(),0); swap(p[x],p[y]); gens.push_back(p); };
  if(fixedKind==1){ // t0={0,10,11,12}
    transp(1,2);transp(2,3);transp(3,4);
    transp(5,6);transp(6,7);transp(7,8);transp(8,9);
    transp(10,11);transp(11,12);transp(13,14);
  } else if(fixedKind==2){ // q0={0,5,10,11}
    transp(1,2);transp(2,3);transp(3,4);
    transp(6,7);transp(7,8);transp(8,9);
    transp(10,11);transp(12,13);transp(13,14);
    array<int,15>p; iota(p.begin(),p.end(),0);
    for(int i=0;i<5;i++){p[i]=i+5;p[i+5]=i;} gens.push_back(p); // swap A<->B
  } else { // s0={0,10,11}
    transp(1,2);transp(2,3);transp(3,4);
    transp(5,6);transp(6,7);transp(7,8);transp(8,9);
    transp(10,11);transp(12,13);transp(13,14);
  }
  return gens;
}
uint16_t applyPerm(uint16_t m,const array<int,15>&p){
  uint16_t r=0; for(int i=0;i<15;i++) if(m>>i&1) r|=1u<<p[i]; return r;
}

int main(){
  // candidatas elevadas
  for(int a=0;a<5;a++)for(int w1=10;w1<15;w1++)for(int w2=w1+1;w2<15;w2++){
    ELEV.push_back(mk({a,w1,w2},0)); ELEV.push_back(mk({a+5,w1,w2},0)); }
  for(int a=0;a<5;a++)for(int w1=10;w1<15;w1++)for(int w2=w1+1;w2<15;w2++)for(int w3=w2+1;w3<15;w3++){
    ELEV.push_back(mk({a,w1,w2,w3},1)); ELEV.push_back(mk({a+5,w1,w2,w3},1)); }
  for(int a=0;a<5;a++)for(int b=5;b<10;b++)for(int w1=10;w1<15;w1++)for(int w2=w1+1;w2<15;w2++)
    ELEV.push_back(mk({a,b,w1,w2},2));
  for(int w1=10;w1<15;w1++)for(int w2=w1+1;w2<15;w2++)for(int w3=w2+1;w3<15;w3++)
    TORSO.push_back(mk({w1,w2,w3},3));
  for(int w=10;w<15;w++){ vector<int>p; for(int x=10;x<15;x++) if(x!=w)p.push_back(x); TORSO.push_back(mk(p,3)); }
  printf("candidatas s/t/q=%zu torso=%zu\n",ELEV.size(),TORSO.size());

  struct Type{int R,s,t,q;};
  vector<Type> types;
  for(int R=0;R<=1;R++) for(int s=0;s<=6;s++)for(int t=0;t<=4;t++)for(int q=0;q<=3;q++)
    if(2*s+3*t+4*q==12-R) types.push_back({R,s,t,q});
  long long grandComp=0,grandCol=0;
  for(auto ty:types){
    targetR=ty.R;
    int fixedKind = ty.t>=1?1:(ty.q>=1?2:0);
    vector<int> fixedPts = fixedKind==1?vector<int>{0,10,11,12}:(fixedKind==2?vector<int>{0,5,10,11}:vector<int>{0,10,11});
    uint16_t fixedMask=pmask(fixedPts); u128 fixedPairs=pairMaskPts(fixedPts);
    int need[3]={ty.s,ty.t,ty.q}; need[fixedKind]--;
    int nLines=ty.s+ty.t+ty.q;
    // universo etiquetado con linea fijada: recursion sobre candidatas por tipo
    vector<vector<int>> candIdx(3);
    for(size_t i=0;i<ELEV.size();i++) if(!(ELEV[i].pairm&fixedPairs)) candIdx[ELEV[i].kind].push_back(i);
    unordered_set<u128,U128Hash> universe;
    vector<uint16_t> chosen; chosen.push_back(fixedMask);
    function<void(int,int,u128)> rec=[&](int kind,int start,u128 used){
      if(kind==3){ universe.insert(keyOf(chosen)); return; }
      if(need[kind]==0){ rec(kind+1,0,used); return; }
      // elegir need[kind] de candIdx[kind] desde start
      function<void(int,int,u128)> pick=[&](int pos,int left,u128 u){
        if(left==0){ rec(kind+1,0,u); return; }
        for(size_t i=pos;i<candIdx[kind].size();i++){
          if((int)(candIdx[kind].size()-i)<left) break;
          auto&c=ELEV[candIdx[kind][i]];
          if(c.pairm&u) continue;
          chosen.push_back(c.pm); pick(i+1,left-1,u|c.pairm); chosen.pop_back();
        }
      };
      pick(0,need[kind],used);
    };
    rec(0,0,fixedPairs);
    size_t universeRaw=universe.size();
    // Filtro de capacidad NECESARIO para que exista rejilla de 19 (invariante
    // bajo el estabilizador): cotas por filas, columnas y simbolos.
    // Solo se descartan conjuntos sin rejilla posible; el denominador
    // reportado distingue universo bruto y filtrado.
    {
      unordered_set<u128,U128Hash> filt; filt.reserve(universe.size()*2);
      for(u128 k:universe){
        auto ms=masksOfKey(k,nLines);
        int fA[5]={0},fB[5]={0}; bool blk[5][5]={};
        for(auto m:ms){ auto e=ptsOf(m); int a=-1,b=-1; vector<int>ws;
          for(int p:e){ if(p<5)a=p; else if(p<10)b=p-5; else ws.push_back(p-10); }
          for(int w:ws){ if(a>=0)fA[a]|=1<<w; if(b>=0)fB[b]|=1<<w; }
          if(a>=0&&b>=0)blk[a][b]=true; }
        int capR=0,capC=0,capS=0;
        for(int a=0;a<5;a++){int un=0;for(int b=0;b<5;b++)if(!blk[a][b])un++;
          capR+=min(un,5-__builtin_popcount(fA[a]));}
        for(int b=0;b<5;b++){int un=0;for(int a=0;a<5;a++)if(!blk[a][b])un++;
          capC+=min(un,5-__builtin_popcount(fB[b]));}
        for(int s=0;s<5;s++){int rows=0,cols=0,cells=0;
          for(int a=0;a<5;a++)if(!(fA[a]>>s&1)){bool any=false;
            for(int b=0;b<5;b++)if(!blk[a][b]&&!(fB[b]>>s&1)){any=true;cells++;}
            if(any)rows++;}
          for(int b=0;b<5;b++)if(!(fB[b]>>s&1)){bool any=false;
            for(int a=0;a<5;a++)if(!blk[a][b]&&!(fA[a]>>s&1))any=true;
            if(any)cols++;}
          capS+=min({rows,cols,cells});}
        if(capR>=19&&capC>=19&&capS>=19) filt.insert(k);
      }
      universe.swap(filt);
    }
    // orbitas bajo estabilizador (generadores)
    auto gens=generators(fixedKind);
    unordered_set<u128,U128Hash> seen; seen.reserve(universe.size()*2);
    struct Rep{ u128 key; long long orbit; };
    vector<Rep> reps;
    for(u128 k:universe){
      if(seen.count(k)) continue;
      long long orbit=0; vector<u128> stack{k}; seen.insert(k);
      while(!stack.empty()){
        u128 cur=stack.back(); stack.pop_back(); orbit++;
        auto ms=masksOfKey(cur,nLines);
        for(auto&g:gens){
          vector<uint16_t> img; for(auto m:ms) img.push_back(applyPerm(m,g));
          u128 nk=keyOf(img);
          if(!universe.count(nk)){ fprintf(stderr,"orbit sale del universo\n"); return 4; }
          if(!seen.count(nk)){ seen.insert(nk); stack.push_back(nk); }
        }
      }
      reps.push_back({k,orbit});
    }
    long long orbitSum=0; for(auto&r:reps)orbitSum+=r.orbit;
    if(orbitSum!=(long long)universe.size()||seen.size()!=universe.size()){
      fprintf(stderr,"orbitas no parten universo\n"); return 5; }
    caseName="R"+to_string(ty.R)+"_s"+to_string(ty.s)+"t"+to_string(ty.t)+"q"+to_string(ty.q);
    long long typeGrids=0,typeComp=0,typeCol=0; int repsGrid=0;
    printf("TYPE %s fixedKind=%d universeRaw=%zu universeCap=%zu reps=%zu\n",caseName.c_str(),fixedKind,universeRaw,universe.size(),reps.size());
    fflush(stdout);
    for(size_t ri=0;ri<reps.size();ri++){
      repId=ri; auto ms=masksOfKey(reps[ri].key,nLines);
      curE.clear(); for(auto m:ms)curE.push_back(ptsOf(m));
      // prohibiciones rejilla
      memset(forbidA,0,sizeof forbidA); memset(forbidB,0,sizeof forbidB);
      memset(cellBlocked,0,sizeof cellBlocked);
      u128 elevPairs=0;
      for(auto&e:curE){
        elevPairs|=pairMaskPts(e);
        int a=-1,b=-1; vector<int>ws;
        for(int p:e){ if(p<5)a=p; else if(p<10)b=p-5; else ws.push_back(p-10); }
        for(int w:ws){ if(a>=0)forbidA[a]|=1<<w; if(b>=0)forbidB[b]|=1<<w; }
        if(a>=0&&b>=0) cellBlocked[a][b]=true;
      }
      // opciones torso: subconjuntos disjuntos en pares de elevadas y entre si
      torsoOpts.clear();
      vector<int> tsel;
      function<void(size_t,u128)> trec=[&](size_t i,u128 used){
        if(i==TORSO.size()){ torsoOpts.push_back(tsel); return; }
        trec(i+1,used);
        if(!(TORSO[i].pairm&used)){ tsel.push_back(i); trec(i+1,used|TORSO[i].pairm); tsel.pop_back(); }
      };
      trec(0,elevPairs);
      repGrids=repComp=repCol=0; haveWit=false;
      memset(rowSym,0,sizeof rowSym); memset(colSym,0,sizeof colSym);
      for(int a=0;a<5;a++)for(int b=0;b<5;b++)grid_[a][b]=-1;
      gridDFS(0,0); // filled, empties
      typeGrids+=repGrids; typeComp+=repComp; typeCol+=repCol;
      if(repGrids>0){
        repsGrid++;
        printf("REP %s %zu orbit=%lld elev=[",caseName.c_str(),ri,reps[ri].orbit);
        for(auto&e:curE){printf("{");for(size_t i=0;i<e.size();i++)printf("%s%d",i?",":"",e[i]);printf("}");}
        printf("] torsoOpts=%zu grids=%lld completions=%lld colored=%lld witness=[",torsoOpts.size(),repGrids,repComp,repCol);
        for(auto&wl:witness){printf("{");for(size_t i=0;i<wl.first.size();i++)printf("%s%d",i?",":"",wl.first[i]);printf("}:%d ",wl.second);}
        printf("]\n"); fflush(stdout);
      }
    }
    printf("RESULT %s universeRaw=%zu universeCap=%zu reps=%zu repsWithGrid=%d grids=%lld completions=%lld colored=%lld\n",
      caseName.c_str(),universeRaw,universe.size(),reps.size(),repsGrid,typeGrids,typeComp,typeCol);
    fflush(stdout);
    grandComp+=typeComp; grandCol+=typeCol;
  }
  printf("TOTAL completions=%lld colored=%lld greedy=%lld dsatur=%lld unresolved=%lld uncolourable=%lld maxDSnodes=%lld\n",
    grandComp,grandCol,nGreedy,nDS,nUnres,nUncol,maxNodes);
  return (nUnres==0&&nUncol==0&&grandComp==grandCol)?0:1;
}

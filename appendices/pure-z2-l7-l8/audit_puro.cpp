// Auditoria independiente: puro z=2, nucleo 13 puntos, l=7 ternas, soporte 13.
// Generacion por niveles (l=0..7) de representantes de orbita bajo S13:
// desde cada representante de nivel l se anade toda terna par-disjunta y se
// deduplica por forma canonica propia. Toda orbita de nivel l+1 tiene un
// representante asi (borrar una terna de un miembro da un packing isomorfo a
// un representante de nivel l; anadir la terna correspondiente lo recupera).
//
// Forma canonica: multiconjunto de patrones de punto (patron = conjunto de
// ternas que contienen el punto), minimizado sobre permutaciones de ternas
// que preservan el tipo de terna (privados, suma de grados, grado de
// interseccion), con las ternas ordenadas previamente por tipo. El
// multiconjunto de patrones determina la incidencia salvo permutar puntos y
// ternas, y todo isomorfismo manda ternas a ternas del mismo tipo, luego dos
// packings son isomorfos sii sus formas canonicas coinciden.
//
// Salida: conteos por nivel, representantes finales con |Aut|, tamano de
// orbita etiquetada S13 y testigo de coloreo 15 colores del espacio completo
// de 15 puntos (7 ternas + 84 lineas-par), por DSATUR exacto con backtracking.
#include <bits/stdc++.h>
using namespace std;
using Pack = vector<array<int,3>>;

static int supportMask(const Pack& p){
  int s=0; for(auto&t:p) for(int v:t) s|=1<<v; return s;
}
static bool pairDisjointAdd(const Pack& p, array<int,3> t){
  for(auto&u:p){ int sh=0; for(int a:t) for(int b:u) if(a==b) sh++; if(sh>=2) return false; }
  return true;
}

// patrones de punto y conteos por mascara (L<=7 ternas, mascaras <128)
static void patternCounts(const Pack& p, int cnt[256]){
  int L=(int)p.size(); int pat[13]={0};
  for(int i=0;i<L;i++) for(int v:p[i]) pat[v]|=1<<i;
  memset(cnt,0,256*sizeof(int));
  for(int v=0;v<13;v++) cnt[pat[v]]++;
}

static string canonicalForm(const Pack& p){
  int L=(int)p.size();
  int cnt[256]; patternCounts(p,cnt);
  int deg[13]={0}; for(auto&t:p) for(int v:t) deg[v]++;
  vector<array<int,3>> type(L);
  for(int i=0;i<L;i++){
    int priv=0,sum=0;
    for(int v:p[i]){ sum+=deg[v]; if(deg[v]==1) priv++; }
    int inter=0;
    for(int k=0;k<L;k++) if(k!=i){
      bool sh=false;
      for(int a:p[i]) for(int b:p[k]) if(a==b) sh=true;
      inter+=sh;
    }
    type[i]={priv,sum,inter};
  }
  vector<int> order(L); iota(order.begin(),order.end(),0);
  sort(order.begin(),order.end(),[&](int a,int b){return type[a]<type[b];});
  int newbit[16]={0};
  for(int r=0;r<L;r++) newbit[order[r]]=r;
  int cnt2[256]={0};
  for(int m=0;m<256;m++) if(cnt[m]){
    int nm=0; for(int i=0;i<L;i++) if(m>>i&1) nm|=1<<newbit[i];
    cnt2[nm]+=cnt[m];
  }
  vector<vector<int>> groups;
  for(int r=0;r<L;){
    int s=r; while(r<L && type[order[r]]==type[order[s]]) r++;
    vector<int> g; for(int q=s;q<r;q++) g.push_back(q);
    groups.push_back(g);
  }
  vector<int> perm(L); iota(perm.begin(),perm.end(),0);
  string best; bool first=true;
  function<void(int)> gen=[&](int gi){
    if(gi==(int)groups.size()){
      int inv[256]={0};
      for(int m=0;m<(1<<L);m++){
        int nm=0; for(int i=0;i<L;i++) if(m>>i&1) nm|=1<<perm[i];
        inv[nm]=m;
      }
      string cur; cur.resize(1<<L);
      for(int t=0;t<(1<<L);t++) cur[t]=(char)cnt2[inv[t]];
      if(first || cur<best){ best=cur; first=false; }
      return;
    }
    vector<int> pos=groups[gi];
    sort(pos.begin(),pos.end());
    do{
      for(size_t q=0;q<pos.size();q++) perm[groups[gi][q]]=pos[q];
      gen(gi+1);
    }while(next_permutation(pos.begin(),pos.end()));
  };
  gen(0);
  return best;
}

// |Aut|: permutaciones de ternas que preservan el conteo de patrones,
// por el factorial de cada clase de patron (biyecciones de puntos).
static long long automorphismSize(const Pack& p){
  int L=(int)p.size();
  int cnt[256]; patternCounts(p,cnt);
  vector<int> perm(L); iota(perm.begin(),perm.end(),0);
  long long linePerms=0;
  do{
    bool ok=true;
    for(int m=0;m<(1<<L) && ok;m++){
      int nm=0; for(int i=0;i<L;i++) if(m>>i&1) nm|=1<<perm[i];
      if(cnt[nm]!=cnt[m]) ok=false;
    }
    linePerms+=ok;
  }while(next_permutation(perm.begin(),perm.end()));
  long long aut=linePerms;
  long long fact[14]={1}; for(int i=1;i<14;i++) fact[i]=fact[i-1]*i;
  for(int m=0;m<256;m++) aut*=fact[cnt[m]];
  return aut;
}

// DSATUR exacto: colorear lineas del espacio completo (15 puntos) con 15
// colores; dos lineas que se cortan, colores distintos.
struct Colorer{
  int n; vector<vector<int>> adj; vector<int> color; long long nodes=0;
  bool solve(){
    nodes++;
    int best=-1,bestSat=-1,bestDeg=-1;
    vector<int> satMask(n,0);
    for(int v=0;v<n;v++) if(color[v]<0){
      int mask=0; for(int u:adj[v]) if(color[u]>=0) mask|=1<<color[u];
      satMask[v]=mask;
      int sat=__builtin_popcount((unsigned)mask);
      if(sat>bestSat || (sat==bestSat && (int)adj[v].size()>bestDeg)){
        best=v; bestSat=sat; bestDeg=(int)adj[v].size();
      }
    }
    if(best<0) return true;
    for(int c=0;c<15;c++) if(!(satMask[best]>>c&1)){
      color[best]=c;
      if(solve()) return true;
      color[best]=-1;
    }
    return false;
  }
};

int main(int argc,char**argv){
  int LMAX = argc>1?atoi(argv[1]):7;
  auto t0=chrono::steady_clock::now();
  vector<array<int,3>> triples;
  for(int i=0;i<13;i++)for(int j=i+1;j<13;j++)for(int k=j+1;k<13;k++)
    triples.push_back({i,j,k});

  vector<Pack> reps={ Pack{} };
  printf("nivel 0: 1 representante\n");
  for(int L=1;L<=LMAX;L++){
    unordered_map<string,Pack> seen;
    long long candidates=0;
    for(auto&rep:reps){
      for(auto&t:triples){
        if(!pairDisjointAdd(rep,t)) continue;
        Pack np=rep; np.push_back(t);
        // poda de soporte: debe poder llegar a 13 con las ternas restantes
        int sup=__builtin_popcount((unsigned)supportMask(np));
        if(sup + 3*(LMAX-L) < 13) continue;
        candidates++;
        string key=canonicalForm(np);
        if(seen.find(key)==seen.end()) seen.emplace(key,std::move(np));
      }
    }
    reps.clear();
    for(auto&kv:seen) reps.push_back(kv.second);
    // orden determinista de representantes
    sort(reps.begin(),reps.end());
    auto t1=chrono::steady_clock::now();
    printf("nivel %d: %zu representantes (candidatos %lld, %.2fs)\n",
           L,reps.size(),candidates,chrono::duration<double>(t1-t0).count());
    fflush(stdout);
  }
  // filtro final soporte completo
  vector<Pack> finalReps;
  for(auto&p:reps) if(supportMask(p)==(1<<13)-1) finalReps.push_back(p);
  printf("final l=%d soporte13: %zu orbitas\n",LMAX,finalReps.size());

  const long long fact13=6227020800LL;
  long long labeledSum=0;
  long long totalNodes=0; int colored=0;
  char fname[64]; snprintf(fname,sizeof fname,"reps_l%d.txt",LMAX);
  FILE* out=fopen(fname,"w");
  for(size_t idx=0;idx<finalReps.size();idx++){
    auto&p=finalReps[idx];
    long long aut=automorphismSize(p);
    if(fact13%aut!=0){ printf("ERROR: |Aut| no divide 13!\n"); return 1; }
    long long orbit=fact13/aut;
    labeledSum+=orbit;
    // espacio completo 15 puntos: ternas + pares no cubiertos
    bool covered[15][15]={};
    vector<vector<int>> lines;
    for(auto&t:p){ lines.push_back({t[0],t[1],t[2]});
      for(int a:t)for(int b:t) covered[a][b]=true; }
    for(int i=0;i<15;i++)for(int j=i+1;j<15;j++)
      if(!covered[i][j]) lines.push_back({i,j});
    int n=lines.size();
    Colorer col; col.n=n; col.adj.assign(n,{}); col.color.assign(n,-1);
    for(int a=0;a<n;a++)for(int b=a+1;b<n;b++){
      bool sh=false;
      for(int x:lines[a])for(int y:lines[b]) if(x==y) sh=true;
      if(sh){ col.adj[a].push_back(b); col.adj[b].push_back(a); }
    }
    bool ok=col.solve();
    totalNodes+=col.nodes;
    if(!ok){ printf("ERROR: representante %zu sin coloreo\n",idx); return 1; }
    colored++;
    fprintf(out,"rep %zu aut %lld orbit %lld lines %d nodes %lld\n",
            idx,aut,orbit,n,col.nodes);
    for(auto&t:p) fprintf(out,"T %d %d %d\n",t[0],t[1],t[2]);
    fprintf(out,"colors");
    for(int c:col.color) fprintf(out," %d",c);
    fprintf(out,"\n");
  }
  fclose(out);
  auto t1=chrono::steady_clock::now();
  printf("coloreados %d/%zu, nodos DSATUR totales %lld\n",colored,finalReps.size(),totalNodes);
  printf("suma etiquetada S13 (orbitas) = %lld\n",labeledSum);
  printf("tiempo total %.2fs\n",chrono::duration<double>(t1-t0).count());
  return 0;
}

"use strict";
// Exact exhaustive check of pair-linear pure triple packs on 8 labelled points.
// Node >= 18, no dependencies beyond built-in crypto/assert.
const assert=require("node:assert/strict");
const crypto=require("node:crypto");
const P=[], T=[], pm=Array.from({length:8},()=>Array(8).fill(0));
for(let i=0;i<8;i++)for(let j=i+1;j<8;j++){
  pm[i][j]=pm[j][i]=1<<P.length; P.push([i,j]);
}
for(let i=0;i<8;i++)for(let j=i+1;j<8;j++)for(let k=j+1;k<8;k++)
  T.push({v:(1<<i)|(1<<j)|(1<<k), p:pm[i][j]|pm[j][k]|pm[i][k]});
const count=Array(9).fill(0), checked=Array(9).fill(0), maxUsed=Array(9).fill(0);
const digests=Array.from({length:9},()=>crypto.createHash("sha256"));
const pc=Array.from({length:256},(_,x)=>x.toString(2).replaceAll("0","").length);
function greedy(L) {
  // DSATUR with a deterministic tie-breaker, no backtracking, 8 hues.
  const c=Array(L.length).fill(-1);
  const adj=L.map((v,i)=>L.flatMap((w,j)=>i!==j&&(v&w)?[j]:[]));
  for(let k=0;k<L.length;k++){
    let best=-1,mask=0,sat=-1,deg=-1;
    for(let i=0;i<L.length;i++) if(c[i]<0){
      let m=0; for(const j of adj[i]) if(c[j]>=0) m|=1<<c[j];
      if(pc[m]>sat || (pc[m]===sat&&adj[i].length>deg)){
        best=i; sat=pc[m]; deg=adj[i].length; mask=m;
      }
    }
    let hue=0; while(mask&(1<<hue)) hue++;
    assert(hue<8); c[best]=hue;
  }
  return c;
}
function verify(q,S,L,c) {
  // Literal independent ownership and proper-color check.
  assert.equal(S.length,q);
  assert.equal(L.length,28-2*q);
  let owns=Array(28).fill(0), used=Array.from({length:8},()=>new Set());
  for(let i=0;i<L.length;i++){
    const pts=Array.from({length:8},(_,v)=>v).filter(v=>L[i]&(1<<v));
    assert.equal(pts.length,i<q?3:2);
    assert(Number.isInteger(c[i])&&c[i]>=0&&c[i]<8);
    for(const a of pts){
      assert(!used[a].has(c[i])); used[a].add(c[i]);
    }
    for(let j=0;j<pts.length;j++)for(let k=j+1;k<pts.length;k++)
      owns[P.findIndex(([a,b])=>a===pts[j]&&b===pts[k])]++;
  }
  assert(owns.every(x=>x===1));
  checked[q]++; maxUsed[q]=Math.max(maxUsed[q],Math.max(...c)+1);
  digests[q].update(JSON.stringify([S,L,c])+"\n");
}
function dfs(i,m,S){
  const q=S.length; count[q]++;
  if(q>=5){
    const L=S.map(j=>T[j].v);
    for(let j=0;j<P.length;j++)if(!(m&(1<<j)))
      L.push((1<<P[j][0])|(1<<P[j][1]));
    verify(q,S,L,greedy(L));
  }
  // Strictly increasing indices: every subset has precisely one DFS path.
  for(let j=i;j<T.length;j++) if(!(m&T[j].p))
    dfs(j+1,m|T[j].p,[...S,j]);
}
dfs(0,0,[]);
assert.deepEqual(count,[1,56,1120,10080,42840,84000,70560,22080,840]);
assert.deepEqual(checked,[0,0,0,0,0,84000,70560,22080,840]);
console.log("labelled pack counts:", count.join(","));
for(let q=5;q<=8;q++)
  console.log("q="+q+" checked="+checked[q]+" max_hues="+maxUsed[q]+" witnesses_sha256="+digests[q].digest("hex"));
console.log("PASS labelled completions="+checked.reduce((a,b)=>a+b,0));

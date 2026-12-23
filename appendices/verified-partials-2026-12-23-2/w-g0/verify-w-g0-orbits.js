"use strict";
// Compact certificate: all labelled pair-linear packs, partitioned by generators of S8.
const assert=require("node:assert/strict");
const T=[], P=[]; let pm=Array.from({length:8},()=>Array(8).fill(0));
for(let i=0;i<8;i++)for(let j=i+1;j<8;j++){pm[i][j]=pm[j][i]=1<<P.length;P.push([i,j]);}
for(let i=0;i<8;i++)for(let j=i+1;j<8;j++)for(let k=j+1;k<8;k++)
  T.push({v:(1<<i)|(1<<j)|(1<<k),p:pm[i][j]|pm[j][k]|pm[i][k],pts:[i,j,k]});
const num=new Map(T.map((t,i)=>[t.v,i]));
// Seven adjacent transpositions generate S8.
const perm=Array.from({length:7},(_,s)=>T.map(t=>{
  let b=(t.v>>s)&3; let v=(b===1||b===2)? t.v^(3<<s):t.v;return BigInt(num.get(v));
}));
const sets=Array.from({length:9},()=>new Set());
function dfs(i,m,S){
  if(S.length>=5)sets[S.length].add(S.reduce((a,j)=>a|(1n<<BigInt(j)),0n));
  for(let j=i;j<56;j++)if(!(m&T[j].p))dfs(j+1,m|T[j].p,[...S,j]);
}
dfs(0,0,[]);
function move(x,map){let y=0n;for(let i=0;i<56;i++)if(x&(1n<<BigInt(i)))y|=1n<<map[i];return y;}
function witness(r) {
  let ts=T.filter((t,i)=>r&(1n<<BigInt(i))), q=ts.length;
  let ownership=ts.reduce((a,t)=>a|t.p,0);
  let L=ts.map(t=>t.pts).concat(P.filter((p,i)=>!(ownership&(1<<i))));
  let masks=L.map(l=>l.reduce((x,v)=>x|(1<<v),0));
  let colors=Array(L.length).fill(-1);
  // Deterministic greedy with saturation and degree tie-break.
  for(let k=0;k<L.length;k++){
    let best=-1, bs=-1, bd=-1, bf=new Set();
    for(let i=0;i<L.length;i++) if(colors[i]<0){
      let f=new Set(),d=0;
      for(let j=0;j<L.length;j++) if(i!==j&&(masks[i]&masks[j])){
        d++; if(colors[j]>=0)f.add(colors[j]);
      }
      if(f.size>bs||(f.size===bs&&d>bd)){best=i; bs=f.size;bd=d;bf=f;}
    }
    let h=0;while(bf.has(h))h++;assert(h<8);colors[best]=h;
  }
  let own=Array(28).fill(0),u=Array.from({length:8},()=>new Set());
  assert.equal(L.length,28-2*q);
  for(let i=0;i<L.length;i++){
    let line=L[i],c=colors[i];
    assert.equal(line.length,i<q?3:2);assert(c>=0&&c<8);
    for(let x of line){assert(!u[x].has(c));u[x].add(c);}
    for(let j=0;j<line.length;j++)for(let k=j+1;k<line.length;k++)
      own[P.findIndex(([a,b])=>line[j]===a&&line[k]===b)]++;
  }
  assert(own.every(x=>x===1));
  return {triples:ts.map(t=>t.pts),lines:L,colors};
}
let rows=[];
for(let q=5;q<=8;q++){
  let seen=new Set(),orbits=[];
  for(let r of sets[q]) if(!seen.has(r)){
    let stack=[r];seen.add(r);
    for(let i=0;i<stack.length;i++)for(let g of perm){
      let z=move(stack[i],g);
      assert(sets[q].has(z));
      if(!seen.has(z)){seen.add(z);stack.push(z);}
    }
    orbits.push({size:stack.length,...witness(r)});
  }
  assert.equal(sets[q].size,seen.size);
  assert.equal(orbits.length,[7,6,4,1][q-5]);
  assert.equal(orbits.reduce((a,o)=>a+o.size,0),[84000,70560,22080,840][q-5]);
  rows.push({q,labelled:seen.size,orbits});
}
console.log(JSON.stringify(rows));

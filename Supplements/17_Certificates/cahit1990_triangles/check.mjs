import fs from 'node:fs';
import assert from 'node:assert/strict';
const A=JSON.parse(fs.readFileSync('profiles.json','utf8'));
const key=x=>x.join(',');
function sub(P,Q){return P.every((L,i)=>L.every(z=>Q[i].has(key(z))))}
const ok=([x,y,e])=>Math.max(Math.abs(x),Math.abs(y),Math.abs(x+y))<=4&&Math.abs(e)<=2;
function op(P,Q,t){
 const R=[new Set(),new Set(),new Set()];
 for(let r=0;r<3;r++)for(let a=0;a<3;a++)for(let b=0;b<3;b++){
  if(t?new Set([r,a,b]).size!==2:a!==r||b!==r)continue;
  let d=t?3*((a===0)+(b===0))-2:0,f=t?3*((a===1)+(b===1))-2:0;
  let e=t?Math.max(r,a,b)-Math.min(r,a,b)===1?-1:1:0;
  for(const u of P[a])for(const v of Q[b]){
   let z=[u[0]+v[0]+d,u[1]+v[1]+f,u[2]+v[2]+e];if(ok(z))R[r].add(key(z));
  }
 }
 return R;
}
assert(A[0].some(P=>sub(P,[new Set(['0,0,0']),new Set(['0,0,0']),new Set(['0,0,0'])])));
let tests=0;
for(let i=0;i<6;i++)for(let j=0;j<6;j++)for(const P of A[i])for(const Q of A[j])for(let t=0;t<2;t++){
 const R=op(P,Q,t);
 assert(A[(i+j+t)%6].some(X=>sub(X,R)));tests++;
}
for(const r of [0,2,4])for(const P of A[r]){
 const target=(z,c)=>{let v=[z[0]+3*(c===0),z[1]+3*(c===1),-z[0]-z[1]+3*(c===2)];return z[2]===0&&Math.max(...v)-Math.min(...v)<=3};
 assert(P.some((L,c)=>L.some(z=>target(z,c))));
 assert(P[0].some(z=>target(z,0)));
}
console.log('PASS',A.map(x=>x.length),tests,'closure checks; even root 0 feasible');

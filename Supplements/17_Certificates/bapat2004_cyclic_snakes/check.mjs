import fs from 'node:fs';import assert from 'node:assert/strict';
const data=JSON.parse(fs.readFileSync('profiles.json','utf8')), {B,pairs,profiles:all}=data;
const key=x=>x.join(',');
const bound=(z,b)=>Math.max(Math.abs(z[0]),Math.abs(z[1]),Math.abs(z[0]+z[1]),Math.abs(z[2]),Math.abs(z[3]),Math.abs(z[2]+z[3]))<=b;
const sub=(P,Q)=>P.every((L,i)=>L.every(z=>Q[i].has(key(z))));
const expected=[];for(let b=1;b<=6;b++)for(let a=1;a<=b;a++)if(a+b>=3)expected.push([a,b]);expected.push([1,7]);assert.deepEqual(pairs,expected);
const A=Array.from({length:3},()=>Array.from({length:6},()=>[]));for(const Q of all)A[Q.p][Q.q].push(Q.P);
const templates=[];for(let a=0;a<3;a++)for(let b=0;b<3;b++){
 let example=null;
 for(let m=0;m<729;m++){let w=[a],k=m;for(let i=0;i<6;i++){w.push(k%3);k=Math.floor(k/3)}w.push(b);
 let v=[0,0,0],e=[0,0,0];for(let i=1;i<=6;i++)v[w[i]]++;for(let i=1;i<=7;i++)e[Math.abs(w[i]-w[i-1])]++;e[Math.abs(a-b)]--;
 if(v.every(x=>x===2)&&e.every(x=>x===2)){example=w;break}
 }assert(example);templates.push(example);
}
console.log('six-vertex extension templates',JSON.stringify(templates));
const root=Array.from({length:3},(_,c)=>new Set([key([3*Number(c===0)-1,3*Number(c===1)-1,0,0])]));
assert(A[1][0].some(P=>sub(P,root)));
let localCount=0,checks=0;
for(let [a,b] of pairs){
 let n=a+b,T=Array.from({length:3},()=>Array.from({length:3},()=>new Map()));
 for(let m=0;m<3**n;m++){
  let w=[],k=m;for(let i=0;i<n;i++){w.push(k%3);k=Math.floor(k/3)}
  let v=[0,0,0],e=[0,0,0];for(let i=1;i<n;i++)v[w[i]]++;for(let i=0;i<n;i++)e[Math.abs(w[i]-w[(i+1)%n])]++;
  let z=[3*v[0]-n+1,3*v[1]-n+1,3*e[0]-n,3*e[1]-n];if(bound(z,2*B))T[w[0]][w[a]].set(key(z),z);localCount++;
 }
 for(const {p,q,P} of all){
  let R=[new Set(),new Set(),new Set()];
  for(let i=0;i<3;i++)for(let j=0;j<3;j++)for(const u of P[i])for(const v of T[i][j].values()){
    let z=u.map((x,k)=>x+v[k]);if(bound(z,B))R[j].add(key(z));
  }
  assert(A[(p+n-1)%3][(q+n)%6].some(Q=>sub(Q,R)));checks++;
 }
}
for(const {q,P} of all)if(q!==3)assert(P.some(L=>L.some(([x,y,u,v])=>Math.max(x,y,-x-y)-Math.min(x,y,-x-y)<=3&&Math.max(u,v,-u-v)-Math.min(u,v,-u-v)<=3)));
console.log('PASS',all.length,'profiles',checks,'closure checks',localCount,'local colorings');

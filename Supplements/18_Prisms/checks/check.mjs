const n0=27,X=Array.from({length:n0},(_,k)=>[k%3,(k/3|0)%3,k/9|0]),P=X.map(([a,b,c])=>a+3*c+9*b);
const mat=(f)=>X.map(a=>X.map(b=>BigInt(+!!f(a,b))));
const distinct=(s)=>new Set(s).size===3;
const T=mat((a,b)=>a.every((x,i)=>x!==b[i])&&distinct(a.map((x,i)=>3-x-b[i])));
function ops(k){
 let S=mat((a,b)=>a[k]===b[k]&&a.every((x,i)=>i===k||x!==b[i])&&a.map((x,i)=>3-x-b[i]).filter((_,i)=>i!==k).every((x,_,d)=>x===d[0]));
 let F=mat((a,b)=>b[k]===0&&a.every((x,i)=>i===k||x!==b[i])&&distinct(a.map((x,i)=>i===k?x:3-x-b[i])));
 let G=mat((a,b)=>a[k]===0&&a.every((x,i)=>i===k||x!==b[i])&&distinct(a.map((x,i)=>i===k?b[i]:3-x-b[i])));
 return [S,mul(F,G)]
}
function mul(A,B){return A.map(a=>X.map((_,j)=>a.reduce((z,x,k)=>z+x*B[k][j],0n)))};
const tr=(A)=>A.reduce((z,row,i)=>z+row[P[i]],0n);
let O=[...ops(0),...ops(1)], e=[1,2,1,2];

let A=X.map((a,i)=>X.map((b,j)=>BigInt(+(i===j&&new Set(a).size>1))));
let B=mul(T,T).map((a,i)=>a.map((x,j)=>x-A[i][j]));
function assert(b){ if(!b)throw Error("assertion"); }
let bb=mul(B,B);assert(bb.every((a,i)=>a.every((x,j)=>x===3n*B[i][j])));
let p=O.map((o,j)=>{let M=e[j]===1?o:mul(o,T);return [tr(mul(M,A)),tr(mul(M,B))].map(String);});
assert(JSON.stringify(p)==='[["18","18"],["0","36"],["0","18"],["18","36"]]');
for(let N=5;N<=25;N+=2) {
 const p2=(k)=>2n**BigInt(k);
 let val=O.map((o,j)=>{for(let i=e[j];i<N;i++)o=mul(o,T);let v=tr(o);assert(v%18n===0n);return v/18n});
 let Z=[(p2(N-1)+2n)/3n,(p2(N-2)-2n)/3n,(p2(N-1)-1n)/3n,(p2(N-2)+1n)/3n];
 assert(val.every((x,i)=>x===Z[i]));
}
console.log("PASS: all transfer contractions, B^2=3B, and odd n=5..25");


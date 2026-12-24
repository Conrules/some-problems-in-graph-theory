import assert from 'node:assert/strict';
function make(d){
 const t=(d-1)/2,h=(d-1)*(d-2),V=[],E=[],M=[];
 function fresh(name,l){return Array.from({length:l},(_,i)=>{const v=V.length;V.push(name+i);return v;});}
 const [u,v]=fresh('c',2);const S=fresh('S',h);E.push([u,v]);M.push([u,v]);
 const cliques=[],ports=[];
 for(let j=0;j<d-1;j++){
   let C=fresh('C'+j+':',d);cliques.push(C);
   for(let a=0;a<d;a++)for(let b=a+1;b<d;b++)E.push([C[a],C[b]]);
   E.push([j<t?u:v,C[0]],[j<t?u:v,C[1]]); M.push([C[0],C[1]]);
   ports.push(...C.slice(2));
 }
 assert.equal(ports.length,h);
 function gadget(name,receivers,choose){
  const b=receivers.length,N=d+2,G=fresh(name,N),forbid=new Set();
  const id=(a,b)=>Math.min(a,b)*N+Math.max(a,b);
  for(let a=0;a<b+1;a++)forbid.add(id(a,a+1));
  for(let a=b+2;a<N;a+=2)forbid.add(id(a,a+1));
  for(let a=0;a<N;a++)for(let c=a+1;c<N;c++)if(!forbid.has(id(a,c)))E.push([G[a],G[c]]);
  for(let a=0;a<b;a++)E.push([G[a+1],receivers[a]]);
  M.push([G[choose+1],receivers[choose]]);
  const R=Array.from({length:N},(_,a)=>a).filter(a=>a!==choose+1);
  function pm(R){if(!R.length)return []; const [a,...T]=R;
    for(let c of T)if(!forbid.has(id(a,c))){let P=pm(T.filter(b=>b!==c));if(P)return [[G[a],G[c]],...P];}
    return null;
  }
  const W=pm(R);assert(W);M.push(...W);
 }
 for(let i=0;i<h;i++){
  gadget('A'+i+':',[ports[i],S[i],S[(i+1)%h]],0);
  gadget('B'+i+':',Array.from({length:d-2},(_,j)=>S[(i+j)%h]),0);
 }
 const n=V.length,degree=Array(n).fill(0),matched=Array(n).fill(0),set=new Set();
 const key=(x,y)=>Math.min(x,y)*n+Math.max(x,y);
 for(let [x,y] of E){const k=key(x,y);assert(x!==y&&!set.has(k));set.add(k);degree[x]++;degree[y]++;}
 for(let [x,y] of M){assert(set.has(key(x,y)));matched[x]++;matched[y]++;}
 assert(degree.every(a=>a===d));assert(matched.every(a=>a===1));
 const G=Array.from({length:n},()=>[]);for(let [x,y] of E){G[x].push(y);G[y].push(x);}
 function rate(y){const flow=new Map();let f=0;
  while(f<4){const Q=[0],par=new Int32Array(n).fill(-1);par[0]=0;
   for(let p of Q){if(par[y]!==-1)break;for(let q of G[p])if(par[q]===-1&&(flow.get(p*n+q)||0)<1){par[q]=p;Q.push(q);}}
   if(par[y]===-1)break;
   for(let q=y;q!==0;){let p=par[q];flow.set(p*n+q,(flow.get(p*n+q)||0)+1);flow.set(q*n+p,(flow.get(q*n+p)||0)-1);q=p;}
   f++;
  }
  return f;
 }
 for(let i=1;i<n;i++)assert(rate(i)>=3);
 return {d,n,edges:E.length,pm:M.length,edgeConnectivity:3};
}
for(let d of [5,7,9,11])console.log(make(d));

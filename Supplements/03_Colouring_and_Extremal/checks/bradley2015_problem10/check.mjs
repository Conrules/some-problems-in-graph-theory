const range=n=>Array.from({length:n},(_,i)=>i);
const pete=range(5).flatMap(i=>[[i,(i+1)%5],[i,i+5],[i+5,(i+2)%5+5]]);
function graph(E){
 const n=Math.max(...E.flat())+1;
 const R=range(n).map(()=>[]);
 E.forEach(([u,v],i)=>{R[u].push(i);R[v].push(i)});
 if(R.some(a=>a.length!==3))throw Error("not cubic");
 const A=E.map(([u,v],i)=>[...R[u],...R[v]].filter(j=>j!==i));
 return [n,R,A]
}
function each(E, cb){
 const [n,R,A]=graph(E),m=E.length,C=Array(m).fill(-1);
 const cnt=Array.from({length:m},()=>Array(3).fill(0)),mask=Array(m).fill(7);
 let num=0,hit=false;
 function put(i,c,add){C[i]=add?c:-1;for(const j of A[i])if(add){if(!cnt[j][c]++)mask[j]^=1<<c;}else{if(!--cnt[j][c])mask[j]^=1<<c;}};
 R[0].forEach((i,c)=>put(i,c,true));
 function go(k){
 if(hit)return;
 if(k===m){num++;if(cb(C,R,n))hit=true;return}
 let i=-1,sz=4;
 for(let j=0;j<m;j++)if(C[j]<0){let x=mask[j];if(!x)return;let z=((x&1)>0)+((x&2)>0)+((x&4)>0);if(z<sz){i=j;sz=z;if(z===1)break;}}
 for(let c=0;c<3;c++)if(mask[i]&(1<<c)){put(i,c,true);go(k+1);put(i,c,false);}
 }
 go(3);return num
}
function shrink(E,i){
 const [u,v]=E[i],n=Math.max(...E.flat())+1,K=[...new Set(range(n).filter(x=>x!==u&&x!==v))],N=x=>E.filter(z=>z.includes(x)&&!z.includes(x===u?v:u)).map(z=>z[1-z.indexOf(x)]);
 const H=[...E.filter(z=>!z.includes(u)&&!z.includes(v)),N(u),N(v)].map(z=>z.map(x=>K.indexOf(x)));
 return H;
}
function orth(H){
 const m=H.length,C=Array.from({length:m},()=>new Uint8Array(m));
 let todo=m*(m-1)/2;
 const num=each(H,(D,R,n)=>{
 for(let t=0;t<3;t++){
 const seen=new Set();
 for(let i=0;i<m;i++)if(D[i]!==t&&!seen.has(i)){
 let arr=[],e=i,v=H[i][0];
 do{seen.add(e);arr.push(e);v=H[e][1-H[e].indexOf(v)];e=R[v].find(j=>j!==e&&D[j]!==t)}while(e!==i);
 for(let j of arr)for(let k of arr)if(j<k&&!C[j][k]){C[j][k]=1;todo--;}
 }
 }
 return todo===0
 });
 let P=[];for(let j=0;j<m;j++)for(let i=0;i<j;i++)if(!C[i][j])P.push([i,j]);
 return [num,P];
}

const G=[...range(16).map(i=>[i,(i+1)%16]),...[ [8,15],[0,11],[4,14],[3,7],[2,12],[6,13],[5,10],[1,9]]];
function assert(b){if(!b)throw Error('failed');}
const [n,R]=graph(G);
for(let i=0;i<G.length;i++){
 const [u,v]=G[i], dist=Array(n).fill(-1);dist[v]=0;
 const queue=[v];
 for(let j=0;j<queue.length;j++)for(const k of R[queue[j]])if(k!==i){
  const y=G[k][1-G[k].indexOf(queue[j])];
  if(dist[y]<0){dist[y]=dist[queue[j]]+1;queue.push(y);}
 }
 assert(dist[u]>=4);
}
for(let b=1;b<(1<<n)-1;b++) {
 let pc=range(n).reduce((z,j)=>z+(b>>j&1),0);
 if(pc>=2&&pc<=n-2)assert(G.filter(([u,v])=>((b>>u^b>>v)&1)).length>=4);
}
const H=shrink(G,5),C=[];
each(H,(D)=>{C.push(D.join(''));return false;});
assert(C.slice().sort().join()===["020110210210122221100","020112010212102021120","021010201210122220110"].join());
const [num,P]=orth(H);assert(num===3&&P.some(([i,j])=>i===19&&j===20));
console.log("PASS: Bradley Problem 10 16-point counterexample");


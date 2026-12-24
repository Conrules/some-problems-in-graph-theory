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

function g6(s){const n=s.charCodeAt(0)-63,E=[];for(let j=1,k=0;j<n;j++)for(let i=0;i<j;i++,k++)if((s.charCodeAt(1+Math.floor(k/6))-63)>>(5-k%6)&1)E.push([i,j]); return E;}
function pent(G,e){
 const [n,R]=graph(G); const [u,v]=G[e]; let seen=new Set([u]),w=[];
 function go(x,t){if(t===4)return x===v;
 for(const j of R[x])if(j!==e){
 const y=G[j][1-G[j].indexOf(x)];
 if(!seen.has(y)&&(y!==v||t===3)){
 seen.add(y);w.push(j);if(go(y,t+1))return true;seen.delete(y);w.pop();
 }
 }return false
 }
 return go(u,0)?[e,...w]:null;
}

function assert(b){if(!b)throw Error("assertion");}
function verifySnark(G) {
 const [n,R]=graph(G),m=G.length;
 assert(n===20&&m===30);
 assert(each(G,()=>true)===0);
 for(let i=0;i<m;i++){
  const [u,v]=G[i],dist=Array(n).fill(-1),Q=[v];dist[v]=0;
  for(let j=0;j<Q.length;j++)for(const k of R[Q[j]])if(k!==i){
   const y=G[k][1-G[k].indexOf(Q[j])];if(dist[y]<0){dist[y]=dist[Q[j]]+1;Q.push(y);}
  }
  assert(dist[u]>=4);
 }
 const bad=new Set();
 function cut(start,k){
  if(k===0){
   const seen=new Set();let cycles=0;
   for(let x=0;x<n;x++)if(!seen.has(x)){
    let Q=[x],sum=0;seen.add(x);
    for(let j=0;j<Q.length;j++)for(const e of R[Q[j]])if(!bad.has(e)){
     sum++;let y=G[e][1-G[e].indexOf(Q[j])];if(!seen.has(y)){seen.add(y);Q.push(y);}
    }
    if(sum/2>=Q.length)cycles++;
   }
   assert(cycles<=1);return;
  }
  for(let i=start;i<m;i++){bad.add(i);cut(i+1,k-1);bad.delete(i);}
 }
 for(let k=0;k<=3;k++)cut(0,k);
}
const [G6,G9]=["S?hW@eOGGC?A_A?@gO??GO???GW?AO?@c","S?GW@E?GG?GB_AO_g_?CP_??P?G`??O?S"].map(g6);
verifySnark(G6);verifySnark(G9);
const C=[0,4,5,3,8];
for(let i=0;i<5;i++){
 let u=C[i],v=C[(i+1)%5];
 let e=G6.findIndex(a=>a.includes(u)&&a.includes(v));
 assert(e>=0&&each(shrink(G6,e),()=>false)===9);
}
const H=shrink(G9,G9.findIndex(a=>a.includes(1)&&a.includes(13)));
const [num,P]=orth(H);assert(num===9&&P.length===1&&P[0].join()==='25,26');
console.log("PASS: both snarks; pentagon psi=3; unique orthogonal pair");


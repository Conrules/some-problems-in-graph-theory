import assert from 'node:assert/strict';
function prime(n){for(let i=2;i*i<=n;i++)if(n%i===0)return false;return n>=2;}
function test(d,fixedM=0,fixedR=-1){
 let m=fixedM||5*d+2;while(!fixedM&&!prime(m))m++;
 const t=(d-1)/2;
 const id=(j,r)=>((r+j*j)%m)+(j%2)*m;
 const paths=Array.from({length:m},(_,r)=>Array.from({length:d+1},(_,j)=>id(j,r)));
 const mod=x=>((x%m)+m)%m;
 const D=new Set(Array.from({length:d},(_,j)=>mod((j%2?-1:1)*(2*j+1))));
 assert.equal(D.size,d);
 const adj=(a,b)=>(a<m)!==(b<m)&&D.has(mod(a<m?b-m-a:a-m-b));
 let L=-1;
 for(let r=1;r<m;r++){
  if(fixedR>=0&&r!==fixedR)continue;
  const X=paths[0],Y=paths[r],a=t-1,b=t+3,x=X[a],y=Y[b];
  if(X.includes(y)||Y.includes(x)||[X[a-1],X[a+1]].some(z=>adj(z,y))||[Y[b-1],Y[b+1]].some(z=>adj(z,x)))continue;
  L=r;break;
 }
 assert(L>=0);
 [paths[0][t-1],paths[L][t+3]]=[paths[L][t+3],paths[0][t-1]];
 const deg=Array(2*m).fill(0),mid=Array(2*m).fill(0),ty1=Array(2*m).fill(0),seen=new Set(),graph=Array.from({length:2*m},()=>[]);
 for(let p of paths){
  assert.equal(new Set(p).size,d+1);
  for(let i=0;i<d;i++){
   let a=p[i],b=p[i+1];assert((a<m)!==(b<m));
   let k=Math.min(a,b)*2*m+Math.max(a,b);assert(!seen.has(k));seen.add(k);graph[a].push(b);graph[b].push(a);
   deg[a]++;deg[b]++;
   if(i===t){mid[a]++;mid[b]++;}
   if(Math.abs(i-t)===1){ty1[a]++;ty1[b]++;}
  }
 }
 assert(deg.every(x=>x===d));assert(mid.every(x=>x===1));
 assert.equal(ty1[id(t+3,L)],3);
 assert.equal(ty1[id(t-1,0)],1);
 const Q=[0],vis=new Set(Q);for(let x of Q)for(let y of graph[x])if(!vis.has(y)){vis.add(y);Q.push(y);}assert.equal(vis.size,2*m);
 return {d,m,r:L,verts:2*m,paths:paths.length,edges:seen.size,nonRainbow:[1,3]};
}
console.log(test(7,15,11));
for(let d of [7,9,11,13,31,127])console.log(test(d));

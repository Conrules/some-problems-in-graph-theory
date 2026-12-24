const h=[1,4,2,0,0,3],a=[12,6,10,7,1,8],b=[13,18,12,7,14,15];
const u=[32,9,25,26,26,17],w=[21,29,10,16,20,27];
const add=(a,d)=>a.map(x=>x+d);
for(let n=2;n<=500;n++){
  const R=n-2,q=24*R+54,d=12*R+15,L=[h];
  for(let r=0;r<=R;r++)L.push(add(a,12*r),add(b,12*r));
  L.push(add(u,12*R),add(w,12*R));
  const F=L.map((ring,j)=>ring.map((v,i)=>v+((i+j)%2?d:0)));
  const V=F.flat(),E=new Int32Array(q);
  if(F.length!==2*n+1 || new Set(V).size!==V.length || V.some(v=>v<0||v>=q))throw Error('vertex '+n);
  for(let j=0;j<F.length;j++)for(let i=0;i<6;i++){
    E[F[j][i]+F[j][(i+1)%6]-d]++;
    if(j+1<F.length)E[F[j][i]+F[j+1][i]-d]++;
  }
  if(E.some(v=>v!==1))throw Error('edge '+n);
}
console.log('Sequential C6 × P_(2n+1), direct checks for 2 ≤ n ≤ 500.');

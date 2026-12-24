function cone(n){
  if(n%2) return {f:Array.from({length:n},(_,i)=>3*i),h:[1,2]};
  if(n===8) return {f:[2,8,13,11,4,19,6,16],h:[0,1]};
  if(n===16)return {f:[21,45,32,26,8,35,38,16,12,47,3,41,14,23,30,19],h:[0,1]};
  if(n%8) return null;
  let k=n/8,d=12*k,L=[];
  for(let i=1;i<=k-2;i++)L.push(k+i,6*k-2-2*i,7*k+i+1,12*k-1-2*i,9*k+i,6*k-1-2*i,3*k+i+1,12*k-2-2*i);
  let Q=[k+1,6*k-1,3*k,12*k-1,k,6*k-2,7*k+1,12*k-2,3*k+1,9*k,10*k,4*k,8*k,10*k+1,2*k-1,4*k+1,10*k-1,10*k+2];
  L.push(...Q.slice(1,-1).reverse());
  if(L.length!==n||new Set(L).size!==n||L.some(v=>v<=0||v>=d))throw Error('rim residues');
  let used=new Set, f=[], bit=0;
  for(let i=0;i<n;i++){
    f.push(L[i]+d*bit);
    let s=L[i]+L[(i+1)%n], t=s%d, want=used.has(t)?1:0;
    if(want)used.delete(t);else used.add(t);
    bit^=want+(s>=d?1:0); bit&=1;
  }
  if(bit!==0||used.size) throw Error('nonclosing');
  return {f,h:[0,d]};
}
function check(n,{f,h}){
  let q=3*n, V=[...f,...h];
  if(f.length!==n||h.length!==2||new Set(V).size!==n+2||V.some(v=>!Number.isInteger(v)||v<0||v>=q))throw Error('noninjective n='+n);
  let C=new Uint8Array(q);
  for(let i=0;i<n;i++)for(let j of [f[(i+1)%n],...h]) C[(f[i]+j)%q]++;
  if(C.some(x=>x!==1)) throw Error('not harmonious n='+n);
}
let total=0;for(let n=3;n<=10000;n++){let f=cone(n);if(f){check(n,f);total++;}}
console.log('Verified '+total+' positive cases with 3≤n≤10000.');


function build(n,q,E){
 const N=[],L=[],full=(1<<q)-1;
 function v(bits=full){N.push(new Set());L.push(bits);return L.length-1}
 function e(a,b){if(a===b)throw Error("loop");N[a].add(b);N[b].add(a)}
 const H=Array.from({length:n},()=>v()),A=[],B=[];
 function pair(){const x=v(3),y=v(5),xc=v(3),yc=v(5);e(x,xc);e(y,yc);e(xc,y);e(x,yc);return {x,y,xc,yc}}
 for(let i=0;i<n;i++){A.push(pair());B.push(pair());for(let a=1;a<q;a++){
  let y=v(1|1<<a),typ=a===1?'y':'x';e(y,H[i]);e(y,A[i][typ]);e(y,B[i][typ]);
 }}
 for(let i=0;i<n;i++)for(let j=0;j<n;j++)if(!E[i][j])e(A[i].x,B[j].y);
 function cycle(P){
  let C=P.map(g=>{const t=v(7);e(t,g.xc);return t});
  C.push(v(6));if(C.length%2===0)C.push(v(6));
  for(let j=0;j<C.length;j++)e(C[j],C[(j+1)%C.length]);
 }
 cycle(A);cycle(B);
 return [N.map(x=>[...x]),L];
}
function listable(N,L){
 function solve(D){
  let m=-1,mb=Infinity,md=0;
  for(let i=0;i<D.length;i++){
   let x=D[i];if(!x)return false;
   if(x&(x-1)){let k=0;for(let y=x;y;y&=y-1)k++;
    if(k<mb||(k===mb&&N[i].length>md)){m=i;mb=k;md=N[i].length}
   }
  }
  if(m===-1)return true;
  for(let y=D[m];y;y&=y-1){let bit=y&-y,Z=D.slice();Z[m]=bit;if(force(Z,[m])&&solve(Z))return true}
  return false;
 }
 function force(D,at){for(let j=0;j<at.length;j++){
  const i=at[j],x=D[i];for(const t of N[i])if(D[t]&x){D[t]^=x;if(!D[t])return false;if(!(D[t]&(D[t]-1)))at.push(t)}
 }return true}
 return force(L,L.map((x,i)=>!(x&(x-1))?i:-1).filter(i=>i>=0))&&solve(L);
}
let tested=0;
for(let n=1;n<=3;n++)for(let q=3;q<=5;q++)for(let em=0;em<1<<(n*(n-1)/2);em++){
 let P=[],E=Array.from({length:n},()=>Array(n).fill(0));
 for(let i=0;i<n;i++)for(let j=0;j<i;j++)P.push([i,j]);
 P.forEach(([i,j],a)=>E[i][j]=E[j][i]=(em>>a)&1);
 const [N,L]=build(n,q,E);
 for(let mask=0;mask<q**n;mask++){
  const D=L.slice(),U=[];
  for(let i=0,x=mask;i<n;i++,x=Math.floor(x/q)){U.push(x%q);D[i]=1<<(x%q)}
  const expect=P.some(([i,j])=>E[i][j]&&U[i]===0&&U[j]===0),actual=listable(N,D);
  if(actual!==expect)throw Error(JSON.stringify({n,q,em,U,actual,expect}));
  tested++;
 }
}
console.log('PASS',tested,'explicit gadget and prescribed-color instances');

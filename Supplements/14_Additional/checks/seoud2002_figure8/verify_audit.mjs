// Node.js standard library only. Usage: node verify.mjs
// See proof.md for the symbolic shape, projection and breakpoint arguments.

function seed(k){let q=4*k;let P=Array.from({length:q-1},(_,i)=> i%2? (i+1)/2 :2*k+i/2);let E=[];for(let i=1;i<P.length;i++)if(i!=k&&i!=3*k-1)E.push([P[i-1],P[i]]);function end(i,l){return [P[i-1],P[i]].find(x=>(x<2*k)==l)}E.push([end(k,1),end(3*k-1,1)],[end(k,0),end(3*k-1,0)],[k,P[0]],[k,P.at(-1)]);return E}
function tri(k){let q=4*k,E=[[1,2*k-1],[k,3*k-1],[k,3*k],[3*k-1,3*k]];for(let i=1;i<k;i++)E.push([i,2*k+i-1],[i+1,2*k+i-1]);for(let i=2*k-1;i>k;i--)E.push([i,2*k+i],[i-1,2*k+i]);return E;}
const scale=(v,n)=>v.map(e=>e*n), add=(a,b)=>a.map((x,i)=>x+b[i]), minus=(a,b)=>a.map((x,i)=>x-b[i]), cn=(x)=>[x,0,0,0], sm=(...a)=>a.reduce(add,cn(0)), eqv=(a,b)=>a.every((x,i)=>x==b[i]);
function G(a,b){a=Math.abs(a);b=Math.abs(b);return b?G(b,a%b):a}
function shape(k0,origin,d1,d2){
 let q0=4*k0, r=k0%6, K0=(k0-r)/6, k=[r,6,0,0], q=scale(k,4), E=origin?tri(k0):seed(k0), E1=origin?tri(k0+6):seed(k0+6), ref=(v)=>v[0]+v[1]*K0, cons=[],g=(...a)=>cons.push(sm(...a)),eq=(a,b)=>{g(a,scale(b,-1));g(b,scale(a,-1));};
 let cut=[], nw=[], raw=[], off=[0,0,0,0];
 function data(edge){
  let [a,A]=edge,j=E.findIndex(([c,C])=>(a==c&&A==C)||(a==C&&A==c));
  let p=v=>v<2*k0?2*v-1:2*(v-2*k0), s=Math.max(p(a),p(A));
  let spec=origin?j<4:j>=q0-4;
  if(spec){
    let e=origin?E1[j]:E1[j+24];if(a!=E[j][0])e=e.slice().reverse();return {edge,base:e.map((z,i)=>[edge[i]-(z-edge[i])*K0,z-edge[i],0,0]),spec,j,s};
  }
  return {edge,base:edge.map(v=>[v-(v>=2*k0?12:0)*K0,v>=2*k0?12:0,0,0]),spec,j,s};
 }
 function trip(d,which){
  let D=d.map(data);if(D.some(z=>z.j<0))return false;
  let U=D.flatMap(z=>z.base),coeff=[[-1,2,-1],[2,-1,-1]];
  const rel=([a,A,b,B,c,C])=>[sm(b,B,scale(A,-1),scale(c,-1)),sm(a,A,scale(b,-1),scale(C,-1))];
  let w=rel(U).map(v=>ref(v)/q0);
  if(w.some(i=>!Number.isInteger(i)))return false;
  let h=rel(U).map((u,i)=>24*w[i]-u[1]);
  let cross=D.map((z,i)=>z.spec?-1:i).filter(i=>i>=0);
  let ds=[0,0,0], vs=cross.length==3?cross.slice(1):cross;
  if(vs.length==2){
   let [i,j]=vs,det=coeff[0][i]*coeff[1][j]-coeff[1][i]*coeff[0][j];
   ds[i]=(h[0]*coeff[1][j]-h[1]*coeff[0][j])/det;
   ds[j]=(coeff[0][i]*h[1]-coeff[1][i]*h[0])/det;
  }else if(vs.length==1){let i=vs[0];ds[i]=h[0]/coeff[0][i];}
  if(ds.some(x=>!Number.isInteger(x))||coeff.some((cs,i)=>cs.reduce((s,c,j)=>s+c*ds[j],0)!=h[i]))return false;
  if(cross.length==3)off[which]=Math.min(...D[0].edge);
  for(let i of cross){for(let v of D[i].base){v[0]-=ds[i]*K0;v[1]+=ds[i];if(cross.length==3)v[which]=1}}
  if(rel(D.flatMap(z=>z.base)).some((u,i)=>!eqv(u,scale(q,w[i]))))return false;
  raw.push(D.map(z=>z.base));
  let ids=D.map(z=>z.base.map((v,i)=>vertex(v,z.edge[i],z)));
  if(ids.flat().some(v=>v==null))return false;
  cut.push(...ids);for(let i=0;i<3;i++)nw.push([ids[i][0],ids[(i+1)%3][1]]);return true;
 }
 const len=origin?[cn(3),add(q,cn(-3))]:[add(scale(k,2),cn(-1)),add(scale(k,2),cn(1))];
 const hp=origin?[cn(0),cn(0)]:[add(k,cn(-1)),cn(0)];
 function vertex(v,v0,d){
  let h=v0>=2*k0, p=h?scale(minus(v,scale(k,2)),2):add(scale(v,2),cn(-1)), c,P;
  if(origin){
    if(d.spec && d.j!=0){c=0;let i=[k0,3*k0-1,3*k0].indexOf(v0); if(i<0)return null;eq(v,[k,add(scale(k,3),cn(-1)),scale(k,3)][i]);P=cn(i);}
    else{
      c=1;
      if(d.spec){let i=v0==1?0:v0==2*k0-1?1:-1;if(i<0)return null;eq(v,i?add(scale(k,2),cn(-1)):cn(1));}
      let left=d.edge.some(u=>u>=2*k0&&u<=3*k0-2)||d.spec&&v0==1;
      if(h){let j=minus(v,scale(k,2));if(left){g(j);g(k,cn(-2),scale(j,-1));P=sm(scale(k,2),cn(-3),scale(j,-2));}
        else{g(j,scale(k,-1),cn(-1));g(scale(k,2),cn(-1),scale(j,-1));P=sm(scale(k,6),cn(-2),scale(j,-2));}}
      else{if(left){g(v,cn(-1));g(k,scale(v,-1));P=sm(scale(k,2),scale(v,-2));}
        else{g(v,scale(k,-1));g(scale(k,2),cn(-1),scale(v,-1));P=sm(scale(k,6),cn(-3),scale(v,-2));}}
    }
  } else {
    if(d.spec){
      const j=d.j-(q0-4);
      if(j>=2){c=1;if(v0==k0){eq(v,k);P=cn(0);}else if(v0==2*k0){eq(v,scale(k,2));P=cn(1);}else{eq(v,add(q,cn(-1)));P=scale(k,2);}}
      else{const p0=ref(p);if(p0>=k0&&p0<=3*k0-2){c=0;P=minus(p,k);}else if(p0<k0){c=1;P=add(p,cn(1));}else{c=1;P=sm(p,scale(k,-2),cn(2));}}
    }else if(d.s<k0){
      c=1;g(p);g(k,cn(-1),scale(p,-1));P=add(p,cn(1));
    }else if(d.s<3*k0-1){
      c=0;g(p,scale(k,-1));g(scale(k,3),cn(-2),scale(p,-1));P=minus(p,k);
    }else{
      c=1;g(p,scale(k,-3),cn(1));g(q,cn(-2),scale(p,-1));P=sm(p,scale(k,-2),cn(2));
    }
  }
  if(v0==k0){eq(v,k);return {c,P:hp[c],hub:true};}
  g(P);g(len[c],scale(P,-1),cn(-1));return {c,P,hub:false};
 }
 if(!trip(d1,2)||d2&&!trip(d2,3))return;
 let S=Array.from({length:2},(_,c)=>[{c,P:hp[c],hub:true}]);for(let ep of cut.flat())S[ep.c].push(ep);
 let nextid=1;
 for(let c=0;c<2;c++){
   S[c].sort((a,b)=>ref(a.P)-ref(b.P));
   let R=[];for(let z of S[c]){let y=R.at(-1);if(y&&ref(y.P)==ref(z.P)){eq(y.P,z.P);z.id=y.id;}else{if(y)g(z.P,scale(y.P,-1),cn(-1));z.id=z.hub?0:nextid++;R.push(z);}} S[c]=R;
 }
 // Independent extra audit: all removed edges have distinct endpoint IDs.
 const cutKeys=cut.map(([a,b])=>[Math.min(a.id,b.id),Math.max(a.id,b.id)].join(','));
 if(new Set(cutKeys).size!==cut.length||cut.some(([a,b])=>a.id===b.id||a.c!==b.c))throw Error("duplicate or invalid cut");
 let A=Array.from({length:nextid},()=>[]);
 function edge(a,b,l){let id=A.reduce((t,u)=>t+u.length,0);A[a].push([b,l,id]);A[b].push([a,l,id]);}
 for(let c=0;c<2;c++){
   let R=S[c];
   for(let i=0;i<R.length;i++){
     let a=R[i], b=R[(i+1)%R.length], d=minus(b.P,a.P);if(i==R.length-1)d=add(d,len[c]);
     let ct=cut.some(([u,v])=>u.c==c&&v.c==c&&(u.id==a.id&&v.id==b.id||u.id==b.id&&v.id==a.id)); 
     if(ct&&ref(d)==1){eq(d,cn(1));continue;}
     g(d,cn(-1));edge(a.id,b.id,d);
   }
 }
 for(let [a,b] of nw)edge(a.id,b.id,cn(1));
 if(A.some((a,i)=>a.length!=(i?2:4)))return;
 let seen=new Set(),Ls=[];
 for(let [v,l,e] of A[0]){
   if(seen.has(e))continue;seen.add(e);let n=l;
   while(v){let m=A[v].find(([u,z,f])=>f!=e);if(!m||seen.has(m[2]))return;[v,l,e]=m;seen.add(e);n=add(n,l);}
   Ls.push(n);
 }
 if(seen.size*2!=A.reduce((a,v)=>a+v.length,0)||Ls.length!=2)return;
 if(!eqv(sm(...Ls),q)){
   let delta=minus(sm(...Ls),q);
   const eqrows=cons.filter(v=>cons.some(w=>eqv(v,scale(w,-1))));
   // difference belongs to rational span of forced equalities. Small four-coordinate matrices;
   // use exact fraction-free elimination to compare rank.
   function rank(rows){let A=rows.map(v=>v.map(BigInt));let r=0;
      for(let c=0;c<4;c++){let z=A.findIndex((a,i)=>i>=r&&a[c]!==0n);
       if(z<0)continue;[A[r],A[z]]=[A[z],A[r]];
       for(let j=r+1;j<A.length;j++){let a=A[j][c], b=A[r][c];if(a)A[j]=A[j].map((x,k)=>b*x-a*A[r][k]);}
       r++;}
      return r;}
   if(rank(eqrows)!==rank([...eqrows,delta]))throw Error("symbolic lengths not forced to sum q");
 }
 let m=ref(Ls[0])<=ref(Ls[1])?Ls[0]:Ls[1];
 let C=Array.from(new Set(cons.map(([a,b,c,d])=>{let y=G(G(b,c),d)||1;return [Math.floor(a/y),b/y,c/y,d/y].join(',')}))).sort().map(x=>x.split(',').map(Number));
 if(C.some(v=>ref(v)<0))return;
 C=C.filter(v=>v[2]||v[3]||v[1]||v[0]<0);
 let norm=([a,b,c,d])=>[a-c*off[2]-d*off[3],b,c,d];return [r,norm(m),C.map(norm).sort((u,v)=>u.join().localeCompare(v.join())),raw.map(t=>t.map(e=>e.map(norm)))];
}

function eg(a,b){if(!b)return [Math.abs(a),a<0?-1:1,0];let [g,s,t]=eg(b,a%b);return [g,t,s-Math.trunc(a/b)*t]}
function squ(c){let z=new Map;for(let v of c){let key=v.slice(1).join(",");if(!z.has(key)||z.get(key)[0]>v[0])z.set(key,v)}return Array.from(z.values())}
function elim(C,j){
 let U=C.filter(c=>c[j]>0),L=C.filter(c=>c[j]<0),Z=C.filter(c=>c[j]==0);
 if(L.some(c=>c[j]!=-1)||U.some(c=>c[j]!=1))throw Error("nonunit elimination");
 for(let a of U)for(let b of L)Z.push(add(a,b));return squ(Z)
}
function proj(schema){
 let [r,[c,b,u,v],D]=schema;
 if(!u&&!v){
  return [0,c,b,elim(elim(D,3),2).map(x=>x.slice(0,2)),[],[]];
 }
 let [d,p,t]=eg(u,v), N=[-c,-b,1,0];
 let Z=[],L=[],U=[];
 for(let [a,h,x,y] of D){
  let B=add([a*d,h*d,0,0],scale(N,x*p+y*t)), A=x*v-y*u;
  if(A>0)L.push([...B.slice(0,3),A]);if(A<0)U.push([...B.slice(0,3),-A]);if(!A)Z.push(B.slice(0,3));
 }
 return [d,c,b,squ(Z),squ(L),squ(U)]
}


function bands(P,j,h){
 let [d,c,b,Z,L,U]=P;
 if(d && (h-c-b*j)%d)return null;
 let T=[];
 function direct([a,B,C=0]){T.push([a+B*j+C*h,4*B,4*C]);}
 if(!d){direct([-c,-b,1]);direct([c,b,-1])}
 for(let v of Z)direct(v);
 function floor([a,B,C,d]){if(4*B%d||4*C%d)throw Error("nondyadic");return [Math.floor((a+B*j+C*h)/d),4*B/d,4*C/d];}
 for(let a of L)for(let b of U)T.push(add(floor(a),floor(b)));
 return squ(T.map(([a,b,c])=>{let t=G(b,c)||1;return [Math.floor(a/t),b/t,c/t]})).filter(x=>x[0]<0||x[1]||x[2]);
}


function verifyCoverage(P,r){
 let holes=[];let tested=0,max=0;
 for(let j=0;j<4;j++)for(let h=0;h<4;h++){
   let lo=1,hi=Math.floor((12*j+2*r-h)/4);
   let Ds=P.map(a=>bands(a,j,h)).filter(Boolean), top=(12*j+2*r-1-h)/4;
   if(Number.isInteger(top))Ds.push([[-top,-12,1],[top,12,-1]]);
   let pts=new Set([0]), lines=new Set(["1,0",String(hi+1)+",12"]);
   const cross=(a,b)=>{if(!b)return;let t=Math.floor(-a/b);if(t>=0)pts.add(t);if(t>=-1)pts.add(t+1);};
   for(let D of Ds)for(let [a,b,c] of D){if(c==1)lines.add([-a,-b].join(','));else if(c==-1)lines.add([a+1,b].join(','));else if(c==0)cross(a,b);else throw Error("nonunit band");}
   let B=Array.from(lines,x=>x.split(',').map(Number));
   for(let [a,b] of B)for(let [c,d] of B)cross(a-c,b-d);
   for(let x of pts){
     tested++;max=Math.max(x,max);
     let a=lo,z=12*x+hi; if(z<a)continue;
     let C=[];
     for(let D of Ds){
       let l=a,u=z;
       for(let [d,e,f] of D){let t=d+e*x;if(f>0)l=Math.max(l,-t);else if(f<0)u=Math.min(u,t);else if(t<0){u=l-1;break;}}
       if(l<=u)C.push([l,u]);
     }
     C.sort((a,b)=>a[0]-b[0]);for(let [l,u] of C){if(l>a)break;if(u>=a)a=u+1;}
     if(a<=z)holes.push([4*x+j,4*a+h]);
   }
 }
 return [r,tested,max,holes];
}
const witnesses = [[18,0,[[36,1],[13,48],[60,24]],[[10,46],[58,23],[35,70]]],[24,0,[[1,49],[65,17],[33,81]],[[14,62],[78,31],[47,94]]],[6,0,[[15,4],[8,19],[23,11]],null],[12,0,[[27,3],[11,35],[43,19]],[[4,28],[36,12],[20,44]]],[12,0,[[25,1],[9,32],[40,17]],null],[12,0,[[25,1],[9,33],[41,17]],null],[12,0,[[26,3],[11,34],[42,18]],null],[12,0,[[24,1],[9,32],[40,16]],[[25,2],[10,33],[41,17]]],[12,0,[[25,1],[9,32],[40,17]],[[28,4],[12,36],[44,20]]],[12,0,[[3,26],[34,11],[19,43]],[[4,28],[36,12],[20,44]]],[6,0,[[14,3],[7,18],[22,10]],null],[6,0,[[1,12],[16,5],[9,21]],null],[6,0,[[13,1],[5,17],[21,9]],null],[6,0,[[2,14],[4,16],[6,12]],null],[6,0,[[8,19],[21,10],[12,6]],null],[6,1,[[17,6],[2,12],[8,21]],null],[12,0,[[24,1],[9,32],[40,16]],[[31,8],[16,39],[47,23]]],[18,0,[[6,42],[12,48],[18,36]],[[43,8],[20,55],[67,31]]],[6,0,[[14,2],[6,17],[21,10]],null],[19,1,[[9,45],[33,71],[59,21]],[[19,56],[43,7],[70,32]]],[13,0,[[1,26],[35,9],[18,44]],[[8,33],[42,16],[25,51]]],[7,0,[[1,15],[20,6],[11,24]],null],[7,0,[[3,17],[22,8],[13,26]],null],[13,0,[[3,28],[37,12],[21,46]],[[4,29],[34,8],[13,51]]],[13,0,[[3,28],[37,12],[21,46]],[[4,30],[39,13],[22,47]]],[13,0,[[1,26],[35,10],[19,44]],null],[13,0,[[7,33],[42,16],[25,50]],null],[13,0,[[1,26],[35,9],[18,44]],[[5,30],[39,13],[22,48]]],[19,0,[[1,38],[51,14],[27,64]],[[7,44],[57,20],[33,70]]],[7,0,[[2,15],[20,6],[11,25]],null],[7,0,[[16,2],[7,20],[25,11]],null],[13,1,[[31,6],[49,22],[13,40]],[[13,38],[29,5],[48,22]]],[13,0,[[6,31],[40,14],[23,49]],null],[13,0,[[1,26],[35,9],[18,44]],[[5,30],[39,14],[23,48]]],[7,0,[[3,16],[21,7],[12,26]],null],[7,0,[[1,14],[19,6],[11,24]],[[3,16],[21,7],[12,26]]],[14,0,[[32,4],[13,41],[50,23]],[[33,6],[15,42],[51,24]]],[20,0,[[40,1],[14,53],[66,27]],[[52,13],[26,65],[78,39]]],[20,1,[[59,20],[7,45],[32,72]],[[8,47],[34,75],[62,21]]],[20,0,[[40,1],[14,53],[66,27]],[[51,12],[25,65],[78,38]]],[14,0,[[28,1],[10,37],[46,19]],[[2,29],[52,25],[48,35]]],[20,0,[[45,5],[18,58],[71,32]],[[7,46],[13,53],[20,40]]],[20,0,[[40,1],[14,53],[66,27]],[[42,2],[15,55],[68,29]]],[20,0,[[40,1],[14,54],[67,27]],[[42,3],[16,55],[68,29]]],[2,1,[[6,2],[1,4],[3,7]],null],[8,0,[[1,16],[29,14],[27,20]],null],[8,0,[[2,17],[23,7],[13,28]],null],[8,0,[[2,18],[21,5],[8,31]],null],[8,1,[[24,23],[3,17],[29,12]],null],[8,0,[[16,1],[6,21],[26,11]],[[18,2],[7,23],[28,13]]],[8,0,[[16,1],[6,21],[26,11]],[[22,7],[9,25],[27,20]]],[14,0,[[28,1],[10,37],[46,19]],[[36,9],[18,46],[55,27]]],[14,1,[[41,14],[5,31],[22,50]],[[5,32],[23,52],[43,14]]],[8,1,[[23,8],[3,17],[12,28]],null],[14,0,[[28,1],[10,38],[47,19]],[[29,2],[11,38],[47,20]]],[21,0,[[43,1],[15,56],[70,29]],[[55,14],[28,69],[83,41]]],[21,0,[[1,43],[57,15],[29,71]],[[12,54],[68,27],[41,82]]],[9,0,[[19,1],[7,24],[30,13]],null],[9,0,[[22,4],[10,27],[33,16]],null],[9,0,[[23,5],[11,29],[35,17]],null],[9,0,[[23,6],[12,29],[35,17]],null],[9,0,[[18,1],[7,24],[30,12]],[[21,4],[10,27],[33,15]]],[9,0,[[20,2],[8,26],[32,14]],[[3,21],[27,9],[15,33]]],[15,0,[[4,33],[43,14],[24,54]],[[5,35],[45,15],[25,55]]],[21,0,[[42,1],[15,56],[70,28]],[[12,54],[68,27],[41,82]]],[9,0,[[20,2],[8,25],[31,14]],null],[3,0,[[7,1],[3,9],[11,5]],null],[3,0,[[4,9],[10,5],[6,3]],null],[15,0,[[30,1],[11,40],[50,20]],[[39,10],[20,49],[59,29]]],[15,0,[[5,35],[10,40],[15,30]],[[36,7],[17,46],[56,26]]],[3,0,[[7,1],[3,8],[10,5]],null],[9,0,[[21,4],[10,27],[33,15]],null],[16,1,[[8,38],[28,60],[50,18]],[[16,47],[36,6],[59,27]]],[16,0,[[1,32],[43,11],[22,54]],[[10,41],[52,20],[31,63]]],[4,0,[[1,8],[11,3],[6,14]],null],[10,0,[[1,20],[27,7],[14,34]],null],[10,0,[[2,22],[29,9],[16,35]],null],[10,0,[[5,24],[31,11],[18,38]],null],[10,0,[[1,20],[27,7],[14,34]],[[4,23],[30,10],[17,37]]],[10,0,[[2,21],[28,9],[16,35]],[[3,22],[26,6],[10,39]]],[16,0,[[4,35],[46,15],[26,57]],[[5,37],[48,16],[27,58]]],[22,0,[[1,44],[59,16],[31,74]],[[3,46],[61,17],[32,76]]],[4,0,[[9,1],[4,11],[14,6]],null],[4,1,[[12,4],[2,8],[6,14]],null],[10,0,[[4,24],[31,11],[18,37]],null],[10,1,[[29,30],[4,22],[36,15]],null],[10,1,[[24,5],[38,17],[10,31]],[[10,29],[22,4],[37,17]]],[16,0,[[1,32],[43,12],[23,54]],[[2,33],[44,12],[23,55]]],[4,0,[[1,8],[11,4],[7,14]],null],[17,0,[[34,1],[12,45],[56,23]],[[44,11],[22,55],[66,33]]],[17,0,[[39,5],[16,50],[61,28]],[[40,7],[18,51],[62,29]]],[17,1,[[50,17],[6,38],[27,61]],[[7,40],[29,64],[53,18]]],[11,0,[[22,1],[8,29],[36,15]],[[23,2],[9,30],[37,16]]],[17,0,[[34,1],[12,45],[56,23]],[[43,10],[21,55],[66,32]]],[17,0,[[35,2],[13,46],[57,24]],[[37,3],[31,65],[25,9]]],[17,0,[[38,4],[15,49],[60,27]],[[6,39],[11,45],[17,34]]],[17,0,[[34,1],[12,45],[56,23]],[[36,2],[13,47],[58,25]]],[23,0,[[46,1],[16,62],[77,31]],[[48,3],[18,63],[78,33]]],[5,0,[[10,1],[4,13],[16,7]],null],[5,0,[[1,10],[14,4],[8,17]],null],[5,0,[[11,1],[4,14],[17,8]],null],[5,1,[[14,5],[2,10],[7,17]],null],[11,1,[[32,11],[4,24],[17,39]],[[4,25],[18,41],[34,11]]],[11,0,[[22,1],[8,29],[36,15]],[[24,2],[9,31],[38,17]]],[11,0,[[22,1],[8,29],[36,15]],[[28,7],[14,36],[43,21]]],[17,0,[[34,1],[12,46],[57,23]],[[35,2],[13,46],[57,24]]],[5,1,[[15,5],[2,10],[7,18]],null]];
let assertions=0;
for(let r=0;r<6;r++){
  const forms=[];
  for(let [k,seedType,t,u] of witnesses){
    if(k%6!=r)continue;
    const record=shape(k,seedType,t,u);
    if(!record)throw Error("Invalid symbolic witness");
    const p=proj(record);
    if(p[0]&&4%p[0])throw Error("Residue split does not remove divisibility");
    forms.push(p);
  }
  const [s,tests,maxX,holes]=verifyCoverage(forms,r);
  if(holes.length)throw Error(JSON.stringify({s,holes}));
  console.log(`r=${r}: ${forms.length} templates; ${tests} breakpoint samples; max X=${maxX}; complete.`);
  assertions+=tests;
}
console.log(`All ${assertions} samples certify coverage at arbitrary order.`);

function integerValuation(record,K,M){
  const [r,[c,b,u,v],D]=record;
  let x,y;
  if(u||v){
    let [d,p,t]=eg(u,v), N=M-c-b*K;
    if(N%d)return null;
    let L=-Infinity,U=Infinity;
    for(let [a,B,C,E] of D){
      let F=d*(a+B*K)+(C*p+E*t)*N,A=C*v-E*u;
      if(A>0)L=Math.max(L,-Math.floor(F/A));
      else if(A<0)U=Math.min(U,Math.floor(F/-A));
      else if(F<0)return null;
    }
    if(L>U)return null;
    let Z=Math.max(L,Math.min(U,0));
    x=(p*N+v*Z)/d; y=(t*N-u*Z)/d;
  }else{
    if(M!=c+b*K)return null;
    function value(C,i,x=0){
      let L=-Infinity,U=Infinity;
      for(let [a,b,c,d] of C){
        let F=a+b*K+(i==3?c*x:0),A=i==3?d:c;
        if(A>0)L=Math.max(L,-Math.floor(F/A));
        else if(A<0)U=Math.min(U,Math.floor(F/-A));
        else if(F<0)return null;
      }
      if(L>U)return null;return Math.max(L,Math.min(U,0));
    }
    x=value(elim(D,3),2);if(x==null)return null;
    y=value(D,3,x);if(y==null)return null;
  }
  if(D.some(([a,b,c,d])=>a+b*K+c*x+d*y<0)||M!=c+b*K+u*x+v*y)throw Error("Valuation does not satisfy template");
  return [K,x,y];
}
function replay(k,m,seedType,record,val){
  const q=4*k;
  let E=seedType?tri(k):seed(k);
  function typed(v){let [a,b,c,d]=v,[K,x,y]=val;return a+b*K+c*x+d*y;}
  if(record){
    const D=record[3].map(T=>T.map(e=>e.map(typed)));
    const deleted=[];
    for(let T of D)for(let [a,b] of T){
      const j=E.findIndex(([u,v])=>a==u&&b==v||a==v&&b==u);
      if(j<0||deleted.includes(j))throw Error("Missing or repeated original cut edge");
      deleted.push(j);
    }
    E=E.filter((_,j)=>!deleted.includes(j));
    for(let T of D)for(let i=0;i<3;i++)E.push([T[i][0],T[(i+1)%3][1]]);
  }
  let Y=new Set(), A=Array.from({length:q},()=>[]);
  if(E.length!=q)throw Error("Wrong edge count");
  E.forEach(([a,b],i)=>{
    if(a<1||b<1||a>=q||b>=q||a==b)throw Error("Bad edge endpoints");
    const s=(a+b)%q;
    if(Y.has(s))throw Error("Repeated modular edge sum");
    Y.add(s);A[a].push([b,i]);A[b].push([a,i]);
  });
  for(let i=1;i<q;i++)if(A[i].length!=(i==k?4:2))throw Error("Wrong degree");
  let seen=new Set(),ls=[];
  for(let [v,e] of A[k]){
    if(seen.has(e))continue;
    let n=1;seen.add(e);
    while(v!=k){
      const f=A[v].find(([u,j])=>j!=e);
      if(seen.has(f[1]))throw Error("Not a cycle through the prescribed hub");
      [v,e]=f;seen.add(e);n++;
    }
    ls.push(n);
  }
  if(seen.size!=q||ls.length!=2||Math.min(...ls)!=m)throw Error("Wrong cycle type");
}
const records=witnesses.map(([k,o,t,u])=>[o,shape(k,o,t,u)]);
let replayCount=0;
for(const k of [...Array.from({length:34},(_,i)=>i+2),79,100,117,999,1000]){
  for(let m=3;m<=2*k;m++){
    if(m==3||m==2*k-1){replay(k,m,m==3?1:0,null,null);replayCount++;continue;}
    let found=false;
    for(let [o,S] of records){
      if(S[0]!=k%6)continue;
      const K=(k-k%6)/6, val=integerValuation(S,K,m);
      if(!val)continue;
      replay(k,m,o,S,val);found=true;replayCount++;break;
    }
    if(!found)throw Error("No recoverable labeling for "+[k,m]);
  }
}
console.log(`Independently replayed ${replayCount} actual labeled graphs.`);


// Standard-library standalone exact audit of the published even branch.
const plus=(a,b)=>[a[0]+b[0],a[1]+b[1]];
const mul=(a,c)=>[a[0]*c,a[1]*c];
const addC=(a,c)=>plus(a,[0,c]);
function replay(m,x,y,legs,s0) {
  const V=[x,y,...legs.flat()].sort((a,b)=>a-b);
  const E=[x+y,...legs.flatMap(([a,b])=>[x+a,a+b,b+y])].sort((a,b)=>a-b);
  if(V.length!=2*m+2||V.some((a,i)=>a!=i+1)||E.length!=3*m+1||E.some((a,i)=>a!=s0+i))
    throw Error("Direct replay failed at m="+m);
}

/* Independent exact audit of the Simanihuruk et al. 2021 even construction.
   The m=4 (mod 12) row is corrected below: (9-i)/2 instead of (i-9)/2,
   and v_4=2m. All other formulas follow equations (3)-(50). */
function evenGroups(m){
  const h=m/2,n=m%4,r=m%12,B=[];
  function one(a,b){B.push([a,b,0,0,1]);}
  function ar(a,b,da,db,hi){B.push([a,b,da,db,1+Math.floor((hi-a)/da)]);}
  one(1,3*h+3);one(2,m+2);one(3,3*h+2);one(m+1,2*m+1);
  let a=h+(n?4:3);ar(a,3*h+3-(a+1)/2,2,-1,m-1);
  one(m,(5*m+(n?6:8))/4);
  ar(6,3*h,2,-1,h+(n?1:0));
  a=h+(n?3:4);ar(a,2*m+3-a/2,2,-1,m-2);
  one(h+(n?0:1),(7*m+(n?14:12))/4);
  if(r<8)one(4,2*m+(r<4?2:0));
  else {one(4,2*m+2);one(5,2*m-1);one(7,2*m);one(9,2*m-4);one(11,2*m-3);}
  for(const i of (r<8?[5,7,9]:[13,15,17])){
    const b=r<4?(i%6==3?9:3):r<8?(i%6==5?9:3):(i%6==1?9:3);
    ar(i,2*m+(b-i)/2,6,-3,h-(n?2:1));
  }
  return B;
}
function evenAudit(r){
  const fixed=(a)=>[0,a], m=[12,r], h=[6,r/2], x=addC(h,2), y=addC(mul(h,3),1),
        P=[new Map(),new Map()], B0=evenGroups(36+r),B1=evenGroups(48+r);
  function add(j,v,sign){
    if(!v.every(Number.isInteger))throw Error("Nonintegral exponent");
    const k=v.join(",");let z=(P[j].get(k)||0)+sign;if(z==0)P[j].delete(k);else P[j].set(k,z);
  }
  function AP(j,start,step,len,sign){
    if(len[0]<0||3*len[0]+len[1]<1)throw Error("Wrong AP length");
    if(step==0){
      if(len[0]!=0||len[1]!=1)throw Error("Unexpected repeated progression");
      add(j,start,sign);add(j,addC(start,6),-sign);return;
    }
    if(step<0){start=plus(start,mul(addC(len,-1),step));step=-step;}
    if(6%step)throw Error("AP denominator does not divide 1-z^6");
    const end=plus(start,mul(len,step));
    for(let d=0;d<6;d+=step){add(j,addC(start,d),sign);add(j,addC(end,d),-sign);}
  }
  const pt=(j,v)=>AP(j,v,0,[0,1],1), af=(a,b)=>[b-a,4*a-3*b];
  pt(0,x);pt(0,y);pt(1,plus(x,y));
  for(let i=0;i<B0.length;i++){
    let [a,b,da,db,len]=B0[i],[A,B,dA,dB,L]=B1[i];
    if(da!=dA||db!=dB)throw Error("AP step changed");
    const f=af(a,A),g=af(b,B),N=af(len,L);
    AP(0,f,da,N,1);AP(0,g,db,N,1);AP(1,plus(x,f),da,N,1);
    AP(1,plus(f,g),da+db,N,1);AP(1,plus(g,y),db,N,1);
  }
  AP(0,fixed(1),1,addC(mul(m,2),2),-1);
  AP(1,addC(h,3),1,addC(mul(m,3),1),-1);
  if(P.some(M=>M.size))throw Error("Even symbolic audit "+r+": "+JSON.stringify(P.map(M=>[...M])));
}
for(let r=0;r<12;r+=2)evenAudit(r);
console.log("All six even residue cases verified by Laurent polynomial identities.");
for(let m=36;m<=1000;m+=2){
  const x=m/2+2,y=3*m/2+1,L=[];
  for(let [a,b,da,db,n] of evenGroups(m))for(let i=0;i<n;i++)L.push([a+da*i,b+db*i]);
  replay(m,x,y,L,m/2+3);
}
console.log("Direct even-case replay checked m=36,38,...,1000.");


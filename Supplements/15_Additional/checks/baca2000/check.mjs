for(let m=2;m<=100;m++){
  const a=Array.from({length:m},(_,i)=>[2*i+1,6*m-4*((i+1)%m)-2,2*m+4*i+3,8*m-2*i,2*m+4*i+1,6*m-4*i,2*m-2*i,6*m+2*i+1]);
  if(a.flat().sort((a,b)=>a-b).some((v,k)=>v!==k+1)) throw Error("edges "+m);
  const w=[];
  for(let i=0;i<m;i++){
    let j=(i+1)%m, p=a[i], q=a[j];
    w.push(p[0]+p[2]+p[4]+p[5],p[1]+p[3]+p[5]+q[4],
           p[0]+p[1]+p[6]+q[6],p[3]+q[2]+p[7]+q[7]);
  }
  if(w.sort((a,b)=>a-b).some((v,k)=>v!==4*m+5+6*k)) throw Error("faces "+m);
}
console.log("labels and face weights independently checked, n=4,6,...,200");

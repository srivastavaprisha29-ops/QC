export function simulate(n,gates){
 if(!Number.isInteger(n)||n<1||n>6)throw Error("1–6 qubits required");
 const size=2**n,r=new Float64Array(size),i=new Float64Array(size);r[0]=1;
 const matrices={H:[1,0,1,0,1,0,-1,0].map(x=>x/Math.sqrt(2)),X:[0,0,1,0,1,0,0,0],Y:[0,0,0,-1,0,1,0,0],Z:[1,0,0,0,0,0,-1,0],S:[1,0,0,0,0,0,0,1],T:[1,0,0,0,0,0,Math.SQRT1_2,Math.SQRT1_2]};
 for(const {gate,q,control,angle} of gates){
 if(!Number.isInteger(q)||q<0||q>=n)throw Error("invalid target");
 const bit=1<<q;
 if(gate==="CP"){
 if(!Number.isInteger(control)||control<0||control>=n||control===q||!Number.isFinite(angle))throw Error("invalid controlled phase");
 for(let a=0;a<size;a++)if((a&bit)&&(a&(1<<control))){const re=r[a],im=i[a];r[a]=re*Math.cos(angle)-im*Math.sin(angle);i[a]=re*Math.sin(angle)+im*Math.cos(angle);}continue;
 }
 if(gate==="CX"){
 if(!Number.isInteger(control)||control<0||control>=n||control===q)throw Error("invalid control");
 for(let a=0;a<size;a++)if(!(a&bit)&&(a&(1<<control))){const b=a|bit;[r[a],r[b]]=[r[b],r[a]];[i[a],i[b]]=[i[b],i[a]];}continue;
 }
 let m=matrices[gate];
 if(["RX","RY","RZ"].includes(gate)){
 if(!Number.isFinite(angle))throw Error("invalid rotation angle");
 const c=Math.cos(angle/2),s=Math.sin(angle/2);
 m=gate==="RX"?[c,0,0,-s,0,-s,c,0]:gate==="RY"?[c,0,-s,0,s,0,c,0]:[c,-s,0,0,0,0,c,s];
 }if(!m)throw Error("unknown gate");
 for(let a=0;a<size;a++)if(!(a&bit)){const b=a|bit,ar=r[a],ai=i[a],br=r[b],bi=i[b];
 r[a]=m[0]*ar-m[1]*ai+m[2]*br-m[3]*bi;i[a]=m[0]*ai+m[1]*ar+m[2]*bi+m[3]*br;
 r[b]=m[4]*ar-m[5]*ai+m[6]*br-m[7]*bi;i[b]=m[4]*ai+m[5]*ar+m[6]*bi+m[7]*br;}
 }
 return Array.from(r,(re,k)=>({basis:k.toString(2).padStart(n,"0"),re,im:i[k],p:re*re+i[k]*i[k]}));
}
export function readout(states,p){
 if(!Number.isFinite(p)||p<0||p>1)throw Error("invalid readout probability");
 return states.map(b=>({...b,p:states.reduce((sum,a)=>{let d=0;for(let j=0;j<a.basis.length;j++)d+=Number(a.basis[j]!==b.basis[j]);return sum+a.p*p**d*(1-p)**(a.basis.length-d)},0)}));
}
export function bloch(states,q){
 const bit=1<<q;let x=0,y=0,z=0;
 for(let a=0;a<states.length;a++)if(!(a&bit)){const u=states[a],v=states[a|bit];x+=2*(u.re*v.re+u.im*v.im);y+=2*(u.re*v.im-u.im*v.re);z+=u.p-v.p;}
 return [x,y,z];
}

export function inspectStep(n,gates,step){if(!Number.isInteger(step)||step<0||step>gates.length)throw Error("invalid circuit step");return simulate(n,gates.slice(0,step));}

export function diagnostics(states,q){
 if(!Number.isInteger(q)||q<0||2**q>=states.length)throw Error("invalid qubit");
 const [x,y,z]=bloch(states,q),radius=Math.min(1,Math.hypot(x,y,z));
 const eigenvalues=[(1+radius)/2,(1-radius)/2];
 const entropy=-eigenvalues.reduce((sum,p)=>sum+(p>0?p*Math.log2(p):0),0);
 const density=[[{re:(1+z)/2,im:0},{re:x/2,im:-y/2}],[{re:x/2,im:y/2},{re:(1-z)/2,im:0}]];
 const reference=states.find(s=>s.p>1e-14),phase0=reference?Math.atan2(reference.im,reference.re):0;
 return {density,purity:(1+radius*radius)/2,entropy,eigenvalues,referenceBasis:reference?.basis,phases:states.map(s=>({basis:s.basis,p:s.p,phase:s.p>1e-14?Math.atan2(Math.sin(Math.atan2(s.im,s.re)-phase0),Math.cos(Math.atan2(s.im,s.re)-phase0)):null}))};
}

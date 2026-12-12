const root=document.getElementById('research-results');
const specs=[['algorithms','Oracle algorithms','success_rate'],['noise','Noise sweep','premeasurement_fidelity'],['optimization','Compilation','depth'],['variational','VQE','gap'],['qml','Quantum ML','test_accuracy']];
for(const [file,title,metric] of specs){
 const card=document.createElement('article');const h=document.createElement('h3');h.textContent=title;card.append(h);root.append(card);
 try{
 const response=await fetch('./results/'+file+'.json');if(!response.ok)throw Error('unavailable');
 const data=await response.json();const rows=data.rows;if(!Array.isArray(rows)||!rows.length)throw Error('empty');
 const values=rows.map(r=>r[metric]).filter(Number.isFinite);if(!values.length)throw Error('missing metric');
 const p=document.createElement('p');p.textContent=rows.length+' configurations · '+metric+' range '+Math.min(...values).toFixed(4)+' – '+Math.max(...values).toFixed(4);card.append(p);
 const a=document.createElement('a');a.href='./results/'+file+'.json';a.textContent='Inspect raw experimental data';card.append(a);
 }catch{const p=document.createElement('p');p.textContent='Verified build results not available in this environment.';card.append(p);}
}

const report=document.createElement('button');report.textContent='Download research summary';root.after(report);report.onclick=()=>{const body=['# QC research summary','Local simulator experiments; no hardware or quantum advantage claims.',...Array.from(root.querySelectorAll('article'),a=>a.innerText)].join('\n\n');const url=URL.createObjectURL(new Blob([body],{type:'text/plain'}));const a=document.createElement('a');a.href=url;a.download='qc-research-summary.txt';a.click();setTimeout(()=>URL.revokeObjectURL(url),1000);};

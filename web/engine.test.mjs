import test from "node:test";import assert from "node:assert/strict";import {simulate,readout,bloch,inspectStep} from "./engine.mjs";
const close=(a,b)=>assert.ok(Math.abs(a-b)<1e-10);
test("Bell state",()=>{const s=simulate(2,[{gate:"H",q:0},{gate:"CX",q:1,control:0}]);s.forEach((v,j)=>close(v.p,[.5,0,0,.5][j]));bloch(s,0).forEach(v=>close(v,0));});
test("phase",()=>{const s=simulate(1,[{gate:"H",q:0},{gate:"S",q:0}]);close(bloch(s,0)[1],1);});
test("readout",()=>{const s=readout(simulate(2,[]),.2);s.forEach((v,j)=>close(v.p,[.64,.16,.16,.04][j]));});
test("normalization",()=>{const s=simulate(3,["H","Y","T","X","Z","S"].map(gate=>({gate,q:1})));close(s.reduce((a,b)=>a+b.p,0),1);});
test("invalid control",()=>assert.throws(()=>simulate(2,[{gate:"CX",q:0,control:0}])));

test("controlled phase",()=>{const s=simulate(2,[{gate:"X",q:0},{gate:"X",q:1},{gate:"CP",q:0,control:1,angle:Math.PI/2}]);close(s[3].re,0);close(s[3].im,1);});
test("QFT basis one",()=>{const g=[{gate:"X",q:0}];for(let j=2;j>=0;j--){g.push({gate:"H",q:j});for(let k=j-1;k>=0;k--)g.push({gate:"CP",q:k,control:j,angle:Math.PI/2**(j-k)});}g.push({gate:"CX",q:2,control:0},{gate:"CX",q:0,control:2},{gate:"CX",q:2,control:0});simulate(3,g).forEach((v,k)=>{close(v.re,Math.cos(2*Math.PI*k/8)/Math.sqrt(8));close(v.im,Math.sin(2*Math.PI*k/8)/Math.sqrt(8));});});

test("rotation references",()=>{const a=Math.PI/3,c=Math.cos(a/2),s=Math.sin(a/2);for(const [gate,expected] of [["RX",[[c,0],[0,-s]]],["RY",[[c,0],[s,0]]],["RZ",[[c,-s],[0,0]]]])simulate(1,[{gate,q:0,angle:a}]).forEach((v,j)=>{close(v.re,expected[j][0]);close(v.im,expected[j][1]);});});
test("prefix inspection",()=>{const g=[{gate:"H",q:0},{gate:"CX",q:1,control:0}];for(const [step,p] of [[0,[1,0,0,0]],[1,[.5,.5,0,0]],[2,[.5,0,0,.5]]])inspectStep(2,g,step).forEach((v,j)=>close(v.p,p[j]));assert.throws(()=>inspectStep(2,g,3));assert.throws(()=>simulate(1,[{gate:"RX",q:0}]));});

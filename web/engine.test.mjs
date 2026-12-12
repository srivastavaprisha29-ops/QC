import test from "node:test";import assert from "node:assert/strict";import {simulate,readout,bloch} from "./engine.mjs";
const close=(a,b)=>assert.ok(Math.abs(a-b)<1e-10);
test("Bell state",()=>{const s=simulate(2,[{gate:"H",q:0},{gate:"CX",q:1,control:0}]);s.forEach((v,j)=>close(v.p,[.5,0,0,.5][j]));bloch(s,0).forEach(v=>close(v,0));});
test("phase",()=>{const s=simulate(1,[{gate:"H",q:0},{gate:"S",q:0}]);close(bloch(s,0)[1],1);});
test("readout",()=>{const s=readout(simulate(2,[]),.2);s.forEach((v,j)=>close(v.p,[.64,.16,.16,.04][j]));});
test("normalization",()=>{const s=simulate(3,["H","Y","T","X","Z","S"].map(gate=>({gate,q:1})));close(s.reduce((a,b)=>a+b.p,0),1);});
test("invalid control",()=>assert.throws(()=>simulate(2,[{gate:"CX",q:0,control:0}])));

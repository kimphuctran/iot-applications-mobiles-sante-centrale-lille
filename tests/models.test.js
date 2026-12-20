import test from 'node:test';
import assert from 'node:assert/strict';
import {DEFAULTS,acquisition,confusion,validation,groupMixingProbability,hclm,federated,fhirContract,fhirObservation,economics} from '../assets/models.js';
const close=(a,b,tol=1e-10)=>assert.ok(Math.abs(a-b)<tol,`${a} ≠ ${b}`);

test('Acquisition : unités, perte totale et saturation du calendrier',()=>{
 const r=acquisition(DEFAULTS[1]);assert.equal(r.sampleCount,900000);assert.equal(r.rawBytes,1800000);assert.equal(r.bitrate,8000);assert.equal(r.clockDriftMs,90);close(r.meanCurrentMa,.1796);
 const lost=acquisition({...DEFAULTS[1],loss:100});assert.ok(lost.rows.every(r=>!r.present));assert.equal(lost.expectedCoverage,0);
 const saturated=acquisition({...DEFAULTS[1],fs:1000,packetSamples:10,radioMs:20});assert.equal(saturated.radioSaturated,true);assert.equal(saturated.duty,1);
 assert.throws(()=>acquisition({...DEFAULTS[1],packetSamples:0}));
});
test('Confusion : conservation, extrêmes et VPP indéfinie',()=>{
 const r=confusion(10000,.01,.9,.95);close(r.ppv,.15384615384615385);close(r.tp+r.fn+r.tn+r.fp,10000);
 assert.equal(confusion(10000,0,.9,1).ppv,null);assert.equal(confusion(10000,1,1,.95).ppv,1);
 assert.throws(()=>confusion(10000,-.1,.9,.95));
 const v=validation(DEFAULTS[2]);close(v.brier,.17);close(v.ece,.05);
 close(groupMixingProbability(1,.8),0);assert.equal(groupMixingProbability(20,1),0);
});
test('HCLM : aucune compensation par le score, capacité nulle fermée',()=>{
 const r=hclm(DEFAULTS[3]);assert.equal(r.capacity,160);assert.equal(r.load,1.25);assert.equal(r.reviewAllowed,false);
 assert.equal(hclm({...DEFAULTS[3],score:100}).reviewAllowed,false);
 assert.equal(hclm({...DEFAULTS[3],reviewers:3}).reviewAllowed,true);
 for(const change of [{reviewers:0},{reviewers:3,clinician:false},{reviewers:3,evidence:false},{reviewers:3,age:121},{reviewers:3,auditN:0},{reviewers:3,errorBound:6}])assert.equal(hclm({...DEFAULTS[3],...change}).reviewAllowed,false);
 assert.equal(hclm({...DEFAULTS[3],reviewers:0}).load,null);
});
test('Fédération : renormalisation et absence de population participante',()=>{
 close(federated(DEFAULTS[4]).weighted,.008);
 close(federated({...DEFAULTS[4],aC:false}).weighted,.035);
 assert.equal(federated({...DEFAULTS[4],aA:false,aB:false,aC:false}).weighted,null);
 assert.equal(federated({...DEFAULTS[4],nA:0,nB:0,nC:0}).weighted,null);
 assert.throws(()=>federated({...DEFAULTS[4],nB:-1}));
});
test('FHIR : contrat local et contradiction obs-6 visibles',()=>{
 assert.equal(fhirContract(DEFAULTS[4]).pass,true);
 for(const change of [{samples:4500},{period:4},{unit:'/s'},{absent:true}])assert.equal(fhirContract({...DEFAULTS[4],...change}).pass,false);
 const o=fhirObservation(DEFAULTS[4]);assert.equal(o.valueSampledData.data.split(' ').length,5000);assert.equal(o.valueSampledData.origin.code,'mV');
 assert.equal(fhirContract({...DEFAULTS[4],samples:0}).firstLastSeconds,0);
});
test('Économie : coût requis, heures manquantes et capacité nulle',()=>{
 const r=economics(DEFAULTS[5]);assert.equal(r.totalCost,161500);assert.equal(r.annualDeficit,500);assert.equal(r.backlog[5].cases,200);
 const v=economics({...DEFAULTS[5],events:3});assert.equal(v.totalCost,217750);assert.equal(v.annualDeficit,1750);
 assert.equal(economics({...DEFAULTS[5],reviewers:0}).load,null);
 assert.equal(economics({...DEFAULTS[5],events:0}).reviewCost,0);
 assert.equal(economics({...DEFAULTS[5],events:0}).deficitHours,0);
 assert.throws(()=>economics({...DEFAULTS[5],reviewMinutes:0}));
});
